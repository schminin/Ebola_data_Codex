"""Generate the DRC permanent-underreporting nowcast for 2026-11-03.

This program intentionally models *eventual* confirmation, not notification
delay.  It uses only the processed DRC series for current-outbreak counts and
documents every elicited distribution below and in its accompanying Markdown.
"""

import csv
import json
import math
import os
import random
from bisect import bisect_left
from datetime import date


FORECAST_DATE = "2026-11-03"
ISSUE_TIME = "2026-11-03T00:50:55Z"
SERIES_PATH = "data/processed/DRC_numerical_data_daily.csv"
OUT_PATH = "forecasts/underreporting/2026-11-03_full.csv"
AUDIT_PATH = "reasoning/code/2026-11-03_underreporting-audit.json"
SEED = 20261103
N_DRAWS = 400_000

# Case ascertainment evidence mixture.  These are factors true/reported.
# The two WHO components are retained external, aggregate surveillance context;
# Epistorm is downweighted because its target/denominator is not identical to
# the present cumulative series, even though its 31-Oct median is close to it.
COP_WEIGHT = 0.50
WHO_EARLY_WEIGHT = 0.30
EPISTORM_WEIGHT = 0.20
COP_FACTOR_LOW, COP_FACTOR_HIGH = 1.6, 3.3
WHO_EARLY_FACTOR_LOW, WHO_EARLY_FACTOR_HIGH = 3.0, 4.0
EPISTORM_FACTOR_LOW, EPISTORM_FACTOR_HIGH = 12151 / 10465, 19694 / 10465
CASE_LOGIT_SD = 0.45

# Death ascertainment construction. S is a share among reported confirmed
# deaths (not all true deaths), so the two component reporting rates combine
# harmonically. Concentrations are elicited uncertainty strengths, not samples.
REPORTED_COMMUNITY_SHARE = 0.67
COMMUNITY_SHARE_CONCENTRATION = 20.0
COMMUNITY_CAPTURE_MEAN = 0.36
COMMUNITY_CAPTURE_CONCENTRATION = 8.0
FACILITY_CAPTURE_MEAN = 0.88
FACILITY_CAPTURE_CONCENTRATION = 18.0

# Soft joint-CFR compatibility only: it does not change a reporting-delay
# estimate or place late notifications in the underreporting numerator.
CFR_MEDIAN = 0.47
CFR_LOG_SD = 0.32
MATURATION_WINDOW_DAYS = 28
RECENT_OUTCOMES_UNREALIZED_MIN = 0.0
RECENT_OUTCOMES_UNREALIZED_MAX = 0.75
RELATIVE_ARRIVAL_LOG_SD = 0.12

HEADER = [
    "forecast_date", "anchor_date", "country", "metric", "quantity",
    "lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20",
    "lo10", "median", "hi10", "hi20", "hi30", "hi40", "hi50", "hi60",
    "hi70", "hi80", "hi90",
]
PS = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50,
      0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95]


def expit(x):
    if x >= 0:
        return 1.0 / (1.0 + math.exp(-x))
    y = math.exp(x)
    return y / (1.0 + y)


def logit(x):
    return math.log(x / (1.0 - x))


def loguniform(rng, low, high):
    return math.exp(rng.uniform(math.log(low), math.log(high)))


def weighted_quantiles(values_and_weights, ps):
    ordered = sorted(values_and_weights, key=lambda x: x[0])
    values = [x[0] for x in ordered]
    cumulative = []
    total = 0.0
    for _, weight in ordered:
        total += weight
        cumulative.append(total)
    return [values[bisect_left(cumulative, p * total)] for p in ps], total


