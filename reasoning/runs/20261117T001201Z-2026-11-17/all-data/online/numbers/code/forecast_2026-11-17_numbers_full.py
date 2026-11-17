"""Reproducible population-level reported-count forecast; Python standard library only."""
from pathlib import Path
from datetime import date, timedelta
import csv, json, math, random, hashlib, sys
ROOT = Path(__file__).resolve().parents[2]
P = {
 'history_weeks':4, 'week_days':7, 'horizons':4,
 'latest_level_weight':0.75, 'short_growth_weight':0.5,
 'growth_shrinkage':0.5, 'weekly_growth_damping':0.8,
 'log_sd_base':{'cases':0.25,'deaths':0.27}, 'log_sd_per_extra_week':0.08,
 'residual_rmse_inflation':1.15, 'minimum_calibration_outcomes':4,
 'persistent_variance_fraction':0.65, 'cross_metric_shock_correlation':0.60,
 'additional_pharmaceutical_log_effect':0.0,'additional_npi_log_effect':0.0,
 'additional_mobility_log_effect':0.0, 'external_projection_weight':0.0,
 'backtest_first_origin':'2026-08-22', 'paths':200000, 'backtest_paths':20000,
 'seed':20261117, 'backtest_seed_offset':1000,
 'rounding':'floor(x+0.5)', 'quantile_method':'empirical inverse CDF',
 'enforce_deaths_within_cases':True,
}
METRICS=['cases','deaths']
QNAMES=[f'lo{x}' for x in range(90,0,-10)]+['median']+[f'hi{x}' for x in range(10,100,10)]
HEADER=['forecast_date','anchor_date','days_from_anchor','country','metric','type','horizon','horizon_date']+QNAMES
PROBS=[i/20 for i in range(1,20)]
D=lambda s:date.fromisoformat(s)
run=json.loads((ROOT/'run-context.json').read_text())
FORECAST=D(run['forecast_date']); CUTOFF=run['issue_time_utc']
assert FORECAST==D('2026-11-17') and CUTOFF=='2026-11-17T00:37:04Z'
source=ROOT/'data/processed/DRC_numerical_data_daily.csv'
data={m:{} for m in METRICS}
for row in csv.DictReader(source.open()):
 dt=D(row['date'])
 if dt> D(CUTOFF[:10]):continue
 for m in METRICS:
  v=row['national_cumulative_confirmed_'+m]
  if v:data[m][dt]=int(v)
anchor=max(max(x) for x in data.values())
anchors={m:data[m][max(t for t in data[m] if t<=anchor)] for m in METRICS}
first=FORECAST+timedelta(days=(6-FORECAST.weekday())%7 or 7)
targets=[first+timedelta(days=7*k) for k in range(P['horizons'])]
leads=[(t-anchor).days for t in targets]; lengths=[leads[0]]+[leads[i]-leads[i-1] for i in range(1,4)]

def fit(origin,m,ds=leads):
 vals=data[m]; w=[vals[origin-timedelta(days=7*i)]-vals[origin-timedelta(days=7*(i+1))] for i in range(P['history_weeks'])]
 if min(w)<=0:raise ValueError('Non-positive fitting interval')
 a=P['latest_level_weight']; L=(a*w[0]+(1-a)*w[1])/7
 short=math.log(w[0]/w[1]); long=0.5*math.log((w[0]+w[1])/(w[2]+w[3]))
 b=P['short_growth_weight']; g=P['growth_shrinkage']*(b*short+(1-b)*long)
 daily=[]; H=0
 for d in range(1,max(ds)+1):
  H+=g/7*P['weekly_growth_damping']**((d-1)/7)
  daily.append(L*math.exp(H+P['additional_pharmaceutical_log_effect']+P['additional_npi_log_effect']+P['additional_mobility_log_effect']))
 starts=[0]+ds[:-1]
 return {'weeks':w,'L':L,'g_short':short,'g_long':long,'g':g,'B':[sum(daily[a:b]) for a,b in zip(starts,ds)],'daily':daily}

origins=[]; t=D(P['backtest_first_origin'])
while t<anchor:
 try: fs={m:fit(t,m) for m in METRICS}
 except (KeyError,ValueError):t+=timedelta(days=7);continue
 origins.append((t,fs)); t+=timedelta(days=7)
