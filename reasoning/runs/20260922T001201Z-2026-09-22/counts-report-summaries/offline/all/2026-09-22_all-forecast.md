# Bundibugyo outbreak: combined population-level forecast

Run date: 2026-09-22. Shared issue time: 2026-09-22T00:29:23Z. Frozen source commit: `5d8c5f60beb980063a5fc21c652e4582461adfe0`. This is an offline, non-actionable forecast of reported confirmed surveillance counts and population-level probabilities.

## Evidence and source handling

I read the numerical surveillance files `data/processed/DRC_numerical_data_daily.csv`, `data/processed/DRC_numerical_data_daily_metadata.json`, `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`. I also read the screened high-level summaries in `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`, plus the prior companion `reasoning/2026-09-15_all-forecast.md` and prior CSVs under `prior_forecasts/all/` for comparison and calibration only. No internet sources or code execution were used.

The numerical case and death forecasts use reported cumulative confirmed fields. The DRC processed national series is preferred over any conflicting secondary value because its metadata identifies the INSP-aligned series and its latest row is 2026-09-19. The Uganda cases file and numerical-values snapshot are older: the metadata gives a dashboard as-of date of 2026-07-28, with 20 cumulative confirmed cases and 2 cumulative confirmed deaths. Only high-level surveillance, reporting-quality, access, movement, response, and research-status findings were used; protocol-like biological, laboratory, clinical, or pharmaceutical implementation details were excluded.

## Shared frame

- Forecast date: `2026-09-22`.
- Affected countries: `DRC` and `Uganda`. Both remain in scope as active/ongoing transmission; no recovered medevac-only country is added.
- DRC anchor: 2026-09-19, 7,672 reported confirmed cases and 3,699 reported confirmed deaths.
- Uganda anchor: 2026-07-28, 20 reported confirmed cases and 2 reported confirmed deaths.
- Week-ending convention: Sunday. The next four Sundays on or after the forecast date are 2026-09-27, 2026-10-04, 2026-10-11, and 2026-10-18.
- DRC `days_from_anchor`: 8, 15, 22, 29. Uganda `days_from_anchor`: 61, 68, 75, 82.
- Current late-reporting cohorts: DRC week-ending 2026-09-20 because the numerical series ends 2026-09-19; Uganda week-ending 2026-07-26, the latest complete Sunday cohort represented before the 2026-07-28 snapshot.
- Neighbours: Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya.

The numbers and turning-point files use country-specific anchors and the same four horizon dates. The spillover file uses the DRC anchor date for the source-country union and the same horizon dates. Late-reporting dates are cohort-relative: DRC 2026-09-20 through 2026-10-18 and Uganda 2026-07-26 through 2026-08-23.

## Derived surveillance arithmetic

For DRC, the latest comparable Sunday-to-Saturday increments in the processed series are:

- 2026-08-23 to 2026-08-29: cases `6041 - 5584 = 457`; deaths `2911 - 2680 = 231`.
- 2026-08-30 to 2026-09-05: cases `6604 - 6100 = 504`; deaths `3175 - 2950 = 225`.
- 2026-09-06 to 2026-09-12: cases `7200 - 6686 = 514`; deaths `3475 - 3226 = 249`.
- 2026-09-13 to 2026-09-19: cases `7672 - 7258 = 414`; deaths `3699 - 3510 = 189`.

The four-week case total is `457+504+514+414 = 1889`, or 472.25 per week; the death total is `231+225+249+189 = 894`, or 223.5 per week. The latest weekly death-to-case increment ratio is `189/414 = 0.457`; over the four windows it is `894/1889 = 0.473`; the latest cumulative ratio is `3699/7672 = 0.482`. The 414-case latest week is treated cautiously as a possible right-truncation/reporting dip rather than a confirmed turn. The central case path of 500, 510, 520, 530 is therefore a modest continuation around the recent average, and the death path of 240, 245, 250, 255 follows approximately 0.48 times the case path (`240/500 = 0.480`, `245/510 = 0.480`, `250/520 = 0.481`, `255/530 = 0.481`).

For Uganda, the files provide 20 cumulative confirmed cases on 2026-07-28 and 2 cumulative confirmed deaths on that date, with no newer national count series. The low central path is consequently 1, 1, 1, 2 new reported cases and 0, 0, 1, 1 deaths, while the wide upper bounds preserve uncertainty from the stale snapshot. This is not interpreted as evidence that transmission stopped.

