# DRC reported confirmed counts: forecast issued 29 September 2026

## Scope, cutoff, and sources

This forecast concerns national reported confirmed cases and confirmed deaths only. It does not estimate infections, under-ascertainment, spillover, or the probability of a change in epidemic-curve shape. The runtime contract supplies forecast_date **2026-09-29** and information cutoff **2026-09-29T08:48:40Z**. No internet was used. All numerical calculations, scenario construction, sorting, and checks were done by hand; shell searches and JSON field selection were used only to read repository evidence, and the output files were written as literal text.

The directories were listed to discover the newest material. Sources actually read, with the extent of reading made explicit:

- `data/processed/DRC_numerical_data_daily.csv`: the national series, including its final 26 September row and recent daily observations. This is the authority for all observed national case/death counts below. Only `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths` define the targets.
- `data/processed/DRC_numerical_data_daily_metadata.json`: the confirmed-count component records corroborate the final date and values. The top-level `checked_at` says 17 July despite component endpoints in September; that stale metadata timestamp is not treated as the information cutoff or evidence that the September observations existed in July.
- `data/context-summaries/context_summary.json`: selected high-level September passages on access, community acceptance, resources, and reporting quality. `data/context-summaries/context_run_2026-09-26.json` was also read, but the consolidated summary is newer and includes reports published on 27 September.
- `data/spread-summaries/spread_summary.json`: selected DRC location, last-confirmation-date, and status fields show active locations with confirmations on 25–26 September. `data/spread-summaries/run_output_2026-09-28.json`: latest screening summary, identifying daily reports for 25 and 26 September, published on 26 and 27 September. It documents continuing confirmations in established affected locations and no newly affected health zone in those two reports. Only population-level surveillance findings were used.
- `data/npi-summaries/npi_summary.json`: selected latest high-level contact-follow-up and community-outreach findings. The last entries and `data/npi-summaries/screened_reports.json` establish inclusion of the report for 26 September, published on 27 September and screened on 28 September.
- `data/pharma-summaries/pharma_summary.json`: selected high-level vaccination coverage, rollout, supply constraints, and absence of reported interim efficacy findings; no methods or implementation details were used. `data/pharma-summaries/run_output_2026-09-28.json` identifies the newest reports and their publication dates. Its screening issue time is before the current cutoff.
- `reasoning/2026-09-22_numbers-forecast.md` and `prior_forecasts/numbers/2026-09-22.csv`: the mounted prior, used for a partial comparison, not as current evidence or a template for the numerical distribution.

All epidemiological passages used were published by 27 September, before the issue cutoff. Filename dates are not automatically publication dates. The final national observation is for 26 September, not its 27 September publication day. No newer national observation was present. Mixed-content passages that were not needed for population-level interpretation were excluded from the forecast reasoning.

## Anchor and interval definitions

The latest series date with either target reported is **2026-09-26**, and both are reported on that date: **8,067 confirmed cases and 3,901 confirmed deaths**. These are fixed reported-count anchors, not uncertain estimates. The missing death value on 16 September is left missing; it is not a zero and does not affect the matched weekly endpoints used here.

| Horizon | Sunday | days_from_anchor | New-count interval, inclusive |
| --- | --- | ---: | --- |
| +1 | 2026-10-04 | 8 | 27 September–4 October |
| +2 | 2026-10-11 | 15 | 5–11 October |
| +3 | 2026-10-18 | 22 | 12–18 October |
| +4 | 2026-10-25 | 29 | 19–25 October |

September has 30 days: from 26 September to 30 September is 4 days, and another 4 days reaches 4 October, giving 8. Successive endpoints add 7: 8 + 7 = 15, 15 + 7 = 22, 22 + 7 = 29. These are the first four Sundays strictly after Tuesday 29 September. The first interval includes the unobserved days between the anchor and forecast date; those days are not silently imputed as observed. `days_from_anchor` is the cumulative offset, not the duration of each later new-count interval.

