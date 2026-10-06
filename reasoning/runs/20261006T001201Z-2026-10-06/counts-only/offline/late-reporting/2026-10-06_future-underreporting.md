# DRC reporting-delay nowcast issued 6 October 2026

For the occurrence week ending **4 October**, the median fraction not reported by that Sunday is **0.240 for cases**, with central 90% interval **0.096–0.564**, and **0.300 for deaths**, with interval **0.111–0.705**. These are judgment-based uncertainty distributions conditional on eventual reporting as confirmed. Aggregate report-date totals do not identify occurrence-to-report delays; the intervals are not fitted or empirically calibrated confidence intervals. Never-reported events are excluded throughout.

## Frame and sources

The runtime contract and `run-context.json` specify forecast date **2026-10-06** and shared issue time **2026-10-06T14:39:38Z**. `bundle-metadata.json` gives that same availability time and identifies the counts-only setting. The latest Sunday on or before the forecast date is **2026-10-04**. The cohort is symptom onsets during **28 September–4 October**, or deaths by date of death during those dates, that will eventually be reported as confirmed. These are separate occurrence cohorts, not a case-to-death progression model.

The reference series ends on **2026-10-02**, with **8,442 cumulative confirmed cases** and **4,080 cumulative confirmed deaths**. Both fields are present, so this is the common anchor date and these are the metric-specific anchors. Horizon 0 ends 4 October; horizons +1 through +4 end **11 October, 18 October, 25 October, and 1 November**. Each horizon date equals its reporting-week ending. Missing 3–4 October rows are not zero reports.

Repository files actually read:

- `data/processed/DRC_numerical_data_daily.csv`: the full aggregate series, authoritative for observed case/death counts and all differences below.
- `data/processed/DRC_numerical_data_daily_metadata.json`: endpoint records, fallback information, and source-conflict entries. Its confirmed endpoints agree with the series. The top-level `checked_at` is still 17 July, despite October endpoints, and cannot authenticate later publication dates. I rely on the frozen bundle contract for availability at issue; precise original publication times are not supplied.
- `data/processed/outdated_INSP_reports.csv`: the supersession registry, including replacement of an October 1 report on **October 4 at 14:35:43.819021 UTC**, before issue. It contains no old/new numerical revision amounts.
- `reasoning/2026-09-29_future-underreporting.md`: latest mounted prior reasoning, critically read as a prior rather than treated as observations.
- `prior_forecasts/future_underreporting/2026-09-29.csv`: mounted previous forecast, used for comparison.
- `run-context.json` and `bundle-metadata.json`: runtime and frozen-data provenance.

Directory discovery found only processed aggregate data under `data/`, no onset/death-date reporting triangle, no historical series snapshots, and no mounted narrative reports. Referenced URLs and raw paths were not fetched. No internet, biological or clinical procedures, or operational source material was used. All calculations below and CSV entries were worked out by hand; tools only discovered/read files and wrote literal text. No code computed forecasts, intermediate quantities, or checks. No existing October 6 deliverables were found, so no rerun suffix is needed.

## Latest reporting signal and hand arithmetic

Daily additions in the five observed dates of the current occurrence week are report-date differences, not occurrence counts:

| Report date | Cases | Deaths |
| --- | ---: | ---: |
| September 28 | 8,171 − 8,116 = 55 | 3,954 − 3,924 = 30 |
| September 29 | 8,224 − 8,171 = 53 | 3,982 − 3,954 = 28 |
| September 30 | 8,300 − 8,224 = 76 | 4,018 − 3,982 = 36 |
| October 1 | 8,376 − 8,300 = 76 | 4,042 − 4,018 = 24 |
| October 2 | 8,442 − 8,376 = 66 | 4,080 − 4,042 = 38 |

Five-day totals are `55 + 53 + 76 + 76 + 66 = 326 = 8,442 − 8,116` cases and `30 + 28 + 36 + 24 + 38 = 156 = 4,080 − 3,924` deaths. The preceding Monday–Friday, September 21–25, adds `7,989 − 7,733 = 256` and `3,852 − 3,732 = 120`. Matched-period ratios are `326/256 = 1 + 70/256 ≈ 1.273` and `156/120 = 1.300`. These increases could reflect incidence, catch-up, or both. They do not establish a current backlog dump or identify its age.

Complete publication-week additions are:

| Week ending | Cases | Deaths |
| --- | ---: | ---: |
| September 13 | 7,258 − 6,686 = 572 | 3,510 − 3,226 = 284 |
| September 20 | 7,733 − 7,258 = 475 | 3,732 − 3,510 = 222 |
| September 27 | 8,116 − 7,733 = 383 | 3,924 − 3,732 = 192 |

