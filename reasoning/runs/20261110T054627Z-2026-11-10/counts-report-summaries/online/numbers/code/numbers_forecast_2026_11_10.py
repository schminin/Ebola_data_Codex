"""Reported confirmed-count forecast. Run from /work with NumPy on PYTHONPATH.

All forecast values are simulated; P contains all numerical modeling judgments.
No web outbreak counts or biological parameters enter this model.
"""
from pathlib import Path
from datetime import date, timedelta
import csv, json, hashlib, platform
import numpy as np

P = dict(
    forecast_date='2026-11-10', issue_time='2026-11-10T06:09:12Z',
    seed=20261110, n_paths=250000, calibration_paths=20000,
    validation_paths=40000, fit_weeks=4, fit_weights=[1,2,3,4],
    latest_week_log_level_weight=0.75, slope_retention=0.30,
    weekly_trend_damping=0.80, level_log_sd=0.13,
    slope_log_sd_per_week=0.10, process_log_sd_per_sqrt_week=0.12,
    daily_gamma_shape=12.0, cross_metric_correlation=0.65,
    extra_intervention_log_effect_per_week=0.0,
    scale_candidates=[0.75,1.0,1.25,1.5,2.0],
    context_uncertainty_multiplier=1.15,
    calibration_origins=['2026-08-01','2026-08-08','2026-08-15','2026-08-22'],
    validation_origins=['2026-09-26','2026-10-03','2026-10-10','2026-10-17','2026-10-24'],
    quantile_method='inverted_cdf', death_cumulative_cap=True,
    missing_endpoint_policy='reject_fit_or_omit_target_without_imputation',
    nonpositive_training_increment_policy='reject_fit',
    historical_vintage_assumption='current_frozen_series_pseudo_realtime',
)
METRICS=['cases','deaths']
COLS=['national_cumulative_confirmed_'+m for m in METRICS]
QCOLS=[f'lo{x}' for x in range(90,0,-10)]+['median']+[f'hi{x}' for x in range(10,100,10)]
PROBS=np.arange(1,20)/20
HEADER=['forecast_date','anchor_date','days_from_anchor','country','metric','type','horizon','horizon_date']+QCOLS
DATA=Path('data/processed/DRC_numerical_data_daily.csv')
SERIES={date.fromisoformat(r['date']):[int(r[c]) if r[c] else None for c in COLS]
        for r in csv.DictReader(DATA.open()) if r['date']<=P['issue_time'][:10]}
ANCHOR=max(d for d,v in SERIES.items() if any(x is not None for x in v))
ANCHOR_VALUES=np.array([next(SERIES[d][m] for d in sorted(SERIES,reverse=True)
                           if d<=ANCHOR and SERIES[d][m] is not None) for m in range(2)])
FD=date.fromisoformat(P['forecast_date'])
SUNDAYS=[FD+timedelta(days=d) for d in range(1,29) if (FD+timedelta(days=d)).weekday()==6]
DAYS=[(d-ANCHOR).days for d in SUNDAYS]

def fit(origin):
    ends=[origin-timedelta(days=7*i) for i in range(P['fit_weeks'],-1,-1)]
    if any(d not in SERIES or None in SERIES[d] for d in ends):
        raise ValueError('missing fit endpoint')
    totals=np.array([SERIES[d] for d in ends])
    weeks=np.diff(totals,axis=0)
    if np.any(weeks<=0): raise ValueError('nonpositive weekly increment')
    x=np.arange(1-P['fit_weeks'],1)
    X=np.stack([np.ones(len(x)),x],axis=1)
    weights=np.sqrt(P['fit_weights'])
    a,b=np.linalg.lstsq(X*weights[:,None],np.log(weeks)*weights[:,None],rcond=None)[0]
    w=P['latest_week_log_level_weight']
    A=(1-w)*a+w*np.log(weeks[-1])
    g=P['slope_retention']*b
    return dict(origin=origin.isoformat(), endpoints=[d.isoformat() for d in ends],
                totals=totals.tolist(),weeks=weeks.tolist(),a=a.tolist(),b=b.tolist(),
                A=A.tolist(),g=g.tolist(),weekly_level=np.exp(A).tolist())

