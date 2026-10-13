"""Reproducible population-level reported-count forecast; run from /work.

PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=tmp/python_deps python reasoning/code/numbers_forecast_2026_10_13.py
All model judgments are in P and documented by the report renderer.
"""
import csv
import hashlib
import json
import math
import platform
from datetime import date, timedelta
from pathlib import Path
import numpy as np

SOURCE = Path('data/processed/DRC_numerical_data_daily.csv')
CODE = Path(__file__)
METRICS = ['cases', 'deaths']
QC = [f'lo{x}' for x in range(90, 0, -10)] + ['median'] + [f'hi{x}' for x in range(10, 100, 10)]
HEADER = ['forecast_date','anchor_date','days_from_anchor','country','metric','type','horizon','horizon_date'] + QC
PROBS = np.arange(1, 20) / 20
P = {
    'fit_weeks': 4,
    'fit_weights_oldest_first': [1, 2, 3, 4],
    'latest_week_log_level_weight': 0.75,
    'trend_shrinkage': 0.35,
    'weekly_trend_retention': 0.80,
    'extra_intervention_log_effect_per_week': 0.0,
    'log_level_sd': 0.12,
    'weekly_log_slope_sd': 0.10,
    'log_process_sd_per_sqrt_week': 0.12,
    'cross_metric_latent_correlation': 0.65,
    'daily_gamma_shape': 12.0,
    'uncertainty_scale_candidates': [0.5, 0.75, 1.0, 1.25, 1.5, 1.75, 2.0, 2.5],
    'inherited_uncertainty_scale_floor': 1.0,
    'minimum_calibration_90_coverage_each_type': 0.90,
    'minimum_recent_90_coverage_each_type': 0.90,
    'calibration_first_origin': '2026-08-01',
    'recent_calibration_origins': ['2026-09-19', '2026-09-26'],
    'calibration_last_origin': '2026-09-26',
    'calibration_recency_half_life_weeks': 6.0,
    'calibration_paths': 12000,
    'final_paths': 250000,
    'calibration_seed': 1013000,
    'final_seed': 20261013,
    'weekly_interval_days': 7,
    'horizon_count': 4,
    'quantile_method': 'inverted_cdf',
    'missing_endpoint_policy': 'skip; no zero filling or interpolation',
    'negative_revision_policy': 'reject negative fitted or evaluation increments',
    'cumulative_death_constraint': 'cap daily deaths at cumulative cases minus previous deaths',
}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def load_data():
    context = json.loads(Path('run-context.json').read_text())
    assert context['forecast_date'] == '2026-10-13'
    assert context['issue_time_utc'] == '2026-10-13T00:38:29Z'
    cutoff = date.fromisoformat(context['issue_time_utc'][:10])
    series = {}
    for r in csv.DictReader(SOURCE.open()):
        d = date.fromisoformat(r['date'])
        if d <= cutoff and r['nom'] == 'DRC':
            series[d] = [int(r['national_cumulative_confirmed_'+m]) if r['national_cumulative_confirmed_'+m] else None for m in METRICS]
    anchor_date = max(d for d,v in series.items() if any(x is not None for x in v))
    metric_dates = [max(d for d,v in series.items() if d <= anchor_date and v[m] is not None) for m in range(2)]
    anchor = np.array([series[metric_dates[m]][m] for m in range(2)])
    return context, series, anchor_date, metric_dates, anchor


def sundays(forecast_date):
    offset = (6 - forecast_date.weekday()) % 7 or 7
    return [forecast_date + timedelta(days=offset + 7*h) for h in range(P['horizon_count'])]


