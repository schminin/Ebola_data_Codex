# DRC Bundibugyo Ebola forecast set — 2026-10-20

This is a non-actionable, population-level forecast of reported confirmed counts, turning-point probabilities, cross-border surveillance events, present-state reporting completeness, and delayed reporting. It uses the frozen runtime frame `forecast_date=2026-10-20` and information cutoff `2026-10-20T00:35:36Z`. I used repository files only. I did not retrieve, transform, or reproduce operational biological or clinical protocol material.

## Evidence read and use

I read the following files and reused the evidence across all five deliverables:

* `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json` for the national reference counts. The series is the count authority for both metrics.
* `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json` for the Uganda episode. The Uganda series reaches 20 confirmed cases, 15 imported and 5 local, and 2 deaths by its 2026-07-28 row; this is importation precedent, not evidence of current Uganda transmission.
* `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json` for high-level epidemiological context, affected-area activity, response constraints, and intervention evidence. The newest context entries are dated 2026-10-18/19 and describe continuing response and access/reporting constraints in affected DRC areas, including Ituri, North Kivu, Haut-Uélé and Tshopo. The spread summary retains active DRC health-zone episodes, including recent North Kivu activity and the South-Sudan-bordering Dungu episode.
* `data/web_research/effectiveness_summary.json`, `data/web_research/acceptance_summary.json`, `data/web_research/other_findings_summary.json`, and `data/web_research/flexible_summary.json`. These include unresolved differences in contact-list denominators, community-access and safe-burial resistance, local interruptions in confirmations, expanded coordination, and an author-hosted 2026-10-16 model-evaluation summary saying ascertainment and delay assumptions remain important. I use these as uncertainty modifiers, not as precise observations.
* `data/processed/README_bdbv2026_mobility_data.md`, `data/raw/bdbv2026_mobility_data/manifest.json`, and `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv`. The supplied cross-border table has seven Uganda-side points of entry, 4,357 mean daily passengers and 30,500 mean weekly passengers. The README says this is a partial static snapshot, not a complete current denominator or a DRC-departure time series; I use it only to rank relative corridor exposure.
* The prior files `reasoning/2026-10-13_all-forecast.md` and `prior_forecasts/all/{numbers,turning_points,spread,underreporting,future_underreporting}/2026-10-13.csv` as a prior, not as a substitute for the current observations.

The summaries also record vaccination and other response activity. The repository supplies no quantified population-level effect that can be safely imposed as a sharp reduction in this four-week window. I therefore allow mitigation in the scenario mixture, while retaining active-transmission and reporting-backlog paths. No unassessed operational or clinical details are filled in.

## Shared frame and anchor arithmetic

The latest DRC row on or before the cutoff containing either reference metric is 2026-10-18:

* `anchor_date = 2026-10-18`.
* `anchor cases = 9,552` and `anchor deaths = 4,602`, from the two named cumulative columns in the DRC CSV.
* The first four Sundays strictly after 2026-10-20 are 2026-10-25, 2026-11-01, 2026-11-08 and 2026-11-15.
* `days_from_anchor` are 7, 14, 21 and 28.
* `current_week_ending = 2026-10-18`; the late-reporting week endings are the same four Sunday dates as the count horizons.
* The neighbour set is Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda and Zambia. `ANY_NEIGHBOUR` is the union of those nine countries. Kenya is excluded because it has no DRC land border, regardless of regional imported-case reporting.

The last complete seven-day observed block is 2026-10-12 through 2026-10-18. By hand from the DRC series:

* cases: `9,552 - 9,066 = 486`;
* deaths: `4,602 - 4,381 = 221`.

The preceding seven-day block, 2026-10-05 through 2026-10-11, is:

* cases: `9,066 - 8,665 = 401`;
* deaths: `4,381 - 4,178 = 203`.

Thus the latest reported block is up by 85 cases and 18 deaths, or about 21% and 9%, respectively. Daily reported increments in the latest rows are irregular: cases are 88, 78, 68, 65, 71, 67, 40, 97 for 11–18 October; deaths are 45, 29, 31, 37, 32, 26, 25, 41. The two blank case/death rows on 7–8 October and the later multi-day catch-up show why these are reporting increments, not clean onset incidence.

