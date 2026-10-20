DRC reporting-delay / backfill nowcast — 20 October 2026

For the occurrence week of 12–18 October, the estimated fraction not reported by Sunday 18 October is 0.240 for cases (central 90% interval 0.096–0.564) and 0.300 for deaths (0.111–0.705). These are subjective uncertainty distributions over population reporting fractions, conditional on eventual reporting as confirmed. They exclude never-reported events. Aggregate report-date counts cannot identify the occurrence-to-report delay distribution; the numerical estimates remain substantially prior-driven, and their intervals are not empirically calibrated confidence intervals.

The runtime contract and the files `run-context.json` and `bundle-metadata.json` specify forecast_date 2026-10-20 and the shared information cutoff 2026-10-20T00:35:36Z. The latest Sunday on or before the forecast date is 2026-10-18. The case cohort consists of symptom onsets during 12–18 October that will eventually be reported as confirmed; the separate death cohort consists of deaths occurring during those dates that will eventually be reported as confirmed deaths. Their eventual sizes are unknown.

The last dated row with either cumulative confirmed metric is 2026-10-18, which is therefore anchor_date. Both metrics are present: the case anchor is 9,552 and the death anchor 4,602. These are cumulative surveillance totals, not occurrence-cohort denominators. The horizon week endings, also the horizon dates, are 18 October for 0, 25 October for +1, 1 November for +2, 8 November for +3, and 15 November for +4. All output rows have country DRC. No other country's counts enter the estimate.

Evidence and provenance

Files discovered, read, and used in this run:

- `data/processed/DRC_numerical_data_daily.csv`: the full reference series, including the newest 18 October totals. Every current-outbreak count and report increment below comes from this file, except explicitly identified alternative source values.
- `data/processed/DRC_numerical_data_daily_metadata.json`: endpoint provenance, fallback records, and source conflicts. The GitHub component ends on 16 October; fallback records extend the combined series to 18 October. Its top-level checked_at is still 17 July despite October records, so that timestamp cannot establish original publication times.
- `data/processed/outdated_INSP_reports.csv`: supersession records, most recently the replacement of an October 1 report on October 4 at 14:35:43.819021 UTC. This gives no numerical revision amounts.
- `reasoning/2026-10-13_future-underreporting.md`: the newest mounted prior reasoning, used as a prior and as a limited record of previously observed endpoints.
- `prior_forecasts/future_underreporting/2026-10-13.csv`: the mounted previous forecast, used for the comparison below.
- `run-context.json` and `bundle-metadata.json`: frozen availability, issue time, and offline counts-only setting.

Directory discovery found aggregate processed files, but no mounted narrative epidemiological reports, occurrence/report linkage, reporting triangle, or full historical data vintages. Source URLs and raw-file references in metadata were not retrieved. Only population surveillance information was used. The frozen bundle establishes availability at the permitted cutoff; original publication timestamps for individual rows are not fully documented. No later information or internet material was used. No existing output for October 20 was found, so the new files use the unsuffixed names.

All arithmetic in this document and every numeric CSV entry were worked out by hand. Tools were used only for discovery, reading, and writing literal text; no script, calculator, or computational forecast validator was run.

New reporting evidence and manual arithmetic

The reference has confirmed totals on every day of 12–18 October. Subtracting successive totals gives:

| Report date | Case additions | Death additions |
| --- | ---: | ---: |
| October 12 | 9,144 − 9,066 = 78 | 4,410 − 4,381 = 29 |
| October 13 | 9,212 − 9,144 = 68 | 4,441 − 4,410 = 31 |
| October 14 | 9,277 − 9,212 = 65 | 4,478 − 4,441 = 37 |
| October 15 | 9,348 − 9,277 = 71 | 4,510 − 4,478 = 32 |
| October 16 | 9,415 − 9,348 = 67 | 4,536 − 4,510 = 26 |
| October 17 | 9,455 − 9,415 = 40 | 4,561 − 4,536 = 25 |
| October 18 | 9,552 − 9,455 = 97 | 4,602 − 4,561 = 41 |

Weekly sums: cases 78 + 68 + 65 + 71 + 67 + 40 + 97 = 486; deaths 29 + 31 + 37 + 32 + 26 + 25 + 41 = 221. Endpoint subtraction agrees: 9,552 − 9,066 = 486 and 4,602 − 4,381 = 221.

