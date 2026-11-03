# DRC reporting-delay nowcast, 3 November 2026

Among the eventual confirmed reports from the occurrence week ending 1 November, estimated week-close missingness is **0.570 for cases (central 90% interval 0.300–0.840)** and **0.670 for deaths (0.400–0.940)**. These are judgmental delay distributions, weakly identified by aggregate surveillance. Reassessment of the new week supports retaining the mounted prior's broad fraction distribution; it does not empirically validate it.

## Frame and information cutoff

The runtime contract sets forecast_date to **2026-11-03** and the shared information cutoff to **2026-11-03T00:50:55Z**. The most recent Sunday is **2026-11-01**. The cohort is symptom onsets during **26 October–1 November** for cases and deaths occurring during those same seven days for deaths, conditional on eventual reporting as confirmed. Never-reported events are excluded.

The reference series' latest date with either confirmed metric is **2026-10-31**, with both present: **10,467 cumulative confirmed cases and 5,103 cumulative confirmed deaths**. These are the metric anchors, not cohort denominators. Horizon 0 refers to reporting by 1 November; +1 through +4 end **8, 15, 22 and 29 November**. Thus +1 covers 2–8 November and +4 covers 23–29 November. Each horizon_week_ending is its horizon_date. The tail after +4 consists entirely of eventual reports arriving after 29 November.

The series does not contain 1 November. Its absence is a missing notification endpoint, not zero reporting, and not proof that the occurrence cohort stopped filling in on 31 October. The forecast concerns completeness by Sunday despite that endpoint being unobserved.

All forecast arithmetic and intermediate quantities below were calculated by hand. Tools only listed, searched, read and wrote files; no numerical code, scripts, internet or Git were used. Source excerpts were confined to population surveillance and high-level programme status. Operational biological and clinical content was not used or reproduced.

## Repository evidence actually reviewed

Directory discovery found consolidated summaries with November updates, newer than the separately named September run files. Searches of the four consolidated summaries' date_report fields found updates through **1 November** and no later November/December dates. Used recent entries have dated report histories before the cutoff; no undated passage supplies a new adjustment. Report dates in these histories sometimes describe publication of the previous day's surveillance, not occurrence dates.

1. **`data/processed/DRC_numerical_data_daily.csv`**, read in full, is the reference for every national case/death count below. It contains a single cumulative report-date series, not a vintage-by-occurrence-date revision triangle. The death field on 30 October is blank; both confirmed fields on 7–8 October are blank. These are not zeros.
2. **`data/processed/DRC_numerical_data_daily_metadata.json`**, inspected for endpoints, fallback provenance and conflicts: the component confirmed series end on 29 October, but the combined `insp_fallback` supplies 31 October's 10,467/5,103 from report 170, `2026-10-31_INSP_report.pdf`. The spread summary's history at lines 1025–1036 dates that report's publication to 1 November, establishing cutoff eligibility. The metadata's July checked_at timestamp is stale and does not define the cutoff. Its conflict log retains 9,066 cases on 11 October against an alternative extraction of 9,065. The reference series governs; extraction conflicts are not evidence of delayed occurrence-cohort reporting.
3. **`data/processed/outdated_INSP_reports.csv`**, read: its latest replacement is dated 4 October and concerns the 1 October report. It supplies no numerical before/after cohort revisions. No revision triangle can be reconstructed from it.
4. **`data/context-summaries/context_summary.json`**, safely isolated sentence at line 3379: WHO describes 839 additional confirmed cases and 470 additional confirmed deaths in the week to 26 July, including 272 cases and 174 deaths identified by retrospective reconciliation. These events need not have occurred during that reporting period. The latest historical curve segment was flagged incomplete because of reporting delay. This is historical evidence for batch reporting, not a measured incomplete-week flag for the current cohort.
5. The same context file, line 26921 and report history at lines 26900–26915: South Ubangi alert returns were unavailable on 27 October, resumed on 28 October, unavailable on 29 October, resumed on 30 October and unavailable on 31 October. The latest report was published 1 November. Lines 29025–29041 date Africa CDC's 1 November report and say North Ubangi did not report alert data for 30 October. These are recurring surveillance gaps and partial recoveries, not national confirmed-event completeness estimates. Older Ituri community-engagement reporting entries at lines 26410–26444 end with 24 October activity published 25 October; their programme coverage is not substituted for case ascertainment.
6. **`data/spread-summaries/spread_summary.json`**, isolated national statements at line 9 and report history at lines 1025–1036: the latest national notification date is 31 October; individual onset and confirmation dates are not specified. Thus the series date must not be treated as an onset date. Subnational or foreign reports are not added to DRC counts, and foreign delays are not borrowed for this estimate.
7. **`data/npi-summaries/npi_summary.json`**, isolated high-level 31 October contact-follow-up status at line 747, with dated histories extending through 1 November: it reports ongoing follow-up and continuing disruption from a strike and attacks in Tshopo. This is a qualitative reason to allow heterogeneous delay; it supplies neither a national confirmation-delay distribution nor the size of an insecure-area backlog. No programme coverage percentage is used as confirmed-cohort completeness.
8. **`data/pharma-summaries/pharma_summary.json`**, lines 7508–7524: the entry for 31 October, published 1 November, reports reduced use of vaccination services in Tshopo and a pending continuity plan. This is broad programme context, not a measure of case-reporting throughput; it produces no numerical delay adjustment.
9. **`reasoning/2026-10-27_future-underreporting.md`** and **`prior_forecasts/future_underreporting/2026-10-27.csv`**, read as the mounted prior. Its coefficients are prior assumptions; outbreak evidence used here was independently checked in the current repository. References inside that prior to older files were not treated as files read in this run.

