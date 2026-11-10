# DRC reporting-delay nowcast issued 10 November 2026

For the occurrence cohort ending 8 November, the median fraction still unreported at week close is **0.570 for cases (central 90% interval 0.300–0.840)** and **0.670 for deaths (0.400–0.940)**. The median fractions arriving after four further weeks are **0.080 and 0.100**. These are judgmental estimates conditional on eventual confirmation and reporting; never-reported events are outside the denominator. Aggregate notifications do not identify an occurrence-cohort delay distribution.

## Frame and source eligibility

The runtime contract supplies forecast_date **2026-11-10** and cutoff **2026-11-10T06:09:12Z**. The latest Sunday is **2026-11-08**, so the cohort covers **2–8 November**: symptom-onset dates for cases and dates of death for deaths. Only DRC is forecast. No other country's surveillance parameters are used.

The reference file `data/processed/DRC_numerical_data_daily.csv` ends on **2026-11-07**, with **10,920 cumulative confirmed cases and 5,323 cumulative confirmed deaths**. Both metrics are present, so these are the anchors and 7 November is anchor_date. They are not cohort denominators. Horizon 0 ends 8 November; +1, +2, +3 and +4 end **15 November, 22 November, 29 November and 6 December**, respectively. These are also the horizon dates. The after-four-week tail arrives after 6 December and eventually reports.

Directory listings identified the consolidated context, spread, NPI and pharma summaries as newer than their September run files. Their latest dated report histories reach 8 November; a search for later November report dates found none. Used contemporary passages have publication dates before the cutoff. Filesystem modification dates were used for discovery, not as publication dates. The numerical metadata's July `checked_at` is stale; the dated fallback and summary histories establish eligibility of the November endpoint.

All forecast calculations, intermediate arithmetic and checks were done by hand. Tools only discovered, searched, read and wrote files; no calculation scripts, numerical execution, internet or Git were used. Only population-level surveillance findings were used. Mixed-content passages unrelated to that purpose were excluded from the analysis and output; no operational biological or clinical detail is needed for this estimate.

## Evidence read and used

1. **`data/processed/DRC_numerical_data_daily.csv`**: read the cumulative series and reread the latest October–November rows. This is authoritative for every national case/death count below. It has notification dates, missing dates and blank cells, but no occurrence-to-report linkage or vintage revision triangle.
2. **`data/processed/DRC_numerical_data_daily_metadata.json`**: confirmed the 7 November fallback of 10,920/5,323 from INSP report 177. The component feeds stop on 6 November, while the combined reference includes the later fallback. An extraction conflict at 11 October retains 9,066 cases versus an alternative 9,065; the reference series governs. This is not evidence of occurrence-cohort backfill.
3. **`data/processed/outdated_INSP_reports.csv`**: its latest replacement is dated 4 October for a 1 October report. It supplies no numerical before/after cohort revisions.
4. **`data/context-summaries/context_summary.json`, line 3389**, isolated historical surveillance statements: WHO attributes 272 of 839 additional confirmed cases and 174 of 470 additional confirmed deaths in the week to 26 July to retrospective reconciliation. Its historical curve marks the latest week incomplete because of reporting delays. This is evidence that substantial batch reporting has occurred, not an incomplete-week measurement for November.
5. **The same context file, lines 31792–31817**: reports published 4–6 November describe a local interruption in Buta, pending reporting-related workload on 3–4 November, and renewed activity on 5 November without confirmation that the pending workload had cleared. Only this high-level interruption/recovery finding is used. No backlog count, turnaround distribution, national affected share or technical implementation detail is inferred.
6. **The same context file, isolated recent sentences at line 21151**: Bafwasende and Kabondo did not transmit contact-follow-up data on 4 November because of insecurity; the report for 6 November explicitly describes weak alert notification in Tshopo, especially death alerts. **Lines 29660–29689** date reports published 4, 6 and 7 November: North Ubangi alert indicators were unavailable on 3 November, reported again on 5 November, and unavailable again on 6 November. These are surveillance interruptions, not estimates of confirmed-cohort completeness. Weak death alerts can also signify never-reporting; that component is deliberately not included here.
7. **`data/spread-summaries/spread_summary.json`, isolated national sentences at line 9 and histories at lines 1035–1069**: report 177 was published 8 November and covers notifications for 7 November. Recent dates are expressly notification dates, without individual onset or confirmation dates. This verifies the anchor's eligibility and prevents interpreting notification dates as occurrence dates.
8. **`data/npi-summaries/npi_summary.json`, lines 23426–23460**: dated INSP histories through 8 November accompany Tshopo follow-up of 417/548 contacts (76.1%) on 4 November and 628/1,275 (49.3%) on 7 November, amid strike and security disruption. The changing denominators preclude treating that difference as a national deterioration estimate. **Lines 23708–23721** give a 7 November publication describing a 5–6 November security incident disrupting observation/follow-up in North Kivu. These support heterogeneous delay qualitatively.
9. **`data/pharma-summaries/pharma_summary.json`, lines 8090–8103**: the newest entry, published 8 November about 7 November, describes a vaccination campaign in Tshopo and declining programme reporting completeness. This has a different denominator and supplies no numerical adjustment to confirmed-case reporting. No clinical guidance or product/regimen information is used.
10. **`reasoning/2026-11-03_future-underreporting.md`** and **`prior_forecasts/future_underreporting/2026-11-03.csv`** were read as the mounted prior. Their delay coefficients are prior judgments; historical evidence used now was independently checked in the current files. Files merely cited by that reasoning but not mounted/read are not new evidence for this run.

