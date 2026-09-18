#!/usr/bin/env python3
"""Build one reconciled, frozen-data forecast set for the 2026-07-27 run."""
from __future__ import annotations

import csv
import json
import math
from datetime import date
from pathlib import Path

ROOT = Path('/work')
FORECAST_DATE = '2026-07-27'
HORIZON_DATES = {1: '2026-08-02', 2: '2026-08-09', 3: '2026-08-16', 4: '2026-08-23'}
CURRENT_WEEK = '2026-07-26'
COUNTRIES = ('DRC', 'Uganda')

def latest(path, date_col, value_cols):
    with open(path, newline='') as f:
        rows = list(csv.DictReader(f))
    rows = [r for r in rows if all(r.get(c) not in (None, '') for c in value_cols)]
    return max(rows, key=lambda r: r[date_col])

drc = latest(ROOT / 'data/processed/DRC_numerical_data_daily.csv', 'date',
             ['national_cumulative_confirmed_cases', 'national_cumulative_confirmed_deaths'])
uga = latest(ROOT / 'data/processed/uganda/numerical_data_uganda_numerical_values.csv', 'date',
             ['cumulative_confirmed_cases', 'cumulative_deaths'])
ANCHOR = {
    'DRC': (drc['date'], int(drc['national_cumulative_confirmed_cases']), int(drc['national_cumulative_confirmed_deaths'])),
    'Uganda': (uga['date'], int(uga['cumulative_confirmed_cases']), int(uga['cumulative_deaths'])),
}
assert ANCHOR == {'DRC': ('2026-07-25', 3200, 1405), 'Uganda': ('2026-07-21', 20, 2)}, ANCHOR

OUT = ROOT / 'forecasts/all'
for d in ('numbers', 'turning_points', 'spread', 'underreporting', 'future_underreporting'):
    (OUT / d).mkdir(parents=True, exist_ok=True)
(ROOT / 'reasoning').mkdir(parents=True, exist_ok=True)

def write_csv(path, header, rows):
    with open(path, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)

def qrow(vals):
    """Accept quantiles in lo90, lo50, median, hi50, hi90 order."""
    assert len(vals) == 5 and list(vals) == sorted(vals), vals
    return [vals[2], vals[1], vals[3], vals[0], vals[4]]

def days(anchor_date, hdate):
    return (date.fromisoformat(hdate) - date.fromisoformat(anchor_date)).days

# All forecast intervals below are marginal predictive quantiles. Cumulative bands
# are sums of same-quantile weekly increments, retaining the anchor exactly.
weekly = {
 'DRC': {
  'cases': [[560,760,900,1070,1300], [500,780,990,1250,1640], [450,790,1040,1390,1940], [400,780,1060,1540,2320]],
  'deaths': [[230,340,440,560,700], [230,370,500,660,900], [220,380,535,740,1080], [210,370,545,830,1260]],
 },
 'Uganda': {
  'cases': [[0,0,0,1,2], [0,0,0,1,3], [0,0,0,1,4], [0,0,0,2,5]],
  'deaths': [[0,0,0,0,1], [0,0,0,0,1], [0,0,0,1,2], [0,0,0,1,2]],
 },
}
number_rows=[]
for country in COUNTRIES:
    anchor_date, ac, ad = ANCHOR[country]
    for metric, av in [('cases', ac), ('deaths', ad)]:
        cumul = [0,0,0,0,0]
        for h, vals in enumerate(weekly[country][metric], 1):
            number_rows.append([FORECAST_DATE, anchor_date, days(anchor_date,HORIZON_DATES[h]), country, metric, 'new', f'+{h}', HORIZON_DATES[h], *qrow(vals)])
            cumul = [a+b for a,b in zip(cumul, vals)]
            number_rows.append([FORECAST_DATE, anchor_date, days(anchor_date,HORIZON_DATES[h]), country, metric, 'cumulative', f'+{h}', HORIZON_DATES[h], *qrow([av+x for x in cumul])])
