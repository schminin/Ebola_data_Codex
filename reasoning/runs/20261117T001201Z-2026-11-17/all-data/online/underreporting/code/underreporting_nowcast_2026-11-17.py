#!/usr/bin/env python3
"""Generate the 2026-11-17 DRC permanent-underreporting nowcast.

This is an uncertainty-distribution model, not a count forecast.  It reads
the processed DRC series to determine the anchor and observed cumulative
counts, then samples reporting-rate distributions for cases and deaths.  The
CSV is written from the sampled distributions after applying the requested
monotone transforms.
"""

import csv
import json
import math
import random
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
FORECAST_DATE = "2026-11-17"
ISSUE_TIME = "2026-11-17T00:37:04Z"
CUTOFF_DATE = date.fromisoformat("2026-11-17")
SEED = 20261117
N_DRAWS = 400_000

SERIES_PATH = ROOT / "data/processed/DRC_numerical_data_daily.csv"
OUTPUT_DIR = ROOT / "forecasts/underreporting"
AUDIT_DIR = ROOT / "reasoning/code"


# Case reporting distribution.  These are named judgment parameters.  The
# WHO detection estimate is the most direct current signal, but its target is
# infections detected rather than precisely the requested onset-defined
# ever-confirmed case target, so it is combined with independent size and
# target-mismatch scenarios rather than treated as a measured completeness.
WHO_DETECTION_MEAN = 0.46
WHO_DETECTION_SD = 0.025
WHO_DETECTION_WEIGHT = 0.45
WHO_DETECTION_MIN = 0.35
WHO_DETECTION_MAX = 0.60

WHO_SIZE_FACTOR_LOW = 1.60
WHO_SIZE_FACTOR_HIGH = 3.30
WHO_SIZE_FACTOR_WEIGHT = 0.30

OLDER_SIZE_FACTOR_LOW = 3.00
OLDER_SIZE_FACTOR_HIGH = 4.00
OLDER_SIZE_FACTOR_WEIGHT = 0.10

TARGET_MISMATCH_RATE_LOW = 0.50
TARGET_MISMATCH_RATE_HIGH = 0.80
TARGET_MISMATCH_WEIGHT = 0.15

CASE_RESIDUAL_LOGIT_SD = 0.35
CASE_SURVEILLANCE_LOGIT_SHIFT = -0.03

# Death reporting distribution.  S is the share of reported deaths that are
# classified as community deaths.  The two capture rates are eventual
# confirmation probabilities conditional on the pathway; they are not direct
# inversions of any single operational percentage.
COMMUNITY_SHARE_MEAN = 0.649
COMMUNITY_SHARE_CONCENTRATION = 24.0
COMMUNITY_CAPTURE_MEAN = 0.32
COMMUNITY_CAPTURE_CONCENTRATION = 8.0
FACILITY_CAPTURE_MEAN = 0.90
FACILITY_CAPTURE_CONCENTRATION = 18.0
DEATH_RESIDUAL_LOGIT_SD = 0.22
DEATH_SURVEILLANCE_LOGIT_SHIFT = -0.02

# Weak CFR compatibility check.  It prevents the apparent CFR from being
# over-read while allowing the case and death distributions to differ.  The
# maturation and relative-arrival terms affect only this compatibility weight;
# they are not reporting-delay corrections and do not change either sampled
# reporting-rate distribution.
TRUE_CFR_MEDIAN = 0.47
TRUE_CFR_LOG_SD = 0.25
MATURATION_WINDOW_DAYS = 28
RECENT_OUTCOMES_UNREALIZED_MAX = 0.75
RELATIVE_ARRIVAL_LOG_SD = 0.12

QUANTILE_PS = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45,
               0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90,
               0.95]
QUANTILE_LABELS = ["lo90", "lo80", "lo70", "lo60", "lo50", "lo40",
                   "lo30", "lo20", "lo10", "median", "hi10", "hi20",
                   "hi30", "hi40", "hi50", "hi60", "hi70", "hi80",
                   "hi90"]
HEADER = ["forecast_date", "anchor_date", "country", "metric", "quantity",
          *QUANTILE_LABELS]


