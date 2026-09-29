# DRC occurrence-week reporting-delay nowcast, 29 September 2026

The median fraction still unreported at the end of the week ending 27 September is **0.240 for cases (central 90% interval 0.096–0.510)** and **0.300 for deaths (0.111–0.651)**. These are subjective, population-level reporting-delay scenarios conditional on eventual confirmed reporting. They are not fitted or empirically calibrated delay estimates. Never-reported events are excluded from every denominator and from the residual tail.

## Frame, cutoff, and sources actually read

The runtime contract fixes forecast date **2026-09-29** and information cutoff **2026-09-29T08:48:40Z**. The latest Sunday on or before that date is **2026-09-27**. The target cohort comprises symptom onsets, or deaths by date of death, during **21–27 September inclusive**, conditional on eventual reporting as confirmed. Cases and deaths are separate occurrence cohorts; no case-to-death timing calculation is made.

The reference series ends **2026-09-26**, with **8,067 cumulative confirmed cases and 3,901 cumulative confirmed deaths**. This is the shared anchor date, with those metric-specific anchor values. Horizon 0 closes on 27 September; +1, +2, +3, and +4 close on **4, 11, 18, and 25 October**, respectively. The unobserved Sunday is inside the cohort week. No report after the cutoff is used.

Repository inputs inspected:

- `data/processed/DRC_numerical_data_daily.csv`: read the full numerical series; authoritative for every observed case/death count below. It contains calendar-date cumulative totals, not linked onset/death-date reporting triangles.
- `data/processed/DRC_numerical_data_daily_metadata.json`: read the endpoint, combined-source/fallback information, and same-date source-conflict records. Both confirmed endpoints agree with the reference series. The metadata's top-level `checked_at` remains 17 July despite September endpoints, so it cannot independently authenticate September publication timing. I rely on the supplied frozen-data contract and dated records, all dated before the cutoff, rather than that stale field. Exact within-day publication times are unavailable.
- `data/processed/outdated_INSP_reports.csv`: read the supersession registry. A 22 September report was replaced on 25 September at 07:44:26.534458 UTC, before the cutoff. The registry supplies no old/new numerical differences, so this is provenance evidence, not a measured backfill amount.
- `reasoning/2026-09-22_future-underreporting.md`: latest mounted prior reasoning, read as a weak prior and critically reassessed.
- `prior_forecasts/future_underreporting/2026-09-22.csv`: latest mounted prior forecast, read for its DRC predictions. Its other-country rows do not enter this DRC-only result.

Directory discovery found no newer DRC numerical series, no occurrence-date revision triangle, and no mounted epidemiological narrative or raw report files under `data/`. Metadata URLs and referenced raw paths were not fetched. Source use was confined to aggregate surveillance and provenance; no operational biological or clinical material was used. All arithmetic and output values were worked out manually; tools only listed/read files and wrote literal text. No calculation script, statistical software, or internet was used.

## Reporting dynamics and manual arithmetic

Latest daily publication-date additions, obtained by subtracting successive reference-series cumulative totals:

| Date | Cases | Deaths |
| --- | ---: | ---: |
| 21 September | 7,773 − 7,733 = 40 | 3,759 − 3,732 = 27 |
| 22 September | 7,820 − 7,773 = 47 | 3,779 − 3,759 = 20 |
| 23 September | 7,890 − 7,820 = 70 | 3,799 − 3,779 = 20 |
| 24 September | 7,946 − 7,890 = 56 | 3,833 − 3,799 = 34 |
| 25 September | 7,989 − 7,946 = 43 | 3,852 − 3,833 = 19 |
| 26 September | 8,067 − 7,989 = 78 | 3,901 − 3,852 = 49 |

The six available target-week dates therefore add **334 cases and 169 deaths**: `8,067 − 7,733 = 334`, also `40 + 47 + 70 + 56 + 43 + 78 = 334`; `3,901 − 3,732 = 169`, also `27 + 20 + 20 + 34 + 19 + 49 = 169`.

