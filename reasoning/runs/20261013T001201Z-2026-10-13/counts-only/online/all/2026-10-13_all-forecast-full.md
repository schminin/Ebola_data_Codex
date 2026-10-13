# DRC Bundibugyo Ebola forecast set — 2026-10-13

This is a non-actionable, population-level forecast artifact. The shared issue time is **2026-10-13T00:38:29Z** and `forecast_date` is **2026-10-13**. All current DRC counts used in the calculations came from the repository; public web sources were used only for high-level epidemiological, surveillance, response, reporting-delay, and spillover context.

## Outputs

- [reported numbers](../forecasts/all/numbers/2026-10-13_full_v2.csv)
- [turning points](../forecasts/all/turning_points/2026-10-13_full_v2.csv)
- [cross-border spillover](../forecasts/all/spread/2026-10-13_full_v2.csv)
- [present-state underreporting](../forecasts/all/underreporting/2026-10-13_full_v2.csv)
- [recent-week late reporting](../forecasts/all/future_underreporting/2026-10-13_full_v2.csv)

The reproducible generator is [reasoning/code/generate_forecasts.py](code/generate_forecasts.py). It uses 30,000 seeded scenarios (`SEED=20261013`) and writes all five outputs from the same shared scenario construction. The `_v2` suffix reflects a rerun after an earlier same-date partial pass; the five linked files are the final set.

## Evidence and public sources

The DRC numerical input was [data/processed/DRC_numerical_data_daily.csv](../data/processed/DRC_numerical_data_daily.csv), with its repository metadata in [data/processed/DRC_numerical_data_daily_metadata.json](../data/processed/DRC_numerical_data_daily_metadata.json). The Uganda precedent was read from [data/processed/uganda/numerical_data_uganda_cases.csv](../data/processed/uganda/numerical_data_uganda_cases.csv) and [data/processed/uganda/numerical_data_uganda_numerical_values.csv](../data/processed/uganda/numerical_data_uganda_numerical_values.csv). No web source replaced or adjusted the DRC count series.

Public, non-operational context used:

- WHO Disease Outbreak News, **8 October 2026**, describes continued DRC transmission concentrated in the east, expansion to an additional North Kivu health zone, and high-level surveillance/contact-follow-up pressure: https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON619
- WHO's DRC outbreak situation page, accessed **13 October 2026**, summarizes ongoing response and cross-border preparedness context: https://www.who.int/emergencies/situations/ebola-outbreak---drc-2026
- WHO Collaboratory's risk-of-spread page, refreshed **19 August 2026** with an analysis cutoff of **12 August 2026**, supports hazard-based importation framing and identifies Uganda, South Sudan, Rwanda, Tanzania, and Zambia among the higher-risk nearby settings: https://who-collaboratory.github.io/ebola-resources/risk-of-spread/
- Beesley, Osthus, and Del Valle, **submitted 27 October 2021 / published 2022**, motivates separating reporting-delay estimation from the disease-count forecast and using sensitivity analysis when detailed delay histories are unavailable: https://pmc.ncbi.nlm.nih.gov/articles/PMC9200328/

Operational biological or clinical material was not used.

## Shared frame

