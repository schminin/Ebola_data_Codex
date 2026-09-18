#!/usr/bin/env python3
"""Deterministic, data-anchored reconciled BDBV forecast set for 2026-08-03.

Uses the frozen repository only for outbreak figures.  Scenario values below are
an elicited reported-count fan, conditioned on the parsed anchors and the
evidence reviewed in the companion reasoning note.  The script also validates
all arithmetic identities required by the task.
"""
import csv
import math
from pathlib import Path

ROOT = Path('/work')
DATE = '2026-08-03'
OUT = ROOT / 'forecasts' / 'all'
ANCHORS = {
    'DRC': {'date': '2026-08-01', 'cases': 3748, 'deaths': 1657,
            'days': [8, 15, 22, 29]},
    'Uganda': {'date': '2026-07-28', 'cases': 20, 'deaths': 2,
               'days': [12, 19, 26, 33]},
}
H_DATES = ['2026-08-09', '2026-08-16', '2026-08-23', '2026-08-30']
CURRENT_WEEK = '2026-08-02'
Q = ('median', 'lo50', 'hi50', 'lo90', 'hi90')

# Each weekly fan is (median, lo50, hi50, lo90, hi90), in reported-confirmed units.
NEW = {
 'DRC': {
  'cases': [(1000,780,1280,550,1750),(1150,840,1550,500,2300),
            (1300,900,1850,450,3000),(1450,950,2200,400,3850)],
  'deaths':[(430,320,560,220,770),(500,370,680,220,990),
            (570,400,820,200,1300),(630,430,970,190,1660)]},
 'Uganda': {
  'cases': [(0,0,1,0,3),(0,0,1,0,5),(0,0,2,0,7),(0,0,2,0,10)],
  'deaths':[(0,0,1,0,1),(0,0,1,0,2),(0,0,1,0,3),(0,0,2,0,4)]}}

# Exclusive endpoint regimes: continued, reacceleration, plateau, peak/decline.
REGIMES = {
 'DRC': {
  'cases': [( .57,.20,.14,.09),( .52,.23,.14,.11),( .49,.25,.14,.12),( .46,.27,.14,.13)],
  'deaths':[( .62,.16,.14,.08),( .57,.19,.14,.10),( .54,.21,.14,.11),( .51,.23,.14,.12)]},
 'Uganda': {
  'cases': [( .67,.14,.13,.06),( .62,.17,.14,.07),( .58,.20,.14,.08),( .54,.23,.14,.09)],
  'deaths':[( .74,.10,.11,.05),( .70,.12,.12,.06),( .66,.14,.13,.07),( .62,.16,.14,.08)]}}

# Shared reporting-rate distributions (median, lo50, hi50, lo90, hi90).
REPORTING = {
 'DRC': {'cases': (.380,.300,.480,.200,.600), 'deaths': (.560,.460,.680,.320,.800)},
 'Uganda': {'cases': (.820,.740,.890,.620,.960), 'deaths': (.880,.820,.930,.720,.980)}}

# Probability paths for an imported confirmed case.  The corresponding local
# paths are elicited separately but constrained below each import path.
IMPORT = {
 'Republic of the Congo':[.010,.019,.028,.035], 'Central African Republic':[.035,.065,.095,.120],
 'South Sudan':[.090,.160,.220,.270], 'Rwanda':[.040,.075,.105,.130],
 'Burundi':[.035,.060,.085,.110], 'Tanzania':[.045,.080,.110,.140],
 'Zambia':[.025,.045,.065,.080], 'Angola':[.012,.022,.032,.040], 'Kenya':[.070,.130,.180,.220]}
LOCAL = {
 'Republic of the Congo':[.002,.004,.006,.008], 'Central African Republic':[.008,.014,.021,.027],
 'South Sudan':[.020,.040,.060,.075], 'Rwanda':[.009,.017,.025,.032],
 'Burundi':[.008,.014,.021,.027], 'Tanzania':[.010,.019,.028,.036],
 'Zambia':[.006,.010,.015,.019], 'Angola':[.003,.005,.007,.009], 'Kenya':[.015,.030,.045,.060]}

