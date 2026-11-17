"""Reproducible population reporting-delay scenarios; Python standard library only.

Run from /work. --validate PATH regenerates and compares all CSV cells without
writing. All substantive judgments are in P and documented in the evidence file.
No occurrence/report triangle is available: this is not a fitted posterior.
"""
import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path
import random
import statistics
from datetime import date, timedelta

ROOT = Path(__file__).resolve().parents[2]
P = {
    'cases': dict(routine_mean_days=5.5, slow_mean_days=24.0, slow_weight=.34,
                  duration_log_sd=.60, slow_excess_log_sd=.42, seed=20261117),
    'deaths': dict(routine_mean_days=9.0, slow_mean_days=34.0, slow_weight=.46,
                   duration_log_sd=.65, slow_excess_log_sd=.47, seed=20261118),
    'scenarios_per_metric': 200000,
    'disruption_probability': .50, 'disruption_duration_multiplier': 1.5,
    'weight_congestion_logit_loading': .65, 'weight_independent_logit_sd': .45,
    'occurrence_week_log_growth_mean': 0.0, 'occurrence_week_log_growth_sd': .35,
    'week_days': 7, 'max_horizon': 4, 'extra_publication_delay_days': 0,
    'mobility_delay_coefficient': 0, 'finite_cohort_sampling': False,
    'delay_stationary_within_cohort': True, 'disruption_changes_slow_weight': False,
    'illustrative_cohort_scale': 'latest_six_day_notifications_times_7_over_6',
    'illustrative_delay_path': 'parameter_centers_averaged_over_disruption_states',
    'sensitivity_disruption_probabilities': [0.0, .25, .50, .75],
    'sensitivity_duration_multipliers': [.5, 1., 2.],
    'scenario_balance_tolerance': 1e-12, 'median_balance_tolerance': .05,
    'quadrature_bins': 20000, 'quadrature_scenarios': 12,
    'quadrature_tolerance': 1e-7, 'quantile_method': 'linear_type_7',
}
QC = [f'lo{x}' for x in range(90, 0, -10)] + ['median'] + [f'hi{x}' for x in range(10, 100, 10)]
HEADER = ['forecast_date','anchor_date','current_week_ending','country','metric',
          'quantity','horizon','horizon_week_ending'] + QC
PROBS = [i/20 for i in range(1,20)]

def quantiles(values):
    x = sorted(values)
    def q(p):
        j = (len(x)-1)*p
        lo = int(j)
        return x[lo] + (j-lo)*(x[min(lo+1,len(x)-1)]-x[lo])
    return [q(p) for p in PROBS]

def J(x):
    return -math.expm1(-x)/x if abs(x)>1e-8 else 1-x/2+x*x/6

def survival(f,s,w,g):
    return [((1-w)*math.exp(-7*k/f)*J(7/f+g)+w*math.exp(-7*k/s)*J(7/s+g))/J(g)
            for k in range(5)]

