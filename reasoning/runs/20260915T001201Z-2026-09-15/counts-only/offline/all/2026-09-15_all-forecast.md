# 2026-09-15 combined offline forecast: DRC and Uganda

## Scope, evidence, and shared frame

This is a non-actionable, population-level forecast of reported confirmed cases and deaths, turning-point regimes, cross-border probabilities, present reporting completeness, and recoverable reporting delay. The run is offline and counts-only, with shared issue time `2026-09-15T00:49:06Z`, frozen source commit `5f29e89228320ed3229b0a017fb1fe86389ee8e5`, and task identifier `all`. I used only repository files read in this pass:

- `data/processed/DRC_numerical_data_daily.csv`
- `data/processed/DRC_numerical_data_daily_metadata.json`
- `data/processed/uganda/numerical_data_uganda_cases.csv`
- `data/processed/uganda/numerical_data_uganda_numerical_values.csv`
- `data/processed/uganda/numerical_data_uganda_metadata.json`
- `reasoning/2026-09-08_all-forecast.md` as the prior calibration document
- the five dated files under `prior_forecasts/all/` as prior solutions for comparison and calibration only

The affected set is `DRC;Uganda`; both are retained because DRC has ongoing growth and Uganda has a contained-but-not-closed chain in the repository evidence. The neighbour set is `Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya`. The source series support Sunday reporting week-ends. The common forecast week-ends are 2026-09-20, 2026-09-27, 2026-10-04, and 2026-10-11. `+0` is the country-specific anchor date, not a forecast row in the numbers file.

The DRC anchor is 2026-09-12: 7,200 reported confirmed cases and 3,475 reported confirmed deaths. Uganda's latest available dashboard snapshot and case-series endpoint is 2026-07-28: 20 reported confirmed cases and 2 deaths. The day offsets from the country anchors are DRC 8, 15, 22, and 29; Uganda 54, 61, 68, and 75. For late reporting, the latest DRC endpoint is Saturday 2026-09-12, so the current cohort is the Sunday week ending 2026-09-13; the latest Uganda endpoint is Tuesday 2026-07-28, so its latest complete reporting week is treated as week ending 2026-07-26.

## 1. Reported cases and deaths

The numerical basis is the cumulative confirmed columns. Suspected, recovered, and contact counts are not substituted for confirmed counts. The recent DRC arithmetic, using matching Sunday endpoints, is:

- 2026-08-16 to 2026-08-23: cases `5,584 - 5,021 = 563`; deaths `2,680 - 2,378 = 302`.
- 2026-08-23 to 2026-08-30: cases `6,100 - 5,584 = 516`; deaths `2,950 - 2,680 = 270`.
- 2026-08-30 to 2026-09-06: cases `6,686 - 6,100 = 586`; deaths `3,226 - 2,950 = 276`.
- 2026-09-06 to 2026-09-12: cases `7,200 - 6,686 = 514`; deaths `3,475 - 3,226 = 249`.

The case increment ratios are `516/563 = 0.916`, `586/516 = 1.136`, and `514/586 = 0.877`; the death increment ratios are `270/302 = 0.894`, `276/270 = 1.022`, and `249/276 = 0.902`. Thus the latest dip is compatible with ordinary reporting variation and right truncation rather than a resolved peak. The central DRC path is 540, 535, 530, and 525 new reported cases and 250, 255, 260, and 265 new reported deaths. It is a continuing, gently decelerating path with no pharmaceutical-driven decline imposed.

The cumulative medians are running sums from the anchor. Cases are `7,200 + (540, 1,075, 1,605, 2,130) = (7,740, 8,275, 8,805, 9,330)`. Deaths are `3,475 + (250, 505, 765, 1,030) = (3,725, 3,980, 4,240, 4,505)`. Cumulative interval endpoints likewise equal the anchor plus the running sum of the corresponding weekly-new endpoints, so every cumulative lower bound is at least the anchor and uncertainty widens with horizon.

The observed DRC cumulative death-to-case ratio is `3,475/7,200 = 0.4826`; the last two comparable weekly ratios are `249/514 = 0.484` and `276/586 = 0.471`. Forecast median weekly ratios are `250/540 = 0.463`, `255/535 = 0.477`, `260/530 = 0.491`, and `265/525 = 0.505`, a lag-compatible smoothing of the observed range. The broad death bands remain compatible with the broad case bands.

