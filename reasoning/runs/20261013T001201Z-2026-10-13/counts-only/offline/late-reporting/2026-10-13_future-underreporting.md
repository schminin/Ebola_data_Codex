DRC reporting-delay nowcast, issued 13 October 2026

For the occurrence week ending 11 October, the estimated fraction unreported by that Sunday is 0.240 for cases (central 90% interval 0.096–0.564) and 0.300 for deaths (0.111–0.705). These are subjective population-level uncertainty distributions conditional on eventual reporting as confirmed. The aggregate surveillance series does not identify an occurrence-to-report delay distribution; the intervals are not empirically calibrated confidence intervals. Never-reported events are excluded.

The forecast date is 2026-10-13 and the information cutoff is 2026-10-13T00:38:29Z, as specified by the runtime contract and corroborated by `run-context.json` and `bundle-metadata.json`. The latest Sunday is 2026-10-11. Cases belong to the symptom-onset cohort of 5–11 October; deaths belong to the date-of-death cohort of 5–11 October. These are separate cohorts. The latest date with either confirmed cumulative field is 2026-10-10; both are present, giving anchors of 8,978 cases and 4,336 deaths. These cumulative anchors describe the observed series, not the cohort denominators.

Horizon 0 ends 11 October. The four subsequent reporting weeks end 18 October, 25 October, 1 November, and 8 November, respectively; these are also the horizon dates. The anchor precedes the current week ending by one day. No October 11 total is available, and absent fields or dates are not zero reports.

Sources actually read and used:

- `data/processed/DRC_numerical_data_daily.csv`: the complete reference series, authoritative for all outbreak counts and differences below.
- `data/processed/DRC_numerical_data_daily_metadata.json`: endpoint provenance and source disagreements, especially its October 10 fallback and conflict records. Its GitHub endpoint is October 9, while the fallback supplies October 10. Its top-level `checked_at` remains July 17 despite October entries, so it cannot independently establish original publication times.
- `data/processed/outdated_INSP_reports.csv`: report supersession registry. It records replacement of an October 1 report on October 4 at 14:35:43.819021 UTC, before this issue, but provides no numerical revision amounts.
- `reasoning/2026-10-06_future-underreporting.md`: the latest mounted prior reasoning, read as a prior and checked against the current series.
- `prior_forecasts/future_underreporting/2026-10-06.csv`: the mounted previous forecast for comparison.
- `run-context.json` and `bundle-metadata.json`: the current runtime date, cutoff, offline counts-only setting, and frozen availability time.

File discovery found aggregate processed data but no mounted narrative epidemiological reports, historical full-series snapshots, occurrence-date reporting triangle, or linked occurrence/report dates. Referenced raw files and URLs were not retrieved. Only the DRC counts and population-health metadata were used; no operational biological or clinical material was used. The frozen bundle contract supplies availability at cutoff; exact original publication timestamps are not available for every observation. No information beyond that bundle was introduced. No existing October 13 output was found, so no rerun suffix is required.

All arithmetic and quantile entries were worked out by hand. Tools only discovered/read files and wrote literal text; no script, calculator, or computational validator calculated a forecast or intermediate value.

The newest reporting increments, calculated from the reference series, are:

| Reporting interval | Case additions | Death additions |
| --- | ---: | ---: |
| October 5 | 8,665 − 8,603 = 62 | 4,178 − 4,148 = 30 |
| October 6 | 8,728 − 8,665 = 63 | 4,205 − 4,178 = 27 |
| October 7–9 combined | 8,914 − 8,728 = 186 | 4,315 − 4,205 = 110 |
| October 10 | 8,978 − 8,914 = 64 | 4,336 − 4,315 = 21 |
| October 5–10 total | 62 + 63 + 186 + 64 = 375 | 30 + 27 + 110 + 21 = 188 |

October 7 and 8 have blank confirmed case and death fields. The October 9 difference therefore spans three days; it is not evidence of a one-day dump. Its average is 186/3 = 62 cases and 110/3 ≈ 36.7 deaths per day, without identifying the daily allocation. Endpoint subtraction corroborates the six-day sums: 8,978 − 8,603 = 375 and 4,336 − 4,148 = 188.

For the preceding Monday–Saturday, September 28–October 3, the additions are 8,544 − 8,116 = 428 cases and 4,114 − 3,924 = 190 deaths. The matched six-day ratios are 375/428 = 1 − 53/428 ≈ 0.876 and 188/190 = 1 − 2/190 ≈ 0.989. Thus case reporting additions are about 12.4% lower and death additions about 1.1% lower. These are publication-period changes, not changes in occurrence incidence or direct estimates of reporting completeness.

