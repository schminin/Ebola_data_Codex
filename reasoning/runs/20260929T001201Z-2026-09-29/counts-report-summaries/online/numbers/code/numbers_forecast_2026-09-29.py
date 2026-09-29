"""Reported confirmed counts only; run from /work with Python 3.12 + NumPy.

Reproduce: PYTHONPATH=tmp/python_deps python reasoning/code/numbers_forecast_2026-09-29.py
No raw biological/clinical sources are accessed. All counts come from SERIES.
Outputs receive a common next-free suffix; existing artifacts are never replaced.
All substantive modeling choices are named in P and explained in the report.
"""
import csv
import datetime as dt
import hashlib
import json
import math
from pathlib import Path
import sys
import numpy as np

FORECAST_DATE = dt.date(2026, 9, 29)
ISSUE_TIME = "2026-09-29T08:48:40Z"
SERIES = Path("data/processed/DRC_numerical_data_daily.csv")
METRICS = ("cases", "deaths")
Q_NAMES = [f"lo{x}" for x in range(90, 0, -10)] + ["median"] + [f"hi{x}" for x in range(10, 100, 10)]
PROBS = np.arange(1, 20) / 20
HEADER = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon", "horizon_date"] + Q_NAMES
P = {
    "fit_weeks": 4,
    "fit_weights_oldest_first": [1, 2, 3, 4],
    "trend_shrinkage": 0.65,
    "weekly_trend_retention": 0.80,
    "extra_intervention_log_effect_per_week": 0.0,
    "log_level_sd": 0.12,
    "weekly_log_slope_sd": 0.10,
    "log_process_sd_per_sqrt_week": 0.12,
    "cross_metric_latent_correlation": 0.65,
    "daily_gamma_shape": 12.0,
    "uncertainty_scale_candidates": [0.75, 1.0, 1.25, 1.5, 1.6, 1.7, 1.8, 2.0],
    "minimum_pooled_90_coverage_each_type": 0.90,
    "calibration_start": "2026-07-04",
    "calibration_recency_half_life_weeks": 6.0,
    "calibration_paths": 12000,
    "final_paths": 200000,
    "calibration_seed": 929000,
    "final_seed": 20260929,
    "quantile_method": "inverted_cdf",
    "negative_revisions": "reject; not present at fitted or evaluation endpoints",
    "missing_weekly_endpoint": "skip origin; never replace missing with zero",
    "cumulative_death_constraint": "cap daily deaths at cumulative cases minus preceding cumulative deaths",
}


def read_series():
    result = {}
    for row in csv.DictReader(SERIES.open()):
        day = dt.date.fromisoformat(row["date"])
        if day > FORECAST_DATE:
            continue
        result[day] = {m: int(row[f"national_cumulative_confirmed_{m}"]) if row[f"national_cumulative_confirmed_{m}"] else None for m in METRICS}
    return result


DATA = read_series()
ANCHOR_DATE = max(d for d, x in DATA.items() if any(v is not None for v in x.values()))


def value(day, metric):
    return DATA.get(day, {}).get(metric)


def anchors(day):
    return np.array([next(DATA[d][m] for d in sorted(DATA, reverse=True) if d <= day and DATA[d][m] is not None) for m in METRICS], dtype=np.int64)


def sundays_after(day):
    first = day + dt.timedelta(days=(6 - day.weekday()) % 7 or 7)
    return [first + dt.timedelta(days=7 * h) for h in range(4)]