## Observed dynamics and hand arithmetic

The following endpoint values all come from the national CSV:

| Saturday | Confirmed cases | Confirmed deaths |
| --- | ---: | ---: |
| 29 August | 6,041 | 2,911 |
| 5 September | 6,604 | 3,175 |
| 12 September | 7,200 | 3,475 |
| 19 September | 7,672 | 3,699 |
| 26 September | 8,067 | 3,901 |

Matched seven-day additions are:

- Cases: 6,604 - 6,041 = **563**; 7,200 - 6,604 = **596**; 7,672 - 7,200 = **472**; 8,067 - 7,672 = **395**.
- Deaths: 3,175 - 2,911 = **264**; 3,475 - 3,175 = **300**; 3,699 - 3,475 = **224**; 3,901 - 3,699 = **202**.
- Recent case growth factors: 472 / 596 is approximately **0.792**, and 395 / 472 is approximately **0.837**. Death factors are 224 / 300, approximately **0.747**, and 202 / 224, approximately **0.902**. Thus reported additions have slowed, with a less pronounced latest decrease in deaths.
- The last week's daily case increases, read by subtraction of consecutive national rows, are 61, 40, 47, 70, 56, 43, 78. Their sum is 61 + 40 = 101; + 47 = 148; + 70 = 218; + 56 = 274; + 43 = 317; + 78 = **395**.
- Corresponding deaths are 33, 27, 20, 20, 34, 19, 49: 33 + 27 = 60; + 20 = 80; + 20 = 100; + 34 = 134; + 19 = 153; + 49 = **202**. The final-day increases of 78 and 49 argue against simply continuing the lowest recent daily pace.
- Recent incremental death/case ratios are 264 / 563, approximately **46.9%**; 300 / 596, approximately **50.3%**; 224 / 472, approximately **47.5%**; and 202 / 395, approximately **51.1%**. These are ratios of separately reported increments, not cohort fatality estimates. The anchor ratio is 3,901 / 8,067, approximately **48.4%**.

The older series contains an abrupt 21–22 July step: 2,905 - 2,536 = **369 cases**, and 1,269 - 1,033 = **236 deaths**. The counts alone do not identify whether that was backlog, changed ascertainment, or another cause. It demonstrates why smooth incidence assumptions would understate reported-count uncertainty. The current summaries also describe delays and incomplete reporting. No quantified current backlog or ascertainment change is available, so no numerical backlog adjustment is added to the anchor or median. Recent low additions may partly reflect delayed reports or right truncation; the upper scenarios allow later additions to recover. There is insufficient evidence to assign a separate effect to expanded ascertainment capacity.

## Qualitative interpretation and intervention judgments

The latest context summary reports access barriers from insecurity, community resistance to follow-up, and persistent data-entry gaps. Its 26 September findings include unavailable reporting from some locations. These findings weaken confidence that the observed national decrease will continue smoothly. The latest spread screening summary shows confirmations continuing across established affected locations. Absence of a newly affected zone in those two daily reports is not evidence of national cessation.

The NPI summary reports **74.7% contact follow-up on 26 September**, alongside continuing community outreach. Those are evidence of an active response that could support lower reported additions during the forecast window, but incomplete reach and access barriers limit a defensible effect size. That percentage is the published summary value, not a recomputed national case count.

The pharmaceutical summary reports Tshopo vaccination coverage of **4,953 out of 11,703 targeted personnel, reported as 42.3%, on 26 September**, with rollout incomplete; its 24 September finding says frontline vaccination had not yet started in North Kivu. It also reports supply constraints and, in the selected WHO finding as of 6 September, no reported interim efficacy results for the ongoing therapeutic evaluation. These high-level observations support allowing benefits in lower-count scenarios, but do not establish a national reduction of any specified size or timing within these four horizons. I therefore do not add a separate vaccine or therapeutic multiplier to the median, and I do not assume that pharmaceutical effects are impossible. Aggregate response effects already present in the observed trajectory are not counted a second time. Coverage is not an effectiveness estimate.

