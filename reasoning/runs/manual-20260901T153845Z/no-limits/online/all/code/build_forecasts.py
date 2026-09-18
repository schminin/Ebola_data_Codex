from pathlib import Path
import csv
from math import prod

ROOT = Path('/work')
FORECAST_DATE = '2026-09-01'
ANCHOR_DATE = '2026-08-23'
CURRENT_WEEK = '2026-08-30'
HORIZONS = [
    ('+1', '2026-09-06', 14),
    ('+2', '2026-09-13', 21),
    ('+3', '2026-09-20', 28),
    ('+4', '2026-09-27', 35),
]
COUNTRIES = ['Democratic Republic of the Congo', 'Uganda']
ANCHORS = {
    'Democratic Republic of the Congo': {'cases': 5584, 'deaths': 2680},
    'Uganda': {'cases': 20, 'deaths': 2},
}

def write_csv(relative, header, rows):
    path = ROOT / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)

# Each weekly tuple is median, lo50, hi50, lo90, hi90.
weekly = {
    'Democratic Republic of the Congo': {
        'cases': [(570,465,690,340,870),(580,440,735,300,980),(595,420,795,260,1100),(610,400,860,230,1230)],
        'deaths': [(295,240,360,175,445),(305,225,390,155,520),(317,215,430,135,600),(330,210,470,125,690)],
    },
    'Uganda': {
        'cases': [(0,0,1,0,3),(0,0,1,0,4),(0,0,2,0,5),(0,0,2,0,6)],
        'deaths': [(0,0,1,0,2),(0,0,1,0,2),(0,0,1,0,3),(0,0,1,0,3)],
    },
}

number_rows = []
for country in COUNTRIES:
    for metric in ('cases','deaths'):
        vals = weekly[country][metric]
        for i, (h, date, days) in enumerate(HORIZONS):
            number_rows.append([FORECAST_DATE, ANCHOR_DATE, days, country, metric, 'new', h, date, *vals[i]])
        # Quantiles are summed independently so the cumulative interval is a band on increments above the anchor.
        for i, (h, date, days) in enumerate(HORIZONS):
            running = [sum(v[q] for v in vals[:i+1]) + ANCHORS[country][metric] for q in range(5)]
            number_rows.append([FORECAST_DATE, ANCHOR_DATE, days, country, metric, 'cumulative', h, date, *running])
write_csv('forecasts/all/numbers/2026-09-01_full.csv',
          ['forecast_date','anchor_date','days_from_anchor','country','metric','type','horizon','horizon_date','median','lo50','hi50','lo90','hi90'], number_rows)

# Regime order: continued, plateau, peak/decline, reacceleration. Last three sum to any substantial change.
regimes = {
 'Democratic Republic of the Congo': {
  'cases':  [(0.60,0.12,0.10,0.18),(0.48,0.16,0.14,0.22),(0.40,0.18,0.18,0.24),(0.34,0.18,0.22,0.26)],
  'deaths': [(0.66,0.11,0.09,0.14),(0.54,0.15,0.12,0.19),(0.45,0.17,0.16,0.22),(0.40,0.17,0.20,0.23)],
 },
 'Uganda': {
  'cases':  [(0.62,0.18,0.03,0.17),(0.56,0.19,0.04,0.21),(0.50,0.18,0.05,0.27),(0.45,0.16,0.05,0.34)],
  'deaths': [(0.68,0.17,0.02,0.13),(0.61,0.18,0.02,0.19),(0.55,0.17,0.03,0.25),(0.50,0.15,0.03,0.32)],
 },
}
turn_rows=[]
for country in COUNTRIES:
    for metric in ('cases','deaths'):
        for i,(h,date,days) in enumerate(HORIZONS):
            cont,plateau,decline,reacc = regimes[country][metric][i]
            anychange=plateau+decline+reacc
            for event,p in [('continued_trend',cont),('any_substantial_change',anychange),('plateau',plateau),('peak_decline',decline),('reacceleration',reacc)]:
                turn_rows.append([FORECAST_DATE,ANCHOR_DATE,days,country,metric,event,h,date,f'{p:.2f}'])
