"""Generate the 2026-10-27 DRC permanent-underreporting nowcast.

The program intentionally models eventual confirmation, not report delay.  All
numeric outbreak inputs are read from data/processed/DRC_numerical_data_daily.csv.
It writes the required CSV and a machine-readable audit used by the companion
reasoning note.  Python standard library only.
"""
import csv
import json
import math
import random
from bisect import bisect_left
from datetime import date, timedelta
from pathlib import Path

FORECAST_DATE = "2026-10-27"
ISSUE_CUTOFF = "2026-10-27T00:39:54Z"
COUNTRY = "DRC"
N_DRAWS = 500_000
SEED = 20261027
ROOT = Path(__file__).resolve().parents[2]
SERIES = ROOT / "data/processed/DRC_numerical_data_daily.csv"
OUTPUT = ROOT / "forecasts/underreporting/2026-10-27_full.csv"
AUDIT = ROOT / "reasoning/code/2026-10-27_underreporting-audit.json"

# Judgment parameters.  They are elicitation inputs, not measured capture rates.
P = {
    # Competing population-size evidence: WHO's older 3--4x triangulation and
    # the newer beta multi-model synthesis (1.6--3.3x).  The newer synthesis is
    # more timely but estimates infections, so it receives only 55% weight.
    "who_factor_low": 3.0,
    "who_factor_high": 4.0,
    "cop_factor_low": 1.6,
    "cop_factor_high": 3.3,
    "cop_evidence_weight": 0.55,
    "case_logit_sd": 0.45,
    # Reported community-death mix, and elicited capture distributions by
    # location.  Concentrations control uncertainty, not sample sizes.
    "reported_community_share": 0.67,
    "community_share_concentration": 20.0,
    "community_capture_mean": 0.38,
    "community_capture_concentration": 8.0,
    "facility_capture_mean": 0.88,
    "facility_capture_concentration": 18.0,
    # CFR compatibility only: allows unobserved outcomes among recent cases and
    # relative arrival/reconciliation differences without treating either as
    # permanent missingness.  The broad centre is informed by the current
    # multi-model synthesis' estimated true CFR, not a clinical benchmark.
    "cfr_median": 0.47,
    "cfr_log_sd": 0.32,
    "maturation_window_days": 28,
    "recent_outcomes_unrealized_min": 0.0,
    "recent_outcomes_unrealized_max": 0.75,
    "relative_arrival_log_sd": 0.12,
}

HEADER = [
    "forecast_date", "anchor_date", "country", "metric", "quantity",
    "lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20",
    "lo10", "median", "hi10", "hi20", "hi30", "hi40", "hi50", "hi60",
    "hi70", "hi80", "hi90",
]
PROBS = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50,
         0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95]


def logit(x):
    return math.log(x / (1.0 - x))


def expit(x):
    return 1.0 / (1.0 + math.exp(-x))


def beta_parameters(mean, concentration):
    return mean * concentration, (1.0 - mean) * concentration


def read_anchor():
    cutoff_date = date.fromisoformat(ISSUE_CUTOFF[:10])
    rows = []
    with SERIES.open(newline="") as f:
        for row in csv.DictReader(f):
            d = date.fromisoformat(row["date"])
            if d <= cutoff_date:
                cases = row["national_cumulative_confirmed_cases"]
                deaths = row["national_cumulative_confirmed_deaths"]
                if cases or deaths:
                    rows.append((d, int(cases) if cases else None,
                                 int(deaths) if deaths else None))
    anchor_date, cases, deaths = max(rows, key=lambda x: x[0])
    if cases is None or deaths is None:
        raise ValueError("latest anchor needs both confirmed cases and deaths")
    prior_target = anchor_date - timedelta(days=P["maturation_window_days"])
    earlier = [r for r in rows if r[0] <= prior_target and r[1] is not None]
    if not earlier:
        raise ValueError("no case count available before maturation proxy date")
    proxy_date, proxy_cases, _ = max(earlier, key=lambda x: x[0])
    return anchor_date, cases, deaths, proxy_date, proxy_cases


def weighted_quantile(sorted_pairs, probability, total_weight):
    target = probability * total_weight
    cumulative = 0.0
    for value, weight in sorted_pairs:
        cumulative += weight
        if cumulative >= target:
            return value
    return sorted_pairs[-1][0]


def transformed_quantiles(reporting_quantiles):
    # Q_{1-R}(p) = 1-Q_R(1-p), Q_{1/R}(p) = 1/Q_R(1-p).
    under = [1.0 - x for x in reversed(reporting_quantiles)]
    factor = [1.0 / x for x in reversed(reporting_quantiles)]
    return under, factor


def format_values(values, decimals):
    return [f"{x:.{decimals}f}" for x in values]


