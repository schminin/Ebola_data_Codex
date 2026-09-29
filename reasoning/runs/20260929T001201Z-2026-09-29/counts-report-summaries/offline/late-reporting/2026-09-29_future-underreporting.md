# DRC reporting-delay / backfill nowcast, 29 September 2026

## Target and information boundary

Forecast date is **2026-09-29** and the frozen information cutoff is **2026-09-29T08:48:40Z**, both taken from the supplied pipeline runtime contract. The latest Sunday is **2026-09-27**. The cohort comprises symptom onsets, or dates of death for the death metric, during **21–27 September**, conditional on eventual reporting as confirmed. Never-reported events are excluded. This is not a forecast of the next four weeks' total incidence or deaths.

The reference series ends **2026-09-26**, with **8,067 cumulative confirmed cases and 3,901 cumulative confirmed deaths**. These are the two anchors, not cohort denominators. Both metric anchors have the same date. The missing closing Sunday is a feed-coverage limitation, not evidence that Sunday's reports were zero, and is not automatically added as one-seventh to the missing fraction. The fractions target reporting by Sunday itself, not availability by the Tuesday issue time.

Horizon 0 ends 27 September; +1, +2, +3 and +4 end **4, 11, 18 and 25 October**, respectively. All output rows are DRC only. No existing output for this date was present, so no version suffix was needed.

## Evidence actually read

Only repository material was used. File searches and reads were performed with shell tools; every calculation and CSV value below was worked out by hand. No script, calculator program, or executable forecast computation was used. Mixed-content sources were used only for high-level surveillance findings; biological and clinical implementation material was excluded from the forecast and this record.

1. **`data/processed/DRC_numerical_data_daily.csv`**: reference cumulative counts, historical jumps, recent daily increments and missing cells. It is a single report-date series, with no linked onset/death dates or table of frozen occurrence-week revisions. The latest row is 26 September. **`data/processed/DRC_numerical_data_daily_metadata.json`** corroborates the endpoint and identifies the 26 September INSP report. Its top-level `checked_at` is stale relative to its September endpoints; it is not used to establish issue time or publication eligibility.
2. **`data/context-summaries/context_summary.json`**, especially the surveillance entry at line 22695 and its report history: incomplete DHIS2 alert entry and limited surveillance-team mobility persisted through **26 September**, with the underlying report published **27 September**. The security/access entry at line 22950 describes continuing threats to surveillance sites through 25 September. The entry at line 23190 documents weak community-engagement activity reporting during 22–24 September; this is not a case-reporting completeness denominator. Historical entries at lines 8286 and 11137 identify incomplete onset curves and partial data extracts. These establish that analytical extracts can be incomplete even when cumulative totals are available; they do not measure the current cohort's delay.
3. **`data/spread-summaries/spread_summary.json`**, safe surveillance passages: the national narrative at line 9 attributes much of the late-May increase to clearance of a reporting-result backlog and documents later harmonisation; the Ituri narrative at line 872 describes July harmonisation. The North Kivu narrative at line 5335 describes historical backlog clearance, subsequent recurrence, and retrospective death-count harmonisation. **`data/spread-summaries/run_output_2026-09-28.json`** is the newest dated spread update: it identifies reports for 25 and 26 September, published on 26 and 27 September, and explicitly distinguishes publication dates from reporting days. Neither report newly identifies an occurrence-week delay distribution.
4. **`data/npi-summaries/npi_summary.json`**, latest high-level September passages and report histories: surveillance/contact-follow-up activities continue, and the 26 September North Kivu summary at line 16116 records a community-resistance barrier around a death. This supports uncertainty about timely death ascertainment, without turning non-ascertainment into eventual backfill. No implementation details are used.
5. **`data/pharma-summaries/pharma_summary.json`**, high-level late-September programme-status passages, and **`data/pharma-summaries/run_output_2026-09-28.json`**, the newest dated update: underlying publication dates extend to 27 September. These add no usable occurrence-to-report linkage or current delay estimate. Programme activity is not used to infer confirmation speed. **`data/context-summaries/context_run_2026-09-26.json`** was also read; it is the newest dated context run file, while the context summary itself contains later, explicitly dated report-history updates.
6. **`reasoning/2026-09-22_future-underreporting.md`** and **`prior_forecasts/future_underreporting/2026-09-22.csv`**: prior DRC estimates and their stated observation endpoint. Prior non-DRC rows are outside this task. Claims about older prior files in that reasoning were not treated as newly verified evidence.

