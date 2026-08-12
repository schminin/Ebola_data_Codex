# 2026 Bundibugyo Ebola all-forecast

## Scope and sources

This is a counts-only, offline, population-level forecast issued 2026-08-12. The frozen frame is the repository state identified by commit `59a55cc42b97df638d8a414001e7f8b1fd45199b`, with shared issue time `2026-08-12T15:46:48Z`. I read and reused these repository files:

- `data/processed/DRC_numerical_data_daily.csv`, including its metadata file `data/processed/DRC_numerical_data_daily_metadata.json`.
- `data/processed/uganda/numerical_data_uganda_cases.csv` and `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, with `data/processed/uganda/numerical_data_uganda_metadata.json`.
- The previous solution set under `prior_forecasts/all/`, dated 2026-08-03, for comparison and calibration only. No prior `reasoning/<date>_all-forecast.md` was present.

Only surveillance counts and high-level reporting fields were used. The DRC metadata identifies the 2026-08-07 row as a fallback-changed output; that row falls from 4,053 cases/1,850 deaths on 2026-08-05 to 3,636/1,551 and then returns to 4,209/1,916 on 2026-08-08. I therefore treated it as a reporting artifact and used the later reliable 2026-08-10 row.

No pharmaceutical-driven decline was imposed: the repository evidence supplied no in-window BDBV vaccine or therapeutic efficacy estimate.

## Shared frame

Affected countries are DRC and Uganda. The neighbour set is Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya. Weekly endpoints are Sundays. The forecast date is 2026-08-12; the four endpoints are 2026-08-16, 2026-08-23, 2026-08-30, and 2026-09-06.

| country | anchor date | confirmed cases | confirmed deaths | next-endpoint days | late-report cohort |
|---|---:|---:|---:|---:|---:|
| DRC | 2026-08-10 | 4,449 | 2,061 | 6, 13, 20, 27 | 2026-08-09 |
| Uganda | 2026-07-28 | 20 | 2 | 19, 26, 33, 40 | 2026-07-26 |

The DRC days are the calendar differences from 2026-08-10 to each Sunday; Uganda’s are from 2026-07-28. The latest DRC Sunday cumulative case values are 3,262 on 2026-07-26, 3,802 on 2026-08-02, and 4,381 on 2026-08-09. Thus the last two complete weekly increases are 540 and 579, and `579 / 540 = 1.072`, or about 7.2% growth. The latest DRC day adds 68 cases (4,449−4,381), so it is treated as a partial post-week update rather than a new weekly rate. Uganda is flat at 20 cases from 2026-07-17 through the latest 2026-07-28 case-series row.

## Numbers

The DRC central case path is 600, 620, 640, and 660 new reported confirmed cases per week. The cumulative arithmetic is:

`4,449 + (600, 600+620, 600+620+640, 600+620+640+660) = 5,049, 5,669, 6,309, 6,969`.

The DRC all-time confirmed CFR at anchor is `2,061 / 4,449 = 0.463`. Deaths were reported in a large same-week burst in the source (`2,011−1,437 = 574` deaths against `4,381−3,262 = 1,119` cases over the corresponding two Sunday anchors, and 574/579 for the latest Sunday-to-Sunday comparison), so that short-run ratio is treated as a reporting artifact rather than a biological CFR. Future death medians are lagged and use approximately 0.52 of new cases: `315/600 = .525`, `325/620 = .524`, `335/640 = .523`, and `345/660 = .523`. Their cumulative medians are therefore 2,376, 2,701, 3,036, and 3,381. The bands widen by horizon and the cumulative bands equal anchor plus the corresponding in-band weekly increments.

For Uganda, the flat central path is 0 new cases and 0 new deaths, but upper bounds remain positive because a zero median is not treated as certainty. The case cumulative upper medians are 21, 22, 24, and 28 at the four endpoints; death cumulative upper medians are 2, 3, 4, and 6. This preserves non-negative integer counts and reflects the stale, low-count source series.

## Turning points

For DRC cases, continued trend is the modal regime at every horizon (0.64, 0.58, 0.53, 0.49); the complementary any-change probabilities are 0.36, 0.42, 0.47, and 0.51. Plateau and peak-decline rise with horizon, while reacceleration remains interior. This is consistent with the gently rising numerical median but acknowledges the anomalous DRC reporting row and truncation. Death any-change probabilities are 0.30, 0.36, 0.41, and 0.45, never exceeding the case probabilities at the same horizon.

For Uganda, the no-new-case median and long flat observed series make continued trend the modal case regime (0.72, 0.70, 0.68, 0.66), with interior probabilities for plateau, peak-decline, and reacceleration. Death change probabilities are lower (0.22, 0.24, 0.26, 0.28), as required by the sparse two-death series. Every row has `continued_trend + any_substantial_change = 1`, and the three mutually exclusive change components sum to `any_substantial_change`.

## Spillover

The affected source string is `DRC;Uganda` in every spillover row. Neighbour-specific probabilities are cumulative across the four Sundays and remain rare. South Sudan, Rwanda, and Burundi are highest because they are adjacent to the affected area; Tanzania and Kenya are intermediate; the remaining neighbours use lower structural-prior values. The Uganda numerical file supplies a repository-level cross-border precedent and movement context: 15 imported cases, 5 local cases, 2,105 inbound travellers, and 1,714 outbound travellers in its latest numerical snapshot. No neighbour-specific outbreak outcome series is present, so the residual country ranking is explicitly a structural prior rather than a claim of observed local transmission.

The aggregate uses `ANY_NEIGHBOUR = 1 − product(1−p_i)` at each horizon. For example, the +1 imported probabilities sum to 0.167 and give approximately `1−product(1−p_i)=0.156`; the +1 local probabilities sum to 0.049 and give 0.048. The aggregate values remain between the largest component and the component sum, are non-decreasing, and local-transmission probabilities are below imported-case probabilities.

## Present-state underreporting

The DRC anchor CFR of 0.463, the visible DRC testing/investigation load (13,393 under investigation on 2026-08-04 and 716 in isolation on 2026-08-10), and the source’s discontinuous cumulative revisions support a broad case reporting-rate distribution centered at 0.620. The corresponding underreporting rate is exactly `1−.620=.380`, and the factor is `1/.620=1.61`; interval endpoints use the reciprocal ordering, so the factor’s low quantile comes from the rate’s high quantile. Death reporting is centered higher at 0.760 because deaths are more likely to enter cumulative situation-report totals than all infections. Community-death share, explicit contact-follow-up gaps, and access barriers were not present as usable quantified fields in the read source and were not filled from outside knowledge.

Uganda’s case reporting rate is lower, centered at 0.480, reflecting the small and stale case series despite 2,482 persons tested and no active contacts under follow-up in the latest numerical snapshot. Uganda’s death reporting rate is 0.620. The Uganda rates are no higher than the corresponding DRC rates, and all three quantities within each country/metric are algebraic transforms of the same distribution.

## Recent-week late reporting

The DRC current-week cohort ends 2026-08-09 and has the latest complete Sunday-to-Sunday observed increments of 579 cases and 574 deaths, followed by one additional day of reporting. The case nowcast assigns 0.580 unreported currently; incremental late-report fractions are 0.030 at each of +1 through +4, leaving 0.460 still unreported at +4. For example, `.580−(.030+.030+.030+.030)=.460`. Deaths use `.450−(.040+.030+.020+.020)=.340`. Wider quantiles reflect the DRC’s discontinuous source rows and right truncation.

Uganda’s most recent weekly endpoint is 2026-07-26, while the latest case-series observation is 2026-07-28 and remains at 20. Its case fractions are `.620−(.030+.025+.025+.020)=.520`; deaths are `.500−(.030+.025+.025+.020)=.400`. The residuals are non-increasing and remain of the same order as, or slightly above, the corresponding present-state underreporting rates. Backfill is kept separate from the permanent underreporting factors, so it is not added again to the number medians.

## Cross-deliverable coherence

1. Numbers and turning points agree: DRC weekly-new medians rise, continued trend dominates, and case change probabilities exceed death change probabilities. Uganda has a zero central path, positive upper bounds, and high continued-trend probabilities for the flat observed series.
2. Numbers and underreporting agree: DRC bands are substantially wider than Uganda’s low-count bands, and the DRC death path uses a lagged approximately 0.52 CFR rather than the anomalous latest same-week death/case ratio.
3. Late reporting and underreporting agree: DRC +4 residuals are 0.460 cases and 0.340 deaths; Uganda residuals are 0.520 and 0.400. These are recoverable current-cohort residuals and are not folded into the permanent nowcast transform.
4. Late reporting and numbers agree: the sizeable current-week unreported fractions widen near-term intervals and make the latest DRC dip/revision pattern non-diagnostic of a true turn.
5. Spillover uses the same affected countries and DRC anchor, and raises border-adjacent neighbour probabilities relative to more distant land-border neighbours while retaining the realized DRC-to-Uganda precedent from the Uganda surveillance file.

## Output files

- `forecasts/all/numbers/2026-08-12.csv`
- `forecasts/all/turning_points/2026-08-12.csv`
- `forecasts/all/spread/2026-08-12.csv`
- `forecasts/all/underreporting/2026-08-12.csv`
- `forecasts/all/future_underreporting/2026-08-12.csv`

All five files use forecast date 2026-08-12. Horizon-bearing files use the shared Sunday horizon dates; country-specific anchor dates and days-from-anchor are identical wherever they appear. The five deliverables are mutually coherent and non-actionable.
