# DRC reported confirmed counts — 3 November 2026

## Scope and eligible evidence

The pipeline contract sets forecast_date to **2026-11-03** and the information cutoff to **2026-11-03T00:50:55Z**. The targets are DRC reported confirmed cases and reported confirmed deaths, separately, as defined by `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths` in `data/processed/DRC_numerical_data_daily.csv`. Suspected counts are excluded. This artifact forecasts reported counts only; it does not estimate infections, under-ascertainment, spillover, or a date of curve-shape change.

All arithmetic, scenario sums, quantile ordering, and validation were performed by hand. Tools were used only to discover, search, select, read, and write repository content. No calculation scripts, numerical code, internet, or Git commands were used. Only population-level surveillance and response findings inform the forecast; biological and clinical implementation material is excluded.

Directory listings identified the consolidated `*_summary.json` files as the latest summaries: NPI modified 3 November at 00:34, pharma at 00:37, spread at 00:41, and context at 00:46. Older dated run-output alternatives are from September. Modification times identify the latest files, while report-history publication dates establish eligibility. The selected latest findings below were published on 1 November, before the cutoff. A search found no report-history dates from 2–30 November in these consolidated files. No undated finding or later information is needed for the forecast.

Files actually read and evidence used:

- `data/processed/DRC_numerical_data_daily.csv`: the national series was read through its final row, 31 October. All observed national case/death counts and differences in this document derive from this file.
- `data/processed/DRC_numerical_data_daily_metadata.json`: the latest fallback identifies INSP report 170, reporting day 31 October, with 10,467 confirmed cases and 5,103 confirmed deaths, agreeing with the reference CSV. Component-series metadata ends on 29 October at 10,351 cases and 5,026 deaths; these agree with that day's CSV values and are older observations, not competing anchors. The top-level `checked_at` is stale and is not used as publication evidence.
- `data/context-summaries/context_summary.json`: selected security/access and community-behavior entries. An Africa CDC record published 1 November describes continuing threats to North Kivu surveillance sites, an incident at Maboya during 29–30 October, and the continuing closure of Butuhe. An INSP record for 31 October, published 1 November, describes continuing traveller refusals in Tshopo. These support uncertain response reach and reporting continuity; no local count is added to the national series.
- `data/spread-summaries/spread_summary.json`: the DRC national entry has status `active`, last confirmed-case date 31 October, and an INSP report-history entry published 1 November (`2026-10-31_INSP_report.pdf`). Its recent narrative describes continued domestic notifications and no newly affected health zone on 31 October. This supports ongoing activity without identifying a national turning point. Other countries do not enter this count forecast.
- `data/npi-summaries/npi_summary.json`: the contact-follow-up record reports **31,621 of 36,517 contacts, 86.6%**, followed on 31 October, with INSP publication on 1 November. These are response-coverage figures, not national case/death target counts. Substantial but incomplete and geographically uneven follow-up supports both possible response benefits and continued uncertainty.
- `data/pharma-summaries/pharma_summary.json`: selected recent population-level vaccination findings. For 31 October, published 1 November, Beni reports cumulative vaccination of **1,000 of 7,105 targeted PPL personnel, 14.1%**. An Ituri finding for the same day reports continuing vaccination and continuing research on effectiveness against Bundibugyo disease. Recent Tshopo facility coverage is heterogeneous; a separate 31 October entry describes reduced use of vaccination services without specifying products or populations. These are targeted or service-level findings, not evidence of national effective coverage or a quantified national mortality effect. The nonspecific vaccination-service entry is not treated as Ebola vaccination coverage.
- `reasoning/2026-10-27_numbers-forecast.md` and `prior_forecasts/numbers/2026-10-27.csv`: the mounted prior method and values were read. Sources and older forecasts mentioned inside that prior reasoning were not independently read in this run and are not treated as fresh evidence.

No conflicting national confirmed total was identified in the selected contextual evidence. The national CSV remains authoritative. The national spread record and summary report histories establish publication of the anchor reporting day before cutoff; no assumption about publication on the reporting day itself is needed.

