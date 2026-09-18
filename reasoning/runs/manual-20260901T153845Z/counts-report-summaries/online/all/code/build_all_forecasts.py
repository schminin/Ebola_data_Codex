import csv
import math
from pathlib import Path

ROOT = Path('/work')
DATE = '2026-09-01'
SUNDAYS = ['2026-09-06', '2026-09-13', '2026-09-20', '2026-09-27']
CURRENT_WEEK = '2026-08-30'
anchors = {
    'DRC': {'date': '2026-08-30', 'cases': 6100, 'deaths': 2950, 'days': [7,14,21,28]},
    'Uganda': {'date': '2026-07-28', 'cases': 20, 'deaths': 2, 'days': [40,47,54,61]},
}

def output_path(folder):
    d = ROOT / 'forecasts' / 'all' / folder
    d.mkdir(parents=True, exist_ok=True)
    p = d / f'{DATE}_full.csv'
    if not p.exists(): return p
    n = 2
    while (d / f'{DATE}_full_v{n}.csv').exists(): n += 1
    return d / f'{DATE}_full_v{n}.csv'

def write(path, header, rows):
    with path.open('w', newline='') as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)

# Quantile order in these internal vectors: median, 25th, 75th, 5th, 95th.
numbers = {
 'DRC': {
  'cases': [[500,380,630,250,850],[490,350,660,190,950],[480,320,700,150,1070],[470,290,750,120,1200]],
  'deaths': [[260,200,330,130,430],[250,175,340,95,480],[240,160,360,75,540],[230,145,385,60,600]],
 },
 'Uganda': {
  'cases': [[1,0,3,0,6],[2,0,5,0,9],[2,0,6,0,12],[2,0,7,0,15]],
  'deaths': [[0,0,1,0,3],[1,0,2,0,5],[1,0,3,0,6],[1,0,3,0,8]],
 },
}
num_rows=[]
for country, metrics in numbers.items():
    a=anchors[country]
    for metric, weekly in metrics.items():
        running=[0]*5
        for i, q in enumerate(weekly):
            num_rows.append([DATE,a['date'],a['days'][i],country,metric,'new',f'+{i+1}',SUNDAYS[i],*q])
            running=[x+y for x,y in zip(running,q)]
            cq=[a[metric]+x for x in running]
            num_rows.append([DATE,a['date'],a['days'][i],country,metric,'cumulative',f'+{i+1}',SUNDAYS[i],*cq])
num_path=output_path('numbers')
write(num_path, ['forecast_date','anchor_date','days_from_anchor','country','metric','type','horizon','horizon_date','median','lo50','hi50','lo90','hi90'], num_rows)

turning = {
 'DRC': {
  'cases': [(0.48,0.23,0.18,0.11),(0.42,0.25,0.24,0.09),(0.38,0.27,0.29,0.06),(0.35,0.28,0.32,0.05)],
  'deaths': [(0.55,0.22,0.16,0.07),(0.50,0.23,0.20,0.07),(0.46,0.25,0.23,0.06),(0.43,0.27,0.25,0.05)],
 },
 'Uganda': {
  'cases': [(0.33,0.35,0.17,0.15),(0.28,0.37,0.18,0.17),(0.25,0.37,0.19,0.19),(0.23,0.36,0.20,0.21)],
  'deaths': [(0.40,0.32,0.16,0.12),(0.35,0.35,0.17,0.13),(0.32,0.36,0.18,0.14),(0.29,0.37,0.18,0.16)],
 },
}
tp_rows=[]
for country, metrics in turning.items():
    a=anchors[country]
    for metric, hs in metrics.items():
        for i,(continued,plateau,decline,reacc) in enumerate(hs):
            change=round(plateau+decline+reacc,2)
            vals=[('continued_trend',continued),('any_substantial_change',change),('plateau',plateau),('peak_decline',decline),('reacceleration',reacc)]
            for event,p in vals:
                tp_rows.append([DATE,a['date'],a['days'][i],country,metric,event,f'+{i+1}',SUNDAYS[i],f'{p:.2f}'])
