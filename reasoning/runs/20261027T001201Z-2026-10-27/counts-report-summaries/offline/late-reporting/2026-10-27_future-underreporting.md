# DRC reporting-delay nowcast issued 27 October 2026

The estimated fractions not yet reported at the close of the occurrence week are **0.570 for cases (central 90% interval 0.300–0.840)** and **0.670 for deaths (0.400–0.940)**. These distributions are judgmental and conditional on eventual reporting as confirmed. The available aggregate data do not identify occurrence-week completeness. After reviewing the new evidence, I retain the preceding forecast's delay distribution, with updated dates, evidence assessment, prior comparison and contextual count scales.

## Dates, cohort and scope

The pipeline runtime contract supplies forecast date **2026-10-27** and information cutoff **2026-10-27T00:39:54Z**. The latest Sunday on or before that date is **2026-10-25**. Cases belong to the symptom-onset cohort of **19–25 October**, and deaths to the date-of-death cohort of **19–25 October**. Both denominators include only events that will eventually be reported as confirmed; never-reported events are excluded.

The reference series ends at **2026-10-24**, with **9,964 cumulative confirmed cases and 4,841 cumulative confirmed deaths**. This is the common anchor date, and both metric anchors are present on it. The cumulative anchors are not the occurrence-cohort denominators. Sunday 25 October is not present in the series; missing data are not zero reports.

Horizon 0 ends 25 October. Horizons +1, +2, +3 and +4 are the reporting weeks ending **1, 8, 15 and 22 November 2026**. For example, +1 covers 26 October–1 November. Each horizon week ending is also its horizon date. Reports arriving after 22 November form the very-late tail, not never-reported events.

All calculations, including intermediate differences, scenario coefficients, contextual counts and quantiles, were performed by hand. Tools were used only to discover, search, read and write files. No internet, executable forecasting scripts, numerical computation tools or Git commands were used. Source use is confined to high-level population surveillance and programme status; operational biological and clinical material is excluded.

## Sources read and cutoff eligibility

Directory searches found consolidated summaries with October updates, later than the separately named September runs. Searches of the four consolidated files' report-date fields found latest dates of **25 October** and no later October, November or December report dates. The entries used below have publication/report-history dates before the shared cutoff. Undated material does not supply a new forecast adjustment.

1. **`data/processed/DRC_numerical_data_daily.csv`** was read in full. It is the reference for all national counts and differences below. It supplies cumulative report-date observations, not an occurrence-by-report-date table. The blank confirmed fields on 7–8 October are not zeros. The current occurrence week's Sunday endpoint is absent.
2. **`data/processed/DRC_numerical_data_daily_metadata.json`**: the component case and death endpoints are 21 October, but the `insp_fallback` block identifies report 163, `2026-10-24_INSP_report.pdf`, and supplies the combined series' 9,964/4,841 endpoint. Summary report histories identify publication of this report on 25 October. Thus the component endpoints do not displace the combined reference series. The metadata's July `checked_at` timestamp is stale and is not the issue cutoff. Its conflict log also records a one-case discrepancy for 11 October: the retained reference value is 9,066, versus an alternative extraction of 9,065. The reference series governs this analysis; extraction conflicts are not interpreted as cohort backfill.
3. **`data/processed/outdated_INSP_reports.csv`**: the newest replacement is dated 4 October and concerns the 1 October report. This document log has no numerical before/after occurrence-cohort values, so it cannot identify a revision triangle.
4. **`data/context-summaries/context_summary.json`**, safely isolated WHO surveillance sentence at line 3359: for the week to 26 July, 839 additional confirmed cases and 470 confirmed deaths included 272 cases and 174 deaths identified through retrospective reconciliation. The source says these need not have occurred during that reporting period and flags the latest segment of that historical curve as incomplete. This supports the possibility of material batch reporting, but is not an observed October completeness flag.
5. The same context file, lines 25765–25800: Ituri community-engagement reporting remained incomplete during the current week, with a strike mentioned in the 20 October account; 24 October coverage was ten of 28 health zones (35.7%), published 25 October. This is **programme reporting coverage**, not the fraction of confirmed cases reported. It supports heterogeneous reporting conditions qualitatively and is never inserted as a case or death completeness fraction.
6. The context file, lines 28222–28237: North Ubangi alert indicators were unavailable for 21 October (published 22 October), but alert returns resumed for 24 October (published 25 October). This gives both a reporting-gap signal and a recovery signal. Neither measures national confirmed-event delay. Lines 26204–26232 describe earlier missing South Ubangi alert returns, and lines 27025–27043 document the earlier PK12 Isiro staffing disruption. These older observations remain context, not independently verified new disruptions in the target week.
7. **`data/spread-summaries/spread_summary.json`**: isolated national surveillance sentences at line 9 record new confirmed reports through 24 October and describe an active episode; report histories, including those around lines 20820–20835, associate the 24 October report with publication on 25 October. These are notification dates, not measured onset dates. No onset/report lag is inferred from them. Local geographic descriptions are not added to national counts.
8. **`data/npi-summaries/npi_summary.json`**, high-level dated programme entries around lines 20750–20776 and 20835–20860, include 24 October activity published 25 October. **`data/pharma-summaries/pharma_summary.json`**, high-level programme-status entries around lines 6980–7020, also extend through activity on 24 October published 25 October. The reviewed safe portions supply no cohort-linked reporting-delay estimate or quantified change in national confirmation throughput. No numerical delay adjustment is inferred from programme activity or availability.
9. **`reasoning/2026-10-20_future-underreporting.md`** and **`prior_forecasts/future_underreporting/2026-10-20.csv`** were read as the mounted prior. Prior reasoning is a prior assumption source, not independent evidence for current-outbreak quantities. Historical findings used here were independently checked in the current repository files listed above.

