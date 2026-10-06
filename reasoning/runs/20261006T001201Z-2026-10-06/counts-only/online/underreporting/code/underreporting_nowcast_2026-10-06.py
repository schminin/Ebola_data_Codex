"""Population-level eventual-confirmation uncertainty; Python standard library only.

Run from /work: python reasoning/code/underreporting_nowcast_2026-10-06.py
All elicited assumptions are named in PARAMETERS. No biological procedures.
The analytic finite mixture is conditioned on valid reporting probabilities.
"""
import csv
import hashlib
import itertools
import json
import math
from datetime import date, timedelta
from pathlib import Path
from statistics import NormalDist

ROOT = Path(__file__).resolve().parents[2]
PARAMETERS = {
    "death_reporting_prior_median": 0.64,
    "death_reporting_logit_sd": 1.05,
    # Historical reported CFR 0.30--0.50 is not a known true CFR.
    "true_cfr_scenarios": [[0.25, 0.05], [0.30, 0.20], [0.40, 0.50],
                           [0.50, 0.20], [0.55, 0.05]],
    # Report-date recency is only a proxy for incomplete onset-cohort outcomes.
    "recency_window_days": [[7, 0.25], [14, 0.50], [21, 0.25]],
    "recent_outcome_unrealized_share": [[0.25, 0.25], [0.50, 0.50], [0.75, 0.25]],
    # Ratio of already-notified fractions, deaths / cases; not permanent loss.
    "relative_notification_fraction": [[0.85, 0.20], [1.00, 0.60], [1 / 0.85, 0.20]],
    "sensitivity_death_prior_medians": [0.50, 0.80],
    "quantile_bisection_iterations": 70,
}
WIDTHS = list(range(90, 0, -10))
LABELS = [f"lo{x}" for x in WIDTHS] + ["median"] + [f"hi{x}" for x in reversed(WIDTHS)]
PROBS = [(50-x/2)/100 for x in WIDTHS] + [0.5] + [(50+x/2)/100 for x in reversed(WIDTHS)]
HEADER = ["forecast_date", "anchor_date", "country", "metric", "quantity"] + LABELS
NORMAL = NormalDist()


def mixture(cfr, recent_shares, death_median=None, mature=False, synchronous=False):
    p = PARAMETERS
    d = p["death_reporting_prior_median"] if death_median is None else death_median
    mu, sd = math.log(d/(1-d)), p["death_reporting_logit_sd"]

    def base_cdf(x):
        if x <= 0:
            return 0.0
        if x >= 1:
            return 1.0
        return NORMAL.cdf((math.log(x/(1-x))-mu)/sd)

    components = []
    for (f,wf),(days,wl),(u,wu),(h,wh) in itertools.product(
            p["true_cfr_scenarios"], p["recency_window_days"],
            p["recent_outcome_unrealized_share"], p["relative_notification_fraction"]):
        m = 1.0 if mature else 1-u*recent_shares[days]
        h = 1.0 if synchronous else h
        k = f*m*h/cfr
        components.append((k, wf*wl*wu*wh))
    assert abs(sum(w for k,w in components)-1) < 1e-12
    z = sum(w*base_cdf(min(1,1/k)) for k,w in components)

    def cdf(metric, x):
        if metric == "cases":
            return sum(w*base_cdf(min(x/k,1,1/k)) for k,w in components)/z
        return sum(w*base_cdf(min(x,1,1/k)) for k,w in components)/z

    def quantile(metric, prob):
        lo, hi = 0.0, 1.0
        for _ in range(p["quantile_bisection_iterations"]):
            mid = (lo+hi)/2
            if cdf(metric,mid) < prob:
                lo = mid
            else:
                hi = mid
        return (lo+hi)/2

    return {m: [quantile(m,q) for q in PROBS] for m in ["cases","deaths"]}, z