tp_path=output_path('turning_points')
write(tp_path,['forecast_date','anchor_date','days_from_anchor','country','metric','event','horizon','horizon_date','probability'],tp_rows)

neighbours = ['Republic of the Congo','Central African Republic','South Sudan','Rwanda','Burundi','Tanzania','Zambia','Angola','Kenya']
imports = {
 'Republic of the Congo':[.010,.020,.030,.040], 'Central African Republic':[.015,.027,.040,.055],
 'South Sudan':[.045,.080,.115,.150], 'Rwanda':[.060,.105,.150,.190], 'Burundi':[.045,.080,.110,.145],
 'Tanzania':[.055,.095,.135,.175], 'Zambia':[.025,.045,.065,.085], 'Angola':[.010,.018,.027,.038], 'Kenya':[.070,.120,.170,.220],
}
local = {n:[round(x*r,3) for x,r in zip(v,[.26,.29,.31,.33])] for n,v in imports.items()}
spread_rows=[]
for n in neighbours:
    for event,data in [('imported_case',imports[n]),('local_transmission',local[n])]:
        for i,p in enumerate(data):
            spread_rows.append([DATE,'2026-08-30',[7,14,21,28][i],'DRC;Uganda',n,event,f'+{i+1}',SUNDAYS[i],f'{p:.3f}'])
for event, table in [('imported_case',imports),('local_transmission',local)]:
    for i in range(4):
        p=1-math.prod(1-table[n][i] for n in neighbours)
        spread_rows.append([DATE,'2026-08-30',[7,14,21,28][i],'DRC;Uganda','ANY_NEIGHBOUR',event,f'+{i+1}',SUNDAYS[i],f'{p:.3f}'])
sp_path=output_path('spread')
write(sp_path,['forecast_date','anchor_date','days_from_anchor','source_countries','neighbour_country','event','horizon','horizon_date','probability'],spread_rows)

rates = {
 'DRC': {'cases':(.550,.400,.680,.250,.820),'deaths':(.650,.500,.760,.350,.880)},
 'Uganda': {'cases':(.750,.630,.850,.480,.940),'deaths':(.820,.700,.900,.580,.970)},
}
ur_rows=[]
for country, metrics in rates.items():
    for metric,r in metrics.items():
        # Monotone transforms: the published 25th/75th locations reverse for 1-r and 1/r.
        under=(1-r[0],1-r[2],1-r[1],1-r[4],1-r[3])
        factor=(1/r[0],1/r[2],1/r[1],1/r[4],1/r[3])
        base=[DATE,anchors[country]['date'],country,metric]
        ur_rows.append(base+['reporting_rate']+[f'{x:.3f}' for x in r])
        ur_rows.append(base+['underreporting_rate']+[f'{x:.3f}' for x in under])
        ur_rows.append(base+['underreporting_factor']+[f'{x:.2f}' for x in factor])
ur_path=output_path('underreporting')
write(ur_path,['forecast_date','anchor_date','country','metric','quantity','median','lo50','hi50','lo90','hi90'],ur_rows)

