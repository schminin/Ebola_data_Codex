DRC reporting-delay nowcast, issued 17 November 2026

For the occurrence week 9–15 November, the median fraction not yet reported by Sunday close is 0.570 for cases (central 90% interval 0.300–0.840) and 0.670 for deaths (0.400–0.940). The median fractions still awaiting reporting after four additional weeks are 0.090 and 0.115. These are judgmental reporting-delay estimates conditional on eventual confirmation and reporting. Never-reported events are excluded. The aggregate data cannot identify either the eventual occurrence-cohort sizes or their delay distribution directly.

The runtime contract supplies forecast_date 2026-11-17 and information cutoff 2026-11-17T00:37:04Z. The latest Sunday on or before that date is 2026-11-15. Cases belong to the cohort by symptom onset during 9–15 November; deaths belong by date of death during those dates. The latest row with confirmed cases or deaths in the reference series is 2026-11-14, with both metrics present: 11,376 cumulative confirmed cases and 5,568 cumulative confirmed deaths. These are the anchors, not cohort denominators. The missing Sunday endpoint does not change the target week.

| Horizon | Reporting week ending / horizon date |
|---|---|
| 0 | 2026-11-15 |
| +1 | 2026-11-22 |
| +2 | 2026-11-29 |
| +3 | 2026-12-06 |
| +4 | 2026-12-13 |

The tail after +4 consists of eventual reports arriving after 13 December. Only DRC is forecast. All arithmetic, scenario construction, quantile evaluation and numerical checks were performed by hand. Tools were used to discover, search, read and write files, without calculation scripts, internet access or Git. Only population-level surveillance findings inform this forecast; operational biological and clinical material is excluded.

Sources read and evidence used:

1. `data/processed/DRC_numerical_data_daily.csv`: the reference for all national case and death counts, including the latest daily increments, recent Sunday endpoints and the July reconciliation comparison below. It contains notification-date cumulative totals, not linked occurrence/report records or a vintage revision triangle.
2. `data/processed/DRC_numerical_data_daily_metadata.json`: the current case/death component endpoints agree with 14 November and 11,376/5,568. The fallback identifies INSP report 184. Its top-level July `checked_at` is stale and is not used as the publication date. The extraction-conflict record gives 10,878 cases for 6 November in the retained series versus 10,879 in an alternative extraction; the reference 10,878 governs. This source conflict is not an occurrence-cohort revision. `data/processed/outdated_INSP_reports.csv` lists replacements through 4 October but supplies no numerical cohort-revision observations.
3. `data/context-summaries/context_summary.json`, line 3389, isolated surveillance findings: WHO attributes 272 of 839 additional confirmed cases and 174 of 470 additional confirmed deaths in the week to 26 July to retrospective reconciliation. Its historical curve flags the latest epidemiological week as incomplete because of reporting delays. This demonstrates historical batching and right truncation, not a measured incomplete fraction for November.
4. The same context file, lines 34816–34834 and 34921–34936: reports published 13 and 15 November describe pending-result workload in Yakoma on 12 and 14 November; the latter also describes a local interruption. The reported pending workload is 18 on 12 November and 51 on 14 November. North Kivu reports 118 still pending on 14 November. These source quantities count samples, not unique people or future confirmed events. No age distribution or waiting-time estimate is supplied, and pending does not establish overdue. I use only the high-level finding of unresolved local reporting workload, without estimating confirmed-case counts from these quantities or adding them across places.
5. The same context file, lines 34904–34919 and 34965–34987: the report published 14 November describes weak community-death alert reporting in Bas-Uele for 13 November. Reports published 15 November describe poor communication networks and insufficient communication credit for contact follow-up and active case finding in North Ubangi on 14 November. These support possible delayed attribution and heterogeneous reporting. Death-alert weakness may also cause never-reporting, which this forecast deliberately excludes; no rate of never-reporting is inferred.
6. `data/spread-summaries/spread_summary.json`, isolated national sentences at line 9 and report history at lines 1070–1101: INSP report 184 was published 15 November and covers 14 November notifications. Recent dates are explicitly notification dates, without individual onset dates. This establishes that the anchor was available before issue time, while distinguishing publication lag from occurrence-to-report lag.
7. `data/npi-summaries/npi_summary.json`, isolated surveillance findings at lines 24325, 24483 and 25186: contact follow-up continued in Tshopo and North Ubangi through 14 November, and community surveillance activity was reported for 13 November. Tshopo's 14 November follow-up was 723/841, while North Ubangi's was 154/154. These are separate programme denominators, not confirmation completeness. They counter an assumption of nationwide surveillance stoppage without measuring national catch-up speed. I use them qualitatively only.
8. `data/pharma-summaries/pharma_summary.json`: searched dated report histories through 15 November and isolated the programme-reporting statement at line 8233, associated with histories published 8 and 10 November at lines 8210–8237. It describes declining vaccination-programme reporting completeness. That denominator differs from confirmed-event surveillance and produces no numerical delay adjustment. The newest entries supply no usable occurrence-to-report information; other content is excluded.
9. `reasoning/2026-11-10_future-underreporting.md` and `prior_forecasts/future_underreporting/2026-11-10.csv`: the mounted prior was read and compared with the new reference series. The prior's elicited coefficients are prior assumptions, not newly observed delay data. Files cited by that prior but not mounted/read in this run are not used as independent evidence.

