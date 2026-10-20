# DRC reported confirmed counts forecast — 2026-10-20

## Scope, information cutoff, and sources

This is a population-level forecast of reported confirmed cases and reported confirmed deaths in DRC, keeping the two metrics separate. It does not forecast unreported infections, spillover, or a curve-shape event. All forecast arithmetic, scenario evaluation, sorting, and checking were done by hand. Tools were used only for directory discovery, reading, and writing/reviewing literal text; no code or calculator computed forecast values or intermediate quantities.

Repository sources actually read:

- `run-context.json`: forecast date **2026-10-20**, issue time **2026-10-20T00:35:36Z**, offline, counts-only numbers task.
- `bundle-metadata.json`: frozen bundle available at **2026-10-20T00:35:36Z**.
- `data/processed/DRC_numerical_data_daily.csv`: full national reference series through October 18. All observed outbreak counts used below come from its `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths` columns, apart from explicitly identified metadata disagreements.
- `data/processed/DRC_numerical_data_daily_metadata.json`: source coverage and fallback fields, October 18 anchor provenance, and same-date conflict records. Only numerical surveillance provenance was used; no external links were followed.
- `data/processed/outdated_INSP_reports.csv`: replacement history, including replacement of the October 1 report on October 4.
- `reasoning/2026-10-13_numbers-forecast.md`: newest mounted prior reasoning, read in full and reassessed.
- `prior_forecasts/numbers/2026-10-13.csv`: mounted prior quantiles, used for the exact-horizon comparison below.

Directory discovery found only numerical/provenance files under `data/`, including other-country series that were not used. No epidemiological narrative or intervention summary is mounted. No internet, operational biological material, or clinical instructions were retrieved or used. No older source mentioned inside the prior reasoning is treated as directly read in this run.

The frozen-bundle contract establishes availability by the shared issue time; every observation used has a report date before that time. Individual publication timestamps are not available for every row. The metadata's stale July 17 `checked_at` value is not used as an October publication timestamp. No unreported October 19–20 count is supplied from outside the series.

The metadata's upstream national files end October 16 at **9,415 cases / 4,536 deaths**, while the combined reference includes fallbacks through October 18 at **9,552 / 4,602**. This is a coverage difference, not a same-date count disagreement. An October 11 extraction conflict has **9,065** cases versus the reference's **9,066**; the latter is used. October 1, 4, 5, and 6 parser entries have **4 cases / 2 deaths**, versus reference counts respectively **8,376/4,042**, **8,603/4,148**, **8,665/4,178**, and **8,728/4,205**. These parser entries do not replace the reference. Older conflicts include August 8 alternative **4,209/1,916** versus reference **4,294/1,960**, and August 25 alternative deaths **2,755** versus reference **2,744**. These disagreements and replacement history motivate reporting uncertainty, not changes to the specified target series.

## Anchor and forecast intervals

The latest date on or before cutoff with either requested metric is **2026-10-18**. Both are present: anchor cases **9,552**, anchor deaths **4,602**. No metric needs carrying forward from an older date.

| Horizon | Horizon date, Sunday | Days from anchor | New-report interval, inclusive |
|---|---|---:|---|
| +1 | 2026-10-25 | 7 | October 19–25 |
| +2 | 2026-11-01 | 14 | October 26–November 1 |
| +3 | 2026-11-08 | 21 | November 2–8 |
| +4 | 2026-11-15 | 28 | November 9–15 |

These are the first four Sundays strictly after October 20. Calendar arithmetic: October 25 minus October 18 = **7** days; then 7 + 7 = **14**, 14 + 7 = **21**, and 21 + 7 = **28**. The first bridge happens to be seven days, including the gap between the anchor and issue date. It is not just the five days after the forecast date. Later increments each cover seven days. Counts concern reporting dates rather than onset dates.

## Recent dynamics and the prior forecast's observed outcome

Complete Sunday-to-Sunday changes in the reference series are:

| Interval | Confirmed cases | Confirmed deaths |
|---|---:|---:|
| September 13–20 | 7,733 − 7,258 = **475** | 3,732 − 3,510 = **222** |
| September 20–27 | 8,116 − 7,733 = **383** | 3,924 − 3,732 = **192** |
| September 27–October 4 | 8,603 − 8,116 = **487** | 4,148 − 3,924 = **224** |
| October 4–11 | 9,066 − 8,603 = **463** | 4,381 − 4,148 = **233** |
| October 11–18 | 9,552 − 9,066 = **486** | 4,602 − 4,381 = **221** |

Recent cases change by 463 − 487 = **−24**, then 486 − 463 = **+23**; deaths by 233 − 224 = **+9**, then 221 − 233 = **−12**. This supports a stable recent reporting level after the late-September rebound, with no evidence strong enough to extrapolate a persistent growth rate or impose a future turning point. As a reporting-window sensitivity check, October 10–17 adds 9,455 − 8,978 = **477** cases and 4,561 − 4,336 = **225** deaths, consistent with the central weekly levels chosen below. These overlapping windows are not independent observations.

The latest daily case increments include October 16–17: 9,455 − 9,415 = **40**, followed by October 17–18: 9,552 − 9,455 = **97**. Deaths add 4,561 − 4,536 = **25**, then 4,602 − 4,561 = **41**. These short reversals do not establish acceleration. October 7–8 have blank requested metrics; October 6–9 adds 8,914 − 8,728 = **186** cases and 4,315 − 4,205 = **110** deaths over three days, not one. Historically July 21–22 adds 2,905 − 2,536 = **369** cases and 1,269 − 1,033 = **236** deaths. Such jumps, blanks, and source conflicts allow reporting artifacts to distort the apparent daily curve. They do not identify which increase was a backlog release or surveillance expansion. Right-truncation and reporting-delay distributions cannot be estimated from this bundle, so no numerical correction for them is applied.

The mounted October 13 forecast has one elapsed horizon: **October 18**. Its eight-day bridge began after its October 10 anchor. Observed new counts are cases 9,552 − 8,978 = **574** and deaths 4,602 − 4,336 = **266**. Against medians **520** and **250**, observed-minus-forecast errors are **+54** and **+16**; 54/520 is approximately **10.4%**, and 16/250 = **6.4%**. Cumulative comparisons give the same errors: 9,552 − 9,498 = **54** and 4,602 − 4,586 = **16**.

Cases **574** lie between prior percentiles 60 and 65 (**560**, **580**); deaths **266** lie between percentiles 55 and 60 (**260**, **270**). Both are inside prior central 30% intervals, cases **[460,580]** and deaths **[220,280]**, and inside central 90% intervals **[320,700]** and **[150,340]**. Cases fall outside the central 20% interval **[480,560]**; deaths are inside **[230,270]**. Only this one horizon can be assessed; the prior's remaining Sundays are still future. One observation per metric cannot establish nominal coverage or justify narrowing uncertainty substantially.

I update the anchor, align smoothing to the now-observed Sundays, use three recent complete weeks, and revise the weekly levels upward. I retain the prior's useful scenario dependence structure and uncertainty scale as a modeling prior, but recalculate all levels and totals from current evidence. The first bridge is now seven rather than eight days. The prior's eight-day medians should therefore not be compared directly to the new seven-day medians as evidence of declining reports.

## Central levels, uncertainty judgments, and interventions

Cases: the three latest complete weeks give (487 + 463 + 486)/3 = (950 + 486)/3 = **1,436/3 = 478 2/3**, rounded to **480 per week**. Deaths independently give (224 + 233 + 221)/3 = (457 + 221)/3 = **678/3 = 226**, rounded to **225 per week**. Rounding to multiples of five avoids spurious precision. The seven-day bridge uses 480 × 7/7 = **480** cases and 225 × 7/7 = **225** deaths. Later marginal medians remain **480** and **225**, respectively. Their daily equivalents are 480/7, approximately **68.6**, and 225/7, approximately **32.1**; these are report rates, not infection rates.

