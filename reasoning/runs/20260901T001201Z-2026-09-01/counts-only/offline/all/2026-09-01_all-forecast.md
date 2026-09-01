# 2026-09-01 combined offline forecast: DRC and Uganda

## Scope, sources, and shared frame

This is a non-actionable, population-level forecast of reported confirmed counts and surveillance quantities.  The run is offline, counts-only, with issue time 2026-09-01T00:41:05Z and frozen source commit `fea3e23421d22c399e9c3d8f8cdb382975fb66c0`.  I read the following repository files once and reused them across the five outputs:

- `data/processed/DRC_numerical_data_daily.csv`
- `data/processed/DRC_numerical_data_daily_metadata.json`
- `data/processed/uganda/numerical_data_uganda_cases.csv`
- `data/processed/uganda/numerical_data_uganda_numerical_values.csv`
- `data/processed/uganda/numerical_data_uganda_metadata.json`
- prior calibration files under `prior_forecasts/all/` dated 2026-08-25 and `reasoning/2026-08-25_all-forecast.md`

The DRC metadata records 2026-08-28 as the latest paired source endpoint: **5,945 reported confirmed cases and 2,862 reported confirmed deaths**.  The numerical series also contains later non-monotone or incomplete/fallback rows (including one-case rows, a 2026-08-23 case value of 2,680, a 2026-08-27 case value of 2,824 with 43 deaths, and the 2026-08-30 fallback 39 cases/44 deaths).  Those rows are treated as reporting or merge artifacts, not as real decreases; the paired 2026-08-28 values are the DRC anchor because they are the latest values in the local metadata's component series.  Uganda's latest complete snapshot is 2026-07-28: **20 reported confirmed cases and 2 reported confirmed deaths**.  The Uganda numerical-values file records 15 imported and 5 local cases; the cases series shows no new reported cases from 2026-06-22 through 2026-07-28.

The affected set is `DRC;Uganda`; neither is excluded as a medevac-only country.  The neighbour set is `Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya`.  Reporting weeks end on Sunday.  The four common forecast endpoints are 2026-09-06, 2026-09-13, 2026-09-20, and 2026-09-27.  Their `days_from_anchor` values are 9, 16, 23, and 30 for DRC, and 40, 47, 54, and 61 for Uganda.  All CSVs that carry these shared-frame fields use these same country-specific anchor dates, horizon dates, and day counts.

## 1. Reported numbers

The DRC case growth calculation uses clean paired values from the numerical file:

- 2026-08-20 to 2026-08-28: `5,945 - 5,375 = 570`; `570/8 x 7 = 498.75` reported cases per week.
- 2026-08-09 to 2026-08-20: `5,375 - 4,381 = 994`; `994/11 x 7 = 632.5` reported cases per week.

The central weekly-new case path, 500, 500, 525, 550, therefore retains positive growth while allowing for recent deceleration.  The approximate reported doubling-time proxy lengthens from about 37 days over the earlier comparison (`ln(5,375/4,381)/11`) to about 55 days over the latest comparison (`ln(5,945/5,375)/8`).  No generation interval is present in the repository, so no biological Rt estimate is asserted.

Cumulative case medians are the anchor plus the running new medians: `5,945+500=6,445`; `+500=6,945`; `+525=7,470`; `+550=8,020`.  The same running-sum rule is used for every interval endpoint, so cumulative increments are non-negative and the bands widen with horizon.  The broad tails accommodate right-truncation and the known corrupted rows.

For deaths, the cumulative DRC ratio is `2,862/5,945 = 0.481` and the latest clean paired increment ratio is `(2,862-2,557)/(5,945-5,375) = 305/570 = 0.535`.  The death medians 260, 265, 275, 290 correspond to ratios of 0.520, 0.530, 0.524, and 0.527 against the case medians.  Death intervals are wider and lag-sensitive, but remain below their matching case intervals and span a broad, data-consistent CFR range rather than imposing a pharmaceutical-driven decline.

