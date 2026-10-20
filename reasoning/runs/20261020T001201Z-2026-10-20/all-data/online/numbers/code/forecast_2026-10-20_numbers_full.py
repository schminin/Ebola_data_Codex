"""Reproducible population-level reported-count forecast; Python standard library.

Run from /work: python reasoning/code/forecast_2026-10-20_numbers_full.py
All judgment parameters are named in P and documented in the companion reasoning.
No network calls, biological mechanisms, or operational clinical inputs.
"""
import csv
import hashlib
import json
import math
import random
import statistics
import sys
from datetime import date, timedelta
from pathlib import Path

P = {
    "forecast_date": "2026-10-20",
    "issue_time": "2026-10-20T00:35:36Z",
    "paths": 200000,
    "backtest_paths": 20000,
    "seed": 20261020,
    "backtest_seed_offset": 1000,
    "week_days": 7,
    "history_weeks": 4,
    "horizons": 4,
    "latest_level_weight": 0.75,
    "short_growth_weight": 0.50,
    "growth_shrinkage": 0.50,
    "weekly_growth_damping": 0.80,
    "log_sd_base": {"cases": 0.25, "deaths": 0.27},
    "log_sd_per_extra_week": 0.08,
    "residual_rmse_inflation": 1.15,
    "persistent_variance_fraction": 0.65,
    "cross_metric_shock_correlation": 0.60,
    "additional_intervention_log_effect": 0.0,
    "additional_mobility_log_effect": 0.0,
    "backtest_first_origin": "2026-08-09",
    "enforce_deaths_within_cases": True,
    "rounding": "floor(x+0.5)",
    "quantile_method": "empirical_inverse_cdf_ceil_np",
}
METRICS = ("cases", "deaths")
QC = [f"lo{x}" for x in range(90, 0, -10)] + ["median"] + [f"hi{x}" for x in range(10, 100, 10)]
HEADER = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type", "horizon", "horizon_date"] + QC
PROBS = [i / 20 for i in range(1, 20)]
SOURCE = Path("data/processed/DRC_numerical_data_daily.csv")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_series():
    series = {m: {} for m in METRICS}
    for row in csv.DictReader(SOURCE.open()):
        d = date.fromisoformat(row["date"])
        # Frozen input has date-only observations; all selected source reports
        # are dated no later than 19 October, before the issue timestamp.
        if row["nom"] != "DRC" or d > date.fromisoformat(P["issue_time"][:10]):
            continue
        for m in METRICS:
            v = row[f"national_cumulative_confirmed_{m}"]
            if v:
                assert d not in series[m], "duplicate observation"
                series[m][d] = int(v)
    return series


def fit(series, origin, lengths):
    result = {}
    for m in METRICS:
        s = series[m]
        ends = [origin - timedelta(days=P["week_days"] * j) for j in range(P["history_weeks"] + 1)]
        # Missing reports are not zero, interpolated, or carried forward in fitting.
        if not all(d in s for d in ends):
            return None
        w = [s[ends[j]] - s[ends[j+1]] for j in range(P["history_weeks"])]
        if min(w) <= 0:
            return None
        a = P["latest_level_weight"]
        level = (a*w[0] + (1-a)*w[1]) / P["week_days"]
        short = math.log(w[0]/w[1])
        long = 0.5 * math.log((w[0]+w[1])/(w[2]+w[3]))
        b = P["short_growth_weight"]
        g = P["growth_shrinkage"] * (b*short + (1-b)*long)
        daily, log_growth = [], 0.0
        for d in range(1, sum(lengths)+1):
            log_growth += g/P["week_days"] * P["weekly_growth_damping"]**((d-1)/P["week_days"])
            daily.append(level * math.exp(log_growth + P["additional_intervention_log_effect"] + P["additional_mobility_log_effect"]))
        start, centers = 0, []
        for length in lengths:
            centers.append(sum(daily[start:start+length]))
            start += length
        result[m] = {"weekly_endpoints_newest_first": [str(d) for d in ends], "weekly_counts_newest_first": w,
                     "level_per_day": level, "g_short": short, "g_long": long, "weekly_g": g, "centers": centers}
    return result


def quantiles(values):
    v = sorted(values)
    return [v[math.ceil(len(v)*p)-1] for p in PROBS]


