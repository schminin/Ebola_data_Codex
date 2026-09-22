# 2026-09-22 combined offline forecast: DRC and Uganda

## Scope, evidence, and shared frame

This is a non-actionable, population-level forecast of **reported confirmed** cases and deaths, reporting completeness and delay, turning-point regimes, and cross-border risk. It uses the frozen offline counts-only repository state for issue time `2026-09-22T00:29:23Z`, source commit `5d8c5f60beb980063a5fc21c652e4582461adfe0`, and task `all`; no external source, code, or operational biological/clinical information was used.

Files read in this pass:

- `data/processed/DRC_numerical_data_daily.csv`
- `data/processed/DRC_numerical_data_daily_metadata.json`
- `data/processed/uganda/numerical_data_uganda_cases.csv`
- `data/processed/uganda/numerical_data_uganda_numerical_values.csv`
- `data/processed/uganda/numerical_data_uganda_metadata.json`
- `reasoning/2026-09-15_all-forecast.md` and `prior_forecasts/all/*/2026-09-15.csv`, solely as prior calibration references, not copied as current estimates.

The affected set is `DRC;Uganda`: the DRC series remains actively increasing and Uganda's repository record is a contained-but-not-closed chain, rather than a recovered medevac-only case. The neighbour set is Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya. The source cadence supports Sunday reporting week-endings. The forecast Sunday week-ends are 2026-09-27, 2026-10-04, 2026-10-11, and 2026-10-18.

The DRC anchor is 2026-09-19, with 7,672 cumulative confirmed cases and 3,699 cumulative confirmed deaths; the metadata identifies these as the latest values. The Uganda anchor is the 2026-07-28 dashboard snapshot and case-series end, with 20 confirmed cases and 2 deaths. Thus the country-specific `days_from_anchor` values are DRC `8, 15, 22, 29` and Uganda `61, 68, 75, 82`; those values and their associated horizon dates are identical between the numbers and turning-point artifacts. Spread uses the current DRC anchor—the active source's latest reliable date—with the combined source set shown explicitly. The late-reporting cohorts are 2026-09-20 for DRC (the Sunday containing the latest 19 September record) and 2026-07-26 for Uganda (the latest completed Sunday cohort preceding its 28 July snapshot).

## 1. Reported-number forecast

The DRC evidence uses only the confirmed cumulative columns. Matching Sunday case increments are `5,584 - 5,021 = 563` (16–23 Aug), `6,100 - 5,584 = 516` (23–30 Aug), `6,686 - 6,100 = 586` (30 Aug–6 Sep), and `7,258 - 6,686 = 572` (6–13 Sep). The corresponding death increments are `302, 270, 276, 284`. The six observed days from 13 to 19 September add `7,672 - 7,258 = 414` cases and `3,699 - 3,510 = 189` deaths, equivalent to approximately `414 × 7 / 6 = 483` cases and `189 × 7 / 6 = 221` deaths per seven days; this short, incomplete comparison is treated cautiously. The last complete-week case ratios are `516/563 = 0.916`, `586/516 = 1.136`, and `572/586 = 0.976`, supporting persistence with modest deceleration rather than a confirmed peak.

The DRC median weekly-new path is cases `560, 550, 540, 530` and deaths `255, 255, 260, 260`. Cumulative medians are derived strictly as anchor plus the running sum: cases `7,672 + (560, 1,110, 1,650, 2,180) = (8,232, 8,782, 9,322, 9,852)` and deaths `3,699 + (255, 510, 770, 1,030) = (3,954, 4,209, 4,469, 4,729)`. The observed anchor death-to-case ratio is `3,699 / 7,672 = 0.4821`; forecast weekly median ratios are `255/560 = 0.455`, `255/550 = 0.464`, `260/540 = 0.481`, and `260/530 = 0.491`, a lag-compatible path within the current reported ratio. Cumulative bands are anchor plus the running sums of the matching new-count band, so they never fall below the anchor and widen with horizon.

