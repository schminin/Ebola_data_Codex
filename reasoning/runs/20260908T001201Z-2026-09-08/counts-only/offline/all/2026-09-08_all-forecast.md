# 2026-09-08 combined offline forecast: DRC and Uganda

## Scope, evidence, and shared frame

This is a non-actionable, population-level forecast of reported confirmed counts, turning-point regimes, cross-border probabilities, present reporting completeness, and recoverable reporting delay. The run is offline, counts-only, with shared issue time `2026-09-08T00:39:10Z`, frozen source commit `79d81d2ebb870673624d6aebb4733bad9988cfda`, and task identifier `all`. I used only repository files read for this pass:

- `data/processed/DRC_numerical_data_daily.csv`
- `data/processed/DRC_numerical_data_daily_metadata.json`
- `data/processed/uganda/numerical_data_uganda_cases.csv`
- `data/processed/uganda/numerical_data_uganda_numerical_values.csv`
- `data/processed/uganda/numerical_data_uganda_metadata.json`
- `reasoning/2026-09-01_all-forecast_v2.md` as the prior calibration document
- the five dated files under `prior_forecasts/all/` as prior solutions for comparison and calibration only

The affected set is `DRC;Uganda`. The task-specified neighbour set is `Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya`. The source files support Sunday reporting week-ends. The four common forecast week-ends are 2026-09-13, 2026-09-20, 2026-09-27, and 2026-10-04.

The DRC anchor is 2026-09-05: 6,604 reported confirmed cases and 3,175 reported confirmed deaths. Uganda's latest available dashboard snapshot is 2026-07-28: 20 reported confirmed cases and 2 deaths. Uganda's case series is flat at 20 after its 2026-06-21 increment, and the metadata labels the dashboard as of 2026-07-28; I therefore retain a stale-data uncertainty tail rather than interpreting the flat tail as resolved elimination.

Country-specific `days_from_anchor` at the four horizons are DRC 8, 15, 22, 29 and Uganda 47, 54, 61, 68. The single-anchor spread schema uses the latest active hotspot anchor, DRC 2026-09-05. The late-reporting cohorts are DRC week-ending 2026-09-06 (the latest endpoint is Saturday 2026-09-05) and Uganda week-ending 2026-07-26 (the latest dashboard endpoint is Tuesday 2026-07-28).

## 1. Reported cases and deaths

The numerical basis is the repository's cumulative confirmed columns; suspected counts and recovered counts are not substituted for confirmed counts. The recent DRC arithmetic is:

- 2026-08-23 to 2026-08-30: cases `6,100 - 5,584 = 516`; deaths `2,950 - 2,680 = 270`.
- 2026-08-30 to 2026-09-05: cases `6,604 - 6,100 = 504`; deaths `3,175 - 2,950 = 225`.
- The case increment ratio is `504/516 = 0.977`; the death increment ratio is `225/270 = 0.833`.

The latest endpoint is incomplete relative to the Sunday cohort, and the DRC file has irregular date coverage, so the central weekly path is a gently decelerating 510, 500, 490, 480 new reported cases and 255, 250, 245, 240 new reported deaths. This is a continuation path with uncertainty, not a forced decline and not a pharmaceutical-driven scenario.

The DRC cumulative medians are direct running sums from the anchor: cases `6,604 + (510, 1,010, 1,500, 1,980) = (7,114, 7,614, 8,104, 8,584)`; deaths `3,175 + (255, 505, 750, 990) = (3,430, 3,680, 3,925, 4,165)`. Cumulative interval endpoints use the anchor plus the running sum of the corresponding weekly-new endpoints, so all cumulative lower bounds remain at or above the anchor.

The observed DRC cumulative death-to-case ratio is `3,175/6,604 = 0.481`; the latest comparable increment ratio is `225/504 = 0.446`, while the preceding weekly increment ratio is `270/516 = 0.523`. The forecast median weekly ratios are `255/510 = 0.500`, `250/500 = 0.500`, `245/490 = 0.500`, and `240/480 = 0.500`, a smoothed lagging-death path within the observed range. The bands widen by horizon and preserve a broad compatible death-to-case range.