All findings used here refer to reports published before the frozen cutoff, most recently 27 September. No internet or underlying operational source documents were consulted.

## Reporting dynamics: hand arithmetic and interpretation

### Recent report-date totals

From the reference cumulative series, the six available reporting dates in the current week give:

- Cases: 8,067 − 7,733 = **334**. Daily differences for 21–26 September are **40, 47, 70, 56, 43, 78**; 40 + 47 + 70 + 56 + 43 + 78 = 334.
- Deaths: 3,901 − 3,732 = **169**. Daily differences are **27, 20, 20, 34, 19, 49**; 27 + 20 + 20 + 34 + 19 + 49 = 169.

For the matched six days, 14–19 September:

- Cases: 7,672 − 7,258 = **414**; 334 / 414 ≈ **0.807**.
- Deaths: 3,699 − 3,510 = **189**; 169 / 189 ≈ **0.894**.

The latest completed report-date week, 14–20 September, contains **475 cases** (7,733 − 7,258) and **222 deaths** (3,732 − 3,510). The preceding week contains **572 cases** (7,258 − 6,686) and **284 deaths** (3,510 − 3,226). These declines could reflect incidence, reporting, or both. They do not identify the fraction of 21–27 September occurrences already reported.

The 26 September increases account for 78 / 334 ≈ **0.234** of the observed six-day case increment and 49 / 169 ≈ **0.290** of the death increment. This modest concentration merits uncertainty but is not identified as a backlog dump. The missing 16 September death cell prevents a separate daily split around that date, although cumulative multi-day differences remain available.

### Historical revision signal and source disagreement

On 22 July the series jumps by **369 cases** (2,905 − 2,536) and **236 deaths** (1,269 − 1,033). The full 20–26 July report-date week adds **839 cases** (3,262 − 2,423) and **470 deaths** (1,437 − 967); the single-day jump is thus 369 / 839 ≈ **0.440** and 236 / 470 ≈ **0.502** of those weekly totals. The spread summary describes provincial harmonisation on that date. These are total increments containing possible revision effects, not estimates that all 369 cases or all 236 deaths were old backlog. They demonstrate why smooth recent increments cannot rule out later retrospective additions.

For 28–29 May, the reference series adds **85 then 53 cases** (210 − 125; 263 − 210), whereas the spread narrative calls the daily new confirmations **84 then 54**. Both sum to **138**. I retain the reference series for counts and use the narrative only for its high-level finding of backlog clearance. Cumulative differences, published daily notifications and harmonised counts need not agree exactly.

### What can and cannot be inferred

The missing closing report date and continued alert-entry/access constraints favour substantial uncertainty about reporting by week end. Historical backlog clearance makes catch-up in the next one or two reporting weeks plausible, while recurrent harmonisation and constrained access justify a residual tail. Deaths receive a longer tail because retrospective attribution can continue after initial case reporting, consistent with the historical death revisions and ongoing barriers to community-death ascertainment. Some barriers instead cause permanent non-reporting; that component is excluded by the denominator and cannot be quantified here.

There is **no current occurrence/report linkage, current cohort revision triangle, quantified current backlog, measured current turnaround distribution, or verified current testing-scale-up rate** in the permitted passages read. Historical incomplete-epicurve warnings are not a current-week flag. Missing onset dates in analytical extracts are not equivalent to unreported cases. The relative contributions of incidence decline, faster catch-up, and newly surfaced older events cannot be separated. Consequently the delay curve is an elicited population-level scenario model, not an empirically fitted distribution.

## Comparison with the mounted prior