Uganda's case series records one final positive increment of 1 on 2026-06-21 and zero new confirmed cases through 2026-07-28. The dashboard snapshot records 20 cumulative cases, 2 deaths, 18 recoveries, zero active contacts under follow-up, 15 imported cases, 5 local cases, and 3,525 total persons tested. The central path consequently remains zero new reported cases and deaths, but retains rising upper tails because the data endpoint is 61–82 days before the forecast horizons rather than treating a stale flat tail as certain resolution.

Output: `forecasts/all/numbers/2026-09-22.csv`.

## 2. Turning-point forecast

Events are endpoint classifications at each horizon: continued trend, reacceleration, plateau, and peak/decline are mutually exclusive; `any_substantial_change` is exactly the sum of the last three. DRC's generally 516–586 weekly case increments and incomplete late-week dip make continued trend the largest single case regime (0.61, 0.57, 0.53, 0.49), while plateau/decline probability grows with horizon. The central reported-number path rises at all horizons, so reacceleration remains possible but is below continued trend and peak/decline remains limited. Death `any_substantial_change` is 0.34, 0.37, 0.40, 0.43, no greater than the matching DRC case probability 0.39, 0.43, 0.47, 0.51.

Uganda's zero tail supports a substantial plateau component, while the long source staleness preserves an interior rebound probability and non-zero numerical upper tails. Its death change probabilities (0.25, 0.29, 0.33, 0.37) remain at or below its case change probabilities (0.40, 0.44, 0.47, 0.50). The rows are point-in-time, not cumulative probabilities, so they are not constrained to be monotonic.

Output: `forecasts/all/turning_points/2026-09-22.csv`.

## 3. Cross-border spillover forecast

The Uganda snapshot's 15 imported and 5 local cases is the repository's high-level realized DRC-to-Uganda precedent. No repository file provides neighbour-specific current mobility, border-control, or preparedness measures. Individual country probabilities are therefore explicitly structural priors based on the required land-border set, the common active-source frame, the precedent, and DRC's continuing reported growth; they are not observations of cases in any neighbour.

Each individual event probability is cumulative and increases by horizon; local transmission is smaller than importation in every row. Aggregate rows were calculated as `1 - product(1-p_i)` from the nine individual rows (rounded to three decimals): imported case `(0.250, 0.382, 0.495, 0.592)` and local transmission `(0.076, 0.132, 0.188, 0.249)`. For example, at +1 the importation maximum is 0.056 and the individual sum is 0.282, while the aggregate is 0.250; at +4 these are 0.157, 0.845, and 0.592. The aggregate therefore lies between the maximum individual probability and their sum throughout.

Output: `forecasts/all/spread/2026-09-22.csv`.

## 4. Present-state underreporting nowcast

The repository does not contain an independent expected-CFR series, community-death share, access survey, or tested-versus-eligible denominator. Completeness therefore uses deliberately broad structural distributions, informed only by observed DRC reporting irregularity and current confirmed death-to-case ratio, plus Uganda's stale flat snapshot; it is not a measurement of true population totals. For DRC cases, the reporting-rate median is 0.580, hence `underreporting_rate = 1 - 0.580 = 0.420` and `underreporting_factor = 1 / 0.580 = 1.72`. Its 50% reporting interval 0.460–0.690 maps to factor `1/0.690 = 1.45` through `1/0.460 = 2.17`; its 90% factor endpoints are `1/0.840 = 1.19` and `1/0.300 = 3.33`.

DRC death reporting has median 0.700, mapping to underreporting 0.300 and factor 1.43. Uganda case reporting has median 0.440, mapping to 0.560 and 2.27; Uganda death reporting has median 0.600, mapping to 0.400 and 1.67. Uganda's reporting-rate median and every matching quantile endpoint are no higher than DRC's, all rate bounds are inside `(0,1)`, and the transforms are represented in the same quantile direction.

Output: `forecasts/all/underreporting/2026-09-22.csv`.

## 5. Recent-week late-reporting forecast