def fit(day):
    # Weekly observations are totals over days ending at these exact endpoints.
    ends = [day - dt.timedelta(days=7 * j) for j in reversed(range(P["fit_weeks"] + 1))]
    totals = [[value(d, m) for d in ends] for m in METRICS]
    if any(v is None for row in totals for v in row):
        raise ValueError("missing weekly endpoint")
    increments = np.diff(np.array(totals), axis=1)
    if np.any(increments <= 0):
        raise ValueError("nonpositive weekly increment")
    x = np.arange(1 - P["fit_weeks"], 1)
    w = np.array(P["fit_weights_oldest_first"], dtype=float)
    xm = np.average(x, weights=w)
    y = np.log(increments)
    ym = np.average(y, axis=1, weights=w)
    slope = np.sum(w * (x - xm) * (y - ym[:, None]), axis=1) / np.sum(w * (x - xm) ** 2)
    intercept = ym - slope * xm
    growth = P["trend_shrinkage"] * slope + P["extra_intervention_log_effect_per_week"]
    return {"ends": [d.isoformat() for d in ends[1:]], "weekly_increments": increments.tolist(), "log_weekly_level": intercept.tolist(), "raw_log_slope": slope.tolist(), "damped_initial_log_slope": growth.tolist()}


def effective_time(t):
    decay = -math.log(P["weekly_trend_retention"])
    return -np.expm1(-decay * t) / decay


def simulate(day, lengths, fitted, scale, n, seed):
    rng = np.random.default_rng(seed)
    rho = P["cross_metric_latent_correlation"]
    def paired_normal():
        a = rng.standard_normal(n)
        b = rho * a + math.sqrt(1 - rho**2) * rng.standard_normal(n)
        return np.stack([a, b])
    level = P["log_level_sd"] * scale * paired_normal()
    slope_error = P["weekly_log_slope_sd"] * scale * paired_normal()
    brownian = np.zeros((2, n))
    log_level = np.array(fitted["log_weekly_level"])[:, None] - math.log(7)
    growth = np.array(fitted["damped_initial_log_slope"])[:, None]
    totals = np.repeat(anchors(day)[:, None], n, axis=1)
    increments = np.zeros((2, n, 4), dtype=np.int64)
    deterministic = np.zeros((2, 4))
    interval = 0
    boundaries = np.cumsum(lengths)
    caps = 0
    for d in range(1, int(boundaries[-1]) + 1):
        # Last fitted weekly total is centred 3.5 days before the anchor.
        t = 0.5 + (d - 0.5) / 7
        H = effective_time(t)
        brownian += P["log_process_sd_per_sqrt_week"] * scale / math.sqrt(7) * paired_normal()
        baseline_log_rate = log_level + growth * H
        rate = np.exp(baseline_log_rate + level + slope_error * H + brownian)
        shape = P["daily_gamma_shape"] / scale**2
        daily = rng.poisson(rng.gamma(shape, rate / shape))
        available = totals[0] + daily[0] - totals[1]
        caps += int(np.sum(daily[1] > available))
        daily[1] = np.minimum(daily[1], available)
        totals += daily
        increments[:, :, interval] += daily
        deterministic[:, interval] += np.exp(baseline_log_rate[:, 0])
        if d == boundaries[interval]:
            interval += 1
    cumulative = anchors(day)[:, None, None] + np.cumsum(increments, axis=2)
    assert np.all(increments >= 0)
    assert np.all(cumulative[1] <= cumulative[0])
    assert np.array_equal(cumulative, anchors(day)[:, None, None] + np.cumsum(increments, axis=2))
    return increments, cumulative, deterministic, caps


def quantiles(paths):
    # Shape: metric, horizon, quantile. Order statistic guarantees integer output
    # and exact translation by the anchor at +1 without rounding inconsistencies.
    return np.quantile(paths, PROBS, axis=1, method=P["quantile_method"]).transpose(1, 2, 0).astype(np.int64)


def wis(q, y):
    total = 0.5 * abs(y - q[9])
    for i in range(9):
        alpha = 2 * PROBS[i]
        lo, hi = q[i], q[18-i]
        score = hi - lo + 2/alpha * max(lo-y, 0) + 2/alpha * max(y-hi, 0)
        total += alpha/2 * score
    return total / 9.5