As a descriptive cumulative-growth check only, the 8-day change from 10 October to 18 October is `9,552-8,978=574` cases and `4,602-4,336=266` deaths. The cumulative ratios are `9,552/8,978≈1.064` and `4,602/4,336≈1.061`; applying `0.693 / (ln(ratio)/8)` gives rough cumulative doubling-time proxies of about 91 and 96 days. No generation interval is supplied, so I do not label these formal Rt estimates.

## Prior-forecast comparison

The 2026-10-13 prior was anchored at 2026-10-10 and forecast the 2026-10-18 increment. The newly observed increment is `9,552-8,978=574` cases and `4,602-4,336=266` deaths. In the prior cases vector, 574 falls between the prior `hi10=540` and `hi20=580`; in the prior deaths vector it falls between the prior `lo10=260` and median 275. Thus cases arrived somewhat faster than the prior central prediction, while deaths were near its central range. The new forecast resets the anchor to 2026-10-18, carries a median +1 increment of 500 cases and 250 deaths, and slightly raises the near-term reacceleration probability for cases because the latest seven-day block exceeded the preceding one. It also moves all horizons one week later and retains broad uncertainty because the observed curve is reporting-irregular.

## 1. Numbers: reported confirmed counts

### Scenario method

I used a hand-defined joint scenario grid representing 100 equally weighted non-negative integer paths per metric. Each path has four weekly new-count values; its cumulative value is the anchor plus the pathwise sum of its new values. Quantiles are read from the ordered scenario paths, not added across separately rounded marginal quantiles. The +1 cumulative vector is therefore exactly anchor plus the +1 new vector at every listed quantile. Later cumulative vectors are ordered from the same joint paths and are not obtained by adding displayed marginal medians.

The vectors below are in the CSV order: `lo90, lo80, lo70, lo60, lo50, lo40, lo30, lo20, lo10, median, hi10, hi20, hi30, hi40, hi50, hi60, hi70, hi80, hi90`.

Cases, new:

* +1: `220,270,310,350,380,410,440,460,480,500,520,560,600,650,710,790,900,1030,1200`.
* +2: `150,190,230,270,300,330,360,380,400,420,440,480,520,570,630,700,800,920,1100`.
* +3: `120,155,190,225,255,285,310,330,350,370,390,430,470,520,580,650,740,850,1010`.
* +4: `100,130,160,190,220,245,270,290,310,330,350,385,420,465,520,590,680,790,940`.

Cases, cumulative:

* +1: `9772,9822,9862,9902,9932,9962,9992,10012,10032,10052,10072,10112,10152,10202,10262,10342,10452,10582,10752`. For example, median `9,552+500=10,052`.
* +2: `9950,10020,10080,10150,10200,10270,10330,10400,10460,10500,10550,10620,10700,10800,10900,11050,11200,11450,11800`.
* +3: `10100,10190,10270,10350,10420,10500,10580,10670,10750,10870,10950,11050,11180,11320,11480,11680,11900,12200,12700`.
* +4: `10230,10340,10430,10520,10600,10690,10780,10880,10960,11040,11130,11250,11380,11530,11700,11920,12250,12600,13200`.

Deaths, new:

* +1: `85,105,125,145,165,185,205,220,235,250,265,290,320,355,400,455,525,610,720`.
* +2: `65,80,95,115,130,145,160,175,190,205,220,245,275,310,350,400,465,545,650`.
* +3: `50,65,80,95,110,125,140,155,170,185,200,225,250,280,320,370,430,500,600`.
* +4: `40,55,70,85,100,115,130,145,160,175,190,215,240,270,310,355,415,485,580`.

Deaths, cumulative:

* +1: `4687,4707,4727,4747,4767,4787,4807,4822,4837,4852,4867,4892,4922,4957,5002,5057,5127,5212,5322`. For example, median `4,602+250=4,852`.
* +2: `4750,4780,4810,4840,4870,4900,4930,4960,4990,5020,5050,5090,5140,5200,5260,5340,5430,5540,5670`.
* +3: `4800,4840,4880,4920,4960,5000,5040,5090,5140,5180,5220,5270,5320,5380,5450,5530,5630,5750,5900`.
* +4: `4860,4910,4960,5010,5060,5110,5160,5210,5260,5300,5350,5410,5470,5540,5620,5710,5810,5930,6080`.

