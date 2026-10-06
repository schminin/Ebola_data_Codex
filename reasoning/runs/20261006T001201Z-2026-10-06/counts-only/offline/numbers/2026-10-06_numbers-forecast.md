# DRC reported confirmed counts forecast — 2026-10-06

## Scope, evidence, and cutoff

This is a population-level forecast of reported confirmed cases and reported confirmed deaths, separately, for DRC. It estimates neither unreported infections, a curve-shape event, nor spillover. All forecast arithmetic, scenario evaluation, and sorting were done by hand. Tools were used only for repository discovery, reading, directory creation, and writing/reviewing literal text; no code or scripts computed forecast values or intermediate quantities.

Files actually read for this run:

- `run-context.json`: forecast date **2026-10-06**, shared issue time **2026-10-06T14:39:38Z**, offline counts-only setting.
- `bundle-metadata.json`: frozen bundle available at that same issue time.
- `data/processed/DRC_numerical_data_daily.csv`: full reference series read, ending October 2. Every observed case/death count used below comes from `national_cumulative_confirmed_cases` or `national_cumulative_confirmed_deaths`, except explicitly identified metadata conflicts.
- `data/processed/DRC_numerical_data_daily_metadata.json`: opening latest-value/provenance fields, October 1 fallback identification, and conflict records read. Its latest confirmed values agree with the reference series.
- `data/processed/outdated_INSP_reports.csv`: report replacement history, including replacement of the October 1 report on October 4. This is provenance evidence, not a replacement count series.
- `reasoning/2026-09-29_numbers-forecast.md`: newest mounted prior reasoning, treated as a prior judgment to update.
- `prior_forecasts/numbers/2026-09-29.csv`: mounted prior forecast, used for the retrospective comparison below.

Directory discovery found only processed numerical/provenance data, including other-country files that were not used. No epidemiological narrative or intervention summary was mounted. No internet was used, and no operational biological or clinical content was retrieved or included.

Only the frozen bundle available at or before the issue time is used. The metadata's top-level `checked_at` is July 17 even though its contents extend into October; that field does not independently verify publication times for individual records. Availability is established by the supplied frozen-bundle contract, not inferred from that stale field. No October 3–6 counts are invented.

Source disagreements: on August 8 metadata gives an alternative 4,209 cases/1,916 deaths, versus reference 4,294/1,960; on August 25 alternative deaths are 2,755 versus reference 2,744. For October 1 the parser metadata gives 4 cases and 2 deaths whereas the retained national values are **8,376 and 4,042**. I use the reference series without substitution; the tiny parser values are an extraction conflict, not evidence of a cumulative collapse. The replacement log and conflicts strengthen the case for reporting uncertainty. The prior reasoning described September 16 deaths as missing, but the current reference has 3,605; its earlier description is not carried forward as current evidence.

## Anchor and calendar

The latest date on or before the cutoff with either requested cumulative metric is **2026-10-02**. Both are reported on that date, so the anchor is **8,442 confirmed cases and 4,080 confirmed deaths**, with no metric carried forward from an older date.

| Horizon | First four Sundays strictly after issue date | Days from anchor | New-count interval, inclusive |
|---|---|---:|---|
| +1 | 2026-10-11 | 9 | October 3–11 |
| +2 | 2026-10-18 | 16 | October 12–18 |
| +3 | 2026-10-25 | 23 | October 19–25 |
| +4 | 2026-11-01 | 30 | October 26–November 1 |

Hand calendar arithmetic: October 11 minus October 2 is 9 days, followed by 9 + 7 = 16, 16 + 7 = 23, and 23 + 7 = 30. The first interval includes the reporting gap before issue time. The other three increments each cover seven days. These are reported-count increases, not onset-date incidence.

## Recent dynamics and what the prior comparison permits

Comparable Friday-to-Friday changes ending at the newest report:

| Reporting interval | Confirmed cases | Confirmed deaths |
|---|---:|---:|
| September 11–18 | 7,614 − 7,113 = 501 | 3,676 − 3,437 = 239 |
| September 18–25 | 7,989 − 7,614 = 375 | 3,852 − 3,676 = 176 |
| September 25–October 2 | 8,442 − 7,989 = 453 | 4,080 − 3,852 = 228 |