def simulate(f,scale,n,seed):
    rng=np.random.default_rng(seed)
    rho=P['cross_metric_correlation']
    def z():
        out=rng.normal(size=(n,2))
        out[:,1]=rho*out[:,0]+np.sqrt(1-rho*rho)*out[:,1]
        return out
    level=scale*P['level_log_sd']*z()
    slope=scale*P['slope_log_sd_per_week']*z()
    walk=np.zeros((n,2))
    new=np.zeros((n,2,4),dtype=np.int64)
    cumulative=np.tile(np.array(f['totals'][-1]),(n,1))
    decay=-np.log(P['weekly_trend_damping'])
    shape=P['daily_gamma_shape']/scale**2
    capped=0
    h=0
    for day in range(1,DAYS[-1]+1):
        t=(day-0.5)/7
        H=-np.expm1(-decay*t)/decay
        walk+=scale*P['process_log_sd_per_sqrt_week']/np.sqrt(7)*z()
        rate=np.exp(np.array(f['A'])-np.log(7)+np.array(f['g'])*H+
                    P['extra_intervention_log_effect_per_week']*t+level+slope*H+walk)
        inc=rng.poisson(rng.gamma(shape,rate/shape))
        if P['death_cumulative_cap']:
            max_deaths=cumulative[:,0]+inc[:,0]-cumulative[:,1]
            capped+=int(np.sum(inc[:,1]>max_deaths))
            inc[:,1]=np.minimum(inc[:,1],max_deaths)
        new[:,:,h]+=inc
        cumulative+=inc
        if day==DAYS[h]: h+=1
    cum=np.array(f['totals'][-1])[None,:,None]+np.cumsum(new,axis=2)
    assert np.all(new>=0) and np.all(cum[:,1,:]<=cum[:,0,:])
    assert np.array_equal(cum[:,:,-1],cumulative)
    return new,cum,capped

def quantiles(x):
    return np.quantile(x,PROBS,axis=0,method=P['quantile_method']).astype(np.int64)

def evaluate(origins,scale,n):
    records=[]
    for oi,ds in enumerate(origins):
        origin=date.fromisoformat(ds)
        try: f=fit(origin)
        except ValueError: continue
        new,cum,_=simulate(f,scale,n,P['seed']+origin.toordinal())
        qs=[quantiles(new),quantiles(cum)]
        for ti,typ in enumerate(['new','cumulative']):
            for m,metric in enumerate(METRICS):
                for h,dt in enumerate(DAYS):
                    end=origin+timedelta(days=dt)
                    start=origin if typ=='cumulative' or h==0 else origin+timedelta(days=DAYS[h-1])
                    if end not in SERIES or start not in SERIES: continue
                    if SERIES[end][m] is None or SERIES[start][m] is None: continue
                    y=SERIES[end][m] if typ=='cumulative' else SERIES[end][m]-SERIES[start][m]
                    if y<0:continue
                    q=qs[ti][:,m,h]
                    score=0.5*abs(y-q[9])
                    coverage={}
                    for width in range(10,100,10):
                        k=width//10; lo,hi=q[9-k],q[9+k]; alpha=1-width/100
                        score+=alpha/2*(hi-lo+2/alpha*max(lo-y,0)+2/alpha*max(y-hi,0))
                        coverage[str(width)]=bool(lo<=y<=hi)
                    exposure=(end-start).days
                    normalizer=f['weeks'][-1][m]*exposure/7
                    records.append(dict(origin=ds,metric=metric,type=typ,horizon=h+1,
                                        target=end.isoformat(),observed=int(y),quantiles=q.tolist(),
                                        normalized_wis=float(score/9.5/normalizer),coverage=coverage))
    return dict(n_scores=len(records),mean_normalized_wis=float(np.mean([r['normalized_wis'] for r in records])),
                coverage={str(w):float(np.mean([r['coverage'][str(w)] for r in records])) for w in range(10,100,10)},
                records=records)

def free_paths():
    version=1
    while True:
        suffix='' if version==1 else f'_v{version}'
        paths=[Path(f'forecasts/numbers/{FD}_full{suffix}.csv'),
               Path(f'reasoning/{FD}_numbers-forecast-full{suffix}.md'),
               Path(f'reasoning/code/{FD}_numbers-diagnostics{suffix}.json')]
        if not any(p.exists() for p in paths):return paths
        version+=1

def table(rows,columns):
    return '| '+' | '.join(columns)+' |\n|'+'|'.join(['---']*len(columns))+'|\n'+''.join('| '+' | '.join(str(r[c]) for c in columns)+' |\n' for r in rows)