Uganda's case file records one last positive increment of 1 on 2026-06-21, followed by zero new confirmed cases through 2026-07-28. Its numerical-values snapshot records 20 cumulative cases, 2 deaths, 18 recoveries, zero active contacts under follow-up, 15 imported cases, 5 local cases, and 3,525 total persons tested. The central new-count medians are therefore zero, while upper bounds widen with the 54--75 day gap from the anchor. Uganda cumulative medians remain 20 cases and 2 deaths; the reported upper tails are retained rather than interpreting the stale flat tail as certain elimination.

Output: `forecasts/all/numbers/2026-09-15.csv`.

## 2. Turning points and regimes

The five events are endpoint classifications at each horizon: `continued_trend`, `plateau`, `peak_decline`, and `reacceleration` are mutually exclusive, and `any_substantial_change` is their three non-continuation regimes combined. For every group, `continued_trend + any_substantial_change = 1.00`, and probabilities are point-in-time rather than cumulative.

For DRC cases, the observed sequence 563, 516, 586, 514 has no sustained decline. Case continued-trend probabilities are 0.62, 0.58, 0.54, and 0.50; any-change probabilities are 0.38, 0.42, 0.46, and 0.50. Plateau and peak-decline rise with horizon, while reacceleration remains interior because the source still shows active growth and irregular reporting can mimic a turn. DRC death any-change probabilities are 0.34, 0.37, 0.40, and 0.43, no greater than the matching case values, reflecting the lagging and noisier death signal.

For Uganda, the observed flat case tail supports a substantial plateau component, but the stale endpoint leaves a rebound possibility. Case any-change probabilities are 0.40, 0.44, 0.47, and 0.50, with plateau the largest non-continuation regime. Death any-change probabilities are 0.25, 0.29, 0.33, and 0.37, all below the corresponding case probabilities; peak-decline remains small because the available local series does not show a resolved positive wave.

Output: `forecasts/all/turning_points/2026-09-15.csv`.

## 3. Cross-border spillover

The Uganda numerical-values file records 15 imported cases and 5 local cases. This is the repository's high-level realized DRC-to-Uganda precedent. The repository contains no neighbour-specific mobility, border-control, or preparedness time series, so the nine country-level probabilities are explicitly structural priors informed by the task-specified land-border set, the active DRC/Uganda source set, and that realized precedent; they are not claims that any neighbour currently has a case. The probability scale is retained from the prior dated companion as calibration, while the current DRC anchor and active upward path prevent a downward adjustment.

Imported-case probabilities are cumulative and non-decreasing. South Sudan, Rwanda, Burundi, and Tanzania receive the larger structural weights because they are the more directly connected high-priority neighbours in this frame; lower values are used for the more distant or less directly connected neighbours. Local-transmission probabilities are lower than imported-case probabilities in every cell. The aggregate is computed as `1 - product(1-p_i)` from the nine country rows. Rounded aggregate imported-case probabilities are 0.236, 0.362, 0.473, and 0.571; local-transmission probabilities are 0.068, 0.121, 0.175, and 0.232. For example, at +1 the imported individual sum is 0.264, the maximum is 0.053, and `1 - product(1-p_i) = 0.236`, satisfying the required bounds; the corresponding local sum is 0.070 and aggregate is 0.068. At +4 the imported sum is 0.799 and aggregate is 0.571; the local sum is 0.259 and aggregate is 0.232.

Output: `forecasts/all/spread/2026-09-15.csv`.

## 4. Present-state underreporting nowcast

This repository has no independent expected-CFR series, community-death share, contact-follow-up gap series, or access survey. The nowcast therefore uses wide structural distributions informed by the current observed death-to-case ratios, DRC's irregular daily coverage and investigation/isolation indicators, and Uganda's stale flat snapshot. These are completeness distributions, not measured population totals.

Each country/metric has one reporting-rate distribution, with the other two quantities transformed from the same distribution. For DRC cases, the reporting-rate median is 0.580, so `1 - 0.580 = 0.420` and `1/0.580 = 1.724`, rounded to 1.72. Its 50% reporting interval 0.460--0.690 transforms to underreporting 0.310--0.540 and factor `1/0.690 = 1.45` to `1/0.460 = 2.17`; the 90% factor interval is `1/0.840 = 1.19` to `1/0.300 = 3.33`. DRC deaths use reporting median 0.700, giving underreporting 0.300 and factor `1/0.700 = 1.43`.