Case changes first fell by 126/501, approximately 25.1%, then rose by 78/375 = 20.8%. Death changes fell by 63/239, approximately 26.4%, then rose by 52/176, approximately 29.5%. Alternative Sunday windows show September 13–20 cases 7,733 − 7,258 = 475 and deaths 3,732 − 3,510 = 222, then September 20–27 cases 8,116 − 7,733 = 383 and deaths 3,924 − 3,732 = 192. These overlapping windows are not independent evidence. Together they show a September decline followed by a recent increase, insufficient to justify extending either trend mechanically.

The latest three daily changes are cases 8,300 − 8,224 = 76, 8,376 − 8,300 = 76, and 8,442 − 8,376 = 66; deaths are 4,018 − 3,982 = 36, 4,042 − 4,018 = 24, and 4,080 − 4,042 = 38. Thus the recent weekly rise does not come from a single last-day spike. For historical scale, July 22 added 2,905 − 2,536 = 369 cases and 1,269 − 1,033 = 236 deaths. A jump alone cannot identify a backlog. No onset-date, delay, or surveillance-volume series is available to identify backlog clearance, testing scale-up, or right-truncation separately. I include reporting uncertainty but apply no unsupported numerical correction for those processes.

The prior's October 4 horizon has passed in calendar time, but the current series ends October 2. No prior target Sunday has an observed exact endpoint, so exact errors and interval coverage cannot be scored. From the prior September 26 anchor to October 2, six of its eight bridging days have reported: cases 8,442 − 8,067 = 375 and deaths 4,080 − 3,901 = 179. For a pace comparison only, eight-day equivalents are 375 × 8/6 = 3,000/6 = **500** cases and 179 × 8/6 = 1,432/6 = **238.67** deaths. These exceed its first-interval medians of 460 and 230 by 40 and 8.67. They are not observed October 4 totals and are not used as synthetic observations.

The partial comparison and the newly observed weekly increase favor higher central forecasts than the prior's gently declining projection. I update the anchor, lengthen the bridge from eight to nine days, raise central increments, and allow roughly steady weekly central counts thereafter. I retain the useful joint-scenario structure but select new levels and spreads from the current evidence. This is not evidence of demonstrated undercoverage, so no empirical recalibration claim is made.

## Central forecasts and uncertainty judgments

For cases, the newest week gives a daily reported rate 453/7 = **64.71**, approximately. Its nine-day bridge equivalent is 453 × 9/7 = 4,077/7 = **582.43**, rounded to a marginal median of **585**. The next seven-day median is **455**, rounding 453 to the nearest five; later medians are **450 and 450**, a small judgmental smoothing of 455 by 5/455, approximately 1.1%, followed by a flat central path. This avoids extrapolating a single week's 20.8% increase or imposing another decline. It does not identify or forecast a turning-point event.

Deaths are projected from their own reporting series. The latest rate is 228/7 = **32.57**, approximately; the bridge is 228 × 9/7 = 2,052/7 = **293.14**, rounded to **295**. Subsequent seven-day medians are **230, 230, 230**, rounding 228 to the nearest five and maintaining that level. The latest reporting increment ratio is 228/453, approximately **50.3%**; forecast marginal ratios 295/585, approximately 50.4%, 230/455, approximately 50.5%, and 230/450, approximately 51.1%, are consistency checks only. They are not cohort fatality estimates, and deaths are not calculated by multiplying future cases by a fixed fatality ratio. The data cannot identify a defensible death-delay distribution.

There is no mounted evidence with which to quantify a separate pharmaceutical or other intervention effect in this forecast window. I neither assume interventions are absent nor impose an efficacy or rollout adjustment. Any effects already reflected in reported trends enter through the observations; possible future changes enter through uncertainty. The data are too thin for attribution, delay estimation, or an empirically verified probability calibration.

The intervals are judgmentally calibrated to the observed reversals, reporting irregularities, source conflicts, and the nine-day bridge. Later interval uncertainty increases because a single recent week does not establish a stable trajectory. Their probability labels are exact quantiles of the model below, not a claim of validated real-world coverage. Twenty equally weighted paths provide a coarse distribution, with finite support that may miss exceptional future reporting dumps or interruptions.

## Explicit joint distribution and hand calculations

Choose one integer k uniformly from −9, −8, ..., 10: twenty paths, each with probability 1/20 = 5%. Set e = +1 for odd k and e = −1 for even k. Use the same k and e throughout a path for both metrics. Interval increments are:

| Metric | N1 | N2 | N3 | N4 |
|---|---|---|---|---|
| Cases | 585 + 25k + 50e | 465 + 30k − 50e | 450 + 40k + 80e | 450 + 40k − 80e |
| Deaths | 295 + 12k + 24e | 234 + 12k − 20e | 230 + 20k + 40e | 230 + 20k − 40e |