Compared with the prior's first full-week medians, cases rise from **455** to **480**, a change of **25**, approximately **5.5%** of 455; deaths rise from **220** to **225**, a change of **5**, approximately **2.3%** of 220. The update is consistent with the prior's modest underprediction but comes from the observed series, not an automatic error correction. No additional growth or decline is imposed on the median. Death forecasts use their own series; they are not a fixed fraction of predicted cases. The bundle is too thin for a defensible cohort fatality estimate or death-delay model.

There is no mounted evidence quantifying pharmaceutical or other intervention reach, timing, or effect within this forecast window. Intervention effects already reflected in reported counts contribute to the estimated level. Future beneficial or adverse changes remain possible in the uncertainty scenarios. Neither an intervention-specific numerical benefit nor an assumption that interventions are absent is supported, so neither is imposed.

Interval calibration is judgmental: recent weekly reversals, reporting gaps, documented extraction conflicts, historical report jumps, and the single prior-horizon check inform the chosen spread. Empirical calibration at the nine requested levels cannot be established with this evidence. The probability labels are exact quantiles of the stated discrete distribution, not a claim of demonstrated repeated-sample coverage. The fairly broad prior uncertainty scale is retained after one acceptable outcome; the shorter bridge lowers its center but does not justify reducing the absolute spread while reporting uncertainty persists. Wider later intervals reflect increasing uncertainty about sustained trends, reporting activity, and future response effects.

## Joint predictive distribution and manual quantile construction

Choose k uniformly from the twenty integers **−9,−8,...,10**, each with probability **1/20 = 5%**. Set e = **+1** for odd k and **−1** for even k. Use the same k and e across all four intervals and both metrics. New-count paths are defined by:

| Metric | N1 | N2 | N3 | N4 |
|---|---|---|---|---|
| Cases | 480 + 20k + 40e | 490 + 30k − 50e | 480 + 40k + 80e | 480 + 40k − 80e |
| Deaths | 225 + 10k + 20e | 229 + 12k − 20e | 225 + 20k + 40e | 225 + 20k − 40e |

The coefficients are explicit forecasting judgments, not fitted parameters. Common k represents persistent differences in reporting level and trend; slopes **20,30,40,40** for cases and **10,12,20,20** for deaths make later uncertainty wider. The e terms represent temporary redistribution of reports between adjacent intervals. They are roughly fractions of a day to a little over a day of recent reports, and prevent perfect alignment of increment ranks. They are not an identified delay process. The large persistent component induces strong positive dependence across horizons; shared k also imposes aggregate co-movement between metrics without equating their trajectories. The exact alternation is a simplifying dependence assumption, not an epidemiological claim.

The N2 constants correct for discrete rank rearrangement. At its tenth sorted value, k = −2 and e = −1: cases 490 − 60 + 50 = **480**, deaths 229 − 24 + 20 = **225**. Thus these constants do not introduce an extra central increase. The other marginal medians equal their displayed constants. All path increments are nonnegative without clipping.

For every path, S_h = N1 + ... + N_h and C_h = anchor + S_h. Sum the path increments first, then sort. Quantiles use the inverse CDF: Q(p) is the smallest value with cumulative probability at least p. The requested percentiles **5,10,...,95** select sorted ranks **1,2,...,19** out of twenty. Rank 10 is the specified median; rank 20 completes the upper tail but is not exported. Discrete atoms can make inclusive interval coverage exceed its nominal percentage.

In CSV order, those ranks are **lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90**. Central interval endpoints are 45/55, 40/60, 35/65, 30/70, 25/75, 20/80, 15/85, 10/90, and 5/95 for 10%,20%,...,90%, respectively.

### Sorted new-count ledgers

The following are all twenty sorted values, obtained by hand substitution in the formulas. Each new-count CSV row is the first nineteen entries of its corresponding vector.

Cases:

- N1: `280,320,340,360,380,400,420,440,460,480,500,520,540,560,580,600,620,640,660,700`
- N2: `170,230,290,300,350,360,410,420,470,480,530,540,590,600,650,660,710,720,780,840`
- N3: `80,160,200,240,280,320,360,400,440,480,520,560,600,640,680,720,760,800,840,920`
- N4: `40,120,200,240,280,320,360,400,440,480,520,560,600,640,680,720,760,800,880,960`

