# 2026-09-01 combined offline forecast: DRC and Uganda

## Scope, evidence, and shared frame

This is a non-actionable, population-level forecast of reported confirmed counts, turning-point regimes, cross-border probabilities, reporting completeness, and reporting delay.  The run is offline and counts-only, with shared issue time `2026-09-01T16:01:42Z`, frozen source commit `db1d6c81512cfb49f3f95bc5558c64430c33bd41`, and task identifier `all`.  I used only repository files and read the numerical series, metadata, and prior companion once for this pass:

- `data/processed/DRC_numerical_data_daily.csv`
- `data/processed/DRC_numerical_data_daily_metadata.json`
- `data/processed/uganda/numerical_data_uganda_cases.csv`
- `data/processed/uganda/numerical_data_uganda_numerical_values.csv`
- `data/processed/uganda/numerical_data_uganda_metadata.json`
- `reasoning/2026-09-01_all-forecast.md` as the prior calibration document
- the five dated files under `prior_forecasts/all/` as prior forecast solutions for comparison/calibration only

The DRC metadata and processed numerical file both identify 2026-08-30 as the latest endpoint, with 6,100 reported confirmed cases and 2,950 reported confirmed deaths.  I therefore use 2026-08-30 as the DRC anchor despite the prior document's earlier anchor.  The Uganda metadata identifies 2026-07-28 as the latest dashboard snapshot, with 20 reported confirmed cases; the Uganda numerical-values file gives 2 cumulative deaths, 15 imported cases, and 5 local cases.  The Uganda case series is flat at 20 from 2026-06-21 through its 2026-07-28 endpoint, so Uganda is anchored at 2026-07-28 and its most recent represented reporting week ends Sunday 2026-07-26.

The affected set is `DRC;Uganda`.  The neighbour set is `Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya`.  Reporting week-ending is Sunday: the four common forecast endpoints are 2026-09-06, 2026-09-13, 2026-09-20, and 2026-09-27.  DRC `days_from_anchor` are 7, 14, 21, 28; Uganda values are 40, 47, 54, 61.  The spread file has one anchor field, so it uses the latest active hotspot anchor, DRC 2026-08-30; country-specific anchors are retained in the other files.

## 1. Reported cases and deaths

The forecast basis is the repository's cumulative confirmed columns; weekly-new values are differences between cumulative observations.  No suspected count is substituted for confirmed count.

The recent DRC arithmetic is:

- 2026-08-09 to 2026-08-16: cases `5,021 - 4,381 = 640`; deaths `2,378 - 2,011 = 367`.
- 2026-08-16 to 2026-08-23: cases `5,584 - 5,021 = 563`; deaths `2,680 - 2,378 = 302`.
- 2026-08-23 to 2026-08-30: cases `6,100 - 5,584 = 516`; deaths `2,950 - 2,680 = 270`.

Thus the latest weekly case increment is 516 and the preceding increment is 563, a ratio of `516/563 = 0.917`; the corresponding death ratio is `270/302 = 0.894`.  These are consistent with modest deceleration, but the series also contains missing dates and fallback/merge artifacts, so the central case path is rounded to 500, 490, 475, 460 weekly reported cases and the death path to 255, 250, 245, 240.  No pharmaceutical-driven decline is assumed.

Cumulative medians are running sums from the anchor: cases `6,100 + (500, 490, 475, 460) = (6,600, 7,090, 7,565, 8,025)` and deaths `2,950 + (255, 250, 245, 240) = (3,205, 3,455, 3,700, 3,940)`.  Every cumulative interval is likewise the anchor plus the running sum of its weekly-new endpoint, so cumulative values cannot fall below the anchor.  The bands widen with horizon and are intentionally broad because the latest series includes reporting irregularities and the late-reporting estimate is large.

The observed DRC cumulative confirmed death-to-case ratio is `2,950/6,100 = 0.484`; the latest increment ratio is `270/516 = 0.523`.  The forecast death-to-case median ratios are `255/500 = 0.510`, `250/490 = 0.510`, `245/475 = 0.516`, and `240/460 = 0.522`.  The corresponding interval endpoints remain a broad, in-band CFR-compatible range, and deaths lag cases conceptually rather than being forced to share the same growth noise.

