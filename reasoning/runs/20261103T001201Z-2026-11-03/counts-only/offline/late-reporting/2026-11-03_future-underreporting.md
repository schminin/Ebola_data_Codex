DRC reporting-delay / backfill nowcast issued November 3, 2026

The estimated fraction of the October 26–November 1 occurrence cohort still unreported on November 1 is 0.240 for cases (central 90% interval 0.096–0.564) and 0.300 for deaths (0.111–0.705). These are subjective, substantially prior-driven estimates of population fractions among eventual confirmed reports. The available cumulative reporting series cannot identify the occurrence-to-report distribution. The intervals express scenario uncertainty and are not empirically calibrated confidence intervals.

Frame, cutoff, and sources

The pipeline runtime contract and the files `run-context.json` and `bundle-metadata.json` set forecast_date = 2026-11-03 and the shared information cutoff = 2026-11-03T00:50:55Z. Bundle available_at equals that cutoff. The latest Sunday on or before the forecast date is November 1, so current_week_ending = 2026-11-01. The case cohort has symptom onset during October 26–November 1 inclusive; the death cohort has date of death during those dates. Both denominators include only events that will eventually be reported as confirmed. Never-reported events are excluded throughout.

The latest reference row containing either confirmed metric is October 31, giving anchor_date = 2026-10-31. Both metrics are present: cumulative confirmed cases = 10,467 and cumulative confirmed deaths = 5,103. These anchors locate the information endpoint; they are not the occurrence-cohort denominators. Closing Sunday November 1 is absent from the extract. The horizon mapping is:

| Horizon | Reporting week ending / horizon_date |
| --- | --- |
| 0 | 2026-11-01 |
| +1 | 2026-11-08 |
| +2 | 2026-11-15 |
| +3 | 2026-11-22 |
| +4 | 2026-11-29 |

All rows concern DRC. The following repository files were actually read:

- `data/processed/DRC_numerical_data_daily.csv`: the full reference cumulative series through October 31; source of all observed outbreak counts and differences below, except explicitly identified metadata alternatives.
- `data/processed/DRC_numerical_data_daily_metadata.json`: endpoint provenance, relevant fallback entries, and source conflicts. Targeted reads supplied the latest entries without relying on truncated tool output.
- `data/processed/outdated_INSP_reports.csv`: the supersession registry, which has no paired numerical revision amounts.
- `reasoning/2026-10-27_future-underreporting.md`: newest mounted prior reasoning, used as a prior and as a limited record of earlier surveillance totals.
- `prior_forecasts/future_underreporting/2026-10-27.csv`: previous forecast for the October 19–25 occurrence cohort.
- `run-context.json` and `bundle-metadata.json`: the frozen counts-only, offline runtime and availability boundary.

Directory discovery found no mounted occurrence/report linkage, onset curve, reporting triangle, full historical numerical vintages, or narrative epidemiological summaries. No external sources or metadata URLs were retrieved. All material used is population surveillance information. All arithmetic, scenario construction, quantiles, and checks were done by hand; tools only listed, searched, read, and wrote literal files. No code or calculator computed forecast values or intermediate quantities.

Original row-level publication timestamps are not fully recorded. The metadata's top-level checked_at is July 17 despite later records and cannot establish individual October publication times. I treat the frozen bundle's available_at as the supplied information boundary, using no information from after that cutoff; original publication times cannot be independently verified. The metadata's component confirmed series ends October 29 at 10,351 cases and 5,026 deaths, while the combined reference extends through October 31 with fallback information. The October 31 fallback agrees with both anchors. No same-date output existed, so the unsuffixed output names are used.

Latest reporting evidence, calculated by hand

The newly available October 25 endpoint is 10,060 cases and 4,887 deaths. It closes the previous reporting week and provides the baseline for the latest six observed days:

| Report date | Case addition | Death addition |
| --- | ---: | ---: |
| October 26 | 10,141 − 10,060 = 81 | 4,928 − 4,887 = 41 |
| October 27 | 10,193 − 10,141 = 52 | 4,960 − 4,928 = 32 |
| October 28 | 10,274 − 10,193 = 81 | 4,992 − 4,960 = 32 |
| October 29 | 10,351 − 10,274 = 77 | 5,026 − 4,992 = 34 |
| October 30 | 10,414 − 10,351 = 63 | Missing cumulative field |
| October 31 | 10,467 − 10,414 = 53 | 5,103 − 5,026 = 77 over October 30–31 |

Cases: 81 + 52 + 81 + 77 + 63 + 53 = 407 = 10,467 − 10,060. Deaths: 41 + 32 + 32 + 34 + 77 = 216 = 5,103 − 4,887. The last death increment spans two days; its average is 77/2 = 38.5 per day, not an observed one-day dump. Neither the October 30 missing death value nor the absent November 1 endpoint is zero. The latest case additions range from 52 to 81; the largest observed day contributes 81/407 approximately 19.9% of the six-day additions. These additions show no isolated large case release; they cannot rule out a distributed release of older reports.

An equal-duration comparison avoids treating six days as a complete week. October 19–24 added 9,964 − 9,552 = 412 cases and 4,841 − 4,602 = 239 deaths. The latest six days are lower by 412 − 407 = 5 cases, or 5/412 approximately 1.2%, and 239 − 216 = 23 deaths, or 23/239 approximately 9.6%. These modest movements are consistent with multiple combinations of occurrence incidence and reporting delay. They do not measure a change in cohort completeness.

Recent complete reporting-week increments are:

| Week ending | Cases | Deaths |
| --- | ---: | ---: |
| October 4 | 8,603 − 8,116 = 487 | 4,148 − 3,924 = 224 |
| October 11 | 9,066 − 8,603 = 463 | 4,381 − 4,148 = 233 |
| October 18 | 9,552 − 9,066 = 486 | 4,602 − 4,381 = 221 |
| October 25 | 10,060 − 9,552 = 508 | 4,887 − 4,602 = 285 |

The newly completed October 25 week increases over October 18 by 508 − 486 = 22 cases and 285 − 221 = 64 deaths. Its previously unseen Sunday added 10,060 − 9,964 = 96 cases and 4,887 − 4,841 = 46 deaths, so 412 + 96 = 508 and 239 + 46 = 285. These are new report-date observations, not observed revisions to an occurrence week's eventual total. The death increase cannot be assigned specifically to retrospective attribution.

The reference series also shows historical concentration on July 22: 2,905 − 2,536 = 369 cases and 1,269 − 1,033 = 236 deaths. The July 26 reporting week added 3,262 − 2,423 = 839 cases and 1,437 − 967 = 470 deaths. One day's shares were thus 369/839 approximately 44.0% and 236/470 approximately 50.2%. This supports allowing irregular reporting, but provides neither a measured backlog size nor its age and does not identify November delays. It is a qualitative reason for broad scenarios, not a fitted delay parameter.

Disagreements and revision audit

The October 30 metadata fallback lists 5,372 deaths, but the reference series leaves that death field blank; October 31 has 5,103 in both reference and metadata. I do not substitute 5,372, infer a backlog dump from it, or interpret the resulting apparent decline as a measured revision. The cause of this discrepancy is undocumented in the permitted material. Reference-only arithmetic bridges October 29 to October 31 as shown above. Another relevant recorded conflict is October 11 cases: metadata parser value 9,065 versus retained reference 9,066; all weekly arithmetic uses 9,066.

The supersession registry's newest entry replaces an October 1 report on October 4 at 14:35:43.819021 UTC but supplies no numerical change. The prior reasoning's October 18 total, October 19–24 daily totals, and October 24 anchor agree with the current reference. No revision is visible in that limited comparison. There is no complete earlier numerical vintage with which to audit all prior-week revisions. The blank October 30 field and source conflicts must not be converted into an invented numerical revision history.

Comparison with the mounted prior and update decision

