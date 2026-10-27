"""Reported confirmed DRC counts only. Run from /work with Python 3 (stdlib).

All distributional judgments are in PARAMS/REASONS; no web count inputs.
Reads the frozen series and runtime contract, simulates coherent paths,
checks exact CSV requirements, and renders the accompanying reasoning.
Reruns use a common next-free version suffix for all three output artifacts.
"""
import csv
import hashlib
import json
import math
import platform
import random
from datetime import date, datetime, timedelta
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'data/processed/DRC_numerical_data_daily.csv'
PARAMS = {
    'history_weeks': 4, 'week_days': 7, 'horizons': 4,
    'latest_level_weight': 0.75, 'short_growth_weight': 0.50,
    'growth_shrinkage': 0.50, 'weekly_growth_damping': 0.80,
    'log_sd_base': {'cases': 0.25, 'deaths': 0.27},
    'log_sd_per_extra_week': 0.08, 'residual_rmse_inflation': 1.15,
    'minimum_calibration_outcomes': 4,
    'persistent_variance_fraction': 0.65,
    'cross_metric_shock_correlation': 0.60,
    'additional_intervention_log_effect': 0.0,
    'additional_mobility_log_effect': 0.0,
    'backtest_first_origin': '2026-08-08',
    'paths': 200000, 'backtest_paths': 20000,
    'seed': 20261027, 'backtest_seed_offset': 1000,
    'rounding': 'floor(x+0.5)', 'quantile_method': 'empirical inverse CDF',
    'enforce_deaths_within_cases': True,
}
REASONS = {
    'history_weeks': 'Four recent complete weekly changes smooth reporting volatility.',
    'week_days': 'Calendar week; required later interval length.',
    'horizons': 'Four Sundays required by the task.',
    'latest_level_weight': 'Retain prior responsive smoothing: 75% newest week, 25% preceding week.',
    'short_growth_weight': 'Equal weighting of one-week and fortnight growth evidence.',
    'growth_shrinkage': 'Halve noisy fitted growth to avoid extrapolating reporting artifacts fully.',
    'weekly_growth_damping': 'Retain prior damping; flatten growth progressively without reversing its sign.',
    'log_sd_base': 'Retain conservative prior reporting-risk floors, slightly wider for deaths; sparse validation cannot justify narrowing them.',
    'log_sd_per_extra_week': 'Uncertainty grows with elapsed lead, including the longer first bridge.',
    'residual_rmse_inflation': 'Small-sample buffer on historical log errors.',
    'minimum_calibration_outcomes': 'Require four observed residuals before replacing judgment floors with residual estimates.',
    'persistent_variance_fraction': 'Shared access/reporting conditions persist across intervals; not identifiable from this short series.',
    'cross_metric_shock_correlation': 'Shared national conditions with distinct case/death reporting; not a fitted causal relationship.',
    'additional_intervention_log_effect': 'Benefits and disruptions may already affect the recent series; no identified incremental national effect size.',
    'additional_mobility_log_effect': 'Available mobility data are stale, partial, and not a current national time series.',
    'backtest_first_origin': 'Recent regime, after the July harmonisation, with four historical weekly increments; Saturdays match the current anchor.',
    'paths': 'Simulation precision for integer quantiles.',
    'backtest_paths': 'Adequate precision for small-sample retrospective interval evaluation.',
    'seed': 'Reproducible date-derived seed; not fitted.',
    'backtest_seed_offset': 'Separate reproducible random streams at historical origins.',
    'rounding': 'Nonnegative integer increments on every path.',
    'quantile_method': 'Order statistic preserves exact anchor shifts at the first horizon.',
    'enforce_deaths_within_cases': 'Cumulative confirmed deaths cannot exceed cumulative confirmed cases on a path.',
}
METRICS = ['cases', 'deaths']
QCOLS = [f'lo{i}' for i in range(90, 0, -10)] + ['median'] + [f'hi{i}' for i in range(10, 100, 10)]
HEADER = ['forecast_date','anchor_date','days_from_anchor','country','metric','type','horizon','horizon_date'] + QCOLS