Recent Sunday-to-Sunday reporting increments are:

| Week ending | Cases | Deaths |
| --- | ---: | ---: |
| September 20 | 7,733 − 7,258 = 475 | 3,732 − 3,510 = 222 |
| September 27 | 8,116 − 7,733 = 383 | 3,924 − 3,732 = 192 |
| October 4 | 8,603 − 8,116 = 487 | 4,148 − 3,924 = 224 |
| October 11 | 9,066 − 8,603 = 463 | 4,381 − 4,148 = 233 |
| October 18 | 9,552 − 9,066 = 486 | 4,602 − 4,381 = 221 |

The latest case increment exceeds the previous one by 486 − 463 = 23, or 23/463 approximately 5.0%. Death additions fall by 233 − 221 = 12, or 12/233 approximately 5.2%. The largest latest-week day represents 97/486 approximately 20.0% of case additions and 41/221 approximately 18.6% of death additions. These modest week-to-week changes and daily variation do not establish either a new large backlog release or shorter delays. Report increments mix current and older occurrence cohorts and changing occurrence incidence.

For comparison, the historical July 22 concentration was 2,905 − 2,536 = 369 cases and 1,269 − 1,033 = 236 deaths. The week ending July 26 added 3,262 − 2,423 = 839 cases and 1,437 − 967 = 470 deaths. Thus the large day contributed 369/839 approximately 44.0% and 236/470 approximately 50.2% of that reporting week's additions. This is evidence that reports can be concentrated in time; it does not identify a backlog's age, establish that all those reports were late, or measure an October reporting-delay parameter.

October 7 and 8 still have blank confirmed fields. The next available difference, 8,914 − 8,728 = 186 cases and 4,315 − 4,205 = 110 deaths on October 9, covers three days. Its averages are 186/3 = 62 and 110/3 approximately 36.7 per day. It cannot be treated as a one-day backlog dump. There is no corresponding internal missing-date gap in the current target week.

Source disagreement and revisions

The newest relevant conflict in metadata is October 11: an alternative parser case total of 9,065 versus the retained reference total 9,066. I use 9,066 in every difference; this one-case source discrepancy is not evidence of a one-case occurrence-cohort backfill. Metadata also contains October 7 and 8 fallback case/death values of 4/2 while the reference leaves those fields blank, and conflicts on October 1, 4, 5, and 6 with parser values 4/2 versus the larger retained cumulative totals. Those alternatives are not substituted into the reference or interpreted as reporting counts. Older documented alternatives include August 8 totals 4,209/1,916 versus reference 4,294/1,960, and August 25 deaths 2,755 versus reference 2,744. These are source disagreements, not a historical revision triangle.

The supersession registry contains no paired before/after counts. The prior reasoning's cited recent endpoints through October 10 agree with the current reference, including 8,603/4,148 on October 4 and 8,978/4,336 on October 10. This limited comparison reveals no numerical change in those cited totals; it is not a complete revision audit. The newly available later dates extend the series rather than demonstrate retrospective revisions to occurrence weeks.

Comparison with the mounted previous forecast

The October 13 issue targeted the occurrence week October 5–11 and was anchored on October 10 at 8,978 cases and 4,336 deaths. It estimated U medians 0.240 for cases and 0.300 for deaths, week +1 incremental fractions 0.110 and 0.120, and week +1 residual fractions 0.130 and 0.180. Its +1 week ended October 18 and is now fully represented by report-date totals.

The previously absent closing Sunday adds 9,066 − 8,978 = 88 cases and 4,381 − 4,336 = 45 deaths. The prior six-day publication totals therefore become 375 + 88 = 463 cases and 188 + 45 = 233 deaths for the full week. Those 88 and 45 have report dates inside the prior target week; their new visibility in this bundle does not make them late reports for that occurrence cohort.

The following full reporting week adds the 486 cases and 221 deaths calculated above. Since the prior anchor, the observed increases are 9,552 − 8,978 = 574 = 88 + 486 cases and 4,602 − 4,336 = 266 = 45 + 221 deaths. Neither increase can be allocated among the October 5–11 occurrence cohort, the new cohort, and older events. Consequently the earlier cohort's realized U, L1, and S1 remain unobservable: there is no valid numerical forecast-error or coverage score. Equating 486/221 to its backfill would conflate cohorts.