Deaths:

- N1: `125,145,155,165,175,185,195,205,215,225,235,245,255,265,275,285,295,305,315,335`
- N2: `101,125,149,153,173,177,197,201,221,225,245,249,269,273,293,297,317,321,345,369`
- N3: `25,65,85,105,125,145,165,185,205,225,245,265,285,305,325,345,365,385,405,445`
- N4: `5,45,85,105,125,145,165,185,205,225,245,265,285,305,325,345,365,385,425,465`

Worked lower-tail substitutions: N1 minima occur at k = −8, e = −1: cases 480 − 160 − 40 = **280**, deaths 225 − 80 − 20 = **125**. N2 minima occur at k = −9, e = +1: cases 490 − 270 − 50 = **170**, deaths 229 − 108 − 20 = **101**. N3 minima at k = −8 are 480 − 320 − 80 = **80** and 225 − 160 − 40 = **25**. N4 minima at k = −9 are 480 − 360 − 80 = **40** and 225 − 180 − 40 = **5**.

As a complete path example, k = 0 and e = −1 give case increments **(440,540,400,560)** and death increments **(205,249,185,265)**. Case running sums are 440, 440 + 540 = **980**, 980 + 400 = **1,380**, 1,380 + 560 = **1,940**. Death sums are 205, 205 + 249 = **454**, 454 + 185 = **639**, 639 + 265 = **904**. This path's final totals are 9,552 + 1,940 = **11,492** cases and 4,602 + 904 = **5,506** deaths.

### Running sums, cumulative quantiles, and anchor arithmetic

Adding the four increment formulas on each path gives:

| Metric | S1 | S2 | S3 | S4 |
|---|---|---|---|---|
| Cases | N1 | 970 + 50k − 10e | 1,450 + 90k + 70e | 1,930 + 130k − 10e |
| Deaths | N1 | 454 + 22k | 679 + 42k + 40e | 904 + 62k |

Hand additions for cases: constants 480 + 490 = **970**, +480 = **1,450**, +480 = **1,930**; k coefficients 20 + 30 = **50**, +40 = **90**, +40 = **130**; e coefficients 40 − 50 = **−10**, +80 = **70**, −80 = **−10**. Death constants 225 + 229 = **454**, +225 = **679**, +225 = **904**; k coefficients 10 + 12 = **22**, +20 = **42**, +20 = **62**; e coefficients 20 − 20 = **0**, +40 = **40**, −40 = **0**.

S2 and S4 are increasing in k for both metrics. For S3 the sorted k order for both metrics is **−8,−9,−6,−7,−4,−5,−2,−3,0,−1,2,1,4,3,6,5,8,7,10,9**. For example, case S3 at −8 is 1,450 − 720 − 70 = **660**, and at −9 is 1,450 − 810 + 70 = **710**. Death S3 at these k values is 679 − 336 − 40 = **303**, then 679 − 378 + 40 = **341**. Substitution and sorting give these full ledgers:

Cases:

- S2: `510,580,610,680,710,780,810,880,910,980,1010,1080,1110,1180,1210,1280,1310,1380,1410,1480`
- S3: `660,710,840,890,1020,1070,1200,1250,1380,1430,1560,1610,1740,1790,1920,1970,2100,2150,2280,2330`
- S4: `750,900,1010,1160,1270,1420,1530,1680,1790,1940,2050,2200,2310,2460,2570,2720,2830,2980,3090,3240`

Deaths:

- S2: `256,278,300,322,344,366,388,410,432,454,476,498,520,542,564,586,608,630,652,674`
- S3: `303,341,387,425,471,509,555,593,639,677,723,761,807,845,891,929,975,1013,1059,1097`
- S4: `346,408,470,532,594,656,718,780,842,904,966,1028,1090,1152,1214,1276,1338,1400,1462,1524`

For S1 use the N1 ledgers. Every cumulative CSV entry is the matching first-nineteen S entry plus **9,552** for cases or **4,602** for deaths. These formulas, complete ledgers, and anchor-addition rule trace every quantile without adding marginal increment quantiles.