Uganda's central new-count path is zero for both metrics because the local complete series remains flat at 20 cases and 2 deaths through 2026-07-28.  Its upper tails increase with horizon because the observation is 35 days old at this issue date and there is no newer Uganda surveillance file.  For example, the case 90% cumulative upper path is 28, 41, 60, 87 and the death 90% upper path is 5, 8, 15, 25; neither near-zero median is incorrectly collapsed to a zero upper bound.

Output: `forecasts/all/numbers/2026-09-01.csv`.

## 2. Turning points

The four regimes are mutually exclusive endpoint classifications.  For every country, metric, and horizon, `any_substantial_change = plateau + peak_decline + reacceleration` and `continued_trend + any_substantial_change = 1.00`.

For DRC cases, the positive but slower latest growth supports continued trend probabilities of 0.64, 0.59, 0.54, and 0.50 at +1 through +4.  The remaining probability is divided between plateau, peak/decline, and reacceleration; the peak-decline component rises only gradually because the apparent dips are concentrated in known bad rows.  Death change probabilities are 0.30, 0.35, 0.40, and 0.44, no greater than the corresponding case probabilities, reflecting lag and noisier death reporting.

For Uganda, the flat observed series supports a substantial plateau component (case probabilities 0.27, 0.29, 0.31, 0.34) while stale data leave a non-zero rebound component.  Peak-decline is small because there is no observed positive wave to peak.  Death-change probabilities are 0.34, 0.38, 0.42, and 0.46, each below its same-horizon case counterpart.  Probabilities are point-in-time endpoint probabilities and are not forced to be monotone.

Output: `forecasts/all/turning_points/2026-09-01.csv`.

## 3. Cross-border spillover

The spillover CSV reports cumulative probabilities by the end of each common horizon for `imported_case` and `local_transmission`.  These are structural population-level priors, not operational movement estimates: the repository has no location-by-location mobility, border-control, or preparedness series.  The priors are weighted toward South Sudan, Rwanda, Burundi, Tanzania, and Kenya, with lower values for more distant or less directly connected neighbours, and are modestly higher than the prior frame because DRC remains in a positive reported-growth regime.  The DRC-to-Uganda precedent is represented by keeping Uganda in the active source set and by making onward transmission lower than importation.

The aggregate is calculated as `ANY_NEIGHBOUR = 1 - product(1-p_i)`.  For imported case, the resulting aggregate sequence is 0.246, 0.375, 0.488, 0.577; for local transmission it is 0.080, 0.135, 0.191, 0.248.  For example, at +1 the imported complement product is approximately `0.982 x 0.978 x 0.945 x 0.950 x 0.955 x 0.966 x 0.986 x 0.989 x 0.972 = 0.754`, giving 0.246.  The aggregate values are between the largest individual probability and the sum of individual probabilities, and each local-transmission probability is no greater than the matching imported-case probability.

Output: `forecasts/all/spread/2026-09-01.csv`.

## 4. Present-state underreporting nowcast

The repository is counts-only and does not contain an independent expected-CFR series, community-death share, contact-follow-up gap, testing backlog series, or care-seeking/access survey.  Accordingly, the reporting-rate distributions are explicitly wide structural nowcasting priors informed by the DRC merge anomalies and Uganda's stale snapshot; they are not claimed as measured completeness.  Uganda reporting rates are no greater than DRC's: cases 0.440 versus 0.600, and deaths 0.600 versus 0.720.

All three quantities use one distribution.  For DRC cases, the median arithmetic is `underreporting_rate = 1-0.600 = 0.400` and `underreporting_factor = 1/0.600 = 1.67`.  Its 50% reporting-rate interval 0.480--0.700 transforms to an underreporting interval 0.300--0.520 and factor interval `1/0.700=1.43` to `1/0.480=2.08`; the 90% factor interval is 1.19--3.13.  The DRC death median is `1-0.720=0.280`, factor `1/0.720=1.39`; Uganda cases use `1-0.440=0.560`, factor `1/0.440=2.27`; Uganda deaths use `1-0.600=0.400`, factor `1/0.600=1.67`.  Endpoint transforms are reversed for the reciprocal factor, preserving interval coherence.