def simulate(fitted, anchors, sd, n, seed):
    rng = random.Random(seed)
    paths = {m: {t: [[] for _ in range(P["horizons"])] for t in ("new", "cumulative")} for m in METRICS}
    rho, f = P["cross_metric_shock_correlation"], P["persistent_variance_fraction"]
    sr, si, sp, se = math.sqrt(rho), math.sqrt(1-rho), math.sqrt(f), math.sqrt(1-f)
    caps = 0
    for _ in range(n):
        u = rng.gauss(0, 1)
        persistent = {m: sr*u + si*rng.gauss(0, 1) for m in METRICS}
        totals = dict(anchors)
        for k in range(P["horizons"]):
            common = rng.gauss(0, 1)
            for m in METRICS:
                eps = sr*common + si*rng.gauss(0, 1)
                shock = sd[m][k] * (sp*persistent[m] + se*eps)
                inc = math.floor(fitted[m]["centers"][k] * math.exp(shock) + 0.5)
                if m == "deaths" and P["enforce_deaths_within_cases"]:
                    allowed = totals["cases"] - totals["deaths"]
                    if inc > allowed:
                        caps += 1
                        inc = max(0, allowed)
                totals[m] += inc
                paths[m]["new"][k].append(inc)
                paths[m]["cumulative"][k].append(totals[m])
        for m in METRICS:
            assert totals[m] == anchors[m] + sum(paths[m]["new"][k][-1] for k in range(P["horizons"]))
        assert totals["deaths"] <= totals["cases"]
    q = {m: {t: [quantiles(v) for v in paths[m][t]] for t in paths[m]} for m in METRICS}
    return q, caps