No alternative qualitative total replaces the national confirmed series. Some summary findings concern alert counts, contacts, coverage, or data completeness, which are different quantities. There is no identified like-for-like national confirmed-count disagreement in the evidence used. The context run log flags an inconsistent service-capacity denominator; that percentage was not used to estimate counts or effects. The stale metadata timestamp is the separate provenance inconsistency noted above.

## Prior forecast comparison and resulting changes

The mounted 22 September forecast anchored DRC on 19 September at 7,672 cases and 3,699 deaths. Its first horizon, 27 September, has passed in calendar time, but the frozen series ends on 26 September. Thus **no prior Sunday horizon has an observed endpoint available for a complete error or coverage score**. I did not substitute 26 September for 27 September or treat the missing day as zero.

Over the seven observed days of that prior eight-day bridge, additions are **395 cases and 202 deaths**, as calculated above. The prior eight-day medians were 540 and 255. As an explicitly approximate diagnostic only, assuming a uniform pace within its bridge gives seven-day expectations of 540 x 7 / 8 = 3,780 / 8 = **472.5 cases**, and 255 x 7 / 8 = 1,785 / 8 = **223.125 deaths**. Observed minus that diagnostic is 395 - 472.5 = **-77.5 cases** and 202 - 223.125 = **-21.125 deaths**; these are not scored errors at an actual forecast target date.

Equivalently, reaching the prior Sunday cumulative medians would require 8,212 - 8,067 = **145 additional cases** and 3,954 - 3,901 = **53 additional deaths** on the unavailable final day. The final observed daily changes were 78 and 49. This partial evidence suggests the prior central case pace was high; evidence for a death adjustment is weaker. It cannot establish interval miscalibration.

I reanchor to the new observed totals, lower the initial central pace, and use a near-plateau followed by gentle decreases rather than propagate the latest proportional decline indefinitely. Uncertainty remains broad because the partial comparison is not sufficient to narrow it. The prior explanation added matching marginal quantiles throughout; the current construction instead explicitly specifies paths and sorts their sums. The old and new first bridges cover different dates, so their increments are not directly comparable target quantities. Only DRC is retained in the present output.

## Central judgments and uncertainty calibration

The central first case addition is latest weekly pace times the eight-day bridge: **395 x 8 / 7 = 3,160 / 7 = 451.43**, rounded judgmentally to **450**. The first death addition is **202 x 8 / 7 = 1,616 / 7 = 230.86**, rounded to **230**. The rounding reflects forecast uncertainty, not precision in a fitted model.

For the later seven-day intervals, case marginal medians are **400, 390, 380**. The first is a rounded plateau around 395; then 400 - 10 = 390 and 390 - 10 = 380. Death medians are **205, 200, 195**, a rounded plateau around 202 followed by 205 - 5 = 200 and 200 - 5 = 195. This allows the recent decrease to flatten; it is not a new imposed turning point. Corresponding central incremental ratios are 230 / 450, approximately 51.1%; 205 / 400 = 51.25%; 200 / 390, approximately 51.3%; and 195 / 380, approximately 51.3%. Reported deaths can lag cases and change classification timing, so their uncertainty is specified separately rather than computed with a fixed case multiplier.

The distribution below is a **subjective, coarsely discretized predictive distribution**, calibrated by judgment to the recent national pace and the stated reporting/access evidence. It is not empirically validated to have nominal repeated-sample coverage. No completed prior horizon is available in this frozen snapshot to establish such coverage. The requested central interval labels refer to the exact marginal quantiles of this distribution; discrete ties can make their coverage conservative.