## Anchor and intervals

The latest eligible date with either target is **2026-10-31**. Both values are present: **10,467 confirmed cases** and **5,103 confirmed deaths**. These are fixed anchors on every predictive path. Missing November observations are not zero reports and are not carried forward as observed totals.

| Horizon | Sunday target | days_from_anchor | New-count interval, inclusive | Length |
| --- | --- | ---: | --- | ---: |
| +1 | 2026-11-08 | 8 | 1–8 November | 8 days |
| +2 | 2026-11-15 | 15 | 9–15 November | 7 days |
| +3 | 2026-11-22 | 22 | 16–22 November | 7 days |
| +4 | 2026-11-29 | 29 | 23–29 November | 7 days |

These are the first four Sundays strictly after Tuesday 3 November. Hand date arithmetic: from 31 October to 8 November is **8 days**; then 8 + 7 = **15**, 15 + 7 = **22**, and 22 + 7 = **29**. The bridge includes the unreported days before issuance, not just the days after issuance. Later days_from_anchor values describe cumulative offsets, while later new rows each cover seven days.

## Recent dynamics and reporting artifacts

The following observed values are from the national CSV.

| Date | Confirmed cases | Confirmed deaths |
| --- | ---: | ---: |
| 2026-10-10 | 8978 | 4336 |
| 2026-10-17 | 9455 | 4561 |
| 2026-10-24 | 9964 | 4841 |
| 2026-10-25 | 10060 | 4887 |
| 2026-10-26 | 10141 | 4928 |
| 2026-10-27 | 10193 | 4960 |
| 2026-10-28 | 10274 | 4992 |
| 2026-10-29 | 10351 | 5026 |
| 2026-10-30 | 10414 | missing |
| 2026-10-31 | 10467 | 5103 |

Use complete Saturday-to-Saturday windows so that the latest reports enter without inventing a Sunday endpoint:

- Cases: 9,455 - 8,978 = **477**; 9,964 - 9,455 = **509**; 10,467 - 9,964 = **503**.
- Deaths: 4,561 - 4,336 = **225**; 4,841 - 4,561 = **280**; 5,103 - 4,841 = **262**.
- Case changes: (509 - 477) / 477 = 32 / 477, approximately **+6.7%**; then (503 - 509) / 509 = -6 / 509, approximately **-1.2%**.
- Death changes: (280 - 225) / 225 = 55 / 225, approximately **+24.4%**; then (262 - 280) / 280 = -18 / 280, approximately **-6.4%**.

The latest case week is nearly unchanged; deaths have eased from the preceding elevated week but remain above the earlier week. These short reporting windows do not justify either sustained exponential growth or a forced decline.

Daily case additions for 25–31 October are **96, 81, 52, 81, 77, 63, 53**: each is the difference of adjacent displayed totals. Their hand sum is 96 + 81 = 177; + 52 = 229; + 81 = 310; + 77 = 387; + 63 = 450; + 53 = **503**. There is no single dominant case dump in this week, although report dates do not identify occurrence dates.

Death additions for 25–29 October are **46, 41, 32, 32, 34**. The 30 October death field is blank, so 5,103 - 5,026 = **77** is a **two-day** addition for 30–31 October, not a one-day spike. Hand sum: 46 + 41 = 87; + 32 = 119; + 32 = 151; + 34 = 185; + 77 = **262**. No daily allocation of that 77 is imputed. Earlier blanks on 7–8 October likewise are missing reports, not zeros. Missing latest dates, gaps within the series, and access constraints motivate uncertainty about reporting timing and catch-up.

The selected evidence does not identify a current national backlog size, a reporting-delay distribution, or a nationwide increase in ascertainment. Consequently no fixed backlog or ascertainment correction is added. Right-truncation could make recent reports understate eventual counts attributed to the same period; the target remains future reported totals, not corrected incidence.