# (unreported_now, four incremental lates), each value carrying all five quantiles.
LATE = {
 'DRC': {
 'cases': ((.800,.700,.870,.550,.940), [(.055,.040,.070,.020,.100),(.030,.020,.040,.010,.045),(.020,.010,.030,.005,.030),(.015,.010,.020,.005,.025)]),
 'deaths':((.680,.560,.800,.400,.950), [(.070,.050,.100,.025,.140),(.040,.030,.060,.020,.090),(.030,.020,.040,.010,.060),(.030,.020,.040,.010,.050)])},
 'Uganda': {
 'cases': ((.250,.150,.400,.080,.600), [(.020,.010,.040,.005,.080),(.015,.010,.030,.005,.060),(.010,.005,.020,.003,.040),(.005,.005,.010,.002,.020)]),
 'deaths':((.180,.100,.300,.050,.500), [(.020,.010,.030,.003,.060),(.015,.005,.020,.002,.040),(.010,.003,.015,.001,.030),(.005,.002,.010,.001,.020)])}}

def write_csv(directory, header, rows):
    directory.mkdir(parents=True, exist_ok=True)
    p = directory / f'{DATE}_full.csv'
    if p.exists():
        i = 2
        while (directory / f'{DATE}_full_v{i}.csv').exists(): i += 1
        p = directory / f'{DATE}_full_v{i}.csv'
    with p.open('w', newline='') as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
    return p

def qc(fan):
    m,l50,h50,l90,h90 = fan
    assert 0 <= l90 <= l50 <= m <= h50 <= h90

def build_numbers():
    rows=[]
    for country in ANCHORS:
      a=ANCHORS[country]
      for metric in ('cases','deaths'):
        running=[0]*5
        for ix,fan in enumerate(NEW[country][metric]):
          qc(fan); running=[x+y for x,y in zip(running,fan)]
          h=f'+{ix+1}'
          base=[a[metric]]*5
          vals=[x+y for x,y in zip(base,running)]
          rows.append([DATE,a['date'],a['days'][ix],country,metric,'new',h,H_DATES[ix],*fan])
          rows.append([DATE,a['date'],a['days'][ix],country,metric,'cumulative',h,H_DATES[ix],*vals])
    return rows

def build_turning():
    rows=[]
    for c in ANCHORS:
      for metric in ('cases','deaths'):
       for i,(continued,reacc,plateau,decline) in enumerate(REGIMES[c][metric]):
        assert round(continued+reacc+plateau+decline,8)==1
        values={'continued_trend':continued,'any_substantial_change':reacc+plateau+decline,
                'plateau':plateau,'peak_decline':decline,'reacceleration':reacc}
        for ev,p in values.items():
          rows.append([DATE,ANCHORS[c]['date'],ANCHORS[c]['days'][i],c,metric,ev,f'+{i+1}',H_DATES[i],f'{p:.2f}'])
    return rows

def build_spread():
    rows=[]
    for event, table in [('imported_case',IMPORT),('local_transmission',LOCAL)]:
      agg=[]
      for i in range(4):
        agg.append(1-math.prod(1-table[n][i] for n in table))
      for n,path in list(table.items())+[('ANY_NEIGHBOUR',agg)]:
       for i,p in enumerate(path):
        rows.append([DATE,'2026-08-01',ANCHORS['DRC']['days'][i],'DRC;Uganda',n,event,f'+{i+1}',H_DATES[i],f'{p:.3f}'])
    return rows

def transform_rates(fan):
    m,l50,h50,l90,h90=fan
    under=(1-m,1-h50,1-l50,1-h90,1-l90)
    factor=(1/m,1/h50,1/l50,1/h90,1/l90)
    return under,factor

def build_under():
    rows=[]
    for c in ANCHORS:
      for metric in ('cases','deaths'):
        report=REPORTING[c][metric]; under,factor=transform_rates(report)
        for name,vals,dp in [('reporting_rate',report,3),('underreporting_rate',under,3),('underreporting_factor',factor,2)]:
          rows.append([DATE,ANCHORS[c]['date'],c,metric,name,*[f'{x:.{dp}f}' for x in vals]])
    return rows

def build_late():
    rows=[]
    for c in ANCHORS:
      for metric in ('cases','deaths'):
        unrep,lates=LATE[c][metric]
        rows.append([DATE,ANCHORS[c]['date'],CURRENT_WEEK,c,metric,'unreported_this_week','0',CURRENT_WEEK,*[f'{x:.3f}' for x in unrep]])
        residual=list(unrep)
        for i,late in enumerate(lates):
          residual=[round(x-y,3) for x,y in zip(residual,late)]
          qc(late); qc(residual)
          rows.append([DATE,ANCHORS[c]['date'],CURRENT_WEEK,c,metric,'late_report_fraction',f'+{i+1}',H_DATES[i],*[f'{x:.3f}' for x in late]])
          rows.append([DATE,ANCHORS[c]['date'],CURRENT_WEEK,c,metric,'still_unreported_fraction',f'+{i+1}',H_DATES[i],*[f'{x:.3f}' for x in residual]])
        assert residual == [round(x-sum(y[j] for y in lates),3) for j,x in enumerate(unrep)]
    return rows

