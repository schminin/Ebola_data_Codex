from __future__ import annotations
import csv, math
from datetime import date, timedelta
from pathlib import Path

ROOT=Path('/work'); ISSUE='2026-08-03'; OUT=ROOT/'forecasts'/'all'
Q=('median','lo50','hi50','lo90','hi90')
def last(path, fields):
    with open(path,newline='') as f: rows=list(csv.DictReader(f))
    r=max((x for x in rows if all(x.get(k) for k in fields)),key=lambda x:x['date'])
    return r['date'],[int(r[x]) for x in fields]
drcd,drc=last(ROOT/'data/processed/DRC_numerical_data_daily.csv',['national_cumulative_confirmed_cases','national_cumulative_confirmed_deaths'])
ugad,uga=last(ROOT/'data/processed/uganda/numerical_data_uganda_numerical_values.csv',['cumulative_confirmed_cases','cumulative_deaths'])
A={'DRC':(drcd,*drc),'Uganda':(ugad,*uga)}
assert A=={'DRC':('2026-08-01',3748,1657),'Uganda':('2026-07-28',20,2)}
idate=date.fromisoformat(ISSUE); H=[idate+timedelta(days=(6-idate.weekday())%7+7*i) for i in range(4)]
assert list(map(str,H))==['2026-08-09','2026-08-16','2026-08-23','2026-08-30']
def fr(c,h):
    ad=date.fromisoformat(A[c][0]); hd=H[h-1]
    return ISSUE,str(ad),(hd-ad).days,str(hd)
def emit(folder,fields,rows):
    d=OUT/folder; d.mkdir(parents=True,exist_ok=True); p=d/f'{ISSUE}_full.csv'; assert not p.exists(),p
    with open(p,'w',newline='') as f: w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)

W={'DRC':{'cases':[(600,450,800,250,1300),(600,400,850,200,1550),(650,375,950,175,1850),(700,350,1050,150,2200)],'deaths':[(270,180,360,100,550),(280,170,410,80,700),(285,165,450,70,820),(300,160,500,60,950)]},'Uganda':{'cases':[(0,0,1,0,3),(0,0,1,0,4),(0,0,1,0,5),(0,0,2,0,7)],'deaths':[(0,0,0,0,1),(0,0,0,0,1),(0,0,1,0,2),(0,0,1,0,2)]}}
nums=[]
for c in A:
  for m,idx in [('cases',1),('deaths',2)]:
    run=[0]*5
    for h,v in enumerate(W[c][m],1):
      run=[x+y for x,y in zip(run,v)]; fd,ad,days,hd=fr(c,h)
      for typ,x in [('new',v),('cumulative',tuple(A[c][idx]+z for z in run))]:
        med,l50,h50,l90,h90=x; nums.append(dict(forecast_date=fd,anchor_date=ad,days_from_anchor=days,country=c,metric=m,type=typ,horizon=f'+{h}',horizon_date=hd,median=med,lo50=l50,hi50=h50,lo90=l90,hi90=h90))
emit('numbers',['forecast_date','anchor_date','days_from_anchor','country','metric','type','horizon','horizon_date','median','lo50','hi50','lo90','hi90'],nums)

R={'DRC':{'cases':[(.51,.18,.15,.16),(.48,.20,.13,.19),(.45,.21,.14,.20),(.42,.21,.15,.22)],'deaths':[(.60,.16,.10,.14),(.55,.19,.11,.15),(.51,.21,.12,.16),(.48,.22,.13,.17)]},'Uganda':{'cases':[(.66,.11,.05,.18),(.62,.13,.05,.20),(.59,.15,.06,.20),(.55,.16,.06,.23)],'deaths':[(.76,.08,.04,.12),(.72,.10,.04,.14),(.68,.12,.05,.15),(.63,.14,.05,.18)]}}
tps=[]
for c in A:
  for m in ('cases','deaths'):
    for h,(cont,plat,decl,reac) in enumerate(R[c][m],1):
      fd,ad,days,hd=fr(c,h); es={'continued_trend':cont,'any_substantial_change':plat+decl+reac,'plateau':plat,'peak_decline':decl,'reacceleration':reac}
      for e,p in es.items(): tps.append(dict(forecast_date=fd,anchor_date=ad,days_from_anchor=days,country=c,metric=m,event=e,horizon=f'+{h}',horizon_date=hd,probability=f'{p:.2f}'))
emit('turning_points',['forecast_date','anchor_date','days_from_anchor','country','metric','event','horizon','horizon_date','probability'],tps)

N=['Republic of the Congo','Central African Republic','South Sudan','Rwanda','Burundi','Tanzania','Zambia','Angola','Kenya']
I={'Republic of the Congo':[.010,.020,.030,.040],'Central African Republic':[.008,.018,.030,.045],'South Sudan':[.035,.075,.115,.155],'Rwanda':[.035,.075,.120,.160],'Burundi':[.025,.055,.085,.115],'Tanzania':[.020,.045,.070,.100],'Zambia':[.010,.022,.035,.050],'Angola':[.005,.010,.017,.025],'Kenya':[.016,.035,.055,.080]}
L={'Republic of the Congo':[.005,.010,.015,.020],'Central African Republic':[.003,.006,.010,.015],'South Sudan':[.010,.022,.036,.052],'Rwanda':[.010,.023,.037,.053],'Burundi':[.007,.015,.025,.035],'Tanzania':[.006,.013,.021,.030],'Zambia':[.003,.007,.012,.018],'Angola':[.002,.004,.006,.009],'Kenya':[.005,.010,.017,.025]}
sp=[]
def asp(n,e,ps):
  for h,p in enumerate(ps,1):
    fd,ad,days,hd=fr('DRC',h);sp.append(dict(forecast_date=fd,anchor_date=ad,days_from_anchor=days,source_countries='DRC;Uganda',neighbour_country=n,event=e,horizon=f'+{h}',horizon_date=hd,probability=f'{p:.3f}'))