The recent complete Sunday-to-Sunday publication increments are:

| Week ending | Cases | Deaths |
| --- | ---: | ---: |
| September 13 | 7,258 − 6,686 = 572 | 3,510 − 3,226 = 284 |
| September 20 | 7,733 − 7,258 = 475 | 3,732 − 3,510 = 222 |
| September 27 | 8,116 − 7,733 = 383 | 3,924 − 3,732 = 192 |
| October 4 | 8,603 − 8,116 = 487 | 4,148 − 3,924 = 224 |

The October 4 rebound and latest six-day easing admit several explanations, including changing incidence and reporting timing. Neither identifies a recent backlog's magnitude or age. I do not extrapolate a missing Sunday or use the six-day totals as an occurrence-cohort denominator.

An older concentration of reports supports allowing batching uncertainty: July 22 adds 2,905 − 2,536 = 369 cases and 1,269 − 1,033 = 236 deaths. The week ending July 26 adds 3,262 − 2,423 = 839 cases and 1,437 − 967 = 470 deaths. The large day accounts for 369/839 ≈ 0.440 and 236/470 ≈ 0.502 of those publication-week additions. These are not measured backlog fractions and the weekly denominators are not incidence by occurrence date. This old pattern does not determine October's delays.

Metadata records source disagreements. For October 1, 4, 5, and 6 it lists parser case/death values of 4/2, while retaining reference values of 8,376/4,042, 8,603/4,148, 8,665/4,178, and 8,728/4,205, respectively. These are source/field interpretation conflicts, not measured cohort revisions. Older conflicts include August 8 alternatives of 4,209 cases and 1,916 deaths versus reference 4,294 and 1,960, and August 25 alternative deaths of 2,755 versus reference 2,744. I use the processed reference throughout. Neither the conflicts nor the supersession registry supply a usable reporting-delay amount.

The observable truncation is a missing closing Sunday and two interior blank dates. Repository endpoint truncation does not say how many events were actually still unreported on Sunday; I do not add 1/7 to the missing fraction. No explicit incomplete-epidemiological-week flag, onset-to-report or death-to-report lag, quantified current backlog, aggregate turnaround estimate, testing-volume/scale-up trend, or measured effect of insecurity is supplied. Counts of suspected events or people in isolation are not interpreted as the eventual confirmed cohort's backlog. Testing scale-up could accelerate reporting and surface older events simultaneously, but the available evidence cannot assess either contribution. Within-week occurrence timing is also unknown.

The prior forecast targeted September 28–October 4, anchored on October 2 at 8,442 cases and 4,080 deaths. It gave U medians 0.240 and 0.300, 90% intervals 0.096–0.564 and 0.111–0.705, week +1 late fractions 0.110 and 0.120, and after-four-week fractions 0.025 and 0.030. Its anchor and the recent-week endpoint values it cites agree with the current reference series. This is a limited comparison of cited values, not a full historical revision audit.

The newly visible closing days of its target week add October 3: 8,544 − 8,442 = 102 cases and 4,114 − 4,080 = 34 deaths; October 4: 8,603 − 8,544 = 59 cases and 4,148 − 4,114 = 34 deaths. Its five-day publication totals consequently become 326 + 102 + 59 = 487 and 156 + 34 + 34 = 224. The newly visible weekend adds 161 cases and 68 deaths. Those are reports dated inside the prior target week, not evidence that this occurrence cohort acquired that many late reports.

The next six days add the 375 cases and 188 deaths above. Altogether, since the prior anchor, 8,978 − 8,442 = 536 = 161 + 375 cases and 4,336 − 4,080 = 256 = 68 + 188 deaths have appeared in the dated series. None can be assigned among prior, current, and older occurrence cohorts. The prior cohort's +1 week also lacks October 11. Its realized U, L1, and remaining fractions therefore cannot be scored, and no empirical calibration claim is possible.

After this comparison I retain the prior numerical scenario distribution, rather than interpreting either new totals or missing fields as a measured shift in delay. Dates and evidence are updated; median fractions, tail allocations, and interval widths are unchanged. The shorter endpoint gap alone is insufficient to narrow the uncertainty because interior fields are blank, further source conflicts are visible, and occurrence linkage remains absent. I also do not widen intervals automatically on each issue merely because validation remains unavailable. This persistence is an explicit judgment, not evidence that the prior was accurate.

