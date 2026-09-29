# DRC reported confirmed counts: forecast issued 2026-09-29

This forecast estimates population-level reported confirmed cases and reported confirmed deaths, separately. It does not estimate infections, under-ascertainment, spillover, or the probability of a change in epidemic curve shape. All arithmetic below was performed by hand. Tools were used only to discover/read repository files and write/read the artifacts; no code, scripts, calculators, simulations, or internet were used to compute forecast quantities.

## Frame and source cutoff

The runtime contract sets forecast_date = **2026-09-29** and information cutoff = **2026-09-29T08:48:40Z**. The reference is `data/processed/DRC_numerical_data_daily.csv`, specifically `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. The latest row is **2026-09-26: 8,067 cases and 3,901 deaths**. Both metrics are present on that date, which is the anchor. Missing dates after it are not zero reports. The numerical metadata corroborates the latest values; its old top-level `checked_at` timestamp is not a replacement for this run's contract.

The September 28 spread run log identifies the September 26 reporting-day source as published September 27, before cutoff. The qualitative evidence used below has publication dates no later than September 28. September 29 access dates in web summaries do not turn earlier publications into later evidence. Undated claims and any material whose publication eligibility was unclear received no numerical weight.

| Horizon | Sunday | Days from anchor | New-count interval, inclusive | Length |
|---|---|---:|---|---:|
| +1 | 2026-10-04 | 8 | September 27–October 4 | 8 days |
| +2 | 2026-10-11 | 15 | October 5–11 | 7 days |
| +3 | 2026-10-18 | 22 | October 12–18 | 7 days |
| +4 | 2026-10-25 | 29 | October 19–25 | 7 days |

September 29 is Tuesday. The first subsequent Sunday is October 4. From September 26 there are four remaining September days plus four October days: 4 + 4 = 8; then 8 + 7 = 15, 15 + 7 = 22, and 22 + 7 = 29. The eight-day bridge includes the three days between the anchor and issue date, for which the reference series has no observations.

## Evidence actually read

Directory discovery found the following latest relevant files. Only high-level surveillance, intervention status, acceptance, service availability, and population-mobility findings were used. Mixed pharmaceutical summaries were read through selected status fields/sentences; biological methods, clinical instructions, and experimental procedures were excluded and were not reconstructed.

* `data/processed/DRC_numerical_data_daily.csv`: header, initial rows, and recent rows through September 26. All observed case and death numbers in this document come from this file, except explicitly labelled prior predictions and metadata disagreements.
* `data/processed/DRC_numerical_data_daily_metadata.json`: latest-value provenance and historical reconciliation records. The file documents conflicting August 8 source totals and an August 25 death discrepancy: upstream 2,755 versus the retained national-series value 2,744. I use the processed national series throughout, without averaging conflicting sources.
* `data/context-summaries/context_summary.json`: newest entries and updates for September 26, published September 27. Also read the date/provenance notes in the latest named context run, `data/context-summaries/context_run_2026-09-26.json`; the summary itself includes newer observations than that run filename. Relevant findings are disrupted routine services in Tshopo, tightening response logistics in Bas-Uele, uneven community engagement, and weak reporting of some response activities in Ituri. Completeness of an activity report is not completeness of the confirmed-case series, so none of these percentages is used as an ascertainment correction.
* `data/spread-summaries/spread_summary.json` and `data/spread-summaries/run_output_2026-09-28.json`: ongoing confirmations across existing DRC locations through September 26; the two newest reports identify no newly affected health zone. This supports persistent national reporting and heterogeneous local trajectories, not a presumption that all areas are declining together. No other country's counts enter this forecast.
* `data/npi-summaries/npi_summary.json`: newest entries through September 26, published September 27. Community engagement, response capacity and prevention activity continue, including cooperation reported in Gwaka. Activity alone does not identify an effect size.
* `data/pharma-summaries/pharma_summary.json` and `data/pharma-summaries/run_output_2026-09-28.json`: selected high-level status updates through September 26, published September 27. Vaccination coverage is expanding but uneven. For example, the summary reports 4,953 of 11,703 targeted frontline personnel/workers vaccinated in Tshopo, reported coverage 42.3%, while North Kivu frontline vaccination was still reported not started for September 24. These are targeted-programme figures, not national population coverage. Medicine availability and facility capacity show both improvements and shortages. A facility's unspecified vaccination report is not treated as evidence of Ebola-specific protection.
* `data/web_research/acceptance_summary.json`: latest topic/date inventory and selected accounts of improved North Kivu access (publication September 24) and Tshopo stigma/hostility (September 25). These are qualitative and geographically mixed.
* `data/web_research/effectiveness_summary.json`: selected national-downtrend, Damas work-stoppage, and Aru engagement accounts; high-level pharmaceutical effectiveness classifications and publication dates. The September 27 ministry assessment of improvement coexists with the September 23 WHO account of mixed provincial trends and an uncontrolled outbreak. Vaccine and therapeutic effectiveness entries remain classified `too_early`; no measured national reduction is supplied.
* `data/web_research/other_findings_summary.json`: latest topic/date inventory and the September 28 account of a September 27 assault after a Butembo awareness broadcast. Its motive is explicitly unclear; it supports access uncertainty, not a quantified effect or an Ebola death count.
* `data/web_research/flexible_summary.json`: latest topic inventory and the September 15 preprint's subnational trend assessment using observations through September 9. That older model-derived assessment did not support the then-current peak-passed claim. It is low-confidence contextual evidence, not a substitute for newer national increments; no reproduction-number estimate is inserted into this forecast.
* `data/processed/README_bdbv2026_mobility_data.md`, `data/raw/bdbv2026_mobility_data/manifest.json`, the seven-row `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv`, and the header/initial rows of `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/processed/flowminder_short_trips__ituri_subscriber_days_followup_20260608__static.csv`. The README inventories all five mobility families; the manifest snapshot was checked July 17. The newest short-trip observation window ends June 8, relocations end in April, the displacement series is historical, road data are static, and border passenger data lack an averaging window. Subscriber-days are not population flows. Missingness, repeated cohort profiles, and direction ambiguities prevent a defensible September national-count multiplier. Mobility therefore informs uncertainty qualitatively only; no border or spillover forecast is produced.
* Prior artifacts: `reasoning/2026-09-22_numbers-forecast.md` and `prior_forecasts/numbers/2026-09-22.csv`. They are used as a prior and a provisional diagnostic, not copied. Their Uganda rows are outside this task.

The claimed late-August national improvement does not line up cleanly with the reference series: weekly case increments rose from 563 to 596 before falling to 472 and 395. I retain the measured recent decline but do not impose a historical peak date from commentary. No newer qualitative total replaces the confirmed-count anchor.

## Recent dynamics and central levels: hand arithmetic

The reference-series observations used for weekly differences are:

| Date | Confirmed cases | Confirmed deaths |
|---|---:|---:|
| 2026-08-29 | 6041 | 2911 |
| 2026-09-05 | 6604 | 3175 |
| 2026-09-12 | 7200 | 3475 |
| 2026-09-19 | 7672 | 3699 |
| 2026-09-26 | 8067 | 3901 |

Cases: 6604 − 6041 = **563**; 7200 − 6604 = **596**; 7672 − 7200 = **472**; 8067 − 7672 = **395**. Four-week mean: (563 + 596 + 472 + 395)/4 = 2026/4 = **506.5**. Recent ratios are 472/596 ≈ **0.792** and 395/472 ≈ **0.837**. These support lowering the level relative to the previous forecast. They do not support extrapolating a 16–21% weekly fall with certainty.

Deaths: 3175 − 2911 = **264**; 3475 − 3175 = **300**; 3699 − 3475 = **224**; 3901 − 3699 = **202**. Four-week mean: (264 + 300 + 224 + 202)/4 = 990/4 = **247.5**. Recent ratios are 224/300 ≈ **0.747** and 202/224 ≈ **0.902**. Deaths are projected directly from their own reported increments, rather than by applying a fixed fatality fraction to forecast cases.

Judgment J1: give the latest complete week twice the weight of the preceding week, to respond to two lower weeks while retaining some protection against delayed reporting. Cases: (2 × 395 + 472)/3 = (790 + 472)/3 = 1262/3 ≈ **420.67**, rounded to **420 per week**. Deaths: (2 × 202 + 224)/3 = (404 + 224)/3 = 628/3 ≈ **209.33**, rounded to **210 per week**. These rounding choices are forecast judgments, not observed counts.

Judgment J2: scale the first interval to eight days. Cases: 420 × 8/7 = 60 × 8 = **480**. Deaths: 210 × 8/7 = 30 × 8 = **240**. The bridge has eight days of uncertainty; treating it as a seven-day interval would understate both additions and uncertainty.

Judgment J3: damp the measured decline. Subsequent marginal case medians are **400, 380, 360**: subtract 20 from the 420 weekly level repeatedly. The ratios are 400/420 ≈ 0.952, 380/400 = 0.950, and 360/380 ≈ 0.947. Death medians are **205, 200, 195**: subtract five from 210 repeatedly, approximately a 2–3% weekly decline. The more persistent death trajectory is supported by the latest smaller decline in the death series; aggregate reporting delays and different timing of outcomes are possible, but no clinical lag is estimated or imposed.

As a consistency check only, recent pooled increments give (224 + 202)/(472 + 395) = 426/867 ≈ **49.1%**, and the latest week gives 202/395 ≈ **51.1%**. Forecast marginal median ratios are 240/480 = **50.0%**, 205/400 = **51.25%**, 200/380 ≈ **52.6%**, and 195/360 ≈ **54.2%**. These are reported-increment ratios, not individual fatality risks. Their modest rise allows deaths to decline more slowly without asserting treatment failure or a biological severity change.

Reporting-artifact check: September 20–26 case increments are 61, 40, 47, 70, 56, 43, 78; their sum is 395. Death increments are 33, 27, 20, 20, 34, 19, 49; their sum is 202. The last day is elevated, but not enough to identify a backlog dump conclusively. September 16 has a missing death value; the surrounding cumulative values and weekly endpoints avoid interpreting that blank as zero. No reporting-delay distribution, onset series, or comparable surveillance-volume denominator is available in the portions read. Therefore I do not mechanically deconvolve reports or assert that the latest decline is entirely transmission, entirely reporting, or a surveillance expansion effect.

## Prior forecast comparison

The September 22 forecast anchored on September 19 at 7,672 cases and 3,699 deaths. Its first target was September 27, with eight-day new medians 600 and 294, and cumulative medians 8,272 and 3,993. September 27 has passed, but the current series ends September 26. **There is no observed completed target available for scoring.** Later prior horizons have not passed. Carrying September 26 forward would create a false September 27 observation.

A labelled partial-interval diagnostic is still informative. The seven observed days produced 395 cases and 202 deaths. Under uniform accrual of the old eight-day medians, the seven-day comparators would be 600 × 7/8 = **525 cases** and 294 × 7/8 = **257.25 deaths**. Differences are 395 − 525 = **−130** (130/525 ≈ **24.8%** below) and 202 − 257.25 = **−55.25** (55.25/257.25 ≈ **21.5%** below). This is a rate diagnostic, not a scored forecast error.

Likewise the old lower central-50% bounds, prorated only for this diagnostic, are 440 × 7/8 = **385** cases and 215 × 7/8 = **188.125** deaths. Observed seven-day additions are above these. Thus the partial evidence supports moving the centre down, not declaring a tail failure or fitting interval coverage from one incomplete target. I replace the prior's slight central growth with a damped decline, retain broad uncertainty, and replace its matching-quantile summation with the explicit path distribution below. There is insufficient retrospective evidence to claim empirically validated calibration.

## Joint predictive distribution and uncertainty judgments

The hand approximation is **20 coherent, equally probable scenarios**, each with probability **5%**. Select one scenario number for the complete eight-dimensional vector of case and death additions across the four intervals. Thus a high-persistence or reporting-catch-up scenario tends to elevate both metrics across several weeks. Each metric nevertheless has its own level, spread and trajectory; deaths are not a fixed fraction of cases. Every cumulative count on every scenario equals its metric's anchor plus its own running additions.

Judgment J4: scenario probabilities and tail spacing are elicited, not estimated from a fitted likelihood. The centre is set by J1–J3. Lower scenarios represent faster continuing declines and/or fewer reports within the interval; upper scenarios represent persistence, renewed growth, disrupted control, and reporting catch-up. No hidden-infection multiplier is applied. The lack of validated pharmaceutical effectiveness and national coverage precludes a fixed pharmaceutical discount within the window; documented rollout, service improvements and community cooperation make improvement scenarios plausible. Uneven coverage, stockouts, access disruptions and continuing confirmations preserve the upper scenarios. These possibilities are incorporated once through trend and spread, not added as duplicate intervention multipliers.

The selected 5th/95th percentile new-count endpoints are:

| Metric | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| Cases | 200–1020 | 140–1080 | 60–1230 | 50–1470 |
| Deaths | 90–580 | 60–690 | 20–795 | 15–1010 |

These are deliberately asymmetric around the central counts. Case widths are 1020 − 200 = **820**, 1080 − 140 = **940**, 1230 − 60 = **1170**, and 1470 − 50 = **1420**. Death widths are **490, 630, 775, 995** by the same subtraction. Later seven-day intervals are more uncertain than the nearer eight-day bridge because trend, access and reporting uncertainty accumulate. The broad upper tails preserve much of the previous forecast's uncertainty despite its downward centre revision. Tail sizes and the interior scenario spacing are explicit judgments under thin calibration data, not measured outbreak figures. Intermediate probability points are given in full below rather than inferred by a software distribution fit.

Judgment J5: dependence is strong and positive across horizons, but not perfect rank matching. A shared persistent level is combined with modest alternating reporting variation: the scenario tables use approximately +20/−20 cases or +10/−10 deaths in successive weekly increments around smooth scenario trajectories, reversing the sign in the next interval. This permits some weekly rank crossings and partial cancellation of reporting noise. The magnitude is smaller than the latest observed day-to-day range (cases 78 − 40 = 38; deaths 49 − 19 = 30), but is a judgment, not an estimated autocorrelation. Slow, shared uncertainty dominates; this makes cumulative tails conservative compared with independent weekly draws. Scenario 20 supplies the uppermost 5% probability mass, even though no output percentile exceeds 95%.

## Complete hand calculation ledger

Here N1 is the eight-day addition and N2–N4 are seven-day additions. S2 = N1 + N2, S3 = S2 + N3, S4 = S3 + N4. Every row is a complete predictive path, not a row of marginal quantiles. All entries are forecast assumptions or hand sums, not observations.

| Case scenario | N1 | N2 | N3 | N4 | S2 | S3 | S4 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 200 | 140 | 60 | 60 | 340 | 400 | 460 |
| 2 | 250 | 140 | 130 | 50 | 390 | 520 | 570 |
| 3 | 290 | 220 | 130 | 130 | 510 | 640 | 770 |
| 4 | 330 | 220 | 210 | 130 | 550 | 760 | 890 |
| 5 | 360 | 290 | 200 | 200 | 650 | 850 | 1050 |
| 6 | 390 | 280 | 270 | 190 | 670 | 940 | 1130 |
| 7 | 420 | 350 | 260 | 260 | 770 | 1030 | 1290 |
| 8 | 440 | 330 | 330 | 260 | 770 | 1100 | 1360 |
| 9 | 460 | 400 | 320 | 340 | 860 | 1180 | 1520 |
| 10 | 480 | 380 | 380 | 360 | 860 | 1240 | 1600 |
| 11 | 500 | 440 | 380 | 420 | 940 | 1320 | 1740 |
| 12 | 530 | 430 | 480 | 430 | 960 | 1440 | 1870 |
| 13 | 560 | 510 | 490 | 530 | 1070 | 1560 | 2090 |
| 14 | 600 | 520 | 590 | 570 | 1120 | 1710 | 2280 |
| 15 | 650 | 620 | 630 | 700 | 1270 | 1900 | 2600 |
| 16 | 710 | 650 | 760 | 770 | 1360 | 2120 | 2890 |
| 17 | 780 | 780 | 840 | 960 | 1560 | 2400 | 3360 |
| 18 | 880 | 870 | 1040 | 1130 | 1750 | 2790 | 3920 |
| 19 | 1020 | 1080 | 1230 | 1470 | 2100 | 3330 | 4800 |
| 20 | 1250 | 1300 | 1640 | 1880 | 2550 | 4190 | 6070 |

| Death scenario | N1 | N2 | N3 | N4 | S2 | S3 | S4 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 90 | 60 | 20 | 25 | 150 | 170 | 195 |
| 2 | 115 | 60 | 55 | 15 | 175 | 230 | 245 |
| 3 | 135 | 100 | 55 | 50 | 235 | 290 | 340 |
| 4 | 155 | 100 | 95 | 50 | 255 | 350 | 400 |
| 5 | 170 | 140 | 95 | 90 | 310 | 405 | 495 |
| 6 | 185 | 140 | 135 | 90 | 325 | 460 | 550 |
| 7 | 200 | 175 | 135 | 135 | 375 | 510 | 645 |
| 8 | 215 | 170 | 175 | 135 | 385 | 560 | 695 |
| 9 | 225 | 205 | 170 | 180 | 430 | 600 | 780 |
| 10 | 240 | 195 | 200 | 195 | 435 | 635 | 830 |
| 11 | 255 | 230 | 200 | 230 | 485 | 685 | 915 |
| 12 | 275 | 230 | 245 | 240 | 505 | 750 | 990 |
| 13 | 295 | 275 | 255 | 300 | 570 | 825 | 1125 |
| 14 | 320 | 285 | 315 | 330 | 605 | 920 | 1250 |
| 15 | 350 | 345 | 345 | 415 | 695 | 1040 | 1455 |
| 16 | 385 | 375 | 430 | 480 | 760 | 1190 | 1670 |
| 17 | 430 | 460 | 495 | 610 | 890 | 1385 | 1995 |
| 18 | 490 | 530 | 635 | 750 | 1020 | 1655 | 2405 |
| 19 | 580 | 690 | 795 | 1010 | 1270 | 2065 | 3075 |
| 20 | 740 | 890 | 1110 | 1390 | 1630 | 2740 | 4130 |

For example, case scenario 12 gives 530 + 430 = 960; 960 + 480 = 1440; 1440 + 430 = 1870. Death scenario 19 gives 580 + 690 = 1270; 1270 + 795 = 2065; 2065 + 1010 = 3075. The ledger records those same successive additions for every scenario.

Use the generalized-inverse quantile convention: Q(p) is the smallest integer whose cumulative probability is at least p. With twenty equally probable paths, the 5th, 10th, ..., 95th percentiles are ordered observations 1, 2, ..., 19. The median is ordered observation 10, not the average of observations 10 and 11. Ties are retained. These are nominal central intervals of a discrete elicited distribution; inclusion of boundary atoms and ties can make their probability coverage exceed the nominal level. They are not claimed to have demonstrated frequentist calibration.

| CSV field | lo90 | lo80 | lo70 | lo60 | lo50 | lo40 | lo30 | lo20 | lo10 | median | hi10 | hi20 | hi30 | hi40 | hi50 | hi60 | hi70 | hi80 | hi90 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Percentile | 5 | 10 | 15 | 20 | 25 | 30 | 35 | 40 | 45 | 50 | 55 | 60 | 65 | 70 | 75 | 80 | 85 | 90 | 95 |
| Ordered rank | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |

To reproduce every **new** CSV cell, sort the corresponding N column and take these nineteen ordered ranks. The following scenario orders make that entirely checkable by hand; either order of equal values gives the same result:

* Cases N1: 1 through 20. N2: 1,2,3,4,6,5,8,7,10,9,12,11,13,14,15,16,17,18,19,20. N3: 1,2,3,5,4,7,6,9,8,10,11,12,13,14,15,16,17,18,19,20. N4: 2,1,3,4,6,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20.
* Deaths N1: 1 through 20. N2: 1,2,3,4,5,6,8,7,10,9,11,12,13,14,15,16,17,18,19,20. N3: 1,2,3,4,5,6,7,9,8,10,11,12,13,14,15,16,17,18,19,20. N4: 2,1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20.

To reproduce every **cumulative** CSV cell, the N1, S2, S3 and S4 columns are already non-decreasing in scenario order. For percentile rank r, take the table's row r and add **8067** for cases or **3901** for deaths to the appropriate column. This rule and the full addition ledger specify every cumulative value without adding marginal new quantiles.

Examples and central/outer checks:

* Case cumulative medians: 8067 + 480 = **8547**; 8067 + 860 = **8927**; 8067 + 1240 = **9307**; 8067 + 1600 = **9667**.
* Death cumulative medians: 3901 + 240 = **4141**; 3901 + 435 = **4336**; 3901 + 635 = **4536**; 3901 + 830 = **4731**.
* Case +2 median is **8927**, whereas adding the two marginal medians would give 8067 + 480 + 400 = **8947**. Death +2 median is **4336**, whereas 3901 + 240 + 205 = **4346**. These differences explicitly implement imperfect dependence.
* Case +3 lo30 is 8067 + 1030 = **9097**; case +4 hi40 is 8067 + 2280 = **10347**. Death +2 hi20 is 3901 + 505 = **4406**; death +4 lo10 is 3901 + 780 = **4681**. The same anchor-addition rule covers all other interior percentiles.
* Case cumulative 90% endpoints are **8267–9087**, **8407–10167**, **8467–11397**, **8527–12867**. Their widths are **820, 1760, 2930, 4340**.
* Death cumulative 90% endpoints are **3991–4481**, **4051–5171**, **4071–5966**, **4096–6976**. Their widths are **490, 1120, 1895, 2880**.

## Manual self-check and limitations

The CSV has four horizons × two metrics × two types = **16 data rows**, with DRC as the only country and the exact requested header. All nineteen quantile columns per row are non-negative integers and ordered; ties are valid. At +1 the cumulative values are exactly their respective anchor plus the matching new quantile. At subsequent horizons cumulative values come from running sums on paths. Every path has non-negative additions, so cumulative quantiles are at least the anchor and non-decreasing across horizons; the ledger and output were manually checked for these properties. Confirmed deaths also remain below confirmed cases on every paired scenario. Dates and eight-day/seven-day interval definitions were checked manually.

The main limitations are unavailable completed prior targets, no usable report-delay distribution, no identified causal intervention effect, no contemporaneous national mobility trend, and no measured cross-horizon covariance. The twenty-scenario distribution is a transparent hand approximation with coarse probability resolution and strong persistence; very narrow central intervals should not be read as empirically precise. These constraints are reflected in broad tails and explicit judgment calls rather than unsupported precision about infections or response effectiveness.

Output: `forecasts/numbers/2026-09-29.csv`.