Output: `forecasts/all/underreporting/2026-09-01.csv`.

## 5. Recent-week late reporting

The DRC current cohort is the latest reporting week ending 2026-08-30, which contains the 2026-08-28 anchor.  Uganda's most recent represented reporting week ends 2026-07-26, the Sunday containing the final 2026-07-28 snapshot.  DRC's current-week unreported medians are 0.600 for cases and 0.550 for deaths; Uganda's are 0.640 and 0.540.  DRC's larger near-term case interval and the old Uganda cohort are carried into the number intervals rather than treated as confirmed incidence.

The median identities are exact:

- DRC cases: `0.600 = 0.045 + 0.040 + 0.035 + 0.025 + 0.455`.
- DRC deaths: `0.550 = 0.055 + 0.045 + 0.035 + 0.025 + 0.390`.
- Uganda cases: `0.640 = 0.020 + 0.020 + 0.020 + 0.020 + 0.560`.
- Uganda deaths: `0.540 = 0.030 + 0.030 + 0.030 + 0.030 + 0.420`.

The same subtraction is applied to each listed quantile endpoint.  Residuals decrease at every horizon.  The +4 residual medians (0.455, 0.390, 0.560, 0.420) are of the same order as, and generally above, the corresponding permanent underreporting medians (0.400, 0.280, 0.560, 0.400), preventing recoverable backfill from being counted again as permanent undercount.

Output: `forecasts/all/future_underreporting/2026-09-01.csv`.

## Cross-deliverable reconciliation and self-check

Numbers and turning points agree: the DRC medians grow at a slowing rate, so continued trend remains the largest regime while plateau and peak-decline risk grows with horizon; Uganda's zero medians align with a meaningful plateau probability and non-zero stale-data rebound tail.  The DRC uncertainty bands widen to reflect the 2026-08-12--08-30 anomalies and late reporting, while Uganda's bands widen because its source ends 35 days before issue.  The death paths use the observed case/death increment ratio and remain below cases, while no pharmaceutical effect is assumed.  Spillover uses the same affected set and DRC hotspot frame; the highest neighbour probabilities are consistent with proximity/movement structural priors and not a claim of observed cases.  Late-reporting residuals are kept distinct from the present-state underreporting distributions.

Manual checks completed while writing: numbers has 16 rows per country; turning points has 40 rows per country; spillover has 8 rows for each of 9 neighbours plus 8 aggregate rows; underreporting has 6 rows per country; and late-reporting has 18 rows per country.  All number intervals are ordered, cumulative medians and endpoints equal anchor plus running weekly increments, and all values are non-negative integers.  Turning-point regime sums equal 1.00 and death change is no greater than case change.  Spillover sequences are non-decreasing, local transmission is no greater than importation, and aggregate probabilities satisfy the product and sum bounds.  Underreporting transforms use the same quantiles; late-reporting residuals are ordered, non-increasing, and satisfy the stated identities.  Shared `forecast_date`, country anchor dates, `days_from_anchor`, and common horizon dates match across the applicable CSVs.

## Handoff summary

The forecast covers active transmission in DRC and Uganda, anchored at 5,945/2,862 on 2026-08-28 and 20/2 on 2026-07-28, respectively.  DRC reported cases are projected to continue rising at roughly 500--550 per week centrally, with broad uncertainty and a slowly increasing turning-point risk.  Uganda has a zero central reported path but substantial upper-tail uncertainty because its local surveillance snapshot is stale.  Aggregate four-week spillover risk is 0.577 for an imported confirmed case and 0.248 for local transmission across the nine listed neighbours.  The five artifacts are mutually coherent on dates, affected countries, anchors, reporting delay, underreporting, intervals, and turning-point interpretation.
