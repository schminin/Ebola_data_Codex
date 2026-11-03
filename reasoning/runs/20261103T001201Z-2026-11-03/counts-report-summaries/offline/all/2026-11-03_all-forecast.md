# DRC Bundibugyo Ebola: reconciled population-level forecast

This is the complete offline forecast set issued on 2026-11-03. It estimates reported confirmed DRC counts, reported-series turning points, cross-border reporting events, present permanent underreporting, and recoverable recent-week reporting delay. It is a non-actionable population-level artifact. I used only repository surveillance data and high-level epidemiological summaries; operational laboratory, diagnostic, pathogen-handling, clinical-treatment, dose/regimen, and protocol material was not used or reproduced.

## Evidence read and cutoff

The frozen issue time is `2026-11-03T00:50:55Z`; evidence was limited to information published at or before that time. I read and reused:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`. This processed national series is the reference for every DRC count in the CSV outputs. The metadata identifies the two national cumulative series and gives the cached source-series latest date as 2026-10-29, but the processed table itself contains later rows through 2026-10-31; the table is used for the forecast anchor.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`. These are used only as cross-border precedent, not as DRC counts.
- `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`, including entries published through 2026-11-01.
- The prior same-setting forecast `reasoning/2026-10-27_all-forecast.md` and its five files under `prior_forecasts/all/`.

Safe high-level evidence from the newest summaries includes: a 29 October data-harmonization exercise revised Ituri and national cumulative deaths upward; border surveillance and workforce gaps were reported around Bas-Uele/North Ubangi and South Ubangi; service and access constraints continued in parts of North Kivu and other affected provinces; and a facility incident in Bafwasende was reported without a quantified downstream disruption. The summaries also record partial or uneven vaccination and medicine deployment, while not supplying a validated national effect size. These support both continued activity and intervention-compatible plateau/decline paths, so I did not apply a deterministic pharmaceutical or NPI multiplier. The NPI summary reports Uganda movement/quarantine measures for people with recent DRC travel history; these are treated as a qualitative mitigation signal, not as proof that importation is prevented.

The Uganda case file ends on 2026-07-28 at 20 cumulative confirmed cases. The Uganda numerical snapshot on that date records 15 imported cases, 5 local cases, and 2 cumulative deaths. This is the repository's importation precedent and is not substituted for the DRC national series.

## Shared frame

- `forecast_date = 2026-11-03`.
- Information cutoff: `2026-11-03T00:50:55Z`.
- `country = DRC` for the DRC deliverables.
- `anchor_date = 2026-10-31`, the latest date on or before cutoff with nonblank cumulative confirmed cases and deaths in the DRC processed table.
- Anchors: confirmed cases `10,467`; confirmed deaths `5,103`.
- `current_week_ending = 2026-11-01`, the latest Sunday on or before the forecast date.

The first four Sundays strictly after the forecast date are:

| horizon | horizon date | days from anchor |
|---|---|---:|
| +1 | 2026-11-08 | 8 |
| +2 | 2026-11-15 | 15 |
| +3 | 2026-11-22 | 22 |
| +4 | 2026-11-29 | 29 |

The land-border neighbour set is Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia. `ANY_NEIGHBOUR` is the union event across those nine countries.

## Current dynamics and prior comparison

Complete seven-day endpoint differences from the DRC table are:

| seven-day endpoint window | cases | deaths | hand arithmetic |
|---|---:|---:|---|
| 2026-10-03 to 2026-10-10 | 8,978 − 8,544 = 434 | 4,336 − 4,114 = 222 | prior complete weekly window |
| 2026-10-10 to 2026-10-17 | 9,455 − 8,978 = 477 | 4,561 − 4,336 = 225 | next complete weekly window |
| 2026-10-17 to 2026-10-24 | 9,964 − 9,455 = 509 | 4,841 − 4,561 = 280 | next complete weekly window |
| 2026-10-24 to 2026-10-31 | 10,467 − 9,964 = 503 | 5,103 − 4,841 = 262 | latest complete endpoint window |