def clamp(x, low=1e-9, high=1.0 - 1e-9):
    return min(high, max(low, x))


def expit(x):
    if x >= 0:
        z = math.exp(-x)
        return 1.0 / (1.0 + z)
    z = math.exp(x)
    return z / (1.0 + z)


def logit(p):
    p = clamp(p)
    return math.log(p / (1.0 - p))


def quantile_weighted(values, weights, p):
    order = sorted(zip(values, weights), key=lambda z: z[0])
    total = sum(w for _, w in order)
    target = p * total
    cumulative = 0.0
    for value, weight in order:
        cumulative += weight
        if cumulative >= target:
            return value
    return order[-1][0]


def beta_draw(rng, mean, concentration):
    return rng.betavariate(mean * concentration,
                           (1.0 - mean) * concentration)


def loguniform(rng, low, high):
    return math.exp(rng.uniform(math.log(low), math.log(high)))


def choose_case_reporting(rng):
    u = rng.random()
    if u < WHO_DETECTION_WEIGHT:
        # Treat the published 45--48% interval as model uncertainty, not a
        # binomial sample-size interval; truncate unlikely tail draws.
        while True:
            rate = rng.gauss(WHO_DETECTION_MEAN, WHO_DETECTION_SD)
            if WHO_DETECTION_MIN <= rate <= WHO_DETECTION_MAX:
                break
    elif u < WHO_DETECTION_WEIGHT + WHO_SIZE_FACTOR_WEIGHT:
        rate = 1.0 / loguniform(rng, WHO_SIZE_FACTOR_LOW,
                                WHO_SIZE_FACTOR_HIGH)
    elif u < (WHO_DETECTION_WEIGHT + WHO_SIZE_FACTOR_WEIGHT
              + OLDER_SIZE_FACTOR_WEIGHT):
        rate = 1.0 / rng.uniform(OLDER_SIZE_FACTOR_LOW,
                                 OLDER_SIZE_FACTOR_HIGH)
    else:
        rate = rng.uniform(TARGET_MISMATCH_RATE_LOW,
                           TARGET_MISMATCH_RATE_HIGH)
    return expit(logit(rate) + CASE_SURVEILLANCE_LOGIT_SHIFT
                 + rng.gauss(0.0, CASE_RESIDUAL_LOGIT_SD))


def choose_death_reporting(rng):
    community_share = beta_draw(rng, COMMUNITY_SHARE_MEAN,
                                COMMUNITY_SHARE_CONCENTRATION)
    community_capture = beta_draw(rng, COMMUNITY_CAPTURE_MEAN,
                                  COMMUNITY_CAPTURE_CONCENTRATION)
    facility_capture = beta_draw(rng, FACILITY_CAPTURE_MEAN,
                                 FACILITY_CAPTURE_CONCENTRATION)
    # If D deaths are reported, the implied true total is
    # D*S/Rcom + D*(1-S)/Rfac.  Therefore the overall reporting rate is the
    # reciprocal of this pathway-weighted inflation factor.
    rate = 1.0 / (community_share / community_capture
                  + (1.0 - community_share) / facility_capture)
    return expit(logit(rate) + DEATH_SURVEILLANCE_LOGIT_SHIFT
                 + rng.gauss(0.0, DEATH_RESIDUAL_LOGIT_SD))


def read_anchor():
    rows = []
    with SERIES_PATH.open(newline="") as handle:
        for row in csv.DictReader(handle):
            if row["nom"] != "DRC":
                continue
            row_date = date.fromisoformat(row["date"])
            if row_date <= CUTOFF_DATE:
                rows.append((row_date, row))
    if not rows:
        raise RuntimeError("No eligible DRC rows in processed series")
    anchor_date = max(row_date for row_date, _ in rows)
    anchor_rows = [row for row_date, row in rows if row_date == anchor_date]
    row = anchor_rows[-1]
    # The series currently has both values on the anchor.  If a future input
    # has a missing value on the anchor, use that metric's latest eligible
    # nonmissing value as required by the runtime contract.
    values = {}
    for metric, column in [("cases", "national_cumulative_confirmed_cases"),
                           ("deaths", "national_cumulative_confirmed_deaths")]:
        eligible = [(d, r[column]) for d, r in rows if r[column] != ""]
        d, value = max(eligible, key=lambda z: z[0])
        values[metric] = {"date": d.isoformat(), "value": int(value),
                          "column": column}
    return anchor_date.isoformat(), values, row