Directory listings identified the consolidated summaries, updated on 16 November, as newer than the September run outputs. Their dated histories extend through 15 November; searches found no 16 November or later publication entries in these summaries. Publication histories, rather than file modification times alone, establish eligibility of the evidence used. The July reconciliation quantities agree with the reference series below. The contemporary qualitative findings used do not contradict its national totals; pending workload and programme follow-up counts have different units and denominators.

Latest increments and truncation, calculated by hand:

| Notification date | Cases | Deaths |
|---|---:|---:|
| 9 November | 11,042−10,990 = 52 | 5,387−5,354 = 33 |
| 10 November | 11,114−11,042 = 72 | 5,433−5,387 = 46 |
| 11 November | 11,197−11,114 = 83 | 5,471−5,433 = 38 |
| 12 November | 11,254−11,197 = 57 | 5,505−5,471 = 34 |
| 13 November | 11,316−11,254 = 62 | 5,532−5,505 = 27 |
| 14 November | 11,376−11,316 = 60 | 5,568−5,532 = 36 |

The six-day totals are 52+72+83+57+62+60 = 386 cases, also 11,376−10,990 = 386; and 33+46+38+34+27+36 = 214 deaths, also 5,568−5,354 = 214. The previous Monday–Saturday totals are 10,920−10,532 = 388 and 5,323−5,126 = 197. The changes are therefore 386−388 = −2 cases and 214−197 = +17 deaths. Continued daily notifications support some ongoing throughput; these differences do not identify incidence changes, reporting acceleration or a new backlog dump.

| Complete notification week ending | Cases | Deaths |
|---|---:|---:|
| 25 October | 10,060−9,552 = 508 | 4,887−4,602 = 285 |
| 1 November | 10,532−10,060 = 472 | 5,126−4,887 = 239 |
| 8 November | 10,990−10,532 = 458 | 5,354−5,126 = 228 |

For the historical week ending 26 July, the reference gives 3,262−2,423 = 839 cases and 1,437−967 = 470 deaths. Identified retrospective shares were 272/839 ≈ 0.324 and 174/470 ≈ 0.370; multiplication checks are 839×0.324 = 271.836 and 470×0.370 = 173.900. These are shares of that week's notifications, not missing fractions of an occurrence cohort. They support substantial possible batching and a larger retrospective component for deaths, without determining today's coefficients.

The absent 15 November endpoint represents missing observation of Sunday notifications. Separately, events occurring late in the week have had little time to enter reports. I do not impose a one-seventh missingness penalty, assume zero Sunday reports, or convert the one-day publication gap into onset-to-report delay. No current-week incomplete-epi-week flag was identified in the reviewed surveillance statements. The historical incomplete-week flag cannot be relabelled as current.

