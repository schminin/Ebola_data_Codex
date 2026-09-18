import csv, glob, math, os
from collections import defaultdict

base='forecasts/all'; fd='2026-09-08'
paths={k:glob.glob(f'{base}/{k}/{fd}_full*.csv') for k in ['numbers','turning_points','spread','underreporting','future_underreporting']}
for k,v in paths.items(): assert len(v)==1, (k,v)
def read(p):
    with open(p) as f: return list(csv.DictReader(f))
def nums(p): return {k:float(p[k]) for k in ['median','lo50','hi50','lo90','hi90']}
def check_interval(v): assert v['lo90']<=v['lo50']<=v['median']<=v['hi50']<=v['hi90'],v

n=read(paths['numbers'][0]); assert len(n)==32
for r in n:
    v=nums(r); check_interval(v)
for c in ['DRC','Uganda']:
    assert sum(1 for r in n if r['country']==c)==16
    for metric in ['cases','deaths']:
        rr=[r for r in n if r['country']==c and r['metric']==metric]
        prev= {'median':0,'lo50':0,'hi50':0,'lo90':0,'hi90':0}
        anchor=6604 if c=='DRC' and metric=='cases' else 3175 if c=='DRC' else 20 if metric=='cases' else 2
        for r in rr:
            if r['type']=='new':
                assert all(float(r[k])>=0 and float(r[k]).is_integer() for k in ['median','lo50','hi50','lo90','hi90'])
            else:
                v=nums(r); assert all(v[k]>=anchor for k in v)
                for k in prev: assert v[k]==anchor+prev[k]
            if r['type']=='new':
                for k in prev: prev[k]+=float(r[k])
print('numbers ok')

t=read(paths['turning_points'][0]); assert len(t)==80
for r in t: assert len(r['probability'].split('.')[-1])==2
for c in ['DRC','Uganda']:
    assert sum(1 for r in t if r['country']==c)==40
    for metric in ['cases','deaths']:
        for h in ['+1','+2','+3','+4']:
            x=[float(r['probability']) for r in t if r['country']==c and r['metric']==metric and r['horizon']==h]
            assert abs(x[0]+x[2]+x[3]+x[4]-1)<.011, (c,metric,h,x)
            assert abs(x[0]+x[1]-1)<.011
for c in ['DRC','Uganda']:
    for h in ['+1','+2','+3','+4']:
        case=next(float(r['probability']) for r in t if r['country']==c and r['metric']=='cases' and r['horizon']==h and r['event']=='any_substantial_change')
        death=next(float(r['probability']) for r in t if r['country']==c and r['metric']=='deaths' and r['horizon']==h and r['event']=='any_substantial_change')
        assert death<=case
print('turning points ok')

s=read(paths['spread'][0]); assert len(s)==80
for r in s: assert 0<float(r['probability'])<1
for event in ['imported_case','local_transmission']:
    for nbh in ['Republic of the Congo','Central African Republic','South Sudan','Rwanda','Burundi','Tanzania','Zambia','Angola','Kenya','ANY_NEIGHBOUR']:
        x=[float(r['probability']) for r in s if r['event']==event and r['neighbour_country']==nbh]
        assert x==sorted(x)
    for h in ['+1','+2','+3','+4']:
        vals=[float(r['probability']) for r in s if r['event']==event and r['horizon']==h and r['neighbour_country']!='ANY_NEIGHBOUR']
        anyp=float(next(r['probability'] for r in s if r['event']==event and r['horizon']==h and r['neighbour_country']=='ANY_NEIGHBOUR'))
        assert max(vals)-.001<=anyp<=sum(vals)+.001,(event,h,anyp,vals)
for h in ['+1','+2','+3','+4']:
    for nbh in ['Republic of the Congo','Central African Republic','South Sudan','Rwanda','Burundi','Tanzania','Zambia','Angola','Kenya','ANY_NEIGHBOUR']:
        i=float(next(r['probability'] for r in s if r['event']=='imported_case' and r['horizon']==h and r['neighbour_country']==nbh))
        l=float(next(r['probability'] for r in s if r['event']=='local_transmission' and r['horizon']==h and r['neighbour_country']==nbh))
        assert l<=i
print('spillover ok')

u=read(paths['underreporting'][0]); assert len(u)==12
for r in u: check_interval(nums(r))
for c in ['DRC','Uganda']: assert sum(1 for r in u if r['country']==c)==6
for metric in ['cases','deaths']:
    dr=max(float(r['median']) for r in u if r['country']=='DRC' and r['metric']==metric and r['quantity']=='underreporting_rate')
    ug=max(float(r['median']) for r in u if r['country']=='Uganda' and r['metric']==metric and r['quantity']=='underreporting_rate')
    assert ug<=dr
print('underreporting ok')

