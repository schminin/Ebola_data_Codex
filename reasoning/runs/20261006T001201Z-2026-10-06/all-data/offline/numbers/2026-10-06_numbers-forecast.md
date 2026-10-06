# DRC reported confirmed counts: 2026-10-06

This is a population-level forecast of reported confirmed cases and reported confirmed deaths, kept as separate metrics. It does not estimate infections, under-ascertainment, spillover, or the probability of a curve-shape change. All forecast arithmetic, sorting, and checks were done by hand. Tools only listed, searched, read, or wrote files; no computational scripts, calculators, simulations, network retrieval, or Git commands were used. Only high-level epidemiological and response-status findings were retained from mixed sources; operational biological and clinical material was excluded from the forecast and this record.

## Frame

The runtime contract fixes forecast_date at **2026-10-06** and the information cutoff at **2026-10-06T14:39:38Z**. The reference file is `data/processed/DRC_numerical_data_daily.csv`; the target columns are `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. Its latest row on or before cutoff is **2026-10-02: 8,442 cases and 4,080 deaths**, both present. This is the common anchor. No later missing report is treated as zero incidence or as a repeated cumulative observation.

October 6 is Tuesday. The first four Sundays strictly after issue date are October 11, October 18, October 25, and November 1. October 11 minus October 2 is 9 days; 9 + 7 = 16; 16 + 7 = 23; 23 + 7 = 30. The last calculation can also be checked as 31 − 2 + 1 = 30 days across the month boundary.

| Horizon | Horizon date | Days from anchor | New interval, inclusive | Length |
|---|---|---:|---|---:|
| +1 | 2026-10-11 | 9 | October 3–11 | 9 days |
| +2 | 2026-10-18 | 16 | October 12–18 | 7 days |
| +3 | 2026-10-25 | 23 | October 19–25 | 7 days |
| +4 | 2026-11-01 | 30 | October 26–November 1 | 7 days |

The bridge includes the four unobserved reporting dates October 3–6 as well as the five dates after issue. It must not be shortened to five or seven days.

## Repository evidence and cutoff discipline

Directory discovery found the current aggregate summaries listed below, alongside older named run logs dated September 26 and 28. The aggregates contain newer material and were used preferentially. The latest relevant surveillance and response entries read refer to October 2 observations published October 3; the latest news/social material used for qualitative context was published by October 4. October 6 access dates alone do not establish publication eligibility. Undated allegations were given no forecast weight. No source after the shared cutoff was used, and no linked website was visited.

1. `data/processed/DRC_numerical_data_daily.csv`: the complete national series through October 2 was read. All observed national case/death values and differences below trace to this file. Suspected, recovered, and other count columns are excluded from the target.
2. `data/processed/DRC_numerical_data_daily_metadata.json`: latest values agree with the series. Its old top-level check timestamp is not substituted for the runtime cutoff. It records an October 1 parser conflict: parser values 4 cases and 2 deaths versus retained national values 8,376 and 4,042. Those parser outputs are not credible substitute national cumulative counts. An older August 25 death disagreement is upstream 2,755 versus retained 2,744. I use the processed series throughout and do not average disagreements. The October 2 publication provenance is also corroborated by the context and spread summaries, despite an inconsistent report filename containing October 1.
3. `data/context-summaries/context_summary.json`: newest entries include October 2 data published October 3. Some Ituri confirmed deaths remain unallocated to health zones; that is a subnational allocation gap, not a reason to remove deaths from the national anchor. Bas-Uele vaccination financing is constrained, and routine service use is reported to have declined at assessed Haut-Uele facilities. These findings support uncertain reporting and response continuity; they provide no national numerical adjustment.
4. `data/spread-summaries/spread_summary.json`: the newest Alimbongo entry identifies a newly affected DRC health zone on October 2, published October 3. It supports geographically heterogeneous persistence. The summary does not establish its introduction pathway. No other country's counts or cross-border forecasts enter this artifact.
5. `data/npi-summaries/npi_summary.json`: recent entries describe continuing community engagement, improved facility separation in Bunia by September 30, and construction of a Tshopo facility reported October 1 with no opening date. These allow improvement scenarios during the forecast window, but construction and activities alone do not identify an effect size or completion schedule. No procedural details are used.
6. `data/pharma-summaries/pharma_summary.json`: selected dated, high-level vaccination-status sentences through October 2, published October 3, show rollout continuing in Bas-Uele and Ituri. Selected coverage/status text also flags an unsettled target denominator and geographically uneven rollout. Unspecified facility vaccination is not assumed to be Ebola-specific protection. `data/web_research/effectiveness_summary.json` classifies the therapeutic and repurposed-vaccine effectiveness topics as `too_early`; only topic/status fields were used for these mixed entries. No measured national effectiveness or uptake-to-outcome relationship can be extracted defensibly. Consequently there is no fixed vaccine or therapeutic discount. Benefits are possible within four weeks and are represented in lower-count paths alongside continuing non-pharmaceutical response; they are neither assumed certain nor categorically excluded.
7. `data/web_research/acceptance_summary.json`: October 1 reports describe resistance in outlying Butembo areas and differing community/authority accounts in Beni. An October 4 self-described outreach worker's social-media account is unverified and adds no quantitative information. Undated older reposts and unsupported allegations were excluded. There is no national acceptance percentage suitable for multiplying counts.
8. `data/web_research/effectiveness_summary.json`: the updated national-downtrend topic includes the October 2–3 ministerial improvement claims and Africa CDC's caution that falling reports may partly reflect insecurity and poor cooperation. The Kigonze service-loss entry, published October 2, reports lost response capacity with no quantified transmission effect or confirmed restoration. Beni outreach criticism, published October 1, likewise has no measured impact. Official improvement claims cannot override the latest reference-series increase in weekly additions.
9. `data/web_research/other_findings_summary.json`: October 2 reporting describes the September 29 Kigonze fire and a Bunia wage protest. Responsibility for the fire is not independently established; the protest does not establish a new work stoppage or resolution of wage arrears. Reposted reports are not counted as independent evidence. These findings widen uncertainty about access and reporting, without assigning an incident-specific numerical penalty.
10. `data/web_research/flexible_summary.json`: the September 1 climate outlook gives no quantified Ebola effect, so it receives no numerical coefficient. September 24 and 30 financing accounts explicitly distinguish pledges from disbursements and use different accounting scopes. Pledges are not assumed to have become effective national response capacity by a particular forecast date.
11. Mobility: `data/processed/README_bdbv2026_mobility_data.md`, the beginning/provenance of `data/raw/bdbv2026_mobility_data/manifest.json`, and the header/initial observations in `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/raw/drc-bvd_ituri-cohort_subscriber-days-2026_06_08-v1.0-external.csv` were read. The README inventories the latest available families: short-trip cohort windows end June 8, relocations end in April, displacement data end in 2025, road data are static, and border means lack an averaging window. Flowminder/Vodacom subscriber presence days are not population movement counts. Missingness, repeated cohort-origin profiles, and a March direction ambiguity further limit use. These sources provide no defensible October national-count multiplier. They inform structural uncertainty only; no spillover estimate is produced.
12. Prior artifacts actually read: `reasoning/2026-09-29_numbers-forecast.md` and `prior_forecasts/numbers/2026-09-29.csv`. Their assumptions were reassessed against the updated series. The previous reasoning's statement that September 16 deaths were missing does not apply to this snapshot: the current reference row contains 3,605. The current file takes precedence.

Except for explicitly identified source-conflict values, historical counts are taken solely from the national series. Qualitative evidence is not used to inflate reported counts toward an unobserved infection total.

## Dynamics and central forecast: hand arithmetic

Recent Friday endpoints give comparable complete seven-day intervals:

| Date | Confirmed cases | Confirmed deaths |
|---|---:|---:|
| 2026-09-04 | 6522 | 3134 |
| 2026-09-11 | 7113 | 3437 |
| 2026-09-18 | 7614 | 3676 |
| 2026-09-25 | 7989 | 3852 |
| 2026-10-02 | 8442 | 4080 |

Case additions: 7113 − 6522 = **591**; 7614 − 7113 = **501**; 7989 − 7614 = **375**; 8442 − 7989 = **453**. The latest ratio is 453/375 = **1.208**, a 20.8% rise after the preceding decline. The two-week mean is (375 + 453)/2 = 828/2 = **414 per week**. The four-week mean is (591 + 501 + 375 + 453)/4 = 1920/4 = **480 per week**. The latest level lies between these summaries.

Death additions: 3437 − 3134 = **303**; 3676 − 3437 = **239**; 3852 − 3676 = **176**; 4080 − 3852 = **228**. Latest ratio: 228/176 = 57/44 ≈ **1.295**, about a 29.5% rise. Two-week mean: (176 + 228)/2 = 404/2 = **202**; four-week mean: (303 + 239 + 176 + 228)/4 = 946/4 = **236.5**. Deaths are forecast from their own reported series, not from a fixed case-fatality fraction.

Reporting-artifact check: September 26–October 2 daily case additions are **78, 49, 55, 53, 76, 76, 66**. Their hand sum is 78 + 49 = 127; +55 = 182; +53 = 235; +76 = 311; +76 = 387; +66 = **453**. Death additions are **49, 23, 30, 28, 36, 24, 38**: 49 + 23 = 72; +30 = 102; +28 = 130; +36 = 166; +24 = 190; +38 = **228**. Several later case reports are elevated, rather than just one anomalous day. This does not prove renewed transmission or exclude catch-up reporting. There is no usable contemporary delay distribution or comparable surveillance-volume denominator in the evidence read; no delay deconvolution or testing-scale correction is imposed. Missing October 3–6 reports widen bridge uncertainty. Subnational death allocation issues do not establish a national missing-death adjustment.

**Judgment J1, central level:** use the latest complete week's rate, rounded for a transparent hand forecast. Cases: 453/7 = 64 + 5/7 ≈ 64.71 per day, rounded to **65**, hence **455 per seven days**. Deaths: 228/7 = 32 + 4/7 ≈ 32.57; choose **32 per day**, hence **224 per seven days**, a small downward shrinkage toward the preceding lower week. These are forecast choices, not additional observations. The case level is close to the latest complete week; the death choice is 228 − 224 = 4 below its latest week. Neither change is a claimed intervention effect.

**Judgment J2, bridge:** cases 65 × 9 = **585**; deaths 32 × 9 = **288**. These are the first-interval marginal medians. Scaling to nine days accommodates all dates between the anchor and first Sunday.

**Judgment J3, persistence:** subsequent marginal medians remain **455 cases** and **224 deaths** per week. One rising week after a decline does not establish a sustainable growth rate, and contested qualitative improvement claims do not establish further decline. I therefore withdraw the prior's declining central trajectory, retain the recent level, and put decline and growth into the predictive scenarios. No additional turning date is imposed. For a consistency check only, 224/455 ≈ 49.2%, while 228/453 ≈ 50.3%; these are reported-increment ratios, not individual fatality risks. The two metrics have separate spreads and scenario trajectories.

## Previous forecast diagnostic

The September 29 forecast anchored on September 26 at **8,067 cases and 3,901 deaths**, with October 4 eight-day new medians **480 and 240**, and cumulative medians **8,547 and 4,141**. October 4 has passed at this issue time, but the reference series stops October 2. Thus **there is no complete prior target observation to score**. Later prior Sundays have not passed. No carry-forward value is substituted for October 4.

The six observed days September 27–October 2 produced 8442 − 8067 = **375 cases** and 4080 − 3901 = **179 deaths**. A clearly labelled uniform-accrual diagnostic prorates the old first-interval medians: 480 × 6/8 = **360** and 240 × 6/8 = **180**. Differences are 375 − 360 = **+15** cases, or 15/360 ≈ **4.2%**, and 179 − 180 = **−1** death, or −1/180 ≈ **−0.6%**. This is reassuring about the old near-term level, not a completed forecast error or a test of quantile coverage.

The newer complete weekly rise motivates lifting the old weekly bases from 420 to 455 cases (35/420 ≈ **8.3%**) and 210 to 224 deaths (14/210 ≈ **6.7%**) and removing the old subsequent declines. I retain broad tails because there is no completed target available to establish over- or undercoverage. Interval calibration is judgmental and nominal; demonstrated empirical calibration is not claimed.

## Joint distribution, uncertainty, and hand ledger

**Judgment J4:** use twenty equally likely complete scenarios, each with probability **5%**, jointly specifying the four case increments and four death increments. Select one scenario once for the whole path. Lower scenarios allow continuing improvement and/or fewer reports within the window; upper scenarios allow persistence, renewed growth, delayed reports arriving, and response disruption. These are reported-count possibilities, with no ascertainment multiplier. Rollout and response improvements support lower paths; uneven acceptance, financing, access and lost capacity support wide upper tails. The evidence does not identify scenario probabilities or an intervention coefficient; all scenario spacings below are explicit elicited assumptions constrained by J1–J3.

**Judgment J5, dependence:** a common persistent scenario level dominates across weeks and across metrics. Small alternating week-to-week reporting variation allows rank crossings, so dependence is strong and positive but not perfectly rank-preserving. Around the central scenario, case N2 is 435 while its marginal median is 455, a difference of **20**, and death N2 is 214 while its marginal median is 224, a difference of **10**. These perturbations are modest compared with latest daily ranges: cases 78 − 49 = **29**, deaths 49 − 23 = **26**. This is a scale check, not an estimate of covariance. Later spreads reflect growing trend and reporting uncertainty. Shared persistence makes cumulative uncertainty wider than under independent weekly draws.

N1 below is the nine-day bridge; N2–N4 each cover seven days. S2 = N1 + N2; S3 = S2 + N3; S4 = S3 + N4. These columns are hand additions, and every row is a path, not a collection of matching marginal percentiles.

| Case scenario | N1 | N2 | N3 | N4 | S2 | S3 | S4 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 270 | 170 | 90 | 60 | 440 | 530 | 590 |
| 2 | 330 | 170 | 150 | 50 | 500 | 650 | 700 |
| 3 | 380 | 240 | 150 | 140 | 620 | 770 | 910 |
| 4 | 420 | 230 | 230 | 130 | 650 | 880 | 1010 |
| 5 | 460 | 310 | 230 | 220 | 770 | 1000 | 1220 |
| 6 | 490 | 300 | 300 | 210 | 790 | 1090 | 1300 |
| 7 | 520 | 380 | 300 | 310 | 900 | 1200 | 1510 |
| 8 | 550 | 360 | 390 | 300 | 910 | 1300 | 1600 |
| 9 | 565 | 455 | 370 | 420 | 1020 | 1390 | 1810 |
| 10 | 585 | 435 | 455 | 455 | 1020 | 1475 | 1930 |
| 11 | 610 | 500 | 455 | 520 | 1110 | 1565 | 2085 |
| 12 | 640 | 490 | 560 | 510 | 1130 | 1690 | 2200 |
| 13 | 680 | 590 | 560 | 650 | 1270 | 1830 | 2480 |
| 14 | 720 | 580 | 680 | 660 | 1300 | 1980 | 2640 |
| 15 | 780 | 710 | 720 | 850 | 1490 | 2210 | 3060 |
| 16 | 850 | 750 | 880 | 920 | 1600 | 2480 | 3400 |
| 17 | 940 | 900 | 980 | 1180 | 1840 | 2820 | 4000 |
| 18 | 1060 | 1020 | 1240 | 1430 | 2080 | 3320 | 4750 |
| 19 | 1250 | 1260 | 1490 | 1840 | 2510 | 4000 | 5840 |
| 20 | 1500 | 1580 | 1920 | 2380 | 3080 | 5000 | 7380 |

| Death scenario | N1 | N2 | N3 | N4 | S2 | S3 | S4 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 115 | 70 | 30 | 25 | 185 | 215 | 240 |
| 2 | 145 | 70 | 65 | 20 | 215 | 280 | 300 |
| 3 | 170 | 110 | 65 | 65 | 280 | 345 | 410 |
| 4 | 195 | 100 | 105 | 60 | 295 | 400 | 460 |
| 5 | 215 | 145 | 105 | 110 | 360 | 465 | 575 |
| 6 | 235 | 140 | 145 | 100 | 375 | 520 | 620 |
| 7 | 250 | 180 | 145 | 155 | 430 | 575 | 730 |
| 8 | 265 | 170 | 195 | 150 | 435 | 630 | 780 |
| 9 | 278 | 224 | 185 | 210 | 502 | 687 | 897 |
| 10 | 288 | 214 | 224 | 224 | 502 | 726 | 950 |
| 11 | 305 | 250 | 224 | 260 | 555 | 779 | 1039 |
| 12 | 325 | 240 | 280 | 255 | 565 | 845 | 1100 |
| 13 | 345 | 290 | 285 | 330 | 635 | 920 | 1250 |
| 14 | 370 | 285 | 350 | 345 | 655 | 1005 | 1350 |
| 15 | 410 | 355 | 385 | 465 | 765 | 1150 | 1615 |
| 16 | 455 | 390 | 475 | 530 | 845 | 1320 | 1850 |
| 17 | 515 | 480 | 550 | 680 | 995 | 1545 | 2225 |
| 18 | 590 | 560 | 710 | 850 | 1150 | 1860 | 2710 |
| 19 | 700 | 730 | 900 | 1150 | 1430 | 2330 | 3480 |
| 20 | 880 | 960 | 1230 | 1590 | 1840 | 3070 | 4660 |

Examples of the ledger arithmetic: case scenario 11 gives 610 + 500 = 1110; 1110 + 455 = 1565; 1565 + 520 = 2085. Death scenario 17 gives 515 + 480 = 995; 995 + 550 = 1545; 1545 + 680 = 2225. Every other S cell is formed by the same successive addition shown in its row. Scenario 20 supplies the uppermost 5% probability mass even though output percentiles stop at 95%.

## Every CSV value: quantile extraction and anchor addition

Use the generalized-inverse convention Q(p) = the smallest count with cumulative probability at least p. With twenty equal-probability scenarios, the 5th, 10th, ..., 95th percentiles are ordered observations 1, 2, ..., 19. The median is observation 10, not an average of observations 10 and 11. Boundary atoms and ties can make closed interval coverage exceed its nominal central probability. This finite elicited distribution is a transparent hand approximation, not a fitted model with verified coverage.

| CSV field | lo90 | lo80 | lo70 | lo60 | lo50 | lo40 | lo30 | lo20 | lo10 | median | hi10 | hi20 | hi30 | hi40 | hi50 | hi60 | hi70 | hi80 | hi90 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Percentile | 5 | 10 | 15 | 20 | 25 | 30 | 35 | 40 | 45 | 50 | 55 | 60 | 65 | 70 | 75 | 80 | 85 | 90 | 95 |
| Ordered rank | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |

For every **new** row, sort the relevant N column and take ranks 1–19. The explicit scenario orders below make every cell reproducible without software. Equal-valued scenarios can be interchanged:

- Cases N1: 1–20. N2: 1,2,4,3,6,5,8,7,10,9,12,11,14,13,15,16,17,18,19,20. N3: 1,2,3,4,5,6,7,9,8,10,11,12,13,14,15,16,17,18,19,20. N4: 2,1,4,3,6,5,8,7,9,10,12,11,13,14,15,16,17,18,19,20.
- Deaths N1: 1–20. N2: 1,2,4,3,6,5,8,7,10,9,12,11,14,13,15,16,17,18,19,20. N3: 1,2,3,4,5,6,7,9,8,10,11,12,13,14,15,16,17,18,19,20. N4: 2,1,4,3,6,5,8,7,9,10,12,11,13,14,15,16,17,18,19,20.

For every **cumulative** row, N1, S2, S3 and S4 are already non-decreasing in scenario order. Take row r of the applicable column for ordered rank r, then add **8442** for cases or **4080** for deaths. This rule, the complete S ledger, and the rank mapping specify every CSV cell; no sum of marginal new quantiles is used.

Hand checks of medians:

- Cases: 8442 + 585 = **9027**; 8442 + 1020 = **9462**; 8442 + 1475 = **9917**; 8442 + 1930 = **10372**.
- Deaths: 4080 + 288 = **4368**; 4080 + 502 = **4582**; 4080 + 726 = **4806**; 4080 + 950 = **5030**.
- Adding marginal case medians at +2 would instead give 8442 + 585 + 455 = **9482**, which is 20 too high for this joint distribution's cumulative median. For deaths it would give 4080 + 288 + 224 = **4592**, which is 10 too high. Rank crossings and ties, not arithmetic inconsistency, explain the differences.
- Interior examples: case +3 hi10 = 8442 + 1565 = **10007**; case +4 lo10 = 8442 + 1810 = **10252**. Death +3 lo10 = 4080 + 687 = **4767**; death +4 hi10 = 4080 + 1039 = **5119**.

The central 90% interval arithmetic is:

| Metric/type | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| Cases new | 270–1250 | 170–1260 | 90–1490 | 50–1840 |
| Cases cumulative | 8712–9692 | 8882–10952 | 8972–12442 | 9032–14282 |
| Deaths new | 115–700 | 70–730 | 30–900 | 20–1150 |
| Deaths cumulative | 4195–4780 | 4265–5510 | 4295–6410 | 4320–7560 |

Case new widths: 1250 − 270 = **980**; 1260 − 170 = **1090**; 1490 − 90 = **1400**; 1840 − 50 = **1790**. Death new widths: 700 − 115 = **585**; 730 − 70 = **660**; 900 − 30 = **870**; 1150 − 20 = **1130**. Despite a nine-day first interval, increasing uncertainty about trend and reporting makes later seven-day intervals wider. Upper tails are longer because renewed growth and reporting catch-up can increase counts much more than the non-negative floor permits decreases.

Cumulative case widths: 9692 − 8712 = **980**; 10952 − 8882 = **2070**; 12442 − 8972 = **3470**; 14282 − 9032 = **5250**. Cumulative death widths: 4780 − 4195 = **585**; 5510 − 4265 = **1245**; 6410 − 4295 = **2115**; 7560 − 4320 = **3240**. Widths expand because the same persistence uncertainty affects several intervals, while some reporting variation cancels.

## Manual self-check and limits

The artifact has 2 metrics × 2 types × 4 horizons = **16 data rows**, DRC only, and the exact requested header with nineteen ordered quantile fields. The rank extraction was checked against each N column and the cumulative cells against anchor plus the S ledger. All counts are non-negative integers; every row is ordered. At +1 every cumulative quantile equals its matching new quantile plus the anchor. Every scenario has non-negative increments, guaranteeing cumulative quantiles remain above the anchor and non-decreasing across horizons; the output columns were also checked manually. Death totals remain below case totals on every paired scenario. Dates and the nine-day/seven-day interval definitions were checked by hand.

The evidence supports a national reported-count forecast but is too thin for empirical coverage calibration, identified causal intervention effects, a fitted report-delay correction, contemporaneous national mobility effects, or an estimated cross-horizon covariance. The finite scenarios make these judgments auditable but cannot remove those limitations. Very narrow central intervals should not be read as empirical precision.

Output: `forecasts/numbers/2026-10-06.csv`. Reasoning: `reasoning/2026-10-06_numbers-forecast.md`. Directory discovery found no existing October 6 artifacts, so no rerun suffix was required.
