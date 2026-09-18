import csv
from collections import defaultdict
from datetime import date
from pathlib import Path

R=Path('/work'); FD='2026-08-12'; H=['+1','+2','+3','+4']; Q=['median','lo50','hi50','lo90','hi90']
def rd(p):
  with open(p,newline='') as f:return list(csv.DictReader(f))
def f(x):return float(x)
def check(cond,msg):
  if not cond: raise AssertionError(msg)
files={
 'numbers':R/'forecasts/all/numbers/2026-08-12_full.csv',
 'tp':R/'forecasts/all/turning_points/2026-08-12_full.csv',
 'sp':R/'forecasts/all/spread/2026-08-12_full.csv',
 'und':R/'forecasts/all/underreporting/2026-08-12_full.csv',
 'late':R/'forecasts/all/future_underreporting/2026-08-12_full.csv'}
for n,p in files.items(): check(p.exists(),f'missing {p}')
expected={
 'numbers':['forecast_date','anchor_date','days_from_anchor','country','metric','type','horizon','horizon_date','median','lo50','hi50','lo90','hi90'],
 'tp':['forecast_date','anchor_date','days_from_anchor','country','metric','event','horizon','horizon_date','probability'],
 'sp':['forecast_date','anchor_date','days_from_anchor','source_countries','neighbour_country','event','horizon','horizon_date','probability'],
 'und':['forecast_date','anchor_date','country','metric','quantity','median','lo50','hi50','lo90','hi90'],
 'late':['forecast_date','anchor_date','current_week_ending','country','metric','quantity','horizon','horizon_week_ending','median','lo50','hi50','lo90','hi90']}
rows={k:rd(p) for k,p in files.items()}
for k,rs in rows.items():
  check(rs and list(rs[0])==expected[k],f'{k} header')
  for r in rs:
    check(r['forecast_date']==FD,f'{k} forecast date')
    if 'horizon_date' in r: check(r['horizon'] in H and r['horizon_date'] in {'2026-08-16','2026-08-23','2026-08-30','2026-09-06'},f'{k} horizon')
    if all(q in r for q in Q): check(f(r['lo90'])<=f(r['lo50'])<=f(r['median'])<=f(r['hi50'])<=f(r['hi90']),f'{k} interval {r}')
check(len(rows['numbers'])==32,'numbers rows')
check(len(rows['tp'])==80,'tp rows')
check(len(rows['sp'])==80,'spill rows')
check(len(rows['und'])==12,'und rows')
check(len(rows['late'])==36,'late rows')

# numbers blocks and cumulative arithmetic
anchors={'DRC':{'cases':4449,'deaths':2061},'Uganda':{'cases':20,'deaths':2}}
g=defaultdict(list)
for r in rows['numbers']:g[(r['country'],r['metric'],r['type'])].append(r)
for c in anchors:
 for m in ['cases','deaths']:
  ns=sorted(g[c,m,'new'],key=lambda r:r['horizon']); cs=sorted(g[c,m,'cumulative'],key=lambda r:r['horizon'])
  check(len(ns)==len(cs)==4,f'number block {c,m}')
  run={q:0 for q in Q}
  for n,cu in zip(ns,cs):
   for q in Q:
    run[q]+=int(n[q]); check(int(cu[q])==anchors[c][m]+run[q],f'cum identity {c,m,q}')
   check(int(cu['median'])>=anchors[c][m],f'cum anchor {c,m}')

# turning regimes
tg=defaultdict(dict)
for r in rows['tp']:tg[(r['country'],r['metric'],r['horizon'])][r['event']]=f(r['probability'])
for c in anchors:
 for m in ['cases','deaths']:
  for h in H:
   x=tg[c,m,h]; check(abs(sum(x[e] for e in ['continued_trend','plateau','peak_decline','reacceleration'])-1)<.011,f'tp sum {c,m,h}')
   check(abs(x['any_substantial_change']-(x['plateau']+x['peak_decline']+x['reacceleration']))<.011,f'tp any {c,m,h}')
   check(x['any_substantial_change']<=tg[c,'cases',h]['any_substantial_change']+1e-9 if m=='deaths' else True,f'tp death<=case {c,h}')

# spillover
sg=defaultdict(dict)
for r in rows['sp']:sg[(r['neighbour_country'],r['event'],r['horizon'])]=f(r['probability'])
for e in ['imported_case','local_transmission']:
 for n in [x for x in sg if x[0]!='ANY_NEIGHBOUR' and x[1]==e]: pass
 for h in H:
  vals=[sg[n,e,h] for n in ['Republic of the Congo','Central African Republic','South Sudan','Rwanda','Burundi','Tanzania','Zambia','Angola','Kenya']]
  a=sg['ANY_NEIGHBOUR',e,h]
  check(max(vals)-.001<=a<=sum(vals)+.001,f'spill any {e,h}')
for n in ['Republic of the Congo','Central African Republic','South Sudan','Rwanda','Burundi','Tanzania','Zambia','Angola','Kenya','ANY_NEIGHBOUR']:
 for h in H:
  check(sg[n,'local_transmission',h]<=sg[n,'imported_case',h]+.001,f'local<=import {n,h}')
 for e in ['imported_case','local_transmission']:
  vals=[sg[n,e,h] for h in H];check(vals==sorted(vals),f'spill monotone {n,e}')

# underreport transforms, per country/metric
ug=defaultdict(dict)
for r in rows['und']:ug[r['country'],r['metric'],r['quantity']]=r
for c in anchors:
 for m in ['cases','deaths']:
  rr=ug[c,m,'reporting_rate']; uu=ug[c,m,'underreporting_rate']; ff=ug[c,m,'underreporting_factor']
  pairs={'median':'median','lo50':'hi50','hi50':'lo50','lo90':'hi90','hi90':'lo90'}
  for x,y in pairs.items():
   check(abs(f(uu[x])-(1-f(rr[y])))<=.002,f'under rate {c,m,x}')
  check(abs(f(ff['median'])-1/f(rr['median']))<=.02,f'factor {c,m}')
check(f(ug['Uganda','cases','underreporting_rate']['median'])<=f(ug['DRC','cases','underreporting_rate']['median']),'Uganda cases underreport')
check(f(ug['Uganda','deaths','underreporting_rate']['median'])<=f(ug['DRC','deaths','underreporting_rate']['median']),'Uganda deaths underreport')

# late reporting identities and monotonic residuals
lg=defaultdict(dict)
for r in rows['late']:lg[r['country'],r['metric'],r['quantity'],r['horizon']]=r
for c in anchors:
 for m in ['cases','deaths']:
  u=lg[c,m,'unreported_this_week','0']
  l=[lg[c,m,'late_report_fraction',h] for h in H]
  s=[lg[c,m,'still_unreported_fraction',h] for h in H]
  check(abs(f(u['median'])-sum(f(x['median']) for x in l)-f(s[-1]['median']))<=.002,f'late median identity {c,m}')
  for q in Q:
   check(all(f(s[i][q])>=f(s[i+1][q])-1e-9 for i in range(3)),f'late monotone {c,m,q}')

print('PASS: all schemas, row counts, interval order, cumulative identities, regime sums, spillover bounds, transforms, and late-report identities validated.')
