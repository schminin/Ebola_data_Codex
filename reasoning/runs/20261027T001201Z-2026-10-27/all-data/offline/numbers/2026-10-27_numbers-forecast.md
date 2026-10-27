# DRC reported confirmed counts — issued 2026-10-27

This forecast concerns population-level reported confirmed cases and reported confirmed deaths, as separate targets. All arithmetic, date differences, scenario sums, ordering and quantile extraction were done by hand. Tools were used only to discover, search, read and write files. No computational forecast code, calculator, simulation, internet access or Git commands were used. Evidence and output are limited to surveillance and high-level public-health findings; operational biological and clinical material is excluded.

## Frame and authoritative anchor

The pipeline runtime contract sets forecast_date to **2026-10-27** and the shared information cutoff to **2026-10-27T00:39:54Z**. A repository access date is not a publication date. The evidence used below was published by October 26, or is historical mobility evidence. Undated evidence with no identifiable eligible update is excluded from numerical judgments.

The reference file is `data/processed/DRC_numerical_data_daily.csv`. Only `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths` supply the targets. The last row is **2026-10-24**, with **9,964 confirmed cases and 4,841 confirmed deaths**. Both targets are present on that date, so it is the common anchor_date and no carry-forward between metrics is necessary. Suspected cases, suspected deaths and recovered cases are not added to either target.

`data/processed/DRC_numerical_data_daily_metadata.json`, its `insp_fallback` section, identifies the October 24 observation and the INSP report supplying it. Report histories in the current context and NPI summaries identify the October 24 report as published October 25, before cutoff. Metadata's upstream GitHub latest-value fields stop October 21 at 9,765 cases and 4,727 deaths; this is a coverage-date difference from the combined reference series, not a reason to replace the later anchor.

October 27 is Tuesday. The next four Sundays strictly after issue are November 1, 8, 15 and 22. Hand date differences from October 24 are 31 - 24 + 1 = **8**, 31 - 24 + 8 = **15**, 31 - 24 + 15 = **22**, and 31 - 24 + 22 = **29** days.

| Horizon | horizon_date | days_from_anchor | Dates included in new | Interval length |
|---|---|---:|---|---:|
| +1 | 2026-11-01 | 8 | October 25–November 1 | 8 days |
| +2 | 2026-11-08 | 15 | November 2–8 | 7 days |
| +3 | 2026-11-15 | 22 | November 9–15 | 7 days |
| +4 | 2026-11-22 | 29 | November 16–22 | 7 days |

The first interval includes unreported days before issue. It is not merely the five days from issue to November 1. Only DRC is forecast; other-country observations do not enter the counts.

## Evidence inspected and its implications

Directory discovery covered all requested source categories, reasoning and prior_forecasts. The aggregate context, spread, NPI and pharma summaries contain October updates and are newer in content than the named September run outputs. Selected population-health passages and provenance fields were read from these aggregates; mixed technical passages were not used. No same-date output existed, so no rerun suffix is required.

