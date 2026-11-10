"""Population reporting-delay scenarios; standard library only.

Run from /work. --validate PATH reproduces every CSV cell without writing.
No external data downloads. All epidemiological judgments are named in P.
"""
import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path
import random
import re
import statistics
from datetime import date, timedelta

ROOT = Path(__file__).resolve().parents[2]
P = {
    "cases": {"routine_mean_days": 5.5, "slow_mean_days": 24.0,
              "slow_weight": 0.34, "duration_log_sd": 0.60,
              "slow_excess_log_sd": 0.42, "seed": 20261110},
    "deaths": {"routine_mean_days": 9.0, "slow_mean_days": 34.0,
               "slow_weight": 0.46, "duration_log_sd": 0.65,
               "slow_excess_log_sd": 0.47, "seed": 20261111},
    "disruption_probability": 0.50,
    "prior_disruption_probability": 0.35,
    "disruption_duration_multiplier": 1.5,
    "weight_congestion_logit_loading": 0.65,
    "weight_independent_logit_sd": 0.45,
    "disruption_changes_slow_weight": False,
    "occurrence_week_log_growth_mean": 0.0,
    "occurrence_week_log_growth_sd": 0.35,
    "occurrence_age_support_days": [0.0, 7.0],
    "delay_stationary_within_cohort": True,
    "extra_publication_delay_days": 0.0,
    "mobility_delay_coefficient": 0.0,
    "finite_cohort_sampling": False,
    "cross_metric_dependence": "unspecified; no joint case/death outputs",
    "scenarios_per_metric": 200000,
    "quantile_method": "linear type 7",
    "quantile_probabilities": [i / 20 for i in range(1, 20)],
    "rounding_decimals": 3,
    "scenario_balance_tolerance": 1e-12,
    "median_balance_tolerance": 0.05,
    "integration_check_scenarios": 12,
    "integration_check_bins": 20000,
    "integration_check_tolerance": 1e-7,
    "disruption_sensitivity_probabilities": [0.0, 0.35, 0.50, 0.65],
    "duration_sensitivity_multipliers": [0.5, 1.0, 2.0],
    "illustrative_cohort_scale": "latest six-day report additions times 7/6; stationary throughput only",
    "illustrative_delay_path": "parameter centers averaged over disruption state",
}
LABELS = [f"lo{i}" for i in range(90, 0, -10)] + ["median"] + [f"hi{i}" for i in range(10, 100, 10)]
HEADER = ["forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity", "horizon", "horizon_week_ending"] + LABELS
SERIES = ROOT / "data/processed/DRC_numerical_data_daily.csv"
PRIOR = ROOT / "prior_forecasts/future_underreporting/2026-11-03_full.csv"
TEMPLATE = Path(__file__).with_name("2026-11-10_reporting_delay_evidence.md")


def j(x):
    return -math.expm1(-x) / x if abs(x) > 1e-8 else 1 - x / 2 + x*x / 6


def survival(f, s, w, g, k):
    return ((1-w)*math.exp(-7*k/f)*j(7/f+g) + w*math.exp(-7*k/s)*j(7/s+g)) / j(g)


def quantiles(values):
    values = sorted(values)
    ans = []
    for p in P["quantile_probabilities"]:
        x = (len(values)-1)*p
        i = int(x)
        ans.append(values[i] + (x-i)*(values[min(i+1, len(values)-1)]-values[i]))
    return ans


def midpoint_survival(f, s, w, g, k):
    bins = P["integration_check_bins"]
    numerator = denominator = 0.0
    for i in range(bins):
        a = 7*(i+0.5)/bins
        weight = math.exp(-g*a/7)
        numerator += weight*((1-w)*math.exp(-(a+7*k)/f)+w*math.exp(-(a+7*k)/s))
        denominator += weight
    return numerator/denominator