def simulate(metric):
    p=P[metric]; rng=random.Random(p['seed'])
    arrays={('unreported_this_week',0):[]}
    arrays.update({(q,k):[] for q in ['late_report_fraction','still_unreported_fraction'] for k in range(1,5)})
    sens={v:[[],[]] for v in P['sensitivity_disruption_probabilities']}
    max_balance=0.; max_quad=0.
    for n in range(P['scenarios_per_metric']):
        z,zt,zw,zg = [rng.gauss(0,1) for _ in range(4)]
        u=rng.random()
        c=math.exp(p['duration_log_sd']*z)
        f0=p['routine_mean_days']*c
        s0=c*(p['routine_mean_days']+(p['slow_mean_days']-p['routine_mean_days'])*math.exp(p['slow_excess_log_sd']*zt))
        w=1/(1+math.exp(-(math.log(p['slow_weight']/(1-p['slow_weight']))+
                          P['weight_congestion_logit_loading']*z+P['weight_independent_logit_sd']*zw)))
        g=P['occurrence_week_log_growth_mean']+P['occurrence_week_log_growth_sd']*zg
        b=P['disruption_duration_multiplier'] if u<P['disruption_probability'] else 1.
        f,s=b*f0,b*s0
        S=survival(f,s,w,g)
        L=[S[k-1]-S[k] for k in range(1,5)]
        assert all(0<=x<=1 for x in S+L)
        assert all(S[k]<=S[k-1] for k in range(1,5))
        err=max(abs(S[k]-(S[0]-sum(L[:k]))) for k in range(1,5))
        max_balance=max(max_balance,err)
        assert err<P['scenario_balance_tolerance']
        arrays['unreported_this_week',0].append(S[0])
        for k in range(1,5):
            arrays['late_report_fraction',k].append(L[k-1])
            arrays['still_unreported_fraction',k].append(S[k])
        for prob,vals in sens.items():
            b2=P['disruption_duration_multiplier'] if u<prob else 1.
            S2=survival(f0*b2,s0*b2,w,g)
            vals[0].append(S2[0]); vals[1].append(S2[4])
        if n<P['quadrature_scenarios']:
            bins=P['quadrature_bins']; den=0.; nums=[0.,0.,0.]
            for i in range(bins):
                a=7*(i+.5)/bins; weight=math.exp(-g*a/7); den+=weight
                for j,k in enumerate([0,1,4]):
                    nums[j]+=weight*((1-w)*math.exp(-(a+7*k)/f)+w*math.exp(-(a+7*k)/s))
            max_quad=max(max_quad,max(abs(nums[j]/den-S[k]) for j,k in enumerate([0,1,4])))
    assert max_quad<P['quadrature_tolerance']
    qs={f'{q}:{k}':quantiles(v) for (q,k),v in arrays.items()}
    sensitivities={str(prob):[statistics.median(v[0]),statistics.median(v[1])] for prob,v in sens.items()}
    mederr=[abs(qs['unreported_this_week:0'][9]-sum(qs[f'late_report_fraction:{j}'][9] for j in range(1,k+1))-qs[f'still_unreported_fraction:{k}'][9]) for k in range(1,5)]
    assert max(mederr)<P['median_balance_tolerance']
    center=[0.]*5
    for b,prob in [(1.,1-P['disruption_probability']),(P['disruption_duration_multiplier'],P['disruption_probability'])]:
        S=survival(p['routine_mean_days']*b,p['slow_mean_days']*b,p['slow_weight'],P['occurrence_week_log_growth_mean'])
        center=[a+prob*v for a,v in zip(center,S)]
    structural={str(b):[survival(p['routine_mean_days']*b,p['slow_mean_days']*b,p['slow_weight'],0)[k] for k in [0,4]] for b in P['sensitivity_duration_multipliers']}
    return dict(quantiles=qs,center_survival=center,sensitivity=sensitivities,structural=structural,
                validation=dict(max_path_error=max_balance,max_quadrature_error=max_quad,median_errors=mederr))