1. **Counts and provenance:** `data/processed/DRC_numerical_data_daily.csv` was read through its last row; all observed national case/death figures below come from it. The latest-value and fallback sections of `data/processed/DRC_numerical_data_daily_metadata.json` were also read. October 7 and 8 have missing case/death cells, not zeros. Complete endpoint differences avoid imputing them.
2. **Context:** latest entries of `data/context-summaries/context_summary.json`, for October 23–24 and published October 24–25, report resource limitations in Bas-Uele, capacity gaps in North Ubangi, resistance to engagement, and suspension of activity at a Haut-Uele facility following an incident. These are high-level evidence of uneven access and response continuity, not numerical national multipliers.
3. **Spread within DRC:** selected recent DRC entries in `data/spread-summaries/spread_summary.json` describe Wapinda as active in the October 19 notification period, documented in the October 20 INSP publication, and a renewed episode in Mahagi on October 21, published October 22. The Wapinda introduction date remains internally inconsistent between September and October. Local figures are not added to national counts. WHO material with uncertain publication date and other-country entries are excluded from forecast inputs.
4. **NPI activity:** the latest selected engagement entries in `data/npi-summaries/npi_summary.json` describe Isiro community-worker engagement during October 22–23 and outreach in Musienene and Isiro on October 24, published by October 25. Ongoing engagement could contribute to lower counts within four weeks. Activity reports do not establish a national effect size or uniform improvement.
5. **Pharmaceutical status:** publication metadata in `data/pharma-summaries/pharma_summary.json` extends to October 25. Selected high-level staff-vaccination status reports cover October 19, 21 and 23, published the following day. The October 19 COKIS entry explicitly describes Ebola vaccination; other selected entries do not identify the vaccine. They document partial local coverage, without a national coverage trajectory, effectiveness estimate or timing adequate for a quantitative forecast adjustment. Unspecified vaccination and routine vaccination are not assumed to be Ebola-specific. In `data/web_research/effectiveness_summary.json`, the pharmaceutical topic/direction fields remain `too_early`. Technical descriptions were excluded. Some benefit within the window is allowed in lower scenarios; no fixed vaccine or therapeutic discount, and no assumption of zero possible benefit, is imposed.
6. **Acceptance:** selected recent entries of `data/web_research/acceptance_summary.json` include Bafwasende care refusal reported October 21, patients leaving care reported October 25, and Wapinda reporting published October 26. These describe local problems without estimating national prevalence or a causal effect. A Bunia distrust account published October 19 is an individual view, not evidence that alleged funding misuse occurred.
7. **Effectiveness and continuity:** the latest DRC entries of `data/web_research/effectiveness_summary.json`, published October 24–25, describe interrupted response activities during a Nia-Nia strike and continuing services amid supply and partner gaps in Katwa. The two reports disagree on the strike's start date, October 22 versus 23. This supports uncertainty about reporting and response continuity, not a quantified transmission effect. Interruptions can initially lower reports even if underlying conditions worsen; catch-up can later raise reports.
8. **Other findings:** latest selected entries of `data/web_research/other_findings_summary.json` describe a threatened Kasenyi stoppage in October 24 reporting, and unreconciled cumulative figures across October 26 news accounts with different or unspecified data cutoffs. A threat is not treated as a confirmed stoppage. The news-summary disagreement cannot establish a same-date contradiction of the national series; no alternative total replaces the reference counts.
9. **Flexible research:** selected recent data-source and humanitarian entries of `data/web_research/flexible_summary.json` were inspected. Living monitoring pages explicitly described as updated October 26 offer recency and data-quality cautions but no replacement national anchor. An independent dashboard warns that reporting and access changes move reported counts independently of transmission; its conditional projection is not substituted for the reference data. The dated UNICEF October 6 account describes family separation and caregiving disruption, supporting service-demand uncertainty. No model-derived hidden outbreak size or biological-method detail is used.
10. **Mobility:** `data/processed/README_bdbv2026_mobility_data.md`, the header of `data/raw/bdbv2026_mobility_data/manifest.json`, and the header/initial rows of `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/raw/drc-bvd_ituri-cohort_subscriber-days-2026_06_08-v1.0-external.csv` were read. The latest short-trip observation window ends June 8; relocation estimates end April; displacement observations end in 2025; road routing is static; border averages lack a specified averaging window. Subscriber presence days are not population flows. The review documents missingness, repeated origin profiles and direction ambiguity in older relocation matrices. These data cannot support an October national-count adjustment. They contribute structural uncertainty only; no spillover calculation is made.
11. **Mounted prior:** `reasoning/2026-10-20_numbers-forecast.md` and `prior_forecasts/numbers/2026-10-20.csv` were read. The comparison below uses the current reference series, not earlier source claims copied from prior reasoning.

These sources support possible improvement alongside continued geographic activity and uneven response. They do not identify a defensible national turning date, an intervention coefficient, a contemporary mobility multiplier, or an ascertainment correction. Source disagreements are retained as uncertainty rather than resolved by inventing information.

## Recent reported dynamics: hand calculations

Use Saturday endpoints to obtain complete comparable weeks ending at the latest observation:

| Date | Confirmed cases | Confirmed deaths |
|---|---:|---:|
| 2026-09-26 | 8067 | 3901 |
| 2026-10-03 | 8544 | 4114 |
| 2026-10-10 | 8978 | 4336 |
| 2026-10-17 | 9455 | 4561 |
| 2026-10-24 | 9964 | 4841 |

