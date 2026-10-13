# DRC reported confirmed counts forecast — 2026-10-13

## Scope, cutoff, and sources actually read

This forecasts population-level reported confirmed cases and reported confirmed deaths separately, using the two national cumulative confirmed columns in the reference series. It does not estimate unreported infections, spillover, or the probability of a curve-shape event. All arithmetic, scenario evaluation, quantile sorting, and checks were performed by hand. Tools only discovered/read files and wrote/reviewed literal text; no script, calculator, or code computed forecast values or intermediate quantities.

Sources read in this repository:

- `run-context.json`: forecast date **2026-10-13**, shared issue time **2026-10-13T00:38:29Z**, offline counts-only setting.
- `bundle-metadata.json`: bundle available at that same issue time.
- `data/processed/DRC_numerical_data_daily.csv`: full reference series, ending October 10. All observed case/death counts below come from `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`, except metadata extraction conflicts explicitly identified below.
- `data/processed/DRC_numerical_data_daily_metadata.json`: source/provenance fields, October 10 fallback, October 7–8 fallback entries, and conflict records. No linked external source was retrieved.
- `data/processed/outdated_INSP_reports.csv`: replacement history, including replacement of the October 1 report on October 4. This informs reporting uncertainty, not substitution of counts.
- `reasoning/2026-10-06_numbers-forecast.md`: newest mounted prior reasoning, read as a prior judgment to reassess.
- `prior_forecasts/numbers/2026-10-06.csv`: mounted prior predictive quantiles, used for the retrospective comparison below.

Directory discovery found processed numerical/provenance files and other-country files, but no epidemiological narrative or intervention summary. Other-country data were not used. No internet or operational biological/clinical material was used. The frozen-bundle contract establishes availability by the issue time; the metadata's stale July 17 `checked_at` field does not independently establish publication times for individual October records. All observed report dates used precede the cutoff. No unreported October 11–13 counts are filled in.

The metadata's upstream series ends October 9 at 8,914 cases and 4,315 deaths; the combined reference adds the October 10 fallback at 8,978 and 4,336. This is a difference in source coverage, not a same-date disagreement. Recent extraction conflicts give parser values of 4 cases and 2 deaths for October 1, 4, 5, and 6, whereas the reference retains respectively 8,376/4,042, 8,603/4,148, 8,665/4,178, and 8,728/4,205. October 7–8 fallback entries also show 4/2, while the requested columns in the reference are blank. I retain the reference throughout; these tiny parser values are not cumulative collapses, and blanks are not zero daily incidence. Older conflicts include August 8 alternative 4,209/1,916 versus reference 4,294/1,960, and August 25 alternative deaths 2,755 versus reference 2,744. None replaces the national reference.

## Anchor and intervals

The latest date on or before cutoff reporting either requested metric is **2026-10-10**. Both metrics are reported that day: **8,978 confirmed cases** and **4,336 confirmed deaths**. Neither anchor needs carrying forward from an older date.

| Horizon | Sunday | Days from anchor | Interval for new reports, inclusive |
|---|---|---:|---|
| +1 | 2026-10-18 | 8 | October 11–18 |
| +2 | 2026-10-25 | 15 | October 19–25 |
| +3 | 2026-11-01 | 22 | October 26–November 1 |
| +4 | 2026-11-08 | 29 | November 2–8 |

These are the first four Sundays strictly after October 13. Calendar arithmetic: October 18 minus October 10 = 8 days; 8 + 7 = 15; 15 + 7 = 22; 22 + 7 = 29. The first increment includes the unreported days between the anchor and issue date. Later increments each span seven days. Cumulative forecasts are totals at the horizon, and increments concern reporting dates, not onset dates.

## Dynamics and comparison with the prior

Comparable complete Saturday-to-Saturday intervals are:

| Interval | Confirmed case increase | Confirmed death increase |
|---|---:|---:|
| September 19–26 | 8,067 − 7,672 = 395 | 3,901 − 3,699 = 202 |
| September 26–October 3 | 8,544 − 8,067 = 477 | 4,114 − 3,901 = 213 |
| October 3–10 | 8,978 − 8,544 = 434 | 4,336 − 4,114 = 222 |

Cases rose by 82/395, approximately 20.8%, then fell by 43/477, approximately 9.0%; deaths rose by 11/202, approximately 5.4%, then 9/213, approximately 4.2%. The latest Friday-to-Friday window instead has cases 8,914 − 8,442 = 472 and deaths 4,315 − 4,080 = 235. Its preceding window had cases 8,442 − 7,989 = 453 and deaths 4,080 − 3,852 = 228. These overlapping windows are not independent evidence, but their differences caution against extrapolating a precise growth rate.