The new evidence changes the anchor, target week, horizon dates, complete-week arithmetic, and assessment of endpoint coverage. I retain the prior numerical uncertainty distribution after this reassessment. The latest complete reporting week supplies no identifiable change in occurrence-to-report delays and no measured major catch-up episode. This persistence is a judgment under weak identification, not a claim that the earlier forecast was validated. It would be unjustified to reduce U by a missing-day fraction merely because the closing Sunday is now present, or to narrow uncertainty solely because more aggregate reports arrived.

Truncation, delay shape, and judgments

The anchor now equals the target week's Sunday, so there is no missing closing date in the reference. This resolves endpoint coverage of report-date totals, but occurrence-week reports can still arrive later. No explicit incomplete-epidemiological-week flag or occurrence-date completeness measure is provided. The magnitude of right-truncation for this occurrence cohort is therefore assumed in the scenarios, not measured from the presence of Sunday's total.

Permitted evidence supplies no onset-to-report gap, death-to-report gap, current quantified backlog, aggregate turnaround estimate, testing-volume or scale-up trend, or measured geographical/insecurity effect on reporting delay. Suspected-event or isolation totals are not treated as the confirmed cohort's backlog. Testing scale-up could both speed reporting and uncover older events, but its contribution cannot be assessed here. Within-week timing of occurrences is also unknown. I therefore do not label the modeled early catch-up as observed laboratory catch-up or the modeled tail as an observed insecure-zone effect.

The central scenario assumes 76% of eventual cases and 70% of eventual deaths are reported within their occurrence week. Exact shares and week-by-week allocations are retained weak-prior judgments. Most missing reports are assigned to +1 and +2, while a smaller tail persists beyond +4. The higher death deficit and later allocation allow the general epidemiological possibility of retrospective attribution taking longer; this difference is not measured for this outbreak. Historical report concentration and absent occurrence linkage support wide uncertainty, but do not determine its numeric width. Low scenarios permit relatively prompt reporting; high scenarios permit a much larger and more persistent deficit. No biological or clinical implementation details inform these judgments.

Joint scenarios and derivation of every CSV fraction

Write L1–L4 for incremental fractions of the eventual cohort reported in weeks +1 through +4, R for the fraction arriving after week +4, U for unreported_this_week, and Sk for still_unreported_fraction at +k. Define, on every scenario:

`U = L1 + L2 + L3 + L4 + R`, with same-week share `1 − U`.

`S1 = L2 + L3 + L4 + R`; `S2 = L3 + L4 + R`; `S3 = L4 + R`; `S4 = R`.

R includes only eventual reports, at an unspecified time after four weeks. It does not include never-reported events. The following knots specify the complete model:

| Metric / scenario rank p | Same-week | L1 | L2 | L3 | L4 | R | U |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| cases / 0 | 0.920 | 0.050 | 0.010 | 0.010 | 0.005 | 0.005 | 0.080 |
| cases / 0.5 | 0.760 | 0.110 | 0.060 | 0.030 | 0.015 | 0.025 | 0.240 |
| cases / 1 | 0.400 | 0.170 | 0.130 | 0.100 | 0.075 | 0.125 | 0.600 |
| deaths / 0 | 0.910 | 0.050 | 0.030 | 0.005 | 0.005 | 0.000 | 0.090 |
| deaths / 0.5 | 0.700 | 0.120 | 0.080 | 0.045 | 0.025 | 0.030 | 0.300 |
| deaths / 1 | 0.250 | 0.180 | 0.160 | 0.135 | 0.115 | 0.160 | 0.750 |

Let p be uniform on [0,1], with componentwise linear interpolation between successive knots. For any delayed component x, x(p) = x(0) + 2p[x(0.5) − x(0)] for p at or below 0.5; x(p) = x(0.5) + (2p − 1)[x(1) − x(0.5)] above 0.5. These are uncertainty ranks over population reporting distributions, not individual-event delay ranks.

Use the same p for all components and both metrics. This imposes perfect positive rank dependence among delayed fractions. A worse same-week deficit is accompanied by larger absolute late fractions and a relatively heavier long tail. For example, case L1/U is 0.050/0.080 = 0.625 at p=0, 0.110/0.240 approximately 0.458 at p=0.5, and 0.170/0.600 approximately 0.283 at p=1. This restrictive dependence omits timing reallocations at fixed U; it is a modeling assumption, not an inferred correlation. Cross-metric dependence has no effect on the requested marginal intervals.