def historical_origins():
    day = dt.date.fromisoformat(P["calibration_start"])
    out = []
    while day + dt.timedelta(days=8) <= ANCHOR_DATE:
        try:
            f = fit(day)
        except ValueError:
            day += dt.timedelta(days=7)
            continue
        # Emulate Tuesday issue time and a Saturday anchor: +1 is eight days.
        targets = [day + dt.timedelta(days=8 + 7*h) for h in range(4)]
        observed = {}
        for m, metric in enumerate(METRICS):
            for h, end in enumerate(targets):
                begin = day if h == 0 else targets[h-1]
                a, b = value(begin, metric), value(end, metric)
                if a is not None and b is not None and end <= ANCHOR_DATE:
                    assert b >= a
                    observed[(m, h)] = (b-a, b)
        if observed:
            out.append((day, f, observed))
        day += dt.timedelta(days=7)
    return out


def calibrate():
    origins = historical_origins()
    scores, details = {}, {}
    for scale in P["uncertainty_scale_candidates"]:
        cells = {(m, h): [] for m in range(2) for h in range(4)}
        records = []
        for j, (day, fitted, observed) in enumerate(origins):
            new, cum, _, _ = simulate(day, [8, 7, 7, 7], fitted, scale, P["calibration_paths"], P["calibration_seed"] + j)
            nq, cq = quantiles(new), quantiles(cum)
            age_weeks = (ANCHOR_DATE - day).days / 7
            weight = 2 ** (-age_weeks / P["calibration_recency_half_life_weeks"])
            for (m, h), (y, yc) in observed.items():
                norm = fitted["weekly_increments"][m][-1]
                s = wis(nq[m, h], y) / norm
                cells[(m, h)].append((s, weight))
                records.append({"origin": day.isoformat(), "metric": METRICS[m], "horizon": h+1, "observed_new": y, "observed_cumulative": yc, "new_quantiles": nq[m, h].tolist(), "cumulative_quantiles": cq[m, h].tolist(), "normalized_wis": s})
        objective = np.mean([np.average([s for s, w in v], weights=[w for s, w in v]) for v in cells.values()])
        scores[str(scale)] = float(objective)
        details[str(scale)] = records
    # Guard against a good average WIS concealing poorly covered outer tails.
    outer_coverage = {str(s): {kind: np.mean([r[f"{kind}_quantiles"][0] <= r[f"observed_{kind}"] <= r[f"{kind}_quantiles"][-1] for r in details[str(s)]]) for kind in ["new", "cumulative"]} for s in P["uncertainty_scale_candidates"]}
    eligible = [s for s in P["uncertainty_scale_candidates"] if min(outer_coverage[str(s)].values()) >= P["minimum_pooled_90_coverage_each_type"]]
    assert eligible, "Expand uncertainty candidates; outer-interval coverage is insufficient"
    selected = min(eligible, key=lambda s: scores[str(s)])
    records = details[str(selected)]
    coverage = {}
    for kind in ["new", "cumulative"]:
        coverage[kind] = {}
        for width in range(10, 100, 10):
            i = (90-width)//10
            hits = sum(r[f"{kind}_quantiles"][i] <= r[f"observed_{kind}"] <= r[f"{kind}_quantiles"][18-i] for r in records)
            coverage[kind][str(width)] = {"hits": hits, "n": len(records), "fraction": hits/len(records)}
    return selected, {"objective_by_scale": scores, "outer_coverage_by_scale": outer_coverage, "selected_scale": selected, "coverage": coverage, "records": records, "origins": [d.isoformat() for d, _, _ in origins]}