def simulate(metric):
    p = P[metric]
    rng = random.Random(p["seed"])
    values = {("unreported_this_week", 0): []}
    values.update({(q, k): [] for q in ["late_report_fraction", "still_unreported_fraction"] for k in range(1, 5)})
    sens = {prob: [[], []] for prob in P["disruption_sensitivity_probabilities"]}
    max_balance = max_integration = 0.0
    logit_w = math.log(p["slow_weight"]/(1-p["slow_weight"]))
    for i in range(P["scenarios_per_metric"]):
        z, zt, zw, zg = [rng.gauss(0, 1) for _ in range(4)]
        u = rng.random()
        scale = math.exp(p["duration_log_sd"]*z)
        f0 = p["routine_mean_days"]*scale
        s0 = scale*(p["routine_mean_days"] + (p["slow_mean_days"]-p["routine_mean_days"])*math.exp(p["slow_excess_log_sd"]*zt))
        w = 1/(1+math.exp(-(logit_w+P["weight_congestion_logit_loading"]*z+P["weight_independent_logit_sd"]*zw)))
        g = P["occurrence_week_log_growth_mean"]+P["occurrence_week_log_growth_sd"]*zg
        b = P["disruption_duration_multiplier"] if u < P["disruption_probability"] else 1
        f, s = b*f0, b*s0
        S = [survival(f, s, w, g, k) for k in range(5)]
        L = [S[k-1]-S[k] for k in range(1, 5)]
        assert all(0 <= v <= 1 for v in S+L)
        assert all(S[k] <= S[k-1] for k in range(1, 5))
        errs = [abs(S[k]-(S[0]-sum(L[:k]))) for k in range(1, 5)]
        errs.append(abs(S[0]-sum(L)-S[4]))
        max_balance = max(max_balance, *errs)
        values[("unreported_this_week", 0)].append(S[0])
        for k in range(1, 5):
            values[("late_report_fraction", k)].append(L[k-1])
            values[("still_unreported_fraction", k)].append(S[k])
        for prob in sens:
            bs = P["disruption_duration_multiplier"] if u < prob else 1
            sens[prob][0].append(survival(bs*f0, bs*s0, w, g, 0))
            sens[prob][1].append(survival(bs*f0, bs*s0, w, g, 4))
        if i < P["integration_check_scenarios"]:
            for k in [0, 1, 4]:
                max_integration = max(max_integration, abs(S[k]-midpoint_survival(f, s, w, g, k)))
    assert max_balance < P["scenario_balance_tolerance"]
    assert max_integration < P["integration_check_tolerance"]
    qs = {f"{q}:{k}": quantiles(v) for (q, k), v in values.items()}
    sensitivity = [{"probability": prob, "initial_median": statistics.median(v[0]), "after4_median": statistics.median(v[1])} for prob, v in sens.items()]
    mederr = [abs(qs["unreported_this_week:0"][9]-sum(qs[f"late_report_fraction:{j}"][9] for j in range(1, k+1))-qs[f"still_unreported_fraction:{k}"][9]) for k in range(1, 5)]
    assert max(mederr) < P["median_balance_tolerance"]
    for k in range(1, 5):
        before = qs["unreported_this_week:0"] if k == 1 else qs[f"still_unreported_fraction:{k-1}"]
        assert all(a >= b for a, b in zip(before, qs[f"still_unreported_fraction:{k}"]))
    center = []
    for k in range(5):
        a = survival(p["routine_mean_days"], p["slow_mean_days"], p["slow_weight"], 0, k)
        b = survival(p["routine_mean_days"]*P["disruption_duration_multiplier"], p["slow_mean_days"]*P["disruption_duration_multiplier"], p["slow_weight"], 0, k)
        center.append((1-P["disruption_probability"])*a+P["disruption_probability"]*b)
    duration_sensitivity = [{"duration_multiplier": b, "initial": survival(b*p["routine_mean_days"],b*p["slow_mean_days"],p["slow_weight"],0,0), "after4": survival(b*p["routine_mean_days"],b*p["slow_mean_days"],p["slow_weight"],0,4)} for b in P["duration_sensitivity_multipliers"]]
    return {"quantiles": qs, "disruption_sensitivity": sensitivity,
            "duration_sensitivity": duration_sensitivity, "center_survival": center,
            "maximum_path_accounting_error": max_balance, "maximum_integration_error": max_integration,
            "marginal_median_accounting_errors": mederr}