The permitted evidence does not quantify the current cohort's on-time share, onset/death-to-report gaps, national backlog size or age, national turnaround, affected population weights, or a testing-scale-up effect on delays. Local pending workload cannot distinguish normal work in progress from prolonged delay. Any scale-up could accelerate recent reporting while releasing older reports, but neither effect can be measured here. Within-week occurrence timing is also unknown. These limitations motivate broad uncertainty rather than a fitted delay curve.

Comparison with the mounted prior:

The 10 November forecast targeted the occurrence week 2–8 November and anchored on 7 November at 10,920 cases / 5,323 deaths. Those values and its 1 November baseline of 10,532/5,126 are unchanged in the current reference. The newly visible Sunday 8 November adds 10,990−10,920 = 70 cases and 5,354−5,323 = 31 deaths. The prior six-day totals therefore become 388+70 = 458 and 197+31 = 228. This is completion of a notification window; it is not evidence that 70/31 events from that occurrence cohort arrived late.

The prior cohort's +1 reporting week ends 15 November. Only its first six notification days are available, containing the 386/214 calculated above. The prior predicted median +1 fractions of 0.235 cases and 0.215 deaths, leaving 0.335/0.455 still unreported. The new reports lack occurrence-cohort labels and eventual denominators, so realized backfill, bias and interval coverage cannot be scored. No full prior numerical vintage is mounted: comparisons are limited to quantities preserved in prior reasoning and the prior CSV. No change in the compared cumulative endpoints is observed; unobserved revisions elsewhere cannot be ruled out.

After reassessing the new evidence, I retain the prior distribution of total week-close missingness: its broad range remains appropriate because neither continuing notifications nor local interruptions establish a national change in U. I make a modest timing adjustment: at each scenario rank, move 0.010 of the case cohort and 0.015 of the death cohort from week +1 to after week +4. Thus case L1 changes 0.235−0.010 = 0.225 and T changes 0.080+0.010 = 0.090; death L1 changes 0.215−0.015 = 0.200 and T changes 0.100+0.015 = 0.115. The fresh local interruption, unresolved workload and communication limitations support this direction; the death-alert weakness supports the somewhat larger death adjustment. Continued contact surveillance argues against a large national deterioration assumption.

The exact shifts are judgment calls, not estimated national rates, and should not be mechanically repeated on future runs. They represent a small precautionary reallocation within existing broad uncertainty. General epidemiological knowledge supports occurrence-week truncation and slower retrospective death attribution; the historical reconciliation and current surveillance findings support allowing both early catch-up and a prolonged tail. Nothing in the available evidence identifies the precise one-to-two-week share. Retained coefficients have been reassessed, not validated by the aggregate comparison.

Joint scenario construction and traceability of every CSV value:

For each metric, let L1–L4 be incremental fractions of the entire eventual cohort reporting in weeks +1 through +4, and T the fraction reporting later. Define U = L1+L2+L3+L4+T. The on-time fraction is 1−U. Define S1 = L2+L3+L4+T, S2 = L3+L4+T, S3 = L4+T and S4 = T. U maps to `unreported_this_week`, Lk to `late_report_fraction`, and Sk to `still_unreported_fraction`.

Use a continuous uniform scenario rank p between 0 and 1, with z = (p−0.50)/0.05 between −10 and +10. A primitive with coefficients (m,a,b) equals m+a z when z≤0 and m+b z when z≥0. This is an explicitly specified judgmental distribution of coherent scenarios, requiring no simulation or numerical fitting.

| Metric | Primitive | m | a | b |
|---|---|---:|---:|---:|
| Cases | L1 | 0.225 | 0.010 | 0.004 |
| Cases | L2 | 0.140 | 0.006 | 0.005 |
| Cases | L3 | 0.075 | 0.005 | 0.006 |
| Cases | L4 | 0.040 | 0.004 | 0.006 |
| Cases | T | 0.090 | 0.005 | 0.009 |
| Deaths | L1 | 0.200 | 0.010 | 0.003 |
| Deaths | L2 | 0.175 | 0.006 | 0.004 |
| Deaths | L3 | 0.115 | 0.005 | 0.006 |
| Deaths | L4 | 0.065 | 0.004 | 0.006 |
| Deaths | T | 0.115 | 0.005 | 0.011 |

