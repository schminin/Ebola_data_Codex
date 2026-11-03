#!/usr/bin/env python3
"""Contract and coherence checks for the generated 2026-11-03 forecast set."""
import csv
from pathlib import Path

ROOT=Path('/work')
DATE='2026-11-03'
FILES={
 'numbers':ROOT/'forecasts/all/numbers/2026-11-03_full_v5.csv',
 'turning':ROOT/'forecasts/all/turning_points/2026-11-03_full_v5.csv',
 'spread':ROOT/'forecasts/all/spread/2026-11-03_full_v5.csv',
 'under':ROOT/'forecasts/all/underreporting/2026-11-03_full_v5.csv',
 'late':ROOT/'forecasts/all/future_underreporting/2026-11-03_full_v5.csv',
}
HEADERS={
 'numbers':['forecast_date','anchor_date','days_from_anchor','country','metric','type','horizon','horizon_date','lo90','lo80','lo70','lo60','lo50','lo40','lo30','lo20','lo10','median','hi10','hi20','hi30','hi40','hi50','hi60','hi70','hi80','hi90'],
 'turning':['forecast_date','anchor_date','days_from_anchor','country','metric','event','horizon','horizon_date','probability'],
 'spread':['forecast_date','anchor_date','source_countries','neighbour_country','event','horizon','horizon_date','probability'],
 'under':['forecast_date','anchor_date','country','metric','quantity','lo90','lo80','lo70','lo60','lo50','lo40','lo30','lo20','lo10','median','hi10','hi20','hi30','hi40','hi50','hi60','hi70','hi80','hi90'],
 'late':['forecast_date','anchor_date','current_week_ending','country','metric','quantity','horizon','horizon_week_ending','lo90','lo80','lo70','lo60','lo50','lo40','lo30','lo20','lo10','median','hi10','hi20','hi30','hi40','hi50','hi60','hi70','hi80','hi90'],
}

def read(kind):
    with FILES[kind].open(newline='') as f:
        rd=csv.DictReader(f)
        assert rd.fieldnames==HEADERS[kind], (kind,rd.fieldnames)
        return list(rd)

def nums(r): return [float(r[x]) for x in HEADERS['numbers'][8:]]
def qcheck(vals):
    assert all(vals[i]<=vals[i+1] for i in range(18)), vals