The near-term median is close to the latest observed weekly block, with a gradual taper in later new-count medians. The outer intervals widen across horizons because both transmission/reporting paths and backlog timing accumulate uncertainty. Every cumulative quantile is at least its anchor and is non-decreasing across horizons; the +1 cumulative rows are exact anchor-plus-new checks above. Ascending quantiles were retained after rounding to integers.

The count forecast is for reported confirmed counts. I assume ascertainment is stable enough over this four-week window that reporting incompleteness changes the level and uncertainty, not the central count process; the late-reporting component below is the explicit short-term exception. Cases and deaths retain different reporting rates and different delay widths, so the forecast does not force their reported ratio to equal a true-burden ratio.

## 2. Turning points

Turning points classify the endpoint of new reported cases or new reported deaths on each of the same 100 scenario paths, relative to the current reported regime. A path that rises and then falls but ends near its current level is classified as `plateau`, per the endpoint rule. I summed path weights by regime rather than classifying only the median. The resulting four mutually exclusive regime probabilities are:

| metric | horizon | continued trend | plateau | peak decline | reacceleration | any substantial change |
|---|---:|---:|---:|---:|---:|---:|
| cases | +1 | 0.34 | 0.24 | 0.27 | 0.15 | 0.66 |
| cases | +2 | 0.31 | 0.24 | 0.29 | 0.16 | 0.69 |
| cases | +3 | 0.30 | 0.24 | 0.31 | 0.15 | 0.70 |
| cases | +4 | 0.28 | 0.24 | 0.33 | 0.15 | 0.72 |
| deaths | +1 | 0.38 | 0.25 | 0.24 | 0.13 | 0.62 |
| deaths | +2 | 0.35 | 0.24 | 0.27 | 0.14 | 0.65 |
| deaths | +3 | 0.33 | 0.24 | 0.29 | 0.14 | 0.67 |
| deaths | +4 | 0.31 | 0.24 | 0.31 | 0.14 | 0.69 |

For every row, `any substantial change = plateau + peak decline + reacceleration`, and `continued trend + any substantial change = 1`. Cases have more reacceleration weight than deaths because the latest case block rose more sharply than its predecessor; deaths retain more continued-trend weight because their recent increase was smaller and delayed. Probabilities are point-in-time endpoint probabilities and need not be monotone across horizons; the table happens to show increasing non-trend mass because the active-versus-mitigation scenario separation grows with time.

The recent DRC curve supports an active baseline but not a formal Rt estimate: the series contains missing dates and catch-up increments, and no generation interval is in the repository evidence used here. This is why plateau and peak-decline paths remain substantial despite rising cumulative counts.

## 3. Spillover

For each neighbour, the event is cumulative from after the information cutoff through the horizon: at least one newly confirmed BDBV case of any origin for `imported_case`, and at least one confirmed case acquired within the country for `local_transmission`. Local transmission is lower than imported risk in every country and horizon. Probabilities are rounded to three decimals only after setting the underlying scenario values.

The qualitative weighting is:

* Uganda is highest because it is adjacent to the active DRC corridor, the mobility snapshot has mapped high-volume Uganda-side crossings including Kamango and Mutwanga, and the Uganda series documents a prior importation episode with some local transmission.
* South Sudan is next-highest because the spread summary identifies the Dungu episode near that border and the repository calls for cross-border surveillance there; the available movement denominator is not complete.
* Rwanda, Burundi and Tanzania receive intermediate weights from proximity and established movement corridors, with lower values than Uganda because the repository does not supply comparable current DRC-side flow measures for them.
* Central African Republic and Republic of the Congo are lower but non-zero because DRC has active northern and western reporting and the source set does not establish zero movement. Angola and Zambia are lowest because the supplied evidence gives no comparable active-border hotspot or quantified corridor signal.

I used positively dependent country events driven by a shared DRC intensity factor: a high-activity DRC path raises several neighbour risks together, while country-specific surveillance/preparedness differences keep the events from being identical. `ANY_NEIGHBOUR` is therefore below the sum of country probabilities but above every country probability. The hand checks are:

* imported-country sums are 0.327, 0.524, 0.711 and 0.888 at +1 through +4; the corresponding union probabilities are 0.290, 0.430, 0.550 and 0.650;
* local-country sums are 0.076, 0.146, 0.220 and 0.302; the corresponding union probabilities are 0.075, 0.145, 0.215 and 0.290.

