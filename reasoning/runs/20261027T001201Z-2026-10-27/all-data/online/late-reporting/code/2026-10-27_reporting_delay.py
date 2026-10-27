"""Population-level conditional reporting-delay scenarios; Python standard library.

Run from /work. --validate PATH recomputes and compares every serialized cell.
All substantive judgments are in PARAMETERS and documented in the evidence template.
No occurrence-cohort reporting triangle is available; this is not a fitted posterior.
"""
import argparse
import csv
import datetime as dt
import hashlib
import io
import json
import math
from pathlib import Path
import random
import statistics

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = Path(__file__).resolve()
TEMPLATE = SCRIPT.with_name('2026-10-27_reporting_delay_evidence.md')
SERIES = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
RUNTIME = json.loads((ROOT / 'run-context.json').read_text())
FORECAST_DATE = dt.date.fromisoformat(RUNTIME['forecast_date'])
ISSUE_TIME = dt.datetime.fromisoformat(RUNTIME['issue_time_utc'].replace('Z', '+00:00'))
WEEK_END = FORECAST_DATE - dt.timedelta(days=(FORECAST_DATE.weekday() + 1) % 7)
PARAMETERS = {
    'delay_family': 'two_exponential_mixture',
    'condition_on_eventual_reporting': True,
    'delay_stationary_within_cohort': True,
    'report_clock': 'entry_in_confirmed_surveillance_as_of_series',
    'extra_publication_delay_days': 0,
    'week_days': 7,
    'cases': {'routine_mean_days': 5.5, 'slow_mean_days': 24., 'slow_weight': .34,
              'duration_log_sd': .60, 'slow_excess_log_sd': .42},
    'deaths': {'routine_mean_days': 9., 'slow_mean_days': 34., 'slow_weight': .46,
               'duration_log_sd': .65, 'slow_excess_log_sd': .47},
    'weight_congestion_logit_loading': .65,
    'weight_independent_logit_sd': .45,
    'occurrence_week_log_growth_mean': 0.,
    'occurrence_week_log_growth_sd': .35,
    'disruption_probability': .20,
    'disruption_duration_multiplier': 1.50,
    'disruption_changes_slow_weight': False,
    'n_scenarios': 200000,
    'seeds': {'cases': 20261027, 'deaths': 20261028},
    'finite_cohort_sampling': False,
    'quantile_method': 'linear_type7',
    'fraction_decimal_places': 3,
    'scenario_balance_tolerance': 1e-12,
    'median_balance_tolerance': .05,
    'quadrature_points': 20000,
    'quadrature_scenarios_per_metric': 12,
    'quadrature_tolerance': 1e-7,
    'context_scale_assumption': 'latest_observed_current_week_report_throughput_times_7_over_days',
    'sensitivity_disruption_probabilities': [0., .20, .40],
    'sensitivity_delay_multipliers': [.5, 1., 2.],
}
QS = ['lo90','lo80','lo70','lo60','lo50','lo40','lo30','lo20','lo10',
      'median','hi10','hi20','hi30','hi40','hi50','hi60','hi70','hi80','hi90']
PROBS = [(i+1)/20 for i in range(19)]
HEADER = ['forecast_date','anchor_date','current_week_ending','country','metric',
          'quantity','horizon','horizon_week_ending'] + QS

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def quantile_sorted(a, p):
    x = (len(a)-1)*p
    i = int(x)
    return a[i] + (a[min(i+1,len(a)-1)]-a[i])*(x-i)

def quantiles(a):
    a = sorted(a)
    return [quantile_sorted(a, p) for p in PROBS]

def J(x):
    return -math.expm1(-x)/x if abs(x) > 1e-8 else 1-x/2+x*x/6

def survival(f, s, w, g):
    days = PARAMETERS['week_days']
    af = (1-w)*J(days/f+g)/J(g)
    ass = w*J(days/s+g)/J(g)
    return [af*math.exp(-days*k/f)+ass*math.exp(-days*k/s) for k in range(5)]

def quantities(S):
    return [S[0]] + [S[k-1]-S[k] for k in range(1,5)] + S[1:]