The historical reconciliation totals agree with the reference series as demonstrated below. No other national-total disagreement arises from the qualitative excerpts used. Provincial programme indicators have different denominators, while the metadata extraction conflict is explicitly resolved in favor of the reference series.

## Notification increments and truncation: hand arithmetic

These are mixed-cohort notifications, not onset/date-of-death incidence.

| Reporting date | Case increment | Death increment |
|---|---:|---:|
| 26 October | 10,141 − 10,060 = 81 | 4,928 − 4,887 = 41 |
| 27 October | 10,193 − 10,141 = 52 | 4,960 − 4,928 = 32 |
| 28 October | 10,274 − 10,193 = 81 | 4,992 − 4,960 = 32 |
| 29 October | 10,351 − 10,274 = 77 | 5,026 − 4,992 = 34 |
| 30 October | 10,414 − 10,351 = 63 | Missing cumulative endpoint |
| 31 October | 10,467 − 10,414 = 53 | 5,103 − 5,026 = 77 over TWO days |

Monday–Saturday case notifications total **81+52+81+77+63+53 = 407**, also **10,467−10,060 = 407**. Death notifications total **41+32+32+34+77 = 216**, also **5,103−4,887 = 216**. The two-day death increment is not a one-day dump, and its occurrence dates are unknown. Sunday is absent, so 407/216 cannot be called complete weekly totals.

For the preceding Monday–Saturday window, **9,964−9,552 = 412 cases**, **4,841−4,602 = 239 deaths**. Comparable new-minus-old differences are **407−412 = −5 cases**, **216−239 = −23 deaths**. Lower notifications do not establish improved reporting speed or fewer occurrences; neither metric shows a quantified current backlog-release event in the excerpts reviewed.

Complete recent notification weeks are:

| Week ending | Cases | Deaths |
|---|---:|---:|
| 11 October | 9,066−8,603 = 463 | 4,381−4,148 = 233 |
| 18 October | 9,552−9,066 = 486 | 4,602−4,381 = 221 |
| 25 October | 10,060−9,552 = 508 | 4,887−4,602 = 285 |

Historical reconciliation cross-check: **3,262−2,423 = 839 cases**, **1,437−967 = 470 deaths**, for the week ending 26 July. Specifically identified retrospective shares were **272/839 ≈ 0.324** and **174/470 ≈ 0.370**. Hand checks: **839×0.324 = 271.836** and **470×0.370 = 173.900**. These shares are of historical notifications, not missing fractions of a current occurrence cohort. They support the possibility of substantial backfill, especially for deaths, without measuring its current magnitude or age.