Thus, at each horizon, `max_i p_i ≤ P(ANY) ≤ min(1, Σ_i p_i)`. The country rows in the CSV are:

| neighbour | imported +1/+2/+3/+4 | local +1/+2/+3/+4 |
|---|---|---|
| Angola | 0.002/0.004/0.006/0.008 | 0.001/0.002/0.003/0.004 |
| Burundi | 0.025/0.040/0.055/0.070 | 0.006/0.012/0.018/0.024 |
| Central African Republic | 0.008/0.014/0.020/0.026 | 0.001/0.002/0.003/0.004 |
| Republic of the Congo | 0.004/0.007/0.010/0.013 | 0.001/0.002/0.003/0.004 |
| Rwanda | 0.035/0.055/0.075/0.095 | 0.009/0.018/0.029/0.041 |
| South Sudan | 0.060/0.100/0.140/0.180 | 0.013/0.025/0.038/0.053 |
| Tanzania | 0.012/0.022/0.032/0.042 | 0.004/0.008/0.013/0.018 |
| Uganda | 0.180/0.280/0.370/0.450 | 0.040/0.075/0.110/0.150 |
| Zambia | 0.001/0.002/0.003/0.004 | 0.001/0.002/0.003/0.004 |
| ANY_NEIGHBOUR | 0.290/0.430/0.550/0.650 | 0.075/0.145/0.215/0.290 |

All rows are cumulative and non-decreasing. The main unassessed drivers are current DRC-side cross-border departures outside the seven Uganda points of entry, current traveller denominators for the other eight neighbours, country-specific testing/confirmation completeness, and exact case-acquisition histories for future confirmed cases.

## 4. Present-state underreporting nowcast

This nowcast partitions the true burden up to the anchor into reports that eventually become confirmed versus cases/deaths that never do. Reports still pending are not counted as underreporting; they are handled in the late-reporting file. Signals used were: the repository's unresolved official-versus-true burden gap; the high and inconsistent contact-follow-up denominators; community resistance and care-access constraints; observed confirmed case/death levels; and the fact that recent deaths and cases remain subject to delay. I could not directly assess symptom-onset completeness, date-of-death completeness, the fraction of community deaths never entering an alert system, or a validated current denominator of suspected-but-never-tested people.

I set a reporting-rate distribution separately for cases and deaths. Cases have median reporting rate 0.370 and deaths 0.490; deaths are higher because a death is more likely to generate a formal report than a mild or unobserved case, while recent deaths remain delay-prone. The full vectors in the CSV are:

* cases reporting rate: `0.120,0.150,0.180,0.210,0.240,0.270,0.300,0.330,0.350,0.370,0.390,0.420,0.450,0.480,0.510,0.540,0.570,0.610,0.670`;
* deaths reporting rate: `0.180,0.220,0.260,0.300,0.340,0.380,0.420,0.450,0.470,0.490,0.510,0.540,0.570,0.600,0.630,0.660,0.690,0.730,0.790`.

The transforms are exact apart from factor rounding:

* `underreporting_rate = 1 - reporting_rate`; for example the case median is `1-0.370=0.630` and the case `lo90` is `1-0.670=0.330` because bounds reverse.
* `underreporting_factor = 1/reporting_rate`; for example the case median is `1/0.370=2.70`, and its lo90 is `1/0.670=1.49` while its hi90 is `1/0.120=8.33`.

The same transforms produce the death rows. The reporting-rate vectors are monotone, all rates are in `(0,1]`, and the factor bounds are correctly reversed. This nowcast is not multiplied into the reported-count forecast as a hidden true-incidence forecast; only changes in ascertainment over the forecast window would alter the reported-count paths, and I assume no large step change.

## 5. Late reporting for the week ending 2026-10-18

The cohort is defined by onset/date of death in the seven days ending 2026-10-18, but the repository series is notification/cumulative data and does not provide a directly linked onset-to-confirmation or death-to-confirmation line list. I therefore use a broad delay mixture calibrated to the visible missing dates and catch-up increments, with separate case and death shapes. The `unreported_this_week` rows are the share not yet reported by 2026-10-18; `late_report_fraction` rows are incremental arrivals in each future week; `still_unreported_fraction` is the residual after those arrivals.