The summaries provide the reporting adjustments. The context and NPI summaries record delayed detection, community-death and alert/reporting gaps, incomplete contact follow-up in several areas, and persistent health-system and access constraints. The recent material records contact follow-up falling below the operational threshold in multiple areas, near-capacity treatment settings in North Kivu, and continuing logistics and reporting constraints in Haut-Uele. The spread summary records the eastern DRC focus, activity near the Uganda and South Sudan borders, movement corridors, and the realized DRC-to-Uganda spread. These findings support continued DRC transmission, wide ascertainment intervals, a stale-data penalty for Uganda, and proximity-weighted spillover probabilities.

The pharma summary records vaccine allocation/planning and response-support activity, but no in-window efficacy estimate for a Bundibugyo-specific vaccine or therapeutic. No pharmaceutical-driven decline is imposed on the central paths.

## Numbers

`forecasts/all/numbers/2026-09-22.csv` contains 32 rows, 16 per country: weekly-new and cumulative cases/deaths at four horizons.

For DRC, the case medians are 500, 510, 520, and 530. Cumulative medians are running sums from 7,672: `7672+500=8172`, then `+510=8682`, `+520=9202`, and `+530=9732`. The death medians are 240, 245, 250, and 255; cumulative medians are `3699+240=3939`, then 4,184, 4,434, and 4,689. The central death-to-case ratios stay near the data-derived 0.48. Cumulative intervals are the anchor plus non-negative running increment intervals; for example, the +4 case median and 50% bounds are `7672+500+510+520+530=9732`, `7672+320+360+340+320=9072`, and `7672+620+660+700+740=10392`.

For Uganda, cumulative medians are 21, 22, 23, and 25 from the anchor 20; cumulative death medians are 2, 2, 2, and 3 from the anchor 2. The upper bounds remain non-zero when the central weekly death median is zero, and Uganda's bands are much wider because the anchor is 61-82 days before the forecast horizons and the source snapshot is stale.

## Turning points

`forecasts/all/turning_points/2026-09-22.csv` contains 80 rows, 40 per country. For every country, metric, and horizon, the four mutually exclusive regimes sum to one and `any_substantial_change = plateau + peak_decline + reacceleration`. The DRC case continued-trend probabilities are 0.62, 0.58, 0.55, and 0.52, matching a modestly rising central path. Plateau is material and grows to 0.24 by +4; peak-decline remains limited because the observed series is still rising and the latest dip is treated as potentially incomplete reporting. Death change probabilities are lower than case change probabilities at every matching horizon because deaths lag cases.

Uganda probabilities are deliberately less certain and non-monotone across horizons because the latest national snapshot is old. Its case change mass is 0.48, 0.55, 0.52, and 0.58, while death change mass is no greater at 0.30, 0.35, 0.32, and 0.40. These are point-in-time endpoint regimes, not cumulative event probabilities.

## Spillover

`forecasts/all/spread/2026-09-22.csv` contains 80 rows: 8 per each of 9 neighbours and 8 `ANY_NEIGHBOUR` rows. Imported-case probabilities are highest for South Sudan, Rwanda, Burundi, Tanzania, and Kenya because of geographic proximity and movement connectivity to the active eastern DRC/Uganda setting; local-transmission probabilities are lower for each country. The Republic of the Congo, Central African Republic, Zambia, and Angola values are lower and are explicitly structural priors because no country-specific confirmed-case time series for those neighbours is present in the repository.

For imported case, the country-level probability sums are 0.352, 0.635, 0.995, and 1.385 at +1 through +4. The aggregate complement calculations are `1-product(1-p_i) = 0.303, 0.486, 0.658, 0.786` after rounding. For local transmission the corresponding country-level sums are 0.108, 0.216, 0.368, and 0.530, and the aggregate complement values are 0.103, 0.197, 0.315, and 0.422. Every aggregate is at least the largest individual probability and no greater than the country-level sum; local transmission is no greater than imported case and all cumulative sequences are non-decreasing.

## Present-state underreporting