write_csv('forecasts/all/turning_points/2026-09-01_full.csv',
          ['forecast_date','anchor_date','days_from_anchor','country','metric','event','horizon','horizon_date','probability'],turn_rows)

neighbours = ['Republic of the Congo','Central African Republic','South Sudan','Rwanda','Burundi','Tanzania','Zambia','Angola','Kenya']
imported = {
 'Republic of the Congo':[.070,.130,.210,.280], 'Central African Republic':[.100,.180,.280,.370],
 'South Sudan':[.180,.320,.450,.560], 'Rwanda':[.120,.210,.300,.390],
 'Burundi':[.080,.140,.210,.290], 'Tanzania':[.110,.200,.290,.380],
 'Zambia':[.060,.110,.170,.230], 'Angola':[.035,.065,.100,.140], 'Kenya':[.150,.260,.370,.480],
}
local = {
 'Republic of the Congo':[.008,.016,.028,.040], 'Central African Republic':[.025,.050,.080,.110],
 'South Sudan':[.070,.140,.220,.300], 'Rwanda':[.045,.090,.140,.190],
 'Burundi':[.030,.060,.100,.140], 'Tanzania':[.040,.080,.120,.170],
 'Zambia':[.020,.040,.065,.090], 'Angola':[.010,.020,.035,.050], 'Kenya':[.060,.120,.190,.260],
}
spread_rows=[]
for event, values in [('imported_case',imported),('local_transmission',local)]:
    for neighbour in neighbours:
        for i,(h,date,days) in enumerate(HORIZONS):
            spread_rows.append([FORECAST_DATE,ANCHOR_DATE,days,'Democratic Republic of the Congo;Uganda',neighbour,event,h,date,f'{values[neighbour][i]:.3f}'])
    for i,(h,date,days) in enumerate(HORIZONS):
        any_p=1-prod(1-values[n][i] for n in neighbours)
        spread_rows.append([FORECAST_DATE,ANCHOR_DATE,days,'Democratic Republic of the Congo;Uganda','ANY_NEIGHBOUR',event,h,date,f'{any_p:.3f}'])
write_csv('forecasts/all/spread/2026-09-01_full.csv',
          ['forecast_date','anchor_date','days_from_anchor','source_countries','neighbour_country','event','horizon','horizon_date','probability'],spread_rows)

# Reporting-rate quantiles are given in [median, lo50, hi50, lo90, hi90] order.
report_rates = {
 'Democratic Republic of the Congo': {
  'cases': [.34,.24,.45,.14,.62], 'deaths':[.47,.35,.59,.22,.74],
 },
 'Uganda': {
  'cases': [.82,.68,.91,.52,.97], 'deaths':[.86,.73,.94,.58,.98],
 },
}
under_rows=[]
for country in COUNTRIES:
    for metric in ('cases','deaths'):
        r=report_rates[country][metric]
        # Transform each same probability quantile; re-sort into reported lo/median/hi column order.
        u=[1-r[0], 1-r[2], 1-r[1], 1-r[4], 1-r[3]]
        f=[1/r[0], 1/r[2], 1/r[1], 1/r[4], 1/r[3]]
        for quantity, vals, decimals in [('reporting_rate',r,3),('underreporting_rate',u,3),('underreporting_factor',f,2)]:
            under_rows.append([FORECAST_DATE,ANCHOR_DATE,country,metric,quantity,*[f'{x:.{decimals}f}' for x in vals]])
write_csv('forecasts/all/underreporting/2026-09-01_full.csv',
          ['forecast_date','anchor_date','country','metric','quantity','median','lo50','hi50','lo90','hi90'],under_rows)