Uganda's numerical-values file gives 20 cases and 2 deaths, and its case series has no positive increment after the move to 20. The new-count medians are therefore zero, while the upper bounds increase with the 47--68 day gap from the anchor: case cumulative 90% upper bounds are 35, 56, 85, 129; death cumulative 90% upper bounds are 7, 18, 37, 69. This retains uncertainty around stale reporting without inventing observed cases.

Output: `forecasts/all/numbers/2026-09-08.csv`.

## 2. Turning points and regimes

The five events are endpoint classifications at each horizon. For each country, metric, and horizon, `any_substantial_change = plateau + peak_decline + reacceleration` and `continued_trend + any_substantial_change = 1.00`. The probabilities are point-in-time and need not be monotone across horizons.

For DRC cases, the observed increments 516 then 504 show modest deceleration but not a resolved peak. The case probabilities are continued trend 0.60, 0.56, 0.52, 0.48 across horizons; the corresponding any-change probabilities are 0.40, 0.44, 0.48, 0.52. Plateau and peak-decline grow with horizon, while reacceleration remains interior because the source series is still increasing and reporting irregularity can mimic a turn. Death any-change probabilities are 0.34, 0.38, 0.42, 0.46, no greater than the case probabilities at the same horizons, reflecting lagging and noisier death reporting.

For Uganda, the flat case series supports a substantial plateau component, but the stale endpoint leaves a rebound tail. Case any-change probabilities are 0.40, 0.44, 0.47, 0.50, with plateau the largest non-continuation component. Death any-change probabilities are 0.25, 0.29, 0.33, 0.37, each below its case counterpart; peak-decline remains small because the local series does not show a resolved positive wave.

Output: `forecasts/all/turning_points/2026-09-08.csv`.

## 3. Cross-border spillover

The Uganda numerical-values file directly records 15 imported cases and 5 local cases. This is the repository's high-level realized DRC-to-Uganda precedent. The repository does not contain neighbour-specific mobility, border-control, or preparedness time series, so the nine individual probabilities are explicitly structural priors informed by the task-specified land-border set and the active DRC/Uganda source set; they are not claims that a neighbour currently has a case.

The imported-case probabilities are cumulative and non-decreasing for every neighbour. South Sudan, Rwanda, Burundi, and Tanzania receive the higher structural weights; more distant or less directly connected neighbours receive lower weights. Local-transmission probabilities are lower than imported-case probabilities in every cell. The aggregate is recomputed as `1 - product(1-p_i)` from the nine individual probabilities, rounded to three decimals. The aggregate imported-case sequence is 0.233, 0.362, 0.473, 0.571; local transmission is 0.068, 0.121, 0.174, 0.232. At +1, the imported individual probabilities sum to `0.264`, maximum `0.053`, and the aggregate 0.233 lies between them; at +4 the sum is `0.799`, maximum `0.150`, and the aggregate 0.571 lies within the required bounds. The local sequences similarly lie between the maximum and sum at each horizon.

Output: `forecasts/all/spread/2026-09-08.csv`.

## 4. Present-state underreporting nowcast

The repository has no independent expected-CFR series, community-death share, contact-follow-up gap, or access survey. The nowcast therefore uses wide structural distributions informed by the observed confirmed death/case ratios, DRC's reporting irregularities and investigation indicators, and Uganda's stale flat snapshot. These are completeness distributions, not measured population totals.

Each country/metric has one reporting-rate distribution; underreporting rate and factor use the same quantiles transformed coherently. For DRC cases, the reporting-rate median is 0.580: `1 - 0.580 = 0.420` and `1/0.580 = 1.72`. Its 50% reporting interval 0.460--0.690 transforms to underreporting 0.310--0.540 and factor `1/0.690 = 1.45` to `1/0.460 = 2.17`; the 90% factor interval is 1.19--3.33. DRC deaths use reporting median 0.700, giving underreporting 0.300 and factor 1.43.

