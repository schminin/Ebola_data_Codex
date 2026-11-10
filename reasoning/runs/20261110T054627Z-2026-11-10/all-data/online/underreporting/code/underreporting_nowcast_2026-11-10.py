#!/usr/bin/env python3
"""Generate the 2026-11-10 DRC BDBV permanent-underreporting nowcast.

Only the standard library is used. Current-outbreak case/death inputs are read
from data/processed/DRC_numerical_data_daily.csv. All other numerical choices
are named below and documented in the associated reasoning note.
"""

from __future__ import annotations

import csv
import datetime as dt
import json
import math
import random
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
INPUT = ROOT / "data/processed/DRC_numerical_data_daily.csv"
OUTPUT = ROOT / "forecasts/underreporting/2026-11-10_full.csv"
AUDIT = ROOT / "reasoning/code/2026-11-10_underreporting-audit.json"

FORECAST_DATE = "2026-11-10"
ISSUE_TIME = "2026-11-10T06:09:12Z"
COUNTRY = "DRC"
SEED = 20261110
N_DRAWS = 400_000

# Case-reporting prior: a mixture of three explicit evidence scenarios.
# The first two are based on published outbreak-size syntheses; the third is a
# conservative symptomatic-case/ascertainment scenario used because infection
# multipliers do not exactly equal this task's onset-defined case target.
ABBOTT_FACTOR_LOW = 1.6
ABBOTT_FACTOR_HIGH = 3.3
ABBOTT_WEIGHT = 0.55
WHO_AUGUST_FACTOR_LOW = 3.0
WHO_AUGUST_FACTOR_HIGH = 4.0
WHO_AUGUST_WEIGHT = 0.25
CONSERVATIVE_FACTOR_LOW = 1.25
CONSERVATIVE_FACTOR_HIGH = 2.0
CONSERVATIVE_WEIGHT = 0.20
CASE_RESIDUAL_LOGIT_SD = 0.42
# Small evidence update for below-target contact follow-up, interrupted
# surveillance, and incomplete listing. This is an elicited shift, not an
# inversion of the 86% follow-up statistic.
RECENT_SURVEILLANCE_LOGIT_SHIFT = -0.06

# Death-reporting construction. COMMUNITY_SHARE is the share among *reported*
# deaths, so the total death reporting rate is the harmonic mixture below.
COMMUNITY_SHARE_MEAN = 0.649
COMMUNITY_SHARE_CONCENTRATION = 24.0
COMMUNITY_CAPTURE_MEAN = 0.34
COMMUNITY_CAPTURE_CONCENTRATION = 8.0
FACILITY_CAPTURE_MEAN = 0.88
FACILITY_CAPTURE_CONCENTRATION = 18.0

# Weak compatibility check against apparent CFR after allowing unfinished
# outcomes and relative reconciliation/arrival differences. These nuisance
# terms affect weights only and are not reporting-delay estimates.
TRUE_CFR_MEDIAN = 0.47
TRUE_CFR_LOG_SD = 0.25
MATURATION_WINDOW_DAYS = 28
RECENT_OUTCOMES_UNREALIZED_MIN = 0.0
RECENT_OUTCOMES_UNREALIZED_MAX = 0.75
RELATIVE_ARRIVAL_LOG_SD = 0.12

HEADER = [
    "forecast_date", "anchor_date", "country", "metric", "quantity",
    "lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10",
    "median",
    "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90",
]
LABELS = HEADER[5:]
PROBS = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45,
         0.50,
         0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95]


def parse_optional_int(value: str) -> int | None:
    return int(value) if value.strip() else None


def read_anchor() -> tuple[dt.date, int, int, dt.date, int]:
    cutoff_date = dt.date.fromisoformat(ISSUE_TIME[:10])
    rows = []
    with INPUT.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            date = dt.date.fromisoformat(row["date"])
            if row["nom"] != COUNTRY or date > cutoff_date:
                continue
            rows.append({
                "date": date,
                "cases": parse_optional_int(row["national_cumulative_confirmed_cases"]),
                "deaths": parse_optional_int(row["national_cumulative_confirmed_deaths"]),
            })
    eligible = [r for r in rows if r["cases"] is not None or r["deaths"] is not None]
    anchor_date = max(r["date"] for r in eligible)
    anchor_cases = max(
        (r for r in rows if r["date"] <= anchor_date and r["cases"] is not None),
        key=lambda r: r["date"],
    )["cases"]
    anchor_deaths = max(
        (r for r in rows if r["date"] <= anchor_date and r["deaths"] is not None),
        key=lambda r: r["date"],
    )["deaths"]
    maturation_date = anchor_date - dt.timedelta(days=MATURATION_WINDOW_DAYS)
    mature_row = max(
        (r for r in rows if r["date"] <= maturation_date and r["cases"] is not None),
        key=lambda r: r["date"],
    )
    return anchor_date, anchor_cases, anchor_deaths, mature_row["date"], mature_row["cases"]