Judgmental anchors for case new-count uncertainty are the 5th/25th/50th/75th/95th percentiles: (220, 360, 450, 575, 860) at +1; (150, 295, 400, 570, 950) at +2; (100, 240, 390, 605, 1,120) at +3; and (65, 205, 380, 680, 1,400) at +4. Death anchors are (100, 175, 230, 300, 470), (70, 145, 205, 300, 535), (45, 125, 200, 335, 665), and (25, 100, 195, 380, 835). Intermediate points and the final upper scenario are also explicit judgmental inputs in the tables below, with finer spacing near the center and larger gaps in the upper tail; they are not concealed fitted coefficients or computed observations.

The first bridge is eight days rather than seven, and its median and substantial uncertainty include all eight unobserved days. Upper-tail additions allow recovery toward or above the earlier September weekly pace, reporting catch-up, and sustained higher additions; lower tails allow stronger sustained decreases. The later upper tails widen faster than the lower tails because additions have a zero floor and reporting delays can produce large positive revisions. The reported national counts are not multiplied for unreported infections.

Case 90% new-interval widths are **860 - 220 = 640**, **950 - 150 = 800**, **1,120 - 100 = 1,020**, and **1,400 - 65 = 1,335**. Death widths are **470 - 100 = 370**, **535 - 70 = 465**, **665 - 45 = 620**, and **835 - 25 = 810**. These wide bands are conservative judgments about uncertain reported additions, not quantitative estimates of intervention efficacy. Data are too thin for defensible effect-size estimation, a time-varying ascertainment correction, a mechanistic death-lag fit, or statistical validation of all nine interval coverages.

## One joint predictive distribution and complete value recipe

Choose one scenario r uniformly from **1 through 20**, each with probability **1/20 = 5%**, and use that same scenario for both metrics and all four intervals. Each table gives its actual new increments N1–N4 and hand-calculated running additions S2 = N1 + N2, S3 = S2 + N3, S4 = S3 + N4. S1 is N1. On that scenario the cumulative count at horizon h is **anchor + Sh**. All new increments are non-negative integers. Cases and deaths are separate numerical series within the shared scenario; deaths remain below cases cumulatively on every scenario.

This assumes **very strong positive dependence** in the persistent national reporting level across horizons and between the metrics. Modest changes in the rank of individual increments represent timing uncertainty. It deliberately does not assume independent weeks; with access and reporting conditions persisting, uncertainty in total additions should not disappear through averaging. Strong dependence is a conservative choice for cumulative width, not an estimated correlation. The finite 20-path support and limited timing variation are approximations, especially in the extreme tails.

The input marginal new-count lists are obtained by sorting each N column. To make timing dependence explicit, relative to those sorted lists N2 exchanges rows 3/4, 9/10, and 15/16; N3 exchanges rows 6/7; N4 exchanges rows 11/12. These exchanges are applied separately to both metrics. They leave every marginal new quantile unchanged but change cumulative quantiles. The exchange pattern itself is a judgmental approximation, not inferred day-specific reporting behavior.

| r | Cases N1 | N2 | N3 | N4 | S2 | S3 | S4 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 220 | 150 | 100 | 65 | 370 | 470 | 535 |
| 2 | 270 | 200 | 145 | 100 | 470 | 615 | 715 |
| 3 | 305 | 270 | 180 | 140 | 575 | 755 | 895 |
| 4 | 335 | 240 | 210 | 175 | 575 | 785 | 960 |
| 5 | 360 | 295 | 240 | 205 | 655 | 895 | 1100 |
| 6 | 380 | 320 | 300 | 240 | 700 | 1000 | 1240 |
| 7 | 400 | 340 | 270 | 275 | 740 | 1010 | 1285 |
| 8 | 420 | 360 | 330 | 310 | 780 | 1110 | 1420 |
| 9 | 435 | 400 | 360 | 345 | 835 | 1195 | 1540 |
| 10 | 450 | 380 | 390 | 380 | 830 | 1220 | 1600 |
| 11 | 470 | 425 | 420 | 465 | 895 | 1315 | 1780 |
| 12 | 490 | 450 | 455 | 420 | 940 | 1395 | 1815 |
| 13 | 510 | 480 | 495 | 520 | 990 | 1485 | 2005 |
| 14 | 540 | 520 | 545 | 590 | 1060 | 1605 | 2195 |
| 15 | 575 | 630 | 605 | 680 | 1205 | 1810 | 2490 |
| 16 | 615 | 570 | 685 | 790 | 1185 | 1870 | 2660 |
| 17 | 665 | 700 | 785 | 930 | 1365 | 2150 | 3080 |
| 18 | 740 | 800 | 920 | 1120 | 1540 | 2460 | 3580 |
| 19 | 860 | 950 | 1120 | 1400 | 1810 | 2930 | 4330 |
| 20 | 1050 | 1200 | 1450 | 1850 | 2250 | 3700 | 5550 |