The 22 September forecast used the 14–20 September cohort and a 19 September anchor of **7,672 cases / 3,699 deaths**. Those anchor values, and the cited 13 September values, remain unchanged in the current series. The newly visible 20 September row adds **61 cases** (7,733 − 7,672) and **33 deaths** (3,732 − 3,699). These close a missing report-date Sunday; they do not identify when those events occurred.

The prior's six-day totals of 414 and 189 therefore became **475 and 222** for the full report-date week. Its mechanical seven-day extrapolations were 483 and 220.5: observed totals differ by **−8 cases** and **+1.5 deaths**. This only checks the rough missing-day scale. The next available reporting dates, 21–26 September, add 334 and 169, but their shares belonging to the prior occurrence cohort are unknown. The prior +1 endpoint, 27 September, is itself absent from the numerical feed. Thus neither its missing fractions nor its late-report intervals can be scored against observed cohort fill-in.

I retain the prior DRC median delay allocation because the new evidence does not establish a change in the conditional delay mechanism; lower report-date totals alone are insufficient. I replace its independently elicited marginal intervals with a fully specified joint scenario construction, report all requested interval levels, and broaden the headline 90% ranges from **0.330–0.790 to 0.300–0.840** for cases and **0.440–0.860 to 0.400–0.940** for deaths. This is a methodological uncertainty adjustment, not an observed calibration result. Tail and incremental intervals are reshaped by the joint assumptions and are not uniformly wider than the prior. The earlier count translation divided mixed report-date totals by on-time fractions; I do not repeat that unsupported identification of report totals with on-time cohort events.

## Joint scenarios, dependence, and every CSV quantile

Let **L1, L2, L3, L4** be incremental cohort fractions first reported in weeks +1 through +4 and **T** the fraction first reported after week +4. T eventually reports; no mass is assigned to never-reporting. Let **U = L1 + L2 + L3 + L4 + T**, **S1 = L2 + L3 + L4 + T**, **S2 = L3 + L4 + T**, **S3 = L4 + T**, and **S4 = T**. The on-time fraction is 1 − U. U maps to `unreported_this_week`, Lk to `late_report_fraction`, and Sk to `still_unreported_fraction`.

Construct a continuous family of coherent scenarios using one uniform rank **p in [0,1]** per metric, with **z = (p − 0.50) / 0.05**. For each primitive component, its value is **m + a z when z ≤ 0**, and **m + b z when z ≥ 0**. The following numbers are judgmental scenario coefficients, not measured outbreak quantities:

| Metric | Component | Median m | Lower-side step a | Upper-side step b |
|---|---|---:|---:|---:|
| Cases | L1 | 0.255 | 0.010 | 0.004 |
| Cases | L2 | 0.140 | 0.006 | 0.005 |
| Cases | L3 | 0.075 | 0.005 | 0.006 |
| Cases | L4 | 0.040 | 0.004 | 0.006 |
| Cases | T | 0.060 | 0.005 | 0.009 |
| Deaths | L1 | 0.240 | 0.010 | 0.003 |
| Deaths | L2 | 0.175 | 0.006 | 0.004 |
| Deaths | L3 | 0.115 | 0.005 | 0.006 |
| Deaths | L4 | 0.065 | 0.004 | 0.006 |
| Deaths | T | 0.075 | 0.005 | 0.011 |

**Judgment calls:** retaining the median allocations reflects persistence of the reporting constraints and the absence of cohort evidence that would justify updating the prior. The larger death U and slower recovery reflect retrospective death attribution. The lower-side slopes allow appreciably faster completeness while retaining positive late fractions; the upper-side slopes put most additional uncertainty into later reporting, reflecting access and reconciliation delays. There is no evidence to estimate these individual slopes. A uniform rank and piecewise-linear responses provide a transparent, manually reproducible uncertainty specification, rather than implying likelihood-based calibration.

Within a metric, all five late components share the same rank: they are perfectly positively rank-dependent, while on-time reporting is negatively rank-dependent. Upper ranks mean more missing-at-close events and a larger proportion of them in the long tail. This assumption makes quantiles add in this particular model, although they do not generally add. It restricts uncertainty: it omits scenarios that merely move a large backlog between adjacent weeks at fixed U, and therefore can understate uncertainty about the individual arrival week. No cross-metric dependence is estimated or needed for these marginal outputs; independent ranks can be used across metrics.

