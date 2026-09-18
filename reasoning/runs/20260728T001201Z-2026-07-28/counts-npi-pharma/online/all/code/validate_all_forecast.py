from __future__ import annotations
import csv, math
from pathlib import Path

ROOT=Path('/work/forecasts/all'); ISSUE='2026-07-28'; P=['median','lo50','hi50','lo90','hi90']
def read(name):
    with (ROOT/name/f'{ISSUE}_full.csv').open() as f: return list(csv.DictReader(f))
def num(r,k): return float(r[k])
def ordered(r):
    v=[num(r,k) for k in ['lo90','lo50','median','hi50','hi90']]
    assert v==sorted(v),(r,v)

N=read('numbers'); assert len(N)==32
for r in N: ordered(r); assert num(r,'lo90')>=0
anchors={'DRC':{'cases':3200,'deaths':1405},'Uganda':{'cases':20,'deaths':2}}
for c in anchors:
  for m,a in anchors[c].items():
    x=sorted([r for r in N if r['country']==c and r['metric']==m],key=lambda r:int(r['horizon'][1:]))
    assert len(x)==8; run=[0]*5
    for i in range(0,8,2):
      new,cum=x[i],x[i+1]; assert new['type']=='new' and cum['type']=='cumulative'
      run=[q+num(new,k) for q,k in zip(run,P)]
      assert all(abs(num(cum,k)-(a+q))<1e-8 for q,k in zip(run,P))

T=read('turning_points'); assert len(T)==80
for c in anchors:
  for m in ['cases','deaths']:
    x=[r for r in T if r['country']==c and r['metric']==m]; assert len(x)==20
    for h in ['+1','+2','+3','+4']:
      z={r['event']:num(r,'probability') for r in x if r['horizon']==h}
      assert abs(z['continued_trend']+z['any_substantial_change']-1)<1e-8
      assert abs(z['any_substantial_change']-z['plateau']-z['peak_decline']-z['reacceleration'])<1e-8
      assert all(0<q<1 for q in z.values())
for c in anchors:
  for h in ['+1','+2','+3','+4']:
    ca=num(next(r for r in T if r['country']==c and r['metric']=='cases' and r['horizon']==h and r['event']=='any_substantial_change'),'probability')
    de=num(next(r for r in T if r['country']==c and r['metric']=='deaths' and r['horizon']==h and r['event']=='any_substantial_change'),'probability')
    assert de<=ca

S=read('spread'); assert len(S)==80
names=['Republic of the Congo','Central African Republic','South Sudan','Rwanda','Burundi','Tanzania','Zambia','Angola','Kenya']
for event in ['imported_case','local_transmission']:
  for h in ['+1','+2','+3','+4']:
    v=[num(next(r for r in S if r['event']==event and r['horizon']==h and r['neighbour_country']==n),'probability') for n in names]
    anyp=num(next(r for r in S if r['event']==event and r['horizon']==h and r['neighbour_country']=='ANY_NEIGHBOUR'),'probability')
    assert max(v)<=anyp<=sum(v); assert abs(anyp-(1-math.prod(1-q for q in v)))<.0011
  for n in names+['ANY_NEIGHBOUR']:
    v=[num(r,'probability') for r in sorted([r for r in S if r['event']==event and r['neighbour_country']==n],key=lambda r:r['horizon'])]
    assert v==sorted(v)
for n in names+['ANY_NEIGHBOUR']:
  for h in ['+1','+2','+3','+4']:
    imp=num(next(r for r in S if r['event']=='imported_case' and r['horizon']==h and r['neighbour_country']==n),'probability')
    loc=num(next(r for r in S if r['event']=='local_transmission' and r['horizon']==h and r['neighbour_country']==n),'probability')
    assert loc<=imp

U=read('underreporting'); assert len(U)==12
for r in U: ordered(r)
for c in anchors:
  for m in ['cases','deaths']:
    x={r['quantity']:r for r in U if r['country']==c and r['metric']==m}; assert len(x)==3
    maps={'median':'median','lo50':'hi50','hi50':'lo50','lo90':'hi90','hi90':'lo90'}
    for k,rk in maps.items():
      rr=num(x['reporting_rate'],rk)
      assert abs(num(x['underreporting_rate'],k)-(1-rr))<.0011
      assert abs(num(x['underreporting_factor'],k)-1/rr)<.011

D=read('future_underreporting'); assert len(D)==36
for r in D: ordered(r); assert 0<=num(r,'lo90')<=num(r,'hi90')<=1
for c in anchors:
  for m in ['cases','deaths']:
    x=[r for r in D if r['country']==c and r['metric']==m]; assert len(x)==9
    now=next(r for r in x if r['quantity']=='unreported_this_week')
    late=sorted([r for r in x if r['quantity']=='late_report_fraction'],key=lambda r:r['horizon'])
    still=sorted([r for r in x if r['quantity']=='still_unreported_fraction'],key=lambda r:r['horizon'])
    assert len(late)==len(still)==4
    for k in P:
      assert abs(num(now,k)-sum(num(r,k) for r in late)-num(still[-1],k))<.0011
      previous=num(now,k)
      for lr,sr in zip(late,still):
        assert abs(num(sr,k)-(previous-num(lr,k)))<.0011
        assert num(sr,k)<=previous+.000001; previous=num(sr,k)
print('All validation checks passed.')