Worked cumulative additions at +1: case lo90 9,552 + 280 = **9,832**, median 9,552 + 480 = **10,032**, hi90 9,552 + 660 = **10,212**. Death lo90 4,602 + 125 = **4,727**, median 4,602 + 225 = **4,827**, hi90 4,602 + 315 = **4,917**. The other sixteen quantiles at +1 follow the same addition, as required.

Later case medians: 9,552 + 980 = **10,532**; 9,552 + 1,430 = **10,982**; 9,552 + 1,940 = **11,492**. Later death medians: 4,602 + 454 = **5,056**; 4,602 + 677 = **5,279**; 4,602 + 904 = **5,506**. At +4 the case central 90% endpoints are 9,552 + 750 = **10,302** and 9,552 + 3,090 = **12,642**; deaths are 4,602 + 346 = **4,948** and 4,602 + 1,462 = **6,064**.

Quantiles generally do not add. At +2, marginal case medians sum to 480 + 480 = **960**, but median S2 is **980**; death medians sum to 225 + 225 = **450**, but median S2 is **454**. Similarly case 5th-percentile increments sum to 280 + 170 = **450**, while the 5th percentile of S2 is **510**. Only +1 guarantees anchor plus the matching new quantile at every percentile. A vector of cumulative marginal medians need not itself be a single sample path.

## Uncertainty widths, limitations, and manual checks

New central 90% widths for cases are 660 − 280 = **380**, 780 − 170 = **610**, 840 − 80 = **760**, and 880 − 40 = **840**. Death widths are 315 − 125 = **190**, 345 − 101 = **244**, 405 − 25 = **380**, and 425 − 5 = **420**. All intervals are seven days here, so widening reflects forecast distance rather than interval duration. The +1 bridge includes the unreported days after the anchor; treating it as only five days would understate both expected reports and uncertainty.

Cumulative central 90% widths are unchanged by adding the anchor. Cases: **380**, 1,410 − 510 = **900**, 2,280 − 660 = **1,620**, and 3,090 − 750 = **2,340**. Deaths: **190**, 652 − 256 = **396**, 1,059 − 303 = **756**, and 1,462 − 346 = **1,116**. The strong persistent dependence causes cumulative uncertainty to grow substantially despite partial cancellation of temporary timing terms.

The scenario distribution has finite support and coarse 5% masses; it can miss exceptional reporting interruptions or dumps. It assumes nonnegative future reported increments, as required for this artifact, and does not model downward revisions of cumulative totals. Exact timing cancellation and shared ranks across metrics are simplifying assumptions. The source data support forecasting aggregate reported counts, but are too thin for validated probability calibration, intervention attribution, or separate estimation of ascertainment and reporting delays.

Manual artifact checks completed against the formulas and ledgers:

- **16 rows**: four horizons in each of cases/new, cases/cumulative, deaths/new, deaths/cumulative. The header contains the exact requested eight identifying fields and nineteen quantile fields.
- All forecast quantiles are nonnegative integers, ordered lo90 through median to hi90. The lowest scenario increment is **5** deaths, so every path is nonnegative without truncation.
- On every path cumulative = anchor + the running sum of new increments. Thus each cumulative path, and each corresponding marginal quantile across horizons, is non-decreasing and at least its metric's anchor. The exported cumulative rows were checked against this ordering as well.
- Every +1 cumulative quantile equals the matching +1 new quantile plus its anchor; +2 through +4 use sorted running sums instead of adding marginal quantiles.
- Horizon dates are October 25, November 1, November 8, November 15; days from anchor are **7,14,21,28**. Each new interval covers the dates specified above.
- All current-outbreak figures trace to the reference CSV or explicitly identified metadata fields; prior predictions trace to the mounted prior CSV. All model constants and rounding choices are labeled as judgments.
- The prior's October 18 endpoint was compared with observations; no future prior endpoint was scored. The current output uses freshly calculated levels and totals.

Output: `forecasts/numbers/2026-10-20.csv`. No existing same-date output or reasoning file was present, so no version suffix was needed.