Weekly case additions are 8544 - 8067 = **477**, 8978 - 8544 = **434**, 9455 - 8978 = **477**, and 9964 - 9455 = **509**. The latest change is (509 - 477)/477 = 32/477, approximately **6.7%**. The two-week average is (477 + 509)/2 = 986/2 = **493/week**, or 986/14 = **70 3/7/day**. The four-week average is (477 + 434 + 477 + 509)/4 = 1897/4 = **474.25/week**.

Weekly death additions are 4114 - 3901 = **213**, 4336 - 4114 = **222**, 4561 - 4336 = **225**, and 4841 - 4561 = **280**. The latest change is (280 - 225)/225 = 55/225 = 11/45, approximately **24.4%**. The two-week average is (225 + 280)/2 = 505/2 = **252.5/week**, or 505/14 = **36 1/14/day**. The four-week average is (213 + 222 + 225 + 280)/4 = 940/4 = **235/week**.

The October 17–24 endpoint interval has daily case additions **97, 85, 67, 61, 51, 60, 88**. Hand sum: 97 + 85 = 182; +67 = 249; +61 = 310; +51 = 361; +60 = 421; +88 = **509**. Death additions are **41, 44, 41, 40, 30, 46, 38**: 41 + 44 = 85; +41 = 126; +40 = 166; +30 = 196; +46 = 242; +38 = **280**. The death increase is spread over the reporting week; it is not solely the last daily observation.

Reporting-artifact check: October 9 minus October 6 is 8914 - 8728 = **186 cases** and 4315 - 4205 = **110 deaths**, each over three days, not one. Recent endpoint differences avoid this missing-day problem. No source inspected quantifies a current backlog contribution, changing confirmation rate or delay distribution sufficiently to adjust the series. The final observation may be incomplete or revised. Reporting interruption, catch-up and right-truncation are represented by uncertainty, without reconstructing infections or correcting the anchor.

**Judgment J1 — case central level:** use the recent two-week rate, 70 3/7/day, rounded to **70/day**. The bridging median is 70 x 8 = **560** and each subsequent weekly marginal median is 70 x 7 = **490**. The small recent rise supports a modest level update, but not extrapolating a fixed growth rate for four weeks.

**Judgment J2 — death central level:** give the latest week twice the weight of the preceding week, because the increase is distributed across daily reports. Weighted weekly level = (2 x 280 + 225)/3 = (560 + 225)/3 = **785/3**; daily level = 785/(3 x 7) = **785/21 = 37 8/21/day**, rounded to **37/day**. Thus the bridging marginal median is 37 x 8 = **296**, and each later weekly marginal median is 37 x 7 = **259**. The two-to-one weighting is an explicit smoothing judgment, not a fitted coefficient. It responds to the death increase without assuming repeated 24.4% weekly growth. Deaths are forecast from their own series, not a fixed fraction of concurrent cases; reporting and outcome timing can differ.

**Judgment J3 — central persistence:** hold both daily levels across the window. This is a level forecast with increasing uncertainty, not an imposed epidemic turning point. Later lower scenarios allow benefits from engagement, continuity and possible pharmaceutical effects; higher scenarios allow adverse conditions, growth in reported counts and reporting catch-up. No causal effect is claimed from these alternatives.

## Comparison with the mounted forecast

The October 20 forecast anchored October 18 at **9,552 cases and 4,602 deaths**. Its first target date, October 25, has passed at issue, but **the reference series ends October 24**. There is no observed October 25 count to score; a missing Sunday must not be treated as zero new reports or filled with October 24's total. Its remaining target dates, November 1, 8 and 15, are future and are not scored.

The available six-day partial interval, October 19–24, added 9964 - 9552 = **412 cases** and 4841 - 4602 = **239 deaths**. The prior central daily assumptions were 68 cases and 32 deaths. Over six days they imply 6 x 68 = **408 cases** and 6 x 32 = **192 deaths**. Partial observed-minus-central differences are **412 - 408 = +4 cases** and **239 - 192 = +47 deaths**. This is a trajectory diagnostic, not a score of the published seven-day distribution: the prior does not specify intrainterval sample paths.

