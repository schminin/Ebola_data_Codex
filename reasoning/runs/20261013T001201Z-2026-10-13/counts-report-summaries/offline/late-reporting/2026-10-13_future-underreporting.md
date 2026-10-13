# DRC reporting-delay nowcast, 13 October 2026

Forecast date is **2026-10-13**, and the information cutoff is **2026-10-13T00:38:29Z**, both from the supplied pipeline runtime contract. The occurrence cohort covers **5–11 October 2026**: symptom onset for cases, date of death for deaths, conditional on eventual reporting as confirmed. The latest Sunday is **2026-10-11**. The common anchor is **2026-10-10**, with **8,978 cumulative confirmed cases and 4,336 cumulative confirmed deaths**. These anchors are not occurrence-cohort denominators.

Horizon 0 ends 11 October; +1, +2, +3 and +4 end **18 October, 25 October, 1 November and 8 November**. Each horizon week ending is its horizon date. The output estimates reporting delay, including reports arriving after four weeks; it excludes events that will never be reported. It is not a forecast of counts occurring in the next four weeks.

## Evidence, source selection and cutoff

All arithmetic below and all CSV entries were worked by hand. Tools were used only to discover, search, read and write files, not to calculate forecast values or intermediate quantities. Only population-level findings enter the analysis; no biological or clinical implementation material is used or reproduced.

Directory discovery found consolidated summaries more recent than the dated context run of 26 September and spread/pharma runs of 28 September. Their headers were inspected; the consolidated files contain report histories through **11 October**, and are the current qualitative sources. Searches found no 12–14 October dates in those consolidated summaries. Publication dates, not screening dates or an event date alone, govern eligibility. Findings with uncertain publication dates receive no forecast weight.

Sources actually read:

1. **`data/processed/DRC_numerical_data_daily.csv`**, read in full, is the reference for all national counts and differences. The endpoint is 10 October. Confirmed cases and deaths are blank on 7 and 8 October; other fields on those dates do not supply the missing counts. **`data/processed/DRC_numerical_data_daily_metadata.json`**, including the 10 October entry around lines 621–646, corroborates 8,978/4,336 and identifies INSP report 149. Its component download endpoint of 9 October is superseded by the included 10 October report-derived values; its July `checked_at` is stale and not the information cutoff. Qualitative histories associate the 10 October INSP report with publication on 11 October, before cutoff.
2. **`data/processed/outdated_INSP_reports.csv`**, read in full, records document replacements, most recently an October 1 report replaced on October 4. It supplies no numeric before/after values and is not a revision triangle. No mounted historical numerical vintage permits reconstruction of occurrence-week revisions.
3. **`data/context-summaries/context_summary.json`**, surveillance narrative at line 3344 and its report history: WHO's report dated 26 July identifies **272 cases and 174 deaths** through retrospective reconciliation among **839 additional cases and 470 additional deaths** in the week to 26 July. Its latest-epicurve incompleteness warning in this passage concerns July, not the October cohort. This is direct historical evidence of substantial batch reporting, without an event-age distribution.
4. The same context file, entries around lines 24329–24359, 24674–24700 and 25090–25124, provides current reporting/access evidence. The 10 October Ituri community-engagement return covered **11 of 28 health zones (39.3%)**, published 11 October. South Ubangi alert data were unavailable for **8 and 9 October**, and its contact-follow-up data were not submitted for 9 October, published 9 and 10 October respectively. A **6 October** attack on surveillance personnel in Kabondo was reported on 7 October. These observations support continued heterogeneous reporting constraints, but neither community-engagement completeness nor missing alert returns is a confirmed-case completeness denominator. The two Kabondo descriptions may concern the same incident and are not counted as independent shocks.
5. The context entry around lines 24828–24843, published **3 October**, describes confirmed deaths in the **2 October** Ituri table still being allocated to health zones. Such geographic reassignment need not change the national death total and is not counted as national backfill. The final surveillance entry, around lines 25300–25316, published 11 October, reports an absent Bas-Uele service-continuity return for 10 October; it likewise does not measure missing confirmed cases. The WHO entry around line 25017 has a null publication date and is excluded from quantitative or directional updating.
6. **`data/spread-summaries/spread_summary.json`**: the national narrative at line 9 attributes part of the late-May reporting surge to backlog clearance. Its daily-count discrepancy is reconciled below. The Dakwa entry around lines 19669–19691 reports a newly affected DRC health zone in data for **8 October**, published **9 October**, without an explicit onset date. The Manguredjipa entry around lines 19429–19446 has a **10 October** confirmation update published **11 October**. These are report-date observations, not measured onset-to-report intervals. Foreign-country information is not used.
7. **`data/npi-summaries/npi_summary.json`**, latest dated entries and report histories around lines 18513–18578, and **`data/pharma-summaries/pharma_summary.json`**, final programme-status entry around lines 6256–6270, contain activity/status updates published **10–11 October**. Only their high-level status was considered. They supply no cohort-linked reporting times or measured change in confirmation throughput, so they receive no numerical delay weight. Programme coverage is not reporting completeness.
8. **`reasoning/2026-10-06_future-underreporting.md`** and **`prior_forecasts/future_underreporting/2026-10-06.csv`** were read as a prior and reassessed against current observations. Older forecasts discussed inside that reasoning are not independently mounted and are not treated as verified observations.