def logit(x: float) -> float:
    return math.log(x / (1.0 - x))


def expit(x: float) -> float:
    if x >= 0:
        z = math.exp(-x)
        return 1.0 / (1.0 + z)
    z = math.exp(x)
    return z / (1.0 + z)


def log_uniform(rng: random.Random, low: float, high: float) -> float:
    return math.exp(rng.uniform(math.log(low), math.log(high)))


def weighted_quantiles(values: list[float], weights: list[float], probs: list[float]) -> list[float]:
    pairs = sorted(zip(values, weights), key=lambda pair: pair[0])
    total = math.fsum(weights)
    targets = [p * total for p in probs]
    answer = []
    cumulative = 0.0
    target_index = 0
    for value, weight in pairs:
        cumulative += weight
        while target_index < len(targets) and cumulative >= targets[target_index]:
            answer.append(value)
            target_index += 1
        if target_index == len(targets):
            break
    if len(answer) != len(probs):
        answer.extend([pairs[-1][0]] * (len(probs) - len(answer)))
    return answer


def fmt(quantity: str, value: float) -> str:
    return f"{value:.2f}" if quantity == "underreporting_factor" else f"{value:.3f}"


def main() -> None:
    anchor_date, anchor_cases, anchor_deaths, mature_date, mature_cases = read_anchor()
    apparent_cfr = anchor_deaths / anchor_cases
    recent_fraction = (anchor_cases - mature_cases) / anchor_cases

    rng = random.Random(SEED)
    case_rates: list[float] = []
    death_rates: list[float] = []
    weights: list[float] = []
    component_counts = {"abbott": 0, "who_august": 0, "conservative": 0}

    for _ in range(N_DRAWS):
        selector = rng.random()
        if selector < ABBOTT_WEIGHT:
            factor = log_uniform(rng, ABBOTT_FACTOR_LOW, ABBOTT_FACTOR_HIGH)
            component_counts["abbott"] += 1
        elif selector < ABBOTT_WEIGHT + WHO_AUGUST_WEIGHT:
            factor = rng.uniform(WHO_AUGUST_FACTOR_LOW, WHO_AUGUST_FACTOR_HIGH)
            component_counts["who_august"] += 1
        else:
            factor = log_uniform(rng, CONSERVATIVE_FACTOR_LOW, CONSERVATIVE_FACTOR_HIGH)
            component_counts["conservative"] += 1

        case_rate = expit(
            logit(1.0 / factor)
            + RECENT_SURVEILLANCE_LOGIT_SHIFT
            + rng.gauss(0.0, CASE_RESIDUAL_LOGIT_SD)
        )

        community_share = rng.betavariate(
            COMMUNITY_SHARE_MEAN * COMMUNITY_SHARE_CONCENTRATION,
            (1.0 - COMMUNITY_SHARE_MEAN) * COMMUNITY_SHARE_CONCENTRATION,
        )
        community_capture = rng.betavariate(
            COMMUNITY_CAPTURE_MEAN * COMMUNITY_CAPTURE_CONCENTRATION,
            (1.0 - COMMUNITY_CAPTURE_MEAN) * COMMUNITY_CAPTURE_CONCENTRATION,
        )
        facility_capture = rng.betavariate(
            FACILITY_CAPTURE_MEAN * FACILITY_CAPTURE_CONCENTRATION,
            (1.0 - FACILITY_CAPTURE_MEAN) * FACILITY_CAPTURE_CONCENTRATION,
        )
        death_rate = 1.0 / (
            community_share / community_capture
            + (1.0 - community_share) / facility_capture
        )

        unrealized = rng.uniform(RECENT_OUTCOMES_UNREALIZED_MIN, RECENT_OUTCOMES_UNREALIZED_MAX)
        maturation = 1.0 - recent_fraction * unrealized
        relative_arrival = math.exp(rng.gauss(0.0, RELATIVE_ARRIVAL_LOG_SD))
        implied_true_cfr = apparent_cfr * case_rate / (death_rate * maturation * relative_arrival)
        if implied_true_cfr >= 1.0:
            weight = 0.0
        else:
            z = math.log(implied_true_cfr / TRUE_CFR_MEDIAN) / TRUE_CFR_LOG_SD
            weight = math.exp(-0.5 * z * z)

        case_rates.append(case_rate)
        death_rates.append(death_rate)
        weights.append(weight)

    exact: dict[str, dict[str, list[float]]] = {}
    rows: list[dict[str, str]] = []
    for metric, reporting_draws in (("cases", case_rates), ("deaths", death_rates)):
        reporting_q = weighted_quantiles(reporting_draws, weights, PROBS)
        # All quantities are exact monotone transforms of the same reporting
        # distribution. Bounds swap because the latter two transforms decrease.
        under_q = [1.0 - reporting_q[-1 - i] for i in range(len(reporting_q))]
        factor_q = [1.0 / reporting_q[-1 - i] for i in range(len(reporting_q))]
        exact[metric] = {
            "reporting_rate": reporting_q,
            "underreporting_rate": under_q,
            "underreporting_factor": factor_q,
        }
        for quantity in ("reporting_rate", "underreporting_rate", "underreporting_factor"):
            values = exact[metric][quantity]
            row = {
                "forecast_date": FORECAST_DATE,
                "anchor_date": anchor_date.isoformat(),
                "country": COUNTRY,
                "metric": metric,
                "quantity": quantity,
            }
            row.update({label: fmt(quantity, value) for label, value in zip(LABELS, values)})
            rows.append(row)

    # Self-checks on unrounded values and the required schema.
    assert len(rows) == 6 and list(rows[0]) == HEADER
    assert all(row["country"] == "DRC" for row in rows)
    for metric in ("cases", "deaths"):
        report = exact[metric]["reporting_rate"]
        under = exact[metric]["underreporting_rate"]
        factor = exact[metric]["underreporting_factor"]
        assert all(0.0 < x <= 1.0 for x in report)
        assert all(0.0 <= x < 1.0 for x in under)
        assert all(x >= 1.0 for x in factor)
        assert report == sorted(report) and under == sorted(under) and factor == sorted(factor)
        for i in range(len(PROBS)):
            opposite = len(PROBS) - 1 - i
            assert math.isclose(under[i], 1.0 - report[opposite], rel_tol=0.0, abs_tol=1e-14)
            assert math.isclose(factor[i], 1.0 / report[opposite], rel_tol=0.0, abs_tol=1e-14)

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=HEADER, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    parameters = {
        name: value for name, value in globals().items()
        if name in {
            "SEED", "N_DRAWS", "ABBOTT_FACTOR_LOW", "ABBOTT_FACTOR_HIGH", "ABBOTT_WEIGHT",
            "WHO_AUGUST_FACTOR_LOW", "WHO_AUGUST_FACTOR_HIGH", "WHO_AUGUST_WEIGHT",
            "CONSERVATIVE_FACTOR_LOW", "CONSERVATIVE_FACTOR_HIGH", "CONSERVATIVE_WEIGHT",
            "CASE_RESIDUAL_LOGIT_SD", "RECENT_SURVEILLANCE_LOGIT_SHIFT",
            "COMMUNITY_SHARE_MEAN", "COMMUNITY_SHARE_CONCENTRATION",
            "COMMUNITY_CAPTURE_MEAN", "COMMUNITY_CAPTURE_CONCENTRATION",
            "FACILITY_CAPTURE_MEAN", "FACILITY_CAPTURE_CONCENTRATION",
            "TRUE_CFR_MEDIAN", "TRUE_CFR_LOG_SD", "MATURATION_WINDOW_DAYS",
            "RECENT_OUTCOMES_UNREALIZED_MIN", "RECENT_OUTCOMES_UNREALIZED_MAX",
            "RELATIVE_ARRIVAL_LOG_SD",
        }
    }
    audit = {
        "forecast_date": FORECAST_DATE,
        "issue_time": ISSUE_TIME,
        "input": str(INPUT.relative_to(ROOT)),
        "output": str(OUTPUT.relative_to(ROOT)),
        "anchor": {
            "date": anchor_date.isoformat(),
            "confirmed_cases": anchor_cases,
            "confirmed_deaths": anchor_deaths,
            "apparent_cfr": apparent_cfr,
            "maturation_proxy_date": mature_date.isoformat(),
            "maturation_proxy_cases": mature_cases,
            "recent_fraction": recent_fraction,
        },
        "parameters": parameters,
        "component_counts": component_counts,
        "effective_weight": math.fsum(weights),
        "exact_quantiles": exact,
        "implied_totals_at_reporting_median": {
            "cases": anchor_cases / exact["cases"]["reporting_rate"][9],
            "deaths": anchor_deaths / exact["deaths"]["reporting_rate"][9],
        },
        "validation": {
            "passed": True,
            "rows": len(rows),
            "columns": len(HEADER),
            "same_distribution_transforms_checked_unrounded": True,
            "ordering_checked_unrounded": True,
            "range_checked_unrounded": True,
        },
    }
    AUDIT.parent.mkdir(parents=True, exist_ok=True)
    with AUDIT.open("w", encoding="utf-8") as handle:
        json.dump(audit, handle, indent=2, sort_keys=True)
        handle.write("\n")


if __name__ == "__main__":
    main()