def quadrature(f,s,w,g):
    n = PARAMETERS['quadrature_points']
    aa = [(i+.5)*7/n for i in range(n)]
    weights = [math.exp(-g*a/7) for a in aa]
    denom = sum(weights)
    return [sum(v*((1-w)*math.exp(-(a+7*k)/f)+w*math.exp(-(a+7*k)/s))
                for a,v in zip(aa,weights))/denom for k in range(5)]

def simulate(metric):
    p = PARAMETERS[metric]
    rng = random.Random(PARAMETERS['seeds'][metric])
    samples = [[] for _ in range(9)]
    sensitivity = {str(prob): [[],[]] for prob in PARAMETERS['sensitivity_disruption_probabilities']}
    max_balance = 0.
    max_quad = 0.
    for i in range(PARAMETERS['n_scenarios']):
        z,zt,zw,zg = [rng.gauss(0,1) for _ in range(4)]
        u = rng.random()
        c = math.exp(p['duration_log_sd']*z)
        f = p['routine_mean_days']*c
        s = f + (p['slow_mean_days']-p['routine_mean_days'])*c*math.exp(p['slow_excess_log_sd']*zt)
        w = 1/(1+math.exp(-(math.log(p['slow_weight']/(1-p['slow_weight']))
              + PARAMETERS['weight_congestion_logit_loading']*z
              + PARAMETERS['weight_independent_logit_sd']*zw)))
        g = PARAMETERS['occurrence_week_log_growth_mean']+PARAMETERS['occurrence_week_log_growth_sd']*zg
        Sbase = survival(f,s,w,g)
        mult = PARAMETERS['disruption_duration_multiplier']
        Sdis = survival(f*mult,s*mult,w,g)
        S = Sdis if u < PARAMETERS['disruption_probability'] else Sbase
        vals = quantities(S)
        for a,v in zip(samples,vals):
            assert 0 <= v <= 1
            a.append(v)
        for k in range(1,5):
            assert S[k] <= S[k-1] <= S[0]
            err = abs(S[k]-(S[0]-sum(vals[1:k+1])))
            max_balance = max(max_balance,err)
        assert abs(S[0]-sum(vals[1:5])-S[4]) <= PARAMETERS['scenario_balance_tolerance']
        for prob,arr in sensitivity.items():
            ss = Sdis if u < float(prob) else Sbase
            arr[0].append(ss[0]); arr[1].append(ss[4])
        if i < PARAMETERS['quadrature_scenarios_per_metric']:
            d = mult if u < PARAMETERS['disruption_probability'] else 1
            numerical = quadrature(f*d,s*d,w,g)
            max_quad = max(max_quad,max(abs(x-y) for x,y in zip(S,numerical)))
    assert max_balance <= PARAMETERS['scenario_balance_tolerance']
    assert max_quad <= PARAMETERS['quadrature_tolerance']
    q = [quantiles(a) for a in samples]
    med_err = [abs(q[0][9]-sum(q[j][9] for j in range(1,k+1))-q[4+k][9]) for k in range(1,5)]
    assert max(med_err) <= PARAMETERS['median_balance_tolerance']
    central_base = survival(p['routine_mean_days'],p['slow_mean_days'],p['slow_weight'],0.)
    central_dis = survival(p['routine_mean_days']*mult,p['slow_mean_days']*mult,p['slow_weight'],0.)
    # Coherent representative path: average over the disruption state at other parameter centers.
    dp = PARAMETERS['disruption_probability']
    central = [(1-dp)*a+dp*b for a,b in zip(central_base,central_dis)]
    speed_sensitivity = {str(d): quantities(survival(p['routine_mean_days']*d,
        p['slow_mean_days']*d,p['slow_weight'],0)) for d in PARAMETERS['sensitivity_delay_multipliers']}
    return {'quantiles':q, 'central_survival':central, 'central_quantities':quantities(central),
            'max_scenario_balance_error':max_balance,'max_quadrature_error':max_quad,
            'median_balance_errors':med_err,
            'disruption_sensitivity':{prob:[quantiles(v) for v in a] for prob,a in sensitivity.items()},
            'speed_sensitivity_no_disruption':speed_sensitivity}