For a hand calculation of each quantile, let m be the median, d− = [m − x(0)]/10, and d+ = [x(1) − m]/10. These are the changes for each five-percentile step. Summing the delayed components gives this table for all eighteen rows:

| Metric | Quantity | Horizon | m | d− | d+ |
| --- | --- | --- | ---: | ---: | ---: |
| cases | unreported_this_week | 0 | 0.240 | 0.016 | 0.036 |
| cases | late_report_fraction | +1 | 0.110 | 0.006 | 0.006 |
| cases | late_report_fraction | +2 | 0.060 | 0.005 | 0.007 |
| cases | late_report_fraction | +3 | 0.030 | 0.002 | 0.007 |
| cases | late_report_fraction | +4 | 0.015 | 0.001 | 0.006 |
| cases | still_unreported_fraction | +1 | 0.130 | 0.010 | 0.030 |
| cases | still_unreported_fraction | +2 | 0.070 | 0.005 | 0.023 |
| cases | still_unreported_fraction | +3 | 0.040 | 0.003 | 0.016 |
| cases | still_unreported_fraction | +4 | 0.025 | 0.002 | 0.010 |
| deaths | unreported_this_week | 0 | 0.300 | 0.021 | 0.045 |
| deaths | late_report_fraction | +1 | 0.120 | 0.007 | 0.006 |
| deaths | late_report_fraction | +2 | 0.080 | 0.005 | 0.008 |
| deaths | late_report_fraction | +3 | 0.045 | 0.004 | 0.009 |
| deaths | late_report_fraction | +4 | 0.025 | 0.002 | 0.009 |
| deaths | still_unreported_fraction | +1 | 0.180 | 0.014 | 0.039 |
| deaths | still_unreported_fraction | +2 | 0.100 | 0.009 | 0.031 |
| deaths | still_unreported_fraction | +3 | 0.055 | 0.005 | 0.022 |
| deaths | still_unreported_fraction | +4 | 0.030 | 0.003 | 0.013 |

For X = 10,20,...,90, loX = m − (X/10)d− and hiX = m + (X/10)d+. Thus CSV columns lo90 through lo10 are m−9d−, m−8d−, ..., m−d−; median is m; hi10 through hi90 are m+d+, ..., m+9d+. This maps exactly to the 5th, 10th, ..., 95th percentiles. All values are exact thousandths in this construction; three-place formatting introduces no rounding imbalance.

Examples of the hand derivation: case L3 has d− = (0.030−0.010)/10 = 0.002 and d+ = (0.100−0.030)/10 = 0.007. Death R has d− = (0.030−0)/10 = 0.003 and d+ = (0.160−0.030)/10 = 0.013. Case U steps are 0.006+0.005+0.002+0.001+0.002 = 0.016 and 0.006+0.007+0.007+0.006+0.010 = 0.036. Death U steps are 0.007+0.005+0.004+0.002+0.003 = 0.021 and 0.006+0.008+0.009+0.009+0.013 = 0.045. Removing successive L steps gives the S steps; for example death S2 has d− = 0.021−0.007−0.005 = 0.009 and d+ = 0.045−0.006−0.008 = 0.031.

Case U lo90 = 0.240−9×0.016 = 0.096 and hi90 = 0.240+9×0.036 = 0.564. Death U lo90 = 0.300−9×0.021 = 0.111 and hi90 = 0.300+9×0.045 = 0.705. Case L2 lo50/hi50 are 0.060−5×0.005 = 0.035 and 0.060+5×0.007 = 0.095. Death S3 lo30/hi30 are 0.055−3×0.005 = 0.040 and 0.055+3×0.022 = 0.121. The formula and eighteen-row step table trace every CSV fraction to the joint scenario model.

Median accounting and speed of backfill

Cases: U = 0.110+0.060+0.030+0.015+0.025 = 0.240; S1 = 0.240−0.110 = 0.130; S2 = 0.130−0.060 = 0.070; S3 = 0.070−0.030 = 0.040; S4 = 0.040−0.015 = 0.025.

Deaths: U = 0.120+0.080+0.045+0.025+0.030 = 0.300; S1 = 0.300−0.120 = 0.180; S2 = 0.180−0.080 = 0.100; S3 = 0.100−0.045 = 0.055; S4 = 0.055−0.025 = 0.030.

