# 2026 Bundibugyo outbreak: complete DRC forecast set

Issue time: **2026-10-20T00:35:36Z**  
Forecast date: **2026-10-20**  
Forecast country: **DRC only**  
Generated stem: **2026-10-20_full**

This is a non-actionable, population-level forecast of reported confirmed surveillance counts, turning-point probabilities, cross-border event probabilities, present-state reporting completeness, and recoverable reporting delays. No operational biological or clinical protocol information was used.

## Outputs and reproducibility

- [Numbers CSV](/work/forecasts/all/numbers/2026-10-20_full.csv)
- [Turning-points CSV](/work/forecasts/all/turning_points/2026-10-20_full.csv)
- [Spillover CSV](/work/forecasts/all/spread/2026-10-20_full.csv)
- [Present-state underreporting CSV](/work/forecasts/all/underreporting/2026-10-20_full.csv)
- [Recent-week late-reporting CSV](/work/forecasts/all/future_underreporting/2026-10-20_full.csv)

The runtime contract is implemented in [generate_all_forecasts.py](/work/reasoning/code/generate_all_forecasts.py), with seed `20261020` and 30,000 joint paths. The validator is [validate_all_forecasts.py](/work/reasoning/code/validate_all_forecasts.py). The generator uses only the Python standard library, samples one joint path set, and derives all five outputs from it. It also preserves the base stem on the first run and selects `_v2`, `_v3`, etc. if the same-date output is rerun.

## Evidence and source discipline

Current-outbreak counts were taken only from the repository:

- [DRC_numerical_data_daily.csv](/work/data/processed/DRC_numerical_data_daily.csv) and its [metadata](/work/data/processed/DRC_numerical_data_daily_metadata.json) supply the DRC national cumulative confirmed case and death series. The latest eligible row is 2026-10-18: **9,552 confirmed cases and 4,602 confirmed deaths**.
- [Uganda numerical values](/work/data/processed/uganda/numerical_data_uganda_numerical_values.csv) and [Uganda case series](/work/data/processed/uganda/numerical_data_uganda_cases.csv) supply the spillover precedent only: by the 2026-07-28 snapshot Uganda had **20 confirmed cases, 2 deaths, 15 imported cases and 5 local cases**.
- The newest safe repository summaries were read once from [context-summaries](/work/data/context-summaries/), [spread-summaries](/work/data/spread-summaries/), [npi-summaries](/work/data/npi-summaries/), [pharma-summaries](/work/data/pharma-summaries/), and [web_research](/work/data/web_research/). The latest qualitative entries (published 2026-10-19 from reports covering 2026-10-18) describe incomplete ambulance reporting, low care use in some settings, community resistance, uneven facility readiness and ongoing border/control disruption. These were used as qualitative uncertainty and ascertainment signals, never as replacement counts.
- Mobility was treated only as a static relative corridor signal, using the [mobility review README](/work/data/processed/README_bdbv2026_mobility_data.md) and its processed files. The README reports seven Uganda-side points of entry, 4,357 mean daily passengers and 30,500 mean weekly passengers, but warns that this is partial, static and not a current time series. Its cited source is the Imperial College MRC GIDA report, published 2026-05-18: [Population movement and Ebola preparedness report](https://www.imperial.ac.uk/mrc-global-infectious-disease-analysis/research-themes/preparedness-and-response-to-emerging-threats/report-ebola-18-05-2026/).

Bounded public-health context and methods were checked on 2026-10-20:

- WHO's [10 September 2026 Disease Outbreak News update](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON617) describes variable transmission, geographic expansion, access and surveillance constraints, cross-border risk, and the possibility that reported increases reflect both transmission and improved surveillance/reconciliation. I used this only to widen uncertainty and support the border-risk framing; repository counts remain authoritative.
- CDC's [Nowcasting overview](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html), accessed 2026-10-20, supports separating event-date incidence from report-date delay and accounting for right truncation with delay distributions. The DRC repository has no current onset/death-date line list, so the delay distributions below are explicit structural priors, not a fitted line-list estimate.
- WHO Africa's [response scale-up summary](https://www.afro.who.int/countries/democratic-republic-of-congo/news/scaling-stay-ahead-ebola-outbreak?form=FUNKUKTZPCK), accessed 2026-10-20, supports treating surveillance, community engagement and other response pillars as active but unevenly effective. The repository's pharmaceutical summary reports vaccination activity/preparation, while WHO's September update says evidence was insufficient to support a direct programmatic effect; consequently no direct pharmaceutical reduction is imposed in this four-week forecast.

No web source supplied a current DRC case or death number. Mixed sources containing operational biological or clinical details were not searched, transformed or stored; only high-level epidemiological and surveillance context was retained.

## Shared frame

The anchor is the latest date on or before the cutoff with either cumulative confirmed metric present:

| Field | Value |
|---|---:|
| `forecast_date` | 2026-10-20 |
| information cutoff | 2026-10-20T00:35:36Z |
| `anchor_date` | 2026-10-18 |
| confirmed cases anchor | 9,552 |
| confirmed deaths anchor | 4,602 |
| `current_week_ending` | 2026-10-18 |
| forecast Sundays | 2026-10-25, 2026-11-01, 2026-11-08, 2026-11-15 |
| `days_from_anchor` | 7, 14, 21, 28 |

The neighbour set is exactly **Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda and Zambia**. `ANY_NEIGHBOUR` is their union, not an additional country.

The four latest Sunday-to-Sunday reported increments from the repository are:

| week ending | cases | deaths |
|---|---:|---:|
| 2026-09-27 | 383 | 192 |
| 2026-10-04 | 487 | 224 |
| 2026-10-11 | 463 | 233 |
| 2026-10-18 | 486 | 221 |

The weighted report-rate baselines use weights `0.35, 0.25, 0.20, 0.20` from newest to oldest: `0.35×486 + 0.25×463 + 0.20×487 + 0.20×383 = 459.85` cases per 7 days, and `0.35×221 + 0.25×233 + 0.20×224 + 0.20×192 = 218.80` deaths per 7 days. The most recent week-to-week report-rate ratios are `486/463 = 1.05` for cases and `221/233 = 0.95` for deaths. These give a cases report-rate doubling proxy of about `ln(2)/ln(486/463) = 14.0` weeks and a deaths report-rate half-time of about `ln(2)/|ln(221/233)| = 13.1` weeks; they are not biological doubling times or an estimated biological (R_t), because the generation-time and event-date data required for that interpretation are absent. The current reported death-to-case ratio is `4,602/9,552 = 0.482`; the weighted weekly report ratio is `218.80/459.85 = 0.476`, so the two metrics are forecast separately but kept on a consistent reported-count scale.

## 1. Reported numbers

The [numbers CSV](/work/forecasts/all/numbers/2026-10-20_full.csv) has 16 rows. For each path and metric, the generator:

1. draws a metric-specific dynamic mode, a shared national shock and metric-specific rate noise;
2. draws a non-negative overdispersed count for each 7-day future interval; and
3. adds the same path's recoverable late-report arrivals used by the late-reporting CSV.

The named mode weights are cases `(0.34, 0.25, 0.24, 0.17)` and deaths `(0.34, 0.24, 0.24, 0.18)` for continued trend, reacceleration, plateau and peak decline. Their log-rate slopes at +4 are cases `(0.020, 0.145, 0.000, -0.145)` and deaths `(-0.015, 0.135, 0.000, -0.150)`, interpolated across the four weeks. The shared shock standard deviation is `0.075`; metric-specific rate-noise standard deviations are `0.115` and `0.125`; the count overdispersion shape is `18`. This treats response scale-up as capable of moving paths toward plateau/decline, but leaves a substantial rebound branch because the latest series remains high and the qualitative summaries describe uneven access, surveillance and acceptance.

Representative medians with central 90% intervals are:

| metric/type | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|
| cases new | 491 (303–754) | 475 (291–738) | 468 (287–736) | 465 (280–741) |
| cases cumulative | 10,043 (9,855–10,306) | 10,531 (10,242–10,907) | 11,012 (10,637–11,487) | 11,489 (11,028–12,065) |
| deaths new | 232 (142–361) | 226 (137–354) | 222 (133–351) | 217 (129–349) |
| deaths cumulative | 4,834 (4,744–4,963) | 5,066 (4,927–5,250) | 5,294 (5,113–5,524) | 5,518 (5,294–5,798) |

The cumulative values are pathwise `anchor + sum(new intervals)`, not sums of marginal quantiles. Thus +1 cumulative quantiles equal anchor plus +1 new quantiles exactly; later cumulative quantiles are computed after pathwise summation. Cumulative intervals widen with horizon because rate, shock, count and backlog uncertainty accumulate. New-count medians are broadly flat-to-declining after the current high week, while their intervals remain wide enough to retain rebound and backlog scenarios.

## 2. Turning points

The [turning-points CSV](/work/forecasts/all/turning_points/2026-10-20_full.csv) has 40 rows and uses the exact new-count paths from Numbers. It never classifies cumulative counts. For each metric and horizon, the endpoint log-rate relative to its weighted current baseline is classified as:

- `reacceleration` if the endpoint is above `+0.120` log units;
- `peak_decline` if it is below `-0.080` and a prior/current peak is present;
- `plateau` if it is within `±0.060`; and
- `continued_trend` otherwise.

The current cases series has a small positive recent report-rate change, while deaths have a small negative one. The path-level regime probabilities are:

| metric/horizon | continued trend | reacceleration | plateau | peak decline | any substantial change |
|---|---:|---:|---:|---:|---:|
| cases +1 | .11 | .42 | .16 | .31 | .89 |
| cases +2 | .11 | .38 | .17 | .34 | .89 |
| cases +3 | .11 | .36 | .16 | .37 | .89 |
| cases +4 | .11 | .35 | .16 | .38 | .89 |
| deaths +1 | .43 | .41 | .16 | .00 | .57 |
| deaths +2 | .30 | .38 | .16 | .16 | .70 |
| deaths +3 | .22 | .36 | .16 | .26 | .78 |
| deaths +4 | .18 | .34 | .16 | .32 | .82 |

These are sums of path weights, not classifications of the median path. The generator rounds the three non-continued regimes first and sets `continued_trend = 1 - any_substantial_change`, so the displayed rows satisfy both requested identities exactly at two decimals. An up-then-down path is assigned `peak_decline` when its endpoint is down after a path-level peak; it is not labelled from the cumulative curve.

## 3. Cross-border spillover

The [spillover CSV](/work/forecasts/all/spread/2026-10-20_full.csv) defines `imported_case` as at least one new officially confirmed BDBV case of any origin in a neighbour after the cutoff and by the horizon. `local_transmission` means at least one confirmed case acquired within that neighbour in the same window, including neighbours with earlier cases.

The +4 imported-event priors are Angola `.012`, Burundi `.070`, Central African Republic `.030`, Republic of the Congo `.020`, Rwanda `.080`, South Sudan `.105`, Tanzania `.060`, Uganda `.130` and Zambia `.016`. They are not current case counts. They combine the source trajectory, eastern DRC proximity, the repository's Uganda importation/local-transmission precedent, the partial mobility-corridor evidence, and qualitative control/preparedness context. Country-specific current surveillance completeness, exact corridor-specific incidence, and comparable preparedness measures for every neighbour could not be assessed directly.

For each joint DRC path, the source multiplier is `0.65 + 0.35 × (four-week DRC case total)/(4×459.85)`, bounded to `[0.35, 2.0]`, multiplied by a shared lognormal border shock with log standard deviation `0.12`. The country hazard is then distributed over weeks with shares `(0.30, 0.26, 0.23, 0.21)`. Local transmission is conditional on importation, with conditional probabilities `(0.12, 0.20, 0.28, 0.34)` by horizon. `ANY_NEIGHBOUR` is computed pathwise as `1 - Π_i(1-p_i)` under conditional independence across neighbours given the shared DRC trajectory and border shock; this preserves common-source dependence and guarantees the requested union bounds.

The union medians are:

| horizon | any imported case | any local transmission |
|---|---:|---:|
| +1 | .154 | .020 |
| +2 | .268 | .059 |
| +3 | .357 | .113 |
| +4 | .428 | .168 |

The eastern neighbours receive the largest source-corridor weights: Uganda is highest because the repository records the 2026 Uganda precedent and the mapped Uganda-facing corridor signal; South Sudan, Rwanda, Burundi and Tanzania remain material because they are closer to the active eastern DRC trajectory. Angola, Zambia, Central African Republic and Republic of the Congo are lower in this model because the available active-source and corridor evidence is less proximate, not because their risk is zero.

## 4. Present-state underreporting

The [underreporting CSV](/work/forecasts/all/underreporting/2026-10-20_full.csv) covers events up to the anchor that are never reported as confirmed. Reports still pending are excluded and belong to section 5. The current reported CFR of `.482`, the qualitative evidence of community deaths and incomplete death ascertainment, incomplete ambulance reporting, low care use in some settings, and unresolved testing/contact-follow-up denominators all support a broad ascertainment distribution. The high reported CFR is not interpreted as proof of complete death ascertainment because recent deaths may be pending and the observed case mix is selected by surveillance.

One metric-specific reporting-rate draw is used per path: `Beta(7,14)` for cases and `Beta(6,16)` for deaths. These are named broad priors, not fitted estimates. Their medians and central 90% intervals are:

| metric | reporting-rate median (lo90–hi90) | underreporting-rate median (lo90–hi90) | factor median (lo90–hi90) |
|---|---:|---:|---:|
| cases | .328 (.176–.509) | .672 (.491–.823) | 3.05 (1.96–5.66) |
| deaths | .265 (.132–.439) | .735 (.561–.868) | 3.77 (2.28–7.57) |

The three rows per metric are transforms of the same draws: `underreporting_rate = 1 - reporting_rate` and `underreporting_factor = 1/reporting_rate`, with interval sides reversed where required. Numbers forecast reported counts, so these distributions do not inflate the forecast. Stable ascertainment is assumed over the four-week window except for the explicitly modelled recoverable reporting delay; cases and deaths retain separate reporting priors and separate future-count noise.

Signals that could not be directly assessed include a current onset-to-report line list, a complete community-death denominator, complete outcomes for suspected cases, and contemporaneous contact-follow-up coverage with a consistent denominator.

## 5. Recent-week late reporting

The [future-underreporting CSV](/work/forecasts/all/future_underreporting/2026-10-20_full.csv) models only the recoverable delay among cases by symptom onset and deaths by date of death in the seven days ending 2026-10-18. Never-reported events remain in section 4. Current-cohort unreported medians are `.173` for cases and `.187` for deaths. The delay shares are sampled around cases `(0.43, 0.25, 0.14, 0.07, 0.11)` and deaths `(0.36, 0.24, 0.16, 0.09, 0.15)` for +1, +2, +3, +4 and after +4, with gamma variation around each composition.

Median fractions are:

| metric | unreported now | late +1 | late +2 | late +3 | late +4 | still after +4 |
|---|---:|---:|---:|---:|---:|---:|
| cases | .173 | .082 | .047 | .025 | .012 | .020 |
| deaths | .187 | .077 | .051 | .033 | .018 | .031 |

The marginal medians do not sum exactly because they are quantiles of different projections. On every simulated path, however, `unreported_this_week = late_+1 + late_+2 + late_+3 + late_+4 + still_+4`, and `still_+k = unreported_this_week - sum(late_+j, j≤k)`. The same path-level late-report amounts are added to Numbers, so a recent dip in the report series is not treated as a transmission peak without backfill uncertainty. The right-truncation magnitude and metric-specific delay shape could not be fitted directly because the repository has no current event-date/report-date line list.

Using the median reporting rates from section 4, the implied share of each cohort's true events reported by +k is `reporting_rate × (1 - still_unreported_+k)`. For cases this is approximately `.328×(.890,.939,.967,.980) = (.292,.308,.317,.321)` by +1 to +4. For deaths it is approximately `.265×(.860,.914,.949,.969) = (.228,.242,.252,.257)`. These values are plausible under the model because the never-reported component remains separate and the recoverable backlog becomes small but nonzero after four weeks.

## Cross-deliverable reconciliation

1. **Numbers ↔ turning points.** Turning-point probabilities are sums of regime labels over the exact Numbers new-count paths. They use neither cumulative paths nor marginal medians.
2. **Numbers ↔ underreporting.** Numbers forecast reported confirmed cases and deaths. Stable ascertainment is assumed across the forecast window; section 4 is not multiplied into section 3.1. The reported death-to-case relationship is kept consistent through separate metric baselines, separate rate noise and the observed weekly ratio `.476`.
3. **Late reporting ↔ underreporting.** Section 4 is the never-confirmed share; section 5 is the delay among reports that eventually arrive. They are disjoint. The implied reported-by-+k shares above use the section-4 reporting-rate draw with section-5 still-unreported paths.
4. **Late reporting ↔ numbers.** The same path-level delay shares add current-cohort arrivals to future report-count intervals. At median scale, the recoverable backlog is approximately `459.85×.173 = 79.6` cases and `218.80×.187 = 40.9` deaths spread across the four future weeks rather than inserted as a one-time surge.
5. **Spillover ↔ the rest.** Spillover uses the same DRC case paths and source multiplier as Numbers. The eastern hotspot/corridor reading and Uganda precedent determine the neighbour ordering; local transmission is conditional on importation, so it remains below imported-case risk for every neighbour and horizon.

## Comparison with the mounted prior

The prior exact-setting forecast is [2026-10-13_all-forecast-full_v2.md](/work/reasoning/2026-10-13_all-forecast-full_v2.md), with its CSVs under [prior_forecasts](/work/prior_forecasts/). Its +1 horizon ended 2026-10-18 and had medians of 555 new cases and 267 new deaths. The observed increments from the prior anchor (2026-10-10) through the current anchor (2026-10-18) were 574 cases and 266 deaths, so the prior was close on deaths and modestly low on cases. At the common 2026-11-08 endpoint, the current +3 medians are 11,012 cases and 5,294 deaths versus the prior +4 medians of 10,960 and 5,299; the current forecast therefore retains a similar near-term trajectory while moving the frame forward one week. The present-state reporting medians remain `.328` for cases and `.265` for deaths, while the late-report medians fall from `.201/.224` to `.173/.187` after the newer series caught up. The +4 `ANY_NEIGHBOUR` medians rise from `.414` imported and `.141` local in the prior set to `.428` and `.168`, reflecting the updated active-source path and not a change in the neighbour set.

## Self-check and summary

The validator passed: 16 Numbers rows, 40 turning-point rows, 80 spillover rows, 6 underreporting rows and 18 late-reporting rows; exact requested headers; shared frame; interval ordering; cumulative properties; turning-point identities; spillover monotonicity, local ≤ imported and union bounds; underreporting transforms; and late-report monotonicity. The five values are traceable to the shared generator and its named parameters.

The DRC reported series is forecast to remain high but broadly flat-to-declining in weekly medians, with 491 cases and 232 deaths in the week ending 2026-10-25 and cumulative medians of 11,489 cases and 5,518 deaths by 2026-11-15. Cases retain a high probability of peak-decline or rebound classification, while deaths move from more continued-trend probability at +1 toward more peak-decline probability later. Present-state never-confirmed shares have medians of 67.2% for cases and 73.5% for deaths, and recent recoverable delay medians are 17.3% and 18.7% of the current cohort. Uganda is the highest-risk neighbour in the border model, with any-neighbour imported-case risk .428 and local-transmission risk .168 by +4. All five CSVs share the 2026-10-18 anchor and common simulated frame and are mutually coherent.