The July national reconciliation totals agree with the reference series, as checked below. No national-count disagreement arises from the contemporary qualitative findings used. The metadata extraction discrepancy is resolved in favor of the reference; contact and vaccination programme statistics are not national confirmed-event counts.

## Latest increments and right truncation: hand calculations

Notifications mix occurrence cohorts. The absent 2 November row makes the 3 November increment a two-day total; the absent 8 November endpoint leaves the reporting week unfinished in this extract. Neither absence means zero events.

| Notification date/window | Cases | Deaths |
|---|---:|---:|
| 2–3 November combined | 10,668−10,532 = 136 | 5,198−5,126 = 72 |
| 4 November | 10,741−10,668 = 73 | 5,230−5,198 = 32 |
| 5 November | 10,803−10,741 = 62 | 5,267−5,230 = 37 |
| 6 November | 10,878−10,803 = 75 | 5,302−5,267 = 35 |
| 7 November | 10,920−10,878 = 42 | 5,323−5,302 = 21 |

The six-day totals are **136+73+62+75+42 = 388 cases**, also **10,920−10,532 = 388**, and **72+32+37+35+21 = 197 deaths**, also **5,323−5,126 = 197**. Comparable prior Monday–Saturday totals were **10,467−10,060 = 407** and **5,103−4,887 = 216**. Thus both current totals are lower by **19**. Neither the two-day total nor lower flow establishes a backlog dump, improved speed or a change in occurrence incidence.

Recent complete notification weeks provide context:

| Week ending | Cases | Deaths |
|---|---:|---:|
| 18 October | 9,552−9,066 = 486 | 4,602−4,381 = 221 |
| 25 October | 10,060−9,552 = 508 | 4,887−4,602 = 285 |
| 1 November | 10,532−10,060 = 472 | 5,126−4,887 = 239 |

Historical check for the week ending 26 July: **3,262−2,423 = 839** and **1,437−967 = 470**. The identified retrospective shares of those notifications were **272/839 ≈ 0.324** and **174/470 ≈ 0.370**. Hand multiplication checks: **839×0.324 = 271.836**, **470×0.370 = 173.900**. These are not the missing fractions of a current occurrence cohort. They establish that reconciliation can be substantial and historically had a larger share among deaths.