The latest case weekly ratio is `503/509 = 0.988`; the latest death weekly ratio is `262/280 = 0.936`. These are crude reported-series growth proxies, not Rt estimates: the repository does not supply the serial interval, and confirmation/reporting delay and the 29 October data reconciliation can alter them. A doubling time is not estimated because the recent series is short, irregular and confirmation-date based rather than onset based. The latest case increments in the table are 96, 81, 52, 81, 77, 63 and 53 for 25–31 October. Deaths have a blank 30 October row, so only the seven-day endpoint increase of 262 is used; the apparent 31 October jump includes the missing-day/backfill artifact.

The current cumulative reported death-to-case ratio is `5,103/10,467 ≈ 0.487`; the latest weekly increment ratio is `262/503 ≈ 0.521`. Neither is a complete outcome-fatality estimate because case and death ascertainment and delays differ. The data-harmonization revision and missing death day make it especially inappropriate to read the latest death increment as a pure incidence signal.

The prior forecast was anchored at 2026-10-24 with 9,964 cases and 4,841 deaths. The observed 2026-10-24-to-31 increases, 503 cases and 262 deaths, are below the prior +1 medians of 570 and 300 but within that prior predictive spread. Relative to that prior set, this forecast moves the case +1 median to 580 over the new 8-day bridge and the death +1 median to 300, broadens the cumulative tails, and retains substantial plateau/decline probability because the newest complete weekly ratios are below one. The prior case/death reporting-rate medians were 0.420/0.540; the present values are 0.410/0.530, a modest downward revision after the new data-quality and access evidence, not a claim that all revised deaths were previously missed. Prior `ANY_NEIGHBOUR` imported/local +1 probabilities were 0.550/0.210; the present values are 0.520/0.190, reflecting the near-plateau DRC endpoint and Uganda movement controls while preserving the strong Uganda/Rwanda/eastern-border signal. The prior late-reporting medians were 0.340 cases and 0.370 deaths unreported at the week end; the present medians are 0.340/0.350 after shifting the current week and retaining a one-day right truncation.

## Forecast construction: one shared scenario frame

I used one hand-built joint ensemble of 100 equal-weight scenario paths. Each path carries reported new cases and reported new deaths at each horizon, a permanent ascertainment state, a recoverable delay state for the current-week cohort, and a shared source-side/border regime. The displayed interval rows are the marginal 5th, 10th, 15th, 20th, 25th, 30th, 35th, 40th, 45th, 50th, 55th, 60th, 65th, 70th, 75th, 80th, 85th, 90th and 95th percentiles in the CSV column order `lo90` through `hi90`. All quantiles are rounded only to the output precision.

The scenario mixture keeps a central near-plateau/current-trend component, a rebound component, a peak-decline component, and an intervention-compatible plateau component. It includes recoverable late reports in the reported-count paths, especially in the near-term upper tail. Stable permanent ascertainment is assumed across the four-week count window; the underreporting nowcast changes interpretation of the reported counts but is not multiplied into them.

## Numbers: reported confirmed counts

The following vectors are exactly the interval values written to `forecasts/all/numbers/2026-11-03.csv`, in the order `lo90, lo80, lo70, lo60, lo50, lo40, lo30, lo20, lo10, median, hi10, hi20, hi30, hi40, hi50, hi60, hi70, hi80, hi90`.

### New reported counts

| metric | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| cases | 300,340,380,420,460,500,540,560,570,580,600,630,680,750,850,980,1150,1350,1650 | 210,270,330,380,430,470,500,515,520,530,545,580,640,720,830,980,1150,1350,1650 | 200,260,320,370,420,460,490,505,515,520,535,570,630,710,820,970,1140,1350,1700 | 190,250,310,360,410,450,480,495,505,510,525,560,620,700,810,960,1130,1340,1700 |
| deaths | 150,180,210,230,250,270,285,295,298,300,310,330,360,400,460,540,650,800,1000 | 110,140,170,200,220,240,255,265,270,275,285,305,335,375,430,510,620,760,950 | 105,135,165,190,210,230,245,255,260,265,275,295,325,365,420,500,610,750,940 | 100,130,160,185,205,225,240,250,255,260,270,290,320,360,415,495,600,740,930 |