def validate(nrows,trows,srows,urows,lrows):
    assert len(nrows)==32 and len(trows)==80 and len(srows)==80 and len(urows)==12 and len(lrows)==36
    for r in nrows: qc(tuple(map(float,r[-5:])))
    # Cumulative increment equality, exact in the integer data emitted.
    for c in ANCHORS:
      for metric in ('cases','deaths'):
        cr=[r for r in nrows if r[3]==c and r[4]==metric and r[5]=='cumulative']
        nr=[r for r in nrows if r[3]==c and r[4]==metric and r[5]=='new']
        run=[0]*5
        for a,b in zip(nr,cr):
          run=[x+int(y) for x,y in zip(run,a[-5:])]
          assert [ANCHORS[c][metric]+x for x in run] == list(map(int,b[-5:]))
    for c in ANCHORS:
      for metric in ('cases','deaths'):
        for i in range(4):
          r=[x for x in trows if x[3]==c and x[4]==metric and x[6]==f'+{i+1}']
          d={x[5]:float(x[-1]) for x in r}
          assert round(d['continued_trend']+d['any_substantial_change'],2)==1
          assert d['any_substantial_change']==round(d['plateau']+d['peak_decline']+d['reacceleration'],2)
          if metric=='deaths':
            case={x[5]:float(x[-1]) for x in trows if x[3]==c and x[4]=='cases' and x[6]==f'+{i+1}'}
            assert d['any_substantial_change'] <= case['any_substantial_change']
    for e,table in [('imported_case',IMPORT),('local_transmission',LOCAL)]:
      for n,p in table.items(): assert all(0<p[i]<=p[i+1]<1 for i in range(3))
    for n in IMPORT: assert all(LOCAL[n][i] <= IMPORT[n][i] for i in range(4))
    for event in ('imported_case','local_transmission'):
      for i in range(4):
        vals=[float(x[-1]) for x in srows if x[5]==event and x[4]!='ANY_NEIGHBOUR' and x[6]==f'+{i+1}']
        a=float([x[-1] for x in srows if x[5]==event and x[4]=='ANY_NEIGHBOUR' and x[6]==f'+{i+1}'][0])
        assert max(vals)<=a<=sum(vals)+1e-9
    for r in urows:
      vals=list(map(float,r[-5:])); qc(vals)
    for c in ANCHORS:
      for m in ('cases','deaths'):
        rr=[r for r in lrows if r[3]==c and r[4]==m]
        un=list(map(float,[r for r in rr if r[5]=='unreported_this_week'][0][-5:]))
        late=[list(map(float,r[-5:])) for r in rr if r[5]=='late_report_fraction']
        residual=[list(map(float,r[-5:])) for r in rr if r[5]=='still_unreported_fraction']
        assert [round(sum(x[i] for x in late)+residual[-1][i],3) for i in range(5)] == un
        for r in residual: qc(r)
        assert all(residual[j+1][i] <= residual[j][i] for j in range(3) for i in range(5))

n,t,s,u,l=build_numbers(),build_turning(),build_spread(),build_under(),build_late()
validate(n,t,s,u,l)
paths=[]
paths.append(write_csv(OUT/'numbers',['forecast_date','anchor_date','days_from_anchor','country','metric','type','horizon','horizon_date','median','lo50','hi50','lo90','hi90'],n))
paths.append(write_csv(OUT/'turning_points',['forecast_date','anchor_date','days_from_anchor','country','metric','event','horizon','horizon_date','probability'],t))
paths.append(write_csv(OUT/'spread',['forecast_date','anchor_date','days_from_anchor','source_countries','neighbour_country','event','horizon','horizon_date','probability'],s))
paths.append(write_csv(OUT/'underreporting',['forecast_date','anchor_date','country','metric','quantity','median','lo50','hi50','lo90','hi90'],u))
paths.append(write_csv(OUT/'future_underreporting',['forecast_date','anchor_date','current_week_ending','country','metric','quantity','horizon','horizon_week_ending','median','lo50','hi50','lo90','hi90'],l))
print('\n'.join(str(p) for p in paths))