The latest eligible row on or before the cutoff is **anchor_date = 2026-10-10**, with anchor **8,978 confirmed cases** and **4,336 confirmed deaths**. These are the national series fields `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. The latest row is two days before the cutoff; the missing 7–8 October values do not get imputed into the anchor.

`current_week_ending` is **2026-10-11**. The first four Sundays strictly after the forecast date are:

| horizon | horizon_date | days_from_anchor | horizon_week_ending |
|---|---|---:|---|
| +1 | 2026-10-18 | 8 | 2026-10-18 |
| +2 | 2026-10-25 | 15 | 2026-10-25 |
| +3 | 2026-11-01 | 22 | 2026-11-01 |
| +4 | 2026-11-08 | 29 | 2026-11-08 |

The spillover neighbour set is **Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia**, plus the derived `ANY_NEIGHBOUR` union row. Kenya is not included because it is not a DRC land-border neighbour under the requested definition.

## Current dynamics and numbers

The last three complete seven-day report-date increments, calculated from the DRC repository series, are:

- cases: `2026-09-19→09-26 = 395`, `09-26→10-03 = 477`, `10-03→10-10 = 434`;
- deaths: `2026-09-19→09-26 = 202`, `09-26→10-03 = 213`, `10-03→10-10 = 222`.

Thus the latest reported week is 62.0 cases/day and 31.7 deaths/day. The latest week-on-week ratios are `434/477 = 0.91` for cases and `222/213 = 1.04` for deaths. As descriptive report-rate proxies, the case decline half-time is about `7 ln(2)/|ln(0.91)| = 50 days`, while the death growth doubling time is about `7 ln(2)/ln(1.04) = 118 days`; these are not formal Rt estimates because the repository is a cumulative notification series rather than an onset line list.

The generator sets the baseline seven-day report flow to a named weighted recent average:

`base_week = 0.60×current_week + 0.30×prior_week + 0.10×two_back`.

This gives **443.0 cases** and **217.3 deaths** per seven days. Each path then applies a shared dynamic shock, metric-specific noise, and one broad response/access scenario: 25% response-strengthening effects centered at log reduction −0.16, 65% no discrete effect, and 10% access-disruption effects centered at log increase +0.15. These are public-health scenario parameters, not claims that a particular intervention occurred. The evidence supports allowing non-pharmaceutical surveillance/response strengthening and access disruption to affect the window; no separate pharmaceutical effect is asserted because no current-outbreak pharmaceutical intervention evidence was used.

For each horizon and metric, the path intensity is Poisson-sampled after adding the same recoverable backfill paths used in the late-reporting deliverable. The central reported new-count paths are:

| metric | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|
| cases | 611 | 517 | 480 | 451 |
| deaths | 294 | 250 | 231 | 215 |

The corresponding central cumulative reported counts are **9,589, 10,111, 10,595, 11,051 cases** and **4,630, 4,881, 5,114, 5,331 deaths**. These are medians of joint paths, not sums of separately rounded medians. Every path obeys `cumulative = anchor + cumulative sum(new)`; the `+1` quantiles therefore obey the exact anchor-plus-new identity. Count intervals widen with horizon because they accumulate rate uncertainty, intervention/access uncertainty, Poisson variation, and the shared reporting-backlog uncertainty; cumulative intervals are non-decreasing across horizons.

## Turning points

Turning-point probabilities are generated from those same new-count paths. For each path and metric, the endpoint rate is `new_horizon / days_from_anchor`, compared with the current `weekly_increment/7`. The endpoint thresholds are named in the code: ratio `< 0.95` is `peak_decline`, `0.95–1.05` is `plateau`, `>1.30` is `reacceleration`, and the remaining upward paths are `continued_trend`. The classification is endpoint-based, so a path that rises and then ends near-flat is plateau, and a path that rises and ends lower is peak decline.

The emitted probabilities of `any_substantial_change` (the sum of plateau, peak decline, and reacceleration) are:

| metric | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|
| cases | 0.54 | 0.64 | 0.72 | 0.78 |
| deaths | 0.53 | 0.64 | 0.74 | 0.80 |

For cases, the +1 four-way regime probabilities are continued trend 0.46, plateau 0.10, peak decline 0.06, and reacceleration 0.38. By +4 they are 0.22, 0.11, 0.40, and 0.27. For deaths, the corresponding +1 values are 0.47, 0.16, 0.12, and 0.25, and the +4 values are 0.20, 0.11, 0.48, and 0.21. The CSV contains the complete 40-row set. Since these are point-in-time endpoint probabilities, they need not be monotone across horizons.

## Spillover

For each case path, exposure is `1.25 × cumulative future reported cases / 1000`. The 1.25 factor is a named conservative adjustment from confirmed reports to a broad active-transmission exposure proxy; it is not used to alter the DRC count forecast. Neighbour-specific daily-hazard coefficients per 1,000 exposure are: Uganda 0.120, South Sudan 0.060, Rwanda 0.050, Burundi 0.045, Tanzania 0.040, Central African Republic 0.030, Republic of the Congo 0.025, Angola 0.020, and Zambia 0.015. They encode proximity to active eastern DRC corridors, movement connectivity, importation precedent, and preparedness uncertainty. The latest Uganda repository snapshot is 2026-07-28 with 15 imported and 5 local confirmed cases; the Uganda local-transmission multiplier is therefore calculated as `5/15 = 0.333`. Other local multipliers are explicit scenario parameters in the code: 0.32 South Sudan, 0.30 Rwanda, 0.28 Burundi, 0.25 Tanzania, 0.25 Central African Republic, 0.22 Republic of the Congo, 0.20 Angola, and 0.20 Zambia.

For neighbour `i`, the reported probability is the shared-path average of `1−exp(−hazard_i×exposure)`. `ANY_NEIGHBOUR` uses the conditional-independent Poisson union given the shared exposure: `1−exp(−sum_i hazard_i×exposure)`. This creates positive dependence through the common DRC trajectory and guarantees the required bounds: every union probability is at least the largest component and no greater than the sum of components; local transmission is below importation for each neighbour.

The `ANY_NEIGHBOUR` probabilities are:

| event | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|
| imported_case | 0.272 | 0.441 | 0.562 | 0.651 |
| local_transmission | 0.088 | 0.156 | 0.215 | 0.267 |

Uganda is the highest individual-risk neighbour in this construction: its imported-case probabilities are 0.090, 0.160, 0.220, and 0.273; local-transmission probabilities are 0.031, 0.056, 0.080, and 0.101. The model does not have country-specific current movement volumes, border detection sensitivity, contact-follow-up completeness, or current readiness measures for every neighbour; those unassessed signals are represented by broad, explicit hazard judgements rather than fitted claims.

## Present-state underreporting

The anchor reported death-to-case ratio is `4,336/8,978 = 0.483`. The underreporting distributions are separate from pending reports: cases use `Beta(10,12)` reporting rate and deaths use `Beta(17,7)`. Their medians are **0.452 for cases** and **0.714 for deaths**, giving underreporting-rate medians **0.548** and **0.286**, and underreporting-factor medians **2.21** and **1.40**. The implied true death-to-case ratio at the medians is approximately `0.483×(0.452/0.714) = 0.306`, so the reported death/case relationship is not forced to have equal ascertainment.

These broad priors triangulate the observed high crude CFR, deaths still pending among recent reports, response surveillance gaps, and access/community-capture uncertainty. The repository does not provide enough information to directly assess community-death capture, suspected cases never tested, detailed contact-follow-up gaps, or onset-to-confirmation ascertainment, so these distributions remain wide. The three emitted quantities are monotone transforms of the same reporting-rate draws: for example, `underreporting_rate = 1−reporting_rate` swaps interval sides, and `underreporting_factor = 1/reporting_rate` reverses the tails. The output contains the six requested rows with rates to three decimals and factors to two decimals.

## Recent-week late reporting

The current cohort is the seven-day interval ending 2026-10-11. Because the repository has observations only through 2026-10-10, this is explicitly right-truncated; it is not treated as a complete observed week. The cohort is represented by the latest report-date increment as a proxy because onset/date-of-death line lists are not in the repository.

For cases, `unreported_this_week ~ Beta(10,5)`; for deaths, `Beta(9,6)`. Conditional on that missing-now fraction, arrival shares across +1, +2, +3, +4, and after +4 weeks are Dirichlet with alphas `[13,10,7,5,65]` for cases and `[15,12,8,5,60]` for deaths. Thus the scenario identities hold exactly:

`unreported_this_week = late_report_+1 + late_report_+2 + late_report_+3 + late_report_+4 + still_unreported_+4`,

and `still_unreported_+k = unreported_this_week − sum(late_report_+j, j≤k)`. The +4 residual is the share that arrives after four weeks, not never-reported disease; never-reported cases and deaths are in the present-state underreporting table.

At the emitted medians, cases have 0.674 unreported now, with still-unreported fractions 0.585, 0.517, 0.470, and 0.436 at +1 through +4. Deaths have 0.604 unreported now, with 0.512, 0.439, 0.391, and 0.360 still unreported. Quantiles of sums need not equal sums of quantiles, but the scenario identities and monotonicity hold path-by-path.

## Cross-deliverable coherence

- **Numbers ↔ turning points:** one shared set of 30,000 metric-specific new-count paths generates both. Regime probabilities sum path weights, rather than classifying only a median curve.
- **Numbers ↔ underreporting:** numbers are confirmed reported counts. Short-run ascertainment is held stable in the count process; underreporting changes the interpretation of true burden, while separate case/death reporting rates preserve their distinct observed relationship.
- **Late reporting ↔ underreporting:** the quantities partition missingness into recoverable pending reports versus reports that never arrive. Using median reporting rates, the implied share of a true cohort reported by now, +1, +2, +3, and +4 is about 0.147, 0.187, 0.218, 0.240, and 0.255 for cases, and 0.283, 0.348, 0.400, 0.435, and 0.457 for deaths, calculated as `reporting_rate×(1−still_unreported)`. These are plausible given the explicitly incomplete current cohort; median identities are only approximate because quantiles are nonlinear.
- **Late reporting ↔ numbers:** the same `late` fractions are converted to count backfill using `cohort_size = current_week_reported/(1−unreported_this_week)` and added to the future new-count Poisson intensity. At the case medians, the inferred current cohort is about `434/(1−0.674)=1,331`, and +1 backfill is about `1,331×0.084 ≈ 112` reports. For deaths it is about `222/(1−0.604)=561`, with +1 backfill about `561×0.087 ≈ 49` reports. A recent dip therefore can coexist with a substantial future report backlog.
- **Spillover ↔ the rest:** spillover exposure uses the same DRC case paths, anchor, and horizons as numbers and rises with projected cumulative reports. The hazard coefficients then translate the shared trajectory into different neighbour risks; Uganda is elevated by the repository importation/local-transmission precedent and the high-level eastern-corridor context.

## Prior forecast comparison and validation

The mounted prior exact-setting forecast was [reasoning/2026-10-06_all-forecast-full_v2.md](../reasoning/2026-10-06_all-forecast-full_v2.md), with prior CSVs under `prior_forecasts/all/`. Its 2026-10-11 cumulative medians were 9,151 cases and 4,421 deaths, with 90% intervals 8,949–9,461 and 4,322–4,560. The repository subsequently showed 8,978 cases and 4,336 deaths on 2026-10-10, inside both prior intervals. This run moves the anchor to 2026-10-10, incorporates the recent case decline from 477 to 434 per week, keeps the recent death flow near 222 per week, and retains explicit backlog uncertainty; no prior same-date markdown was mounted.

The generator asserts row counts, non-negative integer paths, cumulative ordering, exact +1 cumulative/new path identity, scenario-level late-report identities, non-increasing still-unreported paths, cumulative spillover probabilities, local ≤ imported, and all output schemas. An independent final check confirmed exact headers and row counts **16, 40, 80, 6, and 18**, interval ordering, cumulative constraints, turning-point identities, spillover monotonicity and bounds, and underreporting tail transforms. The five outputs therefore use one shared frame and are mutually coherent.