def read_anchor():
    rows = []
    with open(SERIES_PATH, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row["date"] <= FORECAST_DATE:
                rows.append(row)
    eligible = [r for r in rows if r["national_cumulative_confirmed_cases"] or r["national_cumulative_confirmed_deaths"]]
    anchor = max(eligible, key=lambda r: r["date"])
    anchor_date = anchor["date"]
    cases = int(anchor["national_cumulative_confirmed_cases"])
    deaths = int(anchor["national_cumulative_confirmed_deaths"])
    cutoff = date.fromisoformat(anchor_date).toordinal() - MATURATION_WINDOW_DAYS
    mature_rows = [r for r in rows if date.fromisoformat(r["date"]).toordinal() <= cutoff and r["national_cumulative_confirmed_cases"]]
    mature_cases = int(max(mature_rows, key=lambda r: r["date"])["national_cumulative_confirmed_cases"])
    return anchor_date, cases, deaths, mature_cases


def main():
    anchor_date, cases, deaths, mature_cases = read_anchor()
    rng = random.Random(SEED)
    case_weighted, death_weighted = [], []
    apparent_cfr = deaths / cases
    recent_fraction = (cases - mature_cases) / cases
    alpha_s = REPORTED_COMMUNITY_SHARE * COMMUNITY_SHARE_CONCENTRATION
    beta_s = (1 - REPORTED_COMMUNITY_SHARE) * COMMUNITY_SHARE_CONCENTRATION
    alpha_com = COMMUNITY_CAPTURE_MEAN * COMMUNITY_CAPTURE_CONCENTRATION
    beta_com = (1 - COMMUNITY_CAPTURE_MEAN) * COMMUNITY_CAPTURE_CONCENTRATION
    alpha_fac = FACILITY_CAPTURE_MEAN * FACILITY_CAPTURE_CONCENTRATION
    beta_fac = (1 - FACILITY_CAPTURE_MEAN) * FACILITY_CAPTURE_CONCENTRATION

    for _ in range(N_DRAWS):
        selector = rng.random()
        if selector < COP_WEIGHT:
            base_factor = loguniform(rng, COP_FACTOR_LOW, COP_FACTOR_HIGH)
        elif selector < COP_WEIGHT + WHO_EARLY_WEIGHT:
            base_factor = rng.uniform(WHO_EARLY_FACTOR_LOW, WHO_EARLY_FACTOR_HIGH)
        else:
            base_factor = loguniform(rng, EPISTORM_FACTOR_LOW, EPISTORM_FACTOR_HIGH)
        r_case = expit(logit(1.0 / base_factor) + rng.gauss(0.0, CASE_LOGIT_SD))

        reported_community_share = rng.betavariate(alpha_s, beta_s)
        r_community = rng.betavariate(alpha_com, beta_com)
        r_facility = rng.betavariate(alpha_fac, beta_fac)
        r_death = 1.0 / (reported_community_share / r_community + (1.0 - reported_community_share) / r_facility)

        # Nuisance terms prevent delayed outcomes / count reconciliation from
        # being labelled permanent missingness.
        unrealized = rng.uniform(RECENT_OUTCOMES_UNREALIZED_MIN, RECENT_OUTCOMES_UNREALIZED_MAX)
        maturation = 1.0 - recent_fraction * unrealized
        relative_arrival = math.exp(rng.gauss(0.0, RELATIVE_ARRIVAL_LOG_SD))
        implied_true_cfr = apparent_cfr * r_case / (r_death * maturation * relative_arrival)
        if implied_true_cfr >= 1.0:
            weight = 0.0
        else:
            weight = math.exp(-0.5 * (math.log(implied_true_cfr / CFR_MEDIAN) / CFR_LOG_SD) ** 2)
        case_weighted.append((r_case, weight))
        death_weighted.append((r_death, weight))

    q_case, total_weight = weighted_quantiles(case_weighted, PS)
    q_death, _ = weighted_quantiles(death_weighted, PS)
    reports = {"cases": q_case, "deaths": q_death}
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(HEADER)
        for metric, q_report in reports.items():
            q_under = [1.0 - x for x in reversed(q_report)]
            q_factor = [1.0 / x for x in reversed(q_report)]
            for quantity, quantiles, decimals in [
                ("reporting_rate", q_report, 3),
                ("underreporting_rate", q_under, 3),
                ("underreporting_factor", q_factor, 2),
            ]:
                writer.writerow([FORECAST_DATE, anchor_date, "DRC", metric, quantity] + [f"{x:.{decimals}f}" for x in quantiles])

    # Strict unrounded invariants, including the requested monotone transforms.
    for q_report in reports.values():
        q_under = [1.0 - x for x in reversed(q_report)]
        q_factor = [1.0 / x for x in reversed(q_report)]
        assert all(0.0 < x <= 1.0 for x in q_report)
        assert all(0.0 <= x < 1.0 for x in q_under)
        assert all(x >= 1.0 for x in q_factor)
        assert q_report == sorted(q_report) and q_under == sorted(q_under) and q_factor == sorted(q_factor)
        assert all(abs(q_under[i] - (1.0 - q_report[-1-i])) < 1e-12 for i in range(len(PS)))
        assert all(abs(q_factor[i] - (1.0 / q_report[-1-i])) < 1e-12 for i in range(len(PS)))
    with open(OUT_PATH, newline="", encoding="utf-8") as f:
        assert next(csv.reader(f)) == HEADER
        assert sum(1 for _ in f) == 6

    audit = {
        "forecast_date": FORECAST_DATE, "issue_time": ISSUE_TIME, "seed": SEED,
        "n_draws": N_DRAWS, "anchor_date": anchor_date, "confirmed_cases": cases,
        "confirmed_deaths": deaths, "mature_cases_28d_proxy": mature_cases,
        "apparent_cfr": apparent_cfr, "recent_fraction": recent_fraction,
        "effective_weighted_draws": total_weight,
        "parameters": {k: v for k, v in globals().items() if k.isupper() and k not in {"HEADER", "PS", "OUT_PATH", "AUDIT_PATH", "SERIES_PATH"}},
        "reporting_quantiles": {metric: dict(zip(PS, values)) for metric, values in reports.items()},
        "validation": "passed",
    }
    with open(AUDIT_PATH, "w", encoding="utf-8") as f:
        json.dump(audit, f, indent=2, sort_keys=True)


if __name__ == "__main__":
    main()