Uganda's 2026-07-28 snapshot is 20 cases and 2 deaths, and its complete case series has no new reported cases after the 2026-06-21 increment to 20.  Its new-count medians are therefore zero, while the upper bounds widen with the 35-day-old observation: case cumulative 90% upper bounds are 32, 50, 75, 109 and death upper bounds are 5, 10, 18, 30.  The near-zero medians are not treated as zero uncertainty.

Output: `forecasts/all/numbers/2026-09-01.csv`.

## 2. Turning points and regimes

The regimes are mutually exclusive endpoint classifications at each horizon.  For every country, metric, and horizon, `any_substantial_change = plateau + peak_decline + reacceleration` and `continued_trend + any_substantial_change = 1.00`.

For DRC cases, the observed weekly increments fall 640, 563, 516, so the modestly declining central path leaves continued trend as the largest single regime but increases plateau and peak-decline risk with horizon.  The case probabilities for `continued_trend` are 0.58, 0.53, 0.49, 0.46; the corresponding `any_substantial_change` probabilities are 0.42, 0.47, 0.51, 0.54.  Known irregular rows are treated as reporting artifacts, so reacceleration remains interior rather than dominating.  Death probabilities of substantial change are 0.36, 0.40, 0.44, 0.48, no greater than the case probabilities at the same horizon, reflecting lagging and noisier death reporting.

Uganda's flat confirmed case series supports a meaningful plateau component, but the stale endpoint leaves a non-zero rebound tail.  Case plateau probabilities are 0.29, 0.32, 0.35, 0.38; death plateau probabilities are 0.25, 0.29, 0.33, 0.37.  Peak-decline remains small because the local series does not show a resolved positive wave.  Each death `any_substantial_change` probability is below its case counterpart.

Output: `forecasts/all/turning_points/2026-09-01.csv`.

## 3. Cross-border spillover

The Uganda numerical-values file directly records the realized cross-border pattern in this outbreak: 15 imported cases and 5 local cases.  I use that as the high-level DRC-to-Uganda precedent.  The repository contains no neighbour-specific mobility, border-control, or preparedness series, so the neighbour probabilities are explicitly structural priors, weighted by the listed land-border relationship and the active DRC/Uganda source set; they are not claims of observed cases in any neighbour.  The prior forecast was used only to calibrate the scale, then the individual values and aggregate were recomputed for the 2026-08-30 hotspot frame.

The individual cumulative probabilities are non-decreasing over +1 to +4, local transmission is below imported case for every neighbour, and the aggregate is recomputed as `1 - product(1-p_i)`.  The aggregate sequences are imported case 0.233, 0.362, 0.473, 0.571 and local transmission 0.068, 0.121, 0.174, 0.232.  For example, the +1 imported probabilities sum to `0.017+0.021+0.053+0.048+0.043+0.032+0.013+0.010+0.027 = 0.264`; multiplying the nine complements gives approximately 0.767, hence `1-0.767 = 0.233`.  The +4 imported probabilities sum to 0.799 and have maximum 0.150, so the aggregate 0.571 lies between the maximum and the sum.  The analogous +1 local sum is 0.070 with maximum 0.016 and aggregate 0.068; at +4 the local sum is 0.259 with maximum 0.052 and aggregate 0.232.

Output: `forecasts/all/spread/2026-09-01.csv`.

## 4. Present-state underreporting nowcast

The repository does not contain an independent expected-CFR series, community-death share, contact-follow-up gap, or care-seeking/access survey.  The nowcast therefore uses wide structural distributions, informed by the observed confirmed death/case ratios, DRC's irregular and fallback rows, the available isolation/investigation indicators, and Uganda's stale flat snapshot.  These are uncertainty distributions about present reporting completeness, not measured population totals.

One reporting-rate distribution is used for each country and metric, and the other quantities are transforms of its same quantiles.  DRC cases use reporting-rate median 0.580, so `1-0.580 = 0.420` underreporting and `1/0.580 = 1.72` factor.  The 50% reporting interval 0.460--0.690 transforms to underreporting 0.310--0.540 and factor `1/0.690 = 1.45` to `1/0.460 = 2.17`; the 90% factor interval is 1.19--3.33.  DRC deaths use `1-0.700 = 0.300` and `1/0.700 = 1.43`.

