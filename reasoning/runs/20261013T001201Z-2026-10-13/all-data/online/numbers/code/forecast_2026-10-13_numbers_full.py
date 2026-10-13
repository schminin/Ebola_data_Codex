#!/usr/bin/env python3
"""Generate the 2026-10-13 DRC reported-count forecast and diagnostics.

The script uses only the repository national confirmed-count series for numerical
inputs.  All forecast choices are named in PARAMS below.  It requires only the
Python standard library and deliberately writes a new version rather than
overwriting an existing forecast artifact.
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
import random
from datetime import date, timedelta
from pathlib import Path
from statistics import NormalDist


ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = ROOT / "data/processed/DRC_numerical_data_daily.csv"
FORECAST_DATE = date(2026, 10, 13)
ISSUE_TIME = "2026-10-13T00:38:29Z"

PARAMS = {
    "seed": 20261013,
    "paths": 200_000,
    "week_days": 7,
    "history_weeks": 4,
    "latest_week_level_weight": 0.75,
    "short_growth_weight": 0.50,
    "growth_shrinkage": 0.50,
    "growth_damping_per_week": 0.80,
    "calibration_first_anchor": "2026-08-08",
    "calibration_anchor_step_days": 7,
    "minimum_count_for_log": 0.5,
    "minimum_log_sd": {"cases": 0.25, "deaths": 0.27},
    "log_sd_floor_step": 0.08,
    "calibration_rmse_inflation": 1.15,
    "persistent_variance_fraction": 0.65,
    "cross_metric_normal_correlation": 0.60,
    "increment_rounding": "floor(x + 0.5)",
    "quantile_method": "empirical inverse CDF: sorted[ceil(n*p)-1]",
    "cap_deaths_at_cumulative_cases": True,
    "additional_intervention_log_effect": 0.0,
    "additional_mobility_log_effect": 0.0,
}

METRIC_COLUMNS = {
    "cases": "national_cumulative_confirmed_cases",
    "deaths": "national_cumulative_confirmed_deaths",
}

HEADER = [
    "forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
    "type", "horizon", "horizon_date", "lo90", "lo80", "lo70", "lo60",
    "lo50", "lo40", "lo30", "lo20", "lo10", "median", "hi10", "hi20",
    "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90",
]

QUANTILE_LABELS = [
    ("lo90", 0.05), ("lo80", 0.10), ("lo70", 0.15), ("lo60", 0.20),
    ("lo50", 0.25), ("lo40", 0.30), ("lo30", 0.35), ("lo20", 0.40),
    ("lo10", 0.45), ("median", 0.50), ("hi10", 0.55), ("hi20", 0.60),
    ("hi30", 0.65), ("hi40", 0.70), ("hi50", 0.75), ("hi60", 0.80),
    ("hi70", 0.85), ("hi80", 0.90), ("hi90", 0.95),
]


def read_series() -> tuple[dict[str, dict[date, int]], str]:
    series = {metric: {} for metric in METRIC_COLUMNS}
    with DATA_PATH.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            if row["nom"] != "DRC":
                continue
            day = date.fromisoformat(row["date"])
            if day > FORECAST_DATE:
                continue
            for metric, column in METRIC_COLUMNS.items():
                value = row[column].strip()
                if value:
                    series[metric][day] = int(value)
    digest = hashlib.sha256(DATA_PATH.read_bytes()).hexdigest()
    return series, digest


def next_sundays(start: date, number: int = 4) -> list[date]:
    result = []
    cursor = start + timedelta(days=1)
    while len(result) < number:
        if cursor.weekday() == 6:
            result.append(cursor)
        cursor += timedelta(days=1)
    return result


def fit_at(series: dict[date, int], anchor_day: date) -> dict:
    w = []
    for lag in range(PARAMS["history_weeks"]):
        end = anchor_day - timedelta(days=7 * lag)
        start = end - timedelta(days=7)
        if end not in series or start not in series:
            raise ValueError(f"Missing exact fitting endpoint {start} or {end}")
        w.append(series[end] - series[start])
    if min(w) < 0:
        raise ValueError("Cumulative series contains a downward revision in fitting window")

    a = PARAMS["latest_week_level_weight"]
    daily_level = (a * w[0] + (1.0 - a) * w[1]) / 7.0
    floor = PARAMS["minimum_count_for_log"]
    short_growth = math.log(max(w[0], floor) / max(w[1], floor))
    long_growth = 0.5 * math.log(
        max(w[0] + w[1], floor) / max(w[2] + w[3], floor)
    )
    growth_blend = (
        PARAMS["short_growth_weight"] * short_growth
        + (1.0 - PARAMS["short_growth_weight"]) * long_growth
    )
    weekly_growth = PARAMS["growth_shrinkage"] * growth_blend
    return {
        "weekly_latest_first": w,
        "daily_level": daily_level,
        "short_log_growth": short_growth,
        "long_log_growth": long_growth,
        "weekly_log_growth": weekly_growth,
    }


def interval_centers(fit: dict, lengths: list[int]) -> list[float]:
    centers = []
    first_day = 1
    for length in lengths:
        center = 0.0
        for d in range(first_day, first_day + length):
            # The projected weekly log-growth is damped smoothly with lead time.
            cumulative_log_growth = 0.0
            for u in range(1, d + 1):
                cumulative_log_growth += (
                    fit["weekly_log_growth"] / 7.0
                    * PARAMS["growth_damping_per_week"] ** ((u - 1) / 7.0)
                )
            center += fit["daily_level"] * math.exp(cumulative_log_growth)
        centers.append(center)
        first_day += length
    return centers


def calibration(series: dict[str, dict[date, int]], lengths: list[int]) -> tuple[dict, dict]:
    errors = {metric: [[] for _ in lengths] for metric in METRIC_COLUMNS}
    records = {metric: [] for metric in METRIC_COLUMNS}
    origin = date.fromisoformat(PARAMS["calibration_first_anchor"])
    last_anchor = max(max(values) for values in series.values())
    while origin <= last_anchor:
        for metric in METRIC_COLUMNS:
            values = series[metric]
            try:
                fit = fit_at(values, origin)
            except ValueError:
                continue
            centers = interval_centers(fit, lengths)
            interval_start = origin
            for k, (length, center) in enumerate(zip(lengths, centers)):
                interval_end = interval_start + timedelta(days=length)
                if interval_start in values and interval_end in values:
                    observed = values[interval_end] - values[interval_start]
                    if observed >= 0:
                        error = math.log(max(observed, PARAMS["minimum_count_for_log"]) / center)
                        errors[metric][k].append(error)
                        records[metric].append({
                            "anchor_date": origin.isoformat(),
                            "horizon": f"+{k + 1}",
                            "interval_start": interval_start.isoformat(),
                            "interval_end": interval_end.isoformat(),
                            "center": center,
                            "observed": observed,
                            "log_error": error,
                        })
                interval_start = interval_end
        origin += timedelta(days=PARAMS["calibration_anchor_step_days"])

    sd = {metric: [] for metric in METRIC_COLUMNS}
    summary = {metric: [] for metric in METRIC_COLUMNS}
    for metric in METRIC_COLUMNS:
        previous = 0.0
        for k, values in enumerate(errors[metric]):
            rmse = math.sqrt(sum(x * x for x in values) / len(values)) if values else None
            floor_sd = PARAMS["minimum_log_sd"][metric] + PARAMS["log_sd_floor_step"] * k
            calibrated = PARAMS["calibration_rmse_inflation"] * rmse if rmse is not None else 0.0
            chosen = max(floor_sd, calibrated, previous)
            sd[metric].append(chosen)
            previous = chosen
            summary[metric].append({
                "horizon": f"+{k + 1}",
                "n": len(values),
                "log_rmse": rmse,
                "floor_log_sd": floor_sd,
                "final_log_sd": chosen,
            })
    return sd, {"records": records, "summary": summary}


def empirical_quantiles(values: list[int]) -> dict[str, int]:
    ordered = sorted(values)
    n = len(ordered)
    return {
        label: ordered[max(0, math.ceil(n * probability) - 1)]
        for label, probability in QUANTILE_LABELS
    }


def interval_score(observed: int, lower: int, upper: int, alpha: float) -> float:
    score = upper - lower
    if observed < lower:
        score += (2.0 / alpha) * (lower - observed)
    elif observed > upper:
        score += (2.0 / alpha) * (observed - upper)
    return score


def calibration_scores(calibration_info: dict, sd: dict) -> dict:
    normal = NormalDist()
    output = {metric: [] for metric in METRIC_COLUMNS}
    for metric in METRIC_COLUMNS:
        for k in range(4):
            records = [
                r for r in calibration_info["records"][metric]
                if r["horizon"] == f"+{k + 1}"
            ]
            cover = {str(level): 0 for level in range(10, 100, 10)}
            wis_values = []
            for record in records:
                center = record["center"]
                obs = record["observed"]
                median = int(math.floor(center + 0.5))
                weighted = 0.5 * abs(obs - median)
                for level in range(10, 100, 10):
                    alpha = 1.0 - level / 100.0
                    lo_p = alpha / 2.0
                    hi_p = 1.0 - alpha / 2.0
                    lower = int(math.floor(center * math.exp(sd[metric][k] * normal.inv_cdf(lo_p)) + 0.5))
                    upper = int(math.floor(center * math.exp(sd[metric][k] * normal.inv_cdf(hi_p)) + 0.5))
                    cover[str(level)] += int(lower <= obs <= upper)
                    weighted += (alpha / 2.0) * interval_score(obs, lower, upper, alpha)
                wis_values.append(weighted / 9.5)
            output[metric].append({
                "horizon": f"+{k + 1}",
                "n": len(records),
                "coverage": {
                    key: (value / len(records) if records else None)
                    for key, value in cover.items()
                },
                "mean_wis": (sum(wis_values) / len(wis_values) if wis_values else None),
            })
    return output


def simulate(
    anchors: dict[str, int], centers: dict[str, list[float]], sd: dict[str, list[float]]
) -> tuple[dict, int]:
    rng = random.Random(PARAMS["seed"])
    new_paths = {metric: [[] for _ in range(4)] for metric in METRIC_COLUMNS}
    cumulative_paths = {metric: [[] for _ in range(4)] for metric in METRIC_COLUMNS}
    persistent = PARAMS["persistent_variance_fraction"]
    cross = PARAMS["cross_metric_normal_correlation"]
    cap_count = 0

    for _ in range(PARAMS["paths"]):
        national_persistent = rng.gauss(0.0, 1.0)
        metric_persistent = {metric: rng.gauss(0.0, 1.0) for metric in METRIC_COLUMNS}
        z = {
            metric: math.sqrt(cross) * national_persistent
            + math.sqrt(1.0 - cross) * metric_persistent[metric]
            for metric in METRIC_COLUMNS
        }
        cumulatives = dict(anchors)
        for k in range(4):
            national_interval = rng.gauss(0.0, 1.0)
            proposed = {}
            for metric in METRIC_COLUMNS:
                metric_interval = rng.gauss(0.0, 1.0)
                e = (
                    math.sqrt(cross) * national_interval
                    + math.sqrt(1.0 - cross) * metric_interval
                )
                shock = sd[metric][k] * (
                    math.sqrt(persistent) * z[metric]
                    + math.sqrt(1.0 - persistent) * e
                )
                value = math.floor(centers[metric][k] * math.exp(shock) + 0.5)
                proposed[metric] = max(0, value)

            next_cases = cumulatives["cases"] + proposed["cases"]
            if PARAMS["cap_deaths_at_cumulative_cases"]:
                maximum_deaths_increment = max(0, next_cases - cumulatives["deaths"])
                if proposed["deaths"] > maximum_deaths_increment:
                    proposed["deaths"] = maximum_deaths_increment
                    cap_count += 1

            for metric in METRIC_COLUMNS:
                cumulatives[metric] += proposed[metric]
                new_paths[metric][k].append(proposed[metric])
                cumulative_paths[metric][k].append(cumulatives[metric])

    quantiles = {metric: {"new": [], "cumulative": []} for metric in METRIC_COLUMNS}
    for metric in METRIC_COLUMNS:
        for k in range(4):
            quantiles[metric]["new"].append(empirical_quantiles(new_paths[metric][k]))
            quantiles[metric]["cumulative"].append(empirical_quantiles(cumulative_paths[metric][k]))
    return quantiles, cap_count


def choose_suffix() -> str:
    forecast_dir = ROOT / "forecasts/numbers"
    reasoning_dir = ROOT / "reasoning"
    for version in range(1, 10_000):
        suffix = "" if version == 1 else f"_v{version}"
        candidates = [
            forecast_dir / f"2026-10-13_full{suffix}.csv",
            reasoning_dir / f"2026-10-13_numbers-forecast-full{suffix}.md",
            reasoning_dir / f"2026-10-13_numbers-diagnostics{suffix}.json",
        ]
        if not any(path.exists() for path in candidates):
            return suffix
    raise RuntimeError("Could not select an unused output suffix")


def validate_rows(rows: list[dict], anchors: dict[str, int], horizon_dates: list[date]) -> None:
    assert len(rows) == 16
    assert list(rows[0]) == HEADER
    assert len({(r["metric"], r["type"], r["horizon"]) for r in rows}) == 16
    qlabels = [label for label, _ in QUANTILE_LABELS]
    expected_days = [(day - date.fromisoformat(rows[0]["anchor_date"])).days for day in horizon_dates]
    for row in rows:
        assert row["country"] == "DRC"
        assert row["metric"] in METRIC_COLUMNS
        assert row["type"] in {"new", "cumulative"}
        k = int(row["horizon"][1:]) - 1
        assert int(row["days_from_anchor"]) == expected_days[k]
        assert date.fromisoformat(row["horizon_date"]).weekday() == 6
        values = [int(row[label]) for label in qlabels]
        assert all(value >= 0 for value in values)
        assert values == sorted(values)
        if row["type"] == "cumulative":
            assert all(value >= anchors[row["metric"]] for value in values)

    for metric in METRIC_COLUMNS:
        cumulative = [r for r in rows if r["metric"] == metric and r["type"] == "cumulative"]
        cumulative.sort(key=lambda r: r["horizon"])
        for label in qlabels:
            values = [int(row[label]) for row in cumulative]
            assert values == sorted(values)
        new1 = next(r for r in rows if r["metric"] == metric and r["type"] == "new" and r["horizon"] == "+1")
        cum1 = next(r for r in rows if r["metric"] == metric and r["type"] == "cumulative" and r["horizon"] == "+1")
        for label in qlabels:
            assert int(cum1[label]) == anchors[metric] + int(new1[label])


def main() -> None:
    series, data_hash = read_series()
    latest_by_metric = {metric: max(values) for metric, values in series.items()}
    anchor_date = max(latest_by_metric.values())
    anchors = {}
    for metric, values in series.items():
        eligible = [day for day in values if day <= anchor_date]
        anchors[metric] = values[max(eligible)]

    horizon_dates = next_sundays(FORECAST_DATE)
    days_from_anchor = [(day - anchor_date).days for day in horizon_dates]
    lengths = [days_from_anchor[0]] + [7, 7, 7]
    assert days_from_anchor == [8, 15, 22, 29]

    fits = {metric: fit_at(values, anchor_date) for metric, values in series.items()}
    centers = {metric: interval_centers(fit, lengths) for metric, fit in fits.items()}
    sd, calibration_info = calibration(series, lengths)
    calibration_info["scores"] = calibration_scores(calibration_info, sd)
    quantiles, cap_count = simulate(anchors, centers, sd)

    rows = []
    for metric in ("cases", "deaths"):
        for forecast_type in ("new", "cumulative"):
            for k, horizon_date in enumerate(horizon_dates):
                row = {
                    "forecast_date": FORECAST_DATE.isoformat(),
                    "anchor_date": anchor_date.isoformat(),
                    "days_from_anchor": str(days_from_anchor[k]),
                    "country": "DRC",
                    "metric": metric,
                    "type": forecast_type,
                    "horizon": f"+{k + 1}",
                    "horizon_date": horizon_date.isoformat(),
                }
                row.update({label: str(value) for label, value in quantiles[metric][forecast_type][k].items()})
                rows.append(row)
    validate_rows(rows, anchors, horizon_dates)

    suffix = choose_suffix()
    forecast_path = ROOT / f"forecasts/numbers/2026-10-13_full{suffix}.csv"
    diagnostics_path = ROOT / f"reasoning/2026-10-13_numbers-diagnostics{suffix}.json"
    forecast_path.parent.mkdir(parents=True, exist_ok=True)
    with forecast_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=HEADER, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    diagnostics = {
        "forecast_date": FORECAST_DATE.isoformat(),
        "issue_time": ISSUE_TIME,
        "input": str(DATA_PATH.relative_to(ROOT)),
        "input_sha256": data_hash,
        "latest_date_by_metric": {k: v.isoformat() for k, v in latest_by_metric.items()},
        "anchor_date": anchor_date.isoformat(),
        "anchors": anchors,
        "horizon_dates": [day.isoformat() for day in horizon_dates],
        "days_from_anchor": days_from_anchor,
        "interval_lengths": lengths,
        "parameters": PARAMS,
        "fits": fits,
        "base_interval_medians": centers,
        "log_sd": sd,
        "calibration": calibration_info,
        "death_cap_activations": cap_count,
        "quantiles": quantiles,
        "validation": {
            "passed": True,
            "row_count": len(rows),
            "header": HEADER,
            "checks": [
                "nonnegative ordered integer quantiles",
                "16 unique metric/type/horizon rows",
                "Sunday targets and 8/15/22/29 anchor leads",
                "cumulative quantiles at least anchor and nondecreasing by horizon",
                "+1 cumulative quantiles equal anchor plus +1 new quantiles",
            ],
        },
        "output_csv": str(forecast_path.relative_to(ROOT)),
    }
    diagnostics_path.write_text(json.dumps(diagnostics, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "forecast": str(forecast_path.relative_to(ROOT)),
        "diagnostics": str(diagnostics_path.relative_to(ROOT)),
        "anchor_date": anchor_date.isoformat(),
        "anchors": anchors,
        "centers": centers,
        "log_sd": sd,
        "death_cap_activations": cap_count,
    }, indent=2))


if __name__ == "__main__":
    main()
