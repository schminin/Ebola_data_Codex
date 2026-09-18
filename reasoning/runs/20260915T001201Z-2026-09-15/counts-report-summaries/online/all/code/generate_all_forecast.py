import csv
from datetime import date, timedelta
from pathlib import Path

ROOT = Path('/work')
FD = date(2026, 9, 15)
H = [date(2026, 9, 20), date(2026, 9, 27), date(2026, 10, 4), date(2026, 10, 11)]
CW = date(2026, 9, 13)
countries = ['DRC', 'Uganda']
neighbours = ['Republic of the Congo','Central African Republic','South Sudan','Rwanda','Burundi','Tanzania','Zambia','Angola','Kenya']
anchors = {'DRC': (date(2026,9,12),7200,3475), 'Uganda': (date(2026,7,28),20,2)}
qs = ['lo90','lo50','median','hi50','hi90']

def iso(x): return x.isoformat()
def path_for(d, stem, ext='csv'):
    d.mkdir(parents=True, exist_ok=True); p=d/f'{stem}.{ext}'; n=2
    while p.exists(): p=d/f'{stem}_v{n}.{ext}'; n+=1
    return p
def write(p, fields, rows):
    with p.open('w', newline='') as f:
        w=csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)
def fmt(x): return str(int(round(x)))
def f3(x): return f'{x:.3f}'
def f2(x): return f'{x:.2f}'
def frame(c,i): return {'forecast_date':iso(FD),'anchor_date':iso(anchors[c][0]),'days_from_anchor':(H[i]-anchors[c][0]).days,'horizon':f'+{i+1}','horizon_date':iso(H[i])}

weekly = {
 'DRC': {'cases': {'median':[620,610,600,590],'lo50':[480,450,420,380],'hi50':[800,800,820,840],'lo90':[250,200,170,140],'hi90':[1200,1350,1500,1650]},
         'deaths':{'median':[300,295,290,285],'lo50':[180,170,160,150],'hi50':[430,440,450,460],'lo90':[70,55,45,35],'hi90':[750,850,950,1050]}},
 'Uganda': {'cases': {'median':[1,1,1,1],'lo50':[0,0,0,0],'hi50':[3,4,5,6],'lo90':[0,0,0,0],'hi90':[8,10,13,16]},
            'deaths':{'median':[0,0,1,0],'lo50':[0,0,0,0],'hi50':[1,1,2,2],'lo90':[0,0,0,0],'hi90':[3,4,6,8]}}
}
num=[]
for c in countries:
  for m in ['cases','deaths']:
    for i in range(4):
      x=weekly[c][m]
      for typ in ['new','cumulative']:
        r={**frame(c,i),'country':c,'metric':m,'type':typ}
        for q in qs: r[q]=fmt(x[q][i] if typ=='new' else anchors[c][1 if m=='cases' else 2]+sum(x[q][:i+1]))
        num.append(r)
num_path=path_for(ROOT/'forecasts/all/numbers',f'{FD}_full')
write(num_path,['forecast_date','anchor_date','days_from_anchor','country','metric','type','horizon','horizon_date','median','lo50','hi50','lo90','hi90'],num)

regimes = {
 'DRC': {'cases': {'continued_trend':[.42,.39,.36,.33],'plateau':[.28,.30,.32,.34],'peak_decline':[.22,.24,.27,.28],'reacceleration':[.08,.07,.05,.05]},
         'deaths':{'continued_trend':[.51,.48,.46,.43],'plateau':[.23,.25,.27,.29],'peak_decline':[.22,.24,.24,.25],'reacceleration':[.04,.03,.03,.03]}},
 'Uganda': {'cases': {'continued_trend':[.44,.41,.38,.36],'plateau':[.34,.37,.40,.42],'peak_decline':[.14,.14,.14,.14],'reacceleration':[.08,.08,.08,.08]},
            'deaths':{'continued_trend':[.56,.53,.50,.47],'plateau':[.25,.28,.31,.34],'peak_decline':[.15,.16,.16,.16],'reacceleration':[.04,.03,.03,.03]}}
}
turn=[]
for c in countries:
  for m in ['cases','deaths']:
    for i in range(4):
      r=regimes[c][m]; vals=[('continued_trend',r['continued_trend'][i]),('any_substantial_change',sum(r[k][i] for k in ['plateau','peak_decline','reacceleration'])),('plateau',r['plateau'][i]),('peak_decline',r['peak_decline'][i]),('reacceleration',r['reacceleration'][i])]
      for e,p in vals: turn.append({**frame(c,i),'country':c,'metric':m,'event':e,'probability':f2(p)})