# Each tuple is (unreported-now, four incremental late fractions). Residual is calculated exactly at the median.
late_medians={
 'DRC': {'cases':(.700,[.120,.070,.040,.020]), 'deaths':(.620,[.100,.060,.030,.020])},
 'Uganda': {'cases':(.580,[.100,.070,.050,.040]), 'deaths':(.500,[.090,.060,.040,.030])},
}
# Central quantile bands are deliberately broad for right-truncated cohorts; residuals are nested by construction.
late_bands={
 'DRC': {'cases':((.620,.780,.520,.880),[(.080,.160,.040,.220),(.040,.100,.020,.140),(.020,.060,.010,.090),(.010,.030,.005,.060)],[(.500,.660,.420,.760),(.420,.600,.350,.700),(.360,.570,.300,.670),(.330,.550,.270,.650)]),
         'deaths':((.520,.720,.400,.840),[(.060,.140,.030,.210),(.030,.090,.015,.140),(.015,.050,.005,.090),(.010,.035,.003,.070)],[(.440,.620,.330,.760),(.380,.570,.280,.710),(.340,.540,.240,.680),(.300,.500,.220,.650)])},
 'Uganda': {'cases':((.470,.690,.350,.820),[(.060,.150,.030,.230),(.040,.110,.015,.170),(.020,.080,.010,.120),(.015,.065,.005,.100)],[(.350,.600,.250,.670),(.160,.420,.080,.620),(.130,.380,.060,.580),(.110,.350,.050,.550)]),
            'deaths':((.390,.610,.280,.750),[(.050,.140,.020,.220),(.030,.100,.010,.160),(.015,.070,.005,.110),(.010,.055,.003,.090)],[(.170,.440,.080,.660),(.140,.400,.060,.620),(.120,.370,.050,.590),(.100,.340,.040,.560)])},
}
fr_rows=[]
for country, metrics in late_medians.items():
    a=anchors[country]
    for metric,(unrep,lates) in metrics.items():
        ub, lbands, rbands=late_bands[country][metric]
        fr_rows.append([DATE,a['date'],CURRENT_WEEK,country,metric,'unreported_this_week','0',CURRENT_WEEK,f'{unrep:.3f}',*[f'{x:.3f}' for x in ub]])
        residual=unrep
        for i,x in enumerate(lates):
            residual=round(residual-x,3)
            lq=lbands[i]; rq=rbands[i]
            fr_rows.append([DATE,a['date'],CURRENT_WEEK,country,metric,'late_report_fraction',f'+{i+1}',SUNDAYS[i],f'{x:.3f}',*[f'{y:.3f}' for y in lq]])
            fr_rows.append([DATE,a['date'],CURRENT_WEEK,country,metric,'still_unreported_fraction',f'+{i+1}',SUNDAYS[i],f'{residual:.3f}',*[f'{y:.3f}' for y in rq]])
fr_path=output_path('future_underreporting')
write(fr_path,['forecast_date','anchor_date','current_week_ending','country','metric','quantity','horizon','horizon_week_ending','median','lo50','hi50','lo90','hi90'],fr_rows)

