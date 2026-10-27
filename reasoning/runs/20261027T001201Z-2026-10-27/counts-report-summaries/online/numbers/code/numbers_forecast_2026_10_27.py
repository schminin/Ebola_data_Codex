"""Generate the 2026-10-27 DRC reported-confirmed-count forecast.

This is deliberately a small, self-contained runtime contract: it reads only the
prescribed processed national series and writes the CSV plus diagnostics.  All
forecast numbers are generated from simulation paths, never entered as outputs.
"""
from __future__ import annotations

import csv
import datetime as dt
import hashlib
import json
import math
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
INPUT = ROOT / "data/processed/DRC_numerical_data_daily.csv"
OUT = ROOT / "forecasts/numbers/2026-10-27_full.csv"
DIAG = ROOT / "reasoning/code/2026-10-27_numbers-diagnostics.json"

# Named forecasting judgments.  Four weekly observations are too few to identify
# these separately; they are conservative reporting-count uncertainty settings.
P = {
    "forecast_date": "2026-10-27",
    "issue_time": "2026-10-27T00:39:54Z",
    "fit_weekly_end_dates": ["2026-10-03", "2026-10-10", "2026-10-17", "2026-10-24"],
    "fit_weights_oldest_first": [1.0, 2.0, 3.0, 4.0],
    "latest_week_log_level_weight": 0.75,
    "trend_shrinkage": 0.30,
    "weekly_trend_retention": 0.80,
    "extra_intervention_log_effect_per_week": 0.0,
    "log_level_sd": 0.13,
    "weekly_log_slope_sd": 0.10,
    "log_process_sd_per_sqrt_week": 0.12,
    "cross_metric_latent_correlation": 0.65,
    "daily_gamma_shape": 12.0,
    "paths": 250000,
    "seed": 20261027,
    "quantile_method": "inverted_cdf",
}
METRICS = {
    "cases": "national_cumulative_confirmed_cases",
    "deaths": "national_cumulative_confirmed_deaths",
}
QS = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45,
      0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.85, 0.90, 0.95]
QCOLS = ["lo90", "lo80", "lo70", "lo60", "lo50", "lo40", "lo30", "lo20", "lo10",
         "median", "hi10", "hi20", "hi30", "hi40", "hi50", "hi60", "hi70", "hi80", "hi90"]
HEADER = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type",
          "horizon", "horizon_date"] + QCOLS


def load():
    out = []
    with INPUT.open(newline="") as f:
        for r in csv.DictReader(f):
            r["date"] = dt.date.fromisoformat(r["date"])
            for c in METRICS.values():
                r[c] = int(r[c]) if r[c] else None
            out.append(r)
    return out


def next_sundays(date):
    first = date + dt.timedelta(days=(6 - date.weekday()) % 7 or 7)
    return [first + dt.timedelta(days=7*i) for i in range(4)]


def fit(rows, anchor_date, col):
    by_date = {r["date"]: r[col] for r in rows if r[col] is not None}
    ends = [dt.date.fromisoformat(x) for x in P["fit_weekly_end_dates"]]
    weekly = []
    for end in ends:
        start = end - dt.timedelta(days=7)
        if end > anchor_date or end not in by_date or start not in by_date:
            raise ValueError("required weekly endpoint unavailable")
        inc = by_date[end] - by_date[start]
        if inc < 0:
            raise ValueError("negative revision cannot be treated as incident count")
        weekly.append(inc)
    x = np.arange(-(len(weekly)-1), 1, dtype=float)
    w = np.array(P["fit_weights_oldest_first"], dtype=float)
    y = np.log(np.array(weekly, dtype=float))
    xb = np.average(x, weights=w); yb = np.average(y, weights=w)
    slope = np.sum(w*(x-xb)*(y-yb)) / np.sum(w*(x-xb)**2)
    intercept = yb - slope*xb
    level = (1-P["latest_week_log_level_weight"])*intercept + P["latest_week_log_level_weight"]*y[-1]
    return {"weekly_increments": weekly, "wls_log_weekly_level": intercept,
            "blended_log_weekly_level": level, "raw_log_slope_per_week": slope,
            "shrunk_log_slope_per_week": P["trend_shrinkage"]*slope}