| r | Deaths N1 | N2 | N3 | N4 | S2 | S3 | S4 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 100 | 70 | 45 | 25 | 170 | 215 | 240 |
| 2 | 125 | 95 | 70 | 45 | 220 | 290 | 335 |
| 3 | 145 | 130 | 90 | 65 | 275 | 365 | 430 |
| 4 | 160 | 115 | 110 | 85 | 275 | 385 | 470 |
| 5 | 175 | 145 | 125 | 100 | 320 | 445 | 545 |
| 6 | 185 | 160 | 155 | 120 | 345 | 500 | 620 |
| 7 | 195 | 170 | 140 | 140 | 365 | 505 | 645 |
| 8 | 205 | 180 | 170 | 160 | 385 | 555 | 715 |
| 9 | 215 | 205 | 185 | 180 | 420 | 605 | 785 |
| 10 | 230 | 190 | 200 | 195 | 420 | 620 | 815 |
| 11 | 240 | 220 | 220 | 250 | 460 | 680 | 930 |
| 12 | 250 | 235 | 240 | 220 | 485 | 725 | 945 |
| 13 | 265 | 250 | 265 | 285 | 515 | 780 | 1065 |
| 14 | 280 | 275 | 295 | 325 | 555 | 850 | 1175 |
| 15 | 300 | 335 | 335 | 380 | 635 | 970 | 1350 |
| 16 | 325 | 300 | 385 | 450 | 625 | 1010 | 1460 |
| 17 | 355 | 380 | 450 | 540 | 735 | 1185 | 1725 |
| 18 | 400 | 440 | 535 | 660 | 840 | 1375 | 2035 |
| 19 | 470 | 535 | 665 | 835 | 1005 | 1670 | 2505 |
| 20 | 580 | 680 | 850 | 1100 | 1260 | 2110 | 3210 |

Quantiles use the lower inverse CDF: Q(p) is the smallest value with cumulative probability at least p. For 20 equally weighted scenarios, the requested percentiles 5, 10, 15, ..., 95 are precisely sorted positions **1, 2, 3, ..., 19**. Position 20 supplies the final 5% upper scenario; it is needed to define the distribution even though Q(100%) is not requested. At a tie the repeated value is retained. The median is Q(50%), sorted position 10, rather than the average of positions 10 and 11.

The CSV's quantile columns map to these sorted positions as follows:

| Column | lo90 | lo80 | lo70 | lo60 | lo50 | lo40 | lo30 | lo20 | lo10 | median | hi10 | hi20 | hi30 | hi40 | hi50 | hi60 | hi70 | hi80 | hi90 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Percentile | 5 | 10 | 15 | 20 | 25 | 30 | 35 | 40 | 45 | 50 | 55 | 60 | 65 | 70 | 75 | 80 | 85 | 90 | 95 |
| Sorted position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |

Thus every new-count CSV value is the indicated sorted position of the appropriate N column. Every cumulative value is 8,067 (cases) or 3,901 (deaths) plus the indicated sorted position of S1, S2, S3, or S4. For S1, S3, and S4, table row order is already sorted. For case S2 the row order is **1,2,3,4,5,6,7,8,10,9,11,12,13,14,16,15,17,18,19,20**. For death S2 it is **1,2,3,4,5,6,7,8,9,10,11,12,13,14,16,15,17,18,19,20**, with ties at 3/4 and 9/10. These explicit inputs, running sums, sorting rules, and anchor additions trace all 304 reported quantile values without any additional model or interpolation.