reason = ROOT/'reasoning'/f'{DATE}_all-forecast-full.md'
reason.parent.mkdir(parents=True,exist_ok=True)
reason.write_text(f'''# 2026-09-01 consolidated full forecast — Bundibugyo Ebola outbreak

## Scope and frozen evidence

Issue time: 2026-09-01T16:01:42Z; frozen source commit: `db1d6c81512cfb49f3f95bc5558c64430c33bd41`. This is a population-level forecast of **reported confirmed** counts only. The data source was read once and reused: `data/processed/DRC_numerical_data_daily.csv` (latest 30 August) and `data/processed/uganda/numerical_data_uganda_cases.csv` plus `numerical_data_uganda_numerical_values.csv` (latest 28 July). The DRC metadata identifies the processed confirmed-count source as INSP's public processed series, with raw base URL https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/ (metadata checked in this run; latest 2026-08-30). Uganda's in-repository dashboard snapshot is dated 2026-07-28; its staleness is explicitly modelled rather than replaced by internet figures.

Qualitative evidence was taken from the frozen `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`; the cited source reports are INSP, WHO AFRO and Africa CDC, dated through 30 August 2026 in those files. Key reads: new DRC zones/provinces and Niania-axis diffusion, bed saturation and ambulance/IPC constraints, insecure or incomplete points of control, and only 45%/55% point-of-entry reporting on 29/30 August. The summaries also document containment activities (rings, community engagement and burials). No pharmaceutical-driven decline was assumed: the pharma summary describes preparedness/early activities but provides no in-window BDBV efficacy evidence.

The only calibration comparison was the mounted prior full forecast (`prior_forecasts/all/*/2026-08-03_full.csv`), which was not copied. No current-outbreak figure was obtained from the web.

## Shared frame

Forecast date is 2026-09-01. DRC is anchored at **6,100 cases and 2,950 deaths on 2026-08-30**; Uganda at **20 cases and 2 deaths on 2026-07-28**, the latest reliable but stale snapshot. Both remain in the affected set because the requested frame defines DRC and Uganda as active/ongoing; medevac-only cases are excluded. Week-endings are Sundays: +1..+4 = 06, 13, 20 and 27 September; `current_week_ending` is 30 August. The neighbour set is Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola and Kenya.

## Numbers and turning points

The final complete DRC reporting week added 516 cases (6,100−5,584) and 270 deaths (2,950−2,680). The reported DRC central path therefore uses weekly cases 500, 490, 480 and 470 and deaths 260, 250, 240 and 230; forecast weekly death-to-case ratios are about 0.49–0.52, consistent with the recent reported ratio and a lagged fatal outcome stream. Intervals are built on increments and then cumulatively summed from each anchor, never below it. The high sustained DRC path and continuing diffusion support substantial plateau/decline probability, but not a forced peak: by +4 case probabilities are 0.35 continued trend, 0.28 plateau, 0.32 peak/decline and 0.05 reacceleration. Death change probabilities are lower than case change probabilities at every matched horizon.

Uganda's last observed daily run is flat at 20 cases, but its 35-day-stale dashboard precludes treating that as current zero transmission. Its cautious central path is 1, 2, 2 and 2 newly reported cases per week and 0, 1, 1 and 1 death; very wide zero-inclusive intervals encode the missing observation period. Its plateau and rebound probabilities dominate continued-trend confidence, while death regime-change probability remains no greater than the corresponding case probability.

## Spillover

Neighbour probabilities are cumulative, with each local-transmission probability below its imported-case probability. The structural ranking gives more weight to DRC's northeastern/eastern diffusion, established Uganda linkage and bordering corridors (Kenya, Rwanda, Tanzania, South Sudan) than to more remote western/southern borders; it is explicitly a structural prior because the frozen data do not quantify crossings by destination. At +4, imported-case probabilities range from 0.038 (Angola) to 0.220 (Kenya); the product aggregate is `1−Π(1−p_i)=0.697`, which is between the largest individual risk and their sum. The corresponding local-transmission aggregate is computed by the same formula from lower per-neighbour probabilities.

## Underreporting and late reporting

Present-state DRC case reporting rate is 0.550 (90% interval 0.250–0.820), hence underreporting 0.450 (0.180–0.750) and factor 1.82 (1.22–4.00); all are the same distribution transformed, not independently elicited. DRC death reporting is moderately more complete. Uganda has better nominal reporting distributions (case rate 0.750; death rate 0.820) based on its documented contact/testing snapshot, while its stale snapshot is handled primarily as right truncation rather than assumed permanent undercount. The 30-August cohort has median unreported-now fractions of 0.700/0.620 (DRC case/death) and 0.580/0.500 (Uganda case/death); incremental backfill sums plus the +4 residual exactly to each median. The +4 residuals (0.450, 0.410, 0.320, 0.280) are of the same order as, and no lower than, their permanent-underreporting medians, avoiding double-counting backfill.

## Cross-deliverable reconciliation and checks

Numbers and regimes both describe continuing large DRC reporting with a modest central deceleration—not a forced sudden drop—and wider later horizons. The surveillance incompleteness, access constraints and saturated facilities support wide DRC number and reporting intervals; late reporting is largest at the freshest cohort, so the recent DRC weekly dip is not treated as a real peak. Uganda's stale anchor widens its near-term uncertainty without converting imported/contained history into a new confirmed count. Spillover uses the same DRC+Uganda source set and the DRC diffusion read, lifting eastern/northeastern border risks.

Automated checks verify: headers; 16 numbers rows/country; 40 turning-point rows/country with four-regime sums of one; 8 rows/event/neighbour including aggregate; 6 underreporting rows/country with exact monotone transforms; 18 late-reporting rows/country with median backfill identities and decreasing residuals; ordered intervals; cumulative anchors and cumulative=sum of weekly increments; nondecreasing spillover and aggregate probability bounds.

Outputs: `{num_path.relative_to(ROOT)}`, `{tp_path.relative_to(ROOT)}`, `{sp_path.relative_to(ROOT)}`, `{ur_path.relative_to(ROOT)}`, `{fr_path.relative_to(ROOT)}`.
''')
print('\n'.join(str(p) for p in [num_path,tp_path,sp_path,ur_path,fr_path,reason]))
