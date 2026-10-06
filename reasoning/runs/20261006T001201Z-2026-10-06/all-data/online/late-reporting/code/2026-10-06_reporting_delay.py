#!/usr/bin/env python3
"""Build the 2026-10-06 DRC reporting-delay/backfill forecast.

This script uses only the Python standard library.  It treats every modeled event
as eventually reported and therefore has no never-reported probability mass.
"""

from __future__ import annotations

import csv
import datetime as dt
import hashlib
import json
import math
import random
from pathlib import Path


FORECAST_DATE = dt.date(2026, 10, 6)
ISSUE_TIME = "2026-10-06T14:39:38Z"
COUNTRY = "DRC"
INPUT_CSV = Path("data/processed/DRC_numerical_data_daily.csv")
OUTPUT_DIR = Path("forecasts/future_underreporting")
AUDIT_DIR = Path("reasoning")
N_DRAWS = 100_000
SEEDS = {"cases": 20261006, "deaths": 20261007}

# Each delay is an exponential mixture.  These are judgment parameters, not
# fitted estimates.  Means are in days and slow_weight is the eventually
# reported share in the persistent-delay stream.
PARAMS = {
    "cases": {
        "routine_mean_days": 5.5,
        "slow_mean_days": 23.0,
        "slow_weight": 0.32,
        "duration_log_sd": 0.60,
        "slow_excess_log_sd": 0.42,
    },
    "deaths": {
        "routine_mean_days": 9.0,
        "slow_mean_days": 32.0,
        "slow_weight": 0.43,
        "duration_log_sd": 0.65,
        "slow_excess_log_sd": 0.47,
    },
}

# Dependence/within-week judgments shared by both metrics.
WEIGHT_CONGESTION_LOGIT_LOADING = 0.65
WEIGHT_INDEPENDENT_LOGIT_SD = 0.45
OCCURRENCE_WEEK_LOG_GROWTH_MEAN = 0.0
OCCURRENCE_WEEK_LOG_GROWTH_SD = 0.35

HEADER = [
    "forecast_date", "anchor_date", "current_week_ending", "country",
    "metric", "quantity", "horizon", "horizon_week_ending",
    "lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20",
    "lo10", "median", "hi10", "hi20", "hi30", "hi40", "hi50", "hi60",
    "hi70", "hi80", "hi90",
]
PROBS = [i / 100 for i in range(5, 100, 5)]
QCOLS = HEADER[8:]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def latest_sunday(day: dt.date) -> dt.date:
    return day - dt.timedelta(days=(day.weekday() + 1) % 7)


def choose_suffix() -> tuple[str, Path, Path]:
    version = 1
    while True:
        suffix = "" if version == 1 else f"_v{version}"
        csv_path = OUTPUT_DIR / f"{FORECAST_DATE.isoformat()}_full{suffix}.csv"
        audit_path = AUDIT_DIR / f"{FORECAST_DATE.isoformat()}_reporting-delay-audit{suffix}.json"
        reasoning_path = AUDIT_DIR / f"{FORECAST_DATE.isoformat()}_future-underreporting-full{suffix}.md"
        if not csv_path.exists() and not audit_path.exists() and not reasoning_path.exists():
            return suffix, csv_path, audit_path
        version += 1


def read_reference_series() -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    with INPUT_CSV.open(newline="", encoding="utf-8") as f:
        for raw in csv.DictReader(f):
            rows.append({
                "date": dt.date.fromisoformat(raw["date"]),
                "cases": int(raw["national_cumulative_confirmed_cases"])
                if raw["national_cumulative_confirmed_cases"] else None,
                "deaths": int(raw["national_cumulative_confirmed_deaths"])
                if raw["national_cumulative_confirmed_deaths"] else None,
            })
    eligible = [r for r in rows if r["date"] <= FORECAST_DATE and (r["cases"] is not None or r["deaths"] is not None)]
    if not eligible:
        raise ValueError("No eligible DRC reference-series observations")
    return eligible


def logistic(x: float) -> float:
    if x >= 0:
        return 1.0 / (1.0 + math.exp(-x))
    ex = math.exp(x)
    return ex / (1.0 + ex)