The earlier decline followed by a larger matched five-day increment is insufficient to distinguish epidemic change from reporting change. No completed publication week ending October 4 is available. There is no missing case/death field or zero daily increment on the five latest observed dates.

An older batching signal remains visible: July 22 adds `2,905 − 2,536 = 369` cases and `1,269 − 1,033 = 236` deaths. The July 26 publication week adds `3,262 − 2,423 = 839` and `1,437 − 967 = 470`. Thus the large day contributes `369/839 ≈ 0.440` of that week's case additions and `236/470 ≈ 0.502` of death additions. This is evidence compatible with batching, not a measured backlog clearance: neither the share actually delayed nor the dates of occurrence can be recovered. The denominator here is publication-week additions, not weekly incidence. This old event supports allowing substantial uncertainty but cannot determine October's delay shape.

Source disagreements are handled using the processed reference series. Metadata lists August 8 alternatives of 4,209 cases and 1,916 deaths versus preferred/processed 4,294 and 1,960; August 25 alternative deaths of 2,755 versus preferred/processed 2,744. For October 1, it lists parser values of 4 cases and 2 deaths versus retained values of **8,376 and 4,042**. The latter discrepancy is a source/field interpretation conflict, not evidence of thousands of new backfilled events. The October report supersession provides no quantifiable cohort revision. None of these conflicts is converted into a reporting-delay fraction.

## What can and cannot be inferred

The two-day gap between anchor and Sunday is repository endpoint truncation. It does not establish the fraction actually unreported by Sunday; I do not add 2/7 to the missing fraction or assume all weekend events were late. Late-week occurrences have less opportunity to appear during the same week, but their distribution within this week is unknown. The issue date is four calendar days after the anchor, and no later observation is invented.

The permitted evidence supplies no explicit incomplete-epi-week flag, linked onset-to-report or death-to-report gaps, quantified recent backlog age/size, measured turnaround, testing-volume or scale-up trend, or measured effect of insecure/inaccessible areas. Suspected or in-isolation counts do not measure confirmed-cohort backfill and are not used as a backlog. A one-to-two-week catch-up component, a smaller three-to-four-week component, and a longer death-attribution tail are epidemiological judgments. Testing scale-up could both speed reporting and bring in older events, but its presence and contribution here cannot be assessed.

## Prior forecast comparison and explicit update

The September 29 forecast targeted September 21–27, anchored on September 26 at **8,067 cases and 3,901 deaths**. Its U medians were 0.240 and 0.300, with 90% intervals 0.096–0.510 and 0.111–0.651. Its +1 late fractions were 0.110 and 0.120; its +4 residual medians were 0.025 and 0.030.

The cited September 26 totals are unchanged in the current series. The newly available September 27 row adds `8,116 − 8,067 = 49` cases and `3,924 − 3,901 = 23` deaths. The prior's six-day publication totals therefore become `334 + 49 = 383` and `169 + 23 = 192`. These are reports on a previously missing date, not measured retrospective additions to that occurrence cohort. The subsequent five days add the 326 and 156 above, but there is no basis to assign them among the prior cohort, the current cohort, and older events. Even the prior cohort's +1 reporting week lacks its final two dates. Consequently its realized U, L1, and remaining fractions cannot be calculated or scored.

The prior reasoning described September 16's death field as blank; the current reference series has **3,605**. This is consistent with a field becoming available since that description, but the old full series is not mounted. It supplies no occurrence linkage or amount of death-date backfill. I use the current series and do not count the filled cumulative field as a new death cohort. Other shared totals cited in the prior's recent-week arithmetic agree with those used here; that limited comparison is not a full revision audit.

I retain the central U and component allocation after reassessing the new increments: regular recent publication is compatible with a substantial prompt component, and neither the increase nor the source conflict measures a directional change in cohort completeness. This is persistence of a weak prior, not empirical validation. I retain the lower endpoints, but widen the high-delay endpoint by **0.060 of each eventual cohort**, allocating **0.010 to week +3, 0.020 to week +4, and 0.030 after +4**. Thus the upper endpoints for total missingness rise from 0.540 to 0.600 for cases and 0.690 to 0.750 for deaths.