The historical WHO weekly reconciliation totals agree with the reference series, as checked below. No additional national-count discrepancy arises from the current high-level summary excerpts used. Summary geography and programme coverage have different denominators from the national confirmed series.

## Reporting flow and right truncation: hand arithmetic

These differences are **notifications from mixed occurrence cohorts**, not incidence by onset/death date.

| Reporting date | Cases | Deaths |
|---|---:|---:|
| 19 October | 9,637 − 9,552 = 85 | 4,646 − 4,602 = 44 |
| 20 October | 9,704 − 9,637 = 67 | 4,687 − 4,646 = 41 |
| 21 October | 9,765 − 9,704 = 61 | 4,727 − 4,687 = 40 |
| 22 October | 9,816 − 9,765 = 51 | 4,757 − 4,727 = 30 |
| 23 October | 9,876 − 9,816 = 60 | 4,803 − 4,757 = 46 |
| 24 October | 9,964 − 9,876 = 88 | 4,841 − 4,803 = 38 |

Six-day sums are **85 + 67 + 61 + 51 + 60 + 88 = 412 cases** and **44 + 41 + 40 + 30 + 46 + 38 = 239 deaths**. Endpoint checks: **9,964 − 9,552 = 412** and **4,841 − 4,602 = 239**. Sunday is missing, so these cannot be called the full week's totals.

For comparable Monday–Saturday windows, the preceding week gives **9,455 − 9,066 = 389 cases** and **4,561 − 4,381 = 180 deaths**. The differences are **412 − 389 = 23 cases** and **239 − 180 = 59 deaths**. Death notifications have risen more than case notifications, but these data cannot distinguish changed occurrence, attribution of older deaths, or ordinary reporting variation. No reviewed current source identifies a particular October increment as a quantified backlog dump.

Complete recent reporting weeks provide context:

| Week ending | Cases | Deaths |
|---|---:|---:|
| 4 October | 8,603 − 8,116 = 487 | 4,148 − 3,924 = 224 |
| 11 October | 9,066 − 8,603 = 463 | 4,381 − 4,148 = 233 |
| 18 October | 9,552 − 9,066 = 486 | 4,602 − 4,381 = 221 |