def logit(p: float) -> float:
    return math.log(p / (1.0 - p))


def jfun(x: float) -> float:
    """J(x)=(1-exp(-x))/x, evaluated stably near zero."""
    if abs(x) < 1e-9:
        return 1.0 - x / 2.0 + x * x / 6.0
    return -math.expm1(-x) / x


def survival(k: int, fast: float, slow: float, weight: float, growth: float) -> float:
    """Share unreported k weeks after the occurrence-week ending.

    Event ages at horizon 0 span 0..7 days.  Their density over age A is
    proportional to exp(-growth*A/7), allowing incidence to change within the
    occurrence week.  Delay survival is the exponential mixture.
    """
    normalizer = jfun(growth)
    fast_part = math.exp(-7.0 * k / fast) * jfun(7.0 / fast + growth) / normalizer
    slow_part = math.exp(-7.0 * k / slow) * jfun(7.0 / slow + growth) / normalizer
    return (1.0 - weight) * fast_part + weight * slow_part


def draw_scenarios(metric: str) -> tuple[dict[str, list[float]], dict[str, float]]:
    p = PARAMS[metric]
    rng = random.Random(SEEDS[metric])
    values = {"unreported_this_week": [], **{f"late_{k}": [] for k in range(1, 5)}, **{f"still_{k}": [] for k in range(1, 5)}}
    max_identity_error = 0.0

    for _ in range(N_DRAWS):
        congestion = rng.gauss(0.0, 1.0)
        slow_extra = rng.gauss(0.0, 1.0)
        weight_extra = rng.gauss(0.0, 1.0)
        growth_extra = rng.gauss(0.0, 1.0)

        common_scale = math.exp(p["duration_log_sd"] * congestion)
        fast = p["routine_mean_days"] * common_scale
        slow = fast + (
            (p["slow_mean_days"] - p["routine_mean_days"])
            * common_scale
            * math.exp(p["slow_excess_log_sd"] * slow_extra)
        )
        weight = logistic(
            logit(p["slow_weight"])
            + WEIGHT_CONGESTION_LOGIT_LOADING * congestion
            + WEIGHT_INDEPENDENT_LOGIT_SD * weight_extra
        )
        growth = OCCURRENCE_WEEK_LOG_GROWTH_MEAN + OCCURRENCE_WEEK_LOG_GROWTH_SD * growth_extra
        s = [survival(k, fast, slow, weight, growth) for k in range(5)]
        late = [s[k - 1] - s[k] for k in range(1, 5)]

        if not all(0.0 <= x <= 1.0 for x in s + late):
            raise AssertionError("Scenario fraction outside [0,1]")
        if any(s[k] > s[k - 1] + 1e-14 for k in range(1, 5)):
            raise AssertionError("Scenario survival is not monotone")
        identity_error = abs(s[0] - sum(late) - s[4])
        max_identity_error = max(max_identity_error, identity_error)

        values["unreported_this_week"].append(s[0])
        for k in range(1, 5):
            values[f"late_{k}"].append(late[k - 1])
            values[f"still_{k}"].append(s[k])

    return values, {"max_path_identity_error": max_identity_error}


def quantile(sorted_values: list[float], p: float) -> float:
    h = (len(sorted_values) - 1) * p
    lo = int(math.floor(h))
    hi = int(math.ceil(h))
    if lo == hi:
        return sorted_values[lo]
    return sorted_values[lo] + (h - lo) * (sorted_values[hi] - sorted_values[lo])


def all_quantiles(values: list[float]) -> list[float]:
    ordered = sorted(values)
    return [quantile(ordered, p) for p in PROBS]


def central_path(metric: str) -> dict[str, object]:
    p = PARAMS[metric]
    s = [
        survival(k, p["routine_mean_days"], p["slow_mean_days"], p["slow_weight"], OCCURRENCE_WEEK_LOG_GROWTH_MEAN)
        for k in range(5)
    ]
    pmf = [1.0 - s[0]] + [s[k - 1] - s[k] for k in range(1, 5)] + [s[4]]
    return {"survival_s0_to_s4": s, "pmf_on_time_late1_late2_late3_late4_after4": pmf}