At +1 the cumulative rows are obtained by hand from the anchor plus the new-count row at every displayed percentile. For example, cases median `10,467+580=11,047`, lo90 `10,467+300=10,767`, and hi90 `10,467+1,650=12,117`; deaths median `5,103+300=5,403`, lo90 `5,103+150=5,253`, and hi90 `5,103+1,000=6,103`. These are the exact +1 cumulative rows in the CSV.

At +2 through +4 the cumulative rows are the same-path cumulative distribution, not sums of independently selected marginal quantiles. Their exact CSV vectors are:

| metric | +2 cumulative | +3 cumulative | +4 cumulative |
|---|---|---|---|
| cases | 10890,11000,11150,11260,11340,11440,11500,11540,11560,11570,11600,11680,11760,11900,12100,12400,12800,13300,14000 | 11080,11180,11320,11430,11500,11620,11700,11740,11770,11790,11830,11920,12020,12200,12450,12800,13300,14100,15100 | 11260,11350,11480,11590,11670,11780,11860,11900,11930,11950,11990,12080,12190,12380,12650,13050,13600,14500,15900 |
| deaths | 5350,5400,5450,5520,5580,5650,5720,5780,5820,5850,5890,5960,6030,6130,6250,6400,6600,6900,7300 | 5450,5520,5580,5650,5720,5800,5880,5940,5990,6020,6070,6150,6240,6360,6510,6700,7000,7350,7900 | 5550,5620,5700,5770,5850,5930,6010,6070,6120,6150,6210,6300,6400,6530,6700,6950,7300,7800,8500 |

The cumulative medians are cases 11,047, 11,570, 11,790 and 11,950, and deaths 5,403, 5,850, 6,020 and 6,150. Every cumulative quantile is at least its anchor and is non-decreasing across horizons. Cases' cumulative lo90-to-hi90 width grows from `12,117−10,767=1,350` at +1 to `15,900−11,260=4,640` at +4. Deaths' width grows from `6,103−5,253=850` to `8,500−5,550=2,950`. The widening is accumulated regime, geographic, reporting-delay and data-quality uncertainty, not a deterministic acceleration claim.

## Turning points

Turning points classify endpoint new reported cases or endpoint new reported deaths, never cumulative counts. A path that rises and returns to near its starting level is plateau; an up-then-down path is peak/decline. The probabilities are path-weight sums from the same 100-path Numbers ensemble, rounded to two decimals. The exact rows written are:

| metric | horizon | continued trend | plateau | peak decline | reacceleration | any substantial change |
|---|---|---:|---:|---:|---:|---:|
| cases | +1 | .42 | .20 | .13 | .25 | .58 |
| cases | +2 | .39 | .22 | .17 | .22 | .61 |
| cases | +3 | .37 | .23 | .19 | .21 | .63 |
| cases | +4 | .35 | .24 | .21 | .20 | .65 |
| deaths | +1 | .45 | .19 | .13 | .23 | .55 |
| deaths | +2 | .42 | .21 | .15 | .22 | .58 |
| deaths | +3 | .39 | .23 | .17 | .21 | .61 |
| deaths | +4 | .37 | .24 | .19 | .20 | .63 |

For example, case +2 has `.22+.17+.22=.61` substantial change and `.39+.61=1.00`; death +4 has `.24+.19+.20=.63` and `.37+.63=1.00`. The current case weekly ratio of .988 and death weekly ratio of .936 reduce near-term rebound relative to the prior but do not eliminate it because the daily case pattern, the missing death day, and the revision/backfill signal leave uncertainty. The gradual rise in plateau/decline mass across horizons is an endpoint classification result from the scenario paths, not a monotonicity constraint.

## Spillover to DRC land neighbours

`imported_case` is the cumulative probability of at least one new officially confirmed BDBV case of any origin being reported in a neighbour after cutoff and by the horizon. `local_transmission` is the cumulative probability of at least one confirmed case acquired within that country. The Uganda snapshot's 20 cases, including 15 imported and 5 local, is the strongest direct precedent in the repository. Active eastern DRC transmission and the North Kivu corridor drive Uganda/Rwanda/Burundi/Tanzania; the northern Haut-Uele/Nord-Ubangi/Bas-Uele picture drives South Sudan and Central African Republic. Angola, Zambia and Republic of the Congo remain lower because the repository has no equivalent recent, proximal source signal for those borders. Exact current movement volumes, neighbour-specific ascertainment, and preparedness are not measured uniformly; those drivers were not imputed.