That widening is an explicitly subjective uncertainty allowance: the current bundle misses two closing days rather than the prior's one and has an unresolved latest-week source conflict, while the expected opportunity to validate the previous delay forecast did not yield occurrence-linked evidence. These facts weaken inference; they do not demonstrate longer delays. The precise extra six percentage points and their allocation are judgment calls, not estimated revisions or a formula tied to the missing days. No extra mass is added to the median. Keeping the prior upper endpoints would also be defensible; readers should not interpret this sensitivity choice as measured deterioration.

## Coherent joint scenarios and derivation of every CSV value

Let L1–L4 be incremental shares reported in the four subsequent weeks, R the share reported sometime after +4, U the share unreported by the target Sunday, and Sk the share still unreported after week +k. Every scenario satisfies:

`U = L1 + L2 + L3 + L4 + R`; same-week share `= 1 − U`.

`S1 = L2 + L3 + L4 + R`, `S2 = L3 + L4 + R`, `S3 = L4 + R`, `S4 = R`.

R is entirely eventually reported. Its timing beyond four weeks is unspecified, and it contains no permanent undercount.

Use a latent uncertainty rank p uniformly distributed on [0,1]. Linearly interpolate each delayed component between the low and central vectors for p from 0 to 0.5, then between central and high vectors for p from 0.5 to 1. These ranks represent uncertainty over population fractions, not event-level probabilities of belonging to a scenario.

| Metric / rank | Same-week | L1 | L2 | L3 | L4 | R | U |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| cases, 0 | 0.920 | 0.050 | 0.010 | 0.010 | 0.005 | 0.005 | 0.080 |
| cases, 0.5 | 0.760 | 0.110 | 0.060 | 0.030 | 0.015 | 0.025 | 0.240 |
| cases, 1 | 0.400 | 0.170 | 0.130 | 0.100 | 0.075 | 0.125 | 0.600 |
| deaths, 0 | 0.910 | 0.050 | 0.030 | 0.005 | 0.005 | 0.000 | 0.090 |
| deaths, 0.5 | 0.700 | 0.120 | 0.080 | 0.045 | 0.025 | 0.030 | 0.300 |
| deaths, 1 | 0.250 | 0.180 | 0.160 | 0.135 | 0.115 | 0.160 | 0.750 |

Endpoint magnitudes are judgments. The low endpoint allows relatively prompt reporting; the center puts most missing reports in the next two weeks; the high endpoint allows substantial delayed attribution. Deaths receive a larger deficit and heavier late tail because retrospective attribution may take longer, a general epidemiological consideration rather than a measured difference in this outbreak. The old batching signal and weak current observability support broad upper uncertainty, without identifying these specific numbers.

Within each metric the five late components have perfect positive rank dependence. A shared rank across metrics may be used for the joint scenario interpretation; the marginal output is unchanged. Larger U coincides with a smaller fraction of missing reports arriving promptly: case L1/U is `0.050/0.080 = 0.625` at the low endpoint, `0.110/0.240 ≈ 0.458` centrally, and `0.170/0.600 ≈ 0.283` at the high endpoint. This construction omits alternative trade-offs between reporting weeks and is a substantive dependence assumption.

For every CSV row, define m as its median, d− as its decrement per five-percentile step below the median, and d+ as its increment per five-percentile step above. The following table, derived by summing/subtracting scenario components, specifies every output value:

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

The numeric CSV columns are, in order, `m−9d−, m−8d−, …, m−d−, m, m+d+, …, m+9d+`, the 5th, 10th, …, 95th percentiles. Equivalently, for X=10,20,…,90, `loX = m − (X/10)d−` and `hiX = m + (X/10)d+`. Thus lo10/hi10 are the 45th/55th percentiles, and lo90/hi90 are the 5th/95th. Every number is an exact thousandth under this construction; no rounding adjustment is required.

Hand derivations: case L3 has `d− = (0.030−0.010)/10 = 0.002` and `d+ = (0.100−0.030)/10 = 0.007`; death R has `d− = (0.030−0)/10 = 0.003` and `d+ = (0.160−0.030)/10 = 0.013`. Case U steps are `0.006+0.005+0.002+0.001+0.002 = 0.016` and `0.006+0.007+0.007+0.006+0.010 = 0.036`. Death U steps are `0.007+0.005+0.004+0.002+0.003 = 0.021` and `0.006+0.008+0.009+0.009+0.013 = 0.045`. Removing each successive L step gives the S steps in the table.

Examples spanning the interval labels: case U lo90 is `0.240−9×0.016 = 0.096`; hi90 is `0.240+9×0.036 = 0.564`. Death U lo90 is `0.300−9×0.021 = 0.111`; hi90 is `0.300+9×0.045 = 0.705`. Case L2 lo50/hi50 are `0.060−5×0.005 = 0.035` and `0.060+5×0.007 = 0.095`. Death S3 lo30/hi30 are `0.055−3×0.005 = 0.040` and `0.055+3×0.022 = 0.121`.

