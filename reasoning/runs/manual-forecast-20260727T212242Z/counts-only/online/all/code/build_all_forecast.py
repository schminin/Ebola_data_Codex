from pathlib import Path
from datetime import date, timedelta
import csv, math

ROOT = Path('/work')
ISSUE = '2026-07-27'
ANCHOR = {'DRC': ('2026-07-25', 3200, 1405), 'Uganda': ('2026-07-21', 20, 2)}
H_DATES = ['2026-08-02', '2026-08-09', '2026-08-16', '2026-08-23']
CURRENT_WEEK = '2026-07-26'
QS = ['lo90', 'lo50', 'median', 'hi50', 'hi90']

def q(lo90, lo50, med, hi50, hi90):
    return dict(zip(QS, [lo90, lo50, med, hi50, hi90]))

# All inputs below are reported-confirmed forecasts. Quantiles are deliberately
# correlated across weekly increments so cumulative quantiles remain exact sums.
numbers = {
 'DRC': {
  'cases': [q(500,800,1050,1350,1800), q(400,800,1150,1500,2200), q(350,800,1200,1650,2600), q(300,750,1250,1750,3000)],
  'deaths':[q(160,280,410,500,750), q(180,320,480,620,950), q(220,360,530,720,1150), q(240,380,560,800,1300)]},
 'Uganda': {
  'cases': [q(0,0,1,2,5), q(0,0,1,2,6), q(0,0,1,3,8), q(0,0,1,3,10)],
  'deaths':[q(0,0,0,1,2), q(0,0,0,1,2), q(0,0,0,1,3), q(0,0,0,1,3)]}}

# Components sum to one: continued trend is the current endpoint regime;
# the other three form any_substantial_change.
tp_components = {
 'DRC': {
  'cases': [(0.58,0.12,0.10,0.20),(0.52,0.14,0.13,0.21),(0.48,0.16,0.16,0.20),(0.45,0.18,0.19,0.18)],
  'deaths':[(0.65,0.10,0.09,0.16),(0.59,0.12,0.12,0.17),(0.55,0.14,0.15,0.16),(0.52,0.16,0.17,0.15)]},
 'Uganda': {
  'cases': [(0.60,0.18,0.10,0.12),(0.55,0.20,0.10,0.15),(0.53,0.21,0.10,0.16),(0.52,0.22,0.10,0.16)],
  'deaths':[(0.68,0.14,0.08,0.10),(0.64,0.16,0.08,0.12),(0.62,0.17,0.08,0.13),(0.60,0.18,0.09,0.13)]}}

# reporting rate quantiles. Underreporting and factor are deterministic transforms
# with their quantile order reversed for monotone decreasing transformations.
reporting = {
 'DRC': {'cases':q(.300,.450,.580,.700,.820), 'deaths':q(.420,.580,.720,.820,.920)},
 'Uganda': {'cases':q(.520,.680,.780,.870,.950), 'deaths':q(.600,.750,.840,.910,.970)}}

# Late-reporting distributions, expressed as fractions of the cohort's true cases.
# Each entry has quantiles [lo90,lo50,median,hi50,hi90]. The residual is calculated,
# not separately elicited, preserving all quantile-wise accounting identities.
late_inputs = {
 'DRC': {
  'cases': {'u':q(.50,.65,.75,.85,.94), 'late':[q(.05,.08,.12,.15,.18),q(.03,.05,.08,.10,.12),q(.02,.03,.04,.05,.06),q(.01,.02,.03,.04,.05)]},
  'deaths':{'u':q(.45,.60,.70,.80,.90), 'late':[q(.05,.10,.14,.18,.22),q(.03,.07,.10,.13,.16),q(.02,.05,.07,.09,.11),q(.02,.03,.04,.05,.06)]}},
 'Uganda': {
  'cases': {'u':q(.35,.48,.60,.72,.85), 'late':[q(.08,.11,.15,.19,.23),q(.06,.08,.11,.14,.17),q(.04,.05,.07,.09,.11),q(.02,.04,.05,.06,.08)]},
  'deaths':{'u':q(.30,.44,.55,.67,.80), 'late':[q(.07,.10,.14,.17,.20),q(.06,.09,.12,.15,.18),q(.03,.05,.07,.09,.11),q(.02,.04,.05,.07,.09)]}}}