For earlier context, September 13–20 adds cases 7,733 − 7,258 = 475 and deaths 3,732 − 3,510 = 222; September 20–27 adds 8,116 − 7,733 = 383 and 3,924 − 3,732 = 192. The subsequent rebound does not establish a sustained growth phase or warrant an imposed future turning point.

October 6–9 spans three days and adds 8,914 − 8,728 = 186 cases and 4,315 − 4,205 = 110 deaths. Averages are 186/3 = 62 cases/day and 110/3 = 36.67 deaths/day, approximately. October 9–10 adds 8,978 − 8,914 = 64 cases and 4,336 − 4,315 = 21 deaths. The multi-day increase must not be treated as a one-day surge, and the last death increment alone is too noisy to establish decline. Historically July 22 added 2,905 − 2,536 = 369 cases and 1,269 − 1,033 = 236 deaths, illustrating the scale of possible report jumps without proving their cause. Missing reports, extraction conflicts, and replacements support broad uncertainty. The bundle cannot identify backlog clearance, surveillance expansion, or right-truncation separately, so no numerical correction for any one is applied.

The prior's first Sunday, October 11, has passed in calendar time but is not reported in the current series. Therefore no exact prior horizon can be scored, and no coverage claim is justified. Eight of its nine bridging days are observed through October 10: cases 8,978 − 8,442 = **536** and deaths 4,336 − 4,080 = **256**. For a pace comparison only, nine-day equivalents are 536 × 9/8 = 4,824/8 = **603** and 256 × 9/8 = 2,304/8 = **288**. These are respectively 603 − 585 = **18 above** and 288 − 295 = **7 below** the prior first-increment medians. They are not observations for October 11. The modest pace differences do not support a large level revision or empirical recalibration.

I update the anchor, shorten the bridge from nine to eight days, smooth the two latest complete weeks, and retain broad uncertainty about persistent trends and reporting timing. The prior's useful joint-scenario approach is retained, but the current anchor, bridge, death levels, initial spreads, and cumulative sums are recalculated. The lower bridge medians mainly reflect the changed interval and smoothing, not a newly imposed decline.

## Central forecasts and intervention assessment

Cases: the two latest complete Saturday weeks average (477 + 434)/2 = 911/2 = **455.5 per week**, rounded to **455**. Its daily equivalent is 455/7 = **65**. The eight-day bridge median is 65 × 8 = **520**. Later marginal medians are **455, 450, 450**: a judgmental smoothing of 455 by 5/455, approximately 1.1%, then a flat central level. Both the earlier rebound and subsequent modest fall argue against mechanically extending either week's rate of change.

Deaths: their own two latest complete weeks average (213 + 222)/2 = 435/2 = **217.5 per week**, rounded to **220**. The bridge calculation is 220 × 8/7 = 1,760/7 = **251.43**, approximately, rounded to **250**. Later marginal medians remain **220, 220, 220**. This smooths a modest recent rise rather than extrapolating it from two weekly changes. The higher Friday-window value of 235 is accommodated within uncertainty. Deaths are not generated by multiplying case forecasts by a fatality ratio. A consistency check gives latest reported-increment ratio 222/434, approximately 51.2%, and future central weekly ratio 220/455, approximately 48.4%; neither is a cohort fatality estimate. No death-delay distribution is identifiable from this bundle.

No mounted narrative quantifies pharmaceutical or other intervention reach, timing, or population-level effect during this window. I do not assume interventions absent, and do not impose an unsupported intervention multiplier. Effects already visible in reports inform the central level; possible future changes contribute to uncertainty. This bundle supports a forecast of reports but is too thin for intervention attribution, reporting-delay estimation, or validated probability calibration.

The interval calibration is judgmental, informed by week-to-week reversals, missing dates, extraction conflicts, the bridge length, and the inability to score the prior endpoint. Probability labels below are exact for the stated predictive distribution; their empirical coverage has not been established. Twenty equally weighted paths give coarse probabilities and finite support, which may miss exceptional report dumps or interruptions.

## Joint predictive distribution and hand calculation rule

Choose one integer k uniformly from −9, −8, ..., 10: twenty paths of probability 1/20 = 5% each. Let e = +1 for odd k and −1 for even k. Use the same k and e throughout a path and for both metrics. Define new increments by:

| Metric | N1 (eight days) | N2 (seven days) | N3 (seven days) | N4 (seven days) |
|---|---|---|---|---|
| Cases | 520 + 20k + 40e | 465 + 30k − 50e | 450 + 40k + 80e | 450 + 40k − 80e |
| Deaths | 250 + 10k + 20e | 224 + 12k − 20e | 220 + 20k + 40e | 220 + 20k − 40e |

