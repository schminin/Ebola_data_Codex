"""Reported confirmed DRC counts only. Run from /work with NumPy available.

All statistical judgments are named in P and explained in the companion report.
No web counts, biological parameters, or hidden-burden multipliers enter this model.
"""
import csv
import datetime as dt
import hashlib
import json
import math
import platform
from pathlib import Path

import numpy as np

P = {
    "fit_weeks": 4, "fit_weights_oldest_first": [1, 2, 3, 4],
    "latest_week_log_level_weight": 0.75, "trend_shrinkage": 0.35,
    "weekly_trend_retention": 0.8, "extra_intervention_log_effect_per_week": 0.0,
    "log_level_sd": 0.12, "weekly_log_slope_sd": 0.10,
    "log_process_sd_per_sqrt_week": 0.12,
    "cross_metric_latent_correlation": 0.65, "daily_gamma_shape": 12.0,
    "scale_candidates": [0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.5],
    "uncertainty_scale_floor": 1.0,
    "minimum_90_coverage_each_type": 0.90,
    "minimum_recent_90_coverage_each_type": 0.90,
    "calibration_first_origin": "2026-08-02", "recent_origin_count": 3,
    "calibration_recency_half_life_weeks": 6.0,
    "calibration_paths": 16000, "final_paths": 300000,
    "calibration_seed": 1020000, "final_seed": 20261020,
    "weekly_interval_days": 7, "horizon_count": 4,
    "quantile_method": "inverted_cdf",
    "missing_endpoint_policy": "skip, no interpolation or zero filling",
    "negative_increment_policy": "reject",
    "cumulative_death_constraint": "cap at cumulative cases",
}
METRICS = ["cases", "deaths"]
QCOLS = [f"lo{x}" for x in range(90, 0, -10)] + ["median"] + [f"hi{x}" for x in range(10, 100, 10)]
PROBS = np.arange(1, 20) / 20
HEADER = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon", "horizon_date"] + QCOLS
SOURCE = Path("data/processed/DRC_numerical_data_daily.csv")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def load_data(cutoff):
    data = {}
    for row in csv.DictReader(SOURCE.open()):
        date = dt.date.fromisoformat(row["date"])
        if date > cutoff.date():
            continue
        data[date] = [int(row[f"national_cumulative_confirmed_{m}"]) if row[f"national_cumulative_confirmed_{m}"] else None for m in METRICS]
    return data


def value(data, date):
    vals = data[date]
    if any(v is None for v in vals):
        raise KeyError(f"Missing exact endpoint {date}")
    return np.array(vals, dtype=np.int64)


def fit(data, origin):
    ends = [origin - dt.timedelta(days=7*j) for j in range(P["fit_weeks"], -1, -1)]
    counts = np.array([value(data, d) for d in ends])
    weeks = np.diff(counts, axis=0)
    if np.any(weeks <= 0):
        raise ValueError("Nonpositive fitted weekly increment")
    x = np.arange(1-P["fit_weeks"], 1)
    w = np.array(P["fit_weights_oldest_first"])
    xbar = np.average(x, weights=w)
    y = np.log(weeks)
    ybar = np.average(y, axis=0, weights=w)
    b = np.sum(w[:, None]*(x-xbar)[:, None]*(y-ybar), axis=0)/np.sum(w*(x-xbar)**2)
    a = ybar-b*xbar
    blend = P["latest_week_log_level_weight"]
    A = (1-blend)*a + blend*y[-1]
    g = P["trend_shrinkage"]*b + P["extra_intervention_log_effect_per_week"]
    return {"origin": str(origin), "week_ends": list(map(str, ends[1:])), "weekly_counts": weeks.tolist(),
            "a": a.tolist(), "b": b.tolist(), "A": A.tolist(), "g": g.tolist(),
            "anchor": value(data, origin).tolist()}