def fit(series, origin):
    endpoints = [origin - timedelta(days=7*i) for i in range(P['fit_weeks'], -1, -1)]
    if any(d not in series or any(v is None for v in series[d]) for d in endpoints):
        raise ValueError('missing weekly endpoint')
    values = np.array([series[d] for d in endpoints])
    weekly = np.diff(values, axis=0)
    if np.any(weekly <= 0):
        raise ValueError('nonpositive fit increment; log model not applicable')
    x = np.arange(1-P['fit_weeks'], 1)
    w = np.array(P['fit_weights_oldest_first'])
    xb = np.average(x, weights=w)
    y = np.log(weekly)
    yb = np.average(y, axis=0, weights=w)
    b = np.sum(w[:,None]*(x[:,None]-xb)*(y-yb), axis=0)/np.sum(w*(x-xb)**2)
    a = yb-b*xb
    mix = P['latest_week_log_level_weight']
    A = (1-mix)*a + mix*np.log(weekly[-1])
    g = P['trend_shrinkage']*b + P['extra_intervention_log_effect_per_week']
    return {'endpoints':[str(d) for d in endpoints], 'values':values.tolist(), 'weekly':weekly.tolist(),
            'a':a.tolist(), 'b':b.tolist(), 'A':A.tolist(), 'g':g.tolist()}


def time_basis(d):
    t = 0.5 + (d-0.5)/P['weekly_interval_days']
    lam = -math.log(P['weekly_trend_retention'])
    return -math.expm1(-lam*t)/lam


def simulate(fitted, anchor, ends, scale, n, seed):
    rng = np.random.default_rng(seed)
    rho = P['cross_metric_latent_correlation']
    def shock():
        z = rng.standard_normal((n, 2))
        z[:,1] = rho*z[:,0] + math.sqrt(1-rho*rho)*z[:,1]
        return z
    level, slope = shock(), shock()
    process = np.zeros((n,2))
    cum = np.tile(anchor, (n,1)).astype(np.int64)
    start = cum.copy()
    increments = np.empty((n,2,len(ends)),dtype=np.int64)
    totals = np.empty_like(increments)
    deterministic = np.zeros((2,len(ends)))
    A,g = np.array(fitted['A']), np.array(fitted['g'])
    shape = P['daily_gamma_shape']/scale**2
    cap_count = 0
    h = 0
    for d in range(1, ends[-1]+1):
        H = time_basis(d)
        base = A - math.log(7) + g*H
        deterministic[:,h] += np.exp(base)
        process += scale*P['log_process_sd_per_sqrt_week']/math.sqrt(7)*shock()
        rate = np.exp(base + scale*P['log_level_sd']*level + scale*P['weekly_log_slope_sd']*H*slope + process)
        draw = rng.poisson(rng.gamma(shape, rate/shape))
        maximum_deaths = cum[:,0] + draw[:,0] - cum[:,1]
        cap_count += int(np.sum(draw[:,1] > maximum_deaths))
        draw[:,1] = np.minimum(draw[:,1],maximum_deaths)
        assert np.all(draw >= 0)
        cum += draw
        if d == ends[h]:
            increments[:,:,h] = cum-start
            totals[:,:,h] = cum
            start = cum.copy()
            h += 1
    assert np.array_equal(totals, anchor[None,:,None] + np.cumsum(increments,axis=2))
    assert np.all(totals[:,1,:] <= totals[:,0,:])
    return increments, totals, {'capped_path_days':cap_count,'path_days':n*ends[-1],
        'deterministic_interval_totals':deterministic.tolist(),
        'new_horizon_correlations':{m:np.corrcoef(increments[:,i,:],rowvar=False).tolist() for i,m in enumerate(METRICS)}}


def quantiles(paths):
    return np.moveaxis(np.quantile(paths,PROBS,axis=0,method=P['quantile_method']),0,-1).astype(int)


def wis(q,y):
    result = 0.5*abs(y-q[9])
    for j in range(9):
        alpha = (j+1)/10
        lo,hi = q[j],q[18-j]
        result += alpha/2*(hi-lo) + max(lo-y,0) + max(y-hi,0)
    return float(result/9.5)