These coefficients are explicit forecasting judgments, not fitted estimates. The shared k represents persistent differences in reporting levels and future trends. Its case slopes 20, 30, 40, 40 and death slopes 10, 12, 20, 20 widen later uncertainty despite later intervals having only seven days. The initial slopes are smaller than the prior's 25 and 12, reflecting the shorter bridge and another observed week near the prior's pace; they still leave wide initial ranges. Later slopes retain the prior's broad uncertainty because endpoint calibration remains unavailable.

The alternating e terms represent temporary shifts between adjacent reporting intervals, with magnitudes of roughly a day's recent reports or somewhat more. They prevent perfect alignment of increment ranks. Common k induces strong positive dependence across horizons and across metrics; this is a coarse aggregate co-movement assumption, not a clinical or causal lag model. Case timing terms retain −10e after each pair; death terms cancel after each pair. Exact cancellation is a simplifying assumption; persistent k uncertainty remains and grows. The finite scenario set is not claimed to represent all possible trajectories.

Constants 465 and 224 correct for rank rearrangement in N2: at its tenth ordered value, k = −2 and e = −1, cases give 465 − 60 + 50 = **455**, deaths give 224 − 24 + 20 = **220**. Other marginal medians are their displayed constants. As a whole-path example, k = 0 gives e = −1: cases (480, 515, 370, 530), with sum 480 + 515 + 370 + 530 = **1,895**; deaths (230, 244, 180, 260), with sum **914**. Their final totals are 8,978 + 1,895 = **10,873** and 4,336 + 914 = **5,250**.

On every path C_h = anchor + S_h, where S_h = N1 + ... + N_h. Sum first, then sort. Quantiles use inverse CDF Q(p) = the smallest value whose cumulative probability is at least p. For twenty equally weighted paths, percentiles 5, 10, ..., 95 select sorted ranks 1, 2, ..., 19. Rank 10 is the specified median; rank 20 stays in the distribution above the largest requested percentile. Discreteness can make inclusive interval probability exceed the nominal level by a probability atom.

The CSV's nineteen quantile columns correspond in order to those nineteen ranks: lo90, lo80, lo70, lo60, lo50, lo40, lo30, lo20, lo10, median, hi10, hi20, hi30, hi40, hi50, hi60, hi70, hi80, hi90. Thus central 10% uses percentiles 45/55, central 20% uses 40/60, and so on to central 90% using 5/95.

### Full sorted new-count ledgers

Direct substitution and sorting by hand give these twenty-value vectors. For each new CSV row, copy the first nineteen entries; the twentieth completes the distribution but is not exported.

Cases:

- N1: `320,360,380,400,420,440,460,480,500,520,540,560,580,600,620,640,660,680,700,740`
- N2: `145,205,265,275,325,335,385,395,445,455,505,515,565,575,625,635,685,695,755,815`
- N3: `50,130,170,210,250,290,330,370,410,450,490,530,570,610,650,690,730,770,810,890`
- N4: `10,90,170,210,250,290,330,370,410,450,490,530,570,610,650,690,730,770,850,930`

Deaths:

- N1: `150,170,180,190,200,210,220,230,240,250,260,270,280,290,300,310,320,330,340,360`
- N2: `96,120,144,148,168,172,192,196,216,220,240,244,264,268,288,292,312,316,340,364`
- N3: `20,60,80,100,120,140,160,180,200,220,240,260,280,300,320,340,360,380,400,440`
- N4: `0,40,80,100,120,140,160,180,200,220,240,260,280,300,320,340,360,380,420,460`

Examples: case N1 minimum at k = −8 is 520 − 160 − 40 = 320; death N1 there is 250 − 80 − 20 = 150. N2 minima at k = −9 are 465 − 270 − 50 = 145 and 224 − 108 − 20 = 96. N3 minima at k = −8 are 450 − 320 − 80 = 50 and 220 − 160 − 40 = 20. N4 minima at k = −9 are 450 − 360 − 80 = 10 and 220 − 180 − 40 = 0. All path increments are nonnegative without clipping.

### Running sums and cumulative quantiles

Adding each path's formulas gives:

| Metric | S1 | S2 | S3 | S4 |
|---|---|---|---|---|
| Cases | N1 | 985 + 50k − 10e | 1,435 + 90k + 70e | 1,885 + 130k − 10e |
| Deaths | N1 | 474 + 22k | 694 + 42k + 40e | 914 + 62k |

Hand arithmetic: case constants 520 + 465 = 985, +450 = 1,435, +450 = 1,885; slopes 20 + 30 = 50, +40 = 90, +40 = 130; timing coefficients 40 − 50 = −10, +80 = 70, −80 = −10. Death constants 250 + 224 = 474, +220 = 694, +220 = 914; slopes 10 + 12 = 22, +20 = 42, +20 = 62; timing coefficients 20 − 20 = 0, +40 = 40, −40 = 0.