def simulate(f, days, scale, n, seed):
    rng = np.random.default_rng(seed)
    rho = P["cross_metric_latent_correlation"]

    def shock():
        z = rng.standard_normal((n, 2))
        z[:, 1] = rho*z[:, 0] + math.sqrt(1-rho*rho)*z[:, 1]
        return z

    level = scale*P["log_level_sd"]*shock()
    slope = scale*P["weekly_log_slope_sd"]*shock()
    walk = np.zeros((n, 2))
    new = np.zeros((n, len(days), 2), dtype=np.int64)
    cumulative = np.tile(np.array(f["anchor"]), (n, 1))
    deterministic = np.zeros((len(days), 2))
    decay = -math.log(P["weekly_trend_retention"])
    shape = P["daily_gamma_shape"]/(scale*scale)
    cap_count = 0
    for d in range(1, days[-1]+1):
        h = int(np.searchsorted(days, d))
        t = 0.5 + (d-0.5)/7
        H = -math.expm1(-decay*t)/decay
        baseline = np.array(f["A"])-math.log(7)+np.array(f["g"])*H
        deterministic[h] += np.exp(baseline)
        walk += scale*P["log_process_sd_per_sqrt_week"]/math.sqrt(7)*shock()
        rate = np.exp(baseline+level+slope*H+walk)
        draw = rng.poisson(rng.gamma(shape, rate/shape))
        available = cumulative[:, 0]+draw[:, 0]-cumulative[:, 1]
        cap_count += int(np.count_nonzero(draw[:, 1] > available))
        draw[:, 1] = np.minimum(draw[:, 1], available)
        assert np.all(draw >= 0)
        cumulative += draw
        new[:, h, :] += draw
    cum = np.array(f["anchor"])+np.cumsum(new, axis=1)
    assert np.array_equal(cum[:, -1], cumulative)
    assert np.all(cum[:, :, 1] <= cum[:, :, 0])
    return new, cum, {"death_cap_path_days": cap_count, "total_path_days": n*days[-1],
                      "deterministic_interval_counts": deterministic.tolist(),
                      "new_horizon_correlation": [np.corrcoef(new[:, :, m], rowvar=False).tolist() for m in range(2)]}


def quantiles(paths):
    return np.quantile(paths, PROBS, axis=0, method=P["quantile_method"]).astype(np.int64)


def wis(q, y):
    score = 0.5*abs(y-q[9])
    for i in range(9):
        alpha = (i+1)/10
        lo, hi = q[i], q[18-i]
        score += alpha/2*(hi-lo) + max(lo-y, 0) + max(y-hi, 0)
    return float(score/9.5)