Uganda cases use reporting median 0.440, giving underreporting 0.560 and factor 2.27; Uganda deaths use 0.600, giving 0.400 and 1.67. Uganda's reporting-rate medians and interval endpoints are no higher than DRC's for the corresponding metric. All rate intervals remain interior to (0,1), and no reporting rate is set to 1.0.

Output: `forecasts/all/underreporting/2026-09-08.csv`.

## 5. Recent-week late reporting

This is recoverable right truncation, separate from permanent undercount in section 4. The DRC current cohort is week-ending 2026-09-06, with the latest observed source date 2026-09-05. Its median identity is exact for cases: `0.620 = 0.050 + 0.040 + 0.030 + 0.020 + 0.480`; for deaths: `0.560 = 0.060 + 0.045 + 0.035 + 0.025 + 0.395`. Uganda's identities are `0.680 = 0.025 + 0.025 + 0.020 + 0.015 + 0.595` for cases and `0.580 = 0.035 + 0.030 + 0.025 + 0.020 + 0.470` for deaths.

The DRC +4 residual medians are 0.480 for cases and 0.395 for deaths; Uganda's are 0.595 and 0.470. Each is the same order as, and at least as large as, the corresponding permanent underreporting median (DRC 0.420/0.300; Uganda 0.560/0.400), so recoverable backfill is not added again as permanent undercount. Residuals are non-increasing at every listed interval endpoint. The large current-cohort fractions widen the near-term reported-count intervals and make a recent dip or incomplete endpoint less informative about the underlying rate.

Output: `forecasts/all/future_underreporting/2026-09-08.csv`.

## Cross-deliverable reconciliation and self-check

Numbers and turning points agree: the DRC median path remains positive but gently decelerates, so continued trend is largest at each horizon while plateau/peak-decline risk grows; Uganda's zero central new-count path aligns with a plateau component but retains a broad rebound tail. Number intervals widen with horizon and are broad enough to reflect both current-cohort truncation and present-state completeness uncertainty. The death path is based on the source-estimated recent CFR range and does not impose a pharmaceutical-driven decline. Underreporting and late reporting are kept distinct: the +4 residual is not added to the central reported path, while it is reflected in the count bands. Spillover uses the same active countries and DRC hotspot anchor; the realized DRC-to-Uganda imported/local split is used only as a high-level precedent.

Manual structural checks completed while writing:

- Numbers: 16 rows per country; cumulative medians and endpoints are anchor plus running weekly-new sums; all counts are non-negative integers and intervals are ordered.
- Turning points: 40 rows per country; each five-event group sums to 1.00; any-change equals the three non-continuation regimes; death any-change is no greater than case any-change.
- Spillover: 8 rows for each of nine neighbours plus 8 aggregate rows; both events are non-decreasing, local transmission is no greater than imported case, and aggregate values are within maximum/sum bounds.
- Underreporting: 6 rows per country; quantities are coherent transforms of one reporting-rate distribution, with Uganda reporting rates no higher than DRC's matching rates.
- Late reporting: 18 rows per country; median identities hold, residuals are non-increasing, all fractions are bounded and interval-ordered, and +4 residuals remain comparable to permanent underreporting.
- Shared frame: forecast date is 2026-09-08 throughout; country-specific anchors and day offsets match across numbers and turning points; applicable anchor dates match the underreporting and late-reporting files; horizon dates match across numbers, turning points, and spread.

## Handoff summary

The forecast covers active transmission in DRC and Uganda, anchored at 6,604 cases/3,175 deaths on 2026-09-05 and 20 cases/2 deaths on 2026-07-28. DRC reported counts are projected to continue rising with modest deceleration from the latest 504-case and 225-death increments, with broad uncertainty and increasing turn risk. Uganda has zero central new-count medians but wide upper tails because its latest available snapshot is stale. Across the nine listed neighbours, four-week aggregate risk is 0.571 for an imported confirmed case and 0.232 for local transmission; these are structural population-level priors. The five artifacts use one shared frame, explicit arithmetic, compatible uncertainty, and mutually coherent reporting-delay logic.