# Weekly cumulative importation probabilities. This is an elicited structural
# prior, tilted toward shared DRC/Uganda corridors and then reduced for readiness.
spill_import = {
 'Republic of the Congo':[.020,.035,.050,.065], 'Central African Republic':[.025,.045,.065,.085],
 'South Sudan':[.040,.070,.100,.135], 'Rwanda':[.055,.090,.130,.170],
 'Burundi':[.035,.060,.085,.115], 'Tanzania':[.030,.055,.080,.110],
 'Zambia':[.015,.025,.040,.055], 'Angola':[.012,.022,.035,.050], 'Kenya':[.020,.040,.060,.085]}
local_fraction = {'Republic of the Congo':.32,'Central African Republic':.32,'South Sudan':.37,'Rwanda':.34,'Burundi':.33,'Tanzania':.34,'Zambia':.30,'Angola':.30,'Kenya':.34}
NEIGHBOURS = list(spill_import)

def dirs():
    for x in ['numbers','turning_points','spread','underreporting','future_underreporting']:
        (ROOT/'forecasts'/'all'/x).mkdir(parents=True, exist_ok=True)
    (ROOT/'reasoning').mkdir(parents=True, exist_ok=True)

def path(folder):
    base = ROOT/'forecasts'/'all'/folder/f'{ISSUE}_full.csv'
    if not base.exists(): return base
    i=2
    while True:
        p=ROOT/'forecasts'/'all'/folder/f'{ISSUE}_full_v{i}.csv'
        if not p.exists(): return p
        i+=1

def days(country, k):
    return (date.fromisoformat(H_DATES[k])-date.fromisoformat(ANCHOR[country][0])).days

def write_csv(p, header, rows):
    with p.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=header); w.writeheader(); w.writerows(rows)

def fmt_num(v): return str(int(v))
def fmt_rate(v): return f'{v:.3f}'
def fmt_prob(v): return f'{v:.2f}'

def build_numbers():
    rows=[]
    for country, ms in numbers.items():
        ad, ac, adth = ANCHOR[country]
        for metric, ws in ms.items():
            anchor = ac if metric=='cases' else adth
            running={z:0 for z in QS}
            for k, inc in enumerate(ws):
                base={'forecast_date':ISSUE,'anchor_date':ad,'days_from_anchor':days(country,k),'country':country,'metric':metric,'horizon':f'+{k+1}','horizon_date':H_DATES[k]}
                rows.append({**base,'type':'new', **{z:fmt_num(inc[z]) for z in ['median','lo50','hi50','lo90','hi90']}})
                for z in QS: running[z]+=inc[z]
                cum={z:anchor+running[z] for z in QS}
                rows.append({**base,'type':'cumulative', **{z:fmt_num(cum[z]) for z in ['median','lo50','hi50','lo90','hi90']}})
    write_csv(path('numbers'),['forecast_date','anchor_date','days_from_anchor','country','metric','type','horizon','horizon_date','median','lo50','hi50','lo90','hi90'],rows)
    return rows

def build_tp():
    rows=[]
    for country, ms in tp_components.items():
        ad=ANCHOR[country][0]
        for metric, vals in ms.items():
            for k,(continued,plateau,decline,reacc) in enumerate(vals):
                values={'continued_trend':continued,'plateau':plateau,'peak_decline':decline,'reacceleration':reacc,'any_substantial_change':plateau+decline+reacc}
                for ev,p in values.items(): rows.append({'forecast_date':ISSUE,'anchor_date':ad,'days_from_anchor':days(country,k),'country':country,'metric':metric,'event':ev,'horizon':f'+{k+1}','horizon_date':H_DATES[k],'probability':fmt_prob(p)})
    write_csv(path('turning_points'),['forecast_date','anchor_date','days_from_anchor','country','metric','event','horizon','horizon_date','probability'],rows)
    return rows

