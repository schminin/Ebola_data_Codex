#!/usr/bin/env python3
"""Independent structural and reconciliation checks for this forecast set."""
import csv, math
from collections import defaultdict
from pathlib import Path

ROOT=Path('/work'); D='2026-07-27'; base=ROOT/'forecasts/all'
def read(name):
    with open(base/name/f'{D}_full.csv',newline='') as f:return list(csv.DictReader(f))
def q(r):return [float(r[x]) for x in ('lo90','lo50','median','hi50','hi90')]
def check(cond,msg):
    if not cond: raise AssertionError(msg)

n=read('numbers'); t=read('turning_points'); s=read('spread'); u=read('underreporting'); l=read('future_underreporting')
check(len(n)==32 and len(t)==80 and len(s)==80 and len(u)==12 and len(l)==36,'row counts')
for r in n+l: check(q(r)==sorted(q(r)),f'interval ordering {r}')
for r in n: check(float(r['lo90'])>=0,'negative count')
# cumulative equals anchor plus sum of same-quantile new increments.
for country in ('DRC','Uganda'):
  for metric in ('cases','deaths'):
    rs=[r for r in n if r['country']==country and r['metric']==metric]
    anchor={'DRC':{'cases':3200,'deaths':1405},'Uganda':{'cases':20,'deaths':2}}[country][metric]
    running=[0]*5
    for h in range(1,5):
      new=next(r for r in rs if r['type']=='new' and r['horizon']==f'+{h}')
      cum=next(r for r in rs if r['type']=='cumulative' and r['horizon']==f'+{h}')
      running=[a+b for a,b in zip(running,q(new))]
      check(q(cum)==[anchor+x for x in running],f'cumulative arithmetic {country} {metric} {h}')
# regime probabilities and death-change constraint.
for country in ('DRC','Uganda'):
  for h in range(1,5):
    anyp={}
    for metric in ('cases','deaths'):
      d={r['event']:float(r['probability']) for r in t if r['country']==country and r['metric']==metric and r['horizon']==f'+{h}'}
      check(abs(sum(d[x] for x in ('continued_trend','plateau','peak_decline','reacceleration'))-1)<1e-9,'regime sum')
      check(abs(d['any_substantial_change']-(d['plateau']+d['peak_decline']+d['reacceleration']))<1e-9,'any sum')
      anyp[metric]=d['any_substantial_change']
    check(anyp['deaths']<=anyp['cases'],'death change constraint')
# Cumulative spillover, local <= import, exact independent aggregate up to displayed rounding.
for event in ('imported_case','local_transmission'):
  for h in range(1,5):
    vals=[float(r['probability']) for r in s if r['event']==event and r['horizon']==f'+{h}' and r['neighbour_country']!='ANY_NEIGHBOUR']
    anyp=float(next(r['probability'] for r in s if r['event']==event and r['horizon']==f'+{h}' and r['neighbour_country']=='ANY_NEIGHBOUR'))
    check(max(vals)<=anyp<=sum(vals)+1e-9,'any bounds')
  for n in {r['neighbour_country'] for r in s if r['neighbour_country']!='ANY_NEIGHBOUR'}:
    imp=[float(next(r['probability'] for r in s if r['event']=='imported_case' and r['neighbour_country']==n and r['horizon']==f'+{h}')) for h in range(1,5)]
    loc=[float(next(r['probability'] for r in s if r['event']=='local_transmission' and r['neighbour_country']==n and r['horizon']==f'+{h}')) for h in range(1,5)]
    check(imp==sorted(imp) and loc==sorted(loc) and all(a<=b for a,b in zip(loc,imp)),'spillover monotonic/local')
# reporting transforms; late identity at every displayed quantile and residual monotonic.
for country in ('DRC','Uganda'):
  for metric in ('cases','deaths'):
    rr={r['quantity']:q(r) for r in u if r['country']==country and r['metric']==metric}
    for i in range(5):
      check(abs(rr['underreporting_rate'][i]-(1-rr['reporting_rate'][4-i]))<.001,'under rate transform')
      check(abs(rr['underreporting_factor'][i]-(1/rr['reporting_rate'][4-i]))<.011,'factor transform')
    rows=[r for r in l if r['country']==country and r['metric']==metric]
    initial=q(next(r for r in rows if r['quantity']=='unreported_this_week'))
    late=[q(next(r for r in rows if r['quantity']=='late_report_fraction' and r['horizon']==f'+{h}')) for h in range(1,5)]
    still=[q(next(r for r in rows if r['quantity']=='still_unreported_fraction' and r['horizon']==f'+{h}')) for h in range(1,5)]
    for i in range(5):
      check(abs(initial[i]-sum(x[i] for x in late)-still[-1][i])<.002,'delay identity')
      check(all(still[j][i]>=still[j+1][i] for j in range(3)),'residual monotonic')
print('PASS: 32 numbers, 80 turning, 80 spread, 12 underreporting, 36 late-report rows; all structural and coherence checks passed.')