Worked hand calculations illustrate the rule and guard against adding quantiles:

- Cases scenario 10: N1 + N2 = 450 + 380 = 830; S3 = 830 + 390 = 1,220; S4 = 1,220 + 380 = 1,600. Scenario 9 has S2 = 435 + 400 = 835, so the +2 median cumulative addition is 835, from scenario 9. It is **not** 450 + 400 = 850, the sum of marginal medians. Therefore cumulative case medians are **8,067 + 450 = 8,517; 8,067 + 835 = 8,902; 8,067 + 1,220 = 9,287; 8,067 + 1,600 = 9,667**.
- Death scenario 10: 230 + 190 = 420; + 200 = 620; + 195 = 815. Cumulative death medians are **3,901 + 230 = 4,131; 3,901 + 420 = 4,321; 3,901 + 620 = 4,521; 3,901 + 815 = 4,716**. Adding marginal medians instead would incorrectly give 3,901 + 230 + 205 + 200 + 195 = 4,731 at +4.
- The +2 case hi50 is sorted S2 position 15, namely scenario 16's 615 + 570 = 1,185; **8,067 + 1,185 = 9,252**. Death hi50 likewise uses 325 + 300 = 625; **3,901 + 625 = 4,526**.
- Case +4 lo90: 220 + 150 = 370; + 100 = 470; + 65 = 535; **8,067 + 535 = 8,602**. Case +4 hi90: 860 + 950 = 1,810; + 1,120 = 2,930; + 1,400 = 4,330; **8,067 + 4,330 = 12,397**.
- Death +4 lo90: 100 + 70 = 170; + 45 = 215; + 25 = 240; **3,901 + 240 = 4,141**. Death +4 hi90: 470 + 535 = 1,005; + 665 = 1,670; + 835 = 2,505; **3,901 + 2,505 = 6,406**.
- At +1, addition of a fixed anchor preserves every quantile: for example case lo70 = 8,067 + 305 = **8,372**, and death hi30 = 3,901 + 265 = **4,166**. The same operation gives all 19 entries. Beyond +1 some tail quantiles still happen to add because those particular scenarios retain their ranks, but no general quantile-additivity rule was used.

Case cumulative 90% widths grow from **8,927 - 8,287 = 640** to **9,877 - 8,437 = 1,440**, **10,997 - 8,537 = 2,460**, and **12,397 - 8,602 = 3,795**. Death cumulative widths are **4,371 - 4,001 = 370**, **4,906 - 4,071 = 835**, **5,571 - 4,116 = 1,455**, and **6,406 - 4,141 = 2,265**. Accumulation and persistent scenario uncertainty explain this widening.

## Manual self-check

The output is `forecasts/numbers/2026-09-29.csv`. No same-date output existed, so no version suffix was needed. It has the exact requested header and **2 metrics x 2 types x 4 horizons = 16 rows**, all for DRC, with 19 ordered integer quantiles per row. All entries are non-negative. Sorting each marginal gives lo90 <= lo80 <= ... <= lo10 <= median <= hi10 <= ... <= hi90, with equality permitted at discrete ties.

Every path has cumulative = anchor + the running sum of its interval additions. Since every addition is non-negative, all cumulative paths and hence all their marginal quantiles are non-decreasing across horizons and at least the anchor. The +1 cumulative rows were manually checked as the corresponding anchors plus all 19 new values. Later cumulative rows were checked against the table sums and stated sorting order, including the +2 rank exchanges. The first new rows cover eight days and the others seven. Date offsets, probability-column labels, separate target definitions, and the literal CSV rows were reviewed manually; no scripts or numerical code were run to compute or validate any forecast or intermediate quantity.