Summing the primitive coefficients by hand gives the complete coefficient table for the remaining CSV rows:

| Metric | Quantity | m | a | b |
|---|---|---:|---:|---:|
| Cases | U | 0.570 | 0.030 | 0.030 |
| Cases | S1 | 0.315 | 0.020 | 0.026 |
| Cases | S2 | 0.175 | 0.014 | 0.021 |
| Cases | S3 | 0.100 | 0.009 | 0.015 |
| Cases | S4 | 0.060 | 0.005 | 0.009 |
| Deaths | U | 0.670 | 0.030 | 0.030 |
| Deaths | S1 | 0.430 | 0.020 | 0.027 |
| Deaths | S2 | 0.255 | 0.014 | 0.023 |
| Deaths | S3 | 0.140 | 0.009 | 0.017 |
| Deaths | S4 | 0.075 | 0.005 | 0.011 |

For example, case U has lower slope 0.010 + 0.006 + 0.005 + 0.004 + 0.005 = **0.030**, and upper slope 0.004 + 0.005 + 0.006 + 0.006 + 0.009 = **0.030**. Death S2 has median 0.115 + 0.065 + 0.075 = **0.255**, lower slope 0.005 + 0.004 + 0.005 = **0.014**, and upper slope 0.006 + 0.006 + 0.011 = **0.023**.

The CSV quantile columns, in their exact order, correspond to:

| Columns | Percentiles p × 100 | z |
|---|---|---|
| lo90, lo80, lo70, lo60, lo50, lo40, lo30, lo20, lo10 | 5, 10, 15, 20, 25, 30, 35, 40, 45 | −9, −8, −7, −6, −5, −4, −3, −2, −1 |
| median | 50 | 0 |
| hi10, hi20, hi30, hi40, hi50, hi60, hi70, hi80, hi90 | 55, 60, 65, 70, 75, 80, 85, 90, 95 | 1, 2, 3, 4, 5, 6, 7, 8, 9 |

Each CSV numeric cell is thus obtained by one multiplication and addition from these tables. All component functions are increasing in p, so evaluation at each p really is the corresponding marginal quantile. Examples: case L4 lo90 = 0.040 − 9 × 0.004 = **0.004**; case S2 hi50 = 0.175 + 5 × 0.021 = **0.280**; death S1 hi90 = 0.430 + 9 × 0.027 = **0.673**; death U lo90 = 0.670 − 9 × 0.030 = **0.400**. All coefficients produce exact three-decimal output on the requested grid, without rounding error.

### Representative coherent paths and median recovery

| Metric / rank | U | L1 | L2 | L3 | L4 | T |
|---|---:|---:|---:|---:|---:|---:|
| Cases, p = 0.05 | 0.300 | 0.165 | 0.086 | 0.030 | 0.004 | 0.015 |
| Cases, p = 0.50 | 0.570 | 0.255 | 0.140 | 0.075 | 0.040 | 0.060 |
| Cases, p = 0.95 | 0.840 | 0.291 | 0.185 | 0.129 | 0.094 | 0.141 |
| Deaths, p = 0.05 | 0.400 | 0.150 | 0.121 | 0.070 | 0.029 | 0.030 |
| Deaths, p = 0.50 | 0.670 | 0.240 | 0.175 | 0.115 | 0.065 | 0.075 |
| Deaths, p = 0.95 | 0.940 | 0.267 | 0.211 | 0.169 | 0.119 | 0.174 |

Median arithmetic:

- Cases: 0.255 + 0.140 + 0.075 + 0.040 + 0.060 = **0.570**. Successive subtraction gives S1 = **0.315**, S2 = **0.175**, S3 = **0.100**, S4 = **0.060**.
- Deaths: 0.240 + 0.175 + 0.115 + 0.065 + 0.075 = **0.670**. Successive subtraction gives S1 = **0.430**, S2 = **0.255**, S3 = **0.140**, S4 = **0.075**.