There are two sources of incompleteness: the missing latest Sunday notification endpoint and the usual right truncation of recent occurrences awaiting reporting. No mechanical one-seventh penalty is imposed for the absent endpoint. Even a complete notification week would combine recent and older occurrences. The safe evidence does not identify the latest cohort's actual on-time fraction, onset-to-report or death-to-report lag, current backlog size/age, current turnaround, quantified testing-scale-up effect, or an October/November incomplete-epi-week flag. It cannot distinguish acceleration of recent confirmation from release of older backlog. Local disruptions suggest heterogeneity, but do not quantify a national delay penalty.

## Comparison with the mounted forecast

The 27 October forecast targeted the **19–25 October** occurrence cohort, anchored on 24 October at **9,964 cases and 4,841 deaths**. Those anchor values remain unchanged. The 18 October baseline of **9,552/4,602** is also unchanged. Its six-day notification totals **412/239** therefore remain the same in this vintage.

The newly available 25 October endpoint adds **10,060−9,964 = 96 cases** and **4,887−4,841 = 46 deaths**, completing that reporting week's totals as **412+96 = 508** and **239+46 = 285**. This is newly available endpoint information, not a demonstrated revision to the earlier cumulative values or measured late reporting of the prior occurrence cohort.

The prior cohort's +1 week ends **1 November**. Only its first six days are visible: **407 cases and 216 deaths**. The prior median +1 fractions were **0.245 and 0.230**, with remaining fractions **0.325 and 0.440**. The observed notifications cannot be assigned to that cohort or divided by a known eventual denominator, so realized backfill fractions and interval coverage cannot be scored. There is no full old numerical vintage with which to exclude every historical revision.

The new evidence changes the notification scale and identifies recurring late-October provincial gaps. It does not identify a defensible direction or magnitude of change in national occurrence-week delay. I retain the prior fraction coefficients after reassessment, rather than interpreting lower death notification flow as faster attribution or allowing repeated descriptions of the same disruption to compound an arbitrary penalty. Dates, anchors, evidence, comparisons and contextual counts are updated. This retention is an explicit judgment under weak identification, not a calibrated finding.

## Joint delay scenarios

For each metric let L1–L4 be incremental fractions of the entire eventual cohort reported in weeks +1 through +4, and T the eventual fraction arriving after +4. Define **U=L1+L2+L3+L4+T**, with on-time fraction **1−U**. Define **S1=L2+L3+L4+T; S2=L3+L4+T; S3=L4+T; S4=T**. U is `unreported_this_week`; Lk is `late_report_fraction`; Sk is `still_unreported_fraction`. Timing within the after-four-week tail is unspecified, but none of it is never-reported.

At the median, the case distribution is **0.430 on time; 0.245, 0.140, 0.075, 0.040 in +1…+4; 0.070 after +4**. The death distribution is **0.330 on time; 0.230, 0.175, 0.115, 0.065 in +1…+4; 0.085 after +4**.

Judgment calls are explicit: (a) substantial initial missingness reflects week-close truncation and historical retrospective reporting; its exact magnitude is not estimated from the notification increments; (b) a large early catch-up component is consistent with an ongoing daily reporting stream and general surveillance experience, but those increments do not establish a one-to-two-week lag; (c) later arrivals reflect heterogeneous reporting and reconciliation; (d) deaths receive longer attribution delays than cases based on general surveillance knowledge and the historically larger retrospective death share; (e) broad ranges reflect the absence of cohort-linked evidence. The precise coefficients below remain elicited assumptions inherited as a prior, not ratios fitted to current data.

Use a uniform scenario rank **p∈[0,1]**, and **z=(p−0.50)/0.05**, so z runs from −10 to 10. Each primitive is **m+a z for z≤0**, and **m+b z for z≥0**. These piecewise-linear scenario paths specify a continuous joint distribution without numerical simulation:

| Metric | Primitive | m | a | b |
|---|---|---:|---:|---:|
| Cases | L1 | 0.245 | 0.010 | 0.004 |
| Cases | L2 | 0.140 | 0.006 | 0.005 |
| Cases | L3 | 0.075 | 0.005 | 0.006 |
| Cases | L4 | 0.040 | 0.004 | 0.006 |
| Cases | T | 0.070 | 0.005 | 0.009 |
| Deaths | L1 | 0.230 | 0.010 | 0.003 |
| Deaths | L2 | 0.175 | 0.006 | 0.004 |
| Deaths | L3 | 0.115 | 0.005 | 0.006 |
| Deaths | L4 | 0.065 | 0.004 | 0.006 |
| Deaths | T | 0.085 | 0.005 | 0.011 |

All primitives within one metric share p, imposing **perfect positive rank dependence**. More severe scenarios combine greater total missingness with more mass in later weeks. The increasing later upper slopes express uncertainty about persistent delay. This construction omits independent reallocations across weeks at fixed U, so the intervals are not empirically calibrated coverage claims. Case and death ranks may be independent; only separate metric marginals are requested and no cross-metric correlation is inferred.

Adding primitive coefficients by hand gives all derived rows:

| Metric | Quantity | m | a | b |
|---|---|---:|---:|---:|
| Cases | U | 0.570 | 0.030 | 0.030 |
| Cases | S1 | 0.325 | 0.020 | 0.026 |
| Cases | S2 | 0.185 | 0.014 | 0.021 |
| Cases | S3 | 0.110 | 0.009 | 0.015 |
| Cases | S4 | 0.070 | 0.005 | 0.009 |
| Deaths | U | 0.670 | 0.030 | 0.030 |
| Deaths | S1 | 0.440 | 0.020 | 0.027 |
| Deaths | S2 | 0.265 | 0.014 | 0.023 |
| Deaths | S3 | 0.150 | 0.009 | 0.017 |
| Deaths | S4 | 0.085 | 0.005 | 0.011 |

For example, case U has **m=0.245+0.140+0.075+0.040+0.070=0.570**, **a=0.010+0.006+0.005+0.004+0.005=0.030**, **b=0.004+0.005+0.006+0.006+0.009=0.030**. Death S2 has **m=0.115+0.065+0.085=0.265**, **a=0.005+0.004+0.005=0.014**, **b=0.006+0.006+0.011=0.023**. Other rows are the displayed suffix sums.

## Traceability of every CSV fraction and manual self-check

The quantile columns, in order, are percentiles **5,10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,85,90,95**. Their z values are **−9,−8,−7,−6,−5,−4,−3,−2,−1,0,1,2,3,4,5,6,7,8,9**. For every (m,a,b) row the nineteen CSV values are exactly:

**m−9a, m−8a, m−7a, m−6a, m−5a, m−4a, m−3a, m−2a, m−a, m, m+b, m+2b, m+3b, m+4b, m+5b, m+6b, m+7b, m+8b, m+9b.**

Thus **loX=m−(X/10)a** and **hiX=m+(X/10)b** for X=10,20,…,90. The two coefficient tables, formulas and date mapping trace every CSV cell. Every grid value is an exact multiple of 0.001; no hidden rounding algorithm is needed. Hand examples: case L1 lo90 **0.245−9×0.010=0.155**; case S2 hi50 **0.185+5×0.021=0.290**; death S1 hi90 **0.440+9×0.027=0.683**. U's 90% limits are **0.570±0.270 = 0.300,0.840** and **0.670±0.270 = 0.400,0.940**.

Representative coherent paths:

| Metric / percentile | U | L1 | L2 | L3 | L4 | T |
|---|---:|---:|---:|---:|---:|---:|
| Cases / 5 | 0.300 | 0.155 | 0.086 | 0.030 | 0.004 | 0.025 |
| Cases / 50 | 0.570 | 0.245 | 0.140 | 0.075 | 0.040 | 0.070 |
| Cases / 95 | 0.840 | 0.281 | 0.185 | 0.129 | 0.094 | 0.151 |
| Deaths / 5 | 0.400 | 0.140 | 0.121 | 0.070 | 0.029 | 0.040 |
| Deaths / 50 | 0.670 | 0.230 | 0.175 | 0.115 | 0.065 | 0.085 |
| Deaths / 95 | 0.940 | 0.257 | 0.211 | 0.169 | 0.119 | 0.184 |