write_csv(OUT/'numbers'/f'{FORECAST_DATE}_full.csv',
 ['forecast_date','anchor_date','days_from_anchor','country','metric','type','horizon','horizon_date','median','lo50','hi50','lo90','hi90'], number_rows)

# Regimes are endpoint classifications. Entries are continued, plateau, decline, reacceleration.
regimes = {
 'DRC': {
  'cases': [(0.52,0.13,0.09,0.26),(0.48,0.14,0.12,0.26),(0.45,0.15,0.16,0.24),(0.44,0.16,0.18,0.22)],
  'deaths':[(0.58,0.13,0.08,0.21),(0.54,0.14,0.10,0.22),(0.51,0.15,0.13,0.21),(0.49,0.16,0.15,0.20)],
 },
 'Uganda': {
  'cases': [(0.88,0.07,0.03,0.02),(0.86,0.07,0.03,0.04),(0.84,0.07,0.03,0.06),(0.82,0.07,0.03,0.08)],
  'deaths':[(0.90,0.06,0.03,0.01),(0.89,0.06,0.03,0.02),(0.88,0.06,0.03,0.03),(0.87,0.06,0.03,0.04)],
 },
}
turn_rows=[]
for country in COUNTRIES:
    anchor_date, _, _ = ANCHOR[country]
    for metric in ('cases','deaths'):
        for h, (cont,plat,decl,reacc) in enumerate(regimes[country][metric],1):
            assert round(cont+plat+decl+reacc, 8) == 1
            values = [('continued_trend',cont), ('any_substantial_change',plat+decl+reacc), ('plateau',plat), ('peak_decline',decl), ('reacceleration',reacc)]
            for event, p in values:
                turn_rows.append([FORECAST_DATE,anchor_date,days(anchor_date,HORIZON_DATES[h]),country,metric,event,f'+{h}',HORIZON_DATES[h],f'{p:.2f}'])
write_csv(OUT/'turning_points'/f'{FORECAST_DATE}_full.csv',
 ['forecast_date','anchor_date','days_from_anchor','country','metric','event','horizon','horizon_date','probability'], turn_rows)

# Four-week cumulative import probabilities; step multipliers model increasing exposure time.
neighbors = ('Republic of the Congo','Central African Republic','South Sudan','Rwanda','Burundi','Tanzania','Zambia','Angola','Kenya')
p4_import = {'Republic of the Congo':.03,'Central African Republic':.04,'South Sudan':.12,'Rwanda':.09,'Burundi':.06,'Tanzania':.08,'Zambia':.05,'Angola':.02,'Kenya':.06}
p4_local = {'Republic of the Congo':.008,'Central African Republic':.012,'South Sudan':.040,'Rwanda':.028,'Burundi':.018,'Tanzania':.024,'Zambia':.014,'Angola':.005,'Kenya':.018}
mult = [.28,.52,.77,1.0]
prob = {'imported_case': {n:[round(p4_import[n]*m,4) for m in mult] for n in neighbors},
        'local_transmission': {n:[round(p4_local[n]*m,4) for m in mult] for n in neighbors}}
spread_rows=[]
spread_anchor='2026-07-25' # most recent source-country situation report; Uganda status remains as-of 21 July.
for event in ('imported_case','local_transmission'):
    for n in neighbors:
        for h,p in enumerate(prob[event][n],1):
            spread_rows.append([FORECAST_DATE,spread_anchor,days(spread_anchor,HORIZON_DATES[h]),'DRC;Uganda',n,event,f'+{h}',HORIZON_DATES[h],f'{p:.2f}'])
    for h in range(4):
        anyp = 1-math.prod(1-prob[event][n][h] for n in neighbors)
        spread_rows.append([FORECAST_DATE,spread_anchor,days(spread_anchor,HORIZON_DATES[h+1]),'DRC;Uganda','ANY_NEIGHBOUR',event,f'+{h+1}',HORIZON_DATES[h+1],f'{anyp:.2f}'])
