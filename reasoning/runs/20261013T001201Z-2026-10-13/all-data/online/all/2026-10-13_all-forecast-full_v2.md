# 2026 Bundibugyo outbreak: complete DRC forecast set

Issue time: **2026-10-13T00:38:29Z**  
Forecast date: **2026-10-13**  
Forecast country: **DRC only**  
Final generated stem: **2026-10-13_full_v2**

This is a non-actionable, population-level forecast of reported confirmed surveillance counts, turning-point probabilities, cross-border event probabilities, present-state reporting completeness, and recoverable reporting delays. No operational biological or clinical protocol information was used.

## Output and reproducibility

- [Numbers CSV](/work/forecasts/all/numbers/2026-10-13_full_v2.csv)
- [Turning-points CSV](/work/forecasts/all/turning_points/2026-10-13_full_v2.csv)
- [Spillover CSV](/work/forecasts/all/spread/2026-10-13_full_v2.csv)
- [Present-state underreporting CSV](/work/forecasts/all/underreporting/2026-10-13_full_v2.csv)
- [Recent-week late-reporting CSV](/work/forecasts/all/future_underreporting/2026-10-13_full_v2.csv)

The runtime contract is implemented in [generate_all_forecasts.py](/work/reasoning/code/generate_all_forecasts.py), using Python's standard library, seed `20261013`, and 30,000 joint paths. It reads the repository series, constructs one shared frame, samples reporting and delay distributions, simulates one joint set of future report-count paths, and derives all five outputs from those paths. The checks are in [validate_all_forecasts.py](/work/reasoning/code/validate_all_forecasts.py); the final v2 run passed all checks. The first same-date run is retained as v1 per the rerun rule; v2 is the final corrected set after fixing the spillover CSV row schema.

## Evidence and source discipline

Current-outbreak counts came only from the repository:

- [DRC_numerical_data_daily.csv](/work/data/processed/DRC_numerical_data_daily.csv), with its [metadata](/work/data/processed/DRC_numerical_data_daily_metadata.json), supplies the DRC cumulative confirmed case and death series. The latest nonmissing values on or before the frozen cutoff are 8,978 confirmed cases and 4,336 confirmed deaths on 2026-10-10.
- Uganda's May--July precedent came only from [numerical_data_uganda_cases.csv](/work/data/processed/uganda/numerical_data_uganda_cases.csv), [numerical_data_uganda_numerical_values.csv](/work/data/processed/uganda/numerical_data_uganda_numerical_values.csv), and [metadata](/work/data/processed/uganda/numerical_data_uganda_metadata.json): 20 confirmed cases, 2 deaths, 15 imported cases and 5 local cases in the 2026-07-28 snapshot. It informs spillover only.
- The latest consolidated repository summaries were loaded once from [context-summaries](/work/data/context-summaries/), [spread-summaries](/work/data/spread-summaries/), [npi-summaries](/work/data/npi-summaries/), [pharma-summaries](/work/data/pharma-summaries/), and [web_research](/work/data/web_research/). Safe signals used were heterogeneous transmission, incomplete community visibility, access/security constraints, response scale-up, mixed community acceptance, and uncertainty about reporting completeness. Operational material in mixed sources was excluded.
- Mobility was treated as a static relative corridor signal only, from [README_bdbv2026_mobility_data.md](/work/data/processed/README_bdbv2026_mobility_data.md) and processed files below [bdbv2026_mobility_data](/work/data/raw/bdbv2026_mobility_data/). The cross-border table covers seven Uganda-side points of entry, 4,357 mean daily passengers and 30,500 mean weekly passengers; the README warns that this is a static, partial estimate rather than a current time series. Its provenance is the [Imperial College MRC GIDA report](https://www.imperial.ac.uk/mrc-global-infectious-disease-analysis/research-themes/preparedness-and-response-to-emerging-threats/report-ebola-18-05-2026/), 2026-05-18.

Bounded public-health context, all available by the issue time, was used only to set qualitative priors and methods:

- WHO's [DRC 2026 outbreak page](https://www.who.int/emergencies/situations/ebola-outbreak---drc-2026), accessed 2026-10-13, describes a difficult humanitarian, security and mobility context and ongoing surveillance, preparedness and community-engagement efforts. This supports uncertainty and border-exposure priors; it does not replace repository counts.
- WHO's [10 September Disease Outbreak News update](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON617), published 2026-09-10, notes that reported increases can include strengthened surveillance, testing, diagnostic capacity and reconciliation of previously unreported data, while transmission and geographic expansion can also continue. I use this as a reporting-artifact warning, not as a numerical input.
- WHO's [17 July Disease Outbreak News update](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON613), published 2026-07-17, documents the high-level DRC--Uganda importation precedent and ongoing regional preparedness context. Repository Uganda data remain the source for the numerical precedent.
- CDC's [nowcasting overview](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html), accessed 2026-10-13, supports separating event-date incidence from report-date delay and correcting recent right truncation using delay distributions. The DRC repository does not provide a current onset/report-date line list, so the delay distribution here is an explicit structural prior, not a fitted line-list estimate.
- ECDC's [modelling-evidence overview](https://www.ecdc.europa.eu/en/publications-data/overview-available-modelling-evidence-inform-scale-and-potential-spread), published 2026-06-17, supports using a broad reported-versus-true burden uncertainty range. I use it to widen the reporting-rate prior, not to copy a multiplier.

No web source was used for a current DRC count, and no operational biological, laboratory, sample-processing, diagnostic, treatment, dose or protocol material was searched for, transformed or stored.

## Shared frame

The anchor is the latest date on or before the cutoff with either national cumulative confirmed series present:

| Field | Value |
|---|---:|
| `forecast_date` | 2026-10-13 |
| information cutoff | 2026-10-13T00:38:29Z |
| `anchor_date` | 2026-10-10 |
| confirmed cases anchor | 8,978 |
| confirmed deaths anchor | 4,336 |
| `current_week_ending` | 2026-10-11 |
| forecast Sundays | 2026-10-18, 2026-10-25, 2026-11-01, 2026-11-08 |
| `days_from_anchor` | 8, 15, 22, 29 |

The neighbour set is exactly **Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia**. `ANY_NEIGHBOUR` is a union row, not an additional country.

The latest complete Sunday-to-Sunday report increments were 487 cases and 224 deaths for the week ending 2026-10-04, versus 383 cases and 192 deaths for the preceding week ending 2026-09-27, as represented by the repository's Sunday cumulative values. For the current week, the repository has six observed days through 2026-10-10: 375 cases and 188 deaths; scaling by 7/6 gives 437.5 cases and 219.3 deaths. The code blends the complete-week value and this right-truncated estimate 45%/55%, giving shared forecast baselines of **459.775 cases** and **221.433 deaths per seven days**.

The current report-rate proxy is therefore 437.5/487 = 0.898 for cases and 219.3/224 = 0.979 for deaths. If those one-week ratios persisted, their apparent halving times would be about 45 days and 229 days respectively; these are report-series diagnostics, not biological doubling times or an Rt estimate. The prior rebound from 383 to 487 means the evidence supports a noisy high-transmission regime rather than a confident peak-passed conclusion.

## 1. Reported numbers

The [numbers CSV](/work/forecasts/all/numbers/2026-10-13_full_v2.csv) contains 16 rows. For each path and metric, the generator first draws a dynamic mode, a shared national shock and metric-specific rate noise. It draws a non-negative overdispersed integer count for each future interval. The +1 interval is the 8-day bridge from 2026-10-10 to 2026-10-18; later intervals are seven days. A current-cohort recoverable backlog is generated from the same delay draw used in section 5 and added to the report counts in the corresponding future intervals. Never-reported events are not added.

The four mode weights are cases `(0.44, 0.24, 0.20, 0.12)` and deaths `(0.40, 0.25, 0.21, 0.14)` for continued trend, reacceleration, plateau and peak decline. The named log-rate slopes, shock and noise scales, gamma-Poisson shape 16, late-report beta priors and backlog rule are all in `PARAMS` in the generator. Modest response improvement is represented by the plateau/decline branches and lower continued-trend slope; no separate pharmaceutical effect is imposed because the repository's high-level summaries characterize the pharmaceutical evidence as too early to quantify over this four-week window. Scale-up, community engagement and access disruption are represented as uncertainty and regime branches rather than treated as certain effects.

Representative medians with central 90% intervals are:

| Metric/type | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|
| cases new | 555 (344--849) | 474 (289--736) | 460 (273--740) | 449 (261--747) |
| cases cumulative | 9,533 (9,322--9,827) | 10,020 (9,722--10,407) | 10,497 (10,121--10,968) | 10,960 (10,514--11,528) |
| deaths new | 267 (164--410) | 229 (138--359) | 225 (132--365) | 218 (125--366) |
| deaths cumulative | 4,603 (4,500--4,746) | 4,839 (4,692--5,028) | 5,072 (4,887--5,305) | 5,299 (5,078--5,574) |

Each path is constructed as `cumulative[k] = anchor + sum(new[0:k+1])`; quantiles are calculated only after that pathwise sum. Thus +1 cumulative quantiles equal anchor plus +1 new quantiles, while later marginal quantiles are not added. Cumulative intervals widen across horizons because count and dynamic uncertainty accumulate; new-count medians decline modestly after the longer +1 bridge, but their intervals remain broad because rebound and backlog scenarios remain possible. The forecast is for reported counts, not total infections or clinical severity.

## 2. Turning points

The [turning-points CSV](/work/forecasts/all/turning_points/2026-10-13_full_v2.csv) has 40 rows and uses the exact new-count paths from Numbers. It never classifies cumulative counts. For each path, future new counts are normalized to a seven-day rate. At horizon +k, `plateau` is an endpoint log-rate within ±0.08 of the current metric baseline; a higher endpoint is `reacceleration`; a lower endpoint after a previous above-band path maximum is `peak_decline`; any other lower endpoint is `continued_trend`. Therefore an up-then-down path is peak decline, while endpoint labels are allowed to be non-monotone across horizons.

The resulting regime probabilities are:

| Metric/horizon | continued trend | reacceleration | plateau | peak decline | any substantial change |
|---|---:|---:|---:|---:|---:|
| cases +1 | .31 | .46 | .23 | .00 | .69 |
| cases +2 | .19 | .43 | .21 | .16 | .81 |
| cases +3 | .13 | .40 | .21 | .27 | .87 |
| cases +4 | .09 | .37 | .20 | .34 | .91 |
| deaths +1 | .32 | .46 | .22 | .00 | .68 |
| deaths +2 | .19 | .44 | .21 | .16 | .81 |
| deaths +3 | .12 | .42 | .20 | .26 | .88 |
| deaths +4 | .08 | .39 | .19 | .34 | .92 |

These are path proportions, not classifications of the median path. The code enforces `continued_trend + any_substantial_change = 1` and `any_substantial_change = plateau + peak_decline + reacceleration`, subject only to two-decimal display rounding.

## 3. Cross-border spillover

The [spillover CSV](/work/forecasts/all/spread/2026-10-13_full_v2.csv) defines `imported_case` as at least one new officially confirmed BDBV case of any origin in the neighbour after the cutoff and by the horizon, including countries with prior cases. `local_transmission` means at least one confirmed case acquired within the neighbour in the same window.

The model uses the same simulated DRC case path as Numbers. Country-specific +4 imported-event priors are: Angola .012, Burundi .070, Central African Republic .030, Republic of the Congo .020, Rwanda .080, South Sudan .105, Tanzania .060, Uganda .130 and Zambia .016. Named border weights are 1.10 for Uganda, 1.00 South Sudan, .95 Rwanda, .90 Burundi, .80 Tanzania, .55 Central African Republic, .45 Angola, .35 Zambia and .30 Republic of the Congo. These weights are qualitative judgements based on the eastern DRC trajectory, the repository's Uganda precedent, the partial mapped border-corridor data and high-level context. Current neighbour-specific surveillance completeness, readiness and exact corridor-specific transmission were not available in a comparable form and could not be assessed directly.

At +4, `ANY_NEIGHBOUR` is **.414** for imported case and **.141** for local transmission; across +1 to +4 the union probabilities are imported **.126, .237, .332, .414** and local **.013, .045, .088, .141**. The union is evaluated pathwise under conditional independence across neighbours given the shared DRC trajectory. This retains common dependence through the source path and guarantees the requested bounds: each union probability is at least the largest country probability and no larger than the sum of country probabilities. Local transmission is generated only conditional on an importation and is therefore no greater than imported case risk for every neighbour and horizon.

## 4. Present-state underreporting

The [underreporting CSV](/work/forecasts/all/underreporting/2026-10-13_full_v2.csv) concerns true events up to the anchor that are never confirmed. Reports still pending are excluded and belong to section 5. One metric-specific reporting-rate draw is used per path: Beta(7,14) for cases and Beta(6,16) for deaths. These broad priors are based on the repository's access, community-visibility and surveillance-gap signals, the unresolved contact-follow-up denominators, the observed-vs-expected burden discrepancy described in the high-level web research, and the ECDC modelling context. Death reporting is given a lower median because deaths outside visible care pathways are harder to reconcile in this surveillance frame; this is a reporting assumption, not a clinical mortality estimate.

| Metric | reporting-rate median (lo90--hi90) | underreporting-rate median (lo90--hi90) | factor median (lo90--hi90) |
|---|---:|---:|---:|
| cases | .328 (.179--.507) | .672 (.493--.821) | 3.05 (1.97--5.60) |
| deaths | .265 (.133--.436) | .735 (.564--.867) | 3.77 (2.30--7.52) |

The three quantities are calculated from the same reporting-rate draws: `underreporting_rate = 1 - reporting_rate` and `underreporting_factor = 1/reporting_rate`, with transformed interval sides. Numbers use reported counts, so ascertainment is stable over the four-week forecast except for the explicitly simulated recoverable delay; it is not multiplied by the underreporting factor. The different case/death reporting priors are reflected only in the present-state reporting interpretation and in separate metric-specific future report paths, while the reported baseline death-to-case ratio remains 221.433/459.775 = .482.

Signals that could not be directly assessed include a current onset-to-report line list, complete community-death denominator, complete suspected-case testing outcomes, and contemporaneous contact-follow-up coverage with a consistent denominator.

## 5. Recent-week late reporting

The [late-reporting CSV](/work/forecasts/all/future_underreporting/2026-10-13_full_v2.csv) models only the recoverable delay among cases by symptom onset and deaths by date of death in the seven days ending 2026-10-11. Never-reported events remain in section 4. The sampled current-cohort unreported fractions have medians .201 for cases and .224 for deaths. Their Dirichlet-like delay shares are allocated to +1, +2, +3, +4 and after +4, and exactly the same path-level share is used as the backlog component in Numbers.

| Metric | unreported now | late +1 | late +2 | late +3 | late +4 | still after +4 |
|---|---:|---:|---:|---:|---:|---:|
| cases | .201 | .078 | .046 | .027 | .012 | .005 |
| deaths | .224 | .077 | .049 | .035 | .018 | .008 |

The medians do not sum exactly because they are marginal quantiles of the same scenarios; on every simulated path, however, `unreported_this_week = late_+1 + late_+2 + late_+3 + late_+4 + still_+4`, and `still_+k = unreported_this_week - sum(late_+j, j≤k)`. Still-unreported is non-increasing in k at every path and quantile. At the median reporting rates, the implied share of each cohort's true events reported by +k is `reporting_rate × (1 - still_unreported_+k)`: for +4 this is about .328×.995 = .326 for cases and .265×.992 = .263 for deaths; for +1 it is about .291 and .229. These are plausible as recoverable-report shares while leaving the never-confirmed component separate.

The right-truncation magnitude and metric-specific delay shape could not be fitted directly because the repository has no current onset/death-date and report-date line list. The model therefore uses the six observed current-week days, the missing Sunday, and broad structural delay priors; a recent report dip is not interpreted as a transmission peak without this backfill uncertainty.

## Cross-deliverable reconciliation

1. **Numbers ↔ turning points.** Turning-point probabilities are sums of regime labels over the exact Numbers new-count paths, not labels assigned to marginal medians or cumulative paths.
2. **Numbers ↔ underreporting.** Numbers forecast reported confirmed cases and deaths. The underreporting distributions do not inflate them; stable ascertainment is assumed over the window, with only recoverable backlog arrivals changing report timing. The baseline reported death-to-case relation is preserved at .482, with separate metric noise.
3. **Late reporting ↔ underreporting.** The partitions are disjoint: section 4 is never-confirmed, section 5 is delayed-but-eventually-confirmed. The implied reported-by-+k transform above uses the reporting-rate distribution from section 4 and the still-unreported distribution from section 5.
4. **Late reporting ↔ Numbers.** The same path-level delay share adds current-cohort arrivals to future report-count intervals. Median total recoverable backlog implied by `baseline × unreported fraction` is about 92 cases (459.775×.201) and 50 deaths (221.433×.224), spread across future weeks rather than treated as a one-time case surge.
5. **Spillover ↔ the rest.** Spillover hazards use the same DRC new-case paths and a border-weighted exposure term. Uganda is highest because of the repository-documented importation precedent and mapped eastern corridor; South Sudan, Rwanda, Burundi and Tanzania retain material eastern risk; the other neighbours have lower priors because the available active-source and corridor evidence is less proximate. The local-transmission event is conditional on importation, so local risk stays below imported risk.

## Comparison with the mounted prior

The mounted prior was [2026-10-06_all-forecast-full.md](/work/reasoning/2026-10-06_all-forecast-full.md), with its CSVs under [prior_forecasts](/work/prior_forecasts/). Its anchor was 8,442 cases and 4,080 deaths on 2026-10-02. The new series adds 536 cases and 256 deaths through 2026-10-10. The prior +1 medians were 624 cases and 314 deaths for its 9-day bridge; the present +1 medians are 555 and 267 for an 8-day bridge, reflecting the shorter bridge and lower blended current rate after the updated observations. The prior present-state reporting medians (.328 cases, .266 deaths) are essentially retained (.328, .265), while the late-report nowcast falls from the prior .329/.408 current unreported medians to .201/.224 because the newer report-date series has caught up. Prior +4 `ANY_NEIGHBOUR` risks were .398 imported and .110 local; the new .414 and .141 are modestly higher because the source anchor and active trajectory moved forward while the border set and method stayed the same.

## Self-check and summary

The final validator passed: Numbers 16 rows, turning points 40, spillover 80, underreporting 6, late reporting 18; exact headers; shared frame; interval ordering; cumulative properties; turning-point identities; spillover monotonicity, local ≤ imported and ANY bounds; underreporting transforms; and late-report monotonicity. The five files are mutually coherent because they share the anchor, horizons and joint simulated source paths, and every CSV value is produced by the cited generator.

In summary, the DRC reported series is forecast to keep adding substantial confirmed counts, with a median of 555 cases and 267 deaths by 2026-10-18 and cumulative medians of 10,960 cases and 5,299 deaths by 2026-11-08. The model gives rebound or plateau/decline outcomes more combined probability than an unchanged declining endpoint, but the recent oscillation and right truncation keep uncertainty broad. Present-state never-confirmed shares have medians of 67.2% for cases and 73.5% for deaths, while the recent recoverable delay is lower than in the prior run. Uganda is the highest-risk neighbour in the border model, and the probability that any neighbour reports an imported case by +4 is .414 versus .141 for local transmission. These five outputs use one shared frame and path set and are mutually coherent.