def evidence():
    rows = list(csv.DictReader(SERIES.open()))
    rows = [r for r in rows if r['nom']=='DRC' and dt.date.fromisoformat(r['date'])<=ISSUE_TIME.date()]
    rows.sort(key=lambda r:r['date'])
    cols = {m:'national_cumulative_confirmed_'+m for m in ['cases','deaths']}
    anchor_date = max(r['date'] for r in rows if any(r[c] for c in cols.values()))
    d = {r['date']:r for r in rows}
    anchors = {m:int([r[c] for r in rows if r['date']<=anchor_date and r[c]][-1]) for m,c in cols.items()}
    out = {'anchor_date':anchor_date,'anchor':anchors,'metrics':{}}
    start = (WEEK_END-dt.timedelta(days=7)).isoformat()
    days = (dt.date.fromisoformat(anchor_date)-dt.date.fromisoformat(start)).days
    for m,c in cols.items():
        partial = int(d[anchor_date][c])-int(d[start][c])
        daily = []
        for j in range(1,days+1):
            date = dt.date.fromisoformat(start)+dt.timedelta(days=j)
            yesterday = date-dt.timedelta(days=1)
            daily.append(int(d[date.isoformat()][c])-int(d[yesterday.isoformat()][c]))
        weeks = []
        for k in [3,2,1]:
            end = WEEK_END-dt.timedelta(days=7*k)
            begin = end-dt.timedelta(days=7)
            weeks.append({'week_ending':end.isoformat(),'increment':int(d[end.isoformat()][c])-int(d[begin.isoformat()][c])})
        prior_six_end = dt.date.fromisoformat(start)-dt.timedelta(days=1)
        prior_six_start = prior_six_end-dt.timedelta(days=days)
        prior_six = int(d[prior_six_end.isoformat()][c])-int(d[prior_six_start.isoformat()][c])
        step = int(d['2026-07-22'][c])-int(d['2026-07-21'][c])
        july_week = int(d['2026-07-26'][c])-int(d['2026-07-19'][c])
        out['metrics'][m] = {'weekly':weeks,'partial_week_increment':partial,'observed_days':days,
            'daily_increments':daily,'max_to_median_daily':max(daily)/statistics.median(daily),
            'prior_matched_days_increment':prior_six,'matched_days_change':partial/prior_six-1,
            'context_scale':partial*7/days,'july22_step':step,'july26_week':july_week,
            'july22_share':step/july_week}
    return out

def make_csv(results, ev):
    rows=[]
    for m,r in results.items():
        layout=[('unreported_this_week',0)]+[('late_report_fraction',k) for k in range(1,5)]+[('still_unreported_fraction',k) for k in range(1,5)]
        for (quantity,k),qs in zip(layout,r['quantiles']):
            row=[FORECAST_DATE.isoformat(),ev['anchor_date'],WEEK_END.isoformat(),'DRC',m,quantity,
                 '0' if k==0 else '+'+str(k),(WEEK_END+dt.timedelta(days=7*k)).isoformat()]
            rows.append(row+[f'{v:.3f}' for v in qs])
    s=io.StringIO(newline='');w=csv.writer(s,lineterminator='\n');w.writerow(HEADER);w.writerows(rows)
    return s.getvalue()

def validate_serialized(text):
    reader=csv.DictReader(io.StringIO(text)); assert reader.fieldnames==HEADER
    rows=list(reader); assert len(rows)==18
    lookup={}
    for r in rows:
        key=(r['metric'],r['quantity'],r['horizon']); assert key not in lookup;lookup[key]=r
        vals=[float(r[q]) for q in QS]
        assert vals==sorted(vals) and all(0<=v<=1 for v in vals)
        assert all(len(r[q].split('.')[1])==3 for q in QS)
        k=int(r['horizon']); assert r['country']=='DRC'
        assert r['forecast_date']==FORECAST_DATE.isoformat() and r['current_week_ending']==WEEK_END.isoformat()
        assert r['horizon_week_ending']==(WEEK_END+dt.timedelta(days=7*k)).isoformat()
    for m in ['cases','deaths']:
        for q in QS:
            vals=[float(lookup[(m,'unreported_this_week','0')][q])]+[
                float(lookup[(m,'still_unreported_fraction','+'+str(k))][q]) for k in range(1,5)]
            assert vals==sorted(vals,reverse=True)
        u=float(lookup[(m,'unreported_this_week','0')]['median'])
        for k in range(1,5):
            late=sum(float(lookup[(m,'late_report_fraction','+'+str(j))]['median']) for j in range(1,k+1))
            remain=float(lookup[(m,'still_unreported_fraction','+'+str(k))]['median'])
            assert abs(u-late-remain)<=PARAMETERS['median_balance_tolerance']

