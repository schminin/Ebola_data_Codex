#!/usr/bin/env python3
"""Reproducible reported-count forecast for the 2026-11-03 DRC issue.

Uses only the two confirmed cumulative columns in the frozen repository series.
The model is a damped local log-trend with a joint Gaussian path distribution;
retrospective scale selection uses weighted interval score and coverage screens.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import json
import math
import random
import statistics
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = ROOT / "data/processed/DRC_numerical_data_daily.csv"
METADATA_PATH = ROOT / "data/processed/DRC_numerical_data_daily_metadata.json"
PRIOR_PATH = ROOT / "prior_forecasts/numbers/2026-10-27_full.csv"

FORECAST_DATE = dt.date(2026, 11, 3)
ISSUE_TIME = "2026-11-03T00:50:55Z"
CUTOFF_DATE = dt.date.fromisoformat(ISSUE_TIME[:10])
COUNTRY = "DRC"

PARAMS = {
    "weekly_window_days": 7,
    "trend_lookback_weeks": 3,
    "trend_shrinkage": 0.75,
    "trend_half_life_weeks": 2.0,
    "last_week_center_offset_days": 3.0,
    "daily_variation_lookback_days": 28,
    "weekly_report_log_sd_floor": 0.10,
    "level_log_sd": 0.10,
    "weekly_growth_log_sd": 0.10,
    "process_log_sd_per_sqrt_week": 0.08,
    "case_death_gaussian_correlation": 0.60,
    "explicit_intervention_log_adjustment_per_week": 0.0,
    "prior_error_log_adjustment": 0.0,
    "under_ascertainment_multiplier": 1.0,
    "backlog_or_right_edge_adjustment": 0.0,
    "calibration_first_origin": "2026-08-22",
    "calibration_origin_stride_days": 7,
    "holdout_endpoint_weeks": 1,
    "calibration_scale_grid": [1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0, 4.0],
    "coverage_floors": {"50": 0.50, "80": 0.80, "90": 0.90},
    "scale_selection": "minimum_normalized_WIS_among_passing",
    "calibration_paths": 8000,
    "final_paths": 120000,
    "seed": 20261103,
    "calibration_seed_offset": 1000,
    "calibration_metric_seed_stride": 100,
    "final_seed_offset": 10000,
    "holdout_seed_offset": 20000,
    "rounding": "floor(x+0.5)",
    "quantile_method": "inverse_empirical_CDF",
    "missing_count_policy": "exact_endpoints_only",
    "death_case_guard": "cumulative_deaths_le_cumulative_cases",
}

HEADER = [
    "forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
    "type", "horizon", "horizon_date", "lo90", "lo80", "lo70", "lo60",
    "lo50", "lo40", "lo30", "lo20", "lo10", "median", "hi10", "hi20",
    "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90",
]
Q_FIELDS = HEADER[8:]
Q_PROBS = [i / 100 for i in range(5, 100, 5)]
METRIC_COLUMNS = {
    "cases": "national_cumulative_confirmed_cases",
    "deaths": "national_cumulative_confirmed_deaths",
}


def file_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def load_series() -> dict[str, dict[dt.date, int]]:
    out = {metric: {} for metric in METRIC_COLUMNS}
    with DATA_PATH.open(newline="") as f:
        for row in csv.DictReader(f):
            date = dt.date.fromisoformat(row["date"])
            if date > CUTOFF_DATE:
                continue
            for metric, column in METRIC_COLUMNS.items():
                if row[column] != "":
                    out[metric][date] = int(row[column])
    return out


def latest_anchor(series: dict[str, dict[dt.date, int]]) -> tuple[dt.date, dict[str, int]]:
    anchor_date = max(date for values in series.values() for date in values if date <= CUTOFF_DATE)
    anchors = {}
    for metric, values in series.items():
        latest_metric_date = max(date for date in values if date <= anchor_date)
        anchors[metric] = values[latest_metric_date]
    return anchor_date, anchors


def next_sundays(date: dt.date, number: int = 4) -> list[dt.date]:
    days_to_sunday = (6 - date.weekday()) % 7
    if days_to_sunday == 0:
        days_to_sunday = 7
    first = date + dt.timedelta(days=days_to_sunday)
    return [first + dt.timedelta(days=7 * i) for i in range(number)]


def weekly_additions(values: dict[dt.date, int], origin: dt.date) -> list[int]:
    endpoints = [origin - dt.timedelta(days=21 - 7 * i) for i in range(4)]
    if not all(date in values for date in endpoints):
        raise ValueError(f"missing weekly endpoint for {origin}: {endpoints}")
    additions = [values[endpoints[i + 1]] - values[endpoints[i]] for i in range(3)]
    if min(additions) <= 0:
        raise ValueError(f"nonpositive fitted weekly addition at {origin}: {additions}")
    return additions


def daily_cv(values: dict[dt.date, int], origin: dt.date) -> tuple[float, int, list[int]]:
    start = origin - dt.timedelta(days=PARAMS["daily_variation_lookback_days"])
    increments = []
    for i in range(1, PARAMS["daily_variation_lookback_days"] + 1):
        date = start + dt.timedelta(days=i)
        previous = date - dt.timedelta(days=1)
        if date in values and previous in values:
            increments.append(values[date] - values[previous])
    if len(increments) < 2 or statistics.mean(increments) <= 0:
        raise ValueError(f"too few usable daily increments at {origin}")
    return statistics.stdev(increments) / statistics.mean(increments), len(increments), increments


def damped_age(t: float) -> float:
    lam = math.log(2.0) / PARAMS["trend_half_life_weeks"]
    return (
        PARAMS["last_week_center_offset_days"] / 7.0
        + (1.0 - math.exp(-lam * t / 7.0)) / lam
    )


def fit_metric(values: dict[dt.date, int], origin: dt.date, lengths: list[int]) -> dict:
    weeks = weekly_additions(values, origin)
    rate = weeks[-1] / 7.0
    growth = (
        PARAMS["trend_shrinkage"]
        * math.log(weeks[-1] / weeks[0])
        / (PARAMS["trend_lookback_weeks"] - 1)
    )
    cv, pairs, increments = daily_cv(values, origin)
    report_sd = max(
        PARAMS["weekly_report_log_sd_floor"],
        math.sqrt(math.log1p(cv * cv / 7.0)),
    )
    centers = []
    interval_days = []
    first = 1
    for length in lengths:
        days = list(range(first, first + length))
        interval_days.append(days)
        centers.append(sum(
            rate
            * math.exp(
                growth * damped_age(t)
                + PARAMS["explicit_intervention_log_adjustment_per_week"] * t / 7.0
                + PARAMS["prior_error_log_adjustment"]
            )
            * PARAMS["under_ascertainment_multiplier"]
            + PARAMS["backlog_or_right_edge_adjustment"] / sum(lengths)
            for t in days
        ))
        first += length
    return {
        "weekly_additions": weeks,
        "daily_rate": rate,
        "weekly_log_growth": growth,
        "weekly_multiplier": math.exp(growth),
        "daily_cv": cv,
        "daily_pairs": pairs,
        "daily_increments": increments,
        "report_log_sd": report_sd,
        "centers": centers,
        "interval_days": interval_days,
        "midpoints": [(days[0] + days[-1]) / 2.0 for days in interval_days],
    }


def marginal_base_shocks(fit: dict, n: int, seed: int, lengths: list[int]) -> list[list[float]]:
    rng = random.Random(seed)
    mids = fit["midpoints"]
    shocks = [[0.0] * 4 for _ in range(n)]
    for i in range(n):
        level = rng.gauss(0.0, 1.0)
        trend = rng.gauss(0.0, 1.0)
        walk = 0.0
        previous_mid = 0.0
        for h in range(4):
            walk += rng.gauss(0.0, math.sqrt((mids[h] - previous_mid) / 7.0))
            reporting = rng.gauss(0.0, 1.0)
            shocks[i][h] = (
                PARAMS["level_log_sd"] * level
                + PARAMS["weekly_growth_log_sd"] * damped_age(mids[h]) * trend
                + PARAMS["process_log_sd_per_sqrt_week"] * walk
                + fit["report_log_sd"] * math.sqrt(7.0 / lengths[h]) * reporting
            )
            previous_mid = mids[h]
    return shocks


def round_count(value: float) -> int:
    return max(0, math.floor(value + 0.5))


def simulate_marginal(
    fit: dict, base_shocks: list[list[float]], scale: float, anchor: int
) -> tuple[list[list[int]], list[list[int]]]:
    new = [[] for _ in range(4)]
    cumulative = [[] for _ in range(4)]
    for path_shocks in base_shocks:
        running = anchor
        for h in range(4):
            addition = round_count(fit["centers"][h] * math.exp(scale * path_shocks[h]))
            running += addition
            new[h].append(addition)
            cumulative[h].append(running)
    return new, cumulative


def empirical_quantiles(samples: list[int]) -> dict[str, int]:
    ordered = sorted(samples)
    n = len(ordered)
    return {
        field: ordered[max(0, math.ceil(probability * n) - 1)]
        for field, probability in zip(Q_FIELDS, Q_PROBS)
    }


def interval_score(observed: int, lo: int, hi: int, alpha: float) -> float:
    return (
        hi - lo
        + (2.0 / alpha) * max(lo - observed, 0)
        + (2.0 / alpha) * max(observed - hi, 0)
    )


def wis(observed: int, q: dict[str, int]) -> float:
    total = 0.5 * abs(observed - q["median"])
    for coverage in range(10, 100, 10):
        alpha = 1.0 - coverage / 100.0
        total += (alpha / 2.0) * interval_score(
            observed, q[f"lo{coverage}"], q[f"hi{coverage}"], alpha
        )
    return total / 9.5


def latest_observed_sunday(values: dict[dt.date, int], on_or_before: dt.date) -> dt.date:
    return max(date for date in values if date <= on_or_before and date.weekday() == 6)


def calibrate_metric(
    metric: str, values: dict[dt.date, int], latest_sunday: dt.date
) -> tuple[float, list[dict], dict]:
    lengths = [8, 7, 7, 7]
    calibration_endpoint_cutoff = latest_sunday - dt.timedelta(weeks=PARAMS["holdout_endpoint_weeks"])
    first_origin = dt.date.fromisoformat(PARAMS["calibration_first_origin"])
    origins = []
    origin = first_origin
    while origin + dt.timedelta(days=8) <= calibration_endpoint_cutoff:
        origins.append(origin)
        origin += dt.timedelta(days=PARAMS["calibration_origin_stride_days"])

    records_by_scale = {scale: [] for scale in PARAMS["calibration_scale_grid"]}
    metric_index = 0 if metric == "cases" else 1
    for origin_index, origin in enumerate(origins):
        fit = fit_metric(values, origin, lengths)
        base = marginal_base_shocks(
            fit,
            PARAMS["calibration_paths"],
            PARAMS["seed"]
            + PARAMS["calibration_seed_offset"]
            + metric_index * PARAMS["calibration_metric_seed_stride"]
            + origin_index,
            lengths,
        )
        for scale in PARAMS["calibration_scale_grid"]:
            simulated_new, simulated_cumulative = simulate_marginal(
                fit, base, scale, values[origin]
            )
            previous = origin
            for h in range(4):
                endpoint = origin + dt.timedelta(days=8 + 7 * h)
                if endpoint > calibration_endpoint_cutoff or endpoint not in values:
                    continue
                if previous not in values:
                    continue
                observations = {
                    "new": values[endpoint] - values[previous],
                    "cumulative": values[endpoint],
                }
                predictions = {
                    "new": empirical_quantiles(simulated_new[h]),
                    "cumulative": empirical_quantiles(simulated_cumulative[h]),
                }
                for type_name in ("new", "cumulative"):
                    observed = observations[type_name]
                    q = predictions[type_name]
                    records_by_scale[scale].append({
                        "origin": origin.isoformat(),
                        "horizon": h + 1,
                        "endpoint": endpoint.isoformat(),
                        "type": type_name,
                        "observed": observed,
                        "normalizer": fit["weekly_additions"][-1],
                        "normalized_wis": wis(observed, q) / fit["weekly_additions"][-1],
                        "quantiles": q,
                    })
                previous = endpoint

    summaries = []
    for scale in PARAMS["calibration_scale_grid"]:
        records = records_by_scale[scale]
        coverage = {}
        for level in range(10, 100, 10):
            coverage[str(level)] = sum(
                record["quantiles"][f"lo{level}"]
                <= record["observed"]
                <= record["quantiles"][f"hi{level}"]
                for record in records
            ) / len(records)
        passes = all(
            coverage[level] >= floor
            for level, floor in PARAMS["coverage_floors"].items()
        )
        summaries.append({
            "scale": scale,
            "targets": len(records),
            "coverage": coverage,
            "normalized_wis": statistics.mean(r["normalized_wis"] for r in records),
            "passes": passes,
        })
    passing = [summary for summary in summaries if summary["passes"]]
    if not passing:
        raise RuntimeError(f"no calibration scale passes for {metric}")
    selected = min(passing, key=lambda summary: summary["normalized_wis"])["scale"]

    selected_records = records_by_scale[selected]
    by_horizon = []
    for horizon in range(1, 5):
        records = [r for r in selected_records if r["horizon"] == horizon]
        by_horizon.append({
            "horizon": horizon,
            "targets": len(records),
            "coverage50": sum(r["quantiles"]["lo50"] <= r["observed"] <= r["quantiles"]["hi50"] for r in records) / len(records),
            "coverage80": sum(r["quantiles"]["lo80"] <= r["observed"] <= r["quantiles"]["hi80"] for r in records) / len(records),
            "coverage90": sum(r["quantiles"]["lo90"] <= r["observed"] <= r["quantiles"]["hi90"] for r in records) / len(records),
        })
    details = {
        "latest_observed_sunday": latest_sunday.isoformat(),
        "calibration_endpoint_cutoff": calibration_endpoint_cutoff.isoformat(),
        "origins": [date.isoformat() for date in origins],
        "selected_scale": selected,
        "selected_records": selected_records,
        "by_horizon": by_horizon,
    }
    return selected, summaries, details


def holdout_metric(
    metric: str, values: dict[dt.date, int], latest_sunday: dt.date, scale: float
) -> dict:
    lengths = [8, 7, 7, 7]
    origin = latest_sunday - dt.timedelta(days=8)
    fit = fit_metric(values, origin, lengths)
    metric_index = 0 if metric == "cases" else 1
    base = marginal_base_shocks(
        fit,
        PARAMS["calibration_paths"],
        PARAMS["seed"] + PARAMS["holdout_seed_offset"] + metric_index,
        lengths,
    )
    simulated_new, _ = simulate_marginal(fit, base, scale, values[origin])
    q = empirical_quantiles(simulated_new[0])
    observed = values[latest_sunday] - values[origin]
    return {
        "origin": origin.isoformat(),
        "endpoint": latest_sunday.isoformat(),
        "observed_new": observed,
        "quantiles": q,
        "wis": wis(observed, q),
    }


def correlated_pair(rng: random.Random, rho: float) -> tuple[float, float]:
    first = rng.gauss(0.0, 1.0)
    second = rho * first + math.sqrt(1.0 - rho * rho) * rng.gauss(0.0, 1.0)
    return first, second


def simulate_joint(
    fits: dict[str, dict], scales: dict[str, float], anchors: dict[str, int], lengths: list[int]
) -> tuple[dict[str, dict[str, list[list[int]]]], int]:
    result = {
        metric: {"new": [[] for _ in range(4)], "cumulative": [[] for _ in range(4)]}
        for metric in ("cases", "deaths")
    }
    rng = random.Random(PARAMS["seed"] + PARAMS["final_seed_offset"])
    rho = PARAMS["case_death_gaussian_correlation"]
    guard_activations = 0
    mids = fits["cases"]["midpoints"]
    for _ in range(PARAMS["final_paths"]):
        level = dict(zip(("cases", "deaths"), correlated_pair(rng, rho)))
        trend = dict(zip(("cases", "deaths"), correlated_pair(rng, rho)))
        walk = {"cases": 0.0, "deaths": 0.0}
        running = anchors.copy()
        previous_mid = 0.0
        for h in range(4):
            walk_pair = correlated_pair(rng, rho)
            report_pair = correlated_pair(rng, rho)
            additions = {}
            for metric, walk_z, report_z in zip(
                ("cases", "deaths"), walk_pair, report_pair
            ):
                walk[metric] += walk_z * math.sqrt((mids[h] - previous_mid) / 7.0)
                shock = (
                    PARAMS["level_log_sd"] * level[metric]
                    + PARAMS["weekly_growth_log_sd"] * damped_age(mids[h]) * trend[metric]
                    + PARAMS["process_log_sd_per_sqrt_week"] * walk[metric]
                    + fits[metric]["report_log_sd"]
                    * math.sqrt(7.0 / lengths[h])
                    * report_z
                )
                additions[metric] = round_count(
                    fits[metric]["centers"][h] * math.exp(scales[metric] * shock)
                )
            proposed_cases = running["cases"] + additions["cases"]
            proposed_deaths = running["deaths"] + additions["deaths"]
            if proposed_deaths > proposed_cases:
                guard_activations += 1
                additions["deaths"] = max(0, proposed_cases - running["deaths"])
                proposed_deaths = running["deaths"] + additions["deaths"]
            running["cases"] = proposed_cases
            running["deaths"] = proposed_deaths
            for metric in ("cases", "deaths"):
                result[metric]["new"][h].append(additions[metric])
                result[metric]["cumulative"][h].append(running[metric])
            previous_mid = mids[h]
    return result, guard_activations


def build_rows(
    samples: dict[str, dict[str, list[list[int]]]],
    anchor_date: dt.date,
    horizons: list[dt.date],
) -> list[dict[str, str | int]]:
    rows = []
    for metric in ("cases", "deaths"):
        for type_name in ("new", "cumulative"):
            for h, horizon_date in enumerate(horizons):
                row: dict[str, str | int] = {
                    "forecast_date": FORECAST_DATE.isoformat(),
                    "anchor_date": anchor_date.isoformat(),
                    "days_from_anchor": (horizon_date - anchor_date).days,
                    "country": COUNTRY,
                    "metric": metric,
                    "type": type_name,
                    "horizon": f"+{h + 1}",
                    "horizon_date": horizon_date.isoformat(),
                }
                row.update(empirical_quantiles(samples[metric][type_name][h]))
                rows.append(row)
    return rows


def prior_comparison(series: dict[str, dict[dt.date, int]], anchor_date: dt.date) -> dict:
    if not PRIOR_PATH.exists():
        return {"available": False}
    with PRIOR_PATH.open(newline="") as f:
        prior_rows = list(csv.DictReader(f))
    comparison = {"available": True, "prior_file": str(PRIOR_PATH.relative_to(ROOT)), "rows": []}
    for metric in ("cases", "deaths"):
        for type_name in ("new", "cumulative"):
            row = next(
                r for r in prior_rows
                if r["metric"] == metric and r["type"] == type_name and r["horizon"] == "+1"
            )
            prior_anchor_date = dt.date.fromisoformat(row["anchor_date"])
            partial = (
                series[metric][anchor_date] - series[metric][prior_anchor_date]
                if type_name == "new"
                else series[metric][anchor_date]
            )
            comparison["rows"].append({
                "metric": metric,
                "type": type_name,
                "target": row["horizon_date"],
                "partial_date": anchor_date.isoformat(),
                "partial_observed": partial,
                "median": int(row["median"]),
                "lo50": int(row["lo50"]),
                "hi50": int(row["hi50"]),
                "lo90": int(row["lo90"]),
                "hi90": int(row["hi90"]),
            })
    return comparison


def validate_rows(rows: list[dict[str, str | int]], anchors: dict[str, int]) -> None:
    if len(rows) != 16:
        raise AssertionError(f"expected 16 rows, got {len(rows)}")
    keys = {(r["metric"], r["type"], r["horizon"]) for r in rows}
    if len(keys) != 16:
        raise AssertionError("rows are not unique")
    for row in rows:
        values = [int(row[field]) for field in Q_FIELDS]
        if any(value < 0 for value in values) or values != sorted(values):
            raise AssertionError(f"bad quantile ordering: {row}")
        if row["type"] == "cumulative" and min(values) < anchors[str(row["metric"])]:
            raise AssertionError(f"cumulative below anchor: {row}")
    for metric in ("cases", "deaths"):
        cumulative_rows = [r for r in rows if r["metric"] == metric and r["type"] == "cumulative"]
        new_first = next(r for r in rows if r["metric"] == metric and r["type"] == "new" and r["horizon"] == "+1")
        cumulative_first = cumulative_rows[0]
        for field in Q_FIELDS:
            if int(cumulative_first[field]) != anchors[metric] + int(new_first[field]):
                raise AssertionError(f"+1 translation failed for {metric} {field}")
            sequence = [int(r[field]) for r in cumulative_rows]
            if sequence != sorted(sequence):
                raise AssertionError(f"cumulative horizon ordering failed for {metric} {field}")


def versioned_paths() -> tuple[Path, Path, Path]:
    forecast_dir = ROOT / "forecasts/numbers"
    reasoning_dir = ROOT / "reasoning"
    code_dir = reasoning_dir / "code"
    forecast_dir.mkdir(parents=True, exist_ok=True)
    code_dir.mkdir(parents=True, exist_ok=True)
    suffix_number = 1
    while True:
        suffix = "" if suffix_number == 1 else f"_v{suffix_number}"
        csv_path = forecast_dir / f"{FORECAST_DATE.isoformat()}_full{suffix}.csv"
        md_path = reasoning_dir / f"{FORECAST_DATE.isoformat()}_numbers-forecast-full{suffix}.md"
        audit_path = code_dir / f"{FORECAST_DATE.isoformat()}_numbers_forecast_audit{suffix}.json"
        if not csv_path.exists() and not md_path.exists() and not audit_path.exists():
            return csv_path, md_path, audit_path
        suffix_number += 1


def compute() -> tuple[list[dict], dict]:
    series = load_series()
    anchor_date, anchors = latest_anchor(series)
    horizons = next_sundays(FORECAST_DATE)
    lengths = [(horizons[0] - anchor_date).days] + [7, 7, 7]
    if lengths != [8, 7, 7, 7]:
        raise AssertionError(f"unexpected interval lengths: {lengths}")

    latest_sundays = {
        metric: latest_observed_sunday(values, anchor_date)
        for metric, values in series.items()
    }
    if len(set(latest_sundays.values())) != 1:
        raise AssertionError(f"metrics have different latest observed Sundays: {latest_sundays}")
    latest_sunday = latest_sundays["cases"]

    scales = {}
    calibration_summaries = {}
    calibration_details = {}
    holdouts = {}
    fits = {}
    for metric in ("cases", "deaths"):
        scale, summaries, details = calibrate_metric(metric, series[metric], latest_sunday)
        scales[metric] = scale
        calibration_summaries[metric] = summaries
        calibration_details[metric] = details
        holdouts[metric] = holdout_metric(metric, series[metric], latest_sunday, scale)
        fits[metric] = fit_metric(series[metric], anchor_date, lengths)

    samples, guard_activations = simulate_joint(fits, scales, anchors, lengths)
    rows = build_rows(samples, anchor_date, horizons)
    validate_rows(rows, anchors)

    audit = {
        "forecast_date": FORECAST_DATE.isoformat(),
        "issue_time": ISSUE_TIME,
        "anchor_date": anchor_date.isoformat(),
        "anchors": anchors,
        "horizons": [date.isoformat() for date in horizons],
        "days_from_anchor": [(date - anchor_date).days for date in horizons],
        "interval_lengths": lengths,
        "parameters": PARAMS,
        "input_sha256": file_sha256(DATA_PATH),
        "metadata_sha256": file_sha256(METADATA_PATH),
        "code_sha256": None,
        "fits": fits,
        "selected_scales": scales,
        "calibration_summaries": calibration_summaries,
        "calibration_details": calibration_details,
        "holdouts": holdouts,
        "prior_comparison": prior_comparison(series, anchor_date),
        "death_case_guard_activations": guard_activations,
        "death_case_guard_opportunities": PARAMS["final_paths"] * 4,
        "rows": rows,
        "self_check": "PASS",
    }
    return rows, audit


def write_csv(path: Path, rows: list[dict]) -> None:
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)


def check_existing(path: Path, rows: list[dict]) -> None:
    with path.open(newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != HEADER:
            raise AssertionError("header mismatch")
        existing = list(reader)
    expected = [{key: str(row[key]) for key in HEADER} for row in rows]
    if existing != expected:
        raise AssertionError(f"recomputed rows differ from {path}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", type=Path, help="recompute and compare an existing CSV")
    args = parser.parse_args()
    rows, audit = compute()
    if args.check:
        check_existing(args.check, rows)
        print(f"PASS: {args.check}")
        return
    csv_path, md_path, audit_path = versioned_paths()
    write_csv(csv_path, rows)
    audit["code_sha256"] = file_sha256(Path(__file__))
    with audit_path.open("w") as f:
        json.dump(audit, f, indent=2)
        f.write("\n")
    print(json.dumps({
        "csv": str(csv_path.relative_to(ROOT)),
        "reasoning_reserved": str(md_path.relative_to(ROOT)),
        "audit": str(audit_path.relative_to(ROOT)),
        "anchor_date": audit["anchor_date"],
        "anchors": audit["anchors"],
        "selected_scales": audit["selected_scales"],
        "holdouts": audit["holdouts"],
        "guard_activations": audit["death_case_guard_activations"],
    }, indent=2))


if __name__ == "__main__":
    main()