def build_spread():
    rows=[]; sources='DRC;Uganda'
    for event in ['imported_case','local_transmission']:
        by_country={}
        for n, imp in spill_import.items():
            # CSV probabilities are reported to two decimals; retain a 0.01
            # lower displayed local-risk floor rather than emitting a misleading
            # 0.00 for a rare-but-not-impossible imported-chain event.
            vals=imp if event=='imported_case' else [max(.006, x*local_fraction[n]) for x in imp]
            by_country[n]=vals
            for k,val in enumerate(vals): rows.append({'forecast_date':ISSUE,'anchor_date':'2026-07-25','days_from_anchor':days('DRC',k),'source_countries':sources,'neighbour_country':n,'event':event,'horizon':f'+{k+1}','horizon_date':H_DATES[k],'probability':fmt_prob(val)})
        for k in range(4):
            aggregate=1-math.prod(1-by_country[n][k] for n in NEIGHBOURS)
            rows.append({'forecast_date':ISSUE,'anchor_date':'2026-07-25','days_from_anchor':days('DRC',k),'source_countries':sources,'neighbour_country':'ANY_NEIGHBOUR','event':event,'horizon':f'+{k+1}','horizon_date':H_DATES[k],'probability':fmt_prob(aggregate)})
    write_csv(path('spread'),['forecast_date','anchor_date','days_from_anchor','source_countries','neighbour_country','event','horizon','horizon_date','probability'],rows)
    return rows

def build_under():
    rows=[]
    for country, ms in reporting.items():
        ad=ANCHOR[country][0]
        for metric, r in ms.items():
            under={z:1-r[z] for z in QS}
            factor={z:1/r[z] for z in QS}
            # reverse quantile mapping for 1-r and 1/r
            quantities={'reporting_rate':r,
                        'underreporting_rate':{'lo90':under['hi90'],'lo50':under['hi50'],'median':under['median'],'hi50':under['lo50'],'hi90':under['lo90']},
                        'underreporting_factor':{'lo90':factor['hi90'],'lo50':factor['hi50'],'median':factor['median'],'hi50':factor['lo50'],'hi90':factor['lo90']}}
            for name,vals in quantities.items():
                places=2 if name=='underreporting_factor' else 3
                form=lambda x: f'{x:.{places}f}'
                rows.append({'forecast_date':ISSUE,'anchor_date':ad,'country':country,'metric':metric,'quantity':name,**{z:form(vals[z]) for z in ['median','lo50','hi50','lo90','hi90']}})
    write_csv(path('underreporting'),['forecast_date','anchor_date','country','metric','quantity','median','lo50','hi50','lo90','hi90'],rows)
    return rows

def build_late():
    rows=[]
    for country,ms in late_inputs.items():
        ad=ANCHOR[country][0]
        for metric,x in ms.items():
            u=x['u']; late=x['late']; residual={z:u[z] for z in QS}
            rows.append({'forecast_date':ISSUE,'anchor_date':ad,'current_week_ending':CURRENT_WEEK,'country':country,'metric':metric,'quantity':'unreported_this_week','horizon':'0','horizon_week_ending':CURRENT_WEEK,**{z:fmt_rate(u[z]) for z in ['median','lo50','hi50','lo90','hi90']}})
            for k,v in enumerate(late):
                for z in QS: residual[z]-=v[z]
                hdate=H_DATES[k]
                base={'forecast_date':ISSUE,'anchor_date':ad,'current_week_ending':CURRENT_WEEK,'country':country,'metric':metric,'horizon':f'+{k+1}','horizon_week_ending':hdate}
                rows.append({**base,'quantity':'late_report_fraction',**{z:fmt_rate(v[z]) for z in ['median','lo50','hi50','lo90','hi90']}})
                rows.append({**base,'quantity':'still_unreported_fraction',**{z:fmt_rate(residual[z]) for z in ['median','lo50','hi50','lo90','hi90']}})
    write_csv(path('future_underreporting'),['forecast_date','anchor_date','current_week_ending','country','metric','quantity','horizon','horizon_week_ending','median','lo50','hi50','lo90','hi90'],rows)
    return rows

def ordered(row):
    a=[float(row[x]) for x in ['lo90','lo50','median','hi50','hi90']]
    return a==sorted(a)