By week +2, the median recovered late fraction is **0.395** for cases and **0.415** for deaths. Relative to the initially missing fraction this is 0.395 / 0.570 ≈ **69.3%** and 0.415 / 0.670 ≈ **61.9%**. By week +4 the recovered shares are 0.510 / 0.570 ≈ **89.5%** and 0.595 / 0.670 ≈ **88.8%**. Residuals of 0.060 and 0.075 of the eventual cohorts arrive after four weeks.

## Conditional count scale, for context only

Absolute cohort sizes cannot be identified from this dataset. A deliberately conditional illustration assumes approximately stationary occurrence incidence and reporting over this short interval, so a seven-day report flow is a rough eventual occurrence-cohort scale. This assumption is questionable given the recent declines and possible old backfill; the following is not a separately estimated cohort size or a future count forecast.

The six-day flows scaled mechanically are **334 × 7 / 6 = 2,338 / 6 = 389.667 cases**, rounded to **390**, and **169 × 7 / 6 = 1,183 / 6 = 197.167 deaths**, rounded to **197**. These round numbers are assumed eventual cohort sizes for the illustration, not observed on-time counts. In particular, I do not divide the mixed report flow by 1 − U.

| Median quantity | Cases if eventual cohort = 390 | Deaths if eventual cohort = 197 |
|---|---:|---:|
| Missing at close | 390 × 0.570 = 222.300 | 197 × 0.670 = 131.990 |
| Late +1 | 390 × 0.255 = 99.450 | 197 × 0.240 = 47.280 |
| Late +2 | 390 × 0.140 = 54.600 | 197 × 0.175 = 34.475 |
| Late +3 | 390 × 0.075 = 29.250 | 197 × 0.115 = 22.655 |
| Late +4 | 390 × 0.040 = 15.600 | 197 × 0.065 = 12.805 |
| After +4 | 390 × 0.060 = 23.400 | 197 × 0.075 = 14.775 |

Case late counts sum as 99.450 + 54.600 + 29.250 + 15.600 + 23.400 = **222.300**; death late counts sum as 47.280 + 34.475 + 22.655 + 12.805 + 14.775 = **131.990**. If the actual eventual cohorts differ, every illustrative count scales proportionally while the CSV fractions stay unchanged. The cumulative anchors are not multiplied by these fractions.

## Manual self-check and limits

- The CSV contains **18 data rows**, nine for cases and nine for deaths: U at 0, four L rows, and four S rows. The header matches the requested 27 fields, including all 19 quantile columns. Dates and horizon signs follow the requested convention; every fraction is written with three decimal places.
- Over the full scenario support z in [−10,10], case U ranges from **0.270 to 0.870** and death U from **0.370 to 0.970**. The smallest primitive component is case L4 at z = −10: 0.040 − 10 × 0.004 = **0**. All other primitives are nonnegative. Thus on-time fractions and all reported quantities are in [0,1], including unreported tails outside the displayed 90% intervals.
- U is defined as the sum of all late masses. Each Sk is a suffix sum of those same nonnegative masses. The required identities therefore hold on every scenario, not merely approximately at the medians. For this rank-dependent construction they also hold at each displayed quantile.
- Positive coefficient slopes give ascending quantiles within each CSV row. Nonnegative Lk ensures U ≥ S1 ≥ S2 ≥ S3 ≥ S4 for every scenario and every quantile. Endpoint examples are cases **0.300 ≥ 0.135 ≥ 0.049 ≥ 0.019 ≥ 0.015** and deaths **0.940 ≥ 0.673 ≥ 0.462 ≥ 0.293 ≥ 0.174**.
- The principal limitations are absent occurrence/report linkage, incomplete Sunday coverage, lack of frozen revision vintages, uncertain incidence trend, and the deliberately simple dependence model. The intervals are subjective central scenario intervals, not validated frequentist coverage or a data-fitted posterior. Evidence supports broad uncertainty and slower death attribution; it does not establish the exact central fractions or distinguish all sources of delay.

Deliverable: `forecasts/future_underreporting/2026-09-29.csv`.