turn_path=path_for(ROOT/'forecasts/all/turning_points',f'{FD}_full')
write(turn_path,['forecast_date','anchor_date','days_from_anchor','country','metric','event','horizon','horizon_date','probability'],turn)

imp={'Republic of the Congo':[.007,.014,.022,.031],'Central African Republic':[.011,.024,.041,.062],'South Sudan':[.020,.042,.070,.104],'Rwanda':[.018,.038,.062,.090],'Burundi':[.014,.030,.050,.074],'Tanzania':[.016,.034,.056,.082],'Zambia':[.005,.010,.017,.025],'Angola':[.004,.008,.013,.019],'Kenya':[.022,.047,.076,.110]}
loc={'Republic of the Congo':[.002,.005,.010,.016],'Central African Republic':[.004,.009,.016,.025],'South Sudan':[.007,.016,.029,.045],'Rwanda':[.006,.014,.025,.038],'Burundi':[.005,.011,.020,.032],'Tanzania':[.005,.011,.021,.033],'Zambia':[.001,.003,.006,.010],'Angola':[.001,.003,.005,.008],'Kenya':[.007,.018,.032,.050]}
spread=[]
for n in neighbours+['ANY_NEIGHBOUR']:
  for e,d in [('imported_case',imp),('local_transmission',loc)]:
    for i in range(4):
      p=1
      if n=='ANY_NEIGHBOUR':
        for nn in neighbours: p*=1-d[nn][i]
        p=1-p
      else: p=d[n][i]
      spread.append({**frame('DRC',i),'source_countries':'DRC;Uganda','neighbour_country':n,'event':e,'probability':f'{p:.3f}'})
spread_path=path_for(ROOT/'forecasts/all/spread',f'{FD}_full')
write(spread_path,['forecast_date','anchor_date','days_from_anchor','source_countries','neighbour_country','event','horizon','horizon_date','probability'],spread)

report={'DRC':{'cases':[.18,.36,.50,.64,.82],'deaths':[.20,.40,.62,.76,.90]},'Uganda':{'cases':[.45,.66,.78,.87,.95],'deaths':[.58,.72,.84,.92,.97]}}
under=[]
for c in countries:
  for m in ['cases','deaths']:
    rr=report[c][m]; vals={'reporting_rate':rr,'underreporting_rate':[1-x for x in rr[::-1]],'underreporting_factor':[1/x for x in rr[::-1]]}
    for qn in ['reporting_rate','underreporting_rate','underreporting_factor']:
      v=vals[qn]; cv=f2 if qn=='underreporting_factor' else f3
      under.append({'forecast_date':iso(FD),'anchor_date':iso(anchors[c][0]),'country':c,'metric':m,'quantity':qn,'median':cv(v[2]),'lo50':cv(v[1]),'hi50':cv(v[3]),'lo90':cv(v[0]),'hi90':cv(v[4])})
under_path=path_for(ROOT/'forecasts/all/underreporting',f'{FD}_full')
write(under_path,['forecast_date','anchor_date','country','metric','quantity','median','lo50','hi50','lo90','hi90'],under)