The missing Sunday notification endpoint is separate from the right truncation of recent occurrences awaiting confirmation/reporting. No automatic one-seventh missingness penalty is imposed. A report covering Saturday but published Sunday also illustrates publication lag, which does not measure onset-to-report lag. The target remains reporting by Sunday, even though the Sunday surveillance endpoint is unobserved.

Permitted evidence does not quantify the current cohort's on-time fraction, individual onset/death-to-report gap, current national backlog magnitude or age, current turnaround, or the effect of testing scale-up. The local recovery signal does not establish nationwide catch-up or backlog clearance. No current-week incomplete-epi-week flag was identified in the reviewed excerpts. Faster confirmation of recent events and release of older backlog remain indistinguishable in these aggregates.

## What happened after the previous forecast

The 3 November forecast targeted the occurrence week **26 October–1 November**, with anchor **31 October: 10,467 cases / 5,103 deaths**. Those values and the 25 October baseline **10,060/4,887** are unchanged. The previously absent 30 October death cell is now **5,058**: **5,058−5,026 = 32**, then **5,103−5,058 = 45**, summing to the previously observed two-day increase **77**. This fills a missing notification endpoint without changing the weekly total.

The newly available 1 November endpoint adds **10,532−10,467 = 65 cases** and **5,126−5,103 = 23 deaths**. The previous six-day totals therefore become **407+65 = 472** and **216+23 = 239**. These are newly visible Sunday notifications, not measured late reports from that occurrence cohort.

The prior cohort's +1 week ends 8 November. Its first six days contain **388/197** notifications; Sunday is unavailable. The prior predicted median +1 fractions **0.245 cases / 0.230 deaths**, with **0.325/0.440** still missing afterward. Neither the occurrence identity of the new notifications nor the eventual cohort denominators is available, so realized backfill and interval coverage cannot be scored. A full prior numerical vintage is not mounted; comparison is limited to values preserved in prior reasoning and forecasts.

The latest local pending-workload and security signals justify a small precautionary shift toward later arrival, rather than an empirical recalibration. I retain the prior distribution of total week-close missingness because there is no identified national change in that quantity. At every scenario rank I move **0.010 of the case cohort and 0.015 of the death cohort from week +1 to the after-four-week tail**. The exact shifts are elicited judgments, not locally measured rates multiplied by unknown national weights. The larger death shift reflects the explicit death-alert weakness and the greater uncertainty of retrospective attribution, conditional on eventual reporting. Retaining the already broad widths avoids pretending the new aggregate evidence increases precision. This update changes timing, leaves the headline missingness unchanged, and does not validate the prior.

## Joint scenarios and derivation of every CSV value

Let L1–L4 be the fractions of the entire eventual cohort first reported in the following four weeks and T the fraction reported later. Define **U=L1+L2+L3+L4+T**, with on-time fraction **1−U**. Define **S1=L2+L3+L4+T**, **S2=L3+L4+T**, **S3=L4+T**, **S4=T**. U maps to `unreported_this_week`; Lk to `late_report_fraction`; Sk to `still_unreported_fraction`.

For each metric use a uniform scenario rank **p in [0,1]** and **z=(p−0.50)/0.05**, spanning −10 to +10. Every primitive is **m+a z for z≤0**, and **m+b z for z≥0**:

| Metric | Primitive | m | a | b |
|---|---|---:|---:|---:|
| Cases | L1 | 0.235 | 0.010 | 0.004 |
| Cases | L2 | 0.140 | 0.006 | 0.005 |
| Cases | L3 | 0.075 | 0.005 | 0.006 |
| Cases | L4 | 0.040 | 0.004 | 0.006 |
| Cases | T | 0.080 | 0.005 | 0.009 |
| Deaths | L1 | 0.215 | 0.010 | 0.003 |
| Deaths | L2 | 0.175 | 0.006 | 0.004 |
| Deaths | L3 | 0.115 | 0.005 | 0.006 |
| Deaths | L4 | 0.065 | 0.004 | 0.006 |
| Deaths | T | 0.100 | 0.005 | 0.011 |