def calibration(series, ends):
    origins=[]; skipped=[]
    d=date.fromisoformat(P['calibration_first_origin'])
    while d<=date.fromisoformat(P['calibration_last_origin']):
        try:
            f=fit(series,d)
            origins.append((d,f))
        except ValueError as e:
            skipped.append({'origin':str(d),'reason':str(e)})
        d+=timedelta(days=7)
    outputs=[]; all_records={}
    for scale in P['uncertainty_scale_candidates']:
        records=[]
        for oi,(origin,f) in enumerate(origins):
            anchor=np.array(series[origin])
            paths,cums,_=simulate(f,anchor,ends,scale,P['calibration_paths'],P['calibration_seed']+oi)
            qs={'new':quantiles(paths),'cumulative':quantiles(cums)}
            for h,days in enumerate(ends):
                target=origin+timedelta(days=days)
                previous=origin if h==0 else origin+timedelta(days=ends[h-1])
                for mi,m in enumerate(METRICS):
                    for typ in ['new','cumulative']:
                        if target not in series or series[target][mi] is None:continue
                        if typ=='new' and (previous not in series or series[previous][mi] is None):continue
                        y=series[target][mi]-(series[previous][mi] if typ=='new' else 0)
                        assert y>=0
                        q=qs[typ][mi,h]
                        records.append({'origin':str(origin),'target':str(target),'metric':m,'type':typ,'horizon':h+1,
                            'recent':str(origin) in P['recent_calibration_origins'], 'observed':int(y),'quantiles':q.tolist(),
                            'wis':wis(q,y),'normalized_wis':wis(q,y)/f['weekly'][-1][mi],
                            'weight':2**(-((date.fromisoformat(P['calibration_last_origin'])-origin).days/7)/P['calibration_recency_half_life_weeks'])})
        # Equal weight to metric/horizon cells; recency weights operate within cells.
        cells=[]
        for m in METRICS:
            for h in range(1,5):
                rs=[r for r in records if r['metric']==m and r['horizon']==h and r['type']=='new']
                if rs:cells.append(sum(r['weight']*r['normalized_wis'] for r in rs)/sum(r['weight'] for r in rs))
        coverage={}
        for subset in ['all','recent']:
            for typ in ['new','cumulative']:
                rs=[r for r in records if r['type']==typ and (subset=='all' or r['recent'])]
                assert rs
                coverage[subset+'_'+typ]={'n':len(rs),'levels':{str(width):float(np.mean([r['quantiles'][9-width//10]<=r['observed']<=r['quantiles'][9+width//10] for r in rs])) for width in range(10,100,10)}}
        eligible=scale>=P['inherited_uncertainty_scale_floor'] and all(coverage['all_'+t]['levels']['90']>=P['minimum_calibration_90_coverage_each_type'] and coverage['recent_'+t]['levels']['90']>=P['minimum_recent_90_coverage_each_type'] for t in ['new','cumulative'])
        outputs.append({'scale':scale,'objective':float(np.mean(cells)),'coverage':coverage,'eligible':eligible})
        all_records[str(scale)]=records
    acceptable=[x for x in outputs if x['eligible']]
    if not acceptable:raise RuntimeError('No scale meets coverage guards')
    selected=min(acceptable,key=lambda x:x['objective'])
    return {'origins':[str(d) for d,_ in origins],'skipped_origins':skipped,'candidates':outputs,
            'selected_scale':selected['scale'],'selected_records':all_records[str(selected['scale'])]}


def rows_from_paths(context,ad,anchor,targets,paths,cums):
    rows=[]
    for mi,m in enumerate(METRICS):
        for typ,arr in [('new',paths),('cumulative',cums)]:
            q=quantiles(arr)
            for h,target in enumerate(targets):
                row=dict(zip(HEADER[:8],[context['forecast_date'],str(ad),(target-ad).days,'DRC',m,typ,f'+{h+1}',str(target)]))
                row.update(dict(zip(QC,map(int,q[mi,h])))); rows.append(row)
    return rows


def validate_rows(rows,context,ad,anchor,targets):
    assert len(rows)==16
    assert len({(r['metric'],r['type'],r['horizon']) for r in rows})==16
    lookup={(r['metric'],r['type'],r['horizon']):r for r in rows}
    for r in rows:
        assert list(r)==HEADER
        vals=[int(r[k]) for k in QC]
        assert vals==sorted(vals) and min(vals)>=0
        assert all(str(int(r[k]))==str(r[k]) for k in QC)
        h=int(r['horizon'][1:])-1
        assert r['forecast_date']==context['forecast_date'] and r['anchor_date']==str(ad)
        assert r['country']=='DRC' and r['horizon_date']==str(targets[h])
        assert targets[h].weekday()==6 and targets[h]>date.fromisoformat(context['forecast_date'])
        assert int(r['days_from_anchor'])==(targets[h]-ad).days
        if h:assert (targets[h]-targets[h-1]).days==7
        if r['type']=='cumulative':
            a=int(anchor[METRICS.index(r['metric'])]);assert min(vals)>=a
            if h==0:
                new=lookup[(r['metric'],'new','+1')]
                assert all(int(r[k])==a+int(new[k]) for k in QC)
            else:
                prev=lookup[(r['metric'],'cumulative',f'+{h}')]
                assert all(int(r[k])>=int(prev[k]) for k in QC)


def prior_comparison(series,ad):
    out=[]
    for path in sorted(Path('prior_forecasts/numbers').glob('*.csv')):
        for r in csv.DictReader(path.open()):
            if r['type']!='new':continue
            target=date.fromisoformat(r['horizon_date'])
            if target>=date.fromisoformat('2026-10-13'):continue
            mi=METRICS.index(r['metric']); pa=date.fromisoformat(r['anchor_date'])
            latest=min(ad,target)
            out.append({'file':str(path),'metric':r['metric'],'target':str(target),'anchor_date':str(pa),
                'fully_observed': target in series and series[target][mi] is not None,
                'observed_through':str(latest),'observed_increment':series[latest][mi]-series[pa][mi],
                'partial_days':(latest-pa).days,'total_days':int(r['days_from_anchor']),
                'prior_median':int(r['median']), 'partial_constant_rate_reference':int(r['median'])*(latest-pa).days/int(r['days_from_anchor'])})
    return out


def main():
    context,series,ad,metric_dates,anchor=load_data()
    targets=sundays(date.fromisoformat(context['forecast_date']))
    ends=[(t-ad).days for t in targets]
    f=fit(series,ad)
    cal=calibration(series,ends)
    paths,cums,sim=simulate(f,anchor,ends,cal['selected_scale'],P['final_paths'],P['final_seed'])
    rows=rows_from_paths(context,ad,anchor,targets,paths,cums)
    validate_rows(rows,context,ad,anchor,targets)
    fd=context['forecast_date']; version=1
    while True:
        suffix='' if version==1 else f'_v{version}'
        csv_path=Path(f'forecasts/numbers/{fd}_full{suffix}.csv')
        report_path=Path(f'reasoning/{fd}_numbers-forecast-full{suffix}.md')
        diag_path=Path(f'reasoning/code/{fd}_numbers-diagnostics{suffix}.json')
        if not any(p.exists() for p in [csv_path,report_path,diag_path]):break
        version+=1
    with csv_path.open('x',newline='') as handle:
        writer=csv.DictWriter(handle,fieldnames=HEADER);writer.writeheader();writer.writerows(rows)
    provenance_paths=[SOURCE,CODE,Path('run-context.json'),Path('bundle-metadata.json'),Path('data/processed/DRC_numerical_data_daily_metadata.json')]
    provenance_paths += sorted(Path('data').glob('*-summaries/*_summary.json'))
    provenance_paths += sorted(Path('prior_forecasts/numbers').glob('*.csv'))
    provenance_paths += [Path('reasoning/2026-10-06_numbers-forecast-full_v2.md')]
    diagnostics={'context':context,'anchor_date':str(ad),'metric_anchor_dates':list(map(str,metric_dates)),
        'anchor':anchor.tolist(),'horizon_dates':list(map(str,targets)),'days_from_anchor':ends,
        'parameters':P,'fit':f,'calibration':cal,'simulation':sim,'prior_comparison':prior_comparison(series,ad),
        'rows':rows,'csv_path':str(csv_path),'report_path':str(report_path),'diagnostics_path':str(diag_path),
        'code_path':str(CODE),'hashes':{str(p):sha(p) for p in provenance_paths},'csv_sha256':sha(csv_path),
        'environment':{'python':platform.python_version(),'numpy':np.__version__}}
    diag_path.write_text(json.dumps(diagnostics,indent=2)+'\n')
    from write_numbers_report_2026_10_13 import write_report
    write_report(diagnostics)
    print(json.dumps({'csv':str(csv_path),'report':str(report_path),'diagnostics':str(diag_path),
        'anchor':anchor.tolist(),'anchor_date':str(ad),'selected_scale':cal['selected_scale'],'validated_rows':len(rows)},indent=2))


if __name__=='__main__':main()
