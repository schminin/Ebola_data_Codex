#!/usr/bin/env python3
"""Generate the 2026-09-15 population-level forecast artifacts from frozen inputs."""
from __future__ import annotations

import csv
from datetime import date
from math import prod
from pathlib import Path

ROOT = Path('/work')
ISSUE = '2026-09-15'
OUT = ROOT / 'forecasts' / 'all'
HORIZONS = [
    ('+1', '2026-09-20', 8), ('+2', '2026-09-27', 15),
    ('+3', '2026-10-04', 22), ('+4', '2026-10-11', 29),
]
ANCHORS = {'DRC': ('2026-09-12', 7200, 3475), 'Uganda': ('2026-07-28', 20, 2)}

def write_csv(folder, fields, rows):
    path = OUT / folder / f'{ISSUE}_full.csv'
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader(); writer.writerows(rows)
    return path

def bands(median, lo50, hi50, lo90, hi90):
    return dict(median=median, lo50=lo50, hi50=hi50, lo90=lo90, hi90=hi90)

# New reported confirmed notifications. Cumulative bands are constructed as the
# anchor plus the running sum at each displayed quantile.
NEW = {
    'DRC': {
        'cases': bands([600,620,640,660], [470,450,430,410], [730,800,870,960], [280,240,210,180], [980,1160,1360,1580]),
        'deaths': bands([300,310,320,330], [220,215,210,205], [375,410,445,490], [125,110,100,90], [520,620,740,880]),
    },
    'Uganda': {
        'cases': bands([0,0,0,0], [0,0,0,0], [1,1,2,2], [0,0,0,0], [2,3,4,5]),
        'deaths': bands([0,0,0,0], [0,0,0,0], [0,1,1,1], [0,0,0,0], [1,1,2,2]),
    },
}

number_rows=[]
for country, metrics in NEW.items():
    anchor_date, case_anchor, death_anchor = ANCHORS[country]
    offset = (date.fromisoformat(HORIZONS[0][1])-date.fromisoformat(anchor_date)).days
    for metric, q in metrics.items():
        anchor = case_anchor if metric == 'cases' else death_anchor
        running={key:0 for key in q}
        for i,(h,hd,_drc_days) in enumerate(HORIZONS):
            days=(date.fromisoformat(hd)-date.fromisoformat(anchor_date)).days
            vals={key:q[key][i] for key in q}
            number_rows.append(dict(forecast_date=ISSUE,anchor_date=anchor_date,days_from_anchor=days,country=country,metric=metric,type='new',horizon=h,horizon_date=hd,**vals))
            for key in q: running[key]+=q[key][i]
            cumulative={key:anchor+running[key] for key in q}
            number_rows.append(dict(forecast_date=ISSUE,anchor_date=anchor_date,days_from_anchor=days,country=country,metric=metric,type='cumulative',horizon=h,horizon_date=hd,**cumulative))
write_csv('numbers',['forecast_date','anchor_date','days_from_anchor','country','metric','type','horizon','horizon_date','median','lo50','hi50','lo90','hi90'],number_rows)

# Four exclusive endpoint regimes: [continued, plateau, peak_decline, reacceleration].
REGIMES={
 'DRC': {
   'cases': [[.54,.15,.09,.22],[.50,.17,.11,.22],[.48,.18,.12,.22],[.47,.18,.13,.22]],
   'deaths': [[.58,.15,.08,.19],[.55,.16,.10,.19],[.53,.17,.11,.19],[.52,.17,.12,.19]],
 },
 'Uganda': {
   'cases': [[.65,.20,.07,.08],[.62,.21,.08,.09],[.60,.21,.09,.10],[.58,.22,.09,.11]],
   'deaths': [[.75,.15,.04,.06],[.72,.16,.05,.07],[.70,.16,.06,.08],[.68,.17,.06,.09]],
 },
}
turn_rows=[]
for country, metrics in REGIMES.items():
    ad=ANCHORS[country][0]
    for metric, trajectories in metrics.items():
        for (h,hd,_), (cont,plat,peak,reacc) in zip(HORIZONS,trajectories):
            days=(date.fromisoformat(hd)-date.fromisoformat(ad)).days
            for event,p in [('continued_trend',cont),('any_substantial_change',1-cont),('plateau',plat),('peak_decline',peak),('reacceleration',reacc)]:
                turn_rows.append(dict(forecast_date=ISSUE,anchor_date=ad,days_from_anchor=days,country=country,metric=metric,event=event,horizon=h,horizon_date=hd,probability=f'{p:.2f}'))
write_csv('turning_points',['forecast_date','anchor_date','days_from_anchor','country','metric','event','horizon','horizon_date','probability'],turn_rows)