For scale only, latest death-to-case report additions are 262 / 503, approximately **52.1%**, versus 280 / 509, approximately **55.0%**, in the preceding week. Different case and death reporting delays prevent interpretation as cohort fatality probabilities. Deaths receive their own level estimate and uncertainty grid.

## Comparison with the mounted prior

The prior forecast's first target, **1 November**, has passed in calendar time, but the current reference series ends on **31 October**. Thus no passed prior horizon has an observed exact endpoint. No completed-horizon forecast error, coverage score, or scoring-rule value can defensibly be calculated. The other prior targets have not yet passed as of issuance.

The prior anchor was **24 October: 9,964 cases and 4,841 deaths**. Its first interval covered eight days through 1 November, with new medians **570 cases and 300 deaths**, and cumulative medians **10,534 and 5,141**. Seven days of that interval are now observed: **503 cases and 262 deaths**. They are 570 - 503 = **67 cases** and 300 - 262 = **38 deaths** below the full-interval medians, with one day still unobserved. Equivalently, current totals are 10,467 - 10,534 = **-67** and 5,103 - 5,141 = **-38** relative to those future medians; these are partial-interval comparisons, not endpoint errors.

As a rough level check only, uniformly apportioning the prior eight-day medians to seven days gives 570 x 7 / 8 = 3,990 / 8 = **498.75 cases** and 300 x 7 / 8 = 2,100 / 8 = **262.5 deaths**. Observed differences from these prorated benchmarks are 503 - 498.75 = **+4.25 cases**, and 262 - 262.5 = **-0.5 deaths**. This suggests the prior central reporting levels remain useful; the prorating is not an observed endpoint or a scored predictive quantile.

Fresh smoothing below moves the weekly case median from **500 to 510** and the death median from **260 to 270**. I retain broad asymmetric uncertainty because no exact target is available to establish empirical coverage or justify narrowing. The numerical grid is newly elicited. I also allow reporting-timing variation throughout the scenario distribution by reversing neighboring ranks in the second interval, rather than only exchanging the two central ranks used in the prior. This dependence choice is an explicit modeling judgment, not a measured revision from the partial comparison.

## Central levels and uncertainty judgments

The level estimate weights the most recent complete week twice as much as the previous week. This recency weight is a smoothing judgment, not a fitted parameter.

- Cases: (2 x 503 + 509) / 3 = (1,006 + 509) / 3 = 1,515 / 3 = **505 per week**. Round to the nearest ten, with the halfway value upward, to obtain **510**.
- Deaths: (2 x 262 + 280) / 3 = (524 + 280) / 3 = 804 / 3 = **268 per week**, rounded to **270**.
- Eight-day bridge: 510 x 8 / 7 = 4,080 / 7 = **582.86**, approximately, rounded to **580 cases**; 270 x 8 / 7 = 2,160 / 7 = **308.57**, approximately, rounded to **310 deaths**.
- Later seven-day marginal medians remain **510 cases** and **270 deaths**. Their ratio, 270 / 510 = 9 / 17, approximately **52.9%**, is only a consistency check against recent reported increments.

A stable central reporting level reflects the near-flat latest case week and the easing death week. Uncertainty about trends is carried by divergent paths rather than an imposed turning date. Non-pharmaceutical coverage is substantial enough to permit reductions within the four-week window, but incomplete follow-up, geographical heterogeneity, and access constraints prevent assigning a guaranteed national effect. Better reporting can also raise reported counts despite response benefits.

The pharmaceutical findings demonstrate activity and targeted coverage, but they do not supply national effective coverage, an identified outbreak-specific effectiveness estimate, or a quantitative national death reduction for this forecast window. Local benefits are possible within the window and are represented in the lower paths; no separate national percentage reduction is defensible. This avoids both assuming zero possible benefit and assigning an unsupported deterministic benefit. Existing effects already present in the surveillance trend are not subtracted again.

Calibration is judgmental: short-window variation, missing reports, uneven response reach, and the partial prior level check inform the width, but repeated-sample coverage has not been established. The data are too thin to estimate reliable intervention coefficients, death-reporting lags, tail probabilities, or a backlog distribution. The finite scenario distribution below is a transparent approximation, with no claim of empirical calibration guarantees.