for n in N: asp(n,'imported_case',I[n]);asp(n,'local_transmission',L[n])
for e,M in [('imported_case',I),('local_transmission',L)]: asp('ANY_NEIGHBOUR',e,[1-math.prod(1-M[n][h] for n in N) for h in range(4)])
emit('spread',['forecast_date','anchor_date','days_from_anchor','source_countries','neighbour_country','event','horizon','horizon_date','probability'],sp)

RR={'DRC':{'cases':[.30,.48,.62,.76,.88],'deaths':[.42,.58,.72,.84,.93]},'Uganda':{'cases':[.58,.70,.82,.91,.97],'deaths':[.66,.77,.87,.94,.98]}}
def qr(x,d): return dict(median=f'{x[2]:.{d}f}',lo50=f'{x[1]:.{d}f}',hi50=f'{x[3]:.{d}f}',lo90=f'{x[0]:.{d}f}',hi90=f'{x[4]:.{d}f}')
un=[]
for c in A:
 for m,r in RR[c].items():
  for q,x,d in [('reporting_rate',r,3),('underreporting_rate',[1-r[4],1-r[3],1-r[2],1-r[1],1-r[0]],3),('underreporting_factor',[1/r[4],1/r[3],1/r[2],1/r[1],1/r[0]],2)]: un.append(dict(forecast_date=ISSUE,anchor_date=A[c][0],country=c,metric=m,quantity=q,**qr(x,d)))
emit('underreporting',['forecast_date','anchor_date','country','metric','quantity','median','lo50','hi50','lo90','hi90'],un)

D={'DRC':{'cases':([.50,.65,.78,.88,.95],[[.08,.12,.14,.17,.19],[.05,.08,.09,.11,.13],[.035,.055,.06,.075,.09],[.025,.035,.04,.05,.06]]),'deaths':([.45,.60,.74,.85,.93],[[.09,.14,.17,.20,.22],[.06,.09,.12,.14,.16],[.04,.06,.08,.095,.11],[.03,.04,.05,.055,.06]])},'Uganda':{'cases':([.30,.42,.55,.67,.78],[[.07,.10,.13,.16,.18],[.04,.07,.085,.10,.12],[.025,.04,.055,.06,.07],[.015,.025,.035,.04,.05]]),'deaths':([.25,.35,.46,.58,.70],[[.06,.08,.10,.12,.14],[.035,.055,.07,.085,.10],[.02,.03,.04,.05,.06],[.01,.02,.025,.03,.035]])}}
lr=[]; current='2026-08-02'
for c in A:
 for m,(u,incs) in D[c].items():
  lr.append(dict(forecast_date=ISSUE,anchor_date=A[c][0],current_week_ending=current,country=c,metric=m,quantity='unreported_this_week',horizon='0',horizon_week_ending=current,**qr(u,3)));res=u[:]
  for h,x in enumerate(incs,1):
   res=[a-b for a,b in zip(res,x)];wk=str(date.fromisoformat(current)+timedelta(days=7*h))
   for q,y in [('late_report_fraction',x),('still_unreported_fraction',res)]: lr.append(dict(forecast_date=ISSUE,anchor_date=A[c][0],current_week_ending=current,country=c,metric=m,quantity=q,horizon=f'+{h}',horizon_week_ending=wk,**qr(y,3)))
emit('future_underreporting',['forecast_date','anchor_date','current_week_ending','country','metric','quantity','horizon','horizon_week_ending','median','lo50','hi50','lo90','hi90'],lr)

def ordered(r): return float(r['lo90'])<=float(r['lo50'])<=float(r['median'])<=float(r['hi50'])<=float(r['hi90'])
assert len(nums)==32 and len(tps)==80 and len(sp)==80 and len(un)==12 and len(lr)==36
assert all(ordered(r) for r in nums+un+lr)
for c in A:
 for m in ('cases','deaths'):
  for h in range(1,5):
   z={r['event']:float(r['probability']) for r in tps if r['country']==c and r['metric']==m and r['horizon']==f'+{h}'};assert round(z['continued_trend']+z['any_substantial_change'],7)==1 and round(z['any_substantial_change']-z['plateau']-z['peak_decline']-z['reacceleration'],7)==0
   if m=='deaths': assert z['any_substantial_change']<=next(float(r['probability']) for r in tps if r['country']==c and r['metric']=='cases' and r['horizon']==f'+{h}' and r['event']=='any_substantial_change')
for n in N:
 for h in range(4): assert L[n][h]<=I[n][h]
for e in ('imported_case','local_transmission'):
 for h in range(4):
  ps=[float(r['probability']) for r in sp if r['event']==e and r['neighbour_country'] in N and r['horizon']==f'+{h+1}']; a=next(float(r['probability']) for r in sp if r['event']==e and r['neighbour_country']=='ANY_NEIGHBOUR' and r['horizon']==f'+{h+1}');assert max(ps)<=a<=sum(ps)
for c in A:
 for m in ('cases','deaths'):
  rs=[r for r in lr if r['country']==c and r['metric']==m]
  for q in Q:
   u=float(next(r[q] for r in rs if r['quantity']=='unreported_this_week')); inc=[float(next(r[q] for r in rs if r['quantity']=='late_report_fraction' and r['horizon']==f'+{h}')) for h in range(1,5)]; rem=[float(next(r[q] for r in rs if r['quantity']=='still_unreported_fraction' and r['horizon']==f'+{h}')) for h in range(1,5)];assert rem==sorted(rem,reverse=True) and abs(u-sum(inc)-rem[-1])<.002
print('validated',A)
