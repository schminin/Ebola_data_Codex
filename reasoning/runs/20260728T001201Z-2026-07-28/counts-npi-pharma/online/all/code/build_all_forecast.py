from __future__ import annotations

import csv
import math
from datetime import date
from pathlib import Path

ROOT = Path('/work')
ISSUE = '2026-07-28'
WEEKS = ['2026-08-02', '2026-08-09', '2026-08-16', '2026-08-23']
CURRENT_WEEK = '2026-07-26'
ANCHOR = {
    'DRC': {'date': '2026-07-25', 'cases': 3200, 'deaths': 1405},
    'Uganda': {'date': '2026-07-21', 'cases': 20, 'deaths': 2},
}
NEIGHBOURS = ['Republic of the Congo', 'Central African Republic', 'South Sudan',
              'Rwanda', 'Burundi', 'Tanzania', 'Zambia', 'Angola', 'Kenya']

def days(anchor, horizon):
    return (date.fromisoformat(horizon) - date.fromisoformat(anchor)).days

def outdir(name):
    p = ROOT / 'forecasts' / 'all' / name
    p.mkdir(parents=True, exist_ok=True)
    return p / f'{ISSUE}_full.csv'

def write(path, header, rows):
    with path.open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=header)
        writer.writeheader(); writer.writerows(rows)

# Values are [median, lo50, hi50, lo90, hi90].  DRC first horizon is eight
# days after its Saturday anchor; all later values are reporting-week totals.
weekly = {
 'DRC': {
  'cases': [[980,760,1220,550,1500],[1040,750,1370,480,1750],
            [1080,720,1480,420,2050],[1100,690,1580,360,2400]],
  'deaths': [[440,320,570,230,700],[480,330,650,220,850],
             [510,340,710,200,1000],[530,330,760,180,1100]],
 },
 'Uganda': {
  'cases': [[0,0,1,0,3],[0,0,2,0,5],[0,0,3,0,8],[0,0,4,0,12]],
  'deaths': [[0,0,1,0,2],[0,0,1,0,3],[0,0,1,0,4],[0,0,2,0,6]],
 }
}

num_rows=[]
for country, metrics in weekly.items():
  for metric, series in metrics.items():
    running=[0]*5
    for idx, vals in enumerate(series, 1):
      a=ANCHOR[country]
      common={'forecast_date':ISSUE,'anchor_date':a['date'],
              'days_from_anchor':days(a['date'], WEEKS[idx-1]),'country':country,
              'metric':metric,'horizon':f'+{idx}','horizon_date':WEEKS[idx-1]}
      num_rows.append({**common,'type':'new', **dict(zip(['median','lo50','hi50','lo90','hi90'], vals))})
      running=[x+y for x,y in zip(running, vals)]
      cum=[a[metric]+x for x in running]
      num_rows.append({**common,'type':'cumulative', **dict(zip(['median','lo50','hi50','lo90','hi90'], cum))})
write(outdir('numbers'), ['forecast_date','anchor_date','days_from_anchor','country','metric','type','horizon','horizon_date','median','lo50','hi50','lo90','hi90'], num_rows)

# Four mutually exclusive endpoint regimes: continued, reacceleration, plateau,
# peak/decline. any_substantial_change is their final three-way sum.
regime = {
 'DRC': {
  'cases': [[.55,.25,.12,.08],[.48,.28,.14,.10],[.44,.28,.16,.12],[.42,.26,.18,.14]],
  'deaths': [[.59,.24,.11,.06],[.53,.26,.13,.08],[.49,.26,.15,.10],[.46,.24,.17,.13]],
 },
 'Uganda': {
  'cases': [[.88,.06,.04,.02],[.85,.08,.05,.02],[.82,.10,.06,.02],[.80,.12,.06,.02]],
  'deaths': [[.92,.04,.03,.01],[.90,.06,.03,.01],[.88,.07,.04,.01],[.86,.08,.04,.02]],
 }}
turn_rows=[]
for country, metrics in regime.items():
 for metric, series in metrics.items():
  for i,(cont,reacc,plat,peak) in enumerate(series,1):
   a=ANCHOR[country]; base={'forecast_date':ISSUE,'anchor_date':a['date'], 'days_from_anchor':days(a['date'],WEEKS[i-1]),'country':country,'metric':metric,'horizon':f'+{i}','horizon_date':WEEKS[i-1]}
   vals={'continued_trend':cont,'any_substantial_change':reacc+plat+peak,'plateau':plat,'peak_decline':peak,'reacceleration':reacc}
   for event,p in vals.items(): turn_rows.append({**base,'event':event,'probability':f'{p:.2f}'})
write(outdir('turning_points'), ['forecast_date','anchor_date','days_from_anchor','country','metric','event','horizon','horizon_date','probability'], turn_rows)

# Cumulative per-neighbour event probabilities. Values are intentionally a
# judgemental proximity/corridor prior, conditional on the frozen outbreak read.
imports={
 'Republic of the Congo':[.005,.010,.015,.020], 'Central African Republic':[.010,.018,.027,.035],
 'South Sudan':[.035,.070,.105,.140], 'Rwanda':[.025,.050,.075,.100],
 'Burundi':[.018,.035,.052,.070], 'Tanzania':[.022,.045,.067,.090],
 'Zambia':[.009,.018,.027,.035], 'Angola':[.004,.008,.012,.015], 'Kenya':[.018,.035,.052,.070]}