The country-level vectors below are the exact rows written, in horizon order +1/+2/+3/+4:

| neighbour | imported case | local transmission |
|---|---|---|
| Angola | .030/.060/.100/.140 | .004/.010/.018/.028 |
| Burundi | .110/.200/.290/.370 | .018/.040/.070/.105 |
| Central African Republic | .140/.240/.350/.450 | .024/.052/.085/.125 |
| Republic of the Congo | .040/.080/.130/.180 | .005/.014/.024/.038 |
| Rwanda | .170/.290/.400/.500 | .032/.065/.110/.155 |
| South Sudan | .160/.280/.390/.500 | .028/.065/.115/.170 |
| Tanzania | .095/.170/.250/.330 | .014/.032/.055/.085 |
| Uganda | .320/.510/.660/.780 | .095/.170/.255/.350 |
| Zambia | .030/.060/.100/.140 | .004/.010/.018/.028 |
| ANY_NEIGHBOUR | .520/.680/.820/.910 | .190/.310/.440/.550 |

For `ANY_NEIGHBOUR`, I assume positive dependence: a common DRC source expansion or movement pulse can raise several border risks together, so independence multiplication would be unjustified and likely too high. Hand sums of the nine country probabilities are imported `1.095, 1.890, 2.670, 3.390` and local `0.224, 0.458, 0.750, 1.084`. The union checks are therefore: imported `.320≤.520≤1.095`, `.510≤.680≤1.890`, `.660≤.820≤2.670`, `.780≤.910≤1`; local `.095≤.190≤.224`, `.170≤.310≤.458`, `.255≤.440≤.750`, `.350≤.550≤1`. Every country local probability is no greater than its imported probability, and every series is cumulative non-decreasing.

## Present-state underreporting nowcast

This file covers permanent non-reporting through the 2026-10-31 anchor; pending reports are assigned to the late-reporting file. The reporting-rate distribution is a judgmental triangulation of the observed confirmed series, the elevated and revised death signal, community/access and health-system gaps in the context summaries, incomplete border/contact follow-up signals, and the absence of a complete symptom-onset truth denominator. I could not directly quantify the current community-death share, suspected cases never tested, the complete contact-follow-up gap, or the true onset/death denominator. These unavailable signals widen the distribution rather than being filled from memory.

The exact reporting-rate vectors are:

| metric | reporting rate vector |
|---|---|
| cases | .180,.220,.270,.320,.360,.380,.395,.405,.408,.410,.418,.430,.450,.480,.520,.570,.630,.700,.780 |
| deaths | .250,.300,.340,.390,.440,.470,.500,.515,.525,.530,.540,.560,.580,.610,.650,.690,.740,.790,.840 |

The case median reporting rate is .410 (underreporting .590; factor `1/.410=2.44`). The death median reporting rate is .530 (underreporting .470; factor `1/.530=1.89`). Death ascertainment is set higher than case ascertainment because deaths are more likely to enter formal reporting pathways; this is an ascertainment judgment, not a clinical fatality assumption.

The other two quantities are exact monotone transforms of those same scenario draws. Case underreporting-rate vector: `.220,.300,.370,.430,.480,.520,.550,.570,.582,.590,.592,.595,.605,.620,.640,.680,.730,.780,.820`; case factor vector: `1.28,1.43,1.59,1.75,1.92,2.08,2.22,2.33,2.39,2.44,2.45,2.47,2.53,2.63,2.78,3.13,3.70,4.55,5.56`. Death underreporting-rate vector: `.160,.210,.260,.310,.350,.390,.420,.440,.460,.470,.475,.485,.500,.530,.560,.610,.660,.700,.750`; death factor vector: `1.19,1.27,1.35,1.45,1.54,1.64,1.72,1.79,1.85,1.89,1.90,1.94,2.00,2.13,2.27,2.56,2.94,3.33,4.00`. Complement bounds reverse sides and reciprocal bounds reverse sides, preserving interval order in the CSV.