The October 27 forecast targeted October 19–25, with U medians 0.240 for cases and 0.300 for deaths; its +1 late medians were 0.110 and 0.120 and +1 residual medians were 0.130 and 0.180. Its first follow-up reporting week ends November 1, still missing from the current extract. We now observe that follow-up through October 31: 407 additional cases and 216 deaths since October 25. Relative to its October 24 anchor, additions are 10,467 − 9,964 = 503 cases and 5,103 − 4,841 = 262 deaths, also equal to 96 + 407 = 503 and 46 + 216 = 262.

None of those additions can be assigned to the prior occurrence cohort rather than the latest cohort or earlier cohorts. Actual prior-cohort fill-in, forecast error, and interval coverage are therefore unobservable. The new observations neither validate nor refute the earlier delay fractions. In particular, 407 and 216 are not observed late reports of the prior cohort.

After reassessing this evidence I retain the prior numerical distribution, with no narrowing. This is an explicit judgment of no identified delay-regime change, not an empirical conclusion that delays were unchanged. The latest comparable reporting increments are similar, the conspicuous death discrepancy is outside the reference series, and no occurrence linkage has been added. Changed elements are the cohort and horizon dates, anchors, completed October 25 reporting week, latest six-day comparison, and treatment of the October 30 discrepancy. A numerical update would require an additional unverified assumption tying these report-date changes to delays. The reasoning here is newly assessed against the current series; prior numbers remain only as the stated weakly identified prior.

Right-truncation and delay-shape judgments

The cohort is recent and its eventual reports are right-truncated at the issue time. Missing November 1 coverage further limits observation of the closing week, but does not establish how many events were actually unreported by that Sunday. I do not mechanically add one seventh to the missing fraction: the target is reporting by Sunday, not inclusion in a Saturday-ending extract. There is no explicit incomplete-epidemiological-week flag; the coverage gap follows directly from the last row.

The permitted evidence does not quantify onset-to-report or death-to-report gaps, current reporting backlog size or age, aggregate turnaround, testing-volume changes or scale-up, or delays associated with geography or insecurity. It cannot distinguish a fast one-to-two-week catch-up from a persistent three-to-four-plus-week backlog empirically. Scale-up could both accelerate reporting and surface old events, but its occurrence and effect are unmeasured here. Suspected and isolation totals are not treated as the eventual confirmed cohort's reporting backlog.

The central case assumption is 76% same-week reporting; for deaths it is 70%. General epidemiological judgment allows retrospective death attribution to produce a somewhat larger and slower deficit. This difference is not measured in this outbreak. Most central delayed mass is assigned to weeks +1 and +2, with a residual beyond +4. The endpoints allow both prompt reporting and substantial persistent delay. The exact central fractions, widths, tail allocations, and dependence are judgment calls inherited as a prior; missing linkage and historical reporting concentration justify uncertainty qualitatively, not their precise numerical choices.

Joint distribution and manual derivation of every CSV value

Write U for unreported_this_week, L1 through L4 for incremental late_report_fraction, R for arrivals after +4, and S1 through S4 for still_unreported_fraction. On each scenario, U = L1 + L2 + L3 + L4 + R, S1 = L2 + L3 + L4 + R, S2 = L3 + L4 + R, S3 = L4 + R, and S4 = R. Same-week reporting is 1 − U. R is eventual reporting after four weeks, not never-reporting.

Use the following population-fraction scenario knots:

| Metric | Uncertainty rank p | Same-week | L1 | L2 | L3 | L4 | R | U |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| cases | 0 | 0.920 | 0.050 | 0.010 | 0.010 | 0.005 | 0.005 | 0.080 |
| cases | 0.5 | 0.760 | 0.110 | 0.060 | 0.030 | 0.015 | 0.025 | 0.240 |
| cases | 1 | 0.400 | 0.170 | 0.130 | 0.100 | 0.075 | 0.125 | 0.600 |
| deaths | 0 | 0.910 | 0.050 | 0.030 | 0.005 | 0.005 | 0.000 | 0.090 |
| deaths | 0.5 | 0.700 | 0.120 | 0.080 | 0.045 | 0.025 | 0.030 | 0.300 |
| deaths | 1 | 0.250 | 0.180 | 0.160 | 0.135 | 0.115 | 0.160 | 0.750 |