## Current reporting flow and truncation: hand calculations

The six calendar days from 5 through 10 October are bounded by cumulative totals on 4 and 10 October. Thus the missing internal daily cells do not prevent calculation of the aggregate flow:

| Interval | Confirmed-case increment | Confirmed-death increment |
|---|---:|---:|
| 5 October | 8,665 − 8,603 = 62 | 4,178 − 4,148 = 30 |
| 6 October | 8,728 − 8,665 = 63 | 4,205 − 4,178 = 27 |
| 7–9 October together | 8,914 − 8,728 = 186 | 4,315 − 4,205 = 110 |
| 10 October | 8,978 − 8,914 = 64 | 4,336 − 4,315 = 21 |
| Six-day flow | 62 + 63 + 186 + 64 = **375** | 30 + 27 + 110 + 21 = **188** |

The 9 October observation is a three-day difference, not a daily backlog dump. Its average is **186/3 = 62 cases/day** and **110/3 = 36.67 deaths/day**. The observed cumulative increase alone cannot separate ordinary reports from retrospective additions. Sunday 11 October is absent; this feed gap is distinct from the occurrence-to-report delay, and does not mechanically imply an extra 1/7 of the cohort is missing.

Matched previous six-day flows for 28 September–3 October are **8,544 − 8,116 = 428 cases** and **4,114 − 3,924 = 190 deaths**. Current ratios are **375/428 = 1 − 53/428 ≈ 0.876** and **188/190 = 1 − 2/190 ≈ 0.989**. Reports have declined modestly for cases and are approximately level for deaths on this comparison. Incidence, reporting speed and the age mix of reports remain confounded.

The now-observed full report-date week 28 September–4 October contains **8,603 − 8,116 = 487 cases** and **4,148 − 3,924 = 224 deaths**. The preceding complete week, 21–27 September, contains **8,116 − 7,733 = 383** and **3,924 − 3,732 = 192**. These are notification flows from mixed occurrence cohorts, not cohort denominators.

Historical scale check: on 22 July the series rises by **2,905 − 2,536 = 369 cases** and **1,269 − 1,033 = 236 deaths**. For the week to 26 July, **3,262 − 2,423 = 839** and **1,437 − 967 = 470** agree with WHO's weekly totals. The explicitly identified retrospective shares are **272/839 ≈ 0.324** and **174/470 ≈ 0.370**. These shares demonstrate material historical reconciliation, especially for deaths, but are not estimates of October week-close missingness; the whole July daily jump is not labelled backlog.

Source disagreement: for 28–29 May the spread narrative gives **84 and 54** new cases, while the reference series gives **210 − 125 = 85** and **263 − 210 = 53**. Both pairs total **138**. The series governs the counts; only the narrative's high-level backlog interpretation is used.

## Comparison with the mounted prior and decisions

The 6 October forecast concerned the week ending 4 October and anchored on 2 October at **8,442 cases and 4,080 deaths**. Those anchor values remain unchanged in the current series. Its five-day report flows, **326/156**, now extend by **102 + 59 = 161 cases** and **34 + 34 = 68 deaths** on 3–4 October, giving **326 + 161 = 487** and **156 + 68 = 224**. These are newly visible report dates, not demonstrated retrospective revisions of the earlier occurrence cohort.

Its illustrative full-week scales were **456 cases and 218 deaths**. The completed report-date totals are **487 − 456 = 31 cases** and **224 − 218 = 6 deaths** higher. This checks that rough notification-flow scaling was imperfect, not that the prior missing fractions were too low. The prior cohort's +1 endpoint is 11 October, still absent. Moreover, none of the **375/188** notifications through 10 October is linked to the earlier cohort. Prior interval coverage and actual cohort backfill therefore cannot be scored.

After reassessment, I retain medians **0.570 for cases and 0.670 for deaths**, with central 90% intervals **[0.300, 0.840]** and **[0.400, 0.940]**. I also retain the prior delay-shape coefficients below. This is an explicit no-change judgment, not an empirical validation: current access incidents and reporting gaps support a persistent tail, but provide no measured national effect size or identifiable direction of change in confirmation speed. Repeatedly adding an arbitrary weekly tail penalty would create unsupported drift. The reduced endpoint gap does not establish improved occurrence-week completeness.