All primitives within a metric share the same rank: perfect positive rank dependence. More incomplete scenarios raise all late components, with greater upper-side growth in the later components. Case and death ranks may be independent; no cross-metric dependence is estimated. This construction omits independent redistribution between weeks at fixed U, so it is a simplifying uncertainty model, not a calibrated representation of all possible delay shapes. The widths retain the prior's broad elicited uncertainty because the new aggregate evidence does not increase identification.

Adding primitive medians and slopes by hand gives:

| Metric | Derived quantity | m | a | b |
|---|---|---:|---:|---:|
| Cases | U | 0.570 | 0.030 | 0.030 |
| Cases | S1 | 0.345 | 0.020 | 0.026 |
| Cases | S2 | 0.205 | 0.014 | 0.021 |
| Cases | S3 | 0.130 | 0.009 | 0.015 |
| Cases | S4 | 0.090 | 0.005 | 0.009 |
| Deaths | U | 0.670 | 0.030 | 0.030 |
| Deaths | S1 | 0.470 | 0.020 | 0.027 |
| Deaths | S2 | 0.295 | 0.014 | 0.023 |
| Deaths | S3 | 0.180 | 0.009 | 0.017 |
| Deaths | S4 | 0.115 | 0.005 | 0.011 |

For example, case U has median 0.225+0.140+0.075+0.040+0.090 = 0.570, lower slope 0.010+0.006+0.005+0.004+0.005 = 0.030, and upper slope 0.004+0.005+0.006+0.006+0.009 = 0.030. Death S2 has median 0.115+0.065+0.115 = 0.295, lower slope 0.005+0.004+0.005 = 0.014, and upper slope 0.006+0.006+0.011 = 0.023. All other derived coefficients are the indicated suffix sums.

The requested CSV fraction columns correspond, in order, to percentiles 5,10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,85,90,95. Their z values are −9,−8,−7,−6,−5,−4,−3,−2,−1,0,1,2,3,4,5,6,7,8,9. For each coefficient row, I evaluated by hand:

`m−9a, m−8a, m−7a, m−6a, m−5a, m−4a, m−3a, m−2a, m−a, m, m+b, m+2b, m+3b, m+4b, m+5b, m+6b, m+7b, m+8b, m+9b`.

Equivalently, loX = m−(X/10)a and hiX = m+(X/10)b. The coefficient tables and this rule specify every CSV fraction; the date table specifies every horizon label. Values on this grid are exact multiples of 0.001. Examples: case L1 lo90 = 0.225−9×0.010 = 0.135; case S2 hi50 = 0.205+5×0.021 = 0.310; death S1 hi90 = 0.470+9×0.027 = 0.713; death S4 lo10 = 0.115−0.005 = 0.110. Headline limits are 0.570±9×0.030 = 0.300,0.840 and 0.670±9×0.030 = 0.400,0.940.

Manual conservation and bounds checks:

| Metric / percentile | U | L1 | L2 | L3 | L4 | T |
|---|---:|---:|---:|---:|---:|---:|
| Cases / 5 | 0.300 | 0.135 | 0.086 | 0.030 | 0.004 | 0.045 |
| Cases / 50 | 0.570 | 0.225 | 0.140 | 0.075 | 0.040 | 0.090 |
| Cases / 95 | 0.840 | 0.261 | 0.185 | 0.129 | 0.094 | 0.171 |
| Deaths / 5 | 0.400 | 0.110 | 0.121 | 0.070 | 0.029 | 0.070 |
| Deaths / 50 | 0.670 | 0.200 | 0.175 | 0.115 | 0.065 | 0.115 |
| Deaths / 95 | 0.940 | 0.227 | 0.211 | 0.169 | 0.119 | 0.214 |

Median remaining fractions follow by subtraction: cases 0.570−0.225 = 0.345; 0.345−0.140 = 0.205; 0.205−0.075 = 0.130; 0.130−0.040 = 0.090. Deaths 0.670−0.200 = 0.470; 0.470−0.175 = 0.295; 0.295−0.115 = 0.180; 0.180−0.065 = 0.115. The median on-time fractions are 1−0.570 = 0.430 and 1−0.670 = 0.330.