The exact primitive medians reflect the stated changes to the mounted prior: cases **0.245−0.010=0.235**, **0.070+0.010=0.080**; deaths **0.230−0.015=0.215**, **0.085+0.015=0.100**. The other medians and all slopes retain the prior framework after reassessment. Substantial missingness rests on ordinary occurrence-week truncation plus historical reconciliation; the large one-to-two-week component rests on general surveillance experience and continued notifications, not a measured current lag. Later components accommodate persistent local gaps and attribution. The broad slopes express weak identification, with larger upper-tail slopes allowing prolonged delay. Their exact magnitudes are judgments, not fitted estimates.

All primitives within a metric share p: **perfect positive rank dependence**. Increasing severity raises every late component and especially the later tail. This provides coherent paths but omits independent shifts among weeks at fixed U, a material limitation. Case and death ranks can be independent; no cross-metric dependence is estimated or required for the separate marginal outputs.

Adding medians and slopes by hand gives the derived coefficients:

| Metric | Quantity | m | a | b |
|---|---|---:|---:|---:|
| Cases | U | 0.570 | 0.030 | 0.030 |
| Cases | S1 | 0.335 | 0.020 | 0.026 |
| Cases | S2 | 0.195 | 0.014 | 0.021 |
| Cases | S3 | 0.120 | 0.009 | 0.015 |
| Cases | S4 | 0.080 | 0.005 | 0.009 |
| Deaths | U | 0.670 | 0.030 | 0.030 |
| Deaths | S1 | 0.455 | 0.020 | 0.027 |
| Deaths | S2 | 0.280 | 0.014 | 0.023 |
| Deaths | S3 | 0.165 | 0.009 | 0.017 |
| Deaths | S4 | 0.100 | 0.005 | 0.011 |

For example, case U is **0.235+0.140+0.075+0.040+0.080=0.570**, with lower slope **0.010+0.006+0.005+0.004+0.005=0.030** and upper slope **0.004+0.005+0.006+0.006+0.009=0.030**. Death S2 is **0.115+0.065+0.100=0.280**, with slopes **0.005+0.004+0.005=0.014** and **0.006+0.006+0.011=0.023**. All other derived rows are the corresponding suffix sums.

In the requested column order, the percentiles are **5,10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,85,90,95**. Thus their z values are **−9,−8,−7,−6,−5,−4,−3,−2,−1,0,1,2,3,4,5,6,7,8,9**. For each coefficient row the nineteen fractions are exactly:

**m−9a, m−8a, m−7a, m−6a, m−5a, m−4a, m−3a, m−2a, m−a, m, m+b, m+2b, m+3b, m+4b, m+5b, m+6b, m+7b, m+8b, m+9b.**

Equivalently, **loX=m−(X/10)a** and **hiX=m+(X/10)b**. This formula and the two tables trace every CSV fraction. All grid values are exact multiples of 0.001. Hand examples: case L1 lo90 **0.235−9×0.010=0.145**; case S2 hi50 **0.195+5×0.021=0.300**; death S1 hi90 **0.455+9×0.027=0.698**; death T lo10 **0.100−0.005=0.095**. The U limits are **0.570±0.270=0.300,0.840** and **0.670±0.270=0.400,0.940**.

## Conservation and manual self-check

| Metric / percentile | U | L1 | L2 | L3 | L4 | T |
|---|---:|---:|---:|---:|---:|---:|
| Cases / 5 | 0.300 | 0.145 | 0.086 | 0.030 | 0.004 | 0.035 |
| Cases / 50 | 0.570 | 0.235 | 0.140 | 0.075 | 0.040 | 0.080 |
| Cases / 95 | 0.840 | 0.271 | 0.185 | 0.129 | 0.094 | 0.161 |
| Deaths / 5 | 0.400 | 0.125 | 0.121 | 0.070 | 0.029 | 0.055 |
| Deaths / 50 | 0.670 | 0.215 | 0.175 | 0.115 | 0.065 | 0.100 |
| Deaths / 95 | 0.940 | 0.242 | 0.211 | 0.169 | 0.119 | 0.199 |