# q-order remains [median, lo50, hi50, lo90, hi90]. The residuals are constructed as u - cumulative late fractions at each quantile.
delay = {
 'Democratic Republic of the Congo': {
  'cases': {'u':[.420,.310,.540,.210,.670], 'late':[[.120,.085,.160,.055,.200],[.090,.065,.120,.040,.150],[.070,.045,.090,.030,.120],[.050,.035,.060,.025,.075]]},
  'deaths':{'u':[.360,.260,.470,.160,.600], 'late':[[.100,.070,.130,.040,.160],[.080,.055,.105,.035,.130],[.060,.040,.075,.025,.100],[.040,.030,.050,.020,.065]]},
 },
 'Uganda': {
  'cases': {'u':[.220,.130,.340,.060,.480], 'late':[[.070,.040,.110,.015,.160],[.050,.030,.080,.010,.120],[.040,.020,.060,.010,.090],[.030,.015,.040,.005,.060]]},
  'deaths':{'u':[.180,.100,.300,.040,.440], 'late':[[.055,.030,.090,.010,.145],[.045,.025,.070,.010,.105],[.035,.020,.055,.005,.080],[.025,.010,.035,.005,.050]]},
 },
}
future_rows=[]
for country in COUNTRIES:
    for metric in ('cases','deaths'):
        spec=delay[country][metric]
        future_rows.append([FORECAST_DATE,ANCHOR_DATE,CURRENT_WEEK,country,metric,'unreported_this_week',0,CURRENT_WEEK,*[f'{x:.3f}' for x in spec['u']]])
        cumulative_late=[0]*5
        for i,(h,date,_days) in enumerate(HORIZONS):
            lv=spec['late'][i]
            cumulative_late=[cumulative_late[q]+lv[q] for q in range(5)]
            residual=[spec['u'][q]-cumulative_late[q] for q in range(5)]
            future_rows.append([FORECAST_DATE,ANCHOR_DATE,CURRENT_WEEK,country,metric,'late_report_fraction',h,date,*[f'{x:.3f}' for x in lv]])
            future_rows.append([FORECAST_DATE,ANCHOR_DATE,CURRENT_WEEK,country,metric,'still_unreported_fraction',h,date,*[f'{x:.3f}' for x in residual]])
write_csv('forecasts/all/future_underreporting/2026-09-01_full.csv',
          ['forecast_date','anchor_date','current_week_ending','country','metric','quantity','horizon','horizon_week_ending','median','lo50','hi50','lo90','hi90'],future_rows)

# Operational validation.
assert len(number_rows)==32 and len(turn_rows)==80 and len(spread_rows)==80 and len(under_rows)==12 and len(future_rows)==36
for row in number_rows:
    vals=list(map(int,row[-5:]))
    assert vals[3] <= vals[1] <= vals[0] <= vals[2] <= vals[4]
for row in turn_rows:
    assert 0 < float(row[-1]) < 1
for row in spread_rows:
    assert 0 < float(row[-1]) < 1
for row in under_rows:
    vals=list(map(float,row[-5:]))
    assert vals[3] <= vals[1] <= vals[0] <= vals[2] <= vals[4]
for row in future_rows:
    vals=list(map(float,row[-5:]))
    assert vals[3] <= vals[1] <= vals[0] <= vals[2] <= vals[4]