def main():
    n,t,s,u,l=[read(k) for k in FILES]
    assert [len(n),len(t),len(s),len(u),len(l)]==[16,40,80,6,18]
    for rows in [n,t,s,u,l]:
        assert all(r['forecast_date']==DATE for r in rows)
    assert len({r['anchor_date'] for r in n+t+s+u+l})==1
    assert {r['anchor_date'] for r in n+t+s+u+l}=={'2026-10-31'}
    nf={(r['horizon'],r['horizon_date'],r['days_from_anchor']) for r in n}
    tf={(r['horizon'],r['horizon_date'],r['days_from_anchor']) for r in t}
    sf={(r['horizon'],r['horizon_date']) for r in s}
    assert nf==tf
    assert {(h,d) for h,d,_ in nf}==sf
    assert {r['current_week_ending'] for r in l}=={'2026-11-01'}
    assert {(r['horizon'],r['horizon_week_ending']) for r in l if r['horizon']!='0'}=={(h,d) for h,d,_ in nf}
    # Numbers.
    assert {r['metric'] for r in n}=={'cases','deaths'}
    for r in n:
        qcheck(nums(r)); assert all(float(x)>=0 for x in nums(r))
    for metric in ['cases','deaths']:
        rows={ (r['type'],r['horizon']):r for r in n if r['metric']==metric }
        anchor=10467 if metric=='cases' else 5103
        for k in range(1,5):
            assert all(float(rows[('cumulative',f'+{k}')][q])>=anchor for q in HEADERS['numbers'][8:])
            if k>1:
                for q in HEADERS['numbers'][8:]: assert float(rows[('cumulative',f'+{k}')][q])>=float(rows[('cumulative',f'+{k-1}')][q])
            if k==1:
                for q in HEADERS['numbers'][8:]: assert float(rows[('cumulative','+1')][q])==anchor+float(rows[('new','+1')][q])
    # Turning points are classified from new counts, with exact displayed sums.
    for r in t: assert 0<=float(r['probability'])<=1
    for metric in ['cases','deaths']:
        for k in range(1,5):
            z={r['event']:float(r['probability']) for r in t if r['metric']==metric and r['horizon']==f'+{k}'}
            assert abs(z['continued_trend']+z['any_substantial_change']-1)<1e-9,z
            assert abs(z['any_substantial_change']-z['plateau']-z['peak_decline']-z['reacceleration'])<1e-9,z
    # Spread: monotone cumulative probabilities, local <= imported, ANY bounds.
    groups={}
    for r in s:
        groups[(r['neighbour_country'],r['event'])]=r
        assert 0<=float(r['probability'])<=1
    for country in sorted({r['neighbour_country'] for r in s}):
        for event in ['imported_case','local_transmission']:
            vals=[float(next(r['probability'] for r in s if r['neighbour_country']==country and r['event']==event and r['horizon']==f'+{k}')) for k in range(1,5)]
            assert vals==sorted(vals),(country,event,vals)
        for k in range(1,5):
            imp=float(next(r['probability'] for r in s if r['neighbour_country']==country and r['event']=='imported_case' and r['horizon']==f'+{k}'))
            loc=float(next(r['probability'] for r in s if r['neighbour_country']==country and r['event']=='local_transmission' and r['horizon']==f'+{k}'))
            assert loc<=imp+1e-9
    for event in ['imported_case','local_transmission']:
        for k in range(1,5):
            anyp=float(next(r['probability'] for r in s if r['neighbour_country']=='ANY_NEIGHBOUR' and r['event']==event and r['horizon']==f'+{k}'))
            ps=[float(next(r['probability'] for r in s if r['neighbour_country']==c and r['event']==event and r['horizon']==f'+{k}')) for c in sorted({r['neighbour_country'] for r in s if r['neighbour_country']!='ANY_NEIGHBOUR'})]
            assert max(ps)-.002<=anyp<=min(1,sum(ps)+.002),(event,k,anyp,max(ps),sum(ps))
    # Underreporting monotone transforms are visible in every quantile column.
    for r in u: qcheck([float(r[x]) for x in HEADERS['under'][5:]])
    for metric in ['cases','deaths']:
        rr=next(r for r in u if r['metric']==metric and r['quantity']=='reporting_rate')
        ur=next(r for r in u if r['metric']==metric and r['quantity']=='underreporting_rate')
        fac=next(r for r in u if r['metric']==metric and r['quantity']=='underreporting_factor')
        for i,x in enumerate(HEADERS['under'][5:]):
            assert abs(float(ur[x])-(1-float(rr[HEADERS['under'][5+18-i]])))<=.002
            assert abs(float(fac[x])-(1/float(rr[HEADERS['under'][5+18-i]])))<=.03
    # Late reporting: interval order, still-unreported decreases at each q,
    # and it is never above the horizon-0 unreported fraction.
    for r in l: qcheck([float(r[x]) for x in HEADERS['late'][8:]])
    for metric in ['cases','deaths']:
        u0=next(r for r in l if r['metric']==metric and r['quantity']=='unreported_this_week')
        for q in HEADERS['late'][8:]:
            prev=None
            for k in range(1,5):
                rr=next(r for r in l if r['metric']==metric and r['quantity']=='still_unreported_fraction' and r['horizon']==f'+{k}')
                v=float(rr[q]); assert v<=float(u0[q])+.001
                if prev is not None: assert v<=prev+.001
                prev=v
    print('PASS', {k:len(read(k)) for k in FILES})

if __name__=='__main__': main()