Median remaining fractions, by hand: cases **0.570−0.245=0.325; 0.325−0.140=0.185; 0.185−0.075=0.110; 0.110−0.040=0.070**. Deaths **0.670−0.230=0.440; 0.440−0.175=0.265; 0.265−0.115=0.150; 0.150−0.065=0.085**. By construction, **U=ΣLk+S4** and **Sk=U−Σ(j≤k)Lj** hold on every path. Quantiles generally do not add, but the shared increasing rank here makes the identities exact at matching quantiles, including medians.

At full support endpoints z=−10 and +10, U ranges over **0.270–0.870 for cases** and **0.370–0.970 for deaths**. The smallest primitive is case L4: **0.040−10×0.004=0.000**. All primitives are nonnegative; their sum is at most one. Every fraction and on-time complement is therefore in [0,1]. Positive slopes give ascending quantile columns. S values are suffix sums of nonnegative components, establishing **U≥S1≥S2≥S3≥S4** for every scenario and every quantile. For example, the case 5th-percentile chain is **0.300≥0.145≥0.059≥0.029≥0.025**; the death 95th-percentile chain is **0.940≥0.683≥0.472≥0.303≥0.184**.

Two-week catch-up among the initially missing pool is **(0.245+0.140)/0.570=0.385/0.570≈67.5%** for cases and **(0.230+0.175)/0.670=0.405/0.670≈60.4%** for deaths. By four weeks it is **0.500/0.570≈87.7%** and **0.585/0.670≈87.3%**. The full-cohort shares still missing after +4 are **0.070 cases** and **0.085 deaths**.

## Implied late counts: conditional context only

The eventual occurrence-cohort denominators are unknown. To supply a scale illustration, normalize six observed notification days to seven under a constant reporting-rate assumption: **407×7/6=2,849/6=474 5/6≈475 cases**, **216×7/6=1,512/6=252 deaths**. Treating those scales as eventual occurrence-cohort sizes additionally assumes approximately stationary occurrence and reporting, which is unverified. This is neither an estimate of missing Sunday reports nor a four-week count forecast, and these counts do not enter the CSV fraction estimates. Cumulative anchors and mixed-cohort notifications divided by an on-time fraction are not used as cohort denominators.

| Median component | If eventual cases = 475 | If eventual deaths = 252 |
|---|---:|---:|
| Missing by week close | 475×0.570=270.750 | 252×0.670=168.840 |
| Late +1 | 475×0.245=116.375 | 252×0.230=57.960 |
| Late +2 | 475×0.140=66.500 | 252×0.175=44.100 |
| Late +3 | 475×0.075=35.625 | 252×0.115=28.980 |
| Late +4 | 475×0.040=19.000 | 252×0.065=16.380 |
| After +4 | 475×0.070=33.250 | 252×0.085=21.420 |

Hand checks: **475×0.245=475×(0.250−0.005)=118.750−2.375=116.375**; **252×0.175=252×(0.100+0.075)=25.200+18.900=44.100**. Conservation: **116.375+66.500+35.625+19.000+33.250=270.750** and **57.960+44.100+28.980+16.380+21.420=168.840**. Any other eventual cohort size rescales these illustrative counts proportionally.

## Output review and limitations

Output: **`forecasts/future_underreporting/2026-11-03.csv`**. No same-date output or reasoning file was present, so no rerun suffix was required. The exact requested header has eight label fields and nineteen quantile fields. There are **18 data rows**, nine per metric: one U row at 0, four L rows and four S rows at +1…+4. Fractions have three decimal places. Dates, row layout, interval steps, bounds and conservation were reviewed manually without computed validation.

The main uncertainties are missing occurrence/report linkage, the absent Sunday endpoint, unknown current backlog age and throughput changes, transfer of historical reconciliation evidence to the current week, heterogeneous provincial surveillance and the restrictive shared-rank dependence. A change in notification flow alone cannot resolve them. The broad intervals represent judgmental uncertainty rather than measured coverage. This is a reporting-delay/backfill nowcast among eventually confirmed reports of the latest occurrence week; never-reported cases/deaths belong to the separate underreporting task.