The current week has two distinct uncertainties: its Sunday notification endpoint is unavailable, and even a complete notification feed would omit recent occurrences awaiting later reporting. The missing endpoint does not justify mechanically increasing occurrence-week missingness by one seventh, nor dividing the six-day notifications by an on-time fraction. The forecast concerns reporting by Sunday, not by Saturday; the unobserved Sunday contributes uncertainty about that target.

Historical scale of reconciliation: **3,262 − 2,423 = 839 cases** and **1,437 − 967 = 470 deaths** in the reference series for the week to 26 July, agreeing with the context summary. The specifically identified retrospective proportions are **272/839 ≈ 0.324** and **174/470 ≈ 0.370**. Multiplication checks: **839 × 0.324 = 271.836** and **470 × 0.370 = 173.900**. For 22 July alone, the series differences are **2,905 − 2,536 = 369 cases** and **1,269 − 1,033 = 236 deaths**; the whole jump is not classified as backlog. These are historical shares of reporting-period notifications, not estimates of October occurrence-cohort missingness.

The permitted evidence does **not** identify the current onset-to-report or death-to-report distribution, current backlog size or age, current turnaround, the national effect of testing scale-up, or a current incomplete-epidemiological-week flag. Nor does it quantify an insecure-area-specific delay. Faster confirmation could both reduce recent delay and surface older events; aggregate notifications cannot disentangle those mechanisms. Provincial reporting gaps and the historical reconciliation signal justify retaining a tail, but cannot determine its exact size.

## What happened after the mounted forecast

The 20 October forecast concerned occurrences during **12–18 October**, anchored on 18 October at **9,552 cases and 4,602 deaths**. These anchor values are unchanged in the current reference series. Its preceding 11 October values, 9,066/4,381, also agree; thus the quoted weekly increment remains **486/221**. There is no demonstrated revision at these quoted points, but there is no complete old numerical vintage with which to exclude all revisions.

That cohort's +1 reporting week ends **25 October**. Only six days of it are currently visible: **412 case notifications and 239 death notifications**. The prior assigned median +1 late fractions of **0.245 cases and 0.230 deaths**, with **0.325/0.440** still missing at +1. The observed notifications are neither linked to the prior occurrence cohort nor a complete +1 week. They cannot be used as realized late counts or divided by an inferred cohort size to score these fractions. Calibration and coverage remain unmeasurable.

The changed evidence is a return of an endpoint gap, higher death notification flow, and continuing but partly recovering provincial reporting. These do not identify a direction or magnitude of change in the delay distribution. I therefore retain the prior fraction coefficients after reassessment, rather than treating the increase in death reports as proven backlog clearance or stacking repeated local gaps into an arbitrary national penalty. The current cohort, anchor, evidence, comparison and illustrative counts change. Retention is an explicit judgment under weak identification, not empirical validation of the prior.

## Joint scenarios and judgment calls

Let **L1, L2, L3, L4** be incremental shares of the entire eventual cohort arriving in the four subsequent weeks, and **T** the share arriving after +4. Define:

**U = L1 + L2 + L3 + L4 + T**, with on-time fraction **1 − U**.

**S1 = L2 + L3 + L4 + T; S2 = L3 + L4 + T; S3 = L4 + T; S4 = T.**

The CSV labels U as `unreported_this_week`, Lk as `late_report_fraction`, and Sk as `still_unreported_fraction`. Every component of T eventually reports; its timing beyond four weeks is left unspecified.

The median case components are **on-time 0.430; L1–L4 0.245, 0.140, 0.075, 0.040; T 0.070**. The death components are **on-time 0.330; L1–L4 0.230, 0.175, 0.115, 0.065; T 0.085**. These exact numbers are elicited assumptions, not fitted ratios. The rationale for substantial initial missingness is week-close right truncation plus the demonstrated possibility of retrospective reporting. Continued daily notifications support substantial early catch-up. The later tail reflects heterogeneous reporting and reconciliation. Death attribution receives a longer delay than case reporting, supported qualitatively by the historical retrospective death share and general surveillance knowledge; its exact additional delay is not observed.