Uganda cases use reporting median 0.440, giving underreporting 0.560 and factor `1/0.440 = 2.27`; Uganda deaths use 0.600, giving 0.400 and 1.67. Uganda's reporting-rate medians and interval endpoints are no higher than DRC's for the matching metric, as required by the stale and less complete source picture. All rate intervals are interior to (0,1), and no rate is set to 1.0.

Output: `forecasts/all/underreporting/2026-09-15.csv`.

## 5. Recent-week late reporting

This is recoverable right truncation, separate from permanent undercount in section 4. For DRC, the source stops on Saturday 2026-09-12 while the cohort ends on Sunday 2026-09-13; the large, deliberately wide current-cohort distributions also allow for delayed entry and the irregular source date coverage. The Uganda cohort is necessarily stale: the latest source endpoint is 2026-07-28 and the latest complete Sunday cohort is 2026-07-26. The prior dated companion was used only as an in-repository calibration reference; the current file updates the issue date, anchors, horizons, and displays quantile bands that satisfy the identities.

The median identities are exact:

- DRC cases: `0.620 = 0.050 + 0.040 + 0.030 + 0.020 + 0.480`.
- DRC deaths: `0.560 = 0.060 + 0.045 + 0.035 + 0.025 + 0.395`.
- Uganda cases: `0.680 = 0.025 + 0.025 + 0.020 + 0.015 + 0.595`.
- Uganda deaths: `0.580 = 0.035 + 0.030 + 0.025 + 0.020 + 0.470`.

The displayed lo50, hi50, lo90, and hi90 residuals are formed by the same subtraction at each endpoint, and still-unreported fractions are non-increasing across +1 to +4. DRC +4 residual medians are 0.480 for cases and 0.395 for deaths; Uganda's are 0.595 and 0.470. These remain the same order of magnitude as, and at least as large as, the corresponding permanent underreporting medians 0.420, 0.300, 0.560, and 0.400, so recoverable backfill is not added again as permanent undercount.

Output: `forecasts/all/future_underreporting/2026-09-15.csv`.

## Cross-deliverable reconciliation and self-check

Numbers and turning points agree: DRC's positive but gently decelerating median path makes continued trend the largest single regime while allowing rising plateau, decline, and rebound risk; Uganda's zero central new-count path aligns with plateau risk but retains a stale-data rebound tail. Number intervals widen by horizon and are broad enough for both present-state incompleteness and the large recent-cohort delay uncertainty. The CFR path uses the current observed DRC ratios and lagging deaths, and no pharmaceutical-driven decline is assumed. Underreporting and late reporting are distinct: the late +4 residual is not added to the central reported counts, while its uncertainty is reflected in the number bands. Spillover uses the same affected set and DRC anchor; the realized DRC-to-Uganda imported/local split is used only as a population-level precedent, and the neighbour rows are flagged structural priors because neighbour-specific surveillance covariates are absent.

Manual checks completed while writing:

- Numbers: 16 rows per country; cumulative medians and interval endpoints are anchor plus running weekly-new sums; all counts are non-negative integers and intervals are ordered.
- Turning points: 40 rows per country; each regime group sums to 1.00; any-change equals the three non-continuation regimes; death any-change is no greater than case any-change.
- Spillover: 8 rows for each of nine neighbours plus 8 aggregate rows; both events are non-decreasing, local transmission is no greater than imported case, and aggregate values lie between the maximum and sum of the individual probabilities.
- Underreporting: 6 rows per country; all quantities are coherent transforms of one reporting-rate distribution, with Uganda reporting rates no higher than DRC's matching rates.
- Late reporting: 18 rows per country; median and displayed quantile subtraction identities hold, residuals are non-increasing, and all fractions are bounded and interval-ordered.
- Shared frame: forecast date is 2026-09-15 throughout; country-specific anchor dates and day offsets match across numbers and turning points; the DRC anchor is used for spread; late-reporting cohort dates match the latest usable source endpoints.

## Handoff summary

The forecast covers active DRC and Uganda transmission, anchored at 7,200 cases/3,475 deaths on 2026-09-12 and 20 cases/2 deaths on 2026-07-28. DRC reported counts are projected to continue rising near 525--540 new cases per week, with deaths near 250--265 and broadening uncertainty. Uganda has zero central new-count medians but wide upper tails because its latest source is stale and flat. Across the nine neighbours, four-week aggregate risk is 0.571 for an imported confirmed case and 0.232 for local transmission, with individual rows explicitly structural priors. The five artifacts share one frame, use current repository arithmetic, and are mutually coherent on counts, turning points, completeness, delay, and spillover.