Uganda cases use reporting-rate median 0.440, giving `1-0.440 = 0.560` and `1/0.440 = 2.27`; Uganda deaths use 0.600, giving 0.400 and 1.67.  Uganda's reporting-rate medians and interval endpoints are no higher than DRC's for the corresponding metric.  All reporting-rate endpoints are strictly between 0 and 1; no rate is set to 1.0, and reciprocal intervals are reversed correctly.

Output: `forecasts/all/underreporting/2026-09-01.csv`.

## 5. Recent-week late reporting

For DRC, the current cohort is the week ending 2026-08-30 and contains the latest anchor.  For Uganda, the current represented cohort is the week ending 2026-07-26 because the latest dashboard snapshot is Tuesday 2026-07-28.  The late-report file estimates recoverable right truncation separately from permanent underreporting.

The median identities are exact:

- DRC cases: `0.620 = 0.050 + 0.040 + 0.030 + 0.020 + 0.480`.
- DRC deaths: `0.560 = 0.060 + 0.045 + 0.035 + 0.025 + 0.395`.
- Uganda cases: `0.680 = 0.025 + 0.025 + 0.020 + 0.015 + 0.595`.
- Uganda deaths: `0.580 = 0.035 + 0.030 + 0.025 + 0.020 + 0.470`.

The same subtraction is applied to every listed quantile endpoint.  For example, DRC case still-unreported medians are `0.620-0.050=0.570`, then `0.570-0.040=0.530`, then 0.500, then 0.480.  Still-unreported fractions are non-increasing at every endpoint.  The +4 residual medians are 0.480, 0.395, 0.595, and 0.470, respectively; each is the same order as or above the corresponding permanent underreporting median (0.420, 0.300, 0.560, 0.400), so recoverable backfill is not added again as permanent undercount.

Output: `forecasts/all/future_underreporting/2026-09-01.csv`.

## Cross-deliverable reconciliation and self-check

Numbers and turning points agree: DRC reported weekly medians gently decline after observed increments of 640, 563, and 516, so continued trend remains largest but plateau/peak-decline risk grows; Uganda zero medians align with plateau probability and stale-data rebound tails.  Number intervals widen with horizon and accommodate the large current-cohort unreported fractions.  Death medians follow the observed increment CFR and remain below cases, without pharmaceutical-driven decline.  Underreporting and late-reporting are distinct: the +4 residuals are not treated as additional cases in the central reported path, while the numbers bands reflect both uncertainty sources.  Spillover uses the same affected set and latest DRC hotspot frame; structural neighbour weights are modestly lower than the prior calibration in keeping with DRC's recent deceleration, while the realized DRC-to-Uganda imported/local split is retained as the high-level precedent.

Manual structural checks completed while writing:

- Numbers: 16 rows per country; 32 data rows total.  Cumulative medians and all interval endpoints equal anchor plus running weekly-new endpoints; all counts are non-negative integers and intervals are ordered.
- Turning points: 40 rows per country; each five-event group sums to 1.00, `any_substantial_change` equals the three non-continuation regimes, and death change probability is no greater than case change probability.
- Spillover: 8 rows per listed neighbour plus 8 aggregate rows; both events are non-decreasing, local transmission is no greater than imported case, and the aggregate is within maximum/sum bounds.
- Underreporting: 6 rows per country; all three quantities are coherent transforms of one reporting-rate distribution, with Uganda reporting rates no higher than DRC's matching rates.
- Late reporting: 18 rows per country; median and endpoint identities hold, residuals are non-increasing, fractions are bounded, and the +4 residuals remain comparable to permanent underreporting.
- Shared frame: forecast date is 2026-09-01 throughout; country-specific anchor dates and day offsets match across numbers/turning points and the applicable underreporting/late-reporting rows; the four horizon dates match across numbers, turning points, and spread.

## Handoff summary

The forecast covers active transmission in DRC and Uganda, anchored at 6,100 cases/2,950 deaths on 2026-08-30 and 20 cases/2 deaths on 2026-07-28.  DRC reported counts are projected to soften modestly from the latest 516-case and 270-death weekly increments, with broad intervals and meaningful plateau/peak-decline risk.  Uganda has zero central new-count medians but wide upper tails because the latest complete local snapshot is 35 days old.  Across the nine listed neighbours, four-week aggregate risk is 0.571 for an imported confirmed case and 0.232 for local transmission; these are structural, population-level priors.  The five artifacts use the same dates, affected set, anchors, interval conventions, and reporting-delay logic and are mutually coherent.