A uniformly weighted scenario rank **p in [0,1]** defines **z = (p − 0.50)/0.05**, ranging from −10 to 10. Each primitive equals **m + a z** for z ≤ 0 and **m + b z** for z ≥ 0. The following table completely specifies the joint scenario distribution within each metric:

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

All primitives within a metric share the same rank: **perfect positive rank dependence**. Higher ranks have more missingness and put a greater proportion of it into later arrivals. The on-time fraction falls accordingly. Case and death ranks can be taken as independent because the output requires only their separate marginals; no cross-metric dependence is inferred. The uniform rank, slopes and interpolation are judgment calls retained from the mounted prior. Larger upper slopes for later arrivals express persistent-delay uncertainty. This simple construction does not represent all exchanges of mass between weeks at fixed U, and its interval coverage has not been validated.

Summing primitive coefficients by hand gives every remaining CSV row:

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

For example, case U's median is **0.245 + 0.140 + 0.075 + 0.040 + 0.070 = 0.570**. Its lower slope is **0.010 + 0.006 + 0.005 + 0.004 + 0.005 = 0.030**; its upper slope is **0.004 + 0.005 + 0.006 + 0.006 + 0.009 = 0.030**. Death S2's coefficients are **0.115 + 0.065 + 0.085 = 0.265**, **0.005 + 0.004 + 0.005 = 0.014**, and **0.006 + 0.006 + 0.011 = 0.023**. All other derived rows use the displayed suffix sums.

## Traceability of every CSV cell and manual checks

The nineteen quantile columns correspond to percentiles **5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95**. Their scenario z values are **−9, −8, −7, −6, −5, −4, −3, −2, −1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9**. For each coefficient row (m,a,b), the CSV contains:

**m−9a, m−8a, m−7a, m−6a, m−5a, m−4a, m−3a, m−2a, m−a, m, m+b, m+2b, m+3b, m+4b, m+5b, m+6b, m+7b, m+8b, m+9b.**

Equivalently, **loX = m − (X/10)a**, **hiX = m + (X/10)b** for X = 10,20,…,90. Together with the two coefficient tables, this traces every fraction in all eighteen rows. All grid values are exact multiples of 0.001. Examples: case L1 lo90 = **0.245 − 9×0.010 = 0.155**; case S2 hi50 = **0.185 + 5×0.021 = 0.290**; death S1 hi90 = **0.440 + 9×0.027 = 0.683**. Case U spans **0.570 − 0.270 = 0.300** to **0.570 + 0.270 = 0.840** at the central 90% endpoints; death U spans **0.670 − 0.270 = 0.400** to **0.670 + 0.270 = 0.940**.

Representative coherent scenarios:

| Metric / percentile | U | L1 | L2 | L3 | L4 | T |
|---|---:|---:|---:|---:|---:|---:|
| Cases / 5 | 0.300 | 0.155 | 0.086 | 0.030 | 0.004 | 0.025 |
| Cases / 50 | 0.570 | 0.245 | 0.140 | 0.075 | 0.040 | 0.070 |
| Cases / 95 | 0.840 | 0.281 | 0.185 | 0.129 | 0.094 | 0.151 |
| Deaths / 5 | 0.400 | 0.140 | 0.121 | 0.070 | 0.029 | 0.040 |
| Deaths / 50 | 0.670 | 0.230 | 0.175 | 0.115 | 0.065 | 0.085 |
| Deaths / 95 | 0.940 | 0.257 | 0.211 | 0.169 | 0.119 | 0.184 |

Median remaining fractions follow by subtraction: cases **0.570 − 0.245 = 0.325; 0.325 − 0.140 = 0.185; 0.185 − 0.075 = 0.110; 0.110 − 0.040 = 0.070**. Deaths **0.670 − 0.230 = 0.440; 0.440 − 0.175 = 0.265; 0.265 − 0.115 = 0.150; 0.150 − 0.065 = 0.085**. Thus both requested identities hold exactly on every scenario. Quantiles generally do not add, but this common increasing rank construction makes them additive at matching ranks; the median identities are exact here.