At the central scenario, (0.110+0.060)/0.240 = 0.170/0.240 approximately 70.8% of initially missing case reports arrive within two weeks. By four weeks that is 0.215/0.240 approximately 89.6%. For deaths the corresponding shares are 0.200/0.300 approximately 66.7% and 0.270/0.300 = 90.0%. These ratios describe the central path, not separately calculated quantiles of ratios. The whole-cohort residual beyond four weeks is 0.025 for cases (90% interval 0.007–0.115) and 0.030 for deaths (0.003–0.147).

Implied counts for context

Let Nc and Nd be the unknown eventual reported sizes of the case and death occurrence cohorts. Central late counts are 0.110Nc, 0.060Nc, 0.030Nc, 0.015Nc in weeks +1 through +4, followed by 0.025Nc after +4. For deaths they are 0.120Nd, 0.080Nd, 0.045Nd, 0.025Nd, followed by 0.030Nd. Initially missing counts are 0.240Nc and 0.300Nd. The reference does not identify Nc or Nd, so absolute cohort-specific counts cannot be estimated from these data without an additional incidence model.

To express the implications in counts without inventing outbreak cohort sizes, normalize to 1,000 eventual reports of each metric:

| Per 1,000 eventual reports | Same-week | Initially missing | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| cases | 760 | 240 | 110 | 60 | 30 | 15 | 25 |
| deaths | 700 | 300 | 120 | 80 | 45 | 25 | 30 |

These are hand multiplications by 1,000, for example 1,000×0.110 = 110 and 1,000×0.025 = 25. Initially missing count intervals on that scale are 96–564 and 111–705. Multiplying by cumulative anchors would use the wrong denominator. Dividing 486 or 221 by same-week completeness would also mix occurrence cohorts; these reporting-week additions are not counts of current-cohort reports alone. The normalized example is not a forecast of absolute outbreak counts.

Manual self-check and limitations

The CSV has the exact requested header: eight labeling columns and nineteen quantile columns, hence 27 columns. It contains 18 data rows: one U, four L, and four S for each metric. All dates, horizons, country and metric labels match the frame above, and every fraction has three decimal places.

At the low and high scenario knots, case delayed sums are 0.050+0.010+0.010+0.005+0.005 = 0.080 and 0.170+0.130+0.100+0.075+0.125 = 0.600. Death sums are 0.050+0.030+0.005+0.005+0 = 0.090 and 0.180+0.160+0.135+0.115+0.160 = 0.750. Adding each same-week share gives one. Linear interpolation preserves the identities on every scenario path.

At the 5th percentile, case delayed fractions sum to 0.056+0.015+0.012+0.006+0.007 = 0.096; deaths sum to 0.057+0.035+0.009+0.007+0.003 = 0.111. At the 95th percentile the sums are 0.164+0.123+0.093+0.069+0.115 = 0.564 and 0.174+0.152+0.126+0.106+0.147 = 0.705. The 95th-percentile residual sequences are 0.400, 0.277, 0.184, 0.115 for cases and 0.531, 0.379, 0.253, 0.147 for deaths.

All delayed endpoints are nonnegative, and U never exceeds 0.750, so all fractions are in [0,1]. Positive d− and d+ establish lo90 ≤ lo80 ≤ ... ≤ lo10 ≤ median ≤ hi10 ≤ ... ≤ hi90. For every p, U−S1=L1, S1−S2=L2, S2−S3=L3 and S3−S4=L4 are nonnegative, proving the required residual ordering at every quantile. Because every delayed component increases with the common p, each marginal quantile selects the same joint scenario. Quantiles therefore add exactly in this particular model, including medians; this is not a general property of quantiles. Literal rows were manually checked against the step table and horizon dates.

Main uncertainties remain the absent occurrence/report linkage and cohort denominators, unmeasured delay drivers, incomplete publication provenance and historical revisions, and the restrictive dependence structure. Complete reporting-date coverage through Sunday does not resolve occurrence-week right-truncation. This deliverable is a reporting-delay/backfill nowcast among eventually reported confirmed cases and deaths of the most recent occurrence week, not a four-week count forecast. Never-reported cases and deaths belong to the separate underreporting task and are excluded throughout.

Outputs: `forecasts/future_underreporting/2026-10-20.csv` and `reasoning/2026-10-20_future-underreporting.md`.