The constant 465 makes the sorted case N2 median 465 − 60 + 50 = 455 at k = −2. The death constant 234 gives 234 − 24 + 20 = 230 there. Other marginal medians equal their displayed constants. The k slopes are hand-selected: cases 25, 30, 40, 40; deaths 12, 12, 20, 20. Across k = −9 to 10 they permit increasingly large persistent deviations from the central reporting level. The e terms allow temporary interval reporting shifts, of roughly a day's recent counts or somewhat more at distant horizons. These are forecasting judgments, not fitted coefficients or measured reporting delays.

Common k creates strong positive dependence across intervals; alternating e prevents perfect rank alignment and represents some redistribution between adjacent intervals. Case timing terms cancel after two and four intervals. Deaths retain 4e after each pair because their reporting fluctuations need not balance exactly like cases. This residual is intentional, rather than treating death reporting as an exact rescaling of case reporting. Shared k and e also give strong aggregate case/death co-movement, not a causal lag model. Exact paired cancellation for cases is a simplification; k carries persistent uncertainty not cancelled by reporting offsets.

For illustration, k = 0 gives e = −1. Case increments are (535, 515, 370, 530), total 535 + 515 + 370 + 530 = **1,950**. Death increments are (271, 254, 190, 270), total 271 + 254 + 190 + 270 = **985**. Final cumulative counts on this path are 8,442 + 1,950 = **10,392** and 4,080 + 985 = **5,065**. Each path's cumulative value is always anchor plus its own running sum before taking quantiles.

Quantiles use the inverse CDF, Q(p) = the smallest x with F(x) at least p. For twenty equally weighted ordered values, p = 5%, 10%, ..., 95% selects ranks 1 through 19. Rank 20 remains in the distribution but is above the largest requested percentile. The tenth value is the specified median (the lower median for this discrete distribution). Inclusive coverage can exceed a nominal interval by one probability atom.

### Complete sorted new-count ledgers

Substitution and sorting by hand give the following twenty-value vectors. For every new row, copy the first nineteen entries, in order, to lo90, lo80, lo70, lo60, lo50, lo40, lo30, lo20, lo10, median, hi10, hi20, hi30, hi40, hi50, hi60, hi70, hi80, hi90.

Cases:

- N1: `335,385,410,435,460,485,510,535,560,585,610,635,660,685,710,735,760,785,810,860`
- N2: `145,205,265,275,325,335,385,395,445,455,505,515,565,575,625,635,685,695,755,805`
- N3: `50,130,170,210,250,290,330,370,410,450,490,530,570,610,650,690,730,770,810,890`
- N4: `10,90,170,210,250,290,330,370,410,450,490,530,570,610,650,690,730,770,850,930`

Deaths:

- N1: `175,199,211,223,235,247,259,271,283,295,307,319,331,343,355,367,379,391,403,427`
- N2: `106,130,154,158,178,182,202,206,226,230,250,254,274,278,298,302,322,326,350,374`
- N3: `30,70,90,110,130,150,170,190,210,230,250,270,290,310,330,350,370,390,410,450`
- N4: `10,50,90,110,130,150,170,190,210,230,250,270,290,310,330,350,370,390,430,470`

For checks on the extremes, case N1 at k = −8 is 585 − 200 − 50 = 335, and at k = 9 is 585 + 225 + 50 = 860. Case N2 at k = −9 is 465 − 270 − 50 = 145. Death N2 there is 234 − 108 − 20 = 106. The N4 minimum occurs at k = −9: cases 450 − 360 − 80 = 10 and deaths 230 − 180 − 40 = 10. Thus all paths have nonnegative increments without clipping.

### Running sums, dependence, and cumulative ledgers

Let S_h = N1 + ... + N_h. Adding terms on each path gives:

| Metric | S1 | S2 | S3 | S4 |
|---|---|---|---|---|
| Cases | N1 | 1,050 + 55k | 1,500 + 95k + 80e | 1,950 + 135k |
| Deaths | N1 | 529 + 24k + 4e | 759 + 44k + 44e | 989 + 64k + 4e |

Case constants are 585 + 465 = 1,050, then +450 = 1,500, then +450 = 1,950. Slopes are 25 + 30 = 55, then +40 = 95, then +40 = 135. Death constants are 295 + 234 = 529, then +230 = 759, then +230 = 989; slopes are 12 + 12 = 24, then +20 = 44, then +20 = 64. Death timing terms sum to 24e − 20e = 4e, then +40e = 44e, then −40e = 4e.