def tables(results,ev):
    lines=['\n## Computed results\n',
      '| Metric | Missing at week end, median (90% interval) | Late +1 | Late +2 | Late +3 | Late +4 | After +4, median (90% interval) |',
      '|---|---|---|---|---|---|---|']
    for m,r in results.items():
        q=r['quantiles']; interval=lambda a:f'{a[9]:.3f} ({a[0]:.3f}–{a[-1]:.3f})'
        lines.append('| '+m+' | '+interval(q[0])+' | '+' | '.join(f'{q[k][9]:.3f}' for k in range(1,5))+' | '+interval(q[8])+' |')
    lines += ['\nAll entries in that table are fractions of the original eventually reported occurrence cohort. Late columns are incremental; the last column arrives after four weeks.\n',
      '| Metric | Still missing +1 | +2 | +3 | +4 |','|---|---|---|---|---|']
    for m,r in results.items(): lines.append('| '+m+' | '+' | '.join(f'{r["quantiles"][k][9]:.3f}' for k in range(5,9))+' |')
    lines += ['\n## Reference-series arithmetic\n','| Metric | Week ending Oct 4 | Oct 11 | Oct 18 | Oct 19–24 (six days) | Prior matched six days | Matched change |','|---|---|---|---|---|---|---|']
    for m,e in ev['metrics'].items():
        lines.append(f'| {m} | '+ ' | '.join(str(v['increment']) for v in e['weekly'])+f' | {e["partial_week_increment"]} | {e["prior_matched_days_increment"]} | {100*e["matched_days_change"]:.1f}% |')
    for m,e in ev['metrics'].items():
        lines.append(f'\n{m.capitalize()}: October 19–24 daily increments are {e["daily_increments"]}; maximum/median = {e["max_to_median_daily"]:.3f}. July 22 step = {e["july22_step"]}/{e["july26_week"]} of the July 20–26 additions = {e["july22_share"]:.1%}.')
    lines += ['\n## Illustrative late counts, not a cohort-size estimate\n',
      'The unknown eventual cohort size is N, so each implied count is N times its fraction. For context only, `context_scale_assumption` uses the observed six-day throughput × 7/6: no same-week-completeness divisor is used. This assumes stationary throughput and balanced cross-cohort inflow/outflow; it does not identify the occurrence cohort. Counts use the coherent representative path (parameter centers, averaged across disruption state), not products of unrelated marginal medians.\n',
      '| Metric | Illustrative scale | Initially missing | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |',
      '|---|---|---|---|---|---|---|---|']
    for m,r in results.items():
        n=ev['metrics'][m]['context_scale']; v=r['central_quantities']
        lines.append(f'| {m} | {n:.2f} | '+' | '.join(f'{n*v[k]:.1f}' for k in [0,1,2,3,4,8])+' |')
    for m,r in results.items():
        v=r['central_quantities']
        lines.append(f'\nCoherent representative fractions ({m}): `'+', '.join(f'{v[k]:.6f}' for k in [0,1,2,3,4,8])+'` (initial, late +1..+4, after +4).')
    lines += ['\n## Sensitivity and validation\n',
      '| Metric | Disruption probability | Missing median | After +4 median |','|---|---|---|---|']
    for m,r in results.items():
        for p,q in r['disruption_sensitivity'].items(): lines.append(f'| {m} | {p} | {q[0][9]:.3f} | {q[1][9]:.3f} |')
    lines += ['\n| Metric | Delay multiplier, no disruption | Missing at parameter centers | After +4 |','|---|---|---|---|']
    for m,r in results.items():
        for factor,v in r['speed_sensitivity_no_disruption'].items(): lines.append(f'| {m} | {factor} | {v[0]:.3f} | {v[8]:.3f} |')
    for m,r in results.items():
        lines.append(f'\n{m}: maximum joint accounting error {r["max_scenario_balance_error"]:.3g}; independent midpoint-quadrature error {r["max_quadrature_error"]:.3g}; marginal-median identity discrepancies at +1..+4: '+', '.join(f'{v:.5f}' for v in r['median_balance_errors'])+'.')
    lines.append('\nAll 400,000 scenarios pass bounds, monotonicity, and exact accounting to 1e-12. Serialized output passes the exact header, 18 unique required rows, Sunday endpoints, three-decimal formatting, ordered intervals, residual monotonicity at every quantile, and median accounting within the predeclared 0.05 tolerance. No marginal quantile is adjusted to force additivity. `--validate` regenerates and compares all 342 fraction cells, as well as every label.')
    return '\n'.join(lines)+'\n'

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--validate',type=Path);args=parser.parse_args()
    ev=evidence();results={m:simulate(m) for m in ['cases','deaths']}
    output=make_csv(results,ev);validate_serialized(output)
    if args.validate:
        existing=args.validate.read_text();validate_serialized(existing);assert existing==output
        print('PASS: all labels and 342 fraction cells exactly reproduced; joint and numerical checks passed.')
        return
    outdir=ROOT/'forecasts/future_underreporting';outdir.mkdir(parents=True,exist_ok=True)
    version=1
    while True:
        suffix='' if version==1 else f'_v{version}'
        csvpath=outdir/f'{FORECAST_DATE}_full{suffix}.csv'
        mdpath=ROOT/'reasoning'/f'{FORECAST_DATE}_future-underreporting-full{suffix}.md'
        auditpath=ROOT/'reasoning'/f'{FORECAST_DATE}_reporting-delay-audit{suffix}.json'
        if not any(p.exists() for p in [csvpath,mdpath,auditpath]): break
        version+=1
    csvpath.write_text(output)
    inputs=[SERIES,ROOT/'run-context.json',ROOT/'bundle-metadata.json',
      ROOT/'data/processed/DRC_numerical_data_daily_metadata.json',
      ROOT/'data/processed/README_bdbv2026_mobility_data.md',
      ROOT/'reasoning/2026-10-20_future-underreporting-full.md',
      ROOT/'prior_forecasts/future_underreporting/2026-10-20_full.csv']
    inputs += [ROOT/'data'/p for p in ['context-summaries/context_summary.json','spread-summaries/spread_summary.json',
       'npi-summaries/npi_summary.json','pharma-summaries/pharma_summary.json',
       'web_research/acceptance_summary.json','web_research/effectiveness_summary.json',
       'web_research/other_findings_summary.json','web_research/flexible_summary.json']]
    # Hashing files records provenance; descriptions and excluded content are never copied to output.
    audit={'forecast_date':str(FORECAST_DATE),'issue_time':RUNTIME['issue_time_utc'],
           'current_week_ending':str(WEEK_END),'parameters':PARAMETERS,'evidence':ev,'results':results,
           'input_sha256':{str(p.relative_to(ROOT)):sha(p) for p in inputs},
           'code_sha256':sha(SCRIPT),'template_sha256':sha(TEMPLATE),'csv_sha256':sha(csvpath)}
    auditpath.write_text(json.dumps(audit,indent=2)+'\n')
    links=f'\nCSV: [{csvpath.name}](../forecasts/future_underreporting/{csvpath.name}). Full-precision audit: [{auditpath.name}]({auditpath.name}).\n'
    mdpath.write_text(TEMPLATE.read_text()+links+tables(results,ev))
    print(json.dumps({'csv':str(csvpath),'reasoning':str(mdpath),'anchor':ev,
        'headlines':{m:r['quantiles'][0] for m,r in results.items()}},indent=2))

if __name__=='__main__':
    main()