def validate(nrows,trows,srows,urows,lrows):
    assert len(nrows)==32 and len(trows)==80 and len(srows)==80 and len(urows)==12 and len(lrows)==36
    assert all(ordered(x) for x in nrows+urows+lrows)
    # Cumulative numbers are exactly anchor + all weekly increments at each quantile.
    for country in ANCHOR:
        for metric in ['cases','deaths']:
            inc=[r for r in nrows if r['country']==country and r['metric']==metric and r['type']=='new']
            cum=[r for r in nrows if r['country']==country and r['metric']==metric and r['type']=='cumulative']
            anchor=ANCHOR[country][1 if metric=='cases' else 2]
            for z in ['lo90','lo50','median','hi50','hi90']:
                run=0
                for a,b in zip(inc,cum): run+=int(a[z]); assert int(b[z])==anchor+run
    for country in ANCHOR:
        for metric in ['cases','deaths']:
            for k in range(4):
                rr=[r for r in trows if r['country']==country and r['metric']==metric and r['horizon']==f'+{k+1}']
                d={r['event']:float(r['probability']) for r in rr}
                assert len(rr)==5 and abs(d['continued_trend']+d['any_substantial_change']-1)<1e-8
                assert abs(d['any_substantial_change']-(d['plateau']+d['peak_decline']+d['reacceleration']))<1e-8
                if metric=='deaths':
                    dc=d['any_substantial_change']; cc={r['event']:float(r['probability']) for r in trows if r['country']==country and r['metric']=='cases' and r['horizon']==f'+{k+1}'}['any_substantial_change']; assert dc<=cc
    for ev in ['imported_case','local_transmission']:
        for k in range(4):
            vals={r['neighbour_country']:float(r['probability']) for r in srows if r['event']==ev and r['horizon']==f'+{k+1}'}
            assert all(0 < vals[n] < 1 for n in NEIGHBOURS)
            a=vals['ANY_NEIGHBOUR']; assert max(vals[n] for n in NEIGHBOURS)<=a<=sum(vals[n] for n in NEIGHBOURS)+.011
            if k: 
                old={r['neighbour_country']:float(r['probability']) for r in srows if r['event']==ev and r['horizon']==f'+{k}'}
                assert all(vals[n]>=old[n] for n in vals)
    for n in NEIGHBOURS+['ANY_NEIGHBOUR']:
        for k in range(4):
            imp=float(next(r['probability'] for r in srows if r['neighbour_country']==n and r['event']=='imported_case' and r['horizon']==f'+{k+1}'))
            loc=float(next(r['probability'] for r in srows if r['neighbour_country']==n and r['event']=='local_transmission' and r['horizon']==f'+{k+1}'))
            assert loc<=imp
    # Late accounting at each elicited quantile and residual monotonicity.
    for country in ANCHOR:
        for metric in ['cases','deaths']:
            cohort=[r for r in lrows if r['country']==country and r['metric']==metric]
            u=next(r for r in cohort if r['quantity']=='unreported_this_week')
            late=[next(r for r in cohort if r['quantity']=='late_report_fraction' and r['horizon']==f'+{k}') for k in range(1,5)]
            resid=[next(r for r in cohort if r['quantity']=='still_unreported_fraction' and r['horizon']==f'+{k}') for k in range(1,5)]
            for z in ['lo90','lo50','median','hi50','hi90']:
                assert abs(float(u[z])-sum(float(x[z]) for x in late)-float(resid[-1][z]))<=.002
                prev=float(u[z])
                for k in range(4):
                    assert abs(float(resid[k][z])-(prev-float(late[k][z])))<=.002
                    prev=float(resid[k][z])
    print('VALID: rows numbers=32 turning=80 spread=80 under=12 late=36')