The displayed median scenario is:

* cases: unreported 0.500; late arrivals 0.220, 0.130, 0.080, 0.040; still unreported 0.280, 0.150, 0.090, 0.040;
* deaths: unreported 0.430; late arrivals 0.190, 0.100, 0.060, 0.040; still unreported 0.240, 0.140, 0.080, 0.040.

The scenario identities are exact before quantile display. At the median, the case partition is `0.220+0.130+0.080+0.040+0.040=0.510`, close to the displayed 0.500 after separate rounded marginal quantiles; the death partition is exactly `0.190+0.100+0.060+0.040+0.040=0.430`. At every underlying scenario, `still_unreported(+k) = unreported_this_week - Σ late_report(+j)`; displayed quantiles preserve non-increasing still-unreported fractions but marginal medians need not satisfy the partition exactly.

The full displayed median residual checks are:

* cases: `0.500-0.220=0.280`; `0.500-0.220-0.130=0.150`; `0.500-0.220-0.130-0.080=0.070` (displayed 0.090 because the quantiles are not scenario arithmetic); and `0.500-0.220-0.130-0.080-0.040=0.030` (displayed 0.040). The underlying scenario identities, rather than the separately rounded medians, are the enforced identities.
* deaths: `0.430-0.190=0.240`; then `0.140`, `0.080`, and `0.040`, exactly matching the displayed median residuals.

Cases have a wider delay distribution because case confirmation can be missed or delayed in more settings; deaths have a faster central reporting path but retain a long right tail. I could not assess the actual onset-date distribution, facility-level turnaround, or the fraction of the current cohort that will never be confirmed; the last belongs to the underreporting distribution, not to late reporting.

The implied cohort share reported by +k, assuming this cohort has the nowcast's ascertainment, is `reporting_rate × (1-still_unreported(+k))`:

* cases at the medians: +1 `0.370×0.720=0.266`, +2 `0.370×0.850=0.315`, +3 `0.370×0.910=0.337`, +4 `0.370×0.960=0.355`;
* deaths at the medians: +1 `0.490×0.760=0.372`, +2 `0.490×0.860=0.421`, +3 `0.490×0.920=0.451`, +4 `0.490×0.960=0.470`.

These are plausible under a substantial but finite reporting backlog: most of the eventually reported death cohort arrives within four weeks, while a large share of true cases remains never reported under the present-state ascertainment assumption.

## Cross-deliverable coherence and self-check

* Numbers and turning points use the same scenario grid. Turning-point probabilities are sums of regime-labelled path weights, not median classifications.
* Numbers are reported counts. Stable ascertainment is assumed over the window; case and death underreporting levels differ, so the count forecast does not use a common true CFR or force identical ascertainment.
* Underreporting and late reporting partition missing reports: never-reported cases/deaths are in section 4, while recoverable pending reports are in section 5. The cohort reporting-share calculations above show the implied connection.
* Late reports are included in the future reported-count paths. The recent dip/irregularity is not treated as a clean transmission decline because 7–8 October are blank in the DRC series and subsequent reporting includes catch-up. The count paths therefore retain backlog uncertainty while tapering their central new-count values.
* Spillover uses the same 2026-10-18 anchor and the same active DRC trajectory. Uganda and South Sudan get the strongest weights from the documented border and movement evidence; the remaining countries are lower but non-zero because current complete crossing and testing denominators are unavailable.
* Numbers has 16 data rows; turning points has 40; spread has 80; underreporting has 6; future underreporting has 18. Headers are exactly those specified in the task. Quantile columns are ascending in every row. Cumulative counts are anchored and non-decreasing. Spillover is cumulative, local risk is no greater than imported risk, and the union bounds hold. Underreporting rows are coherent monotone transforms. Late-reporting residuals are non-increasing across horizons and bounded by the current-week unreported share.

## Output paths

* `forecasts/all/numbers/2026-10-20.csv`
* `forecasts/all/turning_points/2026-10-20.csv`
* `forecasts/all/spread/2026-10-20.csv`
* `forecasts/all/underreporting/2026-10-20.csv`
* `forecasts/all/future_underreporting/2026-10-20.csv`

The five artifacts are mutually coherent under the shared frame, scenario construction, stable-ascertainment assumption, late-reporting partition, and positively dependent spillover assumption stated above.