def speed_sensitivity(metric: str) -> dict[str, dict[str, float]]:
    """Central-path sensitivity to halving or doubling both mean delays."""
    p = PARAMS[metric]
    out: dict[str, dict[str, float]] = {}
    for label, multiplier in (("half_means", 0.5), ("double_means", 2.0)):
        s = [
            survival(
                k,
                p["routine_mean_days"] * multiplier,
                p["slow_mean_days"] * multiplier,
                p["slow_weight"],
                OCCURRENCE_WEEK_LOG_GROWTH_MEAN,
            )
            for k in range(5)
        ]
        out[label] = {"unreported_this_week": s[0], "still_unreported_plus4": s[4]}
    return out


def metric_rows(metric: str, q: dict[str, list[float]], anchor_date: dt.date, week_end: dt.date) -> tuple[list[dict[str, str]], dict[str, list[float]]]:
    rows: list[dict[str, str]] = []
    full_precision: dict[str, list[float]] = {}

    def add(quantity: str, horizon: int, key: str) -> None:
        qs = all_quantiles(q[key])
        full_precision[f"{quantity}|{horizon}"] = qs
        row = {
            "forecast_date": FORECAST_DATE.isoformat(),
            "anchor_date": anchor_date.isoformat(),
            "current_week_ending": week_end.isoformat(),
            "country": COUNTRY,
            "metric": metric,
            "quantity": quantity,
            "horizon": "0" if horizon == 0 else f"+{horizon}",
            "horizon_week_ending": (week_end + dt.timedelta(days=7 * horizon)).isoformat(),
        }
        row.update({name: f"{value:.3f}" for name, value in zip(QCOLS, qs)})
        rows.append(row)

    add("unreported_this_week", 0, "unreported_this_week")
    for k in range(1, 5):
        add("late_report_fraction", k, f"late_{k}")
        add("still_unreported_fraction", k, f"still_{k}")
    return rows, full_precision


def validate_csv_rows(rows: list[dict[str, str]]) -> dict[str, object]:
    if len(rows) != 18:
        raise AssertionError(f"Expected 18 rows, found {len(rows)}")
    combos = {(r["metric"], r["quantity"], r["horizon"]) for r in rows}
    if len(combos) != 18:
        raise AssertionError("Duplicate metric/quantity/horizon rows")
    for r in rows:
        vals = [float(r[c]) for c in QCOLS]
        if not all(0.0 <= x <= 1.0 for x in vals):
            raise AssertionError("Serialized fraction outside [0,1]")
        if vals != sorted(vals):
            raise AssertionError("Serialized quantiles not ordered")
        if dt.date.fromisoformat(r["horizon_week_ending"]).weekday() != 6:
            raise AssertionError("Horizon week ending is not Sunday")

    for metric in PARAMS:
        unreported = next(r for r in rows if r["metric"] == metric and r["quantity"] == "unreported_this_week")
        still = [next(r for r in rows if r["metric"] == metric and r["quantity"] == "still_unreported_fraction" and r["horizon"] == f"+{k}") for k in range(1, 5)]
        for col in QCOLS:
            sequence = [float(unreported[col])] + [float(r[col]) for r in still]
            if any(sequence[i] < sequence[i + 1] for i in range(4)):
                raise AssertionError(f"Non-monotone still-unreported quantiles for {metric}/{col}")
    return {"row_count": 18, "distinct_combinations": 18, "serialized_checks_passed": True}