local={
 'Republic of the Congo':[.002,.004,.006,.010], 'Central African Republic':[.003,.007,.011,.016],
 'South Sudan':[.010,.025,.040,.060], 'Rwanda':[.007,.017,.030,.045],
 'Burundi':[.005,.012,.020,.030], 'Tanzania':[.006,.015,.025,.038],
 'Zambia':[.002,.006,.010,.015], 'Angola':[.001,.003,.004,.006], 'Kenya':[.005,.012,.020,.030]}
spread_rows=[]
for event,table in [('imported_case',imports),('local_transmission',local)]:
 for n in NEIGHBOURS:
  for i,p in enumerate(table[n],1):
   spread_rows.append({'forecast_date':ISSUE,'anchor_date':'2026-07-25','days_from_anchor':days('2026-07-25',WEEKS[i-1]),'source_countries':'DRC;Uganda','neighbour_country':n,'event':event,'horizon':f'+{i}','horizon_date':WEEKS[i-1],'probability':f'{p:.3f}'})
 for i in range(4):
  p=1-math.prod(1-table[n][i] for n in NEIGHBOURS)
  spread_rows.append({'forecast_date':ISSUE,'anchor_date':'2026-07-25','days_from_anchor':days('2026-07-25',WEEKS[i]),'source_countries':'DRC;Uganda','neighbour_country':'ANY_NEIGHBOUR','event':event,'horizon':f'+{i+1}','horizon_date':WEEKS[i],'probability':f'{p:.3f}'})
write(outdir('spread'), ['forecast_date','anchor_date','days_from_anchor','source_countries','neighbour_country','event','horizon','horizon_date','probability'], spread_rows)

# For rate rows the endpoints below are transforms of the same reporting-rate
# distribution; reciprocal quantiles are reversed by monotonicity.
rates={
 'DRC': {'cases':[.620,.500,.730,.350,.830], 'deaths':[.720,.600,.810,.450,.900]},
 'Uganda': {'cases':[.820,.720,.890,.550,.960], 'deaths':[.870,.800,.930,.650,.980]},
}
under_rows=[]
for country, metrics in rates.items():
 for metric,r in metrics.items():
  med,l50,h50,l90,h90=r
  transformed={
   'reporting_rate':[med,l50,h50,l90,h90],
   'underreporting_rate':[1-med,1-h50,1-l50,1-h90,1-l90],
   'underreporting_factor':[1/med,1/h50,1/l50,1/h90,1/l90]}
  for quantity,v in transformed.items():
   fmt = (lambda x:f'{x:.2f}') if quantity=='underreporting_factor' else (lambda x:f'{x:.3f}')
   under_rows.append({'forecast_date':ISSUE,'anchor_date':ANCHOR[country]['date'],'country':country,'metric':metric,'quantity':quantity, **dict(zip(['median','lo50','hi50','lo90','hi90'],[fmt(x) for x in v]))})
write(outdir('underreporting'), ['forecast_date','anchor_date','country','metric','quantity','median','lo50','hi50','lo90','hi90'], under_rows)

# Each tuple consists of immediate unreported fraction plus four weekly late
# additions and the residual after week four, at [median, lo50, hi50, lo90, hi90].
delay={
 'DRC': {
  'cases': [[.640,.530,.750,.420,.850], [.120,.090,.150,.060,.180], [.060,.040,.080,.025,.100], [.030,.020,.040,.012,.055], [.020,.015,.025,.008,.035], [.410,.365,.455,.315,.480]],
  'deaths': [[.500,.400,.610,.300,.720], [.100,.075,.125,.050,.150], [.040,.030,.055,.020,.070], [.025,.018,.035,.012,.045], [.015,.012,.020,.008,.025], [.320,.265,.375,.210,.430]],},
 'Uganda': {
  'cases': [[.290,.220,.370,.160,.480], [.065,.055,.100,.040,.130], [.018,.018,.035,.012,.050], [.010,.009,.017,.006,.025], [.007,.006,.011,.004,.015], [.190,.132,.207,.098,.260]],
  'deaths': [[.220,.160,.290,.110,.380], [.050,.035,.070,.025,.090], [.015,.010,.025,.007,.035], [.005,.004,.008,.003,.012], [.003,.002,.005,.001,.008], [.147,.109,.182,.074,.235]],}}
delay_rows=[]
for country,metrics in delay.items():
 for metric, parts in metrics.items():
  a=ANCHOR[country]['date']; labels=['median','lo50','hi50','lo90','hi90']
  base={'forecast_date':ISSUE,'anchor_date':a,'current_week_ending':CURRENT_WEEK,'country':country,'metric':metric}
  delay_rows.append({**base,'quantity':'unreported_this_week','horizon':'0','horizon_week_ending':CURRENT_WEEK, **dict(zip(labels,[f'{x:.3f}' for x in parts[0]]))})
  residual=parts[0][:]
  for i in range(1,5):
   late=parts[i]
   residual=[x-y for x,y in zip(residual,late)]
   rowbase={**base,'horizon':f'+{i}','horizon_week_ending':WEEKS[i-1]}
   delay_rows.append({**rowbase,'quantity':'late_report_fraction', **dict(zip(labels,[f'{x:.3f}' for x in late]))})
   delay_rows.append({**rowbase,'quantity':'still_unreported_fraction', **dict(zip(labels,[f'{x:.3f}' for x in residual]))})
write(outdir('future_underreporting'), ['forecast_date','anchor_date','current_week_ending','country','metric','quantity','horizon','horizon_week_ending','median','lo50','hi50','lo90','hi90'], delay_rows)

print('wrote', len(num_rows), len(turn_rows), len(spread_rows), len(under_rows), len(delay_rows))