def validate(rows,frame):
    assert len(rows)==18
    seen=set()
    for r in rows:
        assert list(r)==HEADER
        assert r['country']=='DRC' and r['metric'] in ['cases','deaths']
        k=int(r['horizon']); q=r['quantity'];seen.add((r['metric'],q,k))
        assert q in ['unreported_this_week','late_report_fraction','still_unreported_fraction']
        assert r['horizon']==('0' if q=='unreported_this_week' else f'+{k}')
        assert (k==0 if q=='unreported_this_week' else 1<=k<=4)
        assert r['forecast_date']==frame['forecast_date'] and r['anchor_date']==frame['anchor_date']
        assert r['current_week_ending']==frame['current_week_ending']
        assert r['horizon_week_ending']==str(date.fromisoformat(frame['current_week_ending'])+timedelta(days=7*k))
        vals=[float(r[c]) for c in QC];assert 0<=vals[0]<=vals[-1]<=1
        assert vals==sorted(vals)
        assert all(len(r[c].split('.')[-1])==3 for c in QC)
    assert len(seen)==18
    for m in ['cases','deaths']:
        lookup={(r['quantity'],int(r['horizon'])):r for r in rows if r['metric']==m}
        for col in QC:
            vals=[float(lookup['unreported_this_week',0][col])]+[float(lookup['still_unreported_fraction',k][col]) for k in range(1,5)]
            assert vals==sorted(vals,reverse=True)
        for k in range(1,5):
            err=abs(float(lookup['unreported_this_week',0]['median'])-sum(float(lookup['late_report_fraction',j]['median']) for j in range(1,k+1))-float(lookup['still_unreported_fraction',k]['median']))
            assert err<=P['median_balance_tolerance']

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--validate');args=parser.parse_args()
    runtime=json.loads((ROOT/'run-context.json').read_text())
    forecast=date.fromisoformat(runtime['forecast_date']);cutoff=runtime['issue_time_utc']
    assert str(forecast)=='2026-11-17' and cutoff=='2026-11-17T00:37:04Z'
    assert json.loads((ROOT/'bundle-metadata.json').read_text())['available_at']<=cutoff
    week=forecast-timedelta(days=(forecast.weekday()+1)%7)
    src=ROOT/'data/processed/DRC_numerical_data_daily.csv'
    raw=[r for r in csv.DictReader(src.open()) if r['nom']=='DRC' and r['date']<=cutoff[:10]]
    columns={m:f'national_cumulative_confirmed_{m}' for m in ['cases','deaths']}
    anchor=max(r['date'] for r in raw if any(r[c] for c in columns.values()))
    series={m:{r['date']:int(r[c]) for r in raw if r[c] and r['date']<=anchor} for m,c in columns.items()}
    frame=dict(forecast_date=str(forecast),issue_time_utc=cutoff,anchor_date=anchor,current_week_ending=str(week),
               cohort_start=str(week-timedelta(days=6)),anchors={m:v[max(v)] for m,v in series.items()})
    arithmetic={}
    for m,v in series.items():
        last=v['2026-11-14']-v['2026-11-08'];prev=v['2026-11-07']-v['2026-11-01']
        increments=[v[str(date(2026,11,d))]-v[str(date(2026,11,d-1))] for d in range(9,15)]
        arithmetic[m]=dict(latest_six_days=last,previous_six_days=prev,matched_percent_change=100*(last/prev-1),
          daily_increments=increments,max_to_median=max(increments)/statistics.median(increments),
          sunday_newly_visible=v['2026-11-08']-v['2026-11-07'],since_prior_anchor=v['2026-11-14']-v['2026-11-07'],
          weekly_additions={str(w):v[str(w)]-v[str(w-timedelta(days=7))] for w in [date(2026,10,18),date(2026,10,25),date(2026,11,1),date(2026,11,8)]},
          illustrative_N=last*7/6)
    prior_path=ROOT/'prior_forecasts/future_underreporting/2026-11-10_full.csv'
    prior=list(csv.DictReader(prior_path.open()))
    results={m:simulate(m) for m in ['cases','deaths']};rows=[]
    for m,result in results.items():
        for q,k in [('unreported_this_week',0)]+[(q,k) for q in ['late_report_fraction','still_unreported_fraction'] for k in range(1,5)]:
            r=dict(forecast_date=str(forecast),anchor_date=anchor,current_week_ending=str(week),country='DRC',metric=m,
                   quantity=q,horizon='0' if k==0 else f'+{k}',horizon_week_ending=str(week+timedelta(days=7*k)))
            r.update(dict(zip(QC,[f'{x:.3f}' for x in result['quantiles'][f'{q}:{k}']])));rows.append(r)
    validate(rows,frame)
    buf=io.StringIO(newline='');writer=csv.DictWriter(buf,fieldnames=HEADER,lineterminator='\n');writer.writeheader();writer.writerows(rows)
    if args.validate:
        path=Path(args.validate);got=list(csv.DictReader(path.open()));validate(got,frame)
        assert got==rows,'Recomputed cells differ'
        print('PASS: exact reproduction of all 18 rows and 342 fraction cells; joint paths, quadrature, and serialized constraints pass.');return
    outdir=ROOT/'forecasts/future_underreporting';outdir.mkdir(parents=True,exist_ok=True)
    version=1
    while True:
        suffix='' if version==1 else f'_v{version}'
        out=outdir/f'{forecast}_full{suffix}.csv';reason=ROOT/f'reasoning/{forecast}_future-underreporting-full{suffix}.md'
        audit=ROOT/f'reasoning/code/{forecast}_reporting_delay_audit{suffix}.json'
        if not any(p.exists() for p in [out,reason,audit]):break
        version+=1
    out.write_text(buf.getvalue())
    evidence=ROOT/'reasoning/code/2026-11-17_reporting_delay_evidence.md'
    doc=evidence.read_text()+'\n\n**Computed results**\n\n'
    doc+=f'CSV: `{out.relative_to(ROOT)}`. Audit: `{audit.relative_to(ROOT)}`. All numbers below are generated by the code.\n\n'
    doc+='| Metric | Unreported at week end (90% interval) | Late +1 | +2 | +3 | +4 | After +4 (90% interval) |\n|---|---|---|---|---|---|---|\n'
    for m,v in results.items():
        qs=v['quantiles'];a=qs['unreported_this_week:0'];b=qs['still_unreported_fraction:4']
        doc+=f'| {m} | {a[9]:.3f} ({a[0]:.3f}–{a[-1]:.3f}) | '+' | '.join(f'{qs[f"late_report_fraction:{k}"][9]:.3f}' for k in range(1,5))+f' | {b[9]:.3f} ({b[0]:.3f}–{b[-1]:.3f}) |\n'
    doc+='\n| Metric | Still unreported +1 | +2 | +3 | +4 |\n|---|---|---|---|---|\n'
    for m,v in results.items():doc+=f'| {m} | '+' | '.join(f'{v["quantiles"][f"still_unreported_fraction:{k}"][9]:.3f}' for k in range(1,5))+' |\n'
    doc+='\n**Report-date arithmetic (not cohort incidence)**\n\n'
    for m,a in arithmetic.items():doc+=f'{m}: `{json.dumps(a,sort_keys=True)}`.\n\n'
    doc+='**Illustrative counts, conditional on a throughput-scale eventual cohort**\n\n| Metric | Assumed N | Missing at week end | Late +1 | +2 | +3 | +4 | After +4 |\n|---|---|---|---|---|---|---|---|\n'
    for m,v in results.items():
        S=v['center_survival'];N=arithmetic[m]['illustrative_N']
        counts=[N*S[0]]+[N*(S[k-1]-S[k]) for k in range(1,5)]+[N*S[4]]
        doc+=f'| {m} | {N:.2f} | '+' | '.join(f'{x:.1f}' for x in counts)+' |\n'
    doc+='\n**Sensitivity to disruption probability (same random draws)**\n\n| Metric | Probability | Unreported median | After +4 median |\n|---|---|---|---|\n'
    for m,v in results.items():
        for prob,a in v['sensitivity'].items():doc+=f'| {m} | {prob} | {a[0]:.3f} | {a[1]:.3f} |\n'
    doc+='\n**Sensitivity to absolute duration at parameter centers, without disruption**\n\n| Metric | Duration multiplier | Unreported | After +4 |\n|---|---|---|---|\n'
    for m,v in results.items():
        for b,a in v['structural'].items():doc+=f'| {m} | {b} | {a[0]:.3f} | {a[1]:.3f} |\n'
    doc+='\n**Validation**\n\n'
    for m,v in results.items():doc+=f'{m}: `{json.dumps(v["validation"],sort_keys=True)}`.\n\n'
    doc+='All 400,000 joint paths pass bounds, residual monotonicity, and accounting. Independent midpoint integration agrees with the analytic cohort average. All 18 serialized rows pass the exact header, unique row keys, horizon dates, three-decimal fractions, nested intervals, and residual monotonicity at every quantile. Marginal medians satisfy accounting within 0.05; they are not adjusted to add.\n'
    reason.write_text(doc)
    paths=[src,prior_path,evidence,Path(__file__),ROOT/'run-context.json',ROOT/'bundle-metadata.json',ROOT/'reasoning/2026-11-10_future-underreporting-full.md',out,reason]
    obj=dict(frame=frame,parameters=P,arithmetic=arithmetic,results=results,prior_csv=prior,
             hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    audit.write_text(json.dumps(obj,indent=2)+'\n')
    print(json.dumps(dict(csv=str(out),reasoning=str(reason),frame=frame,headline={m:v['quantiles']['unreported_this_week:0'][::9] for m,v in results.items()}),indent=2))

if __name__=='__main__':main()