def main():
    calibration={str(s):evaluate(P['calibration_origins'],s,P['calibration_paths']) for s in P['scale_candidates']}
    best=min(P['scale_candidates'],key=lambda s:calibration[str(s)]['mean_normalized_wis'])
    scale=best*P['context_uncertainty_multiplier']
    validation_base=evaluate(P['validation_origins'],best,P['validation_paths'])
    validation_delivered=evaluate(P['validation_origins'],scale,P['validation_paths'])
    f=fit(ANCHOR)
    new,cum,capped=simulate(f,scale,P['n_paths'],P['seed'])
    assert np.array_equal(cum,ANCHOR_VALUES[None,:,None]+np.cumsum(new,axis=2))
    rows=[]
    for m,metric in enumerate(METRICS):
        for typ,arr in [('new',new),('cumulative',cum)]:
            q=quantiles(arr)
            for h,target in enumerate(SUNDAYS):
                r=dict(forecast_date=str(FD),anchor_date=str(ANCHOR),days_from_anchor=DAYS[h],country='DRC',
                       metric=metric,type=typ,horizon=f'+{h+1}',horizon_date=str(target))
                r.update(zip(QCOLS,map(int,q[:,m,h]))); rows.append(r)
    out,reason,diag=free_paths()
    with out.open('w',newline='') as fp:
        w=csv.DictWriter(fp,fieldnames=HEADER);w.writeheader();w.writerows(rows)
    inputs=[DATA,Path('data/processed/DRC_numerical_data_daily_metadata.json'),
            Path('reasoning/2026-11-03_numbers-forecast-full.md'),Path('prior_forecasts/numbers/2026-11-03_full.csv')]
    diagnostics=dict(parameters=P,selected_base_scale=best,delivered_scale=scale,fit=f,
                     anchor_date=str(ANCHOR),anchor_values=ANCHOR_VALUES.tolist(),days=DAYS,
                     calibration=calibration,validation_base=validation_base,
                     validation_delivered=validation_delivered,capped_path_days=capped,
                     path_hash=hashlib.sha256(new.tobytes()).hexdigest(),
                     input_sha256={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs},
                     python=platform.python_version(),numpy=np.__version__,csv=str(out))
    diag.write_text(json.dumps(diagnostics,indent=2)+'\n')
    template=Path('reasoning/code/numbers_reasoning_2026_11_10_template.md').read_text()
    weeks=[]
    for i in range(4):
        weeks.append(dict(end=f['endpoints'][i+1],cases=f"{f['totals'][i+1][0]} - {f['totals'][i][0]} = {f['weeks'][i][0]}",
                          deaths=f"{f['totals'][i+1][1]} - {f['totals'][i][1]} = {f['weeks'][i][1]}"))
    fits=[dict(metric=m,weekly_level=f'{f["weekly_level"][i]:.6f}',raw_slope=f'{f["b"][i]:.6f}',
               retained_slope=f'{f["g"][i]:.6f}') for i,m in enumerate(METRICS)]
    ctable=[dict(scale=s,WIS=f'{v["mean_normalized_wis"]:.6f}',coverage50=f'{100*v["coverage"]["50"]:.1f}%',
                 coverage90=f'{100*v["coverage"]["90"]:.1f}%',scores=v['n_scores']) for s,v in calibration.items()]
    vtable=[dict(nominal=f'{w}%',base=f'{100*validation_base["coverage"][str(w)]:.1f}%',
                 delivered=f'{100*validation_delivered["coverage"][str(w)]:.1f}%') for w in range(10,100,10)]
    replacements=dict(CSV=str(out),DIAG=str(diag),WEEKS=table(weeks,['end','cases','deaths']),
                      FIT=table(fits,['metric','weekly_level','raw_slope','retained_slope']),
                      CAL=table(ctable,['scale','WIS','coverage50','coverage90','scores']),
                      VALID=table(vtable,['nominal','base','delivered']),BASE=str(best),SCALE=f'{scale:.6g}',
                      NVALID=str(validation_delivered['n_scores']),CAP=str(capped),
                      OUTPUT=table(rows,['metric','type','horizon_date','median','lo90','hi90']),
                      PARAMS=json.dumps(P,indent=2),NUMPY=np.__version__)
    for k,v in replacements.items():template=template.replace('{{'+k+'}}',v)
    assert '{{' not in template
    reason.write_text(template)
    print(json.dumps(dict(csv=str(out),reasoning=str(reason),diagnostics=str(diag),base=best,scale=scale,
                          fit=f,calibration=[{k:v for k,v in r.items() if k!='records'} for r in calibration.values()],
                          validation={k:v for k,v in validation_delivered.items() if k!='records'},capped=capped),indent=2))

if __name__=='__main__':main()