reasoning = '''# Bundibugyo Ebola forecast — 2026-09-01

## Scope and frame

This is a population-level forecast of **reported confirmed counts**, reporting completeness and reporting delay. It contains no operational biological, clinical, laboratory, or response instructions. Forecast date is 2026-09-01. The common anchor is the most recent reliable weekly external situation-report date, Sunday 2026-08-23; forecast week endings are Sundays 2026-09-06, 13, 20 and 27 (14, 21, 28 and 35 days after anchor). For the delay nowcast, the latest completed reporting week ends 2026-08-30.

Affected countries are Democratic Republic of the Congo (DRC) and Uganda. The spillover set is the specified Step-2 land-border set excluding those affected countries. Medically evacuated cases are excluded from country incidence.

## Evidence and anchors

* WHO AFRO, [Weekly External Situation Report 15, data as of 23 August 2026](https://www.afro.who.int/countries/democratic-republic-congo/publication/ebola-bundibugyo-virus-disease-outbreak-democratic?form=FUNKUKTZPCK), reports DRC 5,584 confirmed cases and 2,680 deaths, with 563 cases and 302 deaths since the preceding report; it describes sustained transmission, high mortality, heterogeneous hotspot dynamics, and expansion to 57 health zones in six provinces. These are the DRC anchors.
* WHO, [Disease Outbreak News, 17 July 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON613), reports Uganda's 20 confirmed cases and two deaths, with no new cases since 21 June, and describes the chain as epidemiologically linked to DRC importation. No later accessible weekly report documented a change, so the Uganda anchor remains 20/2 and uncertainty grows rather than treating a missing update as zero incidence.
* WHO's [rapid risk assessment (6 June 2026)](https://cdn.who.int/media/docs/default-source/_sage-2026/who-rapid-risk-assessment-ebola-bundibugyo-virus-disease--democratic-republic-of-the-congo--uganda--and-countries-with-land-borders-adjoining-countries-with-documented-bdbv-detection-v3.pdf) rates DRC very high, Uganda and land-border countries high, cites cross-border mobility/trade/mining and variable readiness, and notes strengthened neighbour surveillance and points-of-entry measures. It supports the structural spillover prior and its wide uncertainty; it does not supply country-specific four-week probabilities.

## Methods

Numbers: DRC weekly reported cases continue near the latest 563-per-week level with modest median acceleration (570 to 610), but with broad asymmetric bands for heterogeneous transmission and surveillance/backlog effects. Death medians lag cases and use a recent reported death-to-case relationship of about 0.5–0.55, with broader late-horizon uncertainty. Cumulative quantiles equal the anchor plus independently accumulated weekly-increment quantiles, so all cumulative lower bounds remain at or above the anchor. Uganda medians remain zero for weekly incidence but retain increasing non-zero upper bounds because the chain is contained, not closed.

Turning points: regimes classify the **net endpoint** change, not any transient extrema. DRC's expansion gives reacceleration material probability, while heterogeneity and reporting artifacts support plateau/decline mass. Uganda has more continued contained-chain and plateau probability, but a growing reacceleration tail. At every country/horizon, death `any_substantial_change` is no greater than the corresponding case probability; `any_substantial_change` is exactly the sum of the three non-continuation regimes.

Spillover: country probabilities are structural priors conditioned on active DRC transmission, the realised DRC-to-Uganda importation precedent, corridor proximity to the eastern/northern transmission footprint, and reported cross-border preparedness. `local_transmission` is below `imported_case`; both are cumulative and strictly increase. `ANY_NEIGHBOUR` is computed as `1 - product(1 - p_i)` separately for each event/horizon.

Underreporting: DRC case reporting-rate intervals allow for the surveillance/backlog signals noted by WHO and heterogeneity/access constraints; deaths are assigned somewhat higher reporting completeness. Uganda reporting completeness is higher (and underreporting lower) given the compact, linked chain and enhanced surveillance, but remains below certainty. Underreporting rates and factors are exact monotone transforms of the same reporting-rate quantiles.

Late reporting: this is recoverable delay for the 2026-08-30 reporting-week cohort, deliberately distinct from permanent undercount. For each quantile, `unreported_this_week` equals the four incremental `late_report_fraction` values plus the +4 residual; residuals decline by horizon. DRC delay is wider than Uganda's, and cases are more right-truncated than deaths.

## Consistency checks

* Expected row counts: numbers 32, turning points 80, spread 80, underreporting 12, late-reporting 36.
* All shared anchor/date fields use 2026-08-23 and the same four Sunday horizons; all numeric intervals obey `lo90 <= lo50 <= median <= hi50 <= hi90`.
* Counts are non-negative integers. Spread probabilities are interior, local is below importation, and ANY_NEIGHBOUR was product-aggregated. Fractions/rates are bounded and all stated identities were constructed quantile-by-quantile.
'''
(ROOT/'reasoning').mkdir(exist_ok=True)
(ROOT/'reasoning/2026-09-01_all-forecast-full.md').write_text(reasoning)
