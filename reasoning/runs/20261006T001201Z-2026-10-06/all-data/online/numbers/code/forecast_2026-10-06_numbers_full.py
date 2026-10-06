"""Reproduce a population-level forecast of reported confirmed DRC counts.

Python standard library only. Run from /work. No network, clinical inputs, or
biological procedures. Inputs are frozen national surveillance aggregates.
All modeling judgments are in PARAMETERS and documented in the companion report.
Existing artifacts are preserved by using a common next-free version suffix.
"""
import csv
import datetime as dt
import hashlib
import json
import math
import platform
import random
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "data/processed/DRC_numerical_data_daily.csv"
PARAMETERS = {
    "seed": 20261006,
    "paths": 200000,
    "week_days": 7,
    "history_weeks": 4,
    "latest_week_level_weight": 0.75,
    "short_growth_weight": 0.50,
    "growth_shrinkage": 0.50,
    "growth_damping_per_week": 0.80,
    "calibration_first_origin": "2026-08-07",
    "calibration_origin_step_days": 7,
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
METRICS = ("cases", "deaths")
QCOLS = [f"lo{x}" for x in range(90, 0, -10)] + ["median"] + [f"hi{x}" for x in range(10, 100, 10)]
HEADER = "forecast_date,anchor_date,days_from_anchor,country,metric,type,horizon,horizon_date".split(",") + QCOLS
NORMAL = statistics.NormalDist()


def read_series(cutoff):
    series = {m: {} for m in METRICS}
    with SOURCE.open() as f:
        for row in csv.DictReader(f):
            date = dt.date.fromisoformat(row["date"])
            if row["nom"] != "DRC" or date > cutoff.date():
                continue
            for m in METRICS:
                v = row["national_cumulative_confirmed_" + m]
                if v:
                    value = float(v)
                    assert value >= 0 and value.is_integer()
                    assert date not in series[m]
                    series[m][date] = int(value)
    return series


def fit(series, origin):
    """Use only exact cumulative endpoints. Missing endpoints are never zero."""
    week = PARAMETERS["week_days"]
    w = [series[origin - dt.timedelta(days=week*k)] -
         series[origin - dt.timedelta(days=week*(k+1))]
         for k in range(PARAMETERS["history_weeks"])]
    assert all(v >= 0 for v in w)
    alpha = PARAMETERS["latest_week_level_weight"]
    level = (alpha*w[0] + (1-alpha)*w[1]) / week
    eps = PARAMETERS["minimum_count_for_log"]
    short = math.log(max(w[0], eps)/max(w[1], eps))
    long = 0.5*math.log(max(sum(w[:2]), eps)/max(sum(w[2:]), eps))
    weight = PARAMETERS["short_growth_weight"]
    growth = PARAMETERS["growth_shrinkage"] * (weight*short + (1-weight)*long)
    return dict(weekly_latest_first=w, daily_level=level,
                short_log_growth=short, long_log_growth=long,
                weekly_log_growth=growth)


def centers(fit_result, lengths):
    """Sum projected daily reporting rates; damping tends smoothly to flat."""
    week = PARAMETERS["week_days"]
    damping = PARAMETERS["growth_damping_per_week"]
    log_change, day = 0.0, 0
    base = []
    for length in lengths:
        total = 0.0
        for _ in range(length):
            day += 1
            log_change += fit_result["weekly_log_growth"] / week * damping**((day-1)/week)
            total += fit_result["daily_level"] * math.exp(
                log_change + PARAMETERS["additional_intervention_log_effect"] +
                PARAMETERS["additional_mobility_log_effect"])
        base.append(total)
    return base


def calibration(series, anchor_date, lengths):
    """Retrospective origin exercise using the current data vintage."""
    records = []
    origin = dt.date.fromisoformat(PARAMETERS["calibration_first_origin"])
    while origin + dt.timedelta(days=lengths[0]) <= anchor_date:
        for metric in METRICS:
            s = series[metric]
            try:
                f = fit(s, origin)
            except KeyError:
                continue
            b = centers(f, lengths)
            start = origin
            for k, length in enumerate(lengths):
                end = start + dt.timedelta(days=length)
                if end <= anchor_date and start in s and end in s:
                    observed = s[end]-s[start]
                    if observed >= 0:
                        e = math.log(max(observed, PARAMETERS["minimum_count_for_log"])/b[k])
                        records.append(dict(metric=metric, origin=origin.isoformat(),
                            horizon=k+1, interval_start=start.isoformat(),
                            horizon_date=end.isoformat(), observed=observed,
                            center=b[k], log_error=e))
                start = end
        origin += dt.timedelta(days=PARAMETERS["calibration_origin_step_days"])
    return records


def scales(records, metric, as_of=None):
    result, details = [], []
    for k in range(4):
        r = [x for x in records if x["metric"] == metric and x["horizon"] == k+1
             and (as_of is None or x["horizon_date"] <= as_of)]
        errors = [x["log_error"] for x in r]
        rmse = math.sqrt(statistics.mean(e*e for e in errors)) if errors else 0.0
        floor = PARAMETERS["minimum_log_sd"][metric] + k*PARAMETERS["log_sd_floor_step"]
        sd = max(floor, PARAMETERS["calibration_rmse_inflation"]*rmse,
                 result[-1] if result else 0.0)
        result.append(sd)
        details.append(dict(horizon=k+1, n=len(errors), rmse=rmse, floor=floor,
                            log_sd=sd, mean_log_error=statistics.mean(errors) if errors else None))
    return result, details


def interval_score(y, median, bounds):
    value = 0.5*abs(y-median)
    for coverage, lo, hi in bounds:
        alpha = 1-coverage
        score = hi-lo + 2/alpha*max(lo-y, 0) + 2/alpha*max(y-hi, 0)
        value += alpha/2*score
    return value/(len(bounds)+0.5)


def evaluate(records):
    """Uncertainty at each origin uses only earlier already-matured residuals.

    This is not an archived-vintage evaluation: historical revisions remain.
    Evaluate unrounded continuous distributions, a negligible count-level change.
    """
    diagnostics = []
    for r in records:
        sd = scales(records, r["metric"], r["origin"])[0][r["horizon"]-1]
        bounds = [(x/100,
                   r["center"]*math.exp(sd*NORMAL.inv_cdf((1-x/100)/2)),
                   r["center"]*math.exp(sd*NORMAL.inv_cdf((1+x/100)/2)))
                  for x in range(10, 100, 10)]
        diagnostics.append(dict(**r, prequential_sd=sd,
            wis=interval_score(r["observed"], r["center"], bounds),
            covered={str(round(c*100)): lo <= r["observed"] <= hi for c, lo, hi in bounds}))
    summary = []
    for metric in METRICS:
        for k in range(1, 5):
            group = [r for r in diagnostics if r["metric"] == metric and r["horizon"] == k]
            summary.append(dict(metric=metric, horizon=k, n=len(group),
                mean_wis=statistics.mean(r["wis"] for r in group),
                coverage={str(c): statistics.mean(r["covered"][str(c)] for r in group)
                          for c in range(10, 100, 10)}))
    return diagnostics, summary


def simulate(anchors, base, sd):
    rng = random.Random(PARAMETERS["seed"])
    values = {(m, typ, k): [] for m in METRICS for typ in ("new", "cumulative") for k in range(4)}
    rho = PARAMETERS["cross_metric_normal_correlation"]
    persistent = PARAMETERS["persistent_variance_fraction"]
    capped = 0
    for _ in range(PARAMETERS["paths"]):
        common = rng.gauss(0, 1)
        z = {m: math.sqrt(rho)*common + math.sqrt(1-rho)*rng.gauss(0, 1) for m in METRICS}
        running = anchors.copy()
        for k in range(4):
            common_week = rng.gauss(0, 1)
            for m in METRICS:
                e = math.sqrt(rho)*common_week + math.sqrt(1-rho)*rng.gauss(0, 1)
                shock = sd[m][k]*(math.sqrt(persistent)*z[m] + math.sqrt(1-persistent)*e)
                new = math.floor(base[m][k]*math.exp(shock)+0.5)
                if m == "deaths" and PARAMETERS["cap_deaths_at_cumulative_cases"]:
                    limited = min(new, max(0, running["cases"]-running["deaths"]))
                    capped += limited != new
                    new = limited
                before = running[m]
                running[m] += new
                assert new >= 0 and running[m] == before+new
                values[m, "new", k].append(new)
                values[m, "cumulative", k].append(running[m])
            assert running["deaths"] <= running["cases"]
        for m in METRICS:
            assert running[m] == anchors[m]+sum(values[m, "new", k][-1] for k in range(4))
    return values, capped


def quantiles(values):
    ordered = sorted(values)
    n = len(ordered)
    # Exact integer indexing at 5%,10%,...,95%; no interpolation or tie ambiguity.
    return [ordered[(n*q + 99)//100 - 1] for q in range(5, 100, 5)]


def validate(rows, forecast_date, anchor_date, dates, anchors):
    assert len(rows) == 16 and len(HEADER) == 27
    assert len({(r["metric"], r["type"], r["horizon"]) for r in rows}) == 16
    lookup = {(r["metric"], r["type"], r["horizon"]): r for r in rows}
    for r in rows:
        assert list(r) == HEADER
        assert r["country"] == "DRC" and r["metric"] in METRICS
        assert r["type"] in ("new", "cumulative")
        d = dt.date.fromisoformat(r["horizon_date"])
        assert d in dates and d > forecast_date and d.weekday() == 6
        assert r["days_from_anchor"] == (d-anchor_date).days
        q = [r[c] for c in QCOLS]
        assert all(isinstance(v, int) and v >= 0 for v in q)
        assert q == sorted(q)
    for m in METRICS:
        for q in QCOLS:
            cumulative = [lookup[m, "cumulative", f"+{k}"][q] for k in range(1, 5)]
            assert cumulative == sorted(cumulative) and cumulative[0] >= anchors[m]
            assert cumulative[0] == anchors[m] + lookup[m, "new", "+1"][q]
    assert all((b-a).days == 7 for a, b in zip(dates, dates[1:]))


def output_paths(forecast_date):
    for v in range(1, 10000):
        suffix = "" if v == 1 else f"_v{v}"
        paths = (ROOT/f"forecasts/numbers/{forecast_date}_full{suffix}.csv",
                 ROOT/f"reasoning/{forecast_date}_numbers-forecast-full{suffix}.md",
                 ROOT/f"reasoning/{forecast_date}_numbers-diagnostics{suffix}.json")
        if not any(p.exists() for p in paths):
            return paths
    raise RuntimeError("No free artifact version")


def main():
    contract = json.loads((ROOT/"run-context.json").read_text())
    forecast_date = dt.date.fromisoformat(contract["forecast_date"])
    cutoff = dt.datetime.fromisoformat(contract["issue_time_utc"].replace("Z", "+00:00"))
    assert forecast_date == dt.date(2026, 10, 6)
    series = read_series(cutoff)
    anchor_date = max(max(s) for s in series.values())
    latest = {m: max(d for d in series[m] if d <= anchor_date) for m in METRICS}
    anchors = {m: series[m][latest[m]] for m in METRICS}
    # The current task has synchronized metrics; fail explicitly if revised otherwise.
    assert all(d == anchor_date for d in latest.values())
    first = forecast_date + dt.timedelta(days=(6-forecast_date.weekday()) % 7 or 7)
    dates = [first + dt.timedelta(days=7*k) for k in range(4)]
    lengths = [(first-anchor_date).days, 7, 7, 7]
    fitted = {m: fit(series[m], anchor_date) for m in METRICS}
    base = {m: centers(fitted[m], lengths) for m in METRICS}
    records = calibration(series, anchor_date, lengths)
    sd, calibration_details = {}, {}
    for m in METRICS:
        sd[m], calibration_details[m] = scales(records, m)
    evaluations, coverage = evaluate(records)
    values, caps = simulate(anchors, base, sd)
    rows = []
    for m in METRICS:
        for typ in ("new", "cumulative"):
            for k, date in enumerate(dates):
                row = dict(forecast_date=forecast_date.isoformat(), anchor_date=anchor_date.isoformat(),
                    days_from_anchor=(date-anchor_date).days, country="DRC", metric=m,
                    type=typ, horizon=f"+{k+1}", horizon_date=date.isoformat())
                row.update(zip(QCOLS, quantiles(values[m, typ, k])))
                rows.append(row)
    validate(rows, forecast_date, anchor_date, dates, anchors)
    prior = []
    for file in sorted((ROOT/"prior_forecasts").rglob("*.csv")):
        with file.open() as f:
            for r in csv.DictReader(f):
                if r.get("country") != "DRC":
                    continue
                target = dt.date.fromisoformat(r["horizon_date"])
                if target > forecast_date:
                    continue
                m = r["metric"]
                prior.append(dict(file=str(file.relative_to(ROOT)), metric=m, type=r["type"],
                    target=target.isoformat(), forecast_median=int(r["median"]),
                    target_observed=target in series[m],
                    last_available_date=latest[m].isoformat(),
                    last_available_cumulative=anchors[m],
                    increase_since_prior_anchor=anchors[m]-series[m][dt.date.fromisoformat(r["anchor_date"])],
                    prior_anchor_date=r["anchor_date"]))
    csv_path, md_path, diag_path = output_paths(forecast_date)
    diagnostic = dict(contract=contract, parameters=PARAMETERS, python=platform.python_version(),
        source_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        anchor_date=anchor_date.isoformat(), anchors=anchors,
        horizon_dates=[d.isoformat() for d in dates], interval_days=lengths,
        fitted=fitted, base_increments=base, calibration=calibration_details,
        retrospective_evaluations=evaluations, retrospective_summary=coverage,
        death_capped_intervals=caps, prior_comparison=prior,
        checks="PASS: all path identities and all requested CSV constraints",
        csv_path=str(csv_path.relative_to(ROOT)), reasoning_path=str(md_path.relative_to(ROOT)))
    with csv_path.open("x", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)
    diag_path.write_text(json.dumps(diagnostic, indent=2)+"\n")
    # The companion template contains only population-level evidence and prose.
    template = (ROOT/"reasoning/code/forecast_2026-10-06_report_template.md").read_text()
    table = "| Metric | Type | Sunday | Median | Central 90% interval |\n|---|---|---|---:|---:|\n"
    table += "\n".join(f'| {r["metric"]} | {r["type"]} | {r["horizon_date"]} | {r["median"]:,} | {r["lo90"]:,}–{r["hi90"]:,} |' for r in rows)
    cal_table = "| Metric | Horizon | Matured origins | Log RMSE | Final log SD |\n|---|---|---:|---:|---:|\n"
    cal_table += "\n".join(f'| {m} | +{x["horizon"]} | {x["n"]} | {x["rmse"]:.4f} | {x["log_sd"]:.4f} |' for m in METRICS for x in calibration_details[m])
    cov_table = "| Metric | Horizon | Origins | 10% coverage | 50% coverage | 90% coverage | Mean WIS |\n|---|---|---:|---:|---:|---:|---:|\n"
    cov_table += "\n".join(f'| {x["metric"]} | +{x["horizon"]} | {x["n"]} | {x["coverage"]["10"]:.1%} | {x["coverage"]["50"]:.1%} | {x["coverage"]["90"]:.1%} | {x["mean_wis"]:.2f} |' for x in coverage)
    replacements = {"{{CSV}}": str(csv_path.relative_to(ROOT)), "{{DIAGNOSTICS}}": str(diag_path.relative_to(ROOT)),
        "{{OUTPUT_TABLE}}": table, "{{CALIBRATION_TABLE}}": cal_table, "{{COVERAGE_TABLE}}": cov_table,
        "{{PARAMETERS}}": json.dumps(PARAMETERS, indent=2),
        "{{FITTED}}": json.dumps({"fit": fitted, "base_increments": base}, indent=2),
        "{{CAPS}}": str(caps), "{{HASH}}": diagnostic["source_sha256"],
        "{{PYTHON}}": platform.python_version()}
    for key, value in replacements.items():
        template = template.replace(key, value)
    assert "{{" not in template
    md_path.write_text(template)
    print(json.dumps({"csv": str(csv_path), "reasoning": str(md_path),
                      "diagnostics": str(diag_path), "anchors": anchors,
                      "base": base, "calibration": calibration_details,
                      "caps": caps, "validation": "PASS"}, indent=2))


if __name__ == "__main__":
    main()