## Recent-week late reporting

The cohort is cases by symptom onset and deaths by date of death in the seven days ending 2026-11-01. The national series has a latest DRC row only through 31 October, so the current cohort is right-truncated by roughly one day. The repository has no linked onset/death cohort, revision-history delay distribution, or report-level linkage; I therefore use a broad hand-built recoverable-delay ensemble. Never-reported events remain in the permanent underreporting file.

The exact median partitions are:

- Cases: `.340 = .090 + .080 + .070 + .050 + .050`, ordered as unreported at current week end, late reports in +1, +2, +3, +4, and still unreported after +4.
- Deaths: `.350 = .090 + .080 + .070 + .050 + .060` in the same order.

Thus median residual fractions are cases `.250, .170, .100, .050` at +1 to +4, and deaths `.260, .180, .110, .060`. On each underlying path, `unreported_this_week = sum of four incremental late-report fractions + still_unreported_+4`, and `still_unreported_+k` is the current missing share less cumulative arrivals. The displayed quantiles are marginal quantiles, so identities need not hold exactly at every percentile after separate rounding; the central identities above do.

For traceability, the case vectors in the CSV are:

- unreported now: `.180,.220,.250,.280,.300,.320,.330,.335,.340,.340,.350,.370,.400,.440,.500,.570,.650,.740,.820`;
- late +1/+2/+3/+4: `.030,.040,.050,.060,.070,.075,.080,.085,.090,.090,.100,.110,.120,.140,.160,.190,.230,.280,.350`; `.025,.035,.045,.055,.060,.065,.070,.075,.080,.080,.090,.100,.110,.130,.150,.180,.220,.270,.340`; `.020,.030,.040,.045,.050,.055,.060,.065,.070,.070,.080,.090,.100,.120,.140,.170,.210,.260,.330`; `.015,.020,.025,.030,.035,.040,.045,.050,.050,.050,.060,.070,.080,.100,.120,.150,.190,.240,.310`;
- still +1/+2/+3/+4: `.120,.150,.170,.200,.210,.225,.235,.250,.250,.250,.250,.260,.280,.300,.340,.380,.420,.460,.470`; `.070,.090,.105,.115,.125,.135,.145,.150,.160,.170,.180,.190,.200,.220,.240,.270,.300,.340,.380`; `.040,.050,.060,.070,.075,.080,.085,.090,.095,.100,.110,.120,.130,.145,.160,.180,.210,.240,.280`; `.025,.030,.035,.040,.045,.045,.050,.050,.050,.050,.055,.060,.070,.080,.090,.110,.140,.170,.210`.

The death vectors are:

- unreported now: `.200,.240,.270,.300,.320,.330,.340,.345,.350,.350,.360,.380,.410,.450,.500,.570,.650,.740,.840`;
- late +1/+2/+3/+4: `.035,.050,.060,.070,.080,.085,.090,.090,.090,.090,.100,.110,.120,.140,.170,.200,.240,.290,.360`; `.030,.040,.050,.060,.070,.075,.080,.080,.080,.080,.090,.100,.110,.130,.150,.180,.220,.270,.340`; `.025,.035,.040,.050,.055,.060,.065,.070,.070,.070,.080,.090,.100,.120,.140,.170,.210,.260,.330`; `.020,.030,.035,.040,.045,.050,.050,.050,.050,.050,.060,.070,.080,.100,.120,.150,.190,.240,.310`;
- still +1/+2/+3/+4: `.130,.160,.190,.210,.230,.240,.250,.260,.260,.260,.270,.290,.310,.340,.380,.430,.490,.540,.580`; `.090,.110,.130,.140,.150,.160,.170,.180,.180,.180,.190,.210,.230,.250,.290,.340,.400,.460,.510`; `.060,.080,.090,.100,.105,.110,.110,.110,.110,.110,.120,.140,.160,.180,.210,.250,.300,.350,.400`; `.040,.050,.050,.050,.055,.055,.060,.060,.060,.060,.070,.080,.090,.110,.130,.160,.200,.250,.300`.