def main():
    runtime = json.loads((ROOT/"run-context.json").read_text())
    forecast_date = runtime["forecast_date"]
    cutoff = runtime["issue_time_utc"]
    source = ROOT/"data/processed/DRC_numerical_data_daily.csv"
    with source.open() as f:
        rows = sorted([r for r in csv.DictReader(f)
                       if r["nom"] == "DRC" and r["date"] <= cutoff[:10]], key=lambda r:r["date"])
    cols = {m:f"national_cumulative_confirmed_{m}" for m in ["cases","deaths"]}
    anchor = max(r["date"] for r in rows if any(r[c] for c in cols.values()))
    def latest(col, at=anchor):
        return next((r["date"],float(r[col])) for r in reversed(rows) if r["date"]<=at and r[col])
    anchors = {m:latest(c) for m,c in cols.items()}
    cases, deaths = anchors["cases"][1], anchors["deaths"][1]
    cfr = deaths/cases
    recent = {}
    recent_detail = {}
    for days,_ in PARAMETERS["recency_window_days"]:
        at = (date.fromisoformat(anchor)-timedelta(days=days)).isoformat()
        old_date,old_value = latest(cols["cases"],at)
        recent[days] = (cases-old_value)/cases
        recent_detail[days] = {"comparison_date":old_date,"cases":old_value,
                               "increment":cases-old_value,"share":recent[days]}
    q,z = mixture(cfr,recent)
    all_values = {}
    for metric in q:
        all_values[metric] = {"reporting_rate":q[metric],
            "underreporting_rate":[1-v for v in reversed(q[metric])],
            "underreporting_factor":[1/v for v in reversed(q[metric])]}
    suffix = ""
    version = 1
    while ((ROOT/f"forecasts/underreporting/{forecast_date}_full{suffix}.csv").exists()
           or (ROOT/f"reasoning/{forecast_date}_underreporting-full{suffix}.md").exists()
           or (ROOT/f"reasoning/code/{forecast_date}_underreporting-audit{suffix}.json").exists()):
        version += 1
        suffix = f"_v{version}"
    out = ROOT/f"forecasts/underreporting/{forecast_date}_full{suffix}.csv"
    with out.open("w",newline="") as f:
        writer = csv.writer(f)
        writer.writerow(HEADER)
        for metric,quantities in all_values.items():
            for quantity,values in quantities.items():
                digits = 2 if quantity == "underreporting_factor" else 3
                writer.writerow([forecast_date,anchor,"DRC",metric,quantity]+[f"{v:.{digits}f}" for v in values])
    sensitivities = {}
    for label,kwargs in [("fully_mature_equal_notification",{"mature":True,"synchronous":True}),
                         ("equal_notification",{"synchronous":True})]+[
            (f"death_prior_median_{v}",{"death_median":v}) for v in PARAMETERS["sensitivity_death_prior_medians"]]:
        sq,sz = mixture(cfr,recent,**kwargs)
        sensitivities[label] = {m:{"reporting_median":v[9],"factor_median":1/v[9],
                                   "factor_lo90":1/v[-1],"factor_hi90":1/v[0]} for m,v in sq.items()}
    prior_files = sorted((ROOT/"prior_forecasts/underreporting").glob("*_full*.csv"))
    prior = []
    if prior_files:
        with prior_files[-1].open() as f:
            prior = list(csv.DictReader(f))
    prior_anchor = prior[0]["anchor_date"] if prior else None
    prior_counts = {m:latest(c,prior_anchor)[1] for m,c in cols.items()} if prior_anchor else {}
    audit = {"runtime":runtime,"parameters":PARAMETERS,"source_sha256":hashlib.sha256(source.read_bytes()).hexdigest(),
        "anchor_date":anchor,"anchors":anchors,"observed_cfr":cfr,"recent":recent_detail,
        "feasible_probability":z,"unrounded_quantiles":all_values,"sensitivities":sensitivities,
        "prior_file":str(prior_files[-1].relative_to(ROOT)) if prior else None,"prior_anchor":prior_anchor,
        "prior_counts":prior_counts,"prior_csv_rows":prior,
        "other_series_latest":{c:latest(c) for c in rows[0] if c not in ["date","nom"] and c not in cols.values()},
        "mechanical_corrected_equivalents":{m:{"median":anchors[m][1]/v[9],
             "lo90":anchors[m][1]/v[-1],"hi90":anchors[m][1]/v[0]} for m,v in q.items()},
        "csv_path":str(out.relative_to(ROOT)),
        "reasoning_path":f"reasoning/{forecast_date}_underreporting-full{suffix}.md"}
    # Read-back validation of the actual serialized artifact and precision intervals.
    with out.open() as f:
        reader = csv.DictReader(f)
        assert reader.fieldnames == HEADER
        saved = list(reader)
    assert len(saved) == 6
    assert {(r["metric"],r["quantity"]) for r in saved} == {
        (m,t) for m in q for t in all_values[m]}
    for r in saved:
        assert [r[x] for x in HEADER[:3]] == [forecast_date,anchor,"DRC"]
        vals = [float(r[k]) for k in LABELS]
        assert vals == sorted(vals)
        expected = all_values[r["metric"]][r["quantity"]]
        tol = .005000001 if r["quantity"]=="underreporting_factor" else .000500001
        assert all(abs(a-b)<=tol for a,b in zip(vals,expected))
        assert all((v>=1 if r["quantity"]=="underreporting_factor" else
                   0<v<=1 if r["quantity"]=="reporting_rate" else 0<=v<1) for v in vals)
    for m in q:
        rr = next(r for r in saved if r["metric"]==m and r["quantity"]=="reporting_rate")
        ur = next(r for r in saved if r["metric"]==m and r["quantity"]=="underreporting_rate")
        uf = next(r for r in saved if r["metric"]==m and r["quantity"]=="underreporting_factor")
        for a,b in zip(LABELS,reversed(LABELS)):
            r,u,f = float(rr[a]),float(ur[b]),float(uf[b])
            assert abs(1-r-u)<=.001000001
            # Reciprocal transforms compared through rate rounding intervals.
            assert f+.005000001 >= 1/(r+.000500001)
            assert f-.005000001 <= 1/(r-.000500001)
    audit["validation"] = "PASS: six rows; exact header; ranges; ordering; all transforms within rounding; all values reproduced"
    audit_path = ROOT/f"reasoning/code/{forecast_date}_underreporting-audit{suffix}.json"
    audit_path.write_text(json.dumps(audit,indent=2)+"\n")
    print(json.dumps({k:audit[k] for k in ["csv_path","reasoning_path","anchors","observed_cfr",
        "recent","feasible_probability","mechanical_corrected_equivalents","sensitivities","validation"]},indent=2))


if __name__ == "__main__":
    main()