The new forecast changes the cohort, anchor, horizon dates, evidence assessment and illustrative count scale. No delay fraction is changed solely because a week has elapsed. The assumptions are elicited, with the mounted forecast serving as a starting prior; they are not a fit to individual delays.

Central judgments are substantial catch-up in +1 and +2, a smaller +3/+4 contribution, and a nonzero later tail. Death attribution is allowed to take longer than case reporting, supported qualitatively by the larger historical retrospective death share and general surveillance knowledge, not by a measured current death-delay distribution. The numerical difference between metrics is judgmental. There is no usable current onset/report linkage, occurrence-week revision triangle, explicitly quantified October backlog, current incomplete-epicurve flag, turnaround distribution, or measured testing-scale-up rate in the permitted evidence read. Faster confirmation and discovery of older events could offset one another; neither is separately estimated. Some access constraints cause never-reporting, which is outside this forecast.

## Joint scenario distribution and traceability of every CSV fraction

For each metric define **L1, L2, L3, L4** as fractions first reported in the four subsequent reporting weeks, and **T** as the fraction arriving after week +4. All of T eventually reports. Set:

**U = L1 + L2 + L3 + L4 + T**; on-time fraction = **1 − U**.

**S1 = L2 + L3 + L4 + T; S2 = L3 + L4 + T; S3 = L4 + T; S4 = T.**

U maps to `unreported_this_week`, Lk to `late_report_fraction`, and Sk to `still_unreported_fraction`. A uniform scenario rank **p in [0,1]** gives **z = (p − 0.50)/0.05**, ranging from −10 to +10. Each primitive is **m + a z** for z ≤ 0, and **m + b z** for z ≥ 0. The following hand-selected coefficients specify the whole distribution, including its extreme scenarios:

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

All primitives within a metric share the same rank: perfect positive rank dependence. A higher rank means both greater missingness and more prolonged reporting. The on-time fraction falls as rank increases. Cross-metric dependence is not identified; independent ranks may be assumed without changing any requested marginal. Uniform rank weights, piecewise-linear shape, the precise allocations and all slopes are judgment calls. Upper uncertainty is concentrated in the later weeks and tail to represent persistent disruption. This restrictive construction cannot represent all substitutions between arrival weeks at fixed U, so the intervals are not calibrated confidence statements and may understate some timing uncertainty.

Adding coefficients by hand gives the remaining rows:

| Metric | Derived quantity | m | a | b |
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

For example, case U has **m = 0.245 + 0.140 + 0.075 + 0.040 + 0.070 = 0.570**, **a = 0.010 + 0.006 + 0.005 + 0.004 + 0.005 = 0.030**, and **b = 0.004 + 0.005 + 0.006 + 0.006 + 0.009 = 0.030**. Death S2 has **m = 0.115 + 0.065 + 0.085 = 0.265**, **a = 0.005 + 0.004 + 0.005 = 0.014**, **b = 0.006 + 0.006 + 0.011 = 0.023**.

Every CSV numeric cell follows this explicit hand-arithmetic recipe:

| CSV columns in order | Percentiles | Values of z |
|---|---|---|
| lo90, lo80, lo70, lo60, lo50, lo40, lo30, lo20, lo10 | 5, 10, 15, 20, 25, 30, 35, 40, 45 | −9, −8, −7, −6, −5, −4, −3, −2, −1 |
| median | 50 | 0 |
| hi10, hi20, hi30, hi40, hi50, hi60, hi70, hi80, hi90 | 55, 60, 65, 70, 75, 80, 85, 90, 95 | 1, 2, 3, 4, 5, 6, 7, 8, 9 |

Thus each row starts at **m − 9a**, advances by **a** nine times to m, then advances by **b** nine times to **m + 9b**. No rounding of fractions is needed on this grid. Examples: case L1 lo90 = **0.245 − 9 × 0.010 = 0.155**; case S2 hi50 = **0.185 + 5 × 0.021 = 0.290**; death S1 hi90 = **0.440 + 9 × 0.027 = 0.683**; death U lo90 = **0.670 − 9 × 0.030 = 0.400**. This specifies all nineteen quantile columns in every row, without computation by code.

Representative coherent scenarios:

| Metric / p | U | L1 | L2 | L3 | L4 | T |
|---|---:|---:|---:|---:|---:|---:|
| Cases / 0.05 | 0.300 | 0.155 | 0.086 | 0.030 | 0.004 | 0.025 |
| Cases / 0.50 | 0.570 | 0.245 | 0.140 | 0.075 | 0.040 | 0.070 |
| Cases / 0.95 | 0.840 | 0.281 | 0.185 | 0.129 | 0.094 | 0.151 |
| Deaths / 0.05 | 0.400 | 0.140 | 0.121 | 0.070 | 0.029 | 0.040 |
| Deaths / 0.50 | 0.670 | 0.230 | 0.175 | 0.115 | 0.065 | 0.085 |
| Deaths / 0.95 | 0.940 | 0.257 | 0.211 | 0.169 | 0.119 | 0.184 |