The central spread and tails are direct elicited inputs. Case +1 Q25/Q75 are **470/770** around median 580; death +1 Q25/Q75 are **250/450** around median 310. At +4 these become **280/980** around 510 cases and **135/595** around 270 deaths, reflecting growing uncertainty about the reporting rate. Case +1 Q5/Q95 of **300/1,120** are approximately **52%/193%** of the median; death +1 **140/770** are approximately **45%/248%**. These deliberately exceed ordinary independent daily count noise. Death tails are relatively broader because outcome reporting adds unresolved timing uncertainty.

Every intermediate input in the tables below is also an explicit judgment: narrow spacing near the center, larger right-tail spacing, declining low paths, and increasing high paths. The exact spacing is not estimated by an unreported calculation. All twenty paths are specified, including marginal support above the CSV's Q95; ties can put a cumulative Q95 at the maximum. Finite support, coarse probability resolution, and strong dependence are limitations of the hand-built approximation.

## One joint predictive distribution and hand running sums

Select one scenario r from **1 through 20**, each with probability **1/20 = 5%**, jointly for both metrics and all four intervals. Each row below is one full path. N1–N4 are reported additions in the specified intervals. Define **S1 = N1; S2 = N1 + N2; S3 = S2 + N3; S4 = S3 + N4**. A metric's cumulative path is always its anchor plus Sh.

N1, N3, and N4 increase with r. N2 uses neighboring reversed ranks: rows 1/2, 3/4, ..., 19/20 each exchange their marginal N2 order. Within each neighboring pair, one path reports somewhat more in the bridge and less in the second interval, while the other shifts reports in the opposite direction. Across pairs, shared low or high reporting levels persist. This imposes strong positive dependence with limited timing variation, not independence or fully identical ranks. Pairing the metrics by the same r also represents positive case/death association without deriving one target mechanically from the other.

The N columns are the complete elicited inputs. All S columns are their hand running sums. They are already in non-decreasing order, including ties in S2.

| r | Cases N1 | N2 | N3 | N4 | S2 | S3 | S4 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 300 | 270 | 160 | 100 | 570 | 730 | 830 |
| 2 | 360 | 220 | 210 | 150 | 580 | 790 | 940 |
| 3 | 400 | 350 | 250 | 200 | 750 | 1000 | 1200 |
| 4 | 440 | 310 | 290 | 240 | 750 | 1040 | 1280 |
| 5 | 470 | 410 | 330 | 280 | 880 | 1210 | 1490 |
| 6 | 500 | 380 | 360 | 320 | 880 | 1240 | 1560 |
| 7 | 520 | 455 | 390 | 360 | 975 | 1365 | 1725 |
| 8 | 540 | 435 | 430 | 410 | 975 | 1405 | 1815 |
| 9 | 560 | 510 | 470 | 460 | 1070 | 1540 | 2000 |
| 10 | 580 | 490 | 510 | 510 | 1070 | 1580 | 2090 |
| 11 | 610 | 575 | 560 | 570 | 1185 | 1745 | 2315 |
| 12 | 640 | 545 | 620 | 650 | 1185 | 1805 | 2455 |
| 13 | 680 | 670 | 690 | 740 | 1350 | 2040 | 2780 |
| 14 | 720 | 630 | 770 | 850 | 1350 | 2120 | 2970 |
| 15 | 770 | 810 | 860 | 980 | 1580 | 2440 | 3420 |
| 16 | 830 | 750 | 970 | 1130 | 1580 | 2550 | 3680 |
| 17 | 900 | 1010 | 1110 | 1320 | 1910 | 3020 | 4340 |
| 18 | 990 | 920 | 1290 | 1560 | 1910 | 3200 | 4760 |
| 19 | 1120 | 1500 | 1530 | 1900 | 2620 | 4150 | 6050 |
| 20 | 1420 | 1210 | 1950 | 2450 | 2630 | 4580 | 7030 |

