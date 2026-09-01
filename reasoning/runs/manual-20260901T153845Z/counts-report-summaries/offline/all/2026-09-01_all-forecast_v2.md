# Bundibugyo outbreak: combined population-level forecast

Run date: 2026-09-01. Shared issue time: 2026-09-01T16:01:42Z. Frozen source commit: `db1d6c81512cfb49f3f95bc5558c64430c33bd41`. This is an offline, non-actionable forecast of reported surveillance counts and population-level probabilities.

## Evidence and source handling

I read and reused the following repository sources: `data/processed/DRC_numerical_data_daily.csv`, `data/processed/DRC_numerical_data_daily_metadata.json`, `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`; the qualitative summaries `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`; the prior companion `reasoning/2026-09-01_all-forecast.md`; and the prior CSVs under `prior_forecasts/all/` for calibration only. No internet sources were used. The prior was not copied: the current DRC numerical file extends to 2026-08-30 and changes the current anchor.

Only high-level surveillance, reporting-quality, spread, response-capacity, and research-status findings were used. Protocol-like, laboratory-procedure, clinical-management, and other operational biological details in mixed summaries were excluded.

## Shared frame

- Affected countries: `DRC` and `Uganda`. Both are treated as active/ongoing in the repository evidence; recovered medevac-only countries are excluded.
- DRC anchor: 2026-08-30, 6,100 reported confirmed cases and 2,950 reported confirmed deaths, from the latest row of the processed DRC series. The metadata identifies 2026-08-30 as the latest date and links the current national observation to INSP report 108.
- Uganda anchor: 2026-07-28, 20 reported confirmed cases and 2 reported confirmed deaths, the latest national values in the two Uganda processed files and metadata.
- Forecast week-ending convention: Sunday. The next four endpoints on or after the issue date are 2026-09-06, 2026-09-13, 2026-09-20, and 2026-09-27.
- DRC `days_from_anchor`: 7, 14, 21, 28. Uganda `days_from_anchor`: 40, 47, 54, 61.
- Recent-week late-reporting cohort: DRC week ending 2026-08-30; Uganda’s last complete Sunday before the 2026-07-28 snapshot, 2026-07-26. Uganda’s cohort is explicitly a backfill nowcast because the national snapshot is stale.
- Neighbours: Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya.

## Derived surveillance arithmetic

The number forecasts are for reported confirmed cases and deaths, using the cumulative-confirmed fields in the processed files.

For DRC, the recent observed case increment is `6,100 - 5,584 = 516` from 2026-08-23 to 2026-08-30, or `516/7 = 73.7` reported cases per day. The 2026-08-17 to 2026-08-30 increment is `6,100 - 5,105 = 995` over 13 days, or `76.5` per day. Deaths increased by `2,950 - 2,680 = 270` over the latest seven days and by `2,950 - 2,420 = 530` over the latest 13 days. The corresponding case/death increment ratios are `270/516 = 0.523` and `530/995 = 0.533`. The latest cumulative confirmed CFR is `2,950/6,100 = 0.484`. These support a continued-growth central case path near 516-540 per week and a lagged death path near 0.52 of reported cases.

As a simple growth diagnostic, the DRC cumulative doubling-time proxy over 13 days is approximately `13*ln(2)/ln(6,100/5,105)`, about 51 days. This is a descriptive proxy rather than a formal Rt estimate. The latest weekly increment is slightly below the 13-day daily average, so plateau risk is material but a decline is not imposed.

Uganda’s cases file has 20 cumulative confirmed cases at 2026-07-28. After the last additional case on 2026-06-21, every listed observation through 2026-07-28 is zero new cases; the values file has 20 cases and 2 deaths on 2026-07-28. The long gap between that snapshot and this issue date is treated as missing surveillance time, not as proof of zero current transmission. The crude Uganda death-to-case ratio is `2/20 = 0.10`, too small and stale to serve as a stable CFR, so the Uganda death intervals remain broad.

## Numbers

`forecasts/all/numbers/2026-09-01.csv` has 16 rows per country: weekly-new and cumulative cases and deaths for four horizons. For DRC the case medians are 550, 570, 590, 610. The cumulative medians are explicitly anchor plus running new cases: `6,100+550=6,650`; `+570=7,220`; `+590=7,810`; `+610=8,420`. The death medians are 285, 295, 305, 315, giving cumulative medians `2,950+285=3,235`, then 3,530, 3,835, and 4,150. The median weekly death/case ratios are approximately 0.518, 0.518, 0.517, and 0.516, consistent with the recent increment ratios and a lagged CFR path.

Intervals are non-negative, widen with horizon, and are applied to cumulative increments so every cumulative value is at least its anchor. The upper bound for a near-zero Uganda weekly median is retained rather than collapsed to zero. Uganda’s central case path is 0, 0, 1, 1 new cases and the death path is 0, 0, 0, 1, with wide bounds reflecting the old snapshot and small denominator.

## Turning points

`forecasts/all/turning_points/2026-09-01.csv` has 40 rows per country. At every country/metric/horizon, the four mutually exclusive regimes sum to one, and `any_substantial_change` equals plateau plus peak-decline plus reacceleration. DRC cases retain the largest continued-trend probability because 2026-08-17 to 2026-08-30 increased by 995 cases and the recent seven-day increment remained 516; plateau and peak-decline remain interior because the last-week rate is a little lower and the qualitative evidence records surveillance and access distortions. Reacceleration remains material because the spread summary records ongoing expansion to additional DRC locations.

DRC death change probabilities are no greater than case change probabilities at the same horizon because deaths lag reported cases. Uganda cases give high continued-current-regime probabilities because the listed series has been flat at 20 since 2026-06-21, while stale-data uncertainty leaves interior plateau and reacceleration probabilities. These are point-in-time endpoint classifications; they are not cumulative event probabilities and therefore need not be monotone across horizons.

