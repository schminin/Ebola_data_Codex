#!/usr/bin/env python3
"""Focused integrity checks for generated CSVs."""
import csv
from collections import defaultdict
from math import prod
from pathlib import Path

root=Path('/work/forecasts/all'); issue='2026-09-15'
def read(name): return list(csv.DictReader(open(root/name/f'{issue}_full.csv')))
def f(x): return float(x)
def bands(rows):
    for r in rows:
        a=[f(r[k]) for k in ['lo90','lo50','median','hi50','hi90']]
        assert a==sorted(a), r

n=read('numbers'); bands(n); assert len(n)==32
for country in ['DRC','Uganda']:
 for metric in ['cases','deaths']:
  rows=[r for r in n if r['country']==country and r['metric']==metric]
  assert len(rows)==8
  anchor=int(rows[0]['median']) if False else {'DRC':{'cases':7200,'deaths':3475},'Uganda':{'cases':20,'deaths':2}}[country][metric]
  running={k:0 for k in ['median','lo50','hi50','lo90','hi90']}
  for h in ['+1','+2','+3','+4']:
   new=next(r for r in rows if r['horizon']==h and r['type']=='new'); cum=next(r for r in rows if r['horizon']==h and r['type']=='cumulative')
   for k in running: running[k]+=int(new[k]); assert int(cum[k])==anchor+running[k]

t=read('turning_points'); assert len(t)==80
for country in ['DRC','Uganda']:
 for metric in ['cases','deaths']:
  for h in ['+1','+2','+3','+4']:
   rr=[r for r in t if r['country']==country and r['metric']==metric and r['horizon']==h]
   assert len(rr)==5
   d={r['event']:f(r['probability']) for r in rr}
   assert abs(d['continued_trend']+d['any_substantial_change']-1)<1e-9
   assert abs(d['any_substantial_change']-(d['plateau']+d['peak_decline']+d['reacceleration']))<1e-9
for country in ['DRC','Uganda']:
 for h in ['+1','+2','+3','+4']:
  dc=f(next(r for r in t if r['country']==country and r['metric']=='deaths' and r['horizon']==h and r['event']=='any_substantial_change')['probability'])
  cc=f(next(r for r in t if r['country']==country and r['metric']=='cases' and r['horizon']==h and r['event']=='any_substantial_change')['probability'])
  assert dc<=cc

s=read('spread'); assert len(s)==80
neigh=sorted(set(r['neighbour_country'] for r in s if r['neighbour_country']!='ANY_NEIGHBOUR')); assert len(neigh)==9
for event in ['imported_case','local_transmission']:
 last={}
 for h in ['+1','+2','+3','+4']:
  vals=[f(r['probability']) for r in s if r['event']==event and r['horizon']==h and r['neighbour_country']!='ANY_NEIGHBOUR']
  anyp=f(next(r for r in s if r['event']==event and r['horizon']==h and r['neighbour_country']=='ANY_NEIGHBOUR')['probability'])
  assert max(vals)<=anyp<=sum(vals)+1e-9
  assert h not in last or anyp>=last[h]
  last[h]=anyp
 for nbor in neigh:
  vals=[f(next(r for r in s if r['event']==event and r['horizon']==h and r['neighbour_country']==nbor)['probability']) for h in ['+1','+2','+3','+4']]
  assert vals==sorted(vals)
for h in ['+1','+2','+3','+4']:
 for nbor in neigh+['ANY_NEIGHBOUR']:
  assert f(next(r for r in s if r['event']=='local_transmission' and r['horizon']==h and r['neighbour_country']==nbor)['probability'])<=f(next(r for r in s if r['event']=='imported_case' and r['horizon']==h and r['neighbour_country']==nbor)['probability'])

u=read('underreporting'); bands(u); assert len(u)==12
for country in ['DRC','Uganda']:
 for metric in ['cases','deaths']:
  rr=next(r for r in u if r['country']==country and r['metric']==metric and r['quantity']=='reporting_rate')
  ur=next(r for r in u if r['country']==country and r['metric']==metric and r['quantity']=='underreporting_rate')
  fac=next(r for r in u if r['country']==country and r['metric']==metric and r['quantity']=='underreporting_factor')
  for k,opposite in [('median','median'),('lo50','hi50'),('hi50','lo50'),('lo90','hi90'),('hi90','lo90')]:
   assert abs(f(ur[k])-(1-f(rr[opposite])))<.001
   assert abs(f(fac[k])-1/f(rr[opposite]))<.011
for metric in ['cases','deaths']:
 assert f(next(r for r in u if r['country']=='Uganda' and r['metric']==metric and r['quantity']=='underreporting_rate')['median']) <= f(next(r for r in u if r['country']=='DRC' and r['metric']==metric and r['quantity']=='underreporting_rate')['median'])

l=read('future_underreporting'); bands(l); assert len(l)==36
for country in ['DRC','Uganda']:
 for metric in ['cases','deaths']:
  rows=[r for r in l if r['country']==country and r['metric']==metric]; assert len(rows)==9
  urow=next(r for r in rows if r['quantity']=='unreported_this_week')
  running={k:0 for k in ['median','lo50','hi50','lo90','hi90']}; prior={k:f(urow[k]) for k in running}
  for h in ['+1','+2','+3','+4']:
   late=next(r for r in rows if r['quantity']=='late_report_fraction' and r['horizon']==h); still=next(r for r in rows if r['quantity']=='still_unreported_fraction' and r['horizon']==h)
   for k in running:
    running[k]+=f(late[k]); assert abs(f(still[k])-(f(urow[k])-running[k]))<.002; assert f(still[k])<=prior[k]+.001; prior[k]=f(still[k])
print('Validation passed: all five forecast artifacts satisfy row counts, interval, arithmetic, probability, and coherence checks.')