def simulate(fits, anchors, lengths):
    n, total = P["paths"], sum(lengths)
    rng = np.random.default_rng(P["seed"])
    corr = np.array([[1., P["cross_metric_latent_correlation"]],
                     [P["cross_metric_latent_correlation"], 1.]])
    z_level = rng.multivariate_normal([0., 0.], corr, size=n)
    z_slope = rng.multivariate_normal([0., 0.], corr, size=n)
    # Correlated evolving reporting-condition shocks, propagated through time.
    z_walk = rng.multivariate_normal([0., 0.], corr, size=(n, total))
    walk = np.cumsum(z_walk * P["log_process_sd_per_sqrt_week"] / math.sqrt(7), axis=1)
    daily = np.empty((2, n, total), dtype=np.int32)
    lam = -math.log(P["weekly_trend_retention"])
    shape = P["daily_gamma_shape"]
    for k, metric in enumerate(("cases", "deaths")):
        f = fits[metric]
        d = np.arange(1, total+1, dtype=float)
        t = (d-0.5)/7.0
        h = (1-np.exp(-lam*t))/lam
        lograte = (f["blended_log_weekly_level"] - math.log(7) +
                   (f["shrunk_log_slope_per_week"] + P["extra_intervention_log_effect_per_week"])*h)
        lograte = (lograte[None, :] + P["log_level_sd"]*z_level[:, k, None] +
                   P["weekly_log_slope_sd"]*h[None, :]*z_slope[:, k, None] + walk[:, :, k])
        rate = np.exp(lograte)
        daily[k] = rng.poisson(rng.gamma(shape, rate/shape)).astype(np.int32)
    # A bookkeeping constraint, not a death model: reported cumulative deaths cannot exceed cases.
    ccase = anchors["cases"] + np.cumsum(daily[0], axis=1)
    cdeath = anchors["deaths"] + np.cumsum(daily[1], axis=1)
    cdeath = np.minimum(cdeath, ccase)
    daily[1] = np.diff(np.column_stack([np.full(n, anchors["deaths"], dtype=np.int64), cdeath]), axis=1)
    return daily


def q(a):
    return [int(x) for x in np.quantile(a, QS, method=P["quantile_method"])]


def main():
    rows = load()
    cutoff = dt.datetime.fromisoformat(P["issue_time"].replace("Z", "+00:00")).date()
    report_rows = [r for r in rows if r["date"] <= cutoff and any(r[c] is not None for c in METRICS.values())]
    anchor_date = max(r["date"] for r in report_rows)
    anchor_row = next(r for r in report_rows if r["date"] == anchor_date)
    anchors = {m: anchor_row[c] for m, c in METRICS.items()}
    if any(v is None for v in anchors.values()): raise ValueError("anchor missing a requested metric")
    horizons = next_sundays(dt.date.fromisoformat(P["forecast_date"]))
    days = [(h-anchor_date).days for h in horizons]
    lengths = [days[0]] + [days[i]-days[i-1] for i in range(1,4)]
    if any(x <= 0 for x in lengths): raise ValueError("bad horizon geometry")
    fits = {m: fit(rows, anchor_date, c) for m,c in METRICS.items()}
    daily = simulate(fits, anchors, lengths)
    cuts = np.cumsum(lengths)
    output = []
    paths_summary = {}
    for k, metric in enumerate(METRICS):
        increments = np.add.reduceat(daily[k], np.r_[0, cuts[:-1]], axis=1)
        cumulative = anchors[metric] + np.cumsum(increments, axis=1)
        paths_summary[metric] = {"new": [q(increments[:,i]) for i in range(4)],
                                 "cumulative": [q(cumulative[:,i]) for i in range(4)]}
        for typ, values in (("new", increments), ("cumulative", cumulative)):
            for i in range(4):
                output.append([P["forecast_date"], anchor_date.isoformat(), days[i], "DRC", metric, typ,
                               f"+{i+1}", horizons[i].isoformat()] + q(values[:,i]))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="") as f:
        w = csv.writer(f); w.writerow(HEADER); w.writerows(output)
    DIAG.parent.mkdir(parents=True, exist_ok=True)
    DIAG.write_text(json.dumps({"parameters":P, "input_sha256":hashlib.file_digest(INPUT.open("rb"), "sha256").hexdigest(),
        "anchor_date":anchor_date.isoformat(), "anchors":anchors, "horizon_dates":[x.isoformat() for x in horizons],
        "days_from_anchor":days, "interval_lengths":lengths, "fits":fits, "quantiles":paths_summary,
        "csv":str(OUT.relative_to(ROOT))}, indent=2)+"\n")

if __name__ == "__main__": main()
