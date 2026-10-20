"""Structural validator for the 2026-10-20 five-file forecast set."""
import csv, os

ROOT="/work/forecasts/all"; DATE="2026-10-20"
Q=["lo90","lo80","lo70","lo60","lo50","lo40","lo30","lo20","lo10","median","hi10","hi20","hi30","hi40","hi50","hi60","hi70","hi80","hi90"]
def read(kind):
    with open(os.path.join(ROOT,kind,DATE+"_full.csv"),newline="") as f:return list(csv.DictReader(f))
def f(row,key): return float(row[key])
def ordered(row):
    x=[f(row,k) for k in Q]; assert x==sorted(x), row
def main():
    n,t,s,u,l=map(read,["numbers","turning_points","spread","underreporting","future_underreporting"])
    assert len(n)==16 and len(t)==40 and len(s)==80 and len(u)==6 and len(l)==18
    nh=["forecast_date","anchor_date","days_from_anchor","country","metric","type","horizon","horizon_date"]+Q
    assert list(n[0])==nh
    assert list(t[0])==["forecast_date","anchor_date","days_from_anchor","country","metric","event","horizon","horizon_date","probability"]
    assert list(s[0])==["forecast_date","anchor_date","days_from_anchor","source_countries","neighbour_country","event","horizon","horizon_date","probability"]
    assert list(u[0])==["forecast_date","anchor_date","country","metric","quantity"]+Q
    assert list(l[0])==["forecast_date","anchor_date","current_week_ending","country","metric","quantity","horizon","horizon_week_ending"]+Q
    assert {(r['forecast_date'],r['anchor_date']) for r in n+t+s+u+l}=={(DATE,"2026-10-18")}
    frame={(r['horizon'],r['horizon_date'],r['days_from_anchor']) for r in n+t+s}; assert frame=={('+1','2026-10-25','7'),('+2','2026-11-01','14'),('+3','2026-11-08','21'),('+4','2026-11-15','28')}
    for r in n+u+l: ordered(r)
    for metric,anchor in [("cases",9552),("deaths",4602)]:
        ns=sorted([r for r in n if r['metric']==metric and r['type']=='new'],key=lambda r:r['horizon'])
        cs=sorted([r for r in n if r['metric']==metric and r['type']=='cumulative'],key=lambda r:r['horizon'])
        for k in Q: assert int(cs[0][k])==anchor+int(ns[0][k])
        for k in range(4): assert all(int(cs[k][z])>=anchor for z in Q)
        for k in range(3): assert all(int(cs[k+1][z])>=int(cs[k][z]) for z in Q)
    for metric in ["cases","deaths"]:
        for h in ["+1","+2","+3","+4"]:
            d={r['event']:f(r,'probability') for r in t if r['metric']==metric and r['horizon']==h}
            assert abs(d['continued_trend']+d['any_substantial_change']-1)<1e-8
            assert abs(d['any_substantial_change']-(d['plateau']+d['peak_decline']+d['reacceleration']))<1e-8
    countries=["Angola","Burundi","Central African Republic","Republic of the Congo","Rwanda","South Sudan","Tanzania","Uganda","Zambia"]
    for event in ["imported_case","local_transmission"]:
        for country in countries+["ANY_NEIGHBOUR"]:
            a=[f(r,'probability') for r in s if r['neighbour_country']==country and r['event']==event]
            assert a==sorted(a)
        for h in ["+1","+2","+3","+4"]:
            values=[f(r,'probability') for r in s if r['event']==event and r['horizon']==h and r['neighbour_country'] in countries]
            anyp=f(next(r for r in s if r['event']==event and r['horizon']==h and r['neighbour_country']=='ANY_NEIGHBOUR'),'probability')
            assert max(values)<=anyp<=min(1,sum(values))+1e-9
    for c in countries+["ANY_NEIGHBOUR"]:
        for h in ["+1","+2","+3","+4"]:
            imp=f(next(r for r in s if r['neighbour_country']==c and r['event']=='imported_case' and r['horizon']==h),'probability')
            loc=f(next(r for r in s if r['neighbour_country']==c and r['event']=='local_transmission' and r['horizon']==h),'probability')
            assert loc<=imp
    for metric in ["cases","deaths"]:
        rr=next(r for r in u if r['metric']==metric and r['quantity']=='reporting_rate')
        ur=next(r for r in u if r['metric']==metric and r['quantity']=='underreporting_rate')
        fac=next(r for r in u if r['metric']==metric and r['quantity']=='underreporting_factor')
        for a,b in zip(Q,reversed(Q)):
            assert abs(f(ur,a)-(1-f(rr,b)))<=.0011
            assert abs(f(fac,a)-1/f(rr,b))<=.011
        un=next(r for r in l if r['metric']==metric and r['quantity']=='unreported_this_week')
        still=sorted([r for r in l if r['metric']==metric and r['quantity']=='still_unreported_fraction'],key=lambda r:r['horizon'])
        for k in Q:
            v=[f(x,k) for x in still]; assert v==sorted(v,reverse=True) and v[0]<=f(un,k)
    print("all checks passed for 2026-10-20_full.csv")
if __name__=="__main__":main()