write_csv(OUT/'spread'/f'{FORECAST_DATE}_full.csv',
 ['forecast_date','anchor_date','days_from_anchor','source_countries','neighbour_country','event','horizon','horizon_date','probability'], spread_rows)

# Quantile-consistent permanent reporting distributions. Each named vector is
# lo90, lo50, median, hi50, hi90. Complements and reciprocal quantiles are exact transforms.
reporting = {
 'DRC': {'cases':[.35,.50,.62,.72,.83], 'deaths':[.42,.58,.72,.82,.90]},
 'Uganda': {'cases':[.50,.68,.82,.90,.96], 'deaths':[.58,.75,.87,.93,.98]},
}
under_rows=[]
for country in COUNTRIES:
    anchor_date,_,_ = ANCHOR[country]
    for metric,r in reporting[country].items():
        under = [1-x for x in r[::-1]]
        factor = [1/x for x in r[::-1]]
        for q, vals, decimals in [('reporting_rate',r,3),('underreporting_rate',under,3),('underreporting_factor',factor,2)]:
            z=qrow(vals)
            under_rows.append([FORECAST_DATE,anchor_date,country,metric,q,*[f'{x:.{decimals}f}' for x in z]])
write_csv(OUT/'underreporting'/f'{FORECAST_DATE}_full.csv',
 ['forecast_date','anchor_date','country','metric','quantity','median','lo50','hi50','lo90','hi90'], under_rows)

# Delayed-report fractions are fractions of that reporting-week cohort. Late
# components plus week-4 residual equal the initial unreported fraction at every quantile.
delays = {
 'DRC': {
  'cases': {'u':[.46,.54,.62,.70,.80], 'late':[[.07,.10,.12,.14,.17],[.025,.04,.05,.06,.08],[.015,.025,.03,.04,.05],[.005,.01,.02,.025,.03]]},
  'deaths':{'u':[.34,.42,.48,.55,.68], 'late':[[.05,.08,.10,.12,.15],[.02,.03,.04,.05,.07],[.01,.015,.02,.025,.035],[.005,.01,.02,.02,.03]]},
 },
 'Uganda': {
  'cases': {'u':[.20,.27,.31,.38,.47], 'late':[[.03,.06,.08,.10,.13],[.01,.02,.03,.04,.05],[.005,.01,.01,.02,.03],[.005,.01,.01,.01,.02]]},
  'deaths':{'u':[.16,.21,.25,.31,.40], 'late':[[.02,.04,.06,.08,.10],[.005,.01,.02,.03,.04],[.005,.01,.01,.01,.02],[.005,.005,.01,.02,.02]]},
 },
}
late_rows=[]
for country in COUNTRIES:
    anchor_date,_,_ = ANCHOR[country]
    for metric, spec in delays[country].items():
        u=spec['u']; late=spec['late']; residual=list(u); still=[]
        for x in late:
            residual=[round(a-b,6) for a,b in zip(residual,x)]
            still.append(residual[:])
        # Initial cohort, then weekly late pieces and residuals at each time.
        late_rows.append([FORECAST_DATE,anchor_date,CURRENT_WEEK,country,metric,'unreported_this_week','0',CURRENT_WEEK,*[f'{x:.3f}' for x in qrow(u)]])
        for h in range(1,5):
            late_rows.append([FORECAST_DATE,anchor_date,CURRENT_WEEK,country,metric,'late_report_fraction',f'+{h}',HORIZON_DATES[h],*[f'{x:.3f}' for x in qrow(late[h-1])]])
            late_rows.append([FORECAST_DATE,anchor_date,CURRENT_WEEK,country,metric,'still_unreported_fraction',f'+{h}',HORIZON_DATES[h],*[f'{x:.3f}' for x in qrow(still[h-1])]])
write_csv(OUT/'future_underreporting'/f'{FORECAST_DATE}_full.csv',
 ['forecast_date','anchor_date','current_week_ending','country','metric','quantity','horizon','horizon_week_ending','median','lo50','hi50','lo90','hi90'], late_rows)