def validate(reporting, under, factor, rows):
    assert len(rows) == 3
    assert HEADER == list(rows[0].keys())
    for q in (reporting, under, factor):
        assert all(q[i] <= q[i + 1] for i in range(len(q) - 1))
    for r, u, f in zip(reporting, reversed(under), reversed(factor)):
        assert abs(u - (1 - r)) < 1e-12
        assert abs(f - (1 / r)) < 1e-12
    assert all(0 < x <= 1 for x in reporting)
    assert all(0 <= x < 1 for x in under)
    assert all(x >= 1 for x in factor)


def main():
    anchor_date, cases, deaths, proxy_date, proxy_cases = read_anchor()
    apparent_cfr = deaths / cases
    recent_fraction = (cases - proxy_cases) / cases
    rng = random.Random(SEED)
    cs_a, cs_b = beta_parameters(P["reported_community_share"], P["community_share_concentration"])
    cc_a, cc_b = beta_parameters(P["community_capture_mean"], P["community_capture_concentration"])
    fc_a, fc_b = beta_parameters(P["facility_capture_mean"], P["facility_capture_concentration"])
    case_draws, death_draws, weights = [], [], []
    for _ in range(N_DRAWS):
        if rng.random() < P["cop_evidence_weight"]:
            # log-uniform gives neither endpoint privileged weight on factor scale
            factor0 = math.exp(rng.uniform(math.log(P["cop_factor_low"]), math.log(P["cop_factor_high"])))
        else:
            factor0 = rng.uniform(P["who_factor_low"], P["who_factor_high"])
        r_case = expit(logit(1.0 / factor0) + rng.gauss(0.0, P["case_logit_sd"]))
        share = rng.betavariate(cs_a, cs_b)
        r_community = rng.betavariate(cc_a, cc_b)
        r_facility = rng.betavariate(fc_a, fc_b)
        # Share is among reported deaths, hence this harmonic reconstruction.
        r_death = 1.0 / (share / r_community + (1.0 - share) / r_facility)
        unrealized = rng.uniform(P["recent_outcomes_unrealized_min"], P["recent_outcomes_unrealized_max"])
        maturation = 1.0 - recent_fraction * unrealized
        relative_arrival = math.exp(rng.gauss(0.0, P["relative_arrival_log_sd"]))
        implied_cfr = apparent_cfr * r_case / (r_death * maturation * relative_arrival)
        # A soft compatibility likelihood prevents apparent CFR and reporting
        # distributions from being combined incoherently.  It is not a case/death
        # delay correction and does not alter their definition as eventual rates.
        if implied_cfr >= 1.0:
            weight = 0.0
        else:
            z = math.log(implied_cfr / P["cfr_median"]) / P["cfr_log_sd"]
            weight = math.exp(-0.5 * z * z)
        case_draws.append(r_case)
        death_draws.append(r_death)
        weights.append(weight)
    total_weight = sum(weights)
    case_q = [weighted_quantile(sorted(zip(case_draws, weights)), p, total_weight) for p in PROBS]
    death_q = [weighted_quantile(sorted(zip(death_draws, weights)), p, total_weight) for p in PROBS]
    all_quantiles = {}
    for metric, r_q in (("cases", case_q), ("deaths", death_q)):
        u_q, f_q = transformed_quantiles(r_q)
        all_quantiles[metric] = {"reporting_rate": r_q, "underreporting_rate": u_q,
                                 "underreporting_factor": f_q}
    rows = []
    for metric in ("cases", "deaths"):
        for quantity in ("reporting_rate", "underreporting_rate", "underreporting_factor"):
            decimals = 2 if quantity == "underreporting_factor" else 3
            values = format_values(all_quantiles[metric][quantity], decimals)
            row = dict(zip(HEADER, [FORECAST_DATE, anchor_date.isoformat(), COUNTRY, metric, quantity] + values))
            rows.append(row)
    assert len(rows) == 6
    for metric in ("cases", "deaths"):
        validate(all_quantiles[metric]["reporting_rate"], all_quantiles[metric]["underreporting_rate"],
                 all_quantiles[metric]["underreporting_factor"], [r for r in rows if r["metric"] == metric])
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)
    audit = {
        "forecast_date": FORECAST_DATE, "issue_cutoff": ISSUE_CUTOFF, "seed": SEED,
        "n_draws": N_DRAWS, "series": str(SERIES.relative_to(ROOT)),
        "anchor_date": anchor_date.isoformat(), "confirmed_cases": cases,
        "confirmed_deaths": deaths, "apparent_cfr": apparent_cfr,
        "maturation_proxy_date": proxy_date.isoformat(), "maturation_proxy_cases": proxy_cases,
        "recent_case_fraction": recent_fraction, "parameters": P,
        "effective_weighted_draws": total_weight,
        "reporting_quantiles": {"cases": case_q, "deaths": death_q},
        "all_quantiles": all_quantiles,
        "validation": "passed",
    }
    AUDIT.write_text(json.dumps(audit, indent=2) + "\n")
    print(json.dumps(audit, indent=2))


if __name__ == "__main__":
    main()