## Spillover

`forecasts/all/spread/2026-09-01.csv` has 8 rows for each of the nine neighbours and 8 `ANY_NEIGHBOUR` rows. The spread summary documents the realized DRC-to-Uganda importation and onward transmission precedent, movement-linked extension within DRC along the Niania axis, and continuing concern about regional and cross-border diffusion. The highest country-level probabilities are assigned to South Sudan, Kenya, Rwanda, Burundi, and Tanzania because of proximity and movement links; lower values for the remaining neighbours are structural priors, flagged as such because the repository does not provide a country-specific observed case series for them.

Probabilities are cumulative and non-decreasing. Local transmission is below imported case for every country and horizon. Aggregate probabilities were calculated as `1 - product(1-p_i)` across the nine country-level probabilities. For example, at +1 the imported-case country probabilities sum to about 0.55 and the complement-product gives about 0.44; at +4 they sum to about 1.71 and the complement-product gives about 0.89. The analogous local-transmission aggregates are about 0.17 and 0.54. Thus the aggregate values remain between the largest country probability and the sum of country probabilities at each horizon.

## Present-state underreporting

`forecasts/all/underreporting/2026-09-01.csv` carries one reporting-rate distribution through three coherent quantities. For DRC cases, the central reporting rate is 0.500, so the central underreporting rate is `1-0.500=0.500` and the factor is `1/0.500=2.00`. The 50% rate interval 0.400-0.600 maps to underreporting 0.400-0.600 and factor 1.67-2.50; the 90% interval 0.250-0.750 maps to 0.250-0.750 and factor 1.33-4.00. DRC deaths use reporting rate 0.580, underreporting 0.420, and factor `1/0.580=1.72`; the corresponding bounds are transformed by reversing the endpoints for `1-rate` and `1/rate`.

The distributions triangulate the repository signals: delayed initial detection after clustered community deaths; the spread and context summaries’ records of community deaths not always being tested, incomplete or delayed surveillance; points of control with incomplete reporting; refusals that reduce ascertainment; strained or saturated care capacity; and access constraints. The NPI summary documents active response activities but also uneven implementation and surveillance visibility. Uganda receives lower reporting-rate medians than DRC (0.350 vs 0.500 for cases; 0.450 vs 0.580 for deaths) because its national data stop on 2026-07-28 and the available observations are small and stale. Uganda’s reporting rates are therefore no greater than DRC’s, while its underreporting rates and factors are higher.

## Recent-week late reporting

`forecasts/all/future_underreporting/2026-09-01.csv` separates recoverable right-truncation from the present-state undercount. For DRC cases, the median identity is `0.720 = 0.100+0.050+0.030+0.020+0.520`; for DRC deaths it is `0.640 = 0.090+0.050+0.030+0.030+0.440`. The residual still-unreported medians decrease as `0.620, 0.570, 0.540, 0.520` for cases and `0.550, 0.500, 0.470, 0.440` for deaths. The current DRC row is recent enough that a large right-truncation fraction is plausible, and recent-week figures should not be read as a real dip.

For Uganda’s last observable complete cohort, the case identity is `0.800 = 0.060+0.040+0.030+0.020+0.650`; the death identity is `0.740 = 0.070+0.040+0.030+0.020+0.580`. Still-unreported medians decrease from 0.740 to 0.650 for cases and from 0.670 to 0.580 for deaths. The +4 residual is at least the same order as, and for cases equal to, the permanent underreporting-rate median; the two components are not added together.

## Cross-deliverable reconciliation

1. Numbers and turning points agree: the DRC medians rise weekly, continued trend dominates, and peak-decline remains small; Uganda’s near-flat medians align with its high continued-current-regime probabilities.
2. Numbers and underreporting agree: DRC intervals widen with horizon and are broad enough for delayed, incomplete, and access-limited surveillance; Uganda intervals are wider because the latest national observation is 35 days before issue. The DRC death path uses the observed recent case/death increment relationship rather than an unrelated mortality trend.
3. Late reporting and underreporting are distinct: each current-week cohort is partitioned into four incremental backfill components plus a residual. The residual is same-order or larger than the permanent underreporting rate and is not added to it.
4. Late reporting and numbers agree: the DRC current-week case truncation median is 0.720 and death truncation median is 0.640, so the recent observation is treated cautiously and near-term bands are wide. Uganda’s late-reporting values are broader because no newer national cohort is available.
5. Spillover uses the same affected countries, with DRC’s active growth and the repository’s DRC-to-Uganda precedent as the hotspot read. Country-specific neighbour values are cumulative and reflect proximity/movement evidence where present, with structural priors where the repository has no direct country-specific surveillance series.
6. The pharma summary reports research-stage candidate-vaccine activity, stockpiling, and limited response vaccination activity, but no population efficacy for BDBV in this four-week window. No pharmaceutical-driven decline is therefore imposed on the central path.

## Self-check

The five output headers match their requested schemas. Row counts are 32 in Numbers, 80 in Turning Points, 80 in Spillover, 12 in Underreporting, and 36 in Recent-week Late Reporting. Shared dates and horizon dates are consistent within each country; the spread file uses the current DRC anchor as its single outbreak-level anchor because the two countries have different latest reliable observation dates. Number cumulative medians and bounds are anchor plus running non-negative weekly increments. Interval order is ascending throughout. Turning-point regimes sum to one, and death change probability is no greater than case change probability at each matching horizon. Spillover probabilities are cumulative, local transmission is no greater than imported case, and aggregate values satisfy the complement-product and sum bounds. Underreporting values are monotone transforms of the same rate quantiles. Late-reporting residuals are non-increasing and the median partition identities hold exactly.