Let p be uniform on [0,1] and linearly interpolate each component between adjacent knots. For p at or below 0.5, x(p) = x(0) + 2p[x(0.5) − x(0)]; above 0.5, x(p) = x(0.5) + (2p − 1)[x(1) − x(0.5)]. This is uncertainty over cohort-level delay distributions, not a person's delay percentile. Use the same p for every component and both metrics: perfect positive rank dependence between delayed fractions. Larger initial deficits accompany more absolute late mass and relatively more persistent delay. For example case L1/U is 0.050/0.080 = 0.625 at the low knot, 0.110/0.240 approximately 0.458 centrally, and 0.170/0.600 approximately 0.283 at the high knot. This assumption excludes redistribution of timing at fixed U; cross-metric dependence has no effect on the requested marginal quantiles.

For each row define m = x(0.5), a = [m − x(0)]/10, and b = [x(1) − m]/10. Each step represents five percentile points. The ordered nineteen quantile entries are m−9a, m−8a, m−7a, m−6a, m−5a, m−4a, m−3a, m−2a, m−a, m, m+b, m+2b, m+3b, m+4b, m+5b, m+6b, m+7b, m+8b, m+9b. Equivalently loX = m − (X/10)a and hiX = m + (X/10)b for X = 10,20,...,90. These are quantiles at 0.05,0.10,...,0.95, matching the requested central intervals.

The following manually derived table specifies every fraction in the CSV exactly to three decimal places:

| Metric | Quantity | Horizon | m | a | b |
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

For illustration, case L2 gives a = (0.060 − 0.010)/10 = 0.005 and b = (0.130 − 0.060)/10 = 0.007. Thus lo50 = 0.060 − 5×0.005 = 0.035 and hi50 = 0.060 + 5×0.007 = 0.095. Case U's lower step is 0.006 + 0.005 + 0.002 + 0.001 + 0.002 = 0.016; its upper step is 0.006 + 0.007 + 0.007 + 0.006 + 0.010 = 0.036. Death U's steps are 0.007 + 0.005 + 0.004 + 0.002 + 0.003 = 0.021 and 0.006 + 0.008 + 0.009 + 0.009 + 0.013 = 0.045. Removing successive L steps gives the S steps: for example death S2 has lower step 0.021 − 0.007 − 0.005 = 0.009 and upper step 0.045 − 0.006 − 0.008 = 0.031.

Headline intervals follow directly: case lo90 = 0.240 − 9×0.016 = 0.096 and hi90 = 0.240 + 9×0.036 = 0.564; death lo90 = 0.300 − 9×0.021 = 0.111 and hi90 = 0.300 + 9×0.045 = 0.705. The row table, quantile formula, and date mapping specify every numerical and label cell; no fitting or numerical computation is hidden.

Central fill-in, accounting, and implied count context

For cases, U = 0.110 + 0.060 + 0.030 + 0.015 + 0.025 = 0.240. Successive residuals are 0.240 − 0.110 = 0.130; 0.130 − 0.060 = 0.070; 0.070 − 0.030 = 0.040; and 0.040 − 0.015 = 0.025. For deaths, U = 0.120 + 0.080 + 0.045 + 0.025 + 0.030 = 0.300; residuals are 0.300 − 0.120 = 0.180; 0.180 − 0.080 = 0.100; 0.100 − 0.045 = 0.055; and 0.055 − 0.025 = 0.030.