def calibrate(data, anchor, days):
    origins, skipped = [], []
    o = dt.date.fromisoformat(P["calibration_first_origin"])
    # Same weekday and bridge length as final forecast; at least +1 must be observed.
    assert o.weekday() == anchor.weekday()
    while o+dt.timedelta(days=days[0]) <= anchor:
        try:
            f = fit(data, o)
            value(data, o+dt.timedelta(days=days[0]))
            origins.append((o, f))
        except (KeyError, ValueError) as error:
            skipped.append({"origin": str(o), "reason": str(error)})
        o += dt.timedelta(days=7)
    recent = {str(o) for o, _ in origins[-P["recent_origin_count"]:]}
    scores = []
    for scale in P["scale_candidates"]:
        observations = []
        for j, (o, f) in enumerate(origins):
            new, cum, _ = simulate(f, days, scale, P["calibration_paths"], P["calibration_seed"]+j)
            qn, qc = quantiles(new), quantiles(cum)
            for h, distance in enumerate(days):
                target = o+dt.timedelta(days=distance)
                if target > anchor:
                    continue
                previous = o if h == 0 else o+dt.timedelta(days=days[h-1])
                try:
                    yc = value(data, target)
                    yn = yc-value(data, previous)
                except KeyError:
                    continue
                assert np.all(yn >= 0)
                for typ, yy, qq in [("new", yn, qn), ("cumulative", yc, qc)]:
                    for m, metric in enumerate(METRICS):
                        q = qq[:, h, m].tolist()
                        observations.append({"origin": str(o), "target": str(target), "h": h+1,
                          "metric": metric, "type": typ, "observed": int(yy[m]), "quantiles": q,
                          "wis": wis(q, yy[m]), "normalized_wis": wis(q, yy[m])/f["weekly_counts"][-1][m],
                          "weight": 2**(-((anchor-o).days/7)/P["calibration_recency_half_life_weeks"]),
                          "recent": str(o) in recent})
        coverage = {}
        for typ in ["new", "cumulative"]:
            for subset in ["all", "recent"]:
                rows = [r for r in observations if r["type"] == typ and (subset == "all" or r["recent"])]
                coverage[f"{subset}_{typ}"] = {str(x): float(np.mean([r["quantiles"][9-x//10] <= r["observed"] <= r["quantiles"][9+x//10] for r in rows])) for x in range(10, 100, 10)}
                coverage[f"{subset}_{typ}_n"] = len(rows)
        cell_scores = []
        for m in METRICS:
            for h in range(1, 5):
                rows = [r for r in observations if r["type"] == "new" and r["metric"] == m and r["h"] == h]
                cell_scores.append(np.average([r["normalized_wis"] for r in rows], weights=[r["weight"] for r in rows]))
        eligible = scale >= P["uncertainty_scale_floor"] and all(
            coverage[f"{subset}_{typ}"]["90"] >= P["minimum_90_coverage_each_type" if subset == "all" else "minimum_recent_90_coverage_each_type"]
            for subset in ["all", "recent"] for typ in ["new", "cumulative"])
        scores.append({"scale": scale, "normalized_wis": float(np.mean(cell_scores)), "coverage": coverage,
                       "eligible": eligible, "observations": observations})
    eligible = [r for r in scores if r["eligible"]]
    if not eligible:
        raise RuntimeError("No uncertainty candidate meets coverage guards")
    selected = min(eligible, key=lambda r: r["normalized_wis"])
    return {"selected_scale": selected["scale"], "origins": [str(o) for o, _ in origins],
            "skipped_origins": skipped, "recent_origins": sorted(recent), "candidates": scores}


def prior_comparison(data, cutoff):
    results = []
    for p in sorted(Path("prior_forecasts/numbers").glob("*_full*.csv")):
        for r in csv.DictReader(p.open()):
            target = dt.date.fromisoformat(r["horizon_date"])
            if target >= cutoff.date() or target not in data:
                continue
            m = METRICS.index(r["metric"])
            try:
                observed = int(value(data, target)[m])
                if r["type"] == "new":
                    previous = dt.date.fromisoformat(r["anchor_date"]) if r["horizon"] == "+1" else target-dt.timedelta(days=7)
                    observed -= int(value(data, previous)[m])
            except KeyError:
                continue
            q = [int(r[k]) for k in QCOLS]
            results.append({"path": str(p), "metric": r["metric"], "type": r["type"], "target": str(target),
                "observed": observed, "median": int(r["median"]), "observed_minus_median": observed-int(r["median"]),
                "lo90": q[0], "hi90": q[-1], "wis": wis(q, observed),
                "interval_hits": {str(x): q[9-x//10] <= observed <= q[9+x//10] for x in range(10, 100, 10)}})
    return results


def rows_from_paths(new, cum, forecast_date, anchor, horizons):
    rows = []
    for m, metric in enumerate(METRICS):
        for typ, paths in [("new", new), ("cumulative", cum)]:
            q = quantiles(paths)
            for h, target in enumerate(horizons):
                row = dict(zip(HEADER[:8], [str(forecast_date), str(anchor), (target-anchor).days, "DRC", metric, typ, f"+{h+1}", str(target)]))
                row.update(dict(zip(QCOLS, map(int, q[:, h, m]))))
                rows.append(row)
    return rows


def validate(rows, anchors):
    assert len(rows) == 16
    assert len({(r["metric"], r["type"], r["horizon"]) for r in rows}) == 16
    for r in rows:
        assert list(r) == HEADER
        q = [r[k] for k in QCOLS]
        assert all(isinstance(v, int) and v >= 0 for v in q)
        assert q == sorted(q)
        assert r["country"] == "DRC"
        target = dt.date.fromisoformat(r["horizon_date"])
        origin = dt.date.fromisoformat(r["anchor_date"])
        assert (target-origin).days == r["days_from_anchor"]
        assert target.weekday() == 6 and target > dt.date.fromisoformat(r["forecast_date"])
    for m, metric in enumerate(METRICS):
        nr = [r for r in rows if r["metric"] == metric and r["type"] == "new"]
        cr = [r for r in rows if r["metric"] == metric and r["type"] == "cumulative"]
        for k in QCOLS:
            assert cr[0][k] == anchors[m]+nr[0][k]
            assert anchors[m] <= cr[0][k] <= cr[1][k] <= cr[2][k] <= cr[3][k]
        assert [cr[i+1]["days_from_anchor"]-cr[i]["days_from_anchor"] for i in range(3)] == [7, 7, 7]


def main():
    runtime = json.loads(Path("run-context.json").read_text())
    cutoff = dt.datetime.fromisoformat(runtime["issue_time_utc"].replace("Z", "+00:00"))
    forecast_date = dt.date.fromisoformat(runtime["forecast_date"])
    assert forecast_date == dt.date(2026, 10, 20)
    assert runtime["issue_time_utc"] == "2026-10-20T00:35:36Z"
    data = load_data(cutoff)
    anchor = max(d for d, v in data.items() if any(x is not None for x in v))
    # Metric anchors are last available values on/before the common anchor.
    anchors = [next(data[d][m] for d in sorted(data, reverse=True) if d <= anchor and data[d][m] is not None) for m in range(2)]
    assert value(data, anchor).tolist() == anchors, "This fit requires both exact anchor endpoints"
    first = forecast_date+dt.timedelta(days=(6-forecast_date.weekday()) % 7 or 7)
    horizons = [first+dt.timedelta(days=7*h) for h in range(4)]
    days = [(d-anchor).days for d in horizons]
    fitted = fit(data, anchor)
    calibration = calibrate(data, anchor, days)
    new, cum, simdiag = simulate(fitted, days, calibration["selected_scale"], P["final_paths"], P["final_seed"])
    rows = rows_from_paths(new, cum, forecast_date, anchor, horizons)
    validate(rows, anchors)
    suffix = ""
    version = 1
    while any(p.exists() for p in [Path(f"forecasts/numbers/{forecast_date}_full{suffix}.csv"), Path(f"reasoning/{forecast_date}_numbers-forecast-full{suffix}.md"), Path(f"reasoning/code/{forecast_date}_numbers-diagnostics{suffix}.json")]):
        version += 1
        suffix = f"_v{version}"
    csvpath = Path(f"forecasts/numbers/{forecast_date}_full{suffix}.csv")
    reportpath = Path(f"reasoning/{forecast_date}_numbers-forecast-full{suffix}.md")
    diagpath = Path(f"reasoning/code/{forecast_date}_numbers-diagnostics{suffix}.json")
    with csvpath.open("w", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)
    inputs = [SOURCE, Path("run-context.json"), Path("bundle-metadata.json"), Path("data/processed/DRC_numerical_data_daily_metadata.json"), *Path("data").glob("*-summaries/*_summary.json"), *Path("prior_forecasts/numbers").glob("*.csv"), Path("reasoning/2026-10-13_numbers-forecast-full.md")]
    diag = {"runtime": runtime, "python": platform.python_version(), "numpy": np.__version__, "parameters": P,
       "anchor_date": str(anchor), "horizons": list(map(str, horizons)), "days_from_anchor": days,
       "fit": fitted, "simulation": simdiag, "calibration": calibration,
       "prior_comparison": prior_comparison(data, cutoff), "rows": rows,
       "csv_path": str(csvpath), "report_path": str(reportpath), "diagnostics_path": str(diagpath),
       "hashes": {str(p): sha(p) for p in inputs+[Path(__file__), csvpath]}}
    diagpath.write_text(json.dumps(diag, indent=2)+"\n")
    from write_numbers_report_2026_10_20 import render
    reportpath.write_text(render(diag))
    print(json.dumps({"csv": str(csvpath), "reasoning": str(reportpath), "scale": calibration["selected_scale"], "anchor": anchors,
         "medians": [{k: r[k] for k in ["metric", "type", "horizon_date", "median", "lo90", "hi90"]} for r in rows]}, indent=2))


if __name__ == "__main__":
    main()
