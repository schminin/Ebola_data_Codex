# DRC reported confirmed counts: 2026-11-03

This is a population-level forecast of reported confirmed cases and reported confirmed deaths, treated as separate targets. All forecast arithmetic, scenario sums, quantile extraction and checks were performed by hand. Tools were used to list, search, read and write repository files, not to calculate values. No internet, forecast scripts, calculators or Git commands were used. Only surveillance and high-level public-health evidence informs the forecast; operational biological and clinical material is excluded.

## Frame, cutoff and anchor

The pipeline runtime contract supplies **forecast_date = 2026-11-03** and information cutoff **2026-11-03T00:50:55Z**. Publication dates, rather than repository access dates, govern eligibility. Selected dated evidence was published by November 2; historical mobility evidence predates the cutoff. Undated living-source material is not used for numerical adjustments.

The authoritative file is `data/processed/DRC_numerical_data_daily.csv`, specifically `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. Its latest row is **2026-10-31**, with **10,467 confirmed cases and 5,103 confirmed deaths**. Both targets are reported on that date, so the common anchor_date is October 31 and neither metric needs carry-forward. Suspected counts and recoveries do not enter these targets.

The `insp_fallback` section of `data/processed/DRC_numerical_data_daily_metadata.json` identifies the October 31 INSP report and those anchor values. Report histories in the current context and pharma summaries identify the October 31 INSP report as published November 1, before cutoff. Upstream latest-value metadata stops October 29 at 10,351 cases and 5,026 deaths; that is a coverage-date difference from the combined reference series, not a conflicting same-date anchor.

November 3 is Tuesday. The first four Sundays strictly afterward are November 8, 15, 22 and 29. October 31 to November 8 is eight days; subsequent horizons add seven days: 8 + 7 = 15, 15 + 7 = 22, 22 + 7 = 29.

| Horizon | horizon_date | days_from_anchor | Dates included in new | Length |
|---|---|---:|---|---:|
| +1 | 2026-11-08 | 8 | November 1–8 | 8 days |
| +2 | 2026-11-15 | 15 | November 9–15 | 7 days |
| +3 | 2026-11-22 | 22 | November 16–22 | 7 days |
| +4 | 2026-11-29 | 29 | November 23–29 | 7 days |

The bridging interval includes unreported days before issue. Only DRC counts are forecast; other-country counts do not enter the calculation. No spillover or ascertainment forecast is produced.

## Evidence read and use

Directory discovery covered all requested data categories, `reasoning/` and `prior_forecasts/`. The aggregate context, spread, NPI and pharma summaries contain updates through November 1 and supersede the named September run outputs for this task. Searches of their publication fields found no November 2 or later report dates. Web summaries contain dated evidence through November 2; searches found no November 3 or later publication dates. Selected relevant public-health passages and their provenance were read; this is not a claim that every record or technical passage was reviewed. No same-date output was present, so no version suffix is needed.

1. **Reference counts:** `data/processed/DRC_numerical_data_daily.csv`, including its header and recent rows through October 31. Every observed national case/death figure in this document comes from that file. The latest-value and fallback fields of `data/processed/DRC_numerical_data_daily_metadata.json` were also inspected. Missing cells are missing, not zero.
2. **Context:** `data/context-summaries/context_summary.json`, selected late-October population-health entries. The Bafwasende security/access entry, supported by October 31 and November 1 publications, describes damage to a response facility without establishing the date or full extent of disruption. Recent entries also describe persistent resource, workforce and service-coverage gaps in Bas-Uele and Ituri, and a publicly denied rumour in Bunia that the response had ended. These support uncertainty about access and continuity, not a national numerical multiplier.
3. **Domestic spread:** `data/spread-summaries/spread_summary.json`, the latest DRC addition concerning Yakoma, based on October 28 data published October 29. Its presence in the extraction does not establish a newly affected zone during that day, a first-case date or active status. The Mahagi entry describes renewed activity in October 21 reporting published October 22. Local totals are not added to the national series, and no spread probability is estimated here.
4. **NPI activity:** `data/npi-summaries/npi_summary.json`, October 31 community-engagement entries published November 1. These include counter-rumour outreach in Katwa, engagement in Manguredjipa, and communication activity in Haut-Uele and Dungu. Benefits could occur within four weeks, but reports of activities do not measure national effectiveness or demonstrate a coming national decline.
5. **Pharmaceutical status:** `data/pharma-summaries/pharma_summary.json`, selected high-level vaccination status entries for October 30–31, published October 31–November 1. A staff Ebola-vaccination entry reports uneven local coverage without identifying product or vaccination dates. The latest Tshopo entry concerns reduced use of unspecified vaccination services; it cannot be assumed to describe Ebola-specific coverage. In `data/web_research/effectiveness_summary.json`, pharmaceutical topic/direction fields classify effectiveness evidence as `too_early`. No technical descriptions or implementation details are used. The inspected evidence does not supply a national coverage trajectory, effect size or timing sufficient for a numerical pharmaceutical adjustment. Possible benefit within the horizon is allowed in lower scenarios; neither certain benefit nor zero possible benefit is assumed.
6. **Acceptance:** `data/web_research/acceptance_summary.json`, the Bafwasende refusal-of-care entry updated with a November 2 publication, and late-October topic/direction fields. The selected description reports community resistance without a quantified prevalence or measured national change. Other selected fields indicate mixed local experience, including cooperation and reluctance. Anecdotes are not treated as independent national measurements.
7. **Effectiveness and disruption:** `data/web_research/effectiveness_summary.json`, descriptions and source histories for Bafwasende disruption (October 31 and November 1 publications), Tchomia work stoppage beginning October 29 (October 30 publications), and information-access barriers (October 30). These establish reasons for uncertainty about response and reporting continuity, not quantified transmission effects. Older disruptions mentioned in newly published accounts are not treated as new November events. Interruptions can reduce reports initially and produce catch-up later; adverse service conditions need not immediately increase reported counts.
8. **Other findings:** `data/web_research/other_findings_summary.json`, Kisangani response-review entry, published November 2 with an October 30 source history. Governance changes were adopted, but implementation and effects were not established. Reports of an arson date differ in specificity from the INSP context entry; that uncertainty does not support dating a national shock. Unreconciled financing reports are not converted into response-effect coefficients.
9. **Other forecasts:** `data/web_research/flexible_summary.json`, October 31 Epistorm forecast entry. This forecasts eventual confirmed cases by symptom-onset week, rather than new notifications during the week, and assumes unchanged reporting practice. Its broadly level central trajectory is relevant context, but its numerical forecasts and intervals are not pooled with notification counts or used as observations. Other undated modelling/financing portal entries were not used for numerical judgments. No biological-method passages were used.
10. **Mobility:** `data/processed/README_bdbv2026_mobility_data.md`, the opening manifest fields in `data/raw/bdbv2026_mobility_data/manifest.json`, and the header/first rows of `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/raw/drc-bvd_ituri-cohort_subscriber-days-2026_06_08-v1.0-external.csv` were read. The latest short-trip observation window ends June 8; relocation estimates end April; displacement observations end in 2025. Road routing is static and border averages have an unspecified observation window. Subscriber presence days are not population flows. The review documents missingness, repeated origin profiles and older direction-label ambiguity. These data do not justify a November national-rate adjustment; they supply historical context only.
11. **Mounted prior:** `reasoning/2026-10-27_numbers-forecast.md` and `prior_forecasts/numbers/2026-10-27.csv` were read. Current source claims were checked against current inputs rather than inherited from that reasoning. The partial comparison is below.

No inspected alternative source establishes an eligible same-date national confirmed total that should replace the reference series. Different observation dates, local versus national scope, and onset versus notification targets are retained as distinctions. Unconfirmed or unspecified-category counts are not reconciled by adding them to confirmed totals.

## Reported dynamics and central forecast: hand arithmetic

Complete Saturday endpoints avoid treating missing daily reports as zero:

| Date | Confirmed cases | Confirmed deaths |
|---|---:|---:|
| 2026-10-03 | 8544 | 4114 |
| 2026-10-10 | 8978 | 4336 |
| 2026-10-17 | 9455 | 4561 |
| 2026-10-24 | 9964 | 4841 |
| 2026-10-31 | 10467 | 5103 |

Case weekly additions: 8978 - 8544 = **434**; 9455 - 8978 = **477**; 9964 - 9455 = **509**; 10467 - 9964 = **503**. The latest relative change is (503 - 509)/509 = -6/509, approximately **-1.2%**. Two-week average = (509 + 503)/2 = 1012/2 = **506/week**. Four-week average = (434 + 477 + 509 + 503)/4 = (911 + 1012)/4 = 1923/4 = **480.75/week**. A recent level above the longer average is more defensible than mechanically extending either the earlier rise or latest slight decline.

Death weekly additions: 4336 - 4114 = **222**; 4561 - 4336 = **225**; 4841 - 4561 = **280**; 5103 - 4841 = **262**. Latest change = (262 - 280)/280 = -18/280, approximately **-6.4%**. Two-week average = (280 + 262)/2 = 542/2 = **271/week**. Four-week average = (222 + 225 + 280 + 262)/4 = (447 + 542)/4 = 989/4 = **247.25/week**. The latest decrease does not erase the sustained increase relative to early October.

Within the latest week, case additions for October 25–31 are **96, 81, 52, 81, 77, 63, 53**. Hand sum: 96 + 81 = 177; +52 = 229; +81 = 310; +77 = 387; +63 = 450; +53 = **503**. Death additions for October 25–29 are **46, 41, 32, 32, 34**; October 30 is missing, and October 31 minus October 29 is 5103 - 5026 = **77 over two days**. Thus 46 + 41 = 87; +32 = 119; +32 = 151; +34 = 185; +77 = **262**. The two-day addition is not a one-day spike.

October 7–8 also have missing target cells. October 9 minus October 6 gives 8914 - 8728 = **186 cases** and 4315 - 4205 = **110 deaths over three days**. Endpoint differences avoid inventing daily observations. No inspected evidence provides a defensible quantitative adjustment for backlog release, changing confirmation coverage, reporting delay or right-truncation. The final observations could be incomplete or revised. Such uncertainty is included in reported-count scenarios, not an estimate of unreported infections.

**J1 — case level:** use the recent two-week mean, 506/7 = **72 2/7 cases/day**, rounded to **72/day**. Thus marginal median new cases at +1 = 72 x 8 = **576**; at each later horizon = 72 x 7 = **504**. Choosing a two-week window balances recent level changes against daily noise; it is not a fitted optimal window.

**J2 — death level:** use the recent two-week mean independently, 271/7 = **38 5/7 deaths/day**, rounded to **39/day**. Thus marginal median new deaths at +1 = 39 x 8 = **312**; at each later horizon = 39 x 7 = **273**. Unlike the prior's extra weight on a newly elevated last week, two now-elevated weeks support equal weighting. Death reporting is forecast from its own series; no contemporaneous case-fatality multiplier is used. Outcome timing and reporting timing can differ between metrics.

**J3 — central persistence:** hold the rounded daily levels over the four intervals. The evidence supports neither a fixed growth rate nor a defensible turning date. Lower scenarios permit improving reporting totals through effective response or delayed reports; upper scenarios permit persistent adverse conditions, higher reported incidence and catch-up. No causal intervention coefficient is imposed.

## Mounted prior comparison

The October 27 forecast anchored October 24 at **9,964 cases and 4,841 deaths**. Its November 1 horizon has passed at issue, but the current reference series ends October 31. Therefore there is no observed final November 1 target to score. Its remaining November 8, 15 and 22 horizons have not passed. Neither October 31 nor an extrapolated November 1 count is substituted for the missing target.

The available seven-day portion, October 25–31, added **503 cases and 262 deaths**, as calculated above. The prior central assumptions were 70 cases/day and 37 deaths/day. Seven-day central comparisons are 70 x 7 = **490 cases** and 37 x 7 = **259 deaths**; observed-minus-central differences are 503 - 490 = **+13** and 262 - 259 = **+3**. These are partial trajectory diagnostics, not scores of the prior eight-day predictive distribution, because it did not specify daily paths. Its published eight-day medians were 560 and 296, and its central 90% new intervals were 280–1280 and 120–780; no final coverage conclusion is available.

The current weekly case median increases from 490 to **504**, a difference of 14/490 = 1/35, approximately **2.9%**. The death median increases from 259 to **273**, a difference of 14/259, approximately **5.4%**. These changes follow the current two-week levels and are consistent with the modest positive partial errors. No completed forecast outcome justifies narrowing tails. The new first interval is again eight days, so the median increases there reflect the rate updates rather than a changed interval length. The older prior comparison quoted inside the mounted reasoning is not counted as new validation.

## Joint predictive distribution and judgments about uncertainty

**J4 — finite distribution:** use **20 equally likely complete scenarios**, probability **5% each**. A scenario is selected once for all four intervals and both metrics. The N columns below are elicited reported additions, not observed outbreak figures. They fully specify the predictive distribution; no hidden simulation or interpolation is used.

**J5 — uncertainty/calibration:** probabilities and widths are judgmentally calibrated to the recent levels, partial prior performance, reporting gaps and recent service disruptions. They are substantially wider than the variation among four recent weekly observations. There are too few completed forecast outcomes to establish empirical coverage at each nominal level. These are exact marginal quantiles of an explicitly subjective distribution, not a claim of demonstrated frequentist calibration.

For cases, the first 5th/95th endpoints are **280/1360**, or 280/8 = **35/day** and 1360/8 = **170/day**, around 72/day centrally. Death endpoints are **120/920**, or **15/115 per day**, around 39/day. The eight-day bridge and uncertainty in still-unreported days justify broad first-interval limits. Later weekly lower/upper endpoints are **210/1720, 140/2240, 80/2900 cases** and **80/1300, 40/1800, 20/2420 deaths**. Their asymmetry allows a low-count improvement or reporting-interruption path and a long upper tail for deterioration and reporting catch-up. Death uncertainty is especially broad because the recent death level changed more than the case level and service continuity is uncertain. The upper stress path is deliberately beyond the requested 95th percentile.

All interior N values are explicit elicitation judgments, with denser spacing near the recent central rate and increasingly sparse upper tails. Their exact integers are scenario resolution, not evidence of precision. The central entries come from J1/J2; the lower and upper endpoints above and the intervening ranks are chosen to span persistent improvement, approximate continuation and adverse conditions. No source estimates the exact tail probabilities or individual scenario values. Recent disruptions support retaining and modestly extending the adverse tail relative to the prior, but do not justify assigning a deterministic increase. Historical mobility and published onset forecasts do not supply tail coefficients.

**J6 — dependence:** national reporting and response conditions are assumed to persist, producing strong positive cross-horizon dependence. Most scenario ranks persist, but N2 swaps ranks 9 and 10 to allow a small amount of interval-specific reporting timing variation: **14 cases** and **5 deaths**. These perturbations are explicit judgments, not estimated covariance. This remains close to perfect positive rank dependence and produces broad cumulative intervals; weaker actual dependence would generally reduce accumulated uncertainty. Same-number case and death paths are paired as shared severity/reporting conditions. Cumulative deaths remain below cumulative cases on all paths.

For every path, S1 = N1; S2 = N1 + N2; S3 = S2 + N3; S4 = S3 + N4. The cumulative count at horizon h is anchor + Sh. Each S cell below is a hand addition. Thus the construction obeys pathwise coherence without assuming that marginal quantiles add.

| Case path | N1 | N2 | N3 | N4 | S2 | S3 | S4 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 280 | 210 | 140 | 80 | 490 | 630 | 710 |
| 2 | 336 | 260 | 190 | 130 | 596 | 786 | 916 |
| 3 | 376 | 300 | 240 | 180 | 676 | 916 | 1096 |
| 4 | 416 | 340 | 290 | 240 | 756 | 1046 | 1286 |
| 5 | 456 | 380 | 340 | 300 | 836 | 1176 | 1476 |
| 6 | 488 | 410 | 380 | 350 | 898 | 1278 | 1628 |
| 7 | 512 | 440 | 420 | 400 | 952 | 1372 | 1772 |
| 8 | 536 | 460 | 450 | 440 | 996 | 1446 | 1886 |
| 9 | 560 | 504 | 480 | 480 | 1064 | 1544 | 2024 |
| 10 | 576 | 490 | 504 | 504 | 1066 | 1570 | 2074 |
| 11 | 600 | 540 | 550 | 560 | 1140 | 1690 | 2250 |
| 12 | 632 | 590 | 620 | 650 | 1222 | 1842 | 2492 |
| 13 | 672 | 660 | 710 | 780 | 1332 | 2042 | 2822 |
| 14 | 728 | 740 | 820 | 940 | 1468 | 2288 | 3228 |
| 15 | 800 | 840 | 960 | 1130 | 1640 | 2600 | 3730 |
| 16 | 888 | 970 | 1140 | 1380 | 1858 | 2998 | 4378 |
| 17 | 1000 | 1140 | 1380 | 1720 | 2140 | 3520 | 5240 |
| 18 | 1152 | 1380 | 1730 | 2200 | 2532 | 4262 | 6462 |
| 19 | 1360 | 1720 | 2240 | 2900 | 3080 | 5320 | 8220 |
| 20 | 1680 | 2200 | 3000 | 3900 | 3880 | 6880 | 10780 |

| Death path | N1 | N2 | N3 | N4 | S2 | S3 | S4 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 120 | 80 | 40 | 20 | 200 | 240 | 260 |
| 2 | 152 | 110 | 65 | 35 | 262 | 327 | 362 |
| 3 | 184 | 140 | 95 | 60 | 324 | 419 | 479 |
| 4 | 216 | 170 | 130 | 90 | 386 | 516 | 606 |
| 5 | 240 | 200 | 165 | 125 | 440 | 605 | 730 |
| 6 | 264 | 220 | 195 | 165 | 484 | 679 | 844 |
| 7 | 280 | 240 | 225 | 205 | 520 | 745 | 950 |
| 8 | 292 | 252 | 245 | 235 | 544 | 789 | 1024 |
| 9 | 304 | 273 | 260 | 260 | 577 | 837 | 1097 |
| 10 | 312 | 268 | 273 | 273 | 580 | 853 | 1126 |
| 11 | 328 | 300 | 305 | 315 | 628 | 933 | 1248 |
| 12 | 352 | 330 | 350 | 380 | 682 | 1032 | 1412 |
| 13 | 384 | 380 | 420 | 475 | 764 | 1184 | 1659 |
| 14 | 424 | 440 | 510 | 600 | 864 | 1374 | 1974 |
| 15 | 480 | 520 | 630 | 770 | 1000 | 1630 | 2400 |
| 16 | 552 | 630 | 790 | 990 | 1182 | 1972 | 2962 |
| 17 | 640 | 780 | 1010 | 1300 | 1420 | 2430 | 3730 |
| 18 | 760 | 990 | 1330 | 1750 | 1750 | 3080 | 4830 |
| 19 | 920 | 1300 | 1800 | 2420 | 2220 | 4020 | 6440 |
| 20 | 1200 | 1720 | 2500 | 3400 | 2920 | 5420 | 8820 |

Examples of the hand additions: case path 10 has 576 + 490 = **1066**; +504 = **1570**; +504 = **2074**. Case path 19 has 1360 + 1720 = **3080**; +2240 = **5320**; +2900 = **8220**. Death path 10 has 312 + 268 = **580**; +273 = **853**; +273 = **1126**. Death path 19 has 920 + 1300 = **2220**; +1800 = **4020**; +2420 = **6440**. The other table rows display the same successive additions explicitly.

## Exact mapping from the ledger to the CSV

Use the generalized inverse quantile: Q(p) is the smallest value whose cumulative probability is at least p. With 20 equal masses, requested percentiles 5, 10, ..., 95 select sorted observations 1, 2, ..., 19. The median is sorted observation 10, not an average of observations 10 and 11. The uppermost path carries the final 5% probability above the 95th percentile. Because endpoints have probability mass, inclusive interval coverage can exceed its nominal central percentage.

| CSV field | lo90 | lo80 | lo70 | lo60 | lo50 | lo40 | lo30 | lo20 | lo10 | median | hi10 | hi20 | hi30 | hi40 | hi50 | hi60 | hi70 | hi80 | hi90 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Percentile | 5 | 10 | 15 | 20 | 25 | 30 | 35 | 40 | 45 | 50 | 55 | 60 | 65 | 70 | 75 | 80 | 85 | 90 | 95 |
| Sorted rank | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |

For **new** at +1, +3 and +4, N1, N3 and N4 are already sorted by path number: copy entries 1–19. For **new** at +2, sort N2 in path order **1, 2, 3, 4, 5, 6, 7, 8, 10, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20** for both metrics, then retain the first 19. The swapped ranks give case lo10/median **490/504** and death lo10/median **268/273**.

For **cumulative**, S1=N1 and each S column are already sorted by path number. At rank r and horizon h, add **10467** to the case Sh in path r, or **5103** to the death Sh. Apply this to paths 1–19. The frame table supplies all identifying columns. These explicit tables and rules trace every CSV value without additional fitting, rounding or marginal-quantile summation.

Median anchor additions:

- Cases: 10467 + 576 = **11043**; 10467 + 1066 = **11533**; 10467 + 1570 = **12037**; 10467 + 2074 = **12541**.
- Deaths: 5103 + 312 = **5415**; 5103 + 580 = **5683**; 5103 + 853 = **5956**; 5103 + 1126 = **6229**.
- Adding marginal medians at +2 would give 10467 + 576 + 504 = **11547**, instead of 11533, and 5103 + 312 + 273 = **5688**, instead of 5683. The coherent cumulative medians use path sums, differing by **14** and **5** respectively.
- Interior checks: case +2 lo10 = 10467 + 1064 = **11531**; case +3 hi20 = 10467 + 1842 = **12309**; death +2 lo10 = 5103 + 577 = **5680**; death +4 hi30 = 5103 + 1659 = **6762**.

Central 90% intervals and hand widths:

| Metric/type | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| Cases new | 280–1360 | 210–1720 | 140–2240 | 80–2900 |
| Cases cumulative | 10747–11827 | 10957–13547 | 11097–15787 | 11177–18687 |
| Deaths new | 120–920 | 80–1300 | 40–1800 | 20–2420 |
| Deaths cumulative | 5223–6023 | 5303–7323 | 5343–9123 | 5363–11543 |

Case new widths: 1360 - 280 = **1080**; 1720 - 210 = **1510**; 2240 - 140 = **2100**; 2900 - 80 = **2820**. Death new widths: 920 - 120 = **800**; 1300 - 80 = **1220**; 1800 - 40 = **1760**; 2420 - 20 = **2400**.

Case cumulative widths: 11827 - 10747 = **1080**; 13547 - 10957 = **2590**; 15787 - 11097 = **4690**; 18687 - 11177 = **7510**. Death cumulative widths: 6023 - 5223 = **800**; 7323 - 5303 = **2020**; 9123 - 5343 = **3780**; 11543 - 5363 = **6180**. Later weekly uncertainty exceeds the first interval's despite its extra day because uncertainty about sustained conditions grows with forecast lead. Strong positive dependence means uncertainty accumulates rather than averaging away.

## Manual self-check and limitations

The CSV has **2 metrics x 2 types x 4 horizons = 16 rows**, with the exact requested header and 19 ordered quantile fields per row. All values are non-negative integers. The dates are the four Sundays strictly after issue, and days_from_anchor are 8, 15, 22 and 29. The first new interval is eight days; each later interval is seven days.

The N1, N3 and N4 columns and all S columns were inspected in ascending path order. N2 requires only the stated adjacent swap. All Sh increase along every path because increments are non-negative. Therefore cumulative quantiles are at least the anchor and non-decreasing across horizons. The CSV anchor additions, including every +1 cumulative = anchor + corresponding new value, were checked by hand against the ledgers. Cumulative case and death quantiles are derived from the same paired paths, and every paired path keeps cumulative deaths below cases. The non-negative-increment requirement excludes downward retrospective revisions.

Evidence is too thin to estimate a national intervention coefficient, modern mobility effect, reporting-delay distribution, ascertainment correction, empirical cross-horizon covariance or validated tail coverage. Exact scenario probabilities and spacing are judgment calls. There is no completed November 1 observation with which to score the mounted prior, and no missing observation was manufactured. The broad upper tails should be interpreted as uncertain reported-count possibilities rather than a quantified prediction of intervention failure.

Outputs: `forecasts/numbers/2026-11-03.csv` and `reasoning/2026-11-03_numbers-forecast.md`. The targets are reported confirmed counts only, not curve-shape change, spillover or under-ascertainment.