On this central path, the proportion of initially missing reports arriving within two weeks is (0.110 + 0.060)/0.240 = 0.170/0.240 approximately 70.8% for cases and (0.120 + 0.080)/0.300 = 0.200/0.300 approximately 66.7% for deaths. Within four weeks these shares are (0.240 − 0.025)/0.240 = 0.215/0.240 approximately 89.6% and (0.300 − 0.030)/0.300 = 0.270/0.300 = 90.0%. These are central-path ratios, not separately derived marginal ratio quantiles. Whole-cohort fractions arriving after +4 are 0.025 for cases (90% interval 0.007–0.115) and 0.030 for deaths (0.003–0.147).

Let Nc and Nd be the unknown eventual reported case and death cohort sizes. Implied missing counts are 0.240Nc and 0.300Nd. Late case counts are 0.110Nc, 0.060Nc, 0.030Nc, and 0.015Nc in weeks +1 through +4, followed by 0.025Nc after +4. Late death counts are 0.120Nd, 0.080Nd, 0.045Nd, and 0.025Nd, followed by 0.030Nd. Absolute outbreak cohort counts are not identified here. A transparent normalized illustration is:

| Metric per hypothetical 1,000 eventual reports | Same-week | Missing at 0 | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| cases | 760 | 240 | 110 | 60 | 30 | 15 | 25 |
| deaths | 700 | 300 | 120 | 80 | 45 | 25 | 30 |

Each illustrative count is 1,000 times its central fraction, for example 1,000×0.015 = 15 cases. Missing-count 90% intervals on that hypothetical scale are 96–564 and 111–705. These are normalized implications, not forecasts of actual cohort size. Applying fractions to cumulative anchors, or dividing mixed-cohort report additions by same-week completeness, would not yield defensible cohort counts.

Manual self-check and limitations

There are nine rows per metric (one U, four L, four S), hence 18 data rows. The header is the requested eight identifying columns followed by nineteen quantiles, or 27 columns. Horizons and Sundays follow the date table. Every fraction is written to three decimal places and is an exact thousandth in this construction.

At the low and high case knots, delayed sums are 0.050 + 0.010 + 0.010 + 0.005 + 0.005 = 0.080 and 0.170 + 0.130 + 0.100 + 0.075 + 0.125 = 0.600. Death sums are 0.050 + 0.030 + 0.005 + 0.005 + 0.000 = 0.090 and 0.180 + 0.160 + 0.135 + 0.115 + 0.160 = 0.750. Each plus its same-week fraction equals one. Linear interpolation preserves the accounting identity for every scenario. Nonnegative components and U no larger than 0.750 ensure all requested fractions lie in [0,1]. Positive a and b ensure lo90 ≤ lo80 ≤ ... ≤ lo10 ≤ median ≤ hi10 ≤ ... ≤ hi90.

The 5th-percentile delayed sums are 0.056 + 0.015 + 0.012 + 0.006 + 0.007 = 0.096 for cases and 0.057 + 0.035 + 0.009 + 0.007 + 0.003 = 0.111 for deaths. At the 95th percentile they are 0.164 + 0.123 + 0.093 + 0.069 + 0.115 = 0.564 and 0.174 + 0.152 + 0.126 + 0.106 + 0.147 = 0.705. The upper-percentile case residuals descend 0.400, 0.277, 0.184, 0.115, and death residuals descend 0.531, 0.379, 0.253, 0.147. At every p, U−S1 = L1 and Sk−S(k+1) = L(k+1) are nonnegative, proving the required residual inequalities at every quantile. Because all delayed components increase with the same p, quantile sums happen to agree exactly here, including the medians. This is a consequence of the imposed dependence, not a general rule that marginal quantiles add.

The dominant limitations are absent occurrence linkage and cohort denominators, missing closing-Sunday coverage, unmeasured delay drivers, limited publication and revision provenance, and restrictive scenario dependence. These estimates concern reporting delay among eventual confirmed reports of the latest occurrence week. They are not a four-week count forecast and exclude never-reported cases and deaths.

Outputs: `forecasts/future_underreporting/2026-11-03.csv` and `reasoning/2026-11-03_future-underreporting.md`.