def maturity_fraction(anchor_date, metric_value_rows):
    cutoff = date.fromisoformat(anchor_date)
    target = cutoff.fromordinal(cutoff.toordinal() - MATURATION_WINDOW_DAYS)
    eligible = [(date.fromisoformat(r["date"]), r) for r in metric_value_rows]
    older = [(d, r) for d, r in eligible
             if d <= target and r["value"] is not None]
    if not older:
        return 0.0, None
    d, row = max(older, key=lambda z: z[0])
    return row["value"], d


def make_output_paths():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    suffix = ""
    counter = 1
    while True:
        tag = f"{FORECAST_DATE}_full{suffix}.csv"
        if not (OUTPUT_DIR / tag).exists():
            break
        counter += 1
        suffix = f"_v{counter}"
    return (OUTPUT_DIR / tag,
            AUDIT_DIR / f"{FORECAST_DATE}_underreporting-audit{suffix}.json")


def fmt(value, quantity):
    return f"{value:.3f}" if quantity != "underreporting_factor" \
        else f"{value:.2f}"


def main():
    anchor_date, anchors, anchor_row = read_anchor()
    rows = []
    with SERIES_PATH.open(newline="") as handle:
        for row in csv.DictReader(handle):
            if row["nom"] == "DRC" and row["date"] <= anchor_date:
                rows.append(row)
    case_series = [{"date": r["date"], "value":
                    int(r["national_cumulative_confirmed_cases"])
                    if r["national_cumulative_confirmed_cases"] else None}
                   for r in rows]
    death_series = [{"date": r["date"], "value":
                     int(r["national_cumulative_confirmed_deaths"])
                     if r["national_cumulative_confirmed_deaths"] else None}
                    for r in rows]
    case_older_value, case_older_date = maturity_fraction(anchor_date,
                                                          case_series)
    death_older_value, death_older_date = maturity_fraction(anchor_date,
                                                            death_series)
    case_anchor = anchors["cases"]["value"]
    death_anchor = anchors["deaths"]["value"]
    apparent_cfr = death_anchor / case_anchor
    recent_case_fraction = ((case_anchor - case_older_value) / case_anchor
                            if case_older_value else None)
    recent_death_fraction = ((death_anchor - death_older_value) / death_anchor
                             if death_older_value else None)

    rng = random.Random(SEED)
    case_rates = []
    death_rates = []
    weights = []
    for _ in range(N_DRAWS):
        case_rate = choose_case_reporting(rng)
        death_rate = choose_death_reporting(rng)
        # Recent report-date growth is only a nuisance maturity check.  It is
        # intentionally not interpreted as permanent underreporting or a late
        # report fraction.
        maturity = 1.0 - (recent_case_fraction or 0.0) * rng.uniform(
            0.0, RECENT_OUTCOMES_UNREALIZED_MAX)
        relative_arrival = math.exp(rng.gauss(0.0, RELATIVE_ARRIVAL_LOG_SD))
        implied_true_cfr = (apparent_cfr * case_rate
                            / (death_rate * maturity * relative_arrival))
        if implied_true_cfr <= 0.0 or implied_true_cfr >= 1.0:
            weight = 0.0
        else:
            z = math.log(implied_true_cfr / TRUE_CFR_MEDIAN) / TRUE_CFR_LOG_SD
            weight = math.exp(-0.5 * z * z)
        case_rates.append(case_rate)
        death_rates.append(death_rate)
        weights.append(weight)

    case_q = {p: quantile_weighted(case_rates, weights, p)
              for p in QUANTILE_PS}
    death_q = {p: quantile_weighted(death_rates, weights, p)
               for p in QUANTILE_PS}

    def quantities(q):
        reporting = [q[p] for p in QUANTILE_PS]
        underreporting = [1.0 - reporting[-1 - i]
                          for i in range(len(reporting))]
        factor = [1.0 / reporting[-1 - i]
                  for i in range(len(reporting))]
        return {"reporting_rate": reporting,
                "underreporting_rate": underreporting,
                "underreporting_factor": factor}

    transformed = {"cases": quantities(case_q), "deaths": quantities(death_q)}
    output_path, audit_path = make_output_paths()
    with output_path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(HEADER)
        for metric in ("cases", "deaths"):
            for quantity in ("reporting_rate", "underreporting_rate",
                             "underreporting_factor"):
                vals = transformed[metric][quantity]
                writer.writerow([FORECAST_DATE, anchor_date, "DRC", metric,
                                 quantity,
                                 *[fmt(v, quantity) for v in vals]])

    audit = {
        "forecast_date": FORECAST_DATE,
        "issue_time": ISSUE_TIME,
        "anchor_date": anchor_date,
        "anchors": anchors,
        "apparent_cfr": apparent_cfr,
        "maturation": {
            "window_days": MATURATION_WINDOW_DAYS,
            "case_older_date": case_older_date.isoformat()
            if case_older_date else None,
            "case_older_value": case_older_value,
            "death_older_date": death_older_date.isoformat()
            if death_older_date else None,
            "death_older_value": death_older_value,
            "recent_case_fraction": recent_case_fraction,
            "recent_death_fraction": recent_death_fraction,
        },
        "seed": SEED,
        "n_draws": N_DRAWS,
        "parameters": {k: v for k, v in globals().items()
                       if k.isupper() and isinstance(v, (int, float, str))},
        "weighted_draws": sum(1 for w in weights if w > 0),
        "total_weight": sum(weights),
        "exact_quantiles": {
            metric: {
                "reporting_rate": {str(p): q[p] for p in QUANTILE_PS},
                "underreporting_rate": {str(p): 1.0 - q[QUANTILE_PS[-1 - i]]
                                        for i, p in enumerate(QUANTILE_PS)},
                "underreporting_factor": {str(p): 1.0 / q[QUANTILE_PS[-1 - i]]
                                          for i, p in enumerate(QUANTILE_PS)},
            }
            for metric, q in [("cases", case_q), ("deaths", death_q)]
        },
        "median_implied_totals": {
            metric: anchors[metric]["value"] / transformed[metric]
            ["reporting_rate"][QUANTILE_PS.index(0.50)]
            for metric in ("cases", "deaths")
        },
        "output_path": str(output_path.relative_to(ROOT)),
        "audit_path": str(audit_path.relative_to(ROOT)),
    }
    with audit_path.open("w") as handle:
        json.dump(audit, handle, indent=2)
        handle.write("\n")

    # Exact-distribution self-checks before handing off the files.
    for metric in ("cases", "deaths"):
        r = transformed[metric]["reporting_rate"]
        u = transformed[metric]["underreporting_rate"]
        f = transformed[metric]["underreporting_factor"]
        assert all(0.0 < x <= 1.0 for x in r)
        assert all(0.0 <= x < 1.0 for x in u)
        assert all(x >= 1.0 for x in f)
        assert all(r[i] <= r[i + 1] for i in range(len(r) - 1))
        assert all(u[i] <= u[i + 1] for i in range(len(u) - 1))
        assert all(f[i] <= f[i + 1] for i in range(len(f) - 1))
        assert all(abs(u[i] - (1.0 - r[-1 - i])) < 1e-12
                   for i in range(len(r)))
        assert all(abs(f[i] - (1.0 / r[-1 - i])) < 1e-12
                   for i in range(len(r)))
    assert output_path.read_text().splitlines()[0] == ",".join(HEADER)
    assert len(output_path.read_text().splitlines()) == 7
    print(json.dumps({"csv": str(output_path), "audit": str(audit_path),
                      "anchor_date": anchor_date, "anchors": anchors,
                      "apparent_cfr": apparent_cfr,
                      "median_case_factor": transformed["cases"]
                      ["underreporting_factor"][9],
                      "median_death_factor": transformed["deaths"]
                      ["underreporting_factor"][9]}, indent=2))


if __name__ == "__main__":
    main()