def reasoning():
    p=ROOT/'reasoning'/f'{ISSUE}_all-forecast-full.md'
    text='''# Integrated 2026-07-27 Bundibugyo forecast (counts-only, online)

## Scope and source discipline

**Issue time:** 2026-07-27T21:22:44Z. **Frozen source commit:** `e75d169b634b586a52f02bfe843394b0b6bdab06`. This is a forecast of **reported confirmed** cases and deaths, not suspected, probable, or estimated true infections. The current workspace contains no `data/context-summaries`, `data/spread-summaries`, `data/npi-summaries`, `data/pharma-summaries`, or `data/web_research` directories, so they were unavailable and were not reconstructed from the internet.

The outbreak-count source is the frozen in-repository DRC series [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv), whose metadata identifies the authoritative INSP series and raw URLs: [confirmed cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed deaths](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), both frozen through 2026-07-25. Uganda counts are from the frozen [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv) and [`numerical values snapshot`](../data/processed/uganda/numerical_data_uganda_numerical_values.csv); its metadata reports dashboard-as-of 2026-07-21. I did not obtain any current-outbreak count from the web.

External material was used only for method/scientific constraints, accessed 2026-07-27: WHO's [Ebola fact sheet](https://www.who.int/news-room/fact-sheets/detail/ebola-disease) (24 April 2025; case-fatality range and the fact that approved vaccines/treatments are for Ebola virus, while other Ebola diseases have candidates under development), WHO's [Ebola outbreak toolbox](https://www.who.int/emergencies/outbreak-toolkit/disease-outbreak-toolboxes/ebola-and-marburg-virus-outbreak-toolbox) (updated July 2026; confirmed-case definition), and WHO's [contact-tracing guidance](https://www.who.int/publications/i/item/WHO-EVD-Guidance-Contact-15.1) (3 July 2015; 21-day follow-up and the importance of prompt detection/isolation). Thus the frame assumes no in-window BDBV pharmaceutical efficacy; it does not claim that none exists outside this frozen evidence.

The reproducible generation and checks are in [`tmp/build_all_forecast.py`](../tmp/build_all_forecast.py). Quantile bands are elicited scenario bands rather than a fitted mechanistic posterior: 50% uses 25th/75th and 90% uses 5th/95th-equivalent scenario quantiles, all on the reported-count scale.

## Shared frame

Forecast date is **2026-07-27**. The active/ongoing-transmission countries required by the task are **DRC** and **Uganda**. Their latest reliable separate anchors are DRC: **3,200 confirmed cases and 1,405 confirmed deaths, 2026-07-25**; Uganda: **20 confirmed cases and 2 confirmed deaths, 2026-07-21**. Sunday reporting horizons are +1 **2026-08-02**, +2 **2026-08-09**, +3 **2026-08-16**, +4 **2026-08-23**; days-from-anchor are respectively 8/15/22/29 for DRC and 12/19/26/33 for Uganda. The latest reporting-week cohort is Sunday **2026-07-26**. The spillover source label is `DRC;Uganda`; the fixed neighbours are Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya.

For the DRC, reported weekly confirmed cases grew from 339 (5--12 July) to 460 (12--19 July) to 777 (19--25 July); 369 of the final week's 777 appeared on 22 July. Reported deaths increased 438 in the final week. This supports a rising reported central path but makes the last-week growth rate too backlog-sensitive to treat as a clean Rt estimate. The cumulative observed confirmed-death/case ratio is 1,405/3,200 = **43.9%**; its late-interval volatility is handled through broad bands and a lagged weekly death path rather than extrapolating the 22 July spike. Uganda has had 20 confirmed cases, 2 deaths, 15 imported cases, 5 local cases, zero active contacts and zero current admissions in its 21 July snapshot; the 1 reported case on 21 June makes a fully closed-chain assumption inappropriate, but the plateau is strong.

## Deliverable reasoning

### Numbers

DRC median new reported confirmed cases are 1,050, 1,150, 1,200 and 1,250 by reporting week; running increments produce cumulative medians 4,250, 5,400, 6,600 and 7,850. Median confirmed deaths are 410, 480, 530 and 560 (cumulatives 1,815, 2,295, 2,825, 3,385). The median incremental death-to-case ratio rises from 39.0% to 40.9%, compatible with the observed 43.9% cumulative ratio and a modest death lag. The first DRC case 90% band (500--1,800) deliberately includes a backfill unwind; later bands widen to 300--3,000.

Uganda's median has one reported confirmed case per week and zero deaths, but its one-week case 90% upper bound is 5 and its death upper bound is 2, avoiding false certainty from a zero series. Cumulatives are the anchor plus the running sum of every weekly-new quantile, exactly.

### Turning points

The DRC case median continues to grow, so continued trend/reacceleration jointly remain 78%, 73%, 68%, and 63% over +1..+4; peak/decline rises only from 10% to 19% as response and regression-to-the-mean have time to act. Death `any_substantial_change` is lower than the case value at each horizon (35/41/45/48% vs 42/48/52/55%), preserving the lag. Uganda's current plateau is encoded as its continued-trend endpoint regime (60% at +1 and 52% at +4); its risk is concentrated in reacceleration rather than an invented declining wave. All five reported probabilities are algebraically reconciled from the four exclusive components.

### Spillover

Individual importation priors are cumulative, rise by horizon, and use only a transparent structural geography/movement/readiness prior because no current spatial line list or corridor summary is mounted. The realized DRC-to-Uganda event is the reason both countries are sources; rising DRC counts lift nearby/shared-corridor priors most for Rwanda (5.5% to 17.0%), South Sudan (4.0% to 13.5%), Burundi and Tanzania. Local transmission is 30--37% of each importation probability, reflecting the WHO evidence that rapid detection, isolation, and contact follow-up can interrupt an imported chain. `ANY_NEIGHBOUR` is computed independently at each horizon as `1 - product(1-p_i)`, not summed.

### Current underreporting

This is a present-state ascertainment scenario distribution, not a conversion applied to the reported-count forecast. With DRC's 12,010 suspected cases under investigation and 773 in isolation at the DRC anchor, plus the 22 July reporting discontinuity, DRC case reporting is set at median 0.580 (90% 0.300--0.820), giving permanent underreporting 0.420 (0.180--0.700) and factor 1.72 (1.22--3.33). Death reporting is somewhat better (median 0.720), consistent with death ascertainment and the high reported CFR. Uganda's 2,482 persons tested and 821 completed contact follow-ups in its snapshot motivate a better but still uncertain median reporting rate of 0.780 for cases and 0.840 for deaths; hence Uganda underreporting is lower than DRC for both metrics.

### Recent-week late reporting

This cohort nowcast separates recoverable delay from the permanent undercount. For DRC cases, median 0.750 of the 26 July cohort is currently unreported; median 0.120/0.080/0.040/0.030 backfills in +1..+4 and 0.480 remains unreported after +4. DRC deaths: 0.700 initially unreported, 0.140/0.100/0.070/0.040 backfill, 0.350 residual. Uganda case and death median residuals are 0.220 and 0.170, respectively. The residuals are the same order as, and not below, the corresponding permanent-underreporting medians (0.420/0.280 DRC, 0.220/0.160 Uganda), so delayed reporting is not counted twice as an additional disease burden.

## Cross-deliverable reconciliation and checks

The high DRC rising-number path is aligned with continued/reacceleration being dominant and lifts spillover importation risks; the one-day 369-case discontinuity widens early number and late-reporting bands instead of forcing a reacceleration probability of one. Uganda's nearly flat reported path aligns with its plateau-as-current-regime and very low but nonzero weekly incidence, while its better ascertainment narrows (but does not collapse) count intervals. The deaths path is lower and lagged relative to cases, and death turning-point change probabilities never exceed case change probabilities. Underreporting is wider in DRC, and all four-week late residuals are comparable to or greater than permanent underreporting; numbers remain forecasts of *reported* counts, so these nowcasts inform uncertainty but are not added to reported medians.

The generator asserts: exact required row counts (32, 80, 80, 12, 36); ordered intervals; cumulative quantiles equal anchor plus running weekly-new quantiles; turning-point sums and death-change constraint; nondecreasing spillover and local <= importation; aggregate bounds; and late-cohort accounting at every stored quantile. It completed successfully for these files.
'''
    p.write_text(text)

dirs()
n=build_numbers(); t=build_tp(); s=build_spread(); u=build_under(); l=build_late()
validate(n,t,s,u,l)
reasoning()
print('WROTE', *(str(path) for path in []))