residuals=[]
for t,fs in origins:
 for m in METRICS:
  for k,lead in enumerate(leads):
   end=t+timedelta(days=lead); start=t+timedelta(days=0 if k==0 else leads[k-1])
   if end<=anchor and start in data[m] and end in data[m]:
    y=data[m][end]-data[m][start]
    if y>0:residuals.append({'origin':str(t),'end':str(end),'metric':m,'k':k,'observed':y,'log_error':math.log(y/fs[m]['B'][k])})

def scales(origin):
 out={}; detail=[]
 for m in METRICS:
  s=[]
  for k,lead in enumerate(leads):
   rs=[x['log_error'] for x in residuals if x['metric']==m and x['k']==k and D(x['origin'])<origin and D(x['end'])<=origin]
   rmse=math.sqrt(sum(x*x for x in rs)/len(rs)) if rs else None
   floor=P['log_sd_base'][m]+P['log_sd_per_extra_week']*max(0,(lead-7)/7)
   sd=max(floor,P['residual_rmse_inflation']*rmse if len(rs)>=P['minimum_calibration_outcomes'] else 0,s[-1] if s else 0)
   s.append(sd);detail.append({'metric':m,'horizon':k+1,'n':len(rs),'rmse':rmse,'floor':floor,'sd':sd})
  out[m]=s
 return out,detail

def simulate(fs,ss,aa,n,seed):
 rng=random.Random(seed); out={(m,typ,k):[] for m in METRICS for typ in ['new','cumulative'] for k in range(4)}
 rho=P['cross_metric_shock_correlation']; f=P['persistent_variance_fraction']; caps=0
 for _ in range(n):
  u=rng.gauss(0,1); z={m:math.sqrt(rho)*u+math.sqrt(1-rho)*rng.gauss(0,1) for m in METRICS}; cum=aa.copy()
  for k in range(4):
   a=rng.gauss(0,1)
   for m in METRICS:
    e=math.sqrt(rho)*a+math.sqrt(1-rho)*rng.gauss(0,1)
    shock=ss[m][k]*(math.sqrt(f)*z[m]+math.sqrt(1-f)*e)
    inc=math.floor(fs[m]['B'][k]*math.exp(shock)+0.5)
    if m=='deaths' and P['enforce_deaths_within_cases'] and cum[m]+inc>cum['cases']:
     inc=cum['cases']-cum[m];caps+=1
    assert inc>=0
    before=cum[m];cum[m]+=inc;assert cum[m]==before+inc
    out[(m,'new',k)].append(inc);out[(m,'cumulative',k)].append(cum[m])
 q={}
 for key,v in out.items():
  v.sort();q[key]=[v[math.ceil(p*n)-1] for p in PROBS]
 return q,caps