Late reporting is recoverable right-truncation of the specified cohort, not permanent undercount. DRC's source ends one day before its current Sunday cohort ends; the wide current-cohort distribution also represents irregular reporting cadence. Uganda's dated snapshot forces use of its latest complete 26 July cohort, retaining a broad residual because no newer dashboard evidence is available. These probabilities are fractions of that week's true reported-event cohort rather than prospective incidence.

Median identities are exact: DRC cases `0.600 = 0.050 + 0.040 + 0.025 + 0.015 + 0.470`; DRC deaths `0.550 = 0.060 + 0.045 + 0.035 + 0.020 + 0.390`; Uganda cases `0.680 = 0.025 + 0.025 + 0.020 + 0.015 + 0.595`; Uganda deaths `0.580 = 0.035 + 0.030 + 0.025 + 0.020 + 0.470`. At each displayed lower residual endpoint, the lowest current-cohort fraction is less the cumulative highest late fraction; the analogous upper residual uses highest current-cohort less cumulative lowest late fraction. Thus the 50% and 90% interval identities hold, all residuals decline by horizon, and no fraction falls outside `[0,1]`.

The +4 residual medians (DRC cases/deaths 0.470/0.390; Uganda 0.595/0.470) are the same order as and no smaller than their permanent-underreporting medians (0.420/0.300; 0.560/0.400). The reported-number bands already widen sharply near term for this delay uncertainty; no backfill residual is added again to the permanent undercount nowcast.

Output: `forecasts/all/future_underreporting/2026-09-22.csv`.

## Reconciliation and self-check

Numbers and regimes are consistent: DRC's positive but gently declining weekly median makes continued trend the largest early regime while allowing increasing plateau/decline probability; Uganda's zero medians match its plateau-heavy uncertainty and retained rebound tails. Reporting-rate uncertainty and the DRC current-week right truncation are reflected in broad number intervals, while the DRC death path follows a 0.455–0.491 weekly reported death-to-case ratio and does not impose any pharmaceutical-driven decline. Spillover uses the same `DRC;Uganda` affected set and active DRC anchor; its upper individual importation risks align with continued DRC reported growth and remain explicitly structural where country covariates are absent.

Manual checks completed:

- Numbers: 16 rows per country; all values are non-negative integers; every interval is ordered; cumulative cells equal anchor plus the running sum of matching weekly-new cells.
- Turning points: 40 rows per country; four regimes sum to 1.00; `any_substantial_change` equals the three non-continuation regimes; death change probability is no greater than case change probability in matching country/horizon.
- Spread: 8 rows for each of nine neighbours plus 8 aggregate rows; both events are non-decreasing; local transmission does not exceed importation; aggregate probabilities satisfy the maximum/sum bounds.
- Underreporting: 6 rows per country; all rate/factor fields are coherent transforms; Uganda reporting is no higher than DRC for matching metric/quantile.
- Late reporting: 18 rows per country; cohort subtraction identities hold at medians and interval endpoints; residuals are non-increasing and bounded.
- Headers and shared-frame fields match the specified schemas. Country-specific anchors are carried identically across the country-level outputs; spread carries the latest active-source DRC anchor.

## Handoff summary

This complete forecast set covers DRC and Uganda, anchored at 7,672 confirmed cases/3,699 confirmed deaths on 19 September in DRC and 20/2 on 28 July in Uganda. DRC’s central reported path adds 560, 550, 540, and 530 weekly cases, with 255, 255, 260, and 260 deaths, while Uganda retains zero medians but broad stale-data upper tails. The four-week aggregate probability is 0.592 for an imported confirmed case in any of the nine neighbours and 0.249 for local transmission, with all individual country rows marked by the evidence limitation through their structural-prior basis. The late-reporting and permanent-underreporting estimates are deliberately distinct, with their comparable residual scales used to avoid double counting. The five CSVs share one reconciled frame and are mutually coherent on counts, regime risk, reporting completeness, delay, and spillover.
