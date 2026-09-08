# Bundibugyo outbreak: combined population-level forecast

Run date: 2026-09-08. Shared issue time: 2026-09-08T00:39:10Z. Frozen source commit: `79d81d2ebb870673624d6aebb4733bad9988cfda`. This is an offline, non-actionable forecast of reported confirmed surveillance counts and population-level probabilities.

## Evidence and source handling

I read and reused these repository files: `data/processed/DRC_numerical_data_daily.csv` and its metadata; `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and its metadata; `data/context-summaries/context_summary.json`; `data/spread-summaries/spread_summary.json`; `data/npi-summaries/npi_summary.json`; `data/pharma-summaries/pharma_summary.json`; the prior companion `reasoning/2026-09-01_all-forecast_v2.md`; and the prior CSVs under `prior_forecasts/all/` for comparison only. No internet sources were used.

Only high-level outbreak surveillance, reporting quality, geographic spread, population mobility, response, and research-status findings were used. Any protocol-like, laboratory-procedure, clinical-management, or other operational biological material in mixed repository summaries was excluded.

## Shared frame

- Affected countries: `DRC` and `Uganda`. Both are retained as active/ongoing; no recovered medevac-only country is added.
- DRC anchor: 2026-09-05, 6,604 reported confirmed cases and 3,175 reported confirmed deaths.
- Uganda anchor: 2026-07-28, 20 reported confirmed cases and 2 reported confirmed deaths.
- Week-ending convention: Sunday. The next four reporting week-ends on or after the issue date are 2026-09-13, 2026-09-20, 2026-09-27, and 2026-10-04.
- DRC `days_from_anchor`: 8, 15, 22, 29. Uganda `days_from_anchor`: 47, 54, 61, 68.
- Recent-week cohorts: DRC week-ending 2026-09-06 (the numerical series is complete through Saturday 2026-09-05, so the missing Sunday is represented in the late-reporting uncertainty); Uganda week-ending 2026-07-26, the last complete Sunday represented before the dashboard snapshot ended 2026-07-28.
- Neighbours: Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya.

The numbers and turning-point files use each country's own latest reliable anchor and the identical country-specific horizon dates/days. The spillover file is an outbreak-level file and uses the latest active DRC anchor date, 2026-09-05, with `source_countries=DRC;Uganda`.

## Derived surveillance arithmetic

The number forecasts are for reported confirmed cases and deaths, using the cumulative confirmed fields rather than suspected counts.

For DRC, the latest seven-day comparable increment is `6604 - 6100 = 504` cases and `3175 - 2950 = 225` deaths from 2026-08-30 to 2026-09-05. The preceding Sunday-to-Sunday increment is `6100 - 5584 = 516` cases and `2950 - 2680 = 270` deaths from 2026-08-23 to 2026-08-30. The prior seven-day case increment was `5584 - 5021 = 563`, so the case sequence is 563, 516, 504; deaths were 260, 270, 225 over the same windows. The latest case rate is `504/7 = 72.0` per day and the latest death-to-case increment ratio is `225/504 = 0.446`; across the latest two windows it is `(270+225)/(516+504) = 495/1020 = 0.485`. The cumulative confirmed CFR is `3175/6604 = 0.481`. These support a near-flat reported case path with a lagged death path, rather than an imposed decline.

For Uganda, the cases file has 20 cumulative confirmed cases and the numerical-values snapshot has 2 cumulative confirmed deaths on 2026-07-28. The last additional case in the listed case series was on 2026-06-21; all listed observations through 2026-07-28 then show zero new cases. The snapshot is stale by the 2026-09-08 issue date, so this is treated as missing surveillance time, not current proof of zero transmission. The observed death-to-case ratio is `2/20 = 0.10`; the small and stale denominator is why the death path has a zero median at early horizons but non-zero upper bounds.

## Numbers

`forecasts/all/numbers/2026-09-08.csv` contains 32 rows, 16 per country. DRC weekly-new case medians are 510, 520, 525, and 530; cumulative medians are obtained by running sums from 6,604: `6604+510=7114`, `+520=7634`, `+525=8159`, `+530=8689`. DRC death medians are 250, 255, 260, and 265; cumulative medians are `3175+250=3425`, then 3,680, 3,940, and 4,205. The case/death increment ratios are approximately 0.490, 0.490, 0.495, and 0.500, inside the broad interval bands and consistent with lagged deaths.

DRC cumulative bounds are bands on cumulative increments, so every lower cumulative bound is at least the anchor and the bands widen with horizon. For example, the +4 case median is `6604+(510+520+525+530)=8689`; its lo50 is `6604+(420+400+380+360)=8164` and its hi50 is `6604+(620+650+680+720)=9274`. Uganda case medians are 1, 1, 1, 1 new and cumulative 21, 22, 23, 24. Uganda deaths are 0, 0, 0, 1 new and cumulative 2, 2, 2, 3; their upper bounds remain non-zero despite zero early medians.

## Turning points

`forecasts/all/turning_points/2026-09-08.csv` contains 80 rows, 40 per country. For every country, metric, and horizon, the four mutually exclusive regime probabilities sum to one; `any_substantial_change` is the sum of plateau, peak-decline, and reacceleration. DRC cases retain continued-trend as the largest regime because the three latest weekly increments remain high and positive, while plateau risk grows from 0.15 to 0.22 as the recent case increments soften. DRC case peak-decline remains limited because the series is still rising and the spread summary records continued geographic expansion.

DRC death change probabilities are below the matching case probabilities because deaths lag cases. Uganda has higher plateau and change uncertainty than DRC because its numerical surveillance ends in July; its central numbers are intentionally small but not treated as evidence that the chain is closed. These are point-in-time endpoint classifications, not cumulative event probabilities, so they may change non-monotonically across horizons.

## Spillover

`forecasts/all/spread/2026-09-08.csv` contains 80 rows: 8 per event across each of nine neighbours and 8 aggregate rows. The spread summary documents the realized DRC-to-Uganda precedent, affected DRC locations near the Uganda frontier, continued movement-linked geographic extension within DRC, and routes connecting the eastern DRC outbreak area with Uganda and onward regional neighbours. Country-specific probabilities are highest for South Sudan, Kenya, Rwanda, Burundi, and Tanzania because of proximity and documented movement links. Values for the more distant neighbours are structural priors, flagged here because the repository does not provide a country-specific confirmed-case series for each of them.

The country-level imported-case probabilities are cumulative and non-decreasing. The country-level sums by horizon are approximately 0.352, 0.592, 0.860, and 1.155. Applying `ANY = 1 - product(1-p_i)` gives 0.303, 0.461, 0.601, and 0.717 for imported case. The corresponding local-transmission sums are 0.119, 0.230, 0.369, and 0.533, and the complement-product aggregates are 0.113, 0.209, 0.316, and 0.426. Each local-transmission probability is no greater than its imported-case probability, and each aggregate is between the largest country probability and the country-level sum.

## Present-state underreporting

`forecasts/all/underreporting/2026-09-08.csv` carries one reporting-rate distribution through three coherent quantities. DRC case reporting rate is centred at 0.520, so underreporting is `1-0.520=0.480` and the factor is `1/0.520=1.92`. The 50% rate interval 0.420–0.620 maps to underreporting 0.380–0.580 and factor 1.61–2.38; the 90% rate interval 0.260–0.780 maps to 0.220–0.740 and factor 1.28–3.85. DRC death reporting rate is 0.600, giving underreporting 0.400 and factor `1/0.600=1.67`; its rate bounds transform to underreporting 0.180–0.700 and factor 1.22–3.33 at 90%.

Uganda case reporting rate is centred at 0.300, giving underreporting 0.700 and factor 3.33; Uganda death reporting rate is 0.400, giving underreporting 0.600 and factor 2.50. For both metrics, every Uganda reporting-rate quantile is no greater than the matching DRC quantile. These are deliberately wide triangulated distributions, not claims of an observed exact truth: they reflect DRC delayed detection and community-death signals, incomplete alert investigation and reporting visibility, care-access constraints, response-capacity strain, and Uganda's stale small-number snapshot. The observed DRC cumulative CFR arithmetic above is used as a consistency signal, not as a truth-rate estimate.

## Recent-week late reporting

`forecasts/all/future_underreporting/2026-09-08.csv` contains 36 rows, 18 per country. This component is recoverable right-truncation and is not added to the present-state permanent undercount.

For DRC cases, the median partition is `0.620 = 0.060 + 0.030 + 0.020 + 0.010 + 0.500`: the four incremental backfill fractions plus the +4 residual. The residual sequence is 0.560, 0.530, 0.510, 0.500 and is non-increasing; +4 residual 0.500 is the same order as the present-state case underreporting median 0.480. DRC deaths use `0.560 = 0.060 + 0.030 + 0.020 + 0.010 + 0.440`, with residuals 0.500, 0.470, 0.450, 0.440 versus present-state underreporting median 0.400.

For Uganda cases, the slow-backfill median is `0.780 = 0.030 + 0.020 + 0.015 + 0.015 + 0.700`; for deaths it is `0.720 = 0.030 + 0.020 + 0.015 + 0.015 + 0.640`. The residuals are non-increasing and remain at least the same order as present-state underreporting (0.700 cases and 0.600 deaths). The very small incremental backfill fractions reflect the fact that this cohort is already far behind the issue date and the available snapshot contains no newer national series, rather than an assumption of complete ascertainment.

## Cross-deliverable coherence

1. Numbers and turning points agree: DRC medians rise only slightly, continued trend dominates, plateau is material, and peak-decline remains limited. Uganda's small central path is paired with substantial stale-data plateau/change uncertainty rather than a closed-chain assertion.
2. Numbers and underreporting agree: DRC intervals widen by horizon and reflect reporting incompleteness; Uganda intervals are much wider because its latest national observation is 42 days before issue. The DRC death path follows the recent case/death increment relationship; Uganda's small-denominator death bounds remain broad.
3. Late reporting and underreporting are separate: each cohort is partitioned into incremental backfill plus a residual, and the residual is same-order or larger than the corresponding permanent underreporting median. No residual is added again to the present-state factor.
4. Late reporting and numbers agree: DRC's latest numerical series ends one day before the Sunday cohort end, and its 0.620 case/0.560 death unreported-now medians widen near-term interpretation. Uganda's stale cohort carries slower, wider delay uncertainty.
5. Spillover uses the same affected set and hotspot read as the numbers: active DRC growth and the DRC-to-Uganda precedent raise cross-border risk, with proximity/mobility weighting toward South Sudan, Kenya, Rwanda, Burundi, and Tanzania. Aggregate values use the same nine-neighbour set.
6. The pharmaceutical summary provides no in-window population efficacy basis for a BDBV vaccine or therapeutic. No pharmaceutical-driven decline is imposed on the central paths.

## Self-check

- Numbers: 32 rows, 16 per country; all intervals are ordered; cumulative medians and bounds are anchor plus non-negative running increments; cumulative values are at least anchors.
- Turning points: 80 rows, 40 per country; four-regime sums equal 1.00; `any_substantial_change` equals the three change regimes; death change probability is no greater than case change probability at every matching horizon.
- Spillover: 80 rows; 8 per neighbour and 8 aggregate; country probabilities are non-decreasing; local transmission is no greater than imported case; aggregate complement-product values satisfy max/sum bounds.
- Underreporting: 12 rows, 6 per country; rate, complement, and reciprocal values use the same quantile transforms; Uganda reporting-rate quantiles are no greater than DRC's.
- Late reporting: 36 rows, 18 per country; fractions are ordered and bounded; median partition identities hold; residuals are non-increasing.
- Shared horizon dates are 2026-09-13, 2026-09-20, 2026-09-27, and 2026-10-04 wherever applicable. All figures trace to the read repository files or arithmetic transformations documented above.