Median remaining fractions follow by subtraction: cases **0.570−0.235=0.335; 0.335−0.140=0.195; 0.195−0.075=0.120; 0.120−0.040=0.080**. Deaths **0.670−0.215=0.455; 0.455−0.175=0.280; 0.280−0.115=0.165; 0.165−0.065=0.100**. Thus the requested conservation identities hold on every path. Quantiles usually do not add, but this particular increasing shared-rank construction makes matching quantiles additive exactly, including medians.

At full-support z=−10,+10, case U spans **0.270–0.870**, death U **0.370–0.970**. The smallest primitive is case L4, **0.040−10×0.004=0.000**; all others are nonnegative. Their sum is below one, so all fractions and on-time complements lie in [0,1]. Positive slopes ensure ascending quantiles. S values are suffix sums of nonnegative primitives, proving **U≥S1≥S2≥S3≥S4** at every scenario and quantile. For illustration, the case 5th-percentile chain is **0.300≥0.155≥0.069≥0.039≥0.035**, and the death 95th-percentile chain is **0.940≥0.698≥0.487≥0.318≥0.199**.

At the median, **(0.235+0.140)/0.570=0.375/0.570≈65.8%** of initially missing cases arrive within two further weeks; for deaths **(0.215+0.175)/0.670=0.390/0.670≈58.2%**. By four weeks the corresponding shares are **0.490/0.570≈86.0%** and **0.570/0.670≈85.1%**. These percentages use the initially missing pool; the CSV always uses the full eventual cohort.

## Implied late counts, conditional context only

The eventual 2–8 November cohort sizes cannot be identified from these data. For a transparent scale illustration only, suppose they equal the most recent complete notification week's **472 cases and 239 deaths**. That proxy requires unverified approximate stability of occurrence and reporting. It is not a cohort-size estimate, a missing-Sunday estimate or a four-week count forecast, and does not determine the fractions.

| Median component | If eventual cases = 472 | If eventual deaths = 239 |
|---|---:|---:|
| Missing at week close | 472×0.570 = 269.040 | 239×0.670 = 160.130 |
| Late +1 | 472×0.235 = 110.920 | 239×0.215 = 51.385 |
| Late +2 | 472×0.140 = 66.080 | 239×0.175 = 41.825 |
| Late +3 | 472×0.075 = 35.400 | 239×0.115 = 27.485 |
| Late +4 | 472×0.040 = 18.880 | 239×0.065 = 15.535 |
| After +4 | 472×0.080 = 37.760 | 239×0.100 = 23.900 |

Hand multiplication examples: **472×0.235=472×(0.200+0.035)=94.400+16.520=110.920**; **239×0.215=239×(0.200+0.015)=47.800+3.585=51.385**. Conservation checks: **110.920+66.080+35.400+18.880+37.760=269.040**; **51.385+41.825+27.485+15.535+23.900=160.130**. Alternative eventual cohort sizes simply rescale these contextual counts.

## Deliverables and limits

Output is `forecasts/future_underreporting/2026-11-10.csv`, with this reasoning in `reasoning/2026-11-10_future-underreporting.md`. No same-date file existed, so no version suffix was required. The exact requested header has eight label columns and nineteen fraction columns. The manually reviewed layout has 18 rows: nine per metric, consisting of one horizon-0 U, four L and four S rows; all fractions have three decimals. The date mapping, quantile sequences, bounds, monotonicity and conservation were checked manually without numerical code.

Main uncertainties are the missing Sunday endpoint, lack of occurrence/report linkage, unknown national weight and duration of local disruptions, possible changes in reporting throughput, historical-to-current transfer of reconciliation evidence, and restrictive rank dependence. The small timing update is a judgment under these uncertainties; the intervals are not empirically calibrated coverage claims. This deliverable estimates reporting delay/backfill among eventual confirmed reports for the latest occurrence week and excludes never-reported cases and deaths.
