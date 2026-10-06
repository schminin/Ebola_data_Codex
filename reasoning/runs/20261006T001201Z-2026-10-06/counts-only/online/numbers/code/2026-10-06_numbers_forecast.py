#!/usr/bin/env python3
"""Probabilistic forecast of reported confirmed DRC counts.

The script reads only the repository's processed national series.  It fits a
damped recent-trend model, calibrates uncertainty on earlier forecast origins,
simulates coherent four-interval paths, writes the required CSV plus an audit
JSON, and validates either its new output or a CSV supplied with --validate.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import json
import math
import random
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = ROOT / "data/processed/DRC_numerical_data_daily.csv"
FORECAST_DIR = ROOT / "forecasts/numbers"
AUDIT_DIR = ROOT / "reasoning/code"

FORECAST_DATE = dt.date(2026, 10, 6)
ISSUE_TIME = "2026-10-06T14:39:38Z"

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
    "explicit_intervention_log_adjustment": 0.0,
    "calibration_first_origin": "2026-08-14",
    "calibration_origin_stride_days": 7,
    "calibration_bridge_days": 9,
    "calibration_scale_grid": [1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0],
    "calibration_min_coverage": {"50": 0.50, "80": 0.80, "90": 0.90},
    "calibration_paths": 8000,
    "final_paths": 120000,
    "seed": 20261006,
    "rounding": "nearest nonnegative integer",
    "quantile_method": "inverse empirical CDF: sorted[ceil(p*n)-1]",
    "death_cumulative_cap_at_cases": True,
}

METRICS = {
    "cases": "national_cumulative_confirmed_cases",
    "deaths": "national_cumulative_confirmed_deaths",
}
Q_NAMES = [
    "lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10",
    "median",
    "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90",
]
Q_PROBS = [i / 100 for i in range(5, 100, 5)]
HEADER = [
    "forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type",
    "horizon", "horizon_date", *Q_NAMES,
]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def read_series() -> dict[dt.date, dict[str, int | None]]:
    out: dict[dt.date, dict[str, int | None]] = {}
    with DATA_PATH.open(newline="") as f:
        for row in csv.DictReader(f):
            date = dt.date.fromisoformat(row["date"])
            out[date] = {
                metric: (int(row[col]) if row[col].strip() else None)
                for metric, col in METRICS.items()
            }
    return out


def next_sundays(date: dt.date, count: int = 4) -> list[dt.date]:
    days = (6 - date.weekday()) % 7
    if days == 0:
        days = 7
    first = date + dt.timedelta(days=days)
    return [first + dt.timedelta(days=7 * i) for i in range(count)]


def empirical_quantile(values: list[int], p: float) -> int:
    ordered = sorted(values)
    return ordered[max(0, math.ceil(p * len(ordered)) - 1)]


def quantiles(values: list[int]) -> list[int]:
    ordered = sorted(values)
    n = len(ordered)
    return [ordered[max(0, math.ceil(p * n) - 1)] for p in Q_PROBS]


def trend_age(t_days: float) -> float:
    half_life = PARAMS["trend_half_life_weeks"]
    decay = math.log(2.0) / half_life
    return (
        PARAMS["last_week_center_offset_days"] / 7.0
        + (1.0 - math.exp(-decay * t_days / 7.0)) / decay
    )


def intervals_for(anchor: dt.date, horizons: list[dt.date]) -> list[tuple[int, int]]:
    """Return inclusive day offsets after anchor for each required increment."""
    ends = [(date - anchor).days for date in horizons]
    starts = [1] + [ends[i - 1] + 1 for i in range(1, len(ends))]
    return list(zip(starts, ends))


def recent_weekly_additions(series, metric: str, anchor: dt.date) -> list[int]:
    weeks = PARAMS["trend_lookback_weeks"]
    values = []
    for k in range(weeks, 0, -1):
        start = anchor - dt.timedelta(days=7 * k)
        end = start + dt.timedelta(days=7)
        a, b = series[start][metric], series[end][metric]
        if a is None or b is None:
            raise ValueError(f"missing {metric} weekly endpoint at {start} or {end}")
        values.append(b - a)
    if min(values) <= 0:
        raise ValueError(f"nonpositive recent weekly addition for {metric}: {values}")
    return values


def reporting_log_sd(series, metric: str, anchor: dt.date) -> tuple[float, float, int]:
    increments = []
    lookback = PARAMS["daily_variation_lookback_days"]
    for lag in range(lookback, 0, -1):
        date = anchor - dt.timedelta(days=lag - 1)
        previous = date - dt.timedelta(days=1)
        if date not in series or previous not in series:
            continue
        a, b = series[previous][metric], series[date][metric]
        if a is not None and b is not None and b >= a:
            increments.append(b - a)
    if len(increments) < 2 or sum(increments) == 0:
        cv = 0.0
    else:
        mean = sum(increments) / len(increments)
        variance = sum((x - mean) ** 2 for x in increments) / (len(increments) - 1)
        cv = math.sqrt(variance) / mean
    aggregate_sd = math.sqrt(math.log(1.0 + cv * cv / 7.0))
    return max(PARAMS["weekly_report_log_sd_floor"], aggregate_sd), cv, len(increments)


def fit_metric(series, metric: str, anchor: dt.date, intervals) -> dict:
    weekly = recent_weekly_additions(series, metric, anchor)
    daily_rate = weekly[-1] / 7.0
    weekly_log_trend = (
        PARAMS["trend_shrinkage"]
        * math.log(weekly[-1] / weekly[0])
        / (len(weekly) - 1)
    )
    central = []
    for start, end in intervals:
        expected = 0.0
        for t in range(start, end + 1):
            expected += daily_rate * math.exp(
                weekly_log_trend * trend_age(t)
                + PARAMS["explicit_intervention_log_adjustment"] * t / 7.0
            )
        central.append(expected)
    report_sd, daily_cv, pairs = reporting_log_sd(series, metric, anchor)
    return {
        "weekly_additions": weekly,
        "daily_rate": daily_rate,
        "weekly_log_trend": weekly_log_trend,
        "undamped_weekly_multiplier": math.exp(weekly_log_trend),
        "central_interval_counts": central,
        "report_log_sd": report_sd,
        "daily_cv": daily_cv,
        "daily_pairs": pairs,
    }


def base_factors(rng: random.Random, intervals) -> list[tuple[float, float, list[float], list[float]]]:
    """Independent Gaussian components used by one metric for each path."""
    factors = []
    mids = [(start + end) / 2.0 for start, end in intervals]
    for _ in range(PARAMS["calibration_paths"]):
        level = rng.gauss(0.0, 1.0)
        trend = rng.gauss(0.0, 1.0)
        process, report = [], []
        state = 0.0
        previous_mid = 0.0
        for mid in mids:
            state += rng.gauss(0.0, 1.0) * math.sqrt((mid - previous_mid) / 7.0)
            process.append(state)
            report.append(rng.gauss(0.0, 1.0))
            previous_mid = mid
        factors.append((level, trend, process, report))
    return factors


def simulate_metric_from_factors(fit, intervals, scale: float, factors) -> tuple[list[list[int]], list[list[int]]]:
    news = [[] for _ in intervals]
    cums = [[] for _ in intervals]
    for level, trend, process, report in factors:
        running = 0
        for h, ((start, end), central) in enumerate(zip(intervals, fit["central_interval_counts"])):
            length = end - start + 1
            mid = (start + end) / 2.0
            shock = (
                PARAMS["level_log_sd"] * level
                + PARAMS["weekly_growth_log_sd"] * trend_age(mid) * trend
                + PARAMS["process_log_sd_per_sqrt_week"] * process[h]
                + fit["report_log_sd"] * math.sqrt(7.0 / length) * report[h]
            )
            value = max(0, int(math.floor(central * math.exp(scale * shock) + 0.5)))
            running += value
            news[h].append(value)
            cums[h].append(running)
    return news, cums


def interval_score(y: int, lo: int, hi: int, coverage: float) -> float:
    alpha = 1.0 - coverage
    return hi - lo + (2.0 / alpha) * max(lo - y, 0) + (2.0 / alpha) * max(y - hi, 0)


def wis(y: int, q: list[int]) -> float:
    score = 0.5 * abs(y - q[9])
    for i, coverage in enumerate([0.90, 0.80, 0.70, 0.60, 0.50, 0.40, 0.30, 0.20, 0.10]):
        alpha = 1.0 - coverage
        score += alpha / 2.0 * interval_score(y, q[i], q[18 - i], coverage)
    return score / 9.5


def calibration_origins(series, latest: dt.date) -> list[dt.date]:
    out = []
    origin = dt.date.fromisoformat(PARAMS["calibration_first_origin"])
    while origin + dt.timedelta(days=PARAMS["calibration_bridge_days"]) <= latest:
        out.append(origin)
        origin += dt.timedelta(days=PARAMS["calibration_origin_stride_days"])
    return out


def calibrate(series, metric: str, latest: dt.date) -> tuple[float, dict]:
    candidates = PARAMS["calibration_scale_grid"]
    records = {scale: [] for scale in candidates}
    origins = calibration_origins(series, latest)
    origin_details = []
    for oi, origin in enumerate(origins):
        horizons = [origin + dt.timedelta(days=9 + 7 * h) for h in range(4)]
        intervals = intervals_for(origin, horizons)
        fit = fit_metric(series, metric, origin, intervals)
        factors = base_factors(random.Random(PARAMS["seed"] + 1000 + oi), intervals)
        resolved = [h for h, date in enumerate(horizons) if date <= latest and series.get(date, {}).get(metric) is not None]
        if not resolved:
            continue
        anchor_value = series[origin][metric]
        normalization = max(1, fit["weekly_additions"][-1])
        detail = {"origin": str(origin), "resolved_horizons": [h + 1 for h in resolved], "fit": fit}
        origin_details.append(detail)
        for scale in candidates:
            news, cums = simulate_metric_from_factors(fit, intervals, scale, factors)
            for h in resolved:
                endpoint = horizons[h]
                previous_endpoint = origin if h == 0 else horizons[h - 1]
                observed_new = series[endpoint][metric] - series[previous_endpoint][metric]
                observed_cum_increase = series[endpoint][metric] - anchor_value
                for kind, observed, draws in (
                    ("new", observed_new, news[h]),
                    ("cumulative", observed_cum_increase, cums[h]),
                ):
                    q = quantiles(draws)
                    records[scale].append({
                        "origin": str(origin), "horizon": h + 1, "type": kind,
                        "observed": observed, "quantiles": q,
                        "normalized_wis": wis(observed, q) / normalization,
                    })
    summaries = {}
    passing = []
    for scale, scores in records.items():
        coverages = {}
        for pct, lo_index in [(50, 4), (80, 1), (90, 0)]:
            covered = sum(s["quantiles"][lo_index] <= s["observed"] <= s["quantiles"][18 - lo_index] for s in scores)
            coverages[str(pct)] = covered / len(scores)
        mean_wis = sum(s["normalized_wis"] for s in scores) / len(scores)
        summaries[str(scale)] = {"n_scores": len(scores), "coverage": coverages, "mean_normalized_wis": mean_wis}
        if all(coverages[k] >= v for k, v in PARAMS["calibration_min_coverage"].items()):
            passing.append((mean_wis, scale))
    selected = min(passing)[1] if passing else max(candidates)
    return selected, {
        "origins": [str(x) for x in origins],
        "origin_details": origin_details,
        "candidate_summaries": summaries,
        "selected_scale": selected,
        "selection_rule": "lowest mean normalized WIS among scales meeting pooled 50/80/90 coverage floors; largest scale if none pass",
        "selected_scores": records[selected],
        "had_passing_candidate": bool(passing),
    }


def correlated_pair(rng: random.Random, rho: float) -> tuple[float, float]:
    a = rng.gauss(0.0, 1.0)
    b = rho * a + math.sqrt(1.0 - rho * rho) * rng.gauss(0.0, 1.0)
    return a, b


def simulate_joint(fits, intervals, scales, anchors):
    rng = random.Random(PARAMS["seed"])
    metrics = ["cases", "deaths"]
    new_draws = {m: [[] for _ in intervals] for m in metrics}
    cum_draws = {m: [[] for _ in intervals] for m in metrics}
    mids = [(a + b) / 2.0 for a, b in intervals]
    cap_count = 0
    for _ in range(PARAMS["final_paths"]):
        level = dict(zip(metrics, correlated_pair(rng, PARAMS["case_death_gaussian_correlation"])))
        trend = dict(zip(metrics, correlated_pair(rng, PARAMS["case_death_gaussian_correlation"])))
        process = {m: 0.0 for m in metrics}
        running = {m: 0 for m in metrics}
        previous_mid = 0.0
        for h, ((start, end), mid) in enumerate(zip(intervals, mids)):
            process_z = dict(zip(metrics, correlated_pair(rng, PARAMS["case_death_gaussian_correlation"])))
            report_z = dict(zip(metrics, correlated_pair(rng, PARAMS["case_death_gaussian_correlation"])))
            for m in metrics:
                process[m] += process_z[m] * math.sqrt((mid - previous_mid) / 7.0)
                length = end - start + 1
                shock = (
                    PARAMS["level_log_sd"] * level[m]
                    + PARAMS["weekly_growth_log_sd"] * trend_age(mid) * trend[m]
                    + PARAMS["process_log_sd_per_sqrt_week"] * process[m]
                    + fits[m]["report_log_sd"] * math.sqrt(7.0 / length) * report_z[m]
                )
                value = max(0, int(math.floor(fits[m]["central_interval_counts"][h] * math.exp(scales[m] * shock) + 0.5)))
                running[m] += value
                new_draws[m][h].append(value)
            if PARAMS["death_cumulative_cap_at_cases"] and anchors["deaths"] + running["deaths"] > anchors["cases"] + running["cases"]:
                excess = anchors["deaths"] + running["deaths"] - anchors["cases"] - running["cases"]
                running["deaths"] -= excess
                new_draws["deaths"][h][-1] -= excess
                cap_count += 1
            for m in metrics:
                cum_draws[m][h].append(anchors[m] + running[m])
            previous_mid = mid
    return new_draws, cum_draws, cap_count


def versioned_path(directory: Path, stem: str, suffix: str) -> Path:
    candidate = directory / f"{stem}{suffix}"
    if not candidate.exists():
        return candidate
    version = 2
    while (directory / f"{stem}_v{version}{suffix}").exists():
        version += 1
    return directory / f"{stem}_v{version}{suffix}"


def build_rows(anchor, horizons, anchors, new_draws, cum_draws):
    rows = []
    for metric in ["cases", "deaths"]:
        for kind, draws_by_h in [("new", new_draws[metric]), ("cumulative", cum_draws[metric])]:
            for h, (date, draws) in enumerate(zip(horizons, draws_by_h), 1):
                q = quantiles(draws)
                row = {
                    "forecast_date": str(FORECAST_DATE), "anchor_date": str(anchor),
                    "days_from_anchor": (date - anchor).days, "country": "DRC",
                    "metric": metric, "type": kind, "horizon": f"+{h}",
                    "horizon_date": str(date),
                }
                row.update(dict(zip(Q_NAMES, q)))
                rows.append(row)
    return rows


def validate_rows(rows, anchors) -> list[str]:
    errors = []
    if len(rows) != 16:
        errors.append(f"expected 16 rows, found {len(rows)}")
    keys = {(r["metric"], r["type"], r["horizon"]) for r in rows}
    if len(keys) != 16:
        errors.append("metric/type/horizon rows are not unique and complete")
    for r in rows:
        try:
            q = [int(r[name]) for name in Q_NAMES]
        except Exception:
            errors.append(f"noninteger quantile in {r.get('metric')}/{r.get('type')}/{r.get('horizon')}")
            continue
        if min(q) < 0 or q != sorted(q):
            errors.append(f"negative or unordered quantiles in {r['metric']}/{r['type']}/{r['horizon']}")
        if r["country"] != "DRC":
            errors.append("country is not DRC")
        date = dt.date.fromisoformat(r["horizon_date"])
        if date.weekday() != 6 or date <= FORECAST_DATE:
            errors.append(f"invalid Sunday horizon {date}")
        if int(r["days_from_anchor"]) != (date - dt.date.fromisoformat(r["anchor_date"])).days:
            errors.append(f"bad day offset at {r['metric']}/{r['type']}/{r['horizon']}")
    lookup = {(r["metric"], r["type"], r["horizon"]): r for r in rows}
    for metric in METRICS:
        new1 = lookup[(metric, "new", "+1")]
        cum1 = lookup[(metric, "cumulative", "+1")]
        for name in Q_NAMES:
            if int(cum1[name]) != anchors[metric] + int(new1[name]):
                errors.append(f"+1 translation failed for {metric}/{name}")
        for name in Q_NAMES:
            vals = [int(lookup[(metric, "cumulative", f"+{h}")][name]) for h in range(1, 5)]
            if vals != sorted(vals) or min(vals) < anchors[metric]:
                errors.append(f"cumulative monotonicity failed for {metric}/{name}")
    return errors


def read_and_validate(path: Path, series) -> None:
    with path.open(newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != HEADER:
            raise SystemExit(f"header mismatch: {reader.fieldnames}")
        rows = list(reader)
    anchor_date = dt.date.fromisoformat(rows[0]["anchor_date"])
    anchors = {m: series[anchor_date][m] for m in METRICS}
    errors = validate_rows(rows, anchors)
    if errors:
        raise SystemExit("validation failed: " + "; ".join(errors))
    print(json.dumps({"validated": str(path), "rows": len(rows), "status": "ok"}, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--validate", type=Path)
    args = parser.parse_args()
    series = read_series()
    if args.validate:
        read_and_validate(args.validate, series)
        return

    eligible = [d for d, vals in series.items() if d <= FORECAST_DATE and any(vals[m] is not None for m in METRICS)]
    anchor = max(eligible)
    anchors = {m: series[anchor][m] for m in METRICS}
    if any(value is None for value in anchors.values()):
        raise SystemExit("both metrics must be present at the shared anchor")
    horizons = next_sundays(FORECAST_DATE)
    intervals = intervals_for(anchor, horizons)
    fits = {m: fit_metric(series, m, anchor, intervals) for m in METRICS}
    scales, calibration = {}, {}
    for metric in METRICS:
        scales[metric], calibration[metric] = calibrate(series, metric, anchor)
    new_draws, cum_draws, cap_count = simulate_joint(fits, intervals, scales, anchors)
    rows = build_rows(anchor, horizons, anchors, new_draws, cum_draws)
    errors = validate_rows(rows, anchors)
    if errors:
        raise SystemExit("validation failed: " + "; ".join(errors))

    FORECAST_DIR.mkdir(parents=True, exist_ok=True)
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)
    output = versioned_path(FORECAST_DIR, f"{FORECAST_DATE}_full", ".csv")
    with output.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)
    version_tail = output.stem.removeprefix(f"{FORECAST_DATE}_full")
    audit_path = AUDIT_DIR / f"{FORECAST_DATE}_numbers_forecast_audit{version_tail}.json"
    audit = {
        "forecast_date": str(FORECAST_DATE), "issue_time": ISSUE_TIME,
        "data_path": str(DATA_PATH.relative_to(ROOT)), "data_sha256": sha256(DATA_PATH),
        "script_path": str(Path(__file__).relative_to(ROOT)), "script_sha256": sha256(Path(__file__)),
        "output_path": str(output.relative_to(ROOT)), "output_sha256": sha256(output),
        "anchor_date": str(anchor), "anchors": anchors,
        "horizons": [str(x) for x in horizons], "interval_day_offsets": intervals,
        "parameters": PARAMS, "fits": fits, "calibration": calibration,
        "selected_scales": scales, "death_cap_activations": cap_count,
        "validation": {"status": "ok", "errors": errors, "row_count": len(rows)},
        "output_rows": rows,
    }
    with audit_path.open("w") as f:
        json.dump(audit, f, indent=2)
        f.write("\n")
    print(json.dumps({
        "output": str(output.relative_to(ROOT)), "audit": str(audit_path.relative_to(ROOT)),
        "anchor_date": str(anchor), "anchors": anchors, "selected_scales": scales,
        "fits": fits, "death_cap_activations": cap_count,
    }, indent=2))


if __name__ == "__main__":
    main()