def read_data(cutoff):
    out = {m: {} for m in METRICS}
    with SOURCE.open() as f:
        for r in csv.DictReader(f):
            day = date.fromisoformat(r['date'])
            if r['nom'] == 'DRC' and day <= cutoff.date():
                for m in METRICS:
                    v = r['national_cumulative_confirmed_' + m]
                    if v:
                        out[m][day] = int(v)
    return out


def fit(data, origin):
    result = {}
    endpoints = [origin-timedelta(days=PARAMS['week_days']*j) for j in range(PARAMS['history_weeks']+1)]
    for m in METRICS:
        values = [data[m][d] for d in endpoints]  # Missing endpoints are never filled with zero.
        w = [values[j]-values[j+1] for j in range(PARAMS['history_weeks'])]
        if min(w) <= 0:
            raise ValueError('This positive-log-rate model requires positive weekly increments.')
        level = (PARAMS['latest_level_weight']*w[0] + (1-PARAMS['latest_level_weight'])*w[1])/PARAMS['week_days']
        gs = math.log(w[0]/w[1])
        gl = 0.5*math.log((w[0]+w[1])/(w[2]+w[3]))
        g = PARAMS['growth_shrinkage']*(PARAMS['short_growth_weight']*gs+(1-PARAMS['short_growth_weight'])*gl)
        result[m] = dict(endpoint_dates=list(map(str,endpoints)), endpoint_values=values,
                         weekly_new=w, level=level, short_growth=gs, long_growth=gl, weekly_log_growth=g)
    return result


def centers(fitted, leads):
    result = {}
    for m in METRICS:
        cumulative_log_growth = 0.0
        daily = []
        for d in range(1, max(leads)+1):
            cumulative_log_growth += fitted[m]['weekly_log_growth']/PARAMS['week_days']*PARAMS['weekly_growth_damping']**((d-1)/PARAMS['week_days'])
            daily.append(fitted[m]['level']*math.exp(cumulative_log_growth + PARAMS['additional_intervention_log_effect'] + PARAMS['additional_mobility_log_effect']))
        starts = [0]+leads[:-1]
        result[m] = [sum(daily[start:end]) for start,end in zip(starts,leads)]
    return result


def uncertainty(records, leads, available_at):
    result, audit = {}, []
    for m in METRICS:
        result[m] = []
        for k, lead in enumerate(leads):
            errors = [r['log_error'] for r in records if r['metric']==m and r['horizon_index']==k and date.fromisoformat(r['target_date'])<=available_at]
            rmse = math.sqrt(mean([e*e for e in errors])) if errors else None
            floor = PARAMS['log_sd_base'][m]+PARAMS['log_sd_per_extra_week']*max(0,(lead-PARAMS['week_days'])/PARAMS['week_days'])
            empirical = PARAMS['residual_rmse_inflation']*rmse if len(errors)>=PARAMS['minimum_calibration_outcomes'] else 0.0
            sd = max(floor, empirical, result[m][-1] if k else 0.0)
            result[m].append(sd)
            audit.append(dict(metric=m,horizon_index=k,n=len(errors),log_rmse=rmse,floor=floor,sd=sd))
    return result,audit