At full-support endpoints z=−10 and +10, case U spans 0.570±0.300 = 0.270–0.870 and death U spans 0.670±0.300 = 0.370–0.970. The smallest primitive is case L4: 0.040−10×0.004 = 0.000. All other primitives are nonnegative, and their sum is below one. Hence every component and on-time complement is in [0,1] over the entire support, not just the reported quantiles.

Positive slopes give ascending quantiles. Nonnegative suffix sums prove U≥S1≥S2≥S3≥S4 on every scenario and at every quantile. Illustrative chains are cases at the 5th percentile: 0.300≥0.165≥0.079≥0.049≥0.045; deaths at the 95th percentile: 0.940≥0.713≥0.502≥0.333≥0.214. The conservation identities hold exactly on every path by construction. Although quantiles do not generally add, the shared increasing rank here makes matching quantiles additive exactly, including medians.

At the median, the first two further weeks recover (0.225+0.140)/0.570 = 0.365/0.570 ≈ 64.0% of initially missing cases and (0.200+0.175)/0.670 = 0.375/0.670 ≈ 56.0% of initially missing deaths. Checks: 0.570×0.640 = 0.3648 and 0.670×0.560 = 0.3752. By four weeks, the corresponding fractions recovered are (0.570−0.090)/0.570 = 0.480/0.570 ≈ 84.2% and (0.670−0.115)/0.670 = 0.555/0.670 ≈ 82.8%. The CSV always uses the entire eventual cohort, not the initially missing pool.

Implied counts for scale only:

The actual eventual 9–15 November cohort sizes are unknown. Suppose, solely for context, that they equal the latest complete notification week's 458 cases and 228 deaths. This requires unverified approximate stability of occurrence and reporting and is not a cohort-size estimate, a Sunday imputation or a four-week count forecast. Multiplying these illustrative denominators by the median fractions gives:

| Component | Cases if eventual cohort = 458 | Deaths if eventual cohort = 228 |
|---|---:|---:|
| Unreported at week close | 458×0.570 = 261.060 | 228×0.670 = 152.760 |
| Late +1 | 458×0.225 = 103.050 | 228×0.200 = 45.600 |
| Late +2 | 458×0.140 = 64.120 | 228×0.175 = 39.900 |
| Late +3 | 458×0.075 = 34.350 | 228×0.115 = 26.220 |
| Late +4 | 458×0.040 = 18.320 | 228×0.065 = 14.820 |
| After +4 | 458×0.090 = 41.220 | 228×0.115 = 26.220 |

Hand examples: 458×0.225 = 458×(0.200+0.025) = 91.600+11.450 = 103.050; 228×0.175 = 228×(0.100+0.075) = 22.800+17.100 = 39.900. Count conservation: 103.050+64.120+34.350+18.320+41.220 = 261.060 and 45.600+39.900+26.220+14.820+26.220 = 152.760. Different eventual cohort sizes simply rescale this illustration and do not change the forecast fractions.

The deliverables are `forecasts/future_underreporting/2026-11-17.csv` and `reasoning/2026-11-17_future-underreporting.md`. No same-date outputs existed, so a version suffix was unnecessary. The CSV has the exact requested header, eight label fields followed by nineteen fraction fields, and 18 data rows: one U, four L and four S rows for each of two metrics. Fractions have three decimal places. Manual review checked the date mapping, quantile arithmetic, ordering, bounds, cumulative monotonicity and conservation.

The main uncertainties are absent occurrence/report linkage and denominators, the missing Sunday endpoint, unknown duration and national weight of local disruptions, possible changes in reporting throughput, transfer of historical reconciliation evidence to November, and restrictive scenario dependence. The modest timing adjustment is elicited rather than fitted, and interval widths are not an empirical coverage claim. This deliverable estimates reporting-delay/backfill for the latest occurrence week among eventual confirmed reports, excluding never-reported cases and deaths.