def validate(rows, anchor):
    assert len(rows) == 16
    assert list(rows[0]) == HEADER
    for r in rows:
        assert r["country"] == "DRC"
        q = np.array([r[k] for k in Q_NAMES])
        assert np.all(q >= 0) and np.all(np.diff(q) >= 0)
        assert all(isinstance(r[k], int) for k in Q_NAMES)
        target = dt.date.fromisoformat(r["horizon_date"])
        assert target.weekday() == 6 and target > FORECAST_DATE
        assert r["days_from_anchor"] == (target - ANCHOR_DATE).days
    for m, metric in enumerate(METRICS):
        n = [r for r in rows if r["metric"] == metric and r["type"] == "new"]
        c = [r for r in rows if r["metric"] == metric and r["type"] == "cumulative"]
        assert len(n) == len(c) == 4
        nq = np.array([[r[k] for k in Q_NAMES] for r in n])
        cq = np.array([[r[k] for k in Q_NAMES] for r in c])
        assert np.all(cq >= anchor[m]) and np.all(np.diff(cq, axis=0) >= 0)
        assert np.array_equal(cq[0], anchor[m] + nq[0])
        assert [r["horizon"] for r in n] == ["+1", "+2", "+3", "+4"]
    assert len({(r["metric"], r["type"], r["horizon"]) for r in rows}) == 16


def main():
    horizons = sundays_after(FORECAST_DATE)
    days = [(d-ANCHOR_DATE).days for d in horizons]
    lengths = [days[0]] + np.diff(days).tolist()
    assert lengths[1:] == [7, 7, 7]
    fitted = fit(ANCHOR_DATE)
    scale, calibration = calibrate()
    new, cum, baseline, caps = simulate(ANCHOR_DATE, lengths, fitted, scale, P["final_paths"], P["final_seed"])
    nq, cq = quantiles(new), quantiles(cum)
    rows = []
    for m, metric in enumerate(METRICS):
        for kind, quant in [("new", nq), ("cumulative", cq)]:
            for h, target in enumerate(horizons):
                row = dict(zip(HEADER[:8], [FORECAST_DATE.isoformat(), ANCHOR_DATE.isoformat(), days[h], "DRC", metric, kind, f"+{h+1}", target.isoformat()]))
                row.update({name: int(v) for name, v in zip(Q_NAMES, quant[m, h])})
                rows.append(row)
    validate(rows, anchors(ANCHOR_DATE))
    suffix = ""
    version = 1
    while any(p.exists() for p in [Path(f"forecasts/numbers/{FORECAST_DATE}_full{suffix}.csv"), Path(f"reasoning/{FORECAST_DATE}_numbers-forecast-full{suffix}.md"), Path(f"reasoning/code/{FORECAST_DATE}_numbers-diagnostics{suffix}.json")]):
        version += 1
        suffix = f"_v{version}"
    csv_path = Path(f"forecasts/numbers/{FORECAST_DATE}_full{suffix}.csv")
    diagnostic_path = Path(f"reasoning/code/{FORECAST_DATE}_numbers-diagnostics{suffix}.json")
    report_path = Path(f"reasoning/{FORECAST_DATE}_numbers-forecast-full{suffix}.md")
    with csv_path.open("x", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)
    diagnostics = {"forecast_date": str(FORECAST_DATE), "issue_time": ISSUE_TIME, "anchor_date": str(ANCHOR_DATE), "anchor": dict(zip(METRICS, anchors(ANCHOR_DATE).tolist())), "parameters": P, "fit": fitted, "interval_lengths": lengths, "deterministic_interval_totals": baseline.tolist(), "calibration": calibration, "constraint_activations": caps, "new_path_correlations": {m: np.corrcoef(new[j].T).tolist() for j,m in enumerate(METRICS)}, "series_sha256": hashlib.sha256(SERIES.read_bytes()).hexdigest(), "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), "numpy_version": np.__version__, "python_version": sys.version, "csv": str(csv_path), "report": str(report_path), "validation": "passed: schema, rows, quantiles, nonnegativity, dates, path coherence, cumulative monotonicity, +1 translation, cumulative deaths <= cases"}
    diagnostic_path.write_text(json.dumps(diagnostics, indent=2) + "\n")
    print(json.dumps({k: diagnostics[k] for k in ["anchor", "fit", "deterministic_interval_totals", "constraint_activations", "csv", "report", "validation"]}, indent=2))
    print("Calibration:", calibration["objective_by_scale"], "Selected:", scale)
    print("Coverage:", json.dumps(calibration["coverage"]))
    print("Diagnostics:", diagnostic_path)


if __name__ == "__main__":
    main()