The prior October 25 new medians were **476 cases and 224 deaths**, with central 90% intervals **220–1120** and **90–610**. The six-day death addition of 239 already exceeds its full-week median by 239 - 224 = **15**; its final horizon outcome remains unknown. Neither coverage nor a final quantile rank can be inferred from partial counts.

Compared with the prior weekly median, cases rise from 476 to **490**, a change of 14/476 = 1/34, approximately **2.9%**. Deaths rise from 224 to **259**, a change of 35/224 = 5/32 = **15.625%**. This update follows the current series and the partial-interval diagnostic. The new first-interval medians are additionally affected by its eight-day length versus the prior's seven days. There is no new completed-horizon observation supporting tighter tail calibration, so broad uncertainty is retained. The prior's historical evaluation is not counted again as new validation.

## Explicit joint predictive distribution

**Judgment J4 — distribution:** specify **20 equally probable complete scenarios**, each probability **5%**. Select one scenario once for all four intervals and both metrics. The N columns below are elicited future reported additions; they are not observed figures or outputs of an undisclosed model. They completely define the finite predictive distribution.

**Judgment J5 — width and calibration:** uncertainty is judgmentally calibrated to the recent levels, daily reporting variability, the partial prior comparison and persistent access/reporting uncertainty. It is deliberately wider than variation among the few recent weekly observations. Empirically validated 10%–90% coverage cannot be established from the supplied record of forecasts; the nominal intervals are exact quantiles of this stated subjective distribution, not a claim of demonstrated frequentist calibration.

The first case 5th/95th endpoints are **280/1280** over eight days, equivalent to **35/160 per day**. Death endpoints are **120/780**, equivalent to **15/97.5 per day**. They bracket the central 70/37 daily levels and allow large reporting shocks. Later case 5th/95th endpoints are **210/1600**, **140/2100**, **80/2640**; corresponding death endpoints are **80/1000**, **35/1450**, **15/1950**. These elicited lower tails allow sustained improvement or delayed reports; the longer upper tails allow adverse persistence and catch-up. Exact interior spacing is a smooth judgmental gradation, not estimated precision. The largest scenario supplies a further stress tail. None of these tail rates is presented as an observed growth rate.

**Judgment J6 — dependence:** persistent national conditions create strong positive dependence across intervals and metrics. Adjacent rank reversals in N2 allow modest week-specific reporting variation, so dependence is not perfectly rank-preserving. It is assumed, not estimated. Same-number case and death paths are paired; cumulative deaths remain below cumulative cases on each path. The central path's N2 differs from the marginal median by **10 cases** and **7 deaths**, small elicited perturbations for reporting timing. Other reversals use the same rationale. This construction ensures that cumulative quantiles are obtained from complete-path sums, rather than adding marginal quantiles.

For every row, S1 = N1, S2 = N1 + N2, S3 = S2 + N3, and S4 = S3 + N4. Cumulative count = the metric's anchor + Sh. The following is the hand-addition ledger.

| Case scenario | N1 | N2 | N3 | N4 | S2 | S3 | S4 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 280 | 210 | 140 | 80 | 490 | 630 | 710 |
| 2 | 330 | 250 | 190 | 120 | 580 | 770 | 890 |
| 3 | 370 | 310 | 240 | 170 | 680 | 920 | 1090 |
| 4 | 410 | 300 | 280 | 230 | 710 | 990 | 1220 |
| 5 | 440 | 370 | 330 | 280 | 810 | 1140 | 1420 |
| 6 | 470 | 360 | 370 | 330 | 830 | 1200 | 1530 |
| 7 | 495 | 430 | 410 | 380 | 925 | 1335 | 1715 |
| 8 | 520 | 420 | 440 | 430 | 940 | 1380 | 1810 |
| 9 | 540 | 490 | 470 | 460 | 1030 | 1500 | 1960 |
| 10 | 560 | 480 | 490 | 490 | 1040 | 1530 | 2020 |
| 11 | 585 | 560 | 540 | 550 | 1145 | 1685 | 2235 |
| 12 | 615 | 550 | 610 | 640 | 1165 | 1775 | 2415 |
| 13 | 650 | 660 | 700 | 760 | 1310 | 2010 | 2770 |
| 14 | 700 | 650 | 810 | 910 | 1350 | 2160 | 3070 |
| 15 | 760 | 770 | 940 | 1080 | 1530 | 2470 | 3550 |
| 16 | 840 | 880 | 1100 | 1290 | 1720 | 2820 | 4110 |
| 17 | 940 | 1050 | 1330 | 1580 | 1990 | 3320 | 4900 |
| 18 | 1080 | 1280 | 1650 | 2000 | 2360 | 4010 | 6010 |
| 19 | 1280 | 1600 | 2100 | 2640 | 2880 | 4980 | 7620 |
| 20 | 1600 | 2100 | 2800 | 3600 | 3700 | 6500 | 10100 |