# Cumulative importation probabilities. The local-transmission probability is
# 40% of its imported-case counterpart, a conservative structural prior.
NEIGHBOURS=['Republic of the Congo','Central African Republic','South Sudan','Rwanda','Burundi','Tanzania','Zambia','Angola','Kenya']
P4={'Republic of the Congo':.030,'Central African Republic':.045,'South Sudan':.105,'Rwanda':.090,'Burundi':.075,'Tanzania':.085,'Zambia':.030,'Angola':.035,'Kenya':.070}
SCALES=[.28,.52,.76,1.0]
spread_rows=[]
per_h={}
for i,(h,hd,days) in enumerate(HORIZONS):
    vals={n:round(P4[n]*SCALES[i],3) for n in NEIGHBOURS}
    per_h[h]=vals
    for event,multiplier in [('imported_case',1.0),('local_transmission',.4)]:
        for n,p in vals.items():
            spread_rows.append(dict(forecast_date=ISSUE,anchor_date='2026-09-12',days_from_anchor=days,source_countries='DRC;Uganda',neighbour_country=n,event=event,horizon=h,horizon_date=hd,probability=f'{p*multiplier:.3f}'))
        anyp=1-prod(1-p*multiplier for p in vals.values())
        spread_rows.append(dict(forecast_date=ISSUE,anchor_date='2026-09-12',days_from_anchor=days,source_countries='DRC;Uganda',neighbour_country='ANY_NEIGHBOUR',event=event,horizon=h,horizon_date=hd,probability=f'{anyp:.3f}'))
write_csv('spread',['forecast_date','anchor_date','days_from_anchor','source_countries','neighbour_country','event','horizon','horizon_date','probability'],spread_rows)

# Each reporting-rate tuple is [median, lo50, hi50, lo90, hi90]. Complement
# and reciprocal are calculated from precisely the same displayed quantiles.
REPORTING={
 'DRC': {'cases':[.520,.350,.680,.180,.840], 'deaths':[.680,.520,.800,.320,.930]},
 'Uganda': {'cases':[.820,.650,.920,.430,.980], 'deaths':[.900,.740,.970,.550,.995]},
}
under_rows=[]
order=['median','lo50','hi50','lo90','hi90']
for country,metrics in REPORTING.items():
  ad=ANCHORS[country][0]
  for metric,arr in metrics.items():
    rr=dict(zip(order,arr))
    ur={'median':1-rr['median'],'lo50':1-rr['hi50'],'hi50':1-rr['lo50'],'lo90':1-rr['hi90'],'hi90':1-rr['lo90']}
    fac={'median':1/rr['median'],'lo50':1/rr['hi50'],'hi50':1/rr['lo50'],'lo90':1/rr['hi90'],'hi90':1/rr['lo90']}
    for quantity,values,decimals in [('reporting_rate',rr,3),('underreporting_rate',ur,3),('underreporting_factor',fac,2)]:
      row=dict(forecast_date=ISSUE,anchor_date=ad,country=country,metric=metric,quantity=quantity)
      row.update({k:f'{values[k]:.{decimals}f}' for k in order}); under_rows.append(row)
write_csv('underreporting',['forecast_date','anchor_date','country','metric','quantity','median','lo50','hi50','lo90','hi90'],under_rows)

# Fractional late-reporting distributions. Values are column-wise quantile paths;
# residuals are exactly unreported_this_week minus cumulative backfill.
LATE={
 'DRC': {
   'cases': {'week':'2026-09-13','u':[.620,.500,.720,.300,.860], 'late':[[.050,.035,.065,.020,.090],[.035,.025,.045,.015,.060],[.020,.015,.030,.010,.040],[.015,.010,.020,.005,.030]]},
   'deaths': {'week':'2026-09-13','u':[.550,.440,.650,.250,.780], 'late':[[.050,.035,.060,.020,.080],[.035,.025,.045,.015,.055],[.020,.015,.030,.010,.040],[.015,.010,.020,.005,.025]]},
 },
 'Uganda': {
   'cases': {'week':'2026-07-26','u':[.300,.180,.450,.080,.650], 'late':[[.030,.015,.050,.005,.090],[.020,.010,.035,.003,.065],[.015,.008,.025,.002,.045],[.015,.007,.020,.002,.030]]},
   'deaths': {'week':'2026-07-26','u':[.230,.120,.380,.040,.580], 'late':[[.030,.015,.045,.005,.080],[.020,.010,.030,.003,.055],[.015,.008,.020,.002,.035],[.015,.007,.018,.002,.025]]},
 },
}
late_rows=[]
for country,metrics in LATE.items():
  ad=ANCHORS[country][0]
  for metric,spec in metrics.items():
    cohort=date.fromisoformat(spec['week']); u=spec['u']; residual=u[:]
    def frac_row(quantity,h,week,values):
      return dict(forecast_date=ISSUE,anchor_date=ad,current_week_ending=spec['week'],country=country,metric=metric,quantity=quantity,horizon=h,horizon_week_ending=week,**{k:f'{v:.3f}' for k,v in zip(order,values)})
    late_rows.append(frac_row('unreported_this_week','0',spec['week'],u))
    for i,vals in enumerate(spec['late'],1):
      target=(cohort.fromordinal(cohort.toordinal()+7*i)).isoformat()
      late_rows.append(frac_row('late_report_fraction',f'+{i}',target,vals))
      residual=[round(a-b,3) for a,b in zip(residual,vals)]
      late_rows.append(frac_row('still_unreported_fraction',f'+{i}',target,residual))
write_csv('future_underreporting',['forecast_date','anchor_date','current_week_ending','country','metric','quantity','horizon','horizon_week_ending','median','lo50','hi50','lo90','hi90'],late_rows)