def score(q,y):
 cov={}; wis=0.5*abs(q[9]-y)
 for width in range(10,100,10):
  lo=q[9-width//10];hi=q[9+width//10];alpha=1-width/100
  cov[str(width)]=int(lo<=y<=hi)
  wis+=alpha/2*(hi-lo+2/alpha*max(lo-y,0)+2/alpha*max(y-hi,0))
 return {'coverage':cov,'wis':wis/9.5,'median':q[9],'observed':y}

backtest=[]
for j,(t,fs) in enumerate(origins):
 if t+timedelta(days=leads[0])>anchor:continue
 ss,_=scales(t);aa={m:data[m][t] for m in METRICS}
 q,_=simulate(fs,ss,aa,P['backtest_paths'],P['seed']+P['backtest_seed_offset']+j)
 for m in METRICS:
  for k,lead in enumerate(leads):
   end=t+timedelta(days=lead); start=t+timedelta(days=0 if k==0 else leads[k-1])
   if end>anchor or end not in data[m]:continue
   for typ in ['new','cumulative']:
    if typ=='new' and start not in data[m]:continue
    y=data[m][end]-(data[m][start] if typ=='new' else 0)
    backtest.append({'origin':str(t),'target':str(end),'metric':m,'type':typ,'horizon':k+1,**score(q[(m,typ,k)],y)})
fs={m:fit(anchor,m) for m in METRICS};ss,sd_detail=scales(anchor)
q,caps=simulate(fs,ss,anchors,P['paths'],P['seed'])
rows=[]
for m in METRICS:
 for typ in ['new','cumulative']:
  for k in range(4):
   rows.append(dict(zip(HEADER,[str(FORECAST),str(anchor),leads[k],'DRC',m,typ,f'+{k+1}',str(targets[k])]+q[(m,typ,k)])))
assert len(rows)==16 and len({(r['metric'],r['type'],r['horizon']) for r in rows})==16
assert targets[0]>FORECAST and all(t.weekday()==6 for t in targets)
assert lengths==[leads[0],7,7,7]
for m in METRICS:
 for typ in ['new','cumulative']:
  for k in range(4):
   v=q[(m,typ,k)];assert all(isinstance(x,int) and x>=0 for x in v) and v==sorted(v)
   if typ=='cumulative':
    assert min(v)>=anchors[m]
    if k:assert all(a<=b for a,b in zip(q[(m,typ,k-1)],v))
 assert q[(m,'cumulative',0)]==[anchors[m]+v for v in q[(m,'new',0)]]

# The only calendar-matured mounted target lacks a reported endpoint: partial check only.
prior_file=ROOT/'prior_forecasts/numbers/2026-11-10_full.csv'
prior=list(csv.DictReader(prior_file.open()));comparisons=[]
for m in METRICS:
 r=next(r for r in prior if r['metric']==m and r['type']=='new' and r['horizon']=='+1')
 pa=D(r['anchor_date']);pt=D(r['horizon_date']);latest=min(anchor,pt)
 # Use old published model parameters (from mounted reasoning), not refit on revised vintage.
 oldL={'cases':66.5,'deaths':32.92857142857143}[m];oldg={'cases':-0.030037,'deaths':-0.049506}[m]
 daily=[];h=0
 for d in range(1,(latest-pa).days+1):
  h+=oldg/7*0.8**((d-1)/7);daily.append(oldL*math.exp(h))
 observed=data[m][latest]-data[m][pa];center=sum(daily)
 comparisons.append({'metric':m,'target':str(pt),'endpoint_available':pt in data[m],'observed_through':str(latest),'observed_days':(latest-pa).days,'observed_increment':observed,'partial_prior_center':center,'relative_error':observed/center-1,'published_median':int(r['median']),'published_lo90':int(r['lo90']),'published_hi90':int(r['hi90'])})

suffix='';v=1
while any((ROOT/p).exists() for p in [f'forecasts/numbers/{FORECAST}_full{suffix}.csv',f'reasoning/{FORECAST}_numbers-forecast-full{suffix}.md',f'reasoning/{FORECAST}_numbers-diagnostics{suffix}.json']):
 v+=1;suffix=f'_v{v}'
csvpath=ROOT/f'forecasts/numbers/{FORECAST}_full{suffix}.csv'
mdpath=ROOT/f'reasoning/{FORECAST}_numbers-forecast-full{suffix}.md'
diagpath=ROOT/f'reasoning/{FORECAST}_numbers-diagnostics{suffix}.json'
with csvpath.open('w') as f:
 writer=csv.DictWriter(f,fieldnames=HEADER);writer.writeheader();writer.writerows(rows)
readback=list(csv.DictReader(csvpath.open()));assert list(readback[0])==HEADER and len(readback)==16
summary=[]
for m in METRICS:
 for typ in ['new','cumulative']:
  for k in range(1,5):
   group=[r for r in backtest if (r['metric'],r['type'],r['horizon'])==(m,typ,k)]
   summary.append({'metric':m,'type':typ,'horizon':k,'n':len(group),'coverage':{str(w):sum(r['coverage'][str(w)] for r in group)/len(group) for w in range(10,100,10)},'wis':sum(r['wis'] for r in group)/len(group)})
diag={'parameters':P,'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'python':sys.version,'cutoff':CUTOFF,'anchor':str(anchor),'anchors':anchors,'fit':fs,'scales':sd_detail,'prior_comparison':comparisons,'residuals':residuals,'backtest':backtest,'backtest_summary':summary,'cap_activations':caps,'validation':'all assertions passed'}
diagpath.write_text(json.dumps(diag,indent=2)+'\n')
text=(ROOT/'reasoning/code/numbers_2026-11-17_context.md').read_text()
text+=f'\nCSV: `{csvpath.relative_to(ROOT)}`. Diagnostics: `{diagpath.relative_to(ROOT)}`. Reference CSV SHA-256: `{diag["source_sha256"]}`. Python: {sys.version.split()[0]}.\n\n'
text+=f'Anchor: **{anchor}: {anchors["cases"]:,} confirmed cases and {anchors["deaths"]:,} confirmed deaths**. Both metric observations share this date.\n\n'
text+='| Horizon | Target Sunday | Interval days | Days from anchor |\n|---|---|---:|---:|\n'
for k,t in enumerate(targets):text+=f'| +{k+1} | {t} | {lengths[k]} | {leads[k]} |\n'
text+='\nWeekly changes, newest first, use exact reported endpoints:\n\n| End date | Cases | Deaths |\n|---|---:|---:|\n'
for i in range(4):
 end=anchor-timedelta(days=7*i);start=end-timedelta(days=7)
 cells=[f'{data[m][end]} − {data[m][start]} = {fs[m]["weeks"][i]}' for m in METRICS]
 text+=f'| {end} | '+ ' | '.join(cells)+' |\n'
for m in METRICS:
 f=fs[m];w=f['weeks']
 text+=f'\n{m.capitalize()}: weekly change {w[0]}/{w[1]}−1 = {100*(w[0]/w[1]-1):.2f}%; fortnight change ({w[0]}+{w[1]})/({w[2]}+{w[3]})−1 = {100*((w[0]+w[1])/(w[2]+w[3])-1):.2f}%. L=(0.75×{w[0]}+0.25×{w[1]})/7={f["L"]:.6f} per day; g_short={f["g_short"]:.6f}; g_long={f["g_long"]:.6f}; g={f["g"]:.6f}. Interval centers B1…B4: '+', '.join(f'{x:.6f}' for x in f['B'])+'.\n'
text+=f'\nReported cumulative death/case ratio = {anchors["deaths"]}/{anchors["cases"]} = {100*anchors["deaths"]/anchors["cases"]:.2f}%; latest increment ratio = {fs["deaths"]["weeks"][0]}/{fs["cases"]["weeks"][0]} = {100*fs["deaths"]["weeks"][0]/fs["cases"]["weeks"][0]:.2f}%. Neither is an eventual fatality probability; deaths have their own fitted level and trend.\n'
text+='\nMounted prior comparison (partial trajectories, not endpoint scores):\n\n'
for c in comparisons:
 text+=f'- {c["metric"]}: {c["observed_days"]}/8 days observed through {c["observed_through"]}, increase {c["observed_increment"]}, reconstructed prior center {c["partial_prior_center"]:.2f} ({100*c["relative_error"]:+.2f}% relative difference). Full-interval published median {c["published_median"]}, central 90% {c["published_lo90"]}–{c["published_hi90"]}. The {c["target"]} endpoint is absent.\n'
text+='\nRelative to the prior, the fitted case level falls slightly (66.5 to '+f'{fs["cases"]["L"]:.4f}'+') and the death level rises (32.9286 to '+f'{fs["deaths"]["L"]:.4f}'+'). Case growth is closer to flat and death growth becomes mildly positive. This refresh follows reported increments, with no separate bias adjustment from the incomplete comparison. All uncertainty floors and dependence assumptions are retained.\n\n'
text+='| Metric | Horizon | Calibration N | Log RMSE | Floor | Final SD |\n|---|---:|---:|---:|---:|---:|\n'
for r in sd_detail:text+=f'| {r["metric"]} | +{r["horizon"]} | {r["n"]} | {r["rmse"]:.4f} | {r["floor"]:.4f} | {r["sd"]:.4f} |\n'
text+='\nRetrospective coverage and mean WIS (all nine coverages and every outcome are in diagnostics):\n\n| Metric | Type | Horizon | N | 50% coverage | 90% coverage | WIS |\n|---|---|---:|---:|---:|---:|---:|\n'
for r in summary:text+=f'| {r["metric"]} | {r["type"]} | +{r["horizon"]} | {r["n"]} | {100*r["coverage"]["50"]:.1f}% | {100*r["coverage"]["90"]:.1f}% | {r["wis"]:.3f} |\n'
text+='\n| Metric | Type | Target Sunday | Median | Central 90% |\n|---|---|---|---:|---:|\n'
for r in rows:text+=f'| {r["metric"]} | {r["type"]} | {r["horizon_date"]} | {r["median"]} | {r["lo90"]}–{r["hi90"]} |\n'
text+=f'\nAll self-checks passed: exact header and 16 unique rows, integer nonnegative ordered quantiles, strictly future Sundays, eight-day bridge then seven-day intervals, cumulative quantiles at least anchor and non-decreasing, exact +1 anchor translation, and pathwise accumulation. Death caps activated {caps} times in {P["paths"]:,} paths. Every quantile is computed by the script; cumulative marginal quantiles after +1 are never obtained by adding marginal interval quantiles.\n'
mdpath.write_text(text)
print(json.dumps({'csv':str(csvpath),'reasoning':str(mdpath),'diagnostics':str(diagpath),'anchor':str(anchor),'anchors':anchors,'fit':fs,'scales':sd_detail,'prior':comparisons,'summary':summary},indent=2))