The matched six dates of the preceding week, 14–19 September, add `7,672 − 7,258 = 414` cases and `3,699 − 3,510 = 189` deaths. Matched publication ratios are `334 / 414 ≈ 0.807` and `169 / 189 ≈ 0.894`. The complete week ending 20 September adds `7,733 − 7,258 = 475` cases and `3,732 − 3,510 = 222` deaths. The complete week ending 13 September adds `7,258 − 6,686 = 572` and `3,510 − 3,226 = 284`; the week ending 6 September adds `6,686 − 6,100 = 586` and `3,226 − 2,950 = 276`.

Thus publication totals have declined over recent weeks. This is compatible with lower incidence, changing reporting, or both. It does **not** identify the current occurrence cohort's missing fraction. The last daily increases of 78 and 49 are elevated relative to the preceding date but do not establish a backlog clearance. There is no zero reporting day among the six latest dates, nor a missing confirmed-death field there; the earlier 16 September death field remains blank.

An older, conspicuous batching signal is 22 July: `2,905 − 2,536 = 369` cases and `1,269 − 1,033 = 236` deaths. The following day's increases are `2,973 − 2,905 = 68` and `1,309 − 1,269 = 40`, giving adjacent-day ratios `369 / 68 ≈ 5.43` and `236 / 40 = 5.90`. Within the publication week ending 26 July, total increases are `3,262 − 2,423 = 839` cases and `1,437 − 967 = 470` deaths; the large day contributes `369 / 839 ≈ 44.0%` and `236 / 470 ≈ 50.2%` of those publication increments. These are publication-week totals, **not weekly incidence**. Neither the fraction of that jump actually attributable to backlog nor the ages of those reports can be recovered. It supports allowing batching uncertainty; it does not measure a three- or four-week delay.

Source conflicts matter for provenance. The metadata records 8 August alternative values of 4,209 cases and 1,916 deaths versus preferred values of **4,294 and 1,960**, which the processed series uses. On 25 August, the alternative death value is 2,755 versus the processed/preferred **2,744**. These same-date source conflicts are not occurrence-cohort revisions. I use the processed values and do not reinterpret source reconciliation as delayed reporting.

### What cannot be assessed

The mounted evidence does not provide an explicit incomplete-epidemiological-week flag, onset-to-report or death-to-report linkage, measured recent backlog size or age, testing volume trends, turnaround measurements, or quantified effects of inaccessible areas. Suspected/in-isolation totals are not converted into a confirmation backlog. A fast one-to-two-week component and a longer attribution tail are therefore epidemiological judgments, not observed turnaround facts. Testing scale-up could simultaneously accelerate reporting and surface older events, but its direction or magnitude cannot be assessed here.

The series stops one day before the target Sunday and three calendar dates before issue date. This is **repository endpoint truncation**, distinct from an event not being reported by Sunday. I neither add 1/7 to the missing fraction nor label all events on the absent date unreported. Occurrences late in a calendar week naturally have less time for same-week reporting, but their distribution within this week is unknown.

## Comparison with the mounted prior and changes

The 22 September forecast concerned the week ending 20 September, anchored on 19 September. Its DRC headline medians were 0.240 for cases and 0.300 for deaths; +1 medians were 0.110 and 0.130, and +4 residual medians were both 0.038. Its 90% headline intervals were 0.110–0.430 and 0.135–0.520.

The current series preserves the prior reasoning's cited 19 September anchor values (7,672 and 3,699), 13 September values (7,258 and 3,510), and 6 September values (6,686 and 3,226). There is no measured revision to those cited totals. The newly visible 20 September row adds `7,733 − 7,672 = 61` cases and `3,732 − 3,699 = 33` deaths, completing publication-week additions from 414 to 475 and from 189 to 222. These are additions on a previously unavailable calendar date, not observed late reports from that occurrence cohort. The following six dates add 334 and 169, but cannot be partitioned between the old cohort, the new cohort, and still older events. Even the old cohort's +1 reporting week lacks its final Sunday in the repository. Consequently no realized late fraction or calibration score can be calculated, and there is no evidence that the prior delay forecast was either confirmed or refuted.

I retain the prior headline centers as weak starting judgments because the new aggregate data cannot justify a directional update to cohort completeness. This is an explicit persistence judgment, not an estimate derived from the publication ratios. I rebuild the allocation and the entire uncertainty distribution: case +1…+4 medians become `(0.110, 0.060, 0.030, 0.015)` with residual 0.025; death medians become `(0.120, 0.080, 0.045, 0.025)` with residual 0.030. Modest concentration of the central scenario within four weeks reflects regular recent publication, while shifting death weight away from +1 reflects uncertain retrospective attribution. Neither adjustment is empirically calibrated; broad high-delay scenarios retain substantially larger tails.