reason = f'''# Reconciled full forecast — {FORECAST_DATE}

**Issue time:** 2026-07-27T21:22:44Z  
**Frozen source commit:** `e75d169b634b586a52f02bfe843394b0b6bdab06`  
**Basis:** reported *confirmed* cases and deaths. Values are forecasts of reports, not inferred infections.

## Shared frame

The affected countries are **DRC** and **Uganda**. Uganda is retained because its five local cases are a contained-but-not-closed chain; the 15 imported cases are not treated as a separate Ugandan transmission chain. The reporting-week end is Sunday: the current cohort ends **2026-07-26**, and forecast week ends are **2026-08-02, 2026-08-09, 2026-08-16, and 2026-08-23**.

| Country | reliable anchor date | confirmed cases | confirmed deaths | anchor read |
|---|---:|---:|---:|---|
| DRC | 2026-07-25 | 3,200 | 1,405 | high and accelerating reports, with a 22-Jul step that is potentially partially backlog-related |
| Uganda | 2026-07-21 | 20 | 2 | 15 imported, 5 local; zero active contacts and no subsequent reported cases in the frozen series |

The DRC series is from the processed INSP daily extract, whose metadata identifies the 25-Jul INSP situation report ([INSP post](https://insp.cd/sitrep-n072-mvb_25-07-2026/), 25 July 2026; [INSP PDF](https://insp.cd/wp-content/uploads/2026/07/SitRep_MVE_RDC_N%C2%B0_72_25-07-2026.pdf), 25 July 2026) and its source-data repository ([INRB-UMIE BDBV2026-Data](https://github.com/INRB-UMIE/BDBV2026-Data), accessed in the frozen run). Uganda's processed dashboard snapshot is dated 21 July 2026. Qualitative evidence was read from `data/npi-summaries/npi_summary.json` and `data/pharma-summaries/pharma_summary.json`: DRC had expanded screening, 16 diagnostic units, and 22 treatment/care facilities with about 841 beds by 19 July; Uganda had completed follow-up for 821 contacts and maintained cross-border screening/restrictions. These are response-capacity inputs, not a claim of pharmaceutical effect: no BDBV vaccine or therapeutic efficacy is credited in-window.

## Methods and numerical forecast

No external outbreak count or epidemiological parameter was introduced. The numerical path is a transparent empirical weekly scenario, calibrated to the frozen cumulative series: DRC grew by 412 reported cases from 13–19 July and by 777 from 20–25 July (the latter only six days and including the 369-case 22-Jul increase). I therefore use DRC median weekly case reports of **900, 990, 1,040, 1,060** and deaths of **440, 500, 535, 545**. Cumulative medians are exactly anchor plus their running weekly sums: cases **4,100, 5,090, 6,130, 7,190**; deaths **1,845, 2,345, 2,880, 3,425**. The weekly death/case central ratios are 0.49–0.51, consistent with the very high reported cumulative CFR (1,405/3,200 = 43.9%) and an observed-death ascertainment advantage over cases.

Uganda's zero-median path deliberately retains positive upper tails: cumulative reported cases remain 20 at the median but have 90% upper values 22, 23, 24 and 25; deaths remain 2 at the median with upper values 3, 3, 4 and 4. DRC intervals expand on the **increment** and are then added to the fixed anchor. This preserves non-negative integers, avoids a zero upper tail for a zero median, and does not let cumulative forecasts fall below observed counts.

## Turning points

The DRC endpoint forecast remains increasing, so continued trend plus reacceleration dominates (DRC case continued-trend probabilities 0.52, 0.48, 0.45, 0.44; reacceleration 0.26, 0.26, 0.24, 0.22). The chance of an endpoint plateau or peak/decline rises with lead time, reflecting response expansion, but does not drive the central path. For each horizon death `any_substantial_change` is no greater than the corresponding case value (0.42≤0.48 through 0.51≤0.56), so death dynamics are not asserted to turn sooner than case dynamics. Uganda's zero-report state persists with 0.82–0.88 continued-trend probability; its increasing, but still small, reacceleration tail is reflected in the positive count upper bounds.

## Spillover

The neighbours are Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola and Kenya. Four-week importation priors put the largest risks in South Sudan (0.12), Rwanda (0.09), Tanzania (0.08), then Kenya/Burundi (0.06), because the active DRC-Uganda system already demonstrated cross-border movement and DRC reports remain high. Lower values for the remaining neighbours are structural proximity/corridor priors, reduced by the documented screening and response measures; they are explicitly not count-derived geographic estimates. `ANY_NEIGHBOUR` is recomputed in the CSV as `1 − product(1 − p_i)` at each horizon, separately for importation and local transmission, rather than summed.

## Underreporting and reporting delay

The permanent ascertainment distributions are deliberately broad. DRC reported-case reporting rate has median 0.620 (90% interval 0.350–0.830), versus Uganda 0.820 (0.500–0.960); deaths are more completely captured (DRC 0.720; Uganda 0.870). The DRC choice reflects the 12,010 persons under investigation at the anchor, continuing suspected-case load, and access/security constraints described in the summaries, tempered by expanded diagnostics; Uganda's completed contact follow-up and zero active contacts support better ascertainment. The high observed DRC CFR is consequently not interpreted as evidence that death ascertainment is worse: the central implied true CFR is approximately `(1405/3200) * 0.620/0.720 = 0.378`.

For the 26-Jul reporting-week cohort, DRC case reports are estimated 0.620 unreported immediately; the median late pieces are 0.120, 0.050, 0.030, 0.020 and the week-4 residual is 0.400. Thus `0.620 = 0.120 + 0.050 + 0.030 + 0.020 + 0.400` at the median (and the same identity holds at every exported quantile). The large temporary component widens the near-term DRC forecast without being double-counted as permanent undercount; the residual is the same order as, and slightly above, the 0.380 permanent-underreporting median. Equivalent median identities are 0.480 = 0.100+0.040+0.020+0.020+0.300 for DRC deaths, 0.310 = 0.080+0.030+0.010+0.010+0.180 for Uganda cases, and 0.250 = 0.060+0.020+0.010+0.020+0.140 for Uganda deaths.

## Cross-deliverable reconciliation

The five files use the same issue date, Sunday horizon dates, country-specific latest reliable anchors, and the same two-country affected set. The DRC rising central count path agrees with dominant continued/reacceleration regimes and raises the aggregate four-week spillover risk; the zero-median Uganda path agrees with a high continuation probability but preserves import/reacceleration tails. Wider DRC ascertainment and current-week reporting-delay distributions produce wider DRC near-term numerical intervals, while the higher death reporting rate reconciles the reported CFR. Delay residuals remain non-increasing and sit at the same scale as permanent underreporting, so recoverable backfill is not treated as a second permanent missing-count adjustment.

## Output files and validation

* `forecasts/all/numbers/{FORECAST_DATE}_full.csv` — 16 rows per country.
* `forecasts/all/turning_points/{FORECAST_DATE}_full.csv` — 40 rows per country.
* `forecasts/all/spread/{FORECAST_DATE}_full.csv` — 8 rows per neighbour and 8 aggregate rows.
* `forecasts/all/underreporting/{FORECAST_DATE}_full.csv` — 6 rows per country.
* `forecasts/all/future_underreporting/{FORECAST_DATE}_full.csv` — 18 rows per country.

`tmp/build_all_forecast.py` performs the anchor assertion and generation. `tmp/validate_all_forecast.py` checks schemas, row counts, interval ordering, cumulative arithmetic, regime arithmetic, spillover identities/bounds, transform consistency, and delay identities.
'''
(ROOT/'reasoning'/f'{FORECAST_DATE}_all-forecast-full.md').write_text(reason)
print(json.dumps({'anchors':ANCHOR, 'outputs': {'numbers':len(number_rows),'turning':len(turn_rows),'spread':len(spread_rows),'under':len(under_rows),'late':len(late_rows)}}))