At full support endpoints z = −10 and 10, case U lies in **0.270–0.870**, and death U in **0.370–0.970**. The smallest primitive is case L4 at **0.040 − 10×0.004 = 0.000**; all others are nonnegative. Therefore all delivered fractions and the on-time complements are in [0,1]. Positive slopes imply the requested ascending interval ordering. S values are suffix sums of nonnegative primitives, so **U ≥ S1 ≥ S2 ≥ S3 ≥ S4** at every scenario and every quantile. Illustrative endpoint chains are **0.300 ≥ 0.145 ≥ 0.059 ≥ 0.029 ≥ 0.025** for cases at the 5th percentile and **0.940 ≥ 0.683 ≥ 0.472 ≥ 0.303 ≥ 0.184** for deaths at the 95th percentile.

At the median, two-week catch-up as a share of the initially missing pool is **(0.245 + 0.140)/0.570 = 0.385/0.570 ≈ 67.5%** for cases and **(0.230 + 0.175)/0.670 = 0.405/0.670 ≈ 60.4%** for deaths. Four-week catch-up is **0.500/0.570 ≈ 87.7%** and **0.585/0.670 ≈ 87.3%**. The shares of the full cohorts still missing after four weeks are **0.070** and **0.085**.

## Implied counts for context only

The occurrence-cohort sizes are unknown. For an explicitly conditional illustration, normalize the six observed notification days to seven at a constant daily rate: **412×7/6 = 2,884/6 = 480 2/3 ≈ 481 cases**, and **239×7/6 = 1,673/6 = 278 5/6 ≈ 279 deaths**. This is a scale illustration, not an estimate of observed Sunday reports or a count forecast. Equating those rounded weekly scales to eventual occurrence-cohort sizes additionally assumes approximately stationary occurrence and reporting. That assumption is especially uncertain for deaths given their higher recent notification flow. None of these count calculations enters the fraction estimates.

| Median component | If eventual cases = 481 | If eventual deaths = 279 |
|---|---:|---:|
| Missing at week close | 481×0.570 = 274.170 | 279×0.670 = 186.930 |
| Late +1 | 481×0.245 = 117.845 | 279×0.230 = 64.170 |
| Late +2 | 481×0.140 = 67.340 | 279×0.175 = 48.825 |
| Late +3 | 481×0.075 = 36.075 | 279×0.115 = 32.085 |
| Late +4 | 481×0.040 = 19.240 | 279×0.065 = 18.135 |
| After +4 | 481×0.070 = 33.670 | 279×0.085 = 23.715 |

Hand multiplication examples: **481×0.570 = 481×(0.500+0.070) = 240.500+33.670 = 274.170**; **279×0.175 = 279×(0.100+0.075) = 27.900+20.925 = 48.825**. Conservation checks: **117.845+67.340+36.075+19.240+33.670 = 274.170** and **64.170+48.825+32.085+18.135+23.715 = 186.930**. Any other assumed cohort size scales these counts proportionally without changing the CSV fractions. Neither cumulative anchors nor notification increments divided by the on-time fraction are used to infer a cohort denominator.

## Deliverable and limitations

The CSV is **`forecasts/future_underreporting/2026-10-27.csv`**, with the exact requested header, eight label fields and nineteen ordered quantile fields. It has **18 data rows**: nine for cases and nine for deaths, each comprising one horizon-0 U row, four incremental L rows and four cumulative S rows. Fractions have three decimals; labels, dates, row count, interval steps and conservation were reviewed manually. No existing 27 October output was found, so no rerun suffix was needed.

The dominant limitation is absent occurrence/report linkage. Other uncertainties are the missing Sunday endpoint, historical-to-current transfer of the reconciliation signal, unmeasured throughput changes, heterogeneous provincial reporting, possible incidence changes, and the restrictive shared-rank dependence. The broad intervals express judgmental uncertainty and do not claim validated coverage. Reports that never arrive belong to the separate underreporting task, while geographic reallocations that leave national totals unchanged do not count as national late reports. This deliverable is a reporting-delay/backfill nowcast of the latest occurrence cohort, not a four-week case/death count forecast.