The former reasoning called a missing Sunday evidence for a greater true missing fraction and treated the residual as potentially bridging permanent undercount. Neither interpretation is carried forward. This forecast conditions strictly on eventual reporting. The former claim that more than half of DRC missing events arrived in +1 was inconsistent with its own medians: `0.110 / 0.240 ≈ 45.8%` and `0.130 / 0.300 ≈ 43.3%`. Here, fractions are explicitly distinguished between the whole cohort and the initially missing subset. The former independently supplied marginal intervals also did not specify a joint scenario model; this output does.

## Joint delay scenarios and all-value derivation

Let `L1…L4` be fractions of the **eventual confirmed occurrence cohort** reported during the four later reporting weeks, and let `R` be the fraction reported sometime after +4. Define `U = L1 + L2 + L3 + L4 + R`, and the same-week fraction as `1 − U`. For each scenario, `S1 = L2 + L3 + L4 + R`, `S2 = L3 + L4 + R`, `S3 = L4 + R`, and `S4 = R`. The CSV reports U, the four L values, and the four S values. The tail R is entirely recoverable; its timing beyond four weeks is left unspecified.

I construct a continuous family of coherent scenarios by linear interpolation between three hand-chosen vectors. The rank `p` is uniform on [0,1]. Interpolate from the low endpoint to the median for ranks 0 to 0.5, then from the median to the high endpoint for ranks 0.5 to 1. These are subjective uncertainty ranks, not proportions of people assigned a scenario.

| Metric / scenario rank | Same-week | L1 | L2 | L3 | L4 | R | U |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Cases, p=0 | 0.920 | 0.050 | 0.010 | 0.010 | 0.005 | 0.005 | 0.080 |
| Cases, p=0.5 | 0.760 | 0.110 | 0.060 | 0.030 | 0.015 | 0.025 | 0.240 |
| Cases, p=1 | 0.460 | 0.170 | 0.130 | 0.090 | 0.055 | 0.095 | 0.540 |
| Deaths, p=0 | 0.910 | 0.050 | 0.030 | 0.005 | 0.005 | 0.000 | 0.090 |
| Deaths, p=0.5 | 0.700 | 0.120 | 0.080 | 0.045 | 0.025 | 0.030 | 0.300 |
| Deaths, p=1 | 0.310 | 0.180 | 0.160 | 0.125 | 0.095 | 0.130 | 0.690 |

Endpoint choices deliberately span relatively prompt surveillance and materially delayed attribution. Their numerical values are judgments, not fitted parameters. Larger upper than lower spreads reflect the inability of smooth publication totals to rule out hidden older backlog. Deaths have a larger same-week deficit and more upper-tail uncertainty because retrospective attribution can lag case reporting; that difference is general epidemiological judgment, not a measured outbreak-specific lag. The observed batching and unresolved source/cutoff provenance support wide uncertainty without identifying its exact width.

All five delayed components increase together with rank. This is perfect positive rank dependence within a metric; using a common rank across metrics is a convenient, unvalidated shared reporting-pressure assumption that does not alter their marginal CSVs. As total missingness grows, the conditional proportion recovered promptly tends to fall: for example, case L1/U is `0.050 / 0.080 = 62.5%` at the low endpoint, `0.110 / 0.240 ≈ 45.8%` centrally, and `0.170 / 0.540 ≈ 31.5%` at the high endpoint. The model does not cover every possible trade-off between reporting weeks; that dependence restriction is a limitation, chosen for transparent hand construction.

Every output quantile follows this compact hand-arithmetic table. Let `m` be the median, `d−` the decrease for each five-percentile step below the median, and `d+` the increase for each five-percentile step above it:

| Metric | Quantity | Horizon | m | d− | d+ |
| --- | --- | --- | ---: | ---: | ---: |
| cases | unreported_this_week | 0 | 0.240 | 0.016 | 0.030 |
| cases | late_report_fraction | +1 | 0.110 | 0.006 | 0.006 |
| cases | late_report_fraction | +2 | 0.060 | 0.005 | 0.007 |
| cases | late_report_fraction | +3 | 0.030 | 0.002 | 0.006 |
| cases | late_report_fraction | +4 | 0.015 | 0.001 | 0.004 |
| cases | still_unreported_fraction | +1 | 0.130 | 0.010 | 0.024 |
| cases | still_unreported_fraction | +2 | 0.070 | 0.005 | 0.017 |
| cases | still_unreported_fraction | +3 | 0.040 | 0.003 | 0.011 |
| cases | still_unreported_fraction | +4 | 0.025 | 0.002 | 0.007 |
| deaths | unreported_this_week | 0 | 0.300 | 0.021 | 0.039 |
| deaths | late_report_fraction | +1 | 0.120 | 0.007 | 0.006 |
| deaths | late_report_fraction | +2 | 0.080 | 0.005 | 0.008 |
| deaths | late_report_fraction | +3 | 0.045 | 0.004 | 0.008 |
| deaths | late_report_fraction | +4 | 0.025 | 0.002 | 0.007 |
| deaths | still_unreported_fraction | +1 | 0.180 | 0.014 | 0.033 |
| deaths | still_unreported_fraction | +2 | 0.100 | 0.009 | 0.025 |
| deaths | still_unreported_fraction | +3 | 0.055 | 0.005 | 0.017 |
| deaths | still_unreported_fraction | +4 | 0.030 | 0.003 | 0.010 |

For X = 10,20,…,90, **loX = m − (X/10)d−** and **hiX = m + (X/10)d+**. Thus the CSV's numerical columns are exactly `m−9d−, m−8d−, …, m−d−, m, m+d+, …, m+9d+`, corresponding to percentiles 5,10,…,95. This rule and the table specify every one of the 19 quantiles in each of the 18 rows, with no additional rounding beyond the displayed exact thousandths.

The increments themselves come from the scenario endpoints: for case L2, `(0.060 − 0.010)/10 = 0.005` and `(0.130 − 0.060)/10 = 0.007`. Derived U and S increments are sums of their component increments: case U d− is `0.006 + 0.005 + 0.002 + 0.001 + 0.002 = 0.016`; d+ is `0.006 + 0.007 + 0.006 + 0.004 + 0.007 = 0.030`. Death U d− is `0.007 + 0.005 + 0.004 + 0.002 + 0.003 = 0.021`; d+ is `0.006 + 0.008 + 0.008 + 0.007 + 0.010 = 0.039`. Subtract each preceding L increment to obtain the S increments in the table.

Worked quantile examples: case U lo90 is `0.240 − 9×0.016 = 0.096`, hi90 is `0.240 + 9×0.030 = 0.510`; death U lo90 is `0.300 − 9×0.021 = 0.111`, hi90 is `0.300 + 9×0.039 = 0.651`. Case L2 lo50 is `0.060 − 5×0.005 = 0.035`, hi50 is `0.060 + 5×0.007 = 0.095`. Death S3 lo30 is `0.055 − 3×0.005 = 0.040`, hi30 is `0.055 + 3×0.017 = 0.106`.

Because all delayed components and their sums are monotone functions of the same rank, their reported quantiles correspond to the same scenarios. Additivity at matching quantiles happens to hold exactly here; it is a consequence of this specific dependence assumption, not a general property of quantiles.

### Median timing and conservation

Cases: `0.110 + 0.060 + 0.030 + 0.015 + 0.025 = 0.240`. Successive subtraction gives `S1 = 0.240 − 0.110 = 0.130`, `S2 = 0.130 − 0.060 = 0.070`, `S3 = 0.070 − 0.030 = 0.040`, and `S4 = 0.040 − 0.015 = 0.025`.

Deaths: `0.120 + 0.080 + 0.045 + 0.025 + 0.030 = 0.300`. Successive subtraction gives `S1 = 0.180`, `S2 = 0.100`, `S3 = 0.055`, and `S4 = 0.030`.