Median remaining fractions follow subtraction: cases **0.570 − 0.245 = 0.325; − 0.140 = 0.185; − 0.075 = 0.110; − 0.040 = 0.070**. Deaths **0.670 − 0.230 = 0.440; − 0.175 = 0.265; − 0.115 = 0.150; − 0.065 = 0.085**. Identities hold on every path. Quantiles generally do not add, but here they do because the components share an increasing rank; the median identities are exact.

By +2, arrivals recover **(0.245 + 0.140)/0.570 = 0.385/0.570 ≈ 67.5%** of initially missing case reports and **(0.230 + 0.175)/0.670 = 0.405/0.670 ≈ 60.4%** of initially missing death reports. By +4 the recovered shares are **0.500/0.570 ≈ 87.7%** and **0.585/0.670 ≈ 87.3%**. The tail is **0.070** of eventual cases and **0.085** of eventual deaths, all still destined to be reported.

## Implied late counts, conditional context only

Absolute occurrence-cohort sizes are unidentified. For an explicitly conditional illustration, assume locally stationary occurrence and reporting so a week's notification flow approximates an eventual occurrence cohort. Six-day flows extrapolate to **375 × 7/6 = 2,625/6 = 437.5 cases**, rounded to **438**, and **188 × 7/6 = 1,316/6 ≈ 219.33 deaths**, rounded to **219**. Changing flows and internal gaps make this approximation uncertain. These scales are neither measured on-time cohort counts nor a count forecast, and the mixed notification flows are not divided by 1 − U. Cumulative anchors are never multiplied by missing fractions.

| Median component | If eventual case cohort = 438 | If eventual death cohort = 219 |
|---|---:|---:|
| Missing at week close | 438 × 0.570 = 249.660 | 219 × 0.670 = 146.730 |
| Late +1 | 438 × 0.245 = 107.310 | 219 × 0.230 = 50.370 |
| Late +2 | 438 × 0.140 = 61.320 | 219 × 0.175 = 38.325 |
| Late +3 | 438 × 0.075 = 32.850 | 219 × 0.115 = 25.185 |
| Late +4 | 438 × 0.040 = 17.520 | 219 × 0.065 = 14.235 |
| After +4 | 438 × 0.070 = 30.660 | 219 × 0.085 = 18.615 |

Hand sums: **107.310 + 61.320 + 32.850 + 17.520 + 30.660 = 249.660**; **50.370 + 38.325 + 25.185 + 14.235 + 18.615 = 146.730**. Other cohort sizes scale these illustrations proportionally without changing the fractions.

## Manual verification and limitations

The CSV contains nine rows per metric: U at horizon 0, L1–L4, S1–S4; eighteen data rows total. The header is the requested eight identifying columns followed by nineteen quantile columns. Labels, signed horizons, dates and three-decimal fractions were reviewed manually. No existing 13 October output was found, so no version suffix was needed.

For all z in [−10,10], case U ranges from **0.570 − 0.300 = 0.270** to **0.570 + 0.300 = 0.870**; death U ranges from **0.370 to 0.970**. The smallest primitive is case L4 at the minimum rank: **0.040 − 10 × 0.004 = 0**. Every primitive is nonnegative, all output fractions lie in [0,1], and on-time reporting is also nonnegative. Positive slopes ensure the required quantile ordering. As suffix sums of nonnegative primitives, **U ≥ S1 ≥ S2 ≥ S3 ≥ S4** holds on every path and at every quantile. For example, the case lower endpoints are **0.300 ≥ 0.145 ≥ 0.059 ≥ 0.029 ≥ 0.025**, and death upper endpoints are **0.940 ≥ 0.683 ≥ 0.472 ≥ 0.303 ≥ 0.184**. The coefficient recipe and representative sums verify conservation.

The central limitation is absent occurrence/report linkage: neither the latest week's actual completeness nor the prior cohort's realized backfill is identifiable. Other uncertainties are endpoint staleness, absent daily totals within the week, unmeasured current backlog and throughput changes, incidence/reporting confounding, historical evidence's uncertain transfer to October, and restrictive scenario dependence. Broad intervals express judgmental uncertainty, not demonstrated coverage. Geographic reallocations and never-reported events are excluded from national late-report fractions.

Deliverable: **`forecasts/future_underreporting/2026-10-13.csv`**.