`forecasts/all/underreporting/2026-09-22.csv` carries one reporting-rate distribution through three coherent quantities for each metric. For DRC cases, the median reporting rate is 0.500, so the median underreporting rate is `1-0.500=0.500` and the factor is `1/0.500=2.00`. The rate 50% interval 0.380-0.620 maps to a factor interval `1/0.620=1.61` to `1/0.380=2.63`; the 90% interval maps to 1.28-4.55. DRC death reporting is centred at 0.580, giving underreporting 0.420 and factor `1/0.580=1.72`.

Uganda case reporting is centred at 0.300, giving underreporting 0.700 and factor `1/0.300=3.33`; Uganda death reporting is centred at 0.400, giving underreporting 0.600 and factor 2.50. At every reported quantile, Uganda's reporting rate is no greater than DRC's, reflecting the stale small-number snapshot and missing intervening national surveillance. The wide distributions combine the numerical gap with summary evidence on community deaths, incomplete follow-up, access barriers, reporting completeness, and health-system strain; they are not intended as exact measured ascertainment fractions.

## Recent-week late reporting

`forecasts/all/future_underreporting/2026-09-22.csv` contains 36 rows, 18 per country. This is recoverable right truncation and is not added to the present-state permanent undercount.

For the DRC case cohort, the median partition is `0.620 = 0.060 + 0.030 + 0.020 + 0.010 + 0.500`; the residual sequence is 0.560, 0.530, 0.510, and 0.500. For DRC deaths it is `0.560 = 0.060 + 0.030 + 0.020 + 0.010 + 0.440`, with residuals 0.500, 0.470, 0.450, and 0.440. The +4 residuals are the same order as, or slightly above, the present-state underreporting medians for the corresponding metrics.

For the stale Uganda case cohort, `0.780 = 0.030 + 0.020 + 0.015 + 0.015 + 0.700`, with residuals 0.750, 0.730, 0.715, and 0.700. For deaths, `0.720 = 0.030 + 0.020 + 0.015 + 0.015 + 0.640`, with residuals 0.690, 0.670, 0.655, and 0.640. The slow backfill and wide intervals represent the absence of newer Uganda reporting and are not evidence that reporting has permanently stopped.

## Cross-deliverable coherence and reconciliation

1. Numbers and turning points agree: DRC medians rise modestly, continued-trend is the largest regime, plateau is meaningful, and peak-decline remains limited. Uganda's low central path is paired with substantial change uncertainty rather than a closed-chain assertion.
2. Numbers and underreporting agree: DRC intervals widen with horizon, and the case reporting-rate distribution is broad; Uganda intervals are much wider because its anchor is stale. DRC deaths follow the observed case/death increment relationship.
3. Late reporting and underreporting are separate: each cohort is partitioned into incremental backfill plus a residual, and the +4 residual is same-order or larger than the corresponding permanent underreporting median. No residual is added again to the present-state factor.
4. Late reporting and numbers agree: DRC's current cohort is incomplete at the anchor date, so the 0.620/0.560 unreported-now medians support wider near-term bands and caution against reading the latest 414-case week as a turn. Uganda's delayed cohort carries slower and wider delay uncertainty.
5. Spillover uses the same affected set and border-focused read as the other files. Active eastern DRC transmission, the DRC-to-Uganda precedent, movement corridors, and border proximity lift nearer-neighbour probabilities; no additional affected country is silently introduced.
6. Pharmaceutical evidence provides no Bundibugyo-specific in-window efficacy estimate, so no pharmaceutical-driven decline is imposed.

## Self-check

- Numbers: 32 data rows, 16 per country; all intervals are ordered; cumulative medians and bounds equal the anchor plus running non-negative increments; all cumulative values are at least the anchor.
- Turning points: 80 data rows, 40 per country; each regime sum is 1.00; `any_substantial_change` equals the three change regimes; death change probability is no greater than case change probability at each matching horizon.
- Spillover: 80 data rows; 8 per neighbour and 8 aggregate; country probabilities are non-decreasing; local transmission is no greater than imported case; aggregate complement values satisfy the max/sum bounds.
- Underreporting: 12 data rows, 6 per country; rate, complement, and reciprocal quantities use common quantile transforms; Uganda reporting-rate quantiles are no greater than DRC's.
- Late reporting: 36 data rows, 18 per country; fractions are bounded; median partition identities hold; residuals are non-increasing.
- Shared forecast date is 2026-09-22. The four number/turning-point horizon dates are identical across those files, and the spillover horizon dates match them. All figures trace to repository files or arithmetic transformations documented here.