For cases S2 and S4, k remains in ascending order. Case S3's sorted order is −8,−9,−6,−7,−4,−5,−2,−3,0,−1,2,1,4,3,6,5,8,7,10,9. Death S2 and S4 also have ascending k because their persistent steps exceed the timing reversals. Death S3 uses the same paired k ordering as case S3: for k = −8, 759 − 352 − 44 = 363; for k = −9, 759 − 396 + 44 = 407. All these sorted sums have distinct values. This direct evaluation determines the following complete sorted sums.

Cases:

- S2: `555,610,665,720,775,830,885,940,995,1050,1105,1160,1215,1270,1325,1380,1435,1490,1545,1600`
- S3: `660,725,850,915,1040,1105,1230,1295,1420,1485,1610,1675,1800,1865,1990,2055,2180,2245,2370,2435`
- S4: `735,870,1005,1140,1275,1410,1545,1680,1815,1950,2085,2220,2355,2490,2625,2760,2895,3030,3165,3300`

Deaths:

- S2: `317,333,365,381,413,429,461,477,509,525,557,573,605,621,653,669,701,717,749,765`
- S3: `363,407,451,495,539,583,627,671,715,759,803,847,891,935,979,1023,1067,1111,1155,1199`
- S4: `417,473,545,601,673,729,801,857,929,985,1057,1113,1185,1241,1313,1369,1441,1497,1569,1625`

For S1 use N1 above. For all cumulative CSV values take ranks 1–19 of the appropriate S vector and add **8,442 for cases** or **4,080 for deaths**. This rule and the full vectors specify every cumulative entry without assuming quantiles add. For example, case +1 lo90 = 8,442 + 335 = 8,777; case +2 median = 8,442 + 1,050 = 9,492; case +4 median = 8,442 + 1,950 = 10,392. Death +2 median = 4,080 + 525 = 4,605, and death +4 median = 4,080 + 985 = 5,065.

For cases, the +2 sum of marginal new medians is 585 + 455 = 1,040, while the median S2 is 1,050. At +4, 585 + 455 + 450 + 450 = 1,940 differs from median S4 = 1,950. Some death medians happen to add under this particular distribution, but other death quantiles do not: at +2, marginal lo90 increments sum to 175 + 106 = 281, versus S2 lo90 = 317. Only +1 guarantees equality between each cumulative quantile and anchor plus the matching new quantile.

## Interval widths and manual self-check

Case new central 90% widths are 810 − 335 = **475**, 755 − 145 = **610**, 810 − 50 = **760**, and 850 − 10 = **840**. Death widths are 403 − 175 = **228**, 350 − 106 = **244**, 410 − 30 = **380**, and 430 − 10 = **420**. The nine-day bridge has a larger median than subsequent seven-day intervals, but later trend uncertainty makes later widths larger despite shorter intervals. Lower tails allow substantial decline or reduced reporting; upper tails allow sustained increases or accumulated reports.

Cumulative 90% widths for cases are 475, 1,545 − 555 = **990**, 2,370 − 660 = **1,710**, and 3,165 − 735 = **2,430**. For deaths they are 228, 749 − 317 = **432**, 1,155 − 363 = **792**, and 1,569 − 417 = **1,152**. Common persistent uncertainty accumulates even when some timing effects cancel.

Manual validation of the final artifacts:

- Sixteen rows: four horizons for each of cases/new, cases/cumulative, deaths/new, and deaths/cumulative. The header has the requested eight identifying fields plus nineteen quantile fields, in the exact requested order.
- All displayed and exported values are nonnegative integers with ordered quantiles. Requested intervals use percentile pairs 45/55, 40/60, ..., 5/95.
- Every path has nonnegative increments, guaranteeing cumulative values at least their anchors and non-decreasing across horizons. The sorted cumulative ledgers and exported rows also satisfy this directly.
- All +1 cumulative entries equal anchor plus their matching new entries; later entries use quantiles of path sums.
- +1 covers nine days; each later increment covers seven days. Days-from-anchor values are 9, 16, 23, 30.
- Each forecast value is traceable to the formulas, hand-sorted vectors, percentile rank rule, and anchor addition. All observed outbreak counts are sourced above; scenario parameters are explicitly forecasting judgments.
- No exact prior-horizon score, fitted intervention effect, or empirical coverage claim is supported by this sparse bundle.

Output: `forecasts/numbers/2026-10-06.csv`.
