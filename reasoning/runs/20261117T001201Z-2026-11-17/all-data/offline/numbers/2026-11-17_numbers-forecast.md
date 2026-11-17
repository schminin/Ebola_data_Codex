# DRC reported confirmed counts, issued 2026-11-17

This is a population-level forecast of reported confirmed cases and reported confirmed deaths, kept separate. All arithmetic, scenario construction, sorting and checks were done by hand. Tools were used to list/search/read repository files and write these literal artifacts; no scripts, calculators or code computed forecast values or intermediate quantities. No internet or Git was used. Only surveillance and high-level population-health findings were used; operational biological and clinical material was excluded.

## Frame, cutoff and anchor

The pipeline runtime contract supplies forecast_date **2026-11-17** and information cutoff **2026-11-17T00:37:04Z**. Source publication dates, rather than access dates, determine eligibility. Selected evidence was published no later than November 16. The current aggregate surveillance summaries were modified November 16; web summaries were modified November 17 at 00:25 or 00:35, before issue. Undated claims are not used for numerical adjustments.

The authoritative reference is `data/processed/DRC_numerical_data_daily.csv`, columns `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. Its last row is **2026-11-14**, with **11,376 cases and 5,568 deaths**. Both metrics are present, so neither needs carry-forward. The corresponding latest-value fields of `data/processed/DRC_numerical_data_daily_metadata.json` agree. Its `insp_fallback` identifies report 184, covering November 14; report histories in the current summaries date its publication November 15. The old metadata check timestamp is not the runtime date. Missing later observations are not zero additions.

November 17 is Tuesday. The first four Sundays strictly afterward are November 22, November 29, December 6 and December 13. November 14 to November 22 is eight days; successive additions of seven give **8, 15, 22, 29** days from anchor.

| Horizon | horizon_date | days_from_anchor | Dates covered by new | Interval length |
|---|---|---:|---|---:|
| +1 | 2026-11-22 | 8 | November 15–22 | 8 days |
| +2 | 2026-11-29 | 15 | November 23–29 | 7 days |
| +3 | 2026-12-06 | 22 | November 30–December 6 | 7 days |
| +4 | 2026-12-13 | 29 | December 7–13 | 7 days |

The bridge includes elapsed but unreported days before issue. All rows are DRC; no other-country counts enter the calculation. Suspected counts, recoveries and service census figures are not added to the confirmed targets.

## Sources actually inspected and their use

Directory discovery covered `data/processed/`, all four qualitative-summary directories, `data/web_research`, the mobility tree, `reasoning/` and `prior_forecasts/`. The current aggregate JSON summaries are newer than the named September run outputs. Selected dated records and safe fields were inspected, not all content of mixed-topic files. The only mounted prior for this exact task is November 10. No same-date result existed, so no version suffix is needed.

1. **National series and metadata:** the CSV header, recent rows through November 14, and relevant metadata fields above. Every observed national case/death count below comes from this CSV. Its gaps and selected auxiliary reporting-census values also inform reporting uncertainty; they do not redefine the targets.
2. **Context:** `data/context-summaries/context_summary.json`, final November 14 logistics, security-access and resource entries, published November 15. These describe supplier limitations in North Ubangi and response mobility/communication constraints with unspecified geography. They support uncertainty, not a quantified nationwide shock.
3. **Domestic activity:** `data/spread-summaries/spread_summary.json`, Watsa and Kambala descriptions and histories, published November 12–14. Recent notifications establish continued domestic activity. They are not extra cases to add to the national series, and notification dates do not establish onset dates or introduction pathways. Other-country records are excluded from the calculation.
4. **NPI activity:** `data/npi-summaries/npi_summary.json`, November 14 Yakoma outreach and Haut-Uele infrastructure-work entries, published November 15. Activity is continuing, but completion and effectiveness of planned work are not established. Only these high-level findings inform the forecast; no implementation advice is extracted.
5. **Pharmaceutical status:** `data/pharma-summaries/pharma_summary.json`, selected vaccination-status and coverage sentences for Haut-Uele (November 11–12, published November 12–13) and Tshopo (November 11, published November 12). These establish continuing vaccination and localized coverage reporting, not national coverage or a measured population effect. The latest pharmaceutical records were discovered by their provenance fields; unrelated technical passages were excluded. `data/web_research/effectiveness_summary.json` pharmaceutical topic/direction fields classify the available effectiveness evidence as `too_early`. No experimental or clinical implementation content was used. Benefit within the forecast window is possible and appears in lower scenarios, but no defensible national effect size or timing is available for a median multiplier.
6. **Acceptance:** `data/web_research/acceptance_summary.json`, recent funding-transparency topic/provenance fields and the August 23 U-Report willingness descriptions. The newer November 12 funding discussion is distant social commentary, not measured local acceptance. The survey measures stated willingness rather than uptake or observed cooperation, with unestablished representativeness and temporal change. It supplies no numerical national adjustment.
7. **Effectiveness and service disruption:** `data/web_research/effectiveness_summary.json`, November violence, capacity, resource-delivery, Komanda–Yedi strike and Butembo partial-restoration entries. Relevant publications run through November 16. The November 13–14 strike descriptions establish interrupted services and only partial restoration, without measured effects on transmission or mortality. Retellings of the same report are not independent evidence. Disruption may suppress current reporting and generate later catch-up; its immediate effect on reported counts need not be upward.
8. **Other findings:** `data/web_research/other_findings_summary.json`, November 14 parliamentary payment-announcement description and provenance. Announced payments do not establish implementation or resolution of arrears. This does not justify assuming prompt restoration.
9. **Independent epidemiological modelling and funding:** `data/web_research/flexible_summary.json`, “WHO/Imperial/INRB Rt, ascertainment and two-week projections,” published November 11 using data through November 8, and “IOM multi-country response financing shortfall,” published November 10. The first reports national modelled Rt 1.25 (1.09–1.42) and a two-week case projection of 1,880 (1,480–2,370); these are model outputs, not observed national counts. The summary does not sufficiently establish equivalence to notification-date confirmed additions. The second indicates a continuing financing shortfall, without a measured effect coefficient. These support upward risk and uncertain persistence. No ascertainment correction is applied, and regional/cross-country totals are not pooled with DRC counts.
10. **Mobility:** `data/processed/README_bdbv2026_mobility_data.md`, opening provenance fields of `data/raw/bdbv2026_mobility_data/manifest.json`, and the header/first rows of `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/raw/drc-bvd_ituri-cohort_subscriber-days-2026_06_08-v1.0-external.csv`. The inventory shows short-trip windows ending June 8, relocation estimates through April, displacement history ending in 2025, static routing and border means without a clear observation window. Subscriber presence days are not national population flows. Missingness and repeated cohort profiles further limit inference. No current November mobility trend can be estimated defensibly, so mobility supplies context without a numerical rate multiplier.
11. **Prior:** `reasoning/2026-11-10_numbers-forecast.md` and `prior_forecasts/numbers/2026-11-10.csv`. These are prior predictions, not current observations. Source claims contained only in the prior are not inherited as current evidence.

No selected alternative source supplies a verified same-date, same-definition national tally conflicting with the prescribed series. The independent two-week model projection is substantially above recent notification additions: 1,880 / 2 = **940 per week**, versus about **455 per week** in the recent reference series. That is a forecast/target discrepancy, not grounds to replace observed counts. Its timing and observation definition are insufficiently aligned for direct pooling; it informs direction and the upper tail instead. Historical discrepancies recounted in the prior are not newly verified observations.

## Recent dynamics and central forecast: hand arithmetic

Complete Saturday endpoints avoid confusing a multi-day report with a one-day spike.

| Date | Confirmed cases | Confirmed deaths |
|---|---:|---:|
| 2026-10-17 | 9455 | 4561 |
| 2026-10-24 | 9964 | 4841 |
| 2026-10-31 | 10467 | 5103 |
| 2026-11-07 | 10920 | 5323 |
| 2026-11-14 | 11376 | 5568 |

Cases: **9964 − 9455 = 509**, **10467 − 9964 = 503**, **10920 − 10467 = 453**, **11376 − 10920 = 456**. Latest change = (456 − 453) / 453 = 3 / 453, approximately **+0.7%**. Two-week mean = (453 + 456) / 2 = 909 / 2 = **454.5/week**. Four-week mean = (509 + 503 + 453 + 456) / 4 = (1012 + 909) / 4 = 1921 / 4 = **480.25/week**.

Deaths: **4841 − 4561 = 280**, **5103 − 4841 = 262**, **5323 − 5103 = 220**, **5568 − 5323 = 245**. Latest change = (245 − 220) / 220 = 25 / 220, approximately **+11.4%**. Two-week mean = (220 + 245) / 2 = 465 / 2 = **232.5/week**. Four-week mean = (280 + 262 + 220 + 245) / 4 = (542 + 465) / 4 = 1007 / 4 = **251.75/week**.

For November 8–14, daily case differences are **70, 52, 72, 83, 57, 62, 60**. Hand sum: 70 + 52 = 122; +72 = 194; +83 = 277; +57 = 334; +62 = 396; +60 = **456**. Death differences are **31, 33, 46, 38, 34, 27, 36**. Sum: 31 + 33 = 64; +46 = 110; +38 = 148; +34 = 182; +27 = 209; +36 = **245**. The final daily additions do not show a large national backlog release, but reporting dates alone cannot distinguish recent events from delayed reports.

The series has no November 2 row: November 1–3 changes, **10668 − 10532 = 136 cases** and **5198 − 5126 = 72 deaths**, cover two days. October 7–8 case/death cells are missing. The auxiliary suspected-isolation census changes from **651 on November 9** to **981, 1676, 1538, 1055, 1681** on November 10–14. This is a volatile service census, not confirmed incidence, and provides no conversion rate into future confirmed counts. It is not added to the forecast. There is insufficient evidence to estimate testing-scale changes, reporting-delay distributions or a backlog size. No correction for unreported infections is made.

**J1 — recent baseline.** Weight the latest complete week twice and the preceding week once. This is a recency judgment, not a fitted optimal weight. Cases: (2 × 456 + 453) / 3 = (912 + 453) / 3 = 1365 / 3 = **455/week**; 455 / 7 = **65/day**. Deaths independently: (2 × 245 + 220) / 3 = (490 + 220) / 3 = 710 / 3 = **236 2/3 per week**; dividing by seven gives 710 / 21, approximately **33.81/day**, rounded to **34/day**.

**J2 — modest forward increase, no imposed turning date.** Recent reported cases are essentially stable, while the new independent modelling and response interruptions strengthen upward risk. Use case daily marginal median rates **65, 68, 71, 74** across the four intervals: increments of three per day are judgmental, not inferred from Rt or a generation-time formula. The successive weekly-rate increases are 3/65 ≈ **4.6%**, 3/68 ≈ **4.4%**, and 3/71 ≈ **4.2%**. This gives N medians **65 × 8 = 520**, **68 × 7 = 476**, **71 × 7 = 497**, **74 × 7 = 518**. The smaller +2 total than +1 reflects seven versus eight days, not a prescribed downturn.

**J3 — deaths remain a separate process.** Use daily marginal median rates **34, 34, 35, 36**, allowing a delayed and smaller central response to possible worsening conditions. This is a qualitative lag assumption; the supplied aggregate series cannot identify an outcome-delay distribution. Death N medians are **34 × 8 = 272**, **34 × 7 = 238**, **35 × 7 = 245**, **36 × 7 = 252**. Deaths are not derived by multiplying current cases by a case-fatality fraction. Intervention benefits and disruptions can affect reported deaths differently from reported cases.

## Comparison with the mounted prior

The November 10 forecast anchored November 7 at **10,920 cases and 5,323 deaths**. Its November 15 target has passed, but the reference series stops on November 14. No completed-horizon forecast error or coverage score can therefore be calculated. November 22, November 29 and December 6 prior horizons remain future at issue. A Saturday observation is not substituted for a Sunday target.

For the observed seven-day portion November 8–14, the prior's central daily rates imply **68 × 7 = 476 cases** and **34 × 7 = 238 deaths**. Observed additions were 456 and 245, giving partial observed-minus-central discrepancies **456 − 476 = −20 cases** and **245 − 238 = +7 deaths**. These are approximately −20/476 = **−4.2%** and 7/238 = **+2.9%**. This is a partial rate diagnostic, not a score of the prior's eight-day predictive distribution. Its November 15 bridge medians were 544 and 272, with 90% intervals 240–1320 and 96–880; these cannot yet be scored against the actual target date.

The new bridge case median is **544 − 520 = 24 lower**, reflecting the updated baseline; the death bridge median remains **272**. Relative to the prior's level weekly case trajectory of 476, the present trajectory is initially lower in daily rate and then gently increasing; death weekly medians initially match the prior's 238 and then rise to 245 and 252. Fresh modelling and strike evidence support the later upward tilt and somewhat heavier upper tails. The partial diagnostic supports keeping the near-term baseline close to recent counts, not fitting a bias correction or narrowing tails based on an unobserved Sunday outcome. No older forecast is mounted for direct validation in this run.

## One joint predictive distribution

**J4 — probability and dependence.** Select one of the following **20 paired paths, each with probability 5%**, once for all four intervals and both metrics. N1 is the eight-day bridge; N2–N4 are seven-day increments. Same-number case and death paths are paired. Persistent outbreak and reporting conditions produce strong positive cross-horizon and cross-metric dependence. This is an approximation, not an estimated covariance or individual case-to-death model.

To allow limited reporting-timing variation, the N2 ranks reverse within pairs **5/6, 9/10 and 13/14**. Case reversals span **20, 16 and 50** reports; death reversals span **10, 8 and 35**. These perturbations preserve cumulative path order while ensuring cumulative quantiles are not calculated by adding marginal quantiles. Dependence remains near perfect positive rank dependence, deliberately retaining persistent adverse and favorable scenarios; weaker dependence would generally narrow cumulative uncertainty. No sudden national turning point is imposed.

**J5 — uncertainty and its limits.** The probabilities, tails and interior spacings are explicit elicitation judgments. Recent series variation anchors the center; reporting gaps, service disruption, uncertain intervention effects and the higher independent projection justify much wider asymmetric tails than recent week-to-week variation alone. Lower paths allow effective response, reduced activity or interrupted reporting; upper paths allow sustained adverse conditions and delayed-report catch-up. National intervention coverage and effect sizes are too thin to estimate separate multipliers. Possible benefits are included within the window without assuming they must occur.

For first-interval cases, the 5th/95th-percentile counts **240/1360** correspond to **30/170 per day** over eight days, around the 65/day median. Deaths **96/896** correspond to **12/112 per day**, around 34/day. Relative to the prior, first-interval upper endpoints increase by **1360 − 1320 = 40 cases** and **896 − 880 = 16 deaths**. Later upper endpoints expand further as uncertainty about sustained disruption and growth accumulates. The exact interior integers are judgmental probability-grid choices, specified completely below; they are not precise measurements supplied by sources. Values near the center are more densely spaced than upper-tail values. The twentieth path provides the highest 5% probability mass beyond the exported 95th percentile.

These are judgmentally calibrated predictive quantiles, not empirically validated coverage claims. The missing completed Sunday observation prevents empirical recalibration in this run. The finite distribution uses inverse-CDF quantiles without interpolation; inclusive interval coverage can exceed the nominal central probability because of 5% probability atoms. For example, the labelled 5th–95th interval contains paths 1–19, or 95% of this discrete model, although its endpoints are exactly the requested quantiles. This finite-grid limitation is explicit.

For each path, **S1 = N1; S2 = N1 + N2; S3 = S2 + N3; S4 = S3 + N4**. Reported cumulative counts are **11376 + Sh** for cases and **5568 + Sh** for deaths. The S columns are hand-calculated path sums. They fully specify the cumulative quantiles together with the anchors; there is no hidden simulation or fitting.

| Case path | N1 | N2 | N3 | N4 | S2 | S3 | S4 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 240 | 180 | 100 | 50 | 420 | 520 | 570 |
| 2 | 300 | 230 | 150 | 90 | 530 | 680 | 770 |
| 3 | 340 | 270 | 200 | 140 | 610 | 810 | 950 |
| 4 | 380 | 310 | 240 | 190 | 690 | 930 | 1120 |
| 5 | 410 | 360 | 280 | 240 | 770 | 1050 | 1290 |
| 6 | 440 | 340 | 320 | 290 | 780 | 1100 | 1390 |
| 7 | 460 | 400 | 360 | 340 | 860 | 1220 | 1560 |
| 8 | 480 | 430 | 400 | 400 | 910 | 1310 | 1710 |
| 9 | 500 | 476 | 450 | 460 | 976 | 1426 | 1886 |
| 10 | 520 | 460 | 497 | 518 | 980 | 1477 | 1995 |
| 11 | 550 | 530 | 550 | 590 | 1080 | 1630 | 2220 |
| 12 | 590 | 590 | 620 | 690 | 1180 | 1800 | 2490 |
| 13 | 640 | 700 | 710 | 810 | 1340 | 2050 | 2860 |
| 14 | 700 | 650 | 830 | 970 | 1350 | 2180 | 3150 |
| 15 | 780 | 820 | 990 | 1190 | 1600 | 2590 | 3780 |
| 16 | 880 | 980 | 1200 | 1490 | 1860 | 3060 | 4550 |
| 17 | 1000 | 1190 | 1480 | 1900 | 2190 | 3670 | 5570 |
| 18 | 1160 | 1480 | 1900 | 2480 | 2640 | 4540 | 7020 |
| 19 | 1360 | 1860 | 2500 | 3300 | 3220 | 5720 | 9020 |
| 20 | 1800 | 2500 | 3400 | 4500 | 4300 | 7700 | 12200 |

| Death path | N1 | N2 | N3 | N4 | S2 | S3 | S4 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 96 | 60 | 30 | 10 | 156 | 186 | 196 |
| 2 | 128 | 80 | 50 | 25 | 208 | 258 | 283 |
| 3 | 152 | 105 | 75 | 40 | 257 | 332 | 372 |
| 4 | 176 | 130 | 100 | 65 | 306 | 406 | 471 |
| 5 | 200 | 165 | 130 | 95 | 365 | 495 | 590 |
| 6 | 216 | 155 | 160 | 130 | 371 | 531 | 661 |
| 7 | 232 | 190 | 185 | 165 | 422 | 607 | 772 |
| 8 | 248 | 210 | 210 | 195 | 458 | 668 | 863 |
| 9 | 256 | 238 | 230 | 225 | 494 | 724 | 949 |
| 10 | 272 | 230 | 245 | 252 | 502 | 747 | 999 |
| 11 | 288 | 265 | 280 | 300 | 553 | 833 | 1133 |
| 12 | 312 | 300 | 330 | 370 | 612 | 942 | 1312 |
| 13 | 344 | 380 | 400 | 470 | 724 | 1124 | 1594 |
| 14 | 384 | 345 | 500 | 620 | 729 | 1229 | 1849 |
| 15 | 440 | 470 | 650 | 830 | 910 | 1560 | 2390 |
| 16 | 512 | 600 | 850 | 1120 | 1112 | 1962 | 3082 |
| 17 | 608 | 780 | 1120 | 1530 | 1388 | 2508 | 4038 |
| 18 | 736 | 1040 | 1500 | 2100 | 1776 | 3276 | 5376 |
| 19 | 896 | 1400 | 2050 | 2900 | 2296 | 4346 | 7246 |
| 20 | 1200 | 1900 | 2900 | 4100 | 3100 | 6000 | 10100 |

## Exact mapping from ledger to every CSV value

Quantile columns left to right correspond to probabilities **5%, 10%, 15%, 20%, 25%, 30%, 35%, 40%, 45%, 50%, 55%, 60%, 65%, 70%, 75%, 80%, 85%, 90%, 95%**. Thus lo90 is the 5th percentile, lo10 is the 45th, median the 50th, hi10 the 55th and hi90 the 95th. Under equal 5% path weights, the quantile at probability j/20 is sorted position j, for j = 1 through 19.

For **new +1, +3 and +4**, read the corresponding N column in path order 1–19. For **new +2**, read N2 in path order **1, 2, 3, 4, 6, 5, 7, 8, 10, 9, 11, 12, 14, 13, 15, 16, 17, 18, 19**. For **cumulative +1**, add the metric's anchor to N1 in path order 1–19. For **cumulative +2, +3 and +4**, add the anchor to S2, S3 or S4 respectively in path order 1–19. All S columns are already ordered. These rules identify the exact input, addition and rank for every exported value.

Examples of the hand additions and non-additive quantiles:

- Case path 10: 520 + 460 = **980**; +497 = **1477**; +518 = **1995**. Adding 11376 gives cumulative medians **11896, 12356, 12853, 13371**. In particular, 11376 + 520 + the marginal N2 median 476 = **12372**, which is not the correct +2 cumulative median **12356**.
- Death path 10: 272 + 230 = **502**; +245 = **747**; +252 = **999**. Adding 5568 gives cumulative medians **5840, 6070, 6315, 6567**. Summing marginal medians at +2 instead would give 5568 + 272 + 238 = **6078**, not **6070**.
- Case path 19: 1360 + 1860 = **3220**; +2500 = **5720**; +3300 = **9020**. Cumulative upper endpoints are 11376 + 1360 = **12736**, +3220 = **14596**, +5720 = **17096**, +9020 = **20396**.
- Death path 19: 896 + 1400 = **2296**; +2050 = **4346**; +2900 = **7246**. Cumulative upper endpoints are 5568 + 896 = **6464**, +2296 = **7864**, +4346 = **9914**, +7246 = **12814**.
- Case +2 lo50 uses path 5 S2 = 410 + 360 = **770**: 11376 + 770 = **12146**. Its marginal new lo50 instead uses path 6 N2 = **340**. Death +2 hi30 uses path 13 S2 = 344 + 380 = **724**: 5568 + 724 = **6292**; its new hi30 is path 14 N2 = **345**.

The 90% endpoint and width checks are:

| Metric/type | +1 endpoints | +2 endpoints | +3 endpoints | +4 endpoints |
|---|---|---|---|---|
| Cases new | 240–1360 | 180–1860 | 100–2500 | 50–3300 |
| Cases cumulative | 11616–12736 | 11796–14596 | 11896–17096 | 11946–20396 |
| Deaths new | 96–896 | 60–1400 | 30–2050 | 10–2900 |
| Deaths cumulative | 5664–6464 | 5724–7864 | 5754–9914 | 5764–12814 |

New case widths: **1360 − 240 = 1120**, **1860 − 180 = 1680**, **2500 − 100 = 2400**, **3300 − 50 = 3250**. New death widths: **896 − 96 = 800**, **1400 − 60 = 1340**, **2050 − 30 = 2020**, **2900 − 10 = 2890**. Later lead-time uncertainty outweighs the bridge's extra day. The +1 duration is reflected explicitly in its central values and daily-rate tail interpretation.

Cumulative case widths: **12736 − 11616 = 1120**, **14596 − 11796 = 2800**, **17096 − 11896 = 5200**, **20396 − 11946 = 8450**. Cumulative death widths: **6464 − 5664 = 800**, **7864 − 5724 = 2140**, **9914 − 5754 = 4160**, **12814 − 5764 = 7050**. Strong persistence makes uncertainty accumulate; these widths are properties of the joint paths, not independent weekly error bars.

## Manual self-check and limitations

The CSV has **2 metrics × 2 types × 4 horizons = 16 rows**, with the exact requested header, eight identifier fields and nineteen quantile fields. Values were checked against the ledger and anchor-addition rule by hand. All are non-negative integers. N1, N3, N4 and every S column are ordered; N2 is ordered under the stated permutation. Therefore every row satisfies lo90 ≤ lo80 ≤ ... ≤ lo10 ≤ median ≤ hi10 ≤ ... ≤ hi90.

Every path has non-negative increments, so cumulative counts are at least the anchor and non-decreasing across horizons; ordered marginal quantiles inherit both properties. At +1 all cumulative quantiles equal the anchor plus their matching new quantiles. Dates, bridge length and later seven-day intervals follow the frame table. Paired cumulative deaths remain below cumulative cases on every path. Downward retrospective revisions are excluded by the required non-negative increment construction.

Data are too thin to demonstrate empirical interval calibration, estimate cross-horizon covariance, distinguish backlog from recent incidence, infer current national mobility effects, quantify national intervention effects or reliably estimate outcome/reporting lags. The explicit judgmental distribution documents those limits. Forecast targets are reported confirmed counts only; these artifacts do not forecast curve-shape change, spillover or under-ascertainment.

Outputs: `forecasts/numbers/2026-11-17.csv` and `reasoning/2026-11-17_numbers-forecast.md`.