The central scenario assigns 76% of eventual cases and 70% of eventual deaths to same-week reporting. Among the delayed shares, most are allocated to weeks +1 and +2, with smaller amounts in +3, +4, and beyond. The larger death deficit and tail reflect the general possibility of longer retrospective attribution; the repository does not measure that difference for this outbreak. The low scenarios allow prompt reporting and the high scenarios allow substantial prolonged backfill. These exact magnitudes and the split across weeks are judgments inherited from a weak prior after reassessment; recent reporting increments do not estimate them. The wide bounds reflect this lack of identification and the historic concentration of reports.

To make the output coherent, define L1–L4 as incremental fractions reported in the subsequent four weeks, R as the fraction reported after week +4, U as the fraction unreported at horizon 0, and Sk as the fraction still unreported at horizon +k. Every scenario obeys:

`U = L1 + L2 + L3 + L4 + R`; `same-week = 1 − U`.

`S1 = L2 + L3 + L4 + R`; `S2 = L3 + L4 + R`; `S3 = L4 + R`; `S4 = R`.

R consists entirely of eventual reports with unspecified timing beyond four weeks. It contains no permanent underreporting.

The scenario knots are:

| Metric / uncertainty rank p | Same-week | L1 | L2 | L3 | L4 | R | U |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| cases / 0 | 0.920 | 0.050 | 0.010 | 0.010 | 0.005 | 0.005 | 0.080 |
| cases / 0.5 | 0.760 | 0.110 | 0.060 | 0.030 | 0.015 | 0.025 | 0.240 |
| cases / 1 | 0.400 | 0.170 | 0.130 | 0.100 | 0.075 | 0.125 | 0.600 |
| deaths / 0 | 0.910 | 0.050 | 0.030 | 0.005 | 0.005 | 0.000 | 0.090 |
| deaths / 0.5 | 0.700 | 0.120 | 0.080 | 0.045 | 0.025 | 0.030 | 0.300 |
| deaths / 1 | 0.250 | 0.180 | 0.160 | 0.135 | 0.115 | 0.160 | 0.750 |

Let p be uniform on [0,1], with linear interpolation of each delayed component between successive knots. For any component x, below the median use x(p) = x(0) + 2p[x(0.5) − x(0)]; above it use x(p) = x(0.5) + (2p − 1)[x(1) − x(0.5)]. These are epistemic scenario ranks over population fractions, not individual-event delays.

All delayed components share p, giving perfect positive rank dependence within a metric. I use the same p across metrics for a complete joint interpretation, although cross-metric dependence does not affect the requested marginals. A larger deficit coincides with a smaller share of missing reports returning promptly: case L1/U is 0.050/0.080 = 0.625 at the low knot, 0.110/0.240 ≈ 0.458 at the median, and 0.170/0.600 ≈ 0.283 at the high knot. The model omits alternative scenarios that move mass between weeks while leaving U fixed. This restrictive dependence is a substantive uncertainty-model choice, not an observed relationship.

Every CSV quantile can be reconstructed from the following hand-derived table. Here m is the median, d− = [m − x(0)]/10, and d+ = [x(1) − m]/10. Each is the change per five-percentile step. U and S values follow by summing the delayed components defined above.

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

For X = 10,20,…,90, `loX = m − (X/10)d−` and `hiX = m + (X/10)d+`. Thus the nineteen numeric columns, in order, are m−9d− through m−d−, m, then m+d+ through m+9d+. These are the 5th, 10th, …, 95th percentiles. All are exact thousandths; no rounding adjustment is needed.

For example, case L3 has d− = (0.030 − 0.010)/10 = 0.002 and d+ = (0.100 − 0.030)/10 = 0.007. Death R has d− = (0.030 − 0)/10 = 0.003 and d+ = (0.160 − 0.030)/10 = 0.013. Summing component steps gives case U d− = 0.006 + 0.005 + 0.002 + 0.001 + 0.002 = 0.016 and d+ = 0.006 + 0.007 + 0.007 + 0.006 + 0.010 = 0.036. For death U these are 0.007 + 0.005 + 0.004 + 0.002 + 0.003 = 0.021 and 0.006 + 0.008 + 0.009 + 0.009 + 0.013 = 0.045. Successively removing the L1, L2, and L3 steps yields the S steps in the table.

Case U lo90 = 0.240 − 9×0.016 = 0.096 and hi90 = 0.240 + 9×0.036 = 0.564. Death U lo90 = 0.300 − 9×0.021 = 0.111 and hi90 = 0.300 + 9×0.045 = 0.705. Case L2 lo50/hi50 = 0.060 − 5×0.005 = 0.035 and 0.060 + 5×0.007 = 0.095. Death S3 lo30/hi30 = 0.055 − 3×0.005 = 0.040 and 0.055 + 3×0.022 = 0.121. These examples plus the step table specify every numeric cell without computation by code.