| Death scenario | N1 | N2 | N3 | N4 | S2 | S3 | S4 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 120 | 80 | 35 | 15 | 200 | 235 | 250 |
| 2 | 150 | 100 | 60 | 30 | 250 | 310 | 340 |
| 3 | 180 | 140 | 90 | 50 | 320 | 410 | 460 |
| 4 | 210 | 130 | 120 | 75 | 340 | 460 | 535 |
| 5 | 235 | 180 | 150 | 110 | 415 | 565 | 675 |
| 6 | 255 | 175 | 180 | 145 | 430 | 610 | 755 |
| 7 | 270 | 220 | 205 | 185 | 490 | 695 | 880 |
| 8 | 280 | 215 | 230 | 220 | 495 | 725 | 945 |
| 9 | 288 | 259 | 245 | 245 | 547 | 792 | 1037 |
| 10 | 296 | 252 | 259 | 259 | 548 | 807 | 1066 |
| 11 | 310 | 295 | 280 | 290 | 605 | 885 | 1175 |
| 12 | 330 | 290 | 330 | 360 | 620 | 950 | 1310 |
| 13 | 355 | 355 | 395 | 450 | 710 | 1105 | 1555 |
| 14 | 390 | 345 | 470 | 560 | 735 | 1205 | 1765 |
| 15 | 435 | 420 | 570 | 700 | 855 | 1425 | 2125 |
| 16 | 490 | 505 | 700 | 880 | 995 | 1695 | 2575 |
| 17 | 560 | 620 | 870 | 1120 | 1180 | 2050 | 3170 |
| 18 | 650 | 780 | 1110 | 1460 | 1430 | 2540 | 4000 |
| 19 | 780 | 1000 | 1450 | 1950 | 1780 | 3230 | 5180 |
| 20 | 1000 | 1360 | 1980 | 2750 | 2360 | 4340 | 7090 |

Illustrative hand additions: case scenario 10 is 560 + 480 = **1040**; +490 = **1530**; +490 = **2020**. Case scenario 19 is 1280 + 1600 = **2880**; +2100 = **4980**; +2640 = **7620**. Death scenario 10 is 296 + 252 = **548**; +259 = **807**; +259 = **1066**. Death scenario 19 is 780 + 1000 = **1780**; +1450 = **3230**; +1950 = **5180**. Every other S cell follows the same visible successive additions.

## Mapping the ledger to every CSV value

Use the generalized inverse Q(p), the smallest value whose cumulative probability is at least p. With 20 equal-probability scenarios, the 5th, 10th, …, 95th percentiles are sorted observations 1, 2, …, 19. The median is observation 10, not the average of observations 10 and 11. Scenario 20 has the uppermost 5% mass beyond the requested 95th percentile. Inclusive intervals can have coverage above their nominal percentage because endpoints have positive probability.

| CSV field | lo90 | lo80 | lo70 | lo60 | lo50 | lo40 | lo30 | lo20 | lo10 | median | hi10 | hi20 | hi30 | hi40 | hi50 | hi60 | hi70 | hi80 | hi90 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Percentile | 5 | 10 | 15 | 20 | 25 | 30 | 35 | 40 | 45 | 50 | 55 | 60 | 65 | 70 | 75 | 80 | 85 | 90 | 95 |
| Sorted rank | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |

For **new** at +1, +3 and +4, the N1, N3 and N4 columns are already sorted by scenario number. Copy their first 19 entries to the CSV. For **new** at +2, N2 sorts in scenario order **1, 2, 4, 3, 6, 5, 8, 7, 10, 9, 12, 11, 14, 13, 15, 16, 17, 18, 19, 20**, for both metrics. Retain the first 19 entries.

For **cumulative**, S1=N1 and S2, S3 and S4 are already sorted by scenario number. At rank r and horizon h, add **9964** to the case Sh entry in scenario r, or **4841** to the death Sh entry. These rules, the complete ledgers and the frame table trace every CSV cell; no hidden rounding, quantile interpolation or marginal-quantile summation is used.

Median anchor additions by hand:

- Cases: 9964 + 560 = **10524**; 9964 + 1040 = **11004**; 9964 + 1530 = **11494**; 9964 + 2020 = **11984**.
- Deaths: 4841 + 296 = **5137**; 4841 + 548 = **5389**; 4841 + 807 = **5648**; 4841 + 1066 = **5907**.
- Adding marginal medians at +2 would instead give 9964 + 560 + 490 = **11014**, which exceeds the cumulative median by **10**, and 4841 + 296 + 259 = **5396**, which exceeds the cumulative median by **7**. The ledger's path sums give the required coherent result.
- Interior checks: case +2 lo10 = 9964 + 1030 = **10994**; case +4 hi10 = 9964 + 2235 = **12199**; death +2 lo10 = 4841 + 547 = **5388**; death +3 hi30 = 4841 + 1105 = **5946**.

Central 90% endpoints and hand widths:

| Metric/type | +1 interval | +2 interval | +3 interval | +4 interval |
|---|---|---|---|---|
| Cases new | 280–1280 | 210–1600 | 140–2100 | 80–2640 |
| Cases cumulative | 10244–11244 | 10454–12844 | 10594–14944 | 10674–17584 |
| Deaths new | 120–780 | 80–1000 | 35–1450 | 15–1950 |
| Deaths cumulative | 4961–5621 | 5041–6621 | 5076–8071 | 5091–10021 |

Case new widths: 1280 - 280 = **1000**; 1600 - 210 = **1390**; 2100 - 140 = **1960**; 2640 - 80 = **2560**. Death new widths: 780 - 120 = **660**; 1000 - 80 = **920**; 1450 - 35 = **1415**; 1950 - 15 = **1935**.

Case cumulative widths: 11244 - 10244 = **1000**; 12844 - 10454 = **2390**; 14944 - 10594 = **4350**; 17584 - 10674 = **6910**. Death cumulative widths: 5621 - 4961 = **660**; 6621 - 5041 = **1580**; 8071 - 5076 = **2995**; 10021 - 5091 = **4930**. Although the first interval is eight rather than seven days, later weekly uncertainty grows as conditions and reporting become less predictable. Strongly correlated uncertainty accumulates in cumulative counts rather than averaging away as independent errors would.

## Manual self-check and limits

The written CSV has **2 metrics x 2 types x 4 horizons = 16 data rows**, the exact requested header, and 19 quantile fields in each row. All entries are non-negative integers, ordered lo90 through median through hi90. The four dates are Sundays strictly after issue. The first new interval spans eight days from the anchor; subsequent new intervals each span seven days. All cumulative quantiles are at least their respective anchors and non-decreasing across horizons. At +1 every cumulative quantile equals anchor plus its matching new quantile; all later cumulative quantiles use the hand-summed paths. The N2 sorting order, scenario additions and anchor additions were manually checked against the file.

The evidence is too thin to estimate reliable intervention effect sizes, reporting-delay or ascertainment distributions, a contemporary national mobility coefficient, empirical cross-horizon covariance, or demonstrated tail coverage. The broad scenario probabilities are explicit judgments. Non-negative increments exclude downward retrospective revisions, consistent with the requested forecast constraints. No October 25 observation is manufactured to evaluate the prior.

Outputs: `forecasts/numbers/2026-10-27.csv` and `reasoning/2026-10-27_numbers-forecast.md`. These forecast reported confirmed counts only, not curve-shape-change probabilities, spillover or under-ascertainment.