Assuming the cohort's permanent ascertainment matches the nowcast, the median share of the true cohort eventually reported by +k is `reporting_rate × (1−still_unreported_k)`. Cases give `.410×(.750,.830,.900,.950)=(.308,.340,.369,.390)`. Deaths give `.530×(.740,.820,.890,.940)=(.392,.435,.472,.498)`. These are monotone and below the corresponding permanent reporting-rate medians. The +1 arrivals are included in the reported-count path distribution; the current-week right truncation and the missing death day are therefore not interpreted as a pure incidence dip.

## Cross-deliverable reconciliation

1. **Numbers ↔ turning points.** Both use the same 100-path reported-count ensemble. Regimes are assigned from endpoint new-count paths separately for cases and deaths, and the probabilities are sums of path weights. No cumulative curve is classified.
2. **Numbers ↔ underreporting.** Numbers forecast reported confirmed counts. Stable permanent ascertainment means the present reporting-rate nowcast is not multiplied into the count forecast. Case and death paths retain different ascertainment distributions, consistent with the observed reported death-to-case relationship and different delay/data-quality signals.
3. **Late reporting ↔ underreporting.** Permanent non-reporting and recoverable delay are disjoint. The implied cohort reporting shares above use `reporting_rate × (1−still_unreported_k)` and remain below the corresponding permanent reporting-rate medians.
4. **Late reporting ↔ Numbers.** Recoverable arrivals in the current cohort are included in the +1 through +4 reported-count paths. The one-day right truncation, the blank 30 October death row, and the 29 October reconciliation are represented as uncertainty and upper-tail mass rather than a fixed backfill correction.
5. **Spillover ↔ the rest.** Spillover uses the same 31 October anchor and source-side trajectory. North Kivu/eastern activity and Uganda's prior cases drive Uganda/Rwanda/Burundi/Tanzania; northern DRC activity and border surveillance gaps drive South Sudan/Central African Republic; the near-plateau central Numbers path and Uganda movement measures modestly temper, but do not remove, the cumulative probabilities.

## Self-check

- Numbers: 16 data rows; +1 cumulative equals anchor plus +1 new at every displayed quantile; cumulative values are at least the anchor and non-decreasing; all interval vectors ascend; all new values are non-negative integers.
- Turning points: 40 data rows; every row has `continued_trend + any_substantial_change = 1.00`, and `any_substantial_change = plateau + peak_decline + reacceleration`; regimes use new cases/deaths and may vary non-monotonically by horizon.
- Spillover: 80 data rows; 9 neighbours plus `ANY_NEIGHBOUR`; all country/event series are cumulative non-decreasing, local is no greater than imported, and the union bounds are shown above.
- Underreporting: 6 data rows; complements and reciprocals are coherent transforms of the reporting-rate distributions.
- Late reporting: 18 data rows; the median partitions are explicit, all interval vectors ascend, residuals are non-increasing by horizon and bounded by current missingness, and the underlying scenario identities are exact.
- Shared frame: every applicable DRC CSV uses `forecast_date=2026-11-03`, `anchor_date=2026-10-31`, horizons 2026-11-08/15/22/29 and days-from-anchor 8/15/22/29. Late reporting additionally uses current week ending 2026-11-01 and matching horizon week endings.

## Output paths

- `forecasts/all/numbers/2026-11-03.csv`
- `forecasts/all/turning_points/2026-11-03.csv`
- `forecasts/all/spread/2026-11-03.csv`
- `forecasts/all/underreporting/2026-11-03.csv`
- `forecasts/all/future_underreporting/2026-11-03.csv`

The anchor is 2026-10-31: 10,467 confirmed cases and 5,103 confirmed deaths. The neighbour set is Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia. The central DRC reported path is near a plateau after the latest weekly changes of 503 cases and 262 deaths, but wide tails retain rebound, reporting-backlog, and peak-decline possibilities. Uganda remains the highest individual spillover-risk neighbour because the repository records its earlier 20-case episode with both imported and local cases, while border measures and the latest DRC endpoint temper the union probabilities modestly. Cases have lower present reporting completeness than deaths, and the recent-week cohort has median unreported shares of .340/.350 at the current week end for cases/deaths, with residual delay declining over four weeks. The five CSVs share the frame and are mutually coherent through a single scenario construction and the reconciliations above.