| r | Deaths N1 | N2 | N3 | N4 | S2 | S3 | S4 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 140 | 125 | 60 | 30 | 265 | 325 | 355 |
| 2 | 180 | 90 | 85 | 55 | 270 | 355 | 410 |
| 3 | 205 | 175 | 110 | 80 | 380 | 490 | 570 |
| 4 | 230 | 150 | 135 | 105 | 380 | 515 | 620 |
| 5 | 250 | 210 | 160 | 135 | 460 | 620 | 755 |
| 6 | 265 | 195 | 185 | 160 | 460 | 645 | 805 |
| 7 | 280 | 240 | 210 | 185 | 520 | 730 | 915 |
| 8 | 290 | 230 | 235 | 220 | 520 | 755 | 975 |
| 9 | 300 | 270 | 250 | 245 | 570 | 820 | 1065 |
| 10 | 310 | 260 | 270 | 270 | 570 | 840 | 1110 |
| 11 | 330 | 315 | 300 | 315 | 645 | 945 | 1260 |
| 12 | 350 | 295 | 335 | 365 | 645 | 980 | 1345 |
| 13 | 380 | 380 | 380 | 425 | 760 | 1140 | 1565 |
| 14 | 415 | 345 | 435 | 500 | 760 | 1195 | 1695 |
| 15 | 450 | 475 | 505 | 595 | 925 | 1430 | 2025 |
| 16 | 500 | 425 | 595 | 720 | 925 | 1520 | 2240 |
| 17 | 560 | 640 | 715 | 885 | 1200 | 1915 | 2800 |
| 18 | 650 | 550 | 875 | 1110 | 1200 | 2075 | 3185 |
| 19 | 770 | 1080 | 1100 | 1430 | 1850 | 2950 | 4380 |
| 20 | 1050 | 800 | 1500 | 1970 | 1850 | 3350 | 5320 |

All increments are non-negative, and cumulative deaths remain below cumulative cases on every paired path. Reporting levels and changes are uncertain across paths; no deterministic turning point is imposed.

## Mapping every CSV value to the distribution

Use the lower inverse CDF: Q(p) is the smallest value whose cumulative probability is at least p. For twenty equally probable paths, Q5, Q10, ..., Q95 are sorted positions **1, 2, ..., 19**. The median is sorted position **10**, not the average of positions 10 and 11. Discreteness and ties mean inclusive intervals may contain more than nominal probability.

| CSV column | lo90 | lo80 | lo70 | lo60 | lo50 | lo40 | lo30 | lo20 | lo10 | median | hi10 | hi20 | hi30 | hi40 | hi50 | hi60 | hi70 | hi80 | hi90 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Percentile | 5 | 10 | 15 | 20 | 25 | 30 | 35 | 40 | 45 | 50 | 55 | 60 | 65 | 70 | 75 | 80 | 85 | 90 | 95 |
| Sorted position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |

For new +1, +3, and +4, take rows 1–19 of the respective N column. For new +2, sort N2 by exchanging each neighboring pair back; its Q95 is row 20's N2 (**1,210 cases; 800 deaths**), while row 19's larger N2 belongs to the uppermost 5%. For cumulative +1, add **10,467** or **5,103** to rows 1–19 of N1. For cumulative +2, +3, and +4, add the appropriate anchor to rows 1–19 of the already sorted S2, S3, and S4 columns. These are exhaustive instructions for all **16 x 19 = 304** quantile fields. No interpolation or further rounding is applied. The date table defines every label and offset.

Worked hand calculations:

- Case scenario 10: 580 + 490 = **1,070**; + 510 = **1,580**; + 510 = **2,090**. Adding 10,467 produces cumulative medians **11,047; 11,537; 12,047; 12,557**. Summing the marginal new medians instead gives 580 + 510 + 510 + 510 = **2,110**, not 2,090.
- Death scenario 10: 310 + 260 = **570**; + 270 = **840**; + 270 = **1,110**. Adding 5,103 produces cumulative medians **5,413; 5,673; 5,943; 6,213**. The marginal new medians sum to 310 + 270 + 270 + 270 = **1,120**, not 1,110.
- Case scenario 7: 520 + 455 = **975**; + 390 = **1,365**; + 360 = **1,725**. Thus cumulative +2/+3/+4 lo30 are 10,467 + 975 = **11,442**; + 1,365 = **11,832**; + 1,725 = **12,192**. Here each addition is to the fixed anchor, not to the preceding cumulative total.
- Death scenario 14: 415 + 345 = **760**; + 435 = **1,195**; + 500 = **1,695**. The corresponding cumulative hi40 values are 5,103 + 760 = **5,863**; + 1,195 = **6,298**; + 1,695 = **6,798**.
- Case +4 Q5: 300 + 270 = 570; + 160 = 730; + 100 = **830**; 10,467 + 830 = **11,297**. Q95: 1,120 + 1,500 = 2,620; + 1,530 = 4,150; + 1,900 = **6,050**; 10,467 + 6,050 = **16,517**.
- Death +4 Q5: 140 + 125 = 265; + 60 = 325; + 30 = **355**; 5,103 + 355 = **5,458**. Q95: 770 + 1,080 = 1,850; + 1,100 = 2,950; + 1,430 = **4,380**; 5,103 + 4,380 = **9,483**.
- At +1 every cumulative quantile equals anchor plus matching new quantile exactly. Examples: case lo50 = 10,467 + 470 = **10,937**; case hi90 = 10,467 + 1,120 = **11,587**; death lo50 = 5,103 + 250 = **5,353**; death hi90 = 5,103 + 770 = **5,873**. The same single addition applies to every other +1 entry.

Quantiles beyond +1 were obtained from sums of paths, not sums of marginal quantiles. Neighboring-rank reversals make this distinction material in the center and tails. For example, case +2 Q5 is anchor + 300 + 270, whereas the sum of the two marginal Q5 increments would be 300 + 220.

## Widths and manual self-check

Central 90% new-count widths, by horizon:

- Cases: 1,120 - 300 = **820**; 1,210 - 220 = **990**; 1,530 - 160 = **1,370**; 1,900 - 100 = **1,800**.
- Deaths: 770 - 140 = **630**; 800 - 90 = **710**; 1,100 - 60 = **1,040**; 1,430 - 30 = **1,400**.

The eight-day bridge raises +1 totals and absolute uncertainty relative to an otherwise comparable seven-day interval. Later new intervals are seven days but widen with increasing lead time. Cumulative widths increase because persistent reporting-rate uncertainty does not average away:

- Cases: **820**; 2,620 - 570 = **2,050**; 4,150 - 730 = **3,420**; 6,050 - 830 = **5,220**.
- Deaths: **630**; 1,850 - 265 = **1,585**; 2,950 - 325 = **2,625**; 4,380 - 355 = **4,025**.

Files are `forecasts/numbers/2026-11-03.csv` and `reasoning/2026-11-03_numbers-forecast.md`. Discovery found no same-date artifact, so no rerun suffix was needed; the mounted prior remains unchanged.

Manual checks: **2 metrics x 2 types x 4 horizons = 16 rows**; the header matches the requested header; each row has nineteen quantile entries, all non-negative integers ordered from Q5 to Q95. Labels are DRC, cases/deaths, new/cumulative, +1 through +4. Scenario running sums and fixed-anchor additions were checked against the CSV. All cumulative quantiles are at least their anchor and non-decreasing across horizons because every path has non-negative increments. Every +1 cumulative quantile is exactly the anchor plus matching +1 new quantile. New +1 covers eight days and subsequent new rows cover seven days. No computational validation was run.

These are exact marginal quantiles of the stated finite joint distribution, whose probabilities and input values are judgmentally elicited. Missing exact prior endpoints prevent an empirical calibration assessment. The principal limitations are uncertain reporting delays, unquantified national intervention effects, coarse finite scenarios, and strong assumed dependence; none is resolved by inserting unobserved counts into the anchor.