All component functions and their sums increase with p, so matching marginal quantiles happen to refer to the same joint scenario. Quantile additivity therefore holds exactly in this particular model; it is not assumed to hold for general marginal quantiles.

## Median recovery and implied count context

For cases, `0.110+0.060+0.030+0.015+0.025 = 0.240`; successive remaining fractions are `0.240−0.110 = 0.130`, `0.130−0.060 = 0.070`, `0.070−0.030 = 0.040`, and `0.040−0.015 = 0.025`. For deaths, `0.120+0.080+0.045+0.025+0.030 = 0.300`; successive remaining fractions are `0.180, 0.100, 0.055, 0.030`.

Among the initially missing reports, cases recover `(0.110+0.060)/0.240 = 0.170/0.240 ≈ 70.8%` within two weeks and `0.215/0.240 ≈ 89.6%` within four. Deaths recover `0.200/0.300 ≈ 66.7%` within two weeks and `0.270/0.300 = 90.0%` within four. The fraction of the whole eventual cohort arriving after four weeks is 0.025 for cases (90% interval 0.007–0.115) and 0.030 for deaths (0.003–0.147).

Actual occurrence-cohort sizes Nc and Nd cannot be recovered from these aggregate data. For any supplied Nc or Nd, the implied late counts are their products with the respective fractions. A transparent count context is therefore **per 1,000 eventual confirmed events**, not an inferred outbreak count:

| Metric | Same-week | Initially missing | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| cases | 760 | 240 | 110 | 60 | 30 | 15 | 25 |
| deaths | 700 | 300 | 120 | 80 | 45 | 25 | 30 |

These are hand multiplications, for example `1,000×0.110 = 110`, `1,000×0.025 = 25`, and `1,000×0.300 = 300`. Initial missing-count 90% intervals per 1,000 are 96–564 for cases and 111–705 for deaths. I do not multiply the cumulative anchors by weekly delay fractions or infer Nc as `326/(1−U)`: the 326 reports mix occurrence cohorts and omit the weekend. This avoids the prior reasoning's illustrative but unverified substitution of publication additions for same-cohort reports. Absolute late counts for the current cohort remain unidentified.

## Manual self-check

The CSV has the requested 27-column header: eight labels plus nineteen quantiles. There are eighteen data rows, with one U, four L, and four S rows for each metric. All rows use DRC, the common October 2 anchor, the October 4 current week, and the four horizon dates specified above. All fractions have three decimal places.

At low and high ranks, case component sums are `0.050+0.010+0.010+0.005+0.005 = 0.080` and `0.170+0.130+0.100+0.075+0.125 = 0.600`. Death sums are `0.050+0.030+0.005+0.005+0 = 0.090` and `0.180+0.160+0.135+0.115+0.160 = 0.750`. Each plus its same-week fraction is one. Interpolation preserves these identities at every rank, including all reported quantiles.

At the 5th percentile, case delayed fractions sum `0.056+0.015+0.012+0.006+0.007 = 0.096`; death fractions sum `0.057+0.035+0.009+0.007+0.003 = 0.111`. At the 95th percentile, cases sum `0.164+0.123+0.093+0.069+0.115 = 0.564` and deaths sum `0.174+0.152+0.126+0.106+0.147 = 0.705`. The 95th-percentile S sequences are `0.400, 0.277, 0.184, 0.115` and `0.531, 0.379, 0.253, 0.147`, both decreasing and below their U values.

All component endpoints are nonnegative; total missingness never exceeds 0.750. Thus every output fraction lies in [0,1]. Positive quantile steps establish interval ordering. At every rank, `U−S1=L1`, `S1−S2=L2`, `S2−S3=L3`, and `S3−S4=L4` are nonnegative, proving the required horizon ordering for every reported percentile. Median conservation holds exactly. Literal rows were checked manually against the step table; no computational validator was run.

Files: `forecasts/future_underreporting/2026-10-06.csv` and `reasoning/2026-10-06_future-underreporting.md`. The main limitations are absence of occurrence-linked data, unknown within-week occurrence timing, unquantified source revisions, and the restrictive joint dependence assumption. This is a reporting-delay/backfill nowcast for the most recent occurrence week among eventually reported confirmed cases and deaths. It is not a four-week count forecast and does not estimate never-reported events.