Since every delayed component is monotone in the shared p, a given percentile selects the same coherent scenario for all quantities. Quantiles therefore add exactly in this particular construction, including the medians; this property is not assumed for general marginal distributions.

Median case accounting is 0.110 + 0.060 + 0.030 + 0.015 + 0.025 = 0.240, leaving S1 = 0.240 − 0.110 = 0.130, S2 = 0.130 − 0.060 = 0.070, S3 = 0.070 − 0.030 = 0.040, and S4 = 0.040 − 0.015 = 0.025. Median death accounting is 0.120 + 0.080 + 0.045 + 0.025 + 0.030 = 0.300, leaving 0.180, 0.100, 0.055, and 0.030 in sequence.

At the central scenario, the share of initially missing case reports arriving within two weeks is (0.110 + 0.060)/0.240 = 0.170/0.240 ≈ 70.8%; within four weeks it is 0.215/0.240 ≈ 89.6%. For deaths these are 0.200/0.300 ≈ 66.7% and 0.270/0.300 = 90.0%. The residual after four weeks is 0.025 of the whole eventual case cohort (90% interval 0.007–0.115), and 0.030 of the death cohort (0.003–0.147).

For count context, let Nc and Nd denote the unknown eventual confirmed sizes of the current occurrence cohorts. Implied median late case counts are 0.110Nc, 0.060Nc, 0.030Nc, 0.015Nc, then 0.025Nc after +4; the death counterparts are 0.120Nd, 0.080Nd, 0.045Nd, 0.025Nd, then 0.030Nd. Actual Nc and Nd are not identifiable from publication totals. The following normalized example supplies transparent count context without asserting an outbreak cohort size:

| Per 1,000 eventually reported events | Same-week | Initially missing | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| cases | 760 | 240 | 110 | 60 | 30 | 15 | 25 |
| deaths | 700 | 300 | 120 | 80 | 45 | 25 | 30 |

These are direct hand multiplications by 1,000, e.g. 1,000×0.110 = 110 and 1,000×0.025 = 25. The initially missing count intervals per 1,000 are 96–564 cases and 111–705 deaths. Multiplying weekly delay fractions by the cumulative anchors would use the wrong denominator; dividing the 375/188 publication additions by same-week completeness would also mix occurrence cohorts and omit Sunday. Absolute current-cohort late counts therefore remain unidentified.

Manual self-check: the CSV header matches the requested eight label columns and nineteen quantile columns, for 27 columns. There are 18 rows: U once, L four times, and S four times for each of two metrics. All have forecast date October 13, anchor October 10, current week October 11, country DRC, and the horizon dates stated above. Every fraction is written to three decimal places.

At the low and high knots, case delayed sums are 0.050 + 0.010 + 0.010 + 0.005 + 0.005 = 0.080 and 0.170 + 0.130 + 0.100 + 0.075 + 0.125 = 0.600. Death sums are 0.050 + 0.030 + 0.005 + 0.005 + 0 = 0.090 and 0.180 + 0.160 + 0.135 + 0.115 + 0.160 = 0.750. Each plus its same-week share is one. Interpolation preserves all accounting identities.

At the 5th percentile, case delayed sums are 0.056 + 0.015 + 0.012 + 0.006 + 0.007 = 0.096; deaths are 0.057 + 0.035 + 0.009 + 0.007 + 0.003 = 0.111. At the 95th percentile, cases sum 0.164 + 0.123 + 0.093 + 0.069 + 0.115 = 0.564 and deaths sum 0.174 + 0.152 + 0.126 + 0.106 + 0.147 = 0.705. The 95th-percentile S sequences are 0.400, 0.277, 0.184, 0.115 for cases and 0.531, 0.379, 0.253, 0.147 for deaths.

All delayed endpoints are nonnegative and U never exceeds 0.750, so every output fraction lies in [0,1]. Every d− and d+ is positive, establishing the required quantile ordering. At every p, U−S1=L1, S1−S2=L2, S2−S3=L3, and S3−S4=L4 are nonnegative. This proves that all S quantiles decrease with horizon and remain below the corresponding U quantile. The literal CSV rows were checked manually against the step table and dates; no computational checks were run.

The main limitations are absence of occurrence linkage and cohort denominators, incomplete closing-week observations, uncertain source revisions, unmeasured delay drivers, and the restrictive dependence assumption. These estimates describe reporting-delay/backfill among the most recent week's eventually reported confirmed cases and deaths. They are not a four-week count forecast and exclude never-reported cases and deaths.

Outputs: `forecasts/future_underreporting/2026-10-13.csv` and `reasoning/2026-10-13_future-underreporting.md`.