S2 and S4 are increasing in k for each metric. For both S3 vectors the sorted k order is −8,−9,−6,−7,−4,−5,−2,−3,0,−1,2,1,4,3,6,5,8,7,10,9. For example, case S3 at −8 is 1,435 − 720 − 70 = 645 and at −9 is 1,435 − 810 + 70 = 695; death S3 at these k values is 694 − 336 − 40 = 318 and 694 − 378 + 40 = 356. Direct substitution gives the following full sorted sums.

Cases:

- S2: `525,595,625,695,725,795,825,895,925,995,1025,1095,1125,1195,1225,1295,1325,1395,1425,1495`
- S3: `645,695,825,875,1005,1055,1185,1235,1365,1415,1545,1595,1725,1775,1905,1955,2085,2135,2265,2315`
- S4: `705,855,965,1115,1225,1375,1485,1635,1745,1895,2005,2155,2265,2415,2525,2675,2785,2935,3045,3195`

Deaths:

- S2: `276,298,320,342,364,386,408,430,452,474,496,518,540,562,584,606,628,650,672,694`
- S3: `318,356,402,440,486,524,570,608,654,692,738,776,822,860,906,944,990,1028,1074,1112`
- S4: `356,418,480,542,604,666,728,790,852,914,976,1038,1100,1162,1224,1286,1348,1410,1472,1534`

For S1 use N1 above. Every cumulative CSV value is obtained by taking the corresponding first-nineteen entry in the S vector and adding **8,978 for cases** or **4,336 for deaths**. This rule, the full ledgers, and the formulas trace every exported value by hand without adding marginal increment quantiles.

Worked anchor additions: case +1 lo90 = 8,978 + 320 = **9,298**; +1 median = 8,978 + 520 = **9,498**; +1 hi90 = 8,978 + 700 = **9,678**. Death counterparts are 4,336 + 150 = **4,486**, +250 = **4,586**, and +340 = **4,676**. Later case medians are 8,978 + 995 = **9,973**, +1,415 = **10,393**, and +1,895 = **10,873**. Later death medians are 4,336 + 474 = **4,810**, +692 = **5,028**, and +914 = **5,250**. Final upper 95th percentiles are 8,978 + 3,045 = **12,023** and 4,336 + 1,472 = **5,808**.

Quantiles do not generally add. At +2, case marginal medians sum to 520 + 455 = **975**, whereas the median of S2 is **995**; deaths give 250 + 220 = **470**, whereas median S2 is **474**. Case +2 lower 5th marginal increments sum to 320 + 145 = **465**, whereas S2's 5th percentile is **525**. Only +1 guarantees anchor plus the matching new quantile for every exported percentile.

## Uncertainty widths and manual self-check

New central 90% widths for cases are 700 − 320 = **380**, 755 − 145 = **610**, 810 − 50 = **760**, and 850 − 10 = **840**. Death widths are 340 − 150 = **190**, 340 − 96 = **244**, 400 − 20 = **380**, and 420 − 0 = **420**. The eight-day bridge makes the first median larger than a weekly median, but later trend uncertainty makes the later intervals wider. Low tails admit substantial decline or interrupted reporting; high tails admit sustained increases or accumulated reports. These probabilities reflect judgment rather than a validated fitted model.

Cumulative 90% widths, unchanged by adding anchors, are cases **380**, 1,425 − 525 = **900**, 2,265 − 645 = **1,620**, and 3,045 − 705 = **2,340**; deaths **190**, 672 − 276 = **396**, 1,074 − 318 = **756**, and 1,472 − 356 = **1,116**. Persistent uncertainty accumulates despite partial cancellation of timing terms.

Manual artifact checks:

- Sixteen rows: four horizons in each of cases/new, cases/cumulative, deaths/new, and deaths/cumulative. The header matches the requested eight identifying fields and nineteen quantile fields exactly.
- All values are nonnegative integers; every row is ordered from lo90 through median to hi90. The ledgers explicitly establish all requested central interval pairs.
- All scenario increments are nonnegative, so every path's cumulative count is at least its anchor and is non-decreasing. The cumulative quantiles in the CSV also satisfy those constraints at every percentile.
- Every +1 cumulative value is its anchor plus its matching +1 new value. Later cumulative values use the sorted running sums, not sums of marginal quantiles.
- The +1 new interval covers eight days; +2, +3, and +4 cover seven days each. Days from anchor are 8, 15, 22, 29.
- The formulas, sorted ledgers, rank rule, and anchor-addition rule specify every CSV entry. Observed outbreak figures trace to the repository sources listed above; scenario coefficients and rounding choices are labeled as judgments.
- No prior exact-horizon error or empirical coverage can yet be calculated. No intervention-specific effect, latent infection correction, or death-delay model is supported by the mounted evidence.

Output: `forecasts/numbers/2026-10-13.csv`.