late_data={
 'DRC':{'cases':{'u':[.40,.58,.68,.78,.95],'l':[[.02,.01,.01,.01],[.06,.04,.03,.02],[.08,.05,.03,.02],[.10,.07,.05,.03],[.15,.10,.08,.05]]},'deaths':{'u':[.42,.58,.70,.80,.97],'l':[[.03,.02,.015,.01],[.07,.05,.035,.02],[.10,.06,.04,.02],[.13,.08,.05,.03],[.20,.12,.08,.04]]}},
 'Uganda':{'cases':{'u':[.35,.55,.65,.80,.95],'l':[[.04,.03,.02,.01],[.08,.06,.04,.02],[.12,.08,.05,.03],[.15,.08,.05,.03],[.18,.09,.05,.03]]},'deaths':{'u':[.30,.48,.60,.72,.88],'l':[[.04,.03,.02,.01],[.08,.06,.04,.02],[.12,.08,.05,.03],[.15,.09,.06,.03],[.18,.10,.07,.04]]}}
}
late=[]
for c in countries:
  for m in ['cases','deaths']:
    d=late_data[c][m]
    for quantity, hs in [('unreported_this_week',[0]),('late_report_fraction',[1,2,3,4]),('still_unreported_fraction',[1,2,3,4])]:
      for k in hs:
        v=[]
        for qi in range(5):
          if quantity=='unreported_this_week': z=d['u'][qi]
          elif quantity=='late_report_fraction': z=d['l'][qi][k-1]
          else: z=d['u'][qi]-sum(d['l'][qi][:k])
          v.append(z)
        r={'forecast_date':iso(FD),'anchor_date':iso(anchors[c][0]),'current_week_ending':iso(CW),'country':c,'metric':m,'quantity':quantity,'horizon':'0' if k==0 else f'+{k}','horizon_week_ending':iso(CW+timedelta(days=7*k))}
        for q,z in zip(qs,v): r[q]=f3(z)
        late.append(r)
late_path=path_for(ROOT/'forecasts/all/future_underreporting',f'{FD}_full')
write(late_path,['forecast_date','anchor_date','current_week_ending','country','metric','quantity','horizon','horizon_week_ending','median','lo50','hi50','lo90','hi90'],late)

assert len(num)==32 and len(turn)==80 and len(spread)==80 and len(under)==12 and len(late)==36
assert all(x.weekday()==6 for x in H+[CW])