Of initially missing cases, `(0.110 + 0.060)/0.240 = 0.170/0.240 ≈ 70.8%` arrive by +2 and `0.215/0.240 ≈ 89.6%` by +4. Corresponding death fractions are `0.200/0.300 ≈ 66.7%` and `0.270/0.300 = 90.0%`. Fractions of the entire eventual cohort still outstanding after four weeks are 0.025 and 0.030, with 90% intervals 0.007–0.088 and 0.003–0.120. These are very late reports, never permanent undercount.

## Implied counts for context, not a count forecast

For any eventual cohort sizes Nc and Nd, multiply the case fractions by Nc and the death fractions by Nd. Per **1,000 eventual confirmed cases**, the median implies 760 same-week reports, 240 initially missing, incremental late reports of **110, 60, 30, 15**, and **25** after +4. Per **1,000 eventual confirmed deaths**, it implies 700 same-week reports, 300 initially missing, incremental late reports of **120, 80, 45, 25**, and **30** after +4. These normalized counts require no assumption that publication-date additions equal onset/death-date cohorts.

For a rough illustration tied to the observed publication scale only, suppose the six-day increments of 334 and 169 were the target cohort's full same-week reports. Then `Nc = 334/(1−0.240) = 334/0.760 ≈ 439.5` and `Nd = 169/0.700 ≈ 241.4`. This would imply about `439.5×0.240 = 105.48` initially late cases, with `(439.5×0.110, ×0.060, ×0.030, ×0.015, ×0.025) = (48.345, 26.370, 13.185, 6.5925, 10.9875)`, or approximately **48, 26, 13, 7, and 11**. Deaths would imply `241.4×0.300 = 72.42`, allocated `(28.968, 19.312, 10.863, 6.035, 7.242)`, or approximately **29, 19, 11, 6, and 7**.

That supposition is unverified and generally unsuitable for estimating actual cohort sizes: the numerator includes reports of older events, omits the unobserved Sunday, and has no occurrence linkage. These products are dimensional illustrations only, not estimated outbreak counts or additional forecast outputs. The cumulative anchors 8,067 and 3,901 are not multiplied by the weekly fractions.

## Manual self-check and limitations

The file `forecasts/future_underreporting/2026-09-29.csv` has the exact requested 27-column header and **18 data rows**, comprising 1 U, 4 L, and 4 S rows for each of two DRC metrics. All fractions are written to three decimal places. The output path was unused, so no rerun suffix was needed. The supporting reasoning path is `reasoning/2026-09-29_future-underreporting.md`.

Hand endpoint checks: low-rank case delayed components sum `0.050 + 0.010 + 0.010 + 0.005 + 0.005 = 0.080`; high-rank components sum `0.170 + 0.130 + 0.090 + 0.055 + 0.095 = 0.540`. Death endpoints sum `0.050 + 0.030 + 0.005 + 0.005 + 0.000 = 0.090` and `0.180 + 0.160 + 0.125 + 0.095 + 0.130 = 0.690`. Adding the corresponding on-time fractions gives one. Linear interpolation preserves these identities on every scenario.

At the 5th percentile, case conservation is `0.056 + 0.015 + 0.012 + 0.006 + 0.007 = 0.096`; at the 95th, `0.164 + 0.123 + 0.084 + 0.051 + 0.088 = 0.510`. Death equivalents are `0.057 + 0.035 + 0.009 + 0.007 + 0.003 = 0.111` and `0.174 + 0.152 + 0.117 + 0.088 + 0.120 = 0.651`.

Every component is nonnegative and every U is at most 0.690 over the full scenario family, so all reported fractions lie in [0,1]. All table increments are positive, proving ascending percentile order. Since `U−S1=L1`, `S1−S2=L2`, `S2−S3=L3`, and `S3−S4=L4` are nonnegative at every rank, S is non-increasing with horizon and bounded by U at every reported quantile. Median conservation is exact. The printed quantiles were manually checked against the median/step table; no computational validator was run.

The main limitation is non-identifiability: publication-date totals alone cannot estimate an occurrence-date reporting-delay distribution, separate declining incidence from incomplete reporting, or score the earlier forecast. The explicit subjective scenarios, broad intervals, unknown within-week occurrence pattern, and restricted dependence should accompany any downstream use. This deliverable is a reporting-delay/backfill nowcast among eventually reported confirmed cases and deaths of the latest occurrence week, not a four-week count forecast and not an estimate of never-reported infections or deaths.