f=read(paths['future_underreporting'][0]); assert len(f)==36
for r in f: check_interval(nums(r)); assert 0<=float(r['lo90'])<=float(r['hi90'])<=1
for c in ['DRC','Uganda']:
    assert sum(1 for r in f if r['country']==c)==18
    for metric in ['cases','deaths']:
        urow=next(r for r in f if r['country']==c and r['metric']==metric and r['quantity']=='unreported_this_week')
        for k in ['median','lo50','hi50','lo90','hi90']:
            total=float(urow[k]); late=0
            prev=1
            for h in ['+1','+2','+3','+4']:
                lr=next(r for r in f if r['country']==c and r['metric']==metric and r['quantity']=='late_report_fraction' and r['horizon']==h)
                sr=next(r for r in f if r['country']==c and r['metric']==metric and r['quantity']=='still_unreported_fraction' and r['horizon']==h)
                late+=float(lr[k]); assert abs(float(sr[k])-(total-late))<.002
                assert float(sr[k])<=prev+.002; prev=float(sr[k])
print('late reporting ok')

# Shared frame column consistency for common frame fields.
common=[('numbers','anchor_date','horizon_date'),('turning_points','anchor_date','horizon_date'),('spread','anchor_date','horizon_date'),('future_underreporting','anchor_date','horizon_week_ending')]
print('paths',paths)

expected={
 'numbers':'forecast_date,anchor_date,days_from_anchor,country,metric,type,horizon,horizon_date,median,lo50,hi50,lo90,hi90',
 'turning_points':'forecast_date,anchor_date,days_from_anchor,country,metric,event,horizon,horizon_date,probability',
 'spread':'forecast_date,anchor_date,days_from_anchor,source_countries,neighbour_country,event,horizon,horizon_date,probability',
 'underreporting':'forecast_date,anchor_date,country,metric,quantity,median,lo50,hi50,lo90,hi90',
 'future_underreporting':'forecast_date,anchor_date,current_week_ending,country,metric,quantity,horizon,horizon_week_ending,median,lo50,hi50,lo90,hi90'}
for k,p in paths.items():
    with open(p[0]) as fh: assert fh.readline().strip()==expected[k]
print('headers ok')

# Applicable shared-frame fields agree exactly across deliverables.
for c in ['DRC','Uganda']:
    for h in ['+1','+2','+3','+4']:
        nr=next(r for r in n if r['country']==c and r['metric']=='cases' and r['type']=='new' and r['horizon']==h)
        tr=next(r for r in t if r['country']==c and r['metric']=='cases' and r['horizon']==h)
        assert nr['forecast_date']==tr['forecast_date']=='2026-09-08'
        assert nr['anchor_date']==tr['anchor_date']
        assert nr['days_from_anchor']==tr['days_from_anchor']
        assert nr['horizon_date']==tr['horizon_date']
        if c=='DRC':
            sr=next(r for r in s if r['neighbour_country']=='ANY_NEIGHBOUR' and r['event']=='imported_case' and r['horizon']==h)
            assert nr['forecast_date']==sr['forecast_date']
            assert nr['anchor_date']==sr['anchor_date']
            assert nr['days_from_anchor']==sr['days_from_anchor']
            assert nr['horizon_date']==sr['horizon_date']
print('shared frame ok')

expected={
 'numbers':'forecast_date,anchor_date,days_from_anchor,country,metric,type,horizon,horizon_date,median,lo50,hi50,lo90,hi90',
 'turning_points':'forecast_date,anchor_date,days_from_anchor,country,metric,event,horizon,horizon_date,probability',
 'spread':'forecast_date,anchor_date,days_from_anchor,source_countries,neighbour_country,event,horizon,horizon_date,probability',
 'underreporting':'forecast_date,anchor_date,country,metric,quantity,median,lo50,hi50,lo90,hi90',
 'future_underreporting':'forecast_date,anchor_date,current_week_ending,country,metric,quantity,horizon,horizon_week_ending,median,lo50,hi50,lo90,hi90'}
for k,p in paths.items():
    with open(p[0]) as fh: assert fh.readline().strip()==expected[k]
print('headers ok')

# Applicable shared-frame fields agree exactly across deliverables.
for c in ['DRC','Uganda']:
    for h in ['+1','+2','+3','+4']:
        nr=next(r for r in n if r['country']==c and r['metric']=='cases' and r['type']=='new' and r['horizon']==h)
        tr=next(r for r in t if r['country']==c and r['metric']=='cases' and r['horizon']==h)
        sr=next(r for r in s if r['neighbour_country']=='ANY_NEIGHBOUR' and r['event']=='imported_case' and r['horizon']==h)
        assert nr['forecast_date']==tr['forecast_date']==sr['forecast_date']=='2026-09-08'
        assert nr['anchor_date']==tr['anchor_date']==sr['anchor_date']
        assert nr['days_from_anchor']==tr['days_from_anchor']==sr['days_from_anchor']
        assert nr['horizon_date']==tr['horizon_date']==sr['horizon_date']
print('shared frame ok')