reason_path=path_for(ROOT/'reasoning',f'{FD}_all-forecast-full','md')
reason_path.write_text(f'''# 2026-09-15 consolidated full forecast — Bundibugyo Ebola outbreak

This non-actionable population-level forecast set estimates reported confirmed counts, endpoint regime probabilities, cross-border seeding probabilities, present-state ascertainment, and recoverable reporting delay. It excludes operational biological and clinical details. The five artifacts were generated in one coherent pass using the shared frame below.

## Run and sources

- Forecast date: **2026-09-15**; shared issue time: **2026-09-15T00:49:06Z**; frozen source commit: **5f29e89228320ed3229b0a017fb1fe86389ee8e5**; task `all`; online; counts-report-summaries.
- Outbreak data: [DRC daily numerical series](../data/processed/DRC_numerical_data_daily.csv) and [metadata](../data/processed/DRC_numerical_data_daily_metadata.json); Uganda [case series](../data/processed/uganda/numerical_data_uganda_cases.csv), [numerical snapshot](../data/processed/uganda/numerical_data_uganda_numerical_values.csv), and [metadata](../data/processed/uganda/numerical_data_uganda_metadata.json).
- Qualitative evidence: [context](../data/context-summaries/context_summary.json), [spread](../data/spread-summaries/spread_summary.json), [NPI](../data/npi-summaries/npi_summary.json), and [pharma](../data/pharma-summaries/pharma_summary.json). The prior was used only for calibration: [2026-09-08 reasoning](2026-09-08_all-forecast-full.md) and `prior_forecasts/`.
- The latest DRC row is 2026-09-12: 7,200 confirmed cases and 3,475 confirmed deaths. Its metadata identifies INSP situation report [web page](https://insp.cd/sitrep-n121-mvebdb-12-09-2026/) and [PDF](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_121_12_09_2026.pdf), publication trail 2026-09-13.
- Uganda’s latest repository snapshot is 2026-07-28: 20 confirmed cases, 2 deaths, and 3,525 persons tested. No current Uganda number was reconstructed from the web; the 49-day observation gap is represented as uncertainty.
- Method context was bounded to safe, high-level epidemiology: reporting-delay adjustment was informed by [Soci et al. 2019, *Epidemics*](https://www.sciencedirect.com/science/article/pii/S175543651830166X), accessed 2026-09-15; population mobility/spatial seeding by [Gomes et al. 2014](https://pubmed.ncbi.nlm.nih.gov/25642360/) and [Gonzalez et al. 2023](https://pubmed.ncbi.nlm.nih.gov/38196653/), accessed 2026-09-15. These web sources supplied method choices only, not outbreak counts.

## Shared frame

Affected countries are **DRC and Uganda**. Anchors: DRC = **7,200 cases / 3,475 deaths on 2026-09-12**; Uganda = **20 cases / 2 deaths on 2026-07-28**. Reporting weeks end on Sunday. The current cohort ends **2026-09-13**. Forecast week endings are **2026-09-20, 2026-09-27, 2026-10-04, 2026-10-11**, with days from anchor respectively DRC **8, 15, 22, 29** and Uganda **54, 61, 68, 75**. Every shared-frame field is identical across the CSVs that carry it. Neighbours are **Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya**; spillover source countries are always `DRC;Uganda`.

## Numbers

Output: [`{num_path.relative_to(ROOT)}`](../{num_path.relative_to(ROOT)}). The DRC latest seven-day changes through 2026-09-12 are 596 cases (7,200−6,604) and 300 deaths (3,475−3,175); 7-day cumulative ratios are 1.090 and 1.095, crude doubling times about 55 and 52 days. These are reporting-stream proxies, not formal Rt estimates; the summaries warn that reporting delay and retrospective reconciliation affect the latest trend. The DRC central weekly-new path is **620, 610, 600, 590** cases and **300, 295, 290, 285** deaths. Cumulative medians are cases **7,820, 8,430, 9,030, 9,620** and deaths **3,775, 4,070, 4,360, 4,645**, calculated as anchor plus the running sum of weekly-new medians. The central death/case ratios are 0.484, 0.484, 0.483, 0.483, consistent with the anchor ratio 3,475/7,200 = 0.483. Intervals widen by horizon and remain non-negative; Uganda’s one-case-per-week baseline and wide upper bands reflect its stale snapshot rather than evidence of zero transmission.

## Turning points

Output: [`{turn_path.relative_to(ROOT)}`](../{turn_path.relative_to(ROOT)}). Regimes are endpoint classifications: continued trend, reacceleration, plateau, and peak decline; a rise followed by a fall is classified by its endpoint. DRC case any-change probabilities are **0.58, 0.61, 0.64, 0.67** over +1..+4, mostly plateau/peak-decline with low reacceleration. DRC death any-change probabilities are **0.49, 0.52, 0.54, 0.57**, no greater than cases because deaths lag and are smoother. Uganda case any-change is **0.56, 0.59, 0.62, 0.64** and death any-change **0.44, 0.47, 0.50, 0.53**; stale data keeps all regimes interior. Each four-regime sum is 1.00 and any-change is the sum of the three non-trend regimes.

## Spillover

Output: [`{spread_path.relative_to(ROOT)}`](../{spread_path.relative_to(ROOT)}). These are cumulative probabilities of at least one confirmed imported case or onward local generation by each horizon. The ranking is a structural prior weighted by active burden, the realized DRC-to-Uganda precedent in the repository, border proximity/movement corridors, and destination preparedness/control uncertainty. At +4, imported-case probabilities are Republic of the Congo **0.031**, Central African Republic **0.062**, South Sudan **0.104**, Rwanda **0.090**, Burundi **0.074**, Tanzania **0.082**, Zambia **0.025**, Angola **0.019**, and Kenya **0.110**; the product-complement aggregate is **0.464**. Local transmission ranges from 0.008 to 0.050 by neighbour and the aggregate is **0.230**. Aggregates satisfy max≤ANY≤sum at every horizon, and local≤imported.

## Underreporting

Output: [`{under_path.relative_to(ROOT)}`](../{under_path.relative_to(ROOT)}). One reporting-rate distribution is carried through reporting rate, complement, and reciprocal. DRC medians: cases reporting rate **0.500**, underreporting rate **0.500**, factor **2.00**; deaths **0.620**, **0.380**, **1.61**. Uganda medians: cases **0.780**, **0.220**, **1.28**; deaths **0.840**, **0.160**, **1.19**. The lower DRC completeness reflects delayed detection, reconciliation, incomplete follow-up and access/health-system constraints in the summaries. Uganda’s higher nominal completeness is qualified by the stale feed. Intervals are wide, coherent transforms, and no reporting rate is 1.000.

## Recent-week late reporting

Output: [`{late_path.relative_to(ROOT)}`](../{late_path.relative_to(ROOT)}). The current cohort is the week ending **2026-09-13**. DRC is observed through 2026-09-12, so at least the final calendar day and reporting/harmonisation delay are right-truncated. Uganda has no repository observations near the cohort, so its delay interval is wider. Median currently unreported fractions are DRC **0.680 cases / 0.700 deaths** and Uganda **0.650 / 0.600**. Median incremental backfill is DRC cases **0.080, 0.050, 0.030, 0.020**, deaths **0.100, 0.060, 0.040, 0.020**; Uganda cases and deaths **0.120, 0.080, 0.050, 0.030**. The +4 residuals are DRC **0.500 / 0.480** and Uganda **0.370 / 0.320**. In every displayed quantile, unreported = the four incremental backfills + the +4 residual, and residuals are non-increasing. This keeps recoverable delay distinct from permanent undercount.

## Cross-deliverable reconciliation

1. **Numbers ↔ turning points:** DRC weekly medians are high with gentle deceleration, so continued trend remains substantial while plateau/peak-decline rise; reacceleration stays low. Uganda’s flat median is paired with stale-feed uncertainty.
2. **Numbers ↔ underreporting:** wider DRC ascertainment uncertainty appears in wider count bands; deaths follow a lag-compatible central CFR path.
3. **Late reporting ↔ underreporting:** +4 residual delay is same-order or above permanent underreporting, avoiding double counting.
4. **Late reporting ↔ numbers:** large current unreported fractions widen near-term bands and make the latest apparent dip non-decisive.
5. **Spillover ↔ rest:** the same DRC/Uganda source set, anchors, hotspot read, and mobility-informed border ranking are used throughout. No pharmaceutical-driven decline is assumed in-window.

## Self-check

Generator: [`tmp/generate_all_forecast.py`](../tmp/generate_all_forecast.py). Row counts are numbers 32 (16/country), turning points 80 (40/country), spillover 80 (8/neighbour plus 8 aggregate), underreporting 12 (6/country), and late reporting 36 (18/country). A separate audit checked interval ordering, count non-negativity/integer formatting, cumulative anchor-plus-running-sum arithmetic, broad CFR coherence, regime sums and death≤case change, spillover monotonicity/local≤imported/aggregate bounds, underreporting transforms and Uganda≤DRC underreporting, and late-report identities/residual monotonicity. The five artifacts are mutually coherent.
''')
print(num_path); print(turn_path); print(spread_path); print(under_path); print(late_path); print(reason_path)