def quantiles(values):
    v = sorted(values)
    return [v[(len(v)*j+19)//20-1] for j in range(1,20)]


def simulate(base, sd, anchors, n, seed):
    rng = random.Random(seed)
    result = {m:{t:[[] for _ in range(PARAMS['horizons'])] for t in ['new','cumulative']} for m in METRICS}
    rho = PARAMS['cross_metric_shock_correlation']
    persist = PARAMS['persistent_variance_fraction']
    sr,si,sp,se = math.sqrt(rho),math.sqrt(1-rho),math.sqrt(persist),math.sqrt(1-persist)
    constraints = 0
    for _ in range(n):
        common = rng.gauss(0,1)
        z = {m:sr*common+si*rng.gauss(0,1) for m in METRICS}
        totals = anchors.copy()
        sums = {m:0 for m in METRICS}
        for k in range(PARAMS['horizons']):
            common_k = rng.gauss(0,1)
            for m in METRICS:
                e = sr*common_k+si*rng.gauss(0,1)
                shock = sd[m][k]*(sp*z[m]+se*e)
                new = math.floor(base[m][k]*math.exp(shock)+0.5)
                if m=='deaths' and PARAMS['enforce_deaths_within_cases']:
                    capacity = totals['cases']-totals['deaths']
                    if new>capacity:
                        new=capacity
                        constraints+=1
                assert new>=0
                totals[m]+=new
                sums[m]+=new
                assert totals[m]==anchors[m]+sums[m]
                result[m]['new'][k].append(new)
                result[m]['cumulative'][k].append(totals[m])
            assert totals['deaths']<=totals['cases']
    qs = {m:{t:[quantiles(v) for v in arrays] for t,arrays in targets.items()} for m,targets in result.items()}
    return qs, constraints


def score(q, y):
    total = 0.5*abs(y-q[9])
    coverage = {}
    for width in range(10,100,10):
        j=width//10
        lo,hi=q[9-j],q[9+j]
        alpha=1-width/100
        interval_score=hi-lo+2/alpha*max(lo-y,0)+2/alpha*max(y-hi,0)
        total+=alpha/2*interval_score
        coverage[str(width)]=int(lo<=y<=hi)
    return {'wis':total/9.5, 'coverage':coverage, 'median_error':q[9]-y}


def backtest(data, anchor, leads):
    records, evaluations, fit_history = [], [], []
    origin=date.fromisoformat(PARAMS['backtest_first_origin'])
    index=0
    while origin<anchor:
        try:
            f=fit(data,origin)
        except (KeyError, ValueError):
            origin+=timedelta(days=PARAMS['week_days'])
            continue
        b=centers(f,leads)
        # Only outcomes available by this historical anchor enter its scale estimate.
        sd,audit=uncertainty(records,leads,origin)
        a={m:data[m][origin] for m in METRICS}
        q,clamps=simulate(b,sd,a,PARAMS['backtest_paths'],PARAMS['seed']+PARAMS['backtest_seed_offset']+index)
        fit_history.append(dict(origin=str(origin),fit=f,centers=b,scale_audit=audit,constraints=clamps))
        for m in METRICS:
            for k,lead in enumerate(leads):
                target=origin+timedelta(days=lead)
                start=origin if k==0 else origin+timedelta(days=leads[k-1])
                if target not in data[m] or start not in data[m] or target>anchor:
                    continue
                y=data[m][target]-data[m][start]
                if y<=0:
                    continue
                records.append(dict(origin=str(origin),target_date=str(target),interval_start=str(start),metric=m,horizon_index=k,observed_new=y,center=b[m][k],log_error=math.log(y/b[m][k])))
                for typ in ['new','cumulative']:
                    observed=y if typ=='new' else data[m][target]
                    evaluations.append(dict(origin=str(origin),target_date=str(target),metric=m,type=typ,horizon_index=k,observed=observed,quantiles=q[m][typ][k],**score(q[m][typ][k],observed)))
        origin+=timedelta(days=PARAMS['week_days'])
        index+=1
    summary=[]
    for m in METRICS:
        for typ in ['new','cumulative']:
            for k in range(PARAMS['horizons']):
                es=[e for e in evaluations if e['metric']==m and e['type']==typ and e['horizon_index']==k]
                summary.append(dict(metric=m,type=typ,horizon_index=k,n=len(es),mean_wis=mean(e['wis'] for e in es),coverage={str(w):mean(e['coverage'][str(w)] for e in es) for w in range(10,100,10)}))
    return records,evaluations,summary,fit_history


def validate(rows, anchors, anchor, forecast_date, targets):
    assert len(rows)==16
    assert list(rows[0])==HEADER
    assert len({(r['metric'],r['type'],r['horizon']) for r in rows})==16
    for r in rows:
        k=int(r['horizon'][1:])-1
        assert r['forecast_date']==str(forecast_date) and r['anchor_date']==str(anchor)
        assert r['country']=='DRC' and r['metric'] in METRICS and r['type'] in ['new','cumulative']
        assert r['horizon_date']==str(targets[k]) and targets[k].weekday()==6 and targets[k]>forecast_date
        assert int(r['days_from_anchor'])==(targets[k]-anchor).days
        q=[int(r[c]) for c in QCOLS]
        assert min(q)>=0 and q==sorted(q)
    for m in METRICS:
        rr={t:sorted([r for r in rows if r['metric']==m and r['type']==t],key=lambda r:r['horizon']) for t in ['new','cumulative']}
        for col in QCOLS:
            values=[int(r[col]) for r in rr['cumulative']]
            assert values==sorted(values) and min(values)>=anchors[m]
            assert values[0]==anchors[m]+int(rr['new'][0][col])
    return 'PASS: header, 16 unique rows, integer/order constraints, Sundays/leads, anchor floors, cumulative monotonicity and exact first-interval quantile shifts; path identities checked during simulation.'


def main():
    runtime=json.loads((ROOT/'run-context.json').read_text())
    issue=datetime.fromisoformat(runtime['issue_time_utc'].replace('Z','+00:00'))
    forecast_date=date.fromisoformat(runtime['forecast_date'])
    assert forecast_date==issue.date()
    data=read_data(issue)
    anchor=max(max(data[m]) for m in METRICS)
    metric_anchor_dates={m:max(d for d in data[m] if d<=anchor) for m in METRICS}
    anchors={m:data[m][metric_anchor_dates[m]] for m in METRICS}
    # This run has simultaneous observations; do not silently treat an older value as current.
    assert all(d==anchor for d in metric_anchor_dates.values())
    first=forecast_date+timedelta(days=1)
    while first.weekday()!=6:
        first+=timedelta(days=1)
    targets=[first+timedelta(days=PARAMS['week_days']*k) for k in range(PARAMS['horizons'])]
    leads=[(d-anchor).days for d in targets]
    f=fit(data,anchor)
    b=centers(f,leads)
    residuals,evaluations,summary,fit_history=backtest(data,anchor,leads)
    sd,scale_audit=uncertainty(residuals,leads,anchor)
    qs,clamps=simulate(b,sd,anchors,PARAMS['paths'],PARAMS['seed'])
    rows=[]
    for m in METRICS:
        for typ in ['new','cumulative']:
            for k,target in enumerate(targets):
                r=dict(forecast_date=str(forecast_date),anchor_date=str(anchor),days_from_anchor=leads[k],country='DRC',metric=m,type=typ,horizon=f'+{k+1}',horizon_date=str(target))
                r.update(zip(QCOLS,qs[m][typ][k]))
                rows.append(r)
    validation=validate(rows,anchors,anchor,forecast_date,targets)
    prior=[]
    for path in sorted((ROOT/'prior_forecasts/numbers').glob('*_full*.csv')):
        for r in csv.DictReader(path.open()):
            target=date.fromisoformat(r['horizon_date'])
            if target>forecast_date:
                continue
            m=r['metric']; entry=dict(file=str(path.relative_to(ROOT)),metric=m,type=r['type'],target_date=str(target),prior_median=int(r['median']))
            if target in data[m]:
                if r['type']=='new':
                    start=date.fromisoformat(r['anchor_date']) if r['horizon']=='+1' else target-timedelta(days=PARAMS['week_days'])
                    if start not in data[m]:
                        continue
                    observed=data[m][target]-data[m][start]
                else:
                    observed=data[m][target]
                entry.update(status='observed',observed=observed,**score([int(r[c]) for c in QCOLS],observed))
            else:
                entry.update(status='endpoint unavailable; not scored',latest_observed_date=str(anchor),latest_cumulative=anchors[m])
                if r['type']=='new' and r['horizon']=='+1':
                    entry['observed_partial_increase']=anchors[m]-data[m][date.fromisoformat(r['anchor_date'])]
            prior.append(entry)
    stems=[ROOT/f'forecasts/numbers/{forecast_date}_full',ROOT/f'reasoning/{forecast_date}_numbers-forecast-full',ROOT/f'reasoning/{forecast_date}_numbers-diagnostics']
    ext=['.csv','.md','.json']; version=1
    while True:
        suffix='' if version==1 else f'_v{version}'
        paths=[Path(str(s)+suffix+e) for s,e in zip(stems,ext)]
        if not any(p.exists() for p in paths):break
        version+=1
    provenance_paths=[SOURCE,ROOT/'run-context.json',ROOT/'bundle-metadata.json',Path(__file__),ROOT/'reasoning/code/numbers_2026-10-27_context.md']
    provenance_paths+=list((ROOT/'data').glob('*-summaries/*summary.json'))+list((ROOT/'data/web_research').glob('*summary.json'))
    provenance_paths += [ROOT/'reasoning/2026-10-20_numbers-forecast-full.md',ROOT/'prior_forecasts/numbers/2026-10-20_full.csv']
    hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in provenance_paths}
    diagnostics=dict(runtime=runtime,python=platform.python_version(),parameters=PARAMS,parameter_reasons=REASONS,source_hashes=hashes,anchor_date=str(anchor),anchors=anchors,metric_anchor_dates={m:str(d) for m,d in metric_anchor_dates.items()},horizon_dates=list(map(str,targets)),days_from_anchor=leads,fit=f,centers=b,scales=sd,scale_audit=scale_audit,backtest_residuals=residuals,backtest_evaluations=evaluations,backtest_summary=summary,backtest_fits=fit_history,prior_comparison=prior,constraint_activations=clamps,validation=validation,rows=rows,output_paths=list(map(lambda p:str(p.relative_to(ROOT)),paths)))
    with paths[0].open('x',newline='') as output:
        writer=csv.DictWriter(output,fieldnames=HEADER);writer.writeheader();writer.writerows(rows)
    paths[2].write_text(json.dumps(diagnostics,indent=2)+'\n')
    render_reasoning(paths[1],diagnostics)
    print(json.dumps({'outputs':diagnostics['output_paths'],'anchors':anchors,'fit':f,'centers':b,'scale_audit':scale_audit,'validation':validation,'constraint_activations':clamps,'summary_rows':[{k:r[k] for k in ['metric','type','horizon_date','median','lo90','hi90']} for r in rows]},indent=2))


def render_reasoning(path,d):
    """The static context file contains only reviewed population-health evidence."""
    lines=[f"DRC reported confirmed count forecast — {d['runtime']['forecast_date']}", '',
           f"CSV: `{d['output_paths'][0]}`. Information cutoff: **{d['runtime']['issue_time_utc']}**. "
           f"Anchor: **{d['anchor_date']}: {d['anchors']['cases']:,} confirmed cases and {d['anchors']['deaths']:,} confirmed deaths**. "
           'Both metrics are reported at the anchor. Only the two specified national confirmed-count columns in `data/processed/DRC_numerical_data_daily.csv` enter the numerical model.', '',
           'This forecasts population-level reported counts only, with no estimate of under-ascertainment, spillover, or curve-shape change. The issue date comes from `run-context.json`, matching the pipeline contract. The frozen bundle is available at the shared issue time. All selected publications precede that time.', '',
           'The first new interval is 25 October–1 November inclusive (8 days). Subsequent intervals are 2–8, 9–15, and 16–22 November (7 days each). Leads from the anchor are 8, 15, 22 and 29 days. Missing days before issuance are forecast as part of the first bridge, never treated as zeros.', '',
           (ROOT/'reasoning/code/numbers_2026-10-27_context.md').read_text(), '',
           'Recent reported-count dynamics', '',
           '| Interval endpoints (start excluded) | Cases | Deaths |','|---|---:|---:|']
    f=d['fit']
    for j in range(4):
        case=f['cases'];death=f['deaths']
        lines.append(f"| {case['endpoint_dates'][j+1]} to {case['endpoint_dates'][j]} | {case['endpoint_values'][j]} − {case['endpoint_values'][j+1]} = {case['weekly_new'][j]} | {death['endpoint_values'][j]} − {death['endpoint_values'][j+1]} = {death['weekly_new'][j]} |")
    lines+=['']
    for m in METRICS:
        w=f[m]['weekly_new']
        lines.append(f"{m.title()}: newest week versus preceding week = {w[0]}/{w[1]}−1 = {100*(w[0]/w[1]-1):.2f}%; latest fortnight versus preceding fortnight = ({w[0]}+{w[1]})/({w[2]}+{w[3]})−1 = {100*((w[0]+w[1])/(w[2]+w[3])-1):.2f}%. Smoothed daily level = (0.75×{w[0]}+0.25×{w[1]})/7 = {f[m]['level']:.6f}.")
    lines+=['',f"The cumulative reported death/case ratio is {d['anchors']['deaths']}/{d['anchors']['cases']} = {d['anchors']['deaths']/d['anchors']['cases']:.2%}; the latest weekly increment ratio is {f['deaths']['weekly_new'][0]}/{f['cases']['weekly_new'][0]} = {f['deaths']['weekly_new'][0]/f['cases']['weekly_new'][0]:.2%}. Neither is an eventual fatality-risk estimate. Deaths have their own level and growth fit; no fixed case-to-death conversion or invented reporting lag is imposed. Both fitted trends are positive, especially deaths; damped extrapolation imposes no turning point.", '',
    'The 7–8 October confirmed-count fields are missing. Weekly endpoint differencing covers the gap: 6–9 October totals increased by 8,914−8,728=186 cases and 4,315−4,205=110 deaths over three days. These are neither one-day increments nor zero reports on missing days. The much larger 22 July changes (2,905−2,536=369 cases; 1,269−1,033=236 deaths) are identified as harmonisation in context-summary record 17. Four-week smoothing and post-July calibration reduce sensitivity to that artifact. The target is future reported totals, so there is no onset-curve right-truncation correction; delayed reports, reconciliation, surveillance expansion and interruptions contribute to forecast uncertainty.', '',
    'Prior forecast comparison', '',
    'The mounted 20 October forecast has one calendar-matured horizon, 25 October, but its endpoint is absent from the reference series. It therefore receives no endpoint error, interval-coverage score or WIS. By 24 October, six of its seven days have been observed: cases increased 9,964−9,552=412 and deaths 4,841−4,602=239. Its seven-day medians were 486 and 224, with central 90% intervals 323–735 and 144–349. Under nonnegative increments, deaths already exceed that median by at least 15; cases would need 74 more reported cases to reach their median. These partial observations cannot be scored as seven-day outcomes.', '',
    'Reconstructing the prior documented deterministic center over six days gives approximately 416 cases and 192 deaths; this is an interim trajectory check, not a published six-day forecast. The new fit responds to the death acceleration by increasing its daily level from 32.000 to '+f"{f['deaths']['level']:.3f}"+' and its fitted weekly log growth from −0.002292 to '+f"{f['deaths']['weekly_log_growth']:.6f}"+'. Case level rises from 68.607 to '+f"{f['cases']['level']:.3f}"+'. No additional bias multiplier is fitted to a partially observed horizon. The prior uncertainty floors and dependence judgments are retained; all numerical output is regenerated from the new fit. The first bridge is now eight days, so its totals are not directly comparable with a seven-day prior interval.', '',
    'Method, assumptions and reproducibility', '',
    'Run `python reasoning/code/forecast_2026-10-27_numbers_full.py` from the repository root. Python standard library only; no installation or web access is needed. It generates the CSV, this narrative and detailed diagnostics, selecting the next free common `_vN` suffix on reruns. The reviewed evidence prose is in `reasoning/code/numbers_2026-10-27_context.md`; it contains no forecast numbers. All output quantiles are computed from simulated paths. Diagnostics: `'+d['output_paths'][2]+'`.', '',
    'For newest-to-oldest complete weekly increments W0,…,W3, the deterministic centers are:', '',
    '```text\nL = (0.75*W0 + 0.25*W1)/7\ng_short = log(W0/W1)\ng_long = 0.5*log((W0+W1)/(W2+W3))\ng = 0.50*(0.50*g_short + 0.50*g_long)\nH(d) = sum[u=1..d] (g/7)*0.80**((u-1)/7)\nr(d) = L*exp(H(d) + additional_intervention_log_effect\n                    + additional_mobility_log_effect)\nB[k] = sum of r(d) in interval k\n```', '',
    'L is the smoothed recent daily reporting level placed at the anchor, without an additional midpoint correction. The fitted method uses damping on log growth and is not an implementation of Holt’s state-space model.', '',
    '| Metric | g_short | g_long | g/week | B1 | B2 | B3 | B4 |','|---|---:|---:|---:|---:|---:|---:|---:|']
    for m in METRICS:
        lines.append('| '+m+' | '+' | '.join(f'{x:.6f}' for x in [f[m]['short_growth'],f[m]['long_growth'],f[m]['weekly_log_growth']]+d['centers'][m])+' |')
    lines+=['','Every judgment parameter is named in the generator:', '', '| Parameter | Value | Basis |','|---|---|---|']
    for key,value in PARAMS.items():lines.append(f'| {key} | {value} | {REASONS[key]} |')
    lines+=['', 'Calibration and dependence', '',
    'Historical anchors are Saturdays from 8 August through 17 October, using the preceding four complete weekly changes and the same 8/7/7/7-day interval structure as this forecast. Only observed endpoints through 24 October are scored. At each historical anchor the uncertainty estimate uses only earlier-origin outcomes whose target date was already at or before that anchor; it cannot use later realized errors. All historical data come from today’s frozen series, however, so this is a final-vintage retrospective evaluation, not reconstruction of historical publication availability.', '',
    'For metric m and interval k, log error is log(observed_new/B[k]). Scale is the maximum of (a) base + 0.08×max(0,(days_from_anchor−7)/7), (b) 1.15×log-RMSE if at least four earlier observed residuals exist, and (c) the preceding interval’s scale. Final scales use all eligible retrospective residuals available by the current anchor. The bridge is one day longer than a week, adding 0.08/7 to its log-SD floor. No retrospective downward revisions are simulated.', '',
    '| Metric | Horizon | Outcomes | Log-RMSE | Floor | Final log-SD |','|---|---:|---:|---:|---:|---:|']
    for a in d['scale_audit']:lines.append(f"| {a['metric']} | +{a['horizon_index']+1} | {a['n']} | {a['log_rmse']:.4f} | {a['floor']:.4f} | {a['sd']:.4f} |")
    lines+=['', 'Retrospective new-count coverage and WIS (all nine central intervals, both types, individual errors and quantiles are in the diagnostics):', '',
    '| Metric | Horizon | N | 50% coverage | 90% coverage | Mean WIS |','|---|---:|---:|---:|---:|---:|']
    for s in d['backtest_summary']:
        if s['type']=='new':lines.append(f"| {s['metric']} | +{s['horizon_index']+1} | {s['n']} | {s['coverage']['50']:.1%} | {s['coverage']['90']:.1%} | {s['mean_wis']:.3f} |")
    lines+=['','WIS is [0.5×absolute median error + Σ(alpha/2)×interval score]/9.5 for the nine central intervals, alpha=1−width. Interval score=(upper−lower)+(2/alpha)×max(lower−observed,0)+(2/alpha)×max(observed−upper,0). Overlapping, small, final-vintage samples cannot establish exact calibration. These are calibration-informed nominal central intervals; conservative judgment floors are retained because the newest access and reporting disruptions may not be represented in the historical sample.', '',
    'Each path draws independent standard normal U, V_m, A_k and D_mk, then:', '',
    '```text\nZ_m = sqrt(0.60)*U + sqrt(0.40)*V_m\nE_mk = sqrt(0.60)*A_k + sqrt(0.40)*D_mk\nshock_mk = s_mk*(sqrt(0.65)*Z_m + sqrt(0.35)*E_mk)\nnew_mk = floor(B_mk*exp(shock_mk)+0.5)\ncumulative_mk = anchor_m + sum[j<=k] new_mj\n```', '',
    'Within-metric log shocks have cross-horizon correlation 0.65; cases/deaths within an interval have correlation 0.60; different metrics in different intervals have correlation 0.39. These are explicit dependence judgments. Death increments are capped only if needed to keep cumulative deaths within cumulative cases. This constraint activated '+str(d['constraint_activations'])+' times in '+str(PARAMS['paths'])+' paths.', '',
    'CSV quantiles are empirical inverse CDFs: sorted_values[ceil(n×p)−1] for p=0.05,0.10,…,0.95. loX and hiX correspond to p=(50−X/2)/100 and p=(50+X/2)/100. Quantiles of cumulative paths are computed directly. They do not generally add across intervals; at +1 the fixed anchor guarantees exact matching quantile shifts. Later cumulative medians can differ from the anchor plus the sum of marginal new-count medians.', '',
    'The first interval contains eight days while later intervals contain seven. Relative uncertainty increases with elapsed lead, and persistent shocks make cumulative uncertainty grow as totals accumulate. This represents uncertainty in reported counts; it does not inflate counts into estimated infections.', '',
    '| Metric | Type | Sunday | Median | lo90 | hi90 |','|---|---|---|---:|---:|---:|']
    for r in d['rows']:lines.append('| '+' | '.join(str(r[k]) for k in ['metric','type','horizon_date','median','lo90','hi90'])+' |')
    lines+=['','Validation and limitations','',d['validation'],'',
    'Independent verification: `python reasoning/code/validate_2026-10-27_numbers_full.py '+d['output_paths'][0]+'`. Every one of the 304 reported numeric quantiles is linked to its simulated marginal distribution through the generator and deterministic seed; diagnostics repeat all rows, fitted inputs, scales, retrospective errors and source hashes. No forecast quantiles are typed into code.', '',
    'The available data are too thin to identify a causal national intervention coefficient, current mobility effect, reporting-delay distribution, sudden national backlog-release scenario probability, or precise tail calibration. No separate such coefficient is fitted. Continued improvements could lower reporting or mortality, while disruptions could either lower immediate reporting or increase later reported totals. The broad distribution permits both without inventing a supported direction. It conditions on the fixed confirmed-count anchor and nonnegative future increments.', '',
    f"Reference CSV SHA-256: `{d['source_hashes']['data/processed/DRC_numerical_data_daily.csv']}`. Generator SHA-256: `{d['source_hashes']['reasoning/code/forecast_2026-10-27_numbers_full.py']}`. Python {d['python']}; complete hashes and parameters are in the diagnostics."]
    path.write_text('\n'.join(lines)+'\n')


if __name__=='__main__':
    main()