def table(headers, rows):
    return "\n".join(["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"]*len(headers)) + " |"] + ["| " + " | ".join(map(str,r)) + " |" for r in rows])


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--validate", type=Path)
    args = parser.parse_args()
    runtime = json.loads((ROOT/"run-context.json").read_text())
    fd = date.fromisoformat(runtime["forecast_date"])
    cutoff = runtime["issue_time_utc"]
    assert str(fd) == "2026-11-10" and cutoff == "2026-11-10T06:09:12Z"
    week = fd-timedelta(days=(fd.weekday()+1)%7)
    data = [r for r in csv.DictReader(SERIES.open()) if r['nom']=='DRC' and r['date'] <= cutoff[:10]]
    cols = {m: "national_cumulative_confirmed_"+m for m in ["cases", "deaths"]}
    anchor = max(r['date'] for r in data if any(r[c] for c in cols.values()))
    arithmetic = {}
    prior_rows = list(csv.DictReader(PRIOR.open()))
    prior_anchor = prior_rows[0]['anchor_date']
    prior_week = prior_rows[0]['current_week_ending']
    for m,c in cols.items():
        observed = {r['date']: int(r[c]) for r in data if r[c] and r['date']<=anchor}
        lastdate = max(observed)
        intervals=[]
        days = sorted(d for d in observed if prior_week <= d <= anchor)
        for a,b in zip(days,days[1:]):
            nd = (date.fromisoformat(b)-date.fromisoformat(a)).days
            change=observed[b]-observed[a]
            intervals.append({"start": a,"end": b,"days": nd,"change": change,"daily_average": change/nd})
        latest6=observed[anchor]-observed[prior_week]
        prev6=observed[prior_anchor]-observed['2026-10-25']
        recent_rates=[v['daily_average'] for v in intervals]
        arithmetic[m]={"anchor_value":observed[lastdate],"metric_anchor_date":lastdate,
                       "prior_anchor_current_value":observed[prior_anchor],
                       "since_prior_anchor":observed[anchor]-observed[prior_anchor],
                       "prior_sunday_addition":observed[prior_week]-observed[prior_anchor],
                       "latest_six_day_additions":latest6,"previous_six_day_additions":prev6,
                       "matched_six_day_percent_change":100*(latest6/prev6-1),
                       "intervals":intervals,"max_to_median_daily_rate":max(recent_rates)/statistics.median(recent_rates),
                       "weekly_additions":{b:observed[b]-observed[a] for a,b in [('2026-10-04','2026-10-11'),('2026-10-11','2026-10-18'),('2026-10-18','2026-10-25'),('2026-10-25','2026-11-01')]},
                       "illustrative_cohort_scale":latest6*7/6}
    results={m:simulate(m) for m in cols}
    rows=[]
    for m,res in results.items():
        for key,q in res['quantiles'].items():
            quantity,ks=key.split(':'); k=int(ks)
            assert all(q[i]<=q[i+1] for i in range(len(q)-1))
            rows.append([str(fd),anchor,str(week),'DRC',m,quantity,'0' if k==0 else f'+{k}',str(week+timedelta(days=7*k))]+[f'{v:.3f}' for v in q])
    assert len(rows)==18 and len({tuple(r[:8]) for r in rows})==18
    for r in rows:
        assert len(r)==len(HEADER)
        assert all(re.fullmatch(r'0\.\d{3}|1\.000',v) for v in r[8:])
        assert all(float(a)<=float(b) for a,b in zip(r[8:],r[9:]))
    for m in cols:
        mr={(r[5],int(r[6])):[float(v) for v in r[8:]] for r in rows if r[4]==m}
        S0=mr['unreported_this_week',0]
        for k in range(1,5):
            prev=S0 if k==1 else mr['still_unreported_fraction',k-1]
            assert all(a>=b for a,b in zip(prev,mr['still_unreported_fraction',k]))
            assert abs(S0[9]-sum(mr['late_report_fraction',j][9] for j in range(1,k+1))-mr['still_unreported_fraction',k][9]) < P['median_balance_tolerance']
    buffer=io.StringIO(newline=''); writer=csv.writer(buffer,lineterminator='\n'); writer.writerow(HEADER);writer.writerows(rows)
    csv_text=buffer.getvalue()
    if args.validate:
        existing=list(csv.reader(args.validate.open()))
        assert existing==[HEADER]+rows, 'CSV differs from deterministic reproduction'
        print(json.dumps({'validated':str(args.validate),'rows':18,'fraction_cells':18*19,'all_checks':'passed'}))
        return
    target_dir=ROOT/'forecasts/future_underreporting'; target_dir.mkdir(parents=True,exist_ok=True)
    n=1
    while True:
        suffix='' if n==1 else f'_v{n}'
        csv_path=target_dir/f'{fd}_full{suffix}.csv'
        md_path=ROOT/'reasoning'/f'{fd}_future-underreporting-full{suffix}.md'
        audit_path=ROOT/'reasoning/code'/f'{fd}_reporting_delay_audit{suffix}.json'
        if not any(p.exists() for p in [csv_path,md_path,audit_path]):break
        n+=1
    csv_path.write_text(csv_text)
    result_rows=[]; residual_rows=[];count_rows=[];sens_rows=[];duration_rows=[];arith_rows=[]
    checks=[]
    for m,res in results.items():
        q=res['quantiles']; initial=q['unreported_this_week:0'];tail=q['still_unreported_fraction:4']
        result_rows.append([m,f'{initial[9]:.3f} ({initial[0]:.3f}–{initial[-1]:.3f})']+[f"{q[f'late_report_fraction:{k}'][9]:.3f}" for k in range(1,5)]+[f'{tail[9]:.3f} ({tail[0]:.3f}–{tail[-1]:.3f})'])
        residual_rows.append([m]+[f"{q[f'still_unreported_fraction:{k}'][9]:.3f}" for k in range(1,5)])
        N=arithmetic[m]['illustrative_cohort_scale'];S=res['center_survival']
        counts=[N*S[0]]+[N*(S[k-1]-S[k]) for k in range(1,5)]+[N*S[4]]
        res['illustrative_counts']={'N':N,'initial_missing':counts[0],'late':counts[1:5],'after4':counts[5]}
        count_rows.append([m,f'{N:.2f}']+[f'{x:.1f}' for x in counts])
        for a in res['disruption_sensitivity']:sens_rows.append([m,a['probability'],f"{a['initial_median']:.3f}",f"{a['after4_median']:.3f}"])
        for a in res['duration_sensitivity']:duration_rows.append([m,a['duration_multiplier'],f"{a['initial']:.3f}",f"{a['after4']:.3f}"])
        a=arithmetic[m]
        arith_rows.append([m]+list(a['weekly_additions'].values())+[a['latest_six_day_additions'],a['previous_six_day_additions'],f"{a['matched_six_day_percent_change']:.2f}%"])
        checks.append(f"{m}: maximum path accounting error {res['maximum_path_accounting_error']:.3g}; midpoint-integration error {res['maximum_integration_error']:.3g}; marginal-median accounting discrepancies (+1 through +4) "+', '.join(f'{v:.5f}' for v in res['marginal_median_accounting_errors'])+'.')
    computed='\n\n'.join([
        f'CSV: [{csv_path.name}](../{csv_path.relative_to(ROOT)}). Audit: [{audit_path.name}](code/{audit_path.name}).',
        table(['Metric','Missing at week end (90% interval)','Late +1','Late +2','Late +3','Late +4','After +4 (90% interval)'],result_rows),
        table(['Metric','Still missing +1','+2','+3','+4'],residual_rows),
        '**Computed report-date arithmetic**',
        table(['Metric','Week Oct 11','Oct 18','Oct 25','Nov 1','Nov 2–7','Oct 26–31','Matched change'],arith_rows),
        '\n\n'.join(f"{m}: intervals = `{json.dumps(a['intervals'])}`. Maximum/median interval-normalized daily rate = {a['max_to_median_daily_rate']:.3f}." for m,a in arithmetic.items()),
        '**Illustrative counts, conditional on a throughput-scale cohort**',
        table(['Metric','Illustrative N','Initially missing','Late +1','Late +2','Late +3','Late +4','After +4'],count_rows),
        '**Same-draw sensitivity to disruption probability**',
        table(['Metric','Disruption probability','Missing median','After +4 median'],sens_rows),
        '**Structural sensitivity at parameter centers without disruption**',
        table(['Metric','Duration multiplier','Missing','After +4'],duration_rows),
        '**Validation results**','\n\n'.join(checks),
        'All 400,000 scenario paths pass bounds, monotonicity and accounting. The serialized CSV passes the exact header, 18 unique rows, dates and horizons, three-decimal fractions, interval nesting, residual monotonicity at all 19 quantiles and median accounting within 0.05. No quantile was adjusted to enforce additivity.'
    ])
    md=TEMPLATE.read_text().replace('{{COMPUTED}}',computed).replace('{{CSV_PATH}}',str(csv_path.relative_to(ROOT)))
    md_path.write_text(md)
    inputs=[SERIES,ROOT/'run-context.json',ROOT/'bundle-metadata.json',PRIOR,ROOT/'reasoning/2026-11-03_future-underreporting-full.md',ROOT/'data/processed/DRC_numerical_data_daily_metadata.json',ROOT/'data/processed/README_bdbv2026_mobility_data.md']
    inputs += [ROOT/f'data/{x}-summaries/{x}_summary.json' for x in ['context','spread','npi','pharma']]
    inputs += [ROOT/f'data/web_research/{x}_summary.json' for x in ['effectiveness','acceptance','other_findings','flexible']]
    audit={'runtime':runtime,'anchor_date':anchor,'current_week_ending':str(week),'parameters':P,'arithmetic':arithmetic,'results':results,'prior_csv_rows':prior_rows,
           'sha256':{str(p.relative_to(ROOT)):digest(p) for p in inputs+[Path(__file__),TEMPLATE,csv_path,md_path]}}
    audit_path.write_text(json.dumps(audit,indent=2)+'\n')
    print(json.dumps({'csv':str(csv_path.relative_to(ROOT)),'reasoning':str(md_path.relative_to(ROOT)),'audit':str(audit_path.relative_to(ROOT)),'results':result_rows,'checks':checks},indent=2))


if __name__=='__main__':
    main()