def main() -> None:
    series = read_reference_series()
    anchor_date = max(r["date"] for r in series)
    anchor = next(r for r in reversed(series) if r["date"] == anchor_date)
    week_end = latest_sunday(FORECAST_DATE)
    week_start = week_end - dt.timedelta(days=6)
    by_date = {r["date"]: r for r in series}

    # Report-date arithmetic used only as evidence/context, never as a fitted
    # occurrence-to-report triangle.
    prior_sunday = week_start - dt.timedelta(days=1)
    observed_days = (anchor_date - week_start).days + 1
    partial_additions = {
        metric: anchor[metric] - by_date[prior_sunday][metric]
        for metric in ("cases", "deaths")
    }
    context_scale = {
        metric: partial_additions[metric] * 7.0 / observed_days
        for metric in ("cases", "deaths")
    }

    all_rows: list[dict[str, str]] = []
    audit_metrics: dict[str, object] = {}
    path_checks: dict[str, object] = {}
    for metric in ("cases", "deaths"):
        scenarios, checks = draw_scenarios(metric)
        rows, qfull = metric_rows(metric, scenarios, anchor_date, week_end)
        all_rows.extend(rows)
        central = central_path(metric)
        central_counts = [context_scale[metric] * x for x in central["pmf_on_time_late1_late2_late3_late4_after4"]]
        median_identity_discrepancies = {}
        median = lambda key: qfull[key][9]
        for k in range(1, 5):
            discrepancy = (
                median("unreported_this_week|0")
                - sum(median(f"late_report_fraction|{j}") for j in range(1, k + 1))
                - median(f"still_unreported_fraction|{k}")
            )
            median_identity_discrepancies[f"plus_{k}"] = discrepancy
        if max(abs(x) for x in median_identity_discrepancies.values()) > 0.05:
            raise AssertionError("Marginal-median identity discrepancy exceeds 0.05")
        audit_metrics[metric] = {
            "seed": SEEDS[metric],
            "parameters": PARAMS[metric],
            "quantiles_full_precision": qfull,
            "central_parameter_path": central,
            "contextual_eventual_cohort_scale": context_scale[metric],
            "central_parameter_counts_on_time_late1_late2_late3_late4_after4": central_counts,
            "speed_sensitivity": speed_sensitivity(metric),
            "marginal_median_identity_discrepancies": median_identity_discrepancies,
            "median_initially_missing_recovered_by_plus2": quantile(
                sorted((scenarios["unreported_this_week"][i] - scenarios["still_2"][i]) / scenarios["unreported_this_week"][i] for i in range(N_DRAWS)),
                0.5,
            ),
        }
        path_checks[metric] = checks

    validation = validate_csv_rows(all_rows)
    suffix, csv_path, audit_path = choose_suffix()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER, lineterminator="\n")
        writer.writeheader()
        writer.writerows(all_rows)

    # Verify the exact serialized header and record count after writing.
    with csv_path.open(newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        serialized = list(reader)
    if serialized[0] != HEADER or len(serialized) != 19:
        raise AssertionError("Serialized CSV header or row count mismatch")

    audit = {
        "forecast_date": FORECAST_DATE.isoformat(),
        "issue_time": ISSUE_TIME,
        "suffix": suffix,
        "csv_path": str(csv_path),
        "input_csv": str(INPUT_CSV),
        "input_sha256": sha256(INPUT_CSV),
        "csv_sha256": sha256(csv_path),
        "anchor_date": anchor_date.isoformat(),
        "anchor": {"cases": anchor["cases"], "deaths": anchor["deaths"]},
        "current_week_start": week_start.isoformat(),
        "current_week_ending": week_end.isoformat(),
        "observed_report_days_in_current_week": observed_days,
        "current_partial_report_date_additions": partial_additions,
        "context_scale_assumption": "partial current report-date additions multiplied by 7/observed_days; illustrative only",
        "shared_parameters": {
            "weight_congestion_logit_loading": WEIGHT_CONGESTION_LOGIT_LOADING,
            "weight_independent_logit_sd": WEIGHT_INDEPENDENT_LOGIT_SD,
            "occurrence_week_log_growth_mean": OCCURRENCE_WEEK_LOG_GROWTH_MEAN,
            "occurrence_week_log_growth_sd": OCCURRENCE_WEEK_LOG_GROWTH_SD,
        },
        "n_draws_per_metric": N_DRAWS,
        "metrics": audit_metrics,
        "validation": {**validation, "path_checks": path_checks},
    }
    with audit_path.open("w", encoding="utf-8") as f:
        json.dump(audit, f, indent=2, sort_keys=True)
        f.write("\n")
    print(csv_path)
    print(audit_path)


if __name__ == "__main__":
    main()