def score(q, observed):
    coverage, weighted = {}, 0.5*abs(observed-q[9])
    for width in range(10, 100, 10):
        alpha = 1-width/100
        lo, hi = q[(90-width)//10], q[(90+width)//10]
        coverage[str(width)] = int(lo <= observed <= hi)
        interval_score = hi-lo + 2/alpha*max(lo-observed, 0) + 2/alpha*max(observed-hi, 0)
        weighted += alpha/2*interval_score
    return {"observed": observed, "median_error_forecast_minus_observed": q[9]-observed,
            "coverage": coverage, "wis": weighted/9.5}


def validate(rows, anchors, anchor, horizons):
    assert len(rows) == 16 and list(rows[0]) == HEADER
    assert len({(r["metric"],r["type"],r["horizon"]) for r in rows}) == 16
    for m in METRICS:
        previous = None
        for k, hd in enumerate(horizons):
            pair = {r["type"]:r for r in rows if r["metric"] == m and r["horizon"] == f"+{k+1}"}
            for t,r in pair.items():
                assert r["forecast_date"] == P["forecast_date"] and r["country"] == "DRC"
                assert r["anchor_date"] == str(anchor) and r["horizon_date"] == str(hd)
                assert r["days_from_anchor"] == (hd-anchor).days
                v = [r[c] for c in QC]
                assert all(isinstance(x,int) and x>=0 for x in v) and v == sorted(v)
            c = [pair["cumulative"][q] for q in QC]
            assert all(v >= anchors[m] for v in c)
            if previous is not None:
                assert all(v >= p for v,p in zip(c,previous))
            else:
                assert all(pair["cumulative"][q] == anchors[m]+pair["new"][q] for q in QC)
            previous = c


def main():
    series = load_series()
    anchor = max(max(s) for s in series.values())
    anchors = {m:series[m][max(d for d in series[m] if d<=anchor)] for m in METRICS}
    forecast_date = date.fromisoformat(P["forecast_date"])
    gap = (6-forecast_date.weekday()) % 7 or 7
    horizons = [forecast_date+timedelta(days=gap+7*k) for k in range(P["horizons"])]
    lengths = [(horizons[0]-anchor).days] + [7]*3
    fitted = fit(series,anchor,lengths)
    assert fitted is not None
    # Retrospective exact-endpoint checks using the current frozen data vintage.
    # Origins are Sundays to match this run's Sunday anchor and 7-day bridge.
    checks, residuals = [], {m:[[] for _ in horizons] for m in METRICS}
    origin = date.fromisoformat(P["backtest_first_origin"])
    while origin < anchor:
        fit_o = fit(series,origin,lengths)
        if fit_o:
            boundaries = [origin+timedelta(days=sum(lengths[:k+1])) for k in range(4)]
            records = []
            for m in METRICS:
                start = origin
                for k,end in enumerate(boundaries):
                    if start in series[m] and end in series[m] and end<=anchor:
                        y = series[m][end]-series[m][start]
                        if y>0:
                            residual = math.log(y/fit_o[m]["centers"][k])
                            residuals[m][k].append(residual)
                            records.append({"metric":m,"k":k,"start":str(start),"end":str(end),"new":y,
                                            "cumulative":series[m][end],"log_error":residual})
                    start = end
            checks.append({"origin":str(origin),"fit":fit_o,"records":records})
        origin += timedelta(days=7)
    sd, calibration = {}, []
    for m in METRICS:
        sd[m] = []
        for k in range(4):
            errors = residuals[m][k]
            rmse = math.sqrt(statistics.mean(x*x for x in errors))
            floor = P["log_sd_base"][m] + P["log_sd_per_extra_week"]*((sum(lengths[:k+1])-7)/7)
            sd[m].append(max(floor, P["residual_rmse_inflation"]*rmse, sd[m][-1] if k else 0))
            calibration.append({"metric":m,"horizon":k+1,"n":len(errors),"log_rmse":rmse,"floor":floor,"sd":sd[m][-1]})
    diagnostics_scores = []
    backtest_caps = 0
    for j,c in enumerate(checks):
        o = date.fromisoformat(c["origin"])
        qa, capped = simulate(c["fit"], {m:series[m][o] for m in METRICS},sd,P["backtest_paths"],P["seed"]+P["backtest_seed_offset"]+j)
        backtest_caps += capped
        for record in c["records"]:
            m,k = record["metric"],record["k"]
            for t in ("new","cumulative"):
                diagnostics_scores.append({"origin":c["origin"],"metric":m,"type":t,"horizon":k+1,
                                           "quantiles":qa[m][t][k],**score(qa[m][t][k],record[t])})
    score_summary = []
    for m in METRICS:
        for t in ("new","cumulative"):
            for k in range(4):
                rr = [r for r in diagnostics_scores if r["metric"]==m and r["type"]==t and r["horizon"]==k+1]
                score_summary.append({"metric":m,"type":t,"horizon":k+1,"n":len(rr),
                    "mean_wis":statistics.mean(r["wis"] for r in rr),
                    "coverage":{str(w):statistics.mean(r["coverage"][str(w)] for r in rr) for w in range(10,100,10)}})
    prior_comparison = []
    for p in sorted(Path("prior_forecasts/numbers").glob("*.csv")):
        for r in csv.DictReader(p.open()):
            m,t = r["metric"],r["type"]
            end = date.fromisoformat(r["horizon_date"])
            if end not in series[m] or end>anchor:
                continue
            start = date.fromisoformat(r["anchor_date"]) if r["horizon"]=="+1" else end-timedelta(days=7)
            if t=="new" and start not in series[m]:
                continue
            observed = series[m][end] - (series[m][start] if t=="new" else 0)
            prior_comparison.append({"path":str(p),"metric":m,"type":t,"horizon":r["horizon"],
                "target":str(end),"anchor":r["anchor_date"],"quantiles":[int(r[q]) for q in QC],
                **score([int(r[q]) for q in QC],observed)})
    q,caps = simulate(fitted,anchors,sd,P["paths"],P["seed"])
    rows = []
    for m in METRICS:
        for t in ("new","cumulative"):
            for k,hd in enumerate(horizons):
                rows.append(dict(zip(HEADER,[P["forecast_date"],str(anchor),(hd-anchor).days,"DRC",m,t,f"+{k+1}",str(hd)]+q[m][t][k])))
    validate(rows,anchors,anchor,horizons)
    version = 1
    while True:
        suffix = "" if version==1 else f"_v{version}"
        out = Path(f"forecasts/numbers/{forecast_date}_full{suffix}.csv")
        reasoning = Path(f"reasoning/{forecast_date}_numbers-forecast-full{suffix}.md")
        diag = Path(f"reasoning/{forecast_date}_numbers-diagnostics{suffix}.json")
        if not any(p.exists() for p in (out,reasoning,diag)):
            break
        version += 1
    with out.open("x",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=HEADER);writer.writeheader();writer.writerows(rows)
    diagnostics = {"parameters":P,"python":sys.version,"source":str(SOURCE),"source_sha256":digest(SOURCE),
        "script_sha256":digest(Path(__file__)),"csv_path":str(out),"reasoning_path":str(reasoning),"anchor_date":str(anchor),
        "anchors":anchors,"horizon_dates":[str(h) for h in horizons],"interval_lengths":lengths,"fit":fitted,
        "calibration":calibration,"backtest_origins":checks,"backtest_scores":diagnostics_scores,
        "backtest_summary":score_summary,"prior_comparison":prior_comparison,"rows":rows,
        "pathwise_death_cap_activations":caps,"backtest_death_cap_activations":backtest_caps,
        "validation":"passed: exact schema, 16 unique rows, integer/order constraints, dates, cumulative path identities, monotone quantiles, +1 equality"}
    diag.write_text(json.dumps(diagnostics,indent=2)+"\n")
    print(json.dumps({"csv":str(out),"diagnostics":str(diag),"reasoning_to_write":str(reasoning),
                      "anchor":str(anchor),"anchors":anchors,"fit":fitted,"calibration":calibration,
                      "death_cap_activations":caps,"validation":"passed"},indent=2))


if __name__ == "__main__":
    main()
