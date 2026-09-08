# Bundibugyo Ebola forecast — 2026-09-08

## Scope and shared frame

This is a non-actionable, population-level forecast of reported confirmed cases and deaths, dynamic turning points, cross-border spillover, present-state reporting completeness, and recoverable reporting delay. It contains no operational biological, clinical, laboratory, or response instructions.

The run context fixes `forecast_date` at 2026-09-08 and the shared issue time at 2026-09-08T00:39:10Z. The repository contained no `data/` directory, so current-outbreak surveillance inputs were treated as unavailable. The mounted 2026-09-01 reasoning file was used as prior context and calibration only; its outputs were not copied. In accordance with the runtime contract, internet material was used for high-level public-health context and not to reconstruct omitted current-outbreak data.

The affected-country set is Democratic Republic of the Congo (DRC) and Uganda, as specified in the task. Uganda is retained because the task explicitly includes a contained-but-not-closed chain; its near-zero central incidence path still has a non-zero uncertainty tail. The spillover set is the nine specified land-border neighbours excluding affected countries: Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya. Medically evacuated cases outside the affected set are excluded from country incidence.

The common reliable anchor carried forward from the prior frozen context is:

| Country | Anchor date | Confirmed cases | Confirmed deaths |
|---|---:|---:|---:|
| Democratic Republic of the Congo | 2026-08-23 | 5,584 | 2,680 |
| Uganda | 2026-08-23 | 20 | 2 |

The reporting week is Sunday-ending. Since the forecast date is Tuesday, the next four weekly endpoints are 2026-09-13, 2026-09-20, 2026-09-27, and 2026-10-04, at 21, 28, 35, and 42 days from the anchor. The late-reporting cohort is the most recent completed week ending 2026-09-06.

## Safe public-health evidence

The main evidence sources were:

* [WHO Disease Outbreak News 2026-DON616](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON616), published 28 August and describing continued DRC transmission, expansion across health zones and provinces, a large increase partly attributable to surveillance/data reconciliation, and a sustained rise attributable to ongoing transmission and outbreak expansion. It also reports incomplete recent contact follow-up and rates DRC risk as very high and land-border-country risk as high, with Uganda, the Central African Republic, and South Sudan highlighted because of proximity and mobility/connectivity.
* [WHO rapid risk assessment v4](https://www.who.int/publications/m/item/who-rapid-risk-assessment-ebola-disease-caused-by-bundibugyo-virus--democratic-republic-of-the-congo-v4), dated 20 August, characterizing the outbreak as severe and difficult to control, with unidentified transmission chains, surveillance and access constraints, and high risk for neighbouring countries. It records international exportation without sustained transmission outside DRC at that assessment point.
* [WHO Uganda update](https://www.afro.who.int/countries/uganda/news/uganda-begins-countdown-end-ebola-outbreak), dated 16 July, documenting Uganda's compact linked chain and entry into the 42-day countdown after the last confirmed patient was discharged. WHO's later DON616 notes completion of enhanced monitoring in Uganda on 27 August. This supports a zero-centered Uganda path with a small importation/rebound tail while the task's affected-country rule keeps Uganda in scope.
* [WHO Regional Office for Africa outbreak page](https://www.afro.who.int/health-topics/ebola-disease/outbreak-drc-26), accessed for the current high-level status, which describes ongoing DRC transmission, a complex humanitarian/security and mobility context, and no licensed countermeasure specifically targeting Bundibugyo virus disease. No pharmaceutical-driven decline is assumed in the forecast window.

These sources are used only for population-level epidemiology, surveillance completeness, mobility/connectivity, risk assessment, and response-status context.

## Methods and estimates

### Numbers

The DRC central path continues the recent high reported weekly incidence with modest acceleration across the four-week window: case medians are 575, 590, 610, and 625 per week. Death medians lag cases at 300, 315, 325, and 335 per week. The central death-to-case relationship is therefore around one-half, with uncertainty widened for lag, outcome timing, heterogeneous hotspots, and reporting/data reconciliation. Weekly bands widen with horizon and are asymmetric to allow renewed expansion and backlog effects.

Uganda has a zero median for weekly new cases and deaths throughout, but upper bounds remain non-zero and widen with horizon. This represents a contained chain with residual uncertainty, not a claim that future reporting must be zero.

For each country and metric, cumulative quantiles are the anchor plus the running sum of the corresponding weekly-increment quantiles. Thus every cumulative lower bound remains at or above its anchor, and cumulative paths are non-decreasing.

### Turning points

The four regimes are endpoint classifications: the net change at the end of each horizon relative to now, not whether a temporary extreme was touched. DRC retains material reacceleration probability because transmission is still expanding, while plateau and peak-decline probability grows with horizon because control, heterogeneity, and reporting artifacts can produce a real or apparent turn. Uganda assigns more mass to continued contained dynamics and plateau, with a modest reacceleration tail from cross-border importation risk.

For every country, metric, and horizon, `any_substantial_change` is exactly the sum of plateau, peak-decline, and reacceleration, and therefore complements continued trend. Death-regime change probabilities are no greater than case-regime change probabilities at the same horizon.

### Spillover

Neighbour probabilities are cumulative over the four-week window. They combine the proximity of the active DRC footprint, the realized DRC-to-Uganda precedent, broad movement corridors, and the WHO risk assessment. South Sudan, Kenya, Rwanda, the Central African Republic, Tanzania, and Burundi receive higher structural priors than more distant neighbours; control/preparedness is represented through lower local-transmission probabilities and wide uncertainty. These are structural, population-level priors rather than country-specific surveillance observations.

`local_transmission` is below `imported_case` for every country and horizon. `ANY_NEIGHBOUR` is calculated independently for each event and horizon as `1 - product(1 - p_i)`, producing cumulative values of 0.670, 0.877, 0.962, and 0.990 for imported case, and 0.322, 0.544, 0.722, and 0.846 for local transmission.

### Present-state underreporting

Each country/metric uses one reporting-rate distribution. DRC case reporting is assigned the lowest completeness because the available high-level evidence indicates large expansion, incomplete follow-up, access constraints, and backlog/reconciliation effects. Death reporting is somewhat more complete than case reporting but remains uncertain. Uganda is assigned higher completeness because its chain was compact and intensively monitored, while keeping the reporting rate below certainty and below 1.0 at the upper 90th percentile.

Underreporting rate is the exact complement of the same reporting-rate quantiles. Underreporting factor is the reciprocal of those quantiles, with quantile order reversed as required by the decreasing reciprocal transform. The three quantities are therefore coherent rather than independently guessed.

### Recent-week backfill

The late-reporting file describes recoverable right-truncation for the cohort ending 2026-09-06, not permanent undercount. DRC has a larger and slower residual backlog than Uganda, and cases have a larger delay component than deaths. For every quantile track, the +1 through +4 incremental late-report fractions are subtracted from the initial `unreported_this_week` fraction to produce `still_unreported_fraction`; the residual at +4 is exactly the initial fraction minus the four increments. Residuals are non-increasing by horizon and all fractions stay in [0,1].

## Consistency checks

The generated files are:

* `forecasts/all/numbers/2026-09-08_full.csv`
* `forecasts/all/turning_points/2026-09-08_full.csv`
* `forecasts/all/spread/2026-09-08_full.csv`
* `forecasts/all/underreporting/2026-09-08_full.csv`
* `forecasts/all/future_underreporting/2026-09-08_full.csv`

Validation passed for:

* Row counts: 32 numbers, 80 turning points, 80 spillover rows, 12 present-state underreporting rows, and 36 late-reporting rows.
* Identical forecast date, anchor date, horizon dates, and days-from-anchor wherever those fields are present; all horizon dates are Sunday endpoints.
* Quantile ordering (`lo90 <= lo50 <= median <= hi50 <= hi90`) and non-negative integer counts.
* Cumulative counts remaining at or above the anchor and non-decreasing over horizons.
* Turning-point complement and regime-sum identities, with death change probability bounded by the case change probability.
* Cumulative spillover monotonicity, local transmission below importation, and the ANY-neighbour product aggregation bounds.
* Exact shared-quantile transformations for present-state reporting completeness and factor.
* Quantile-wise late-reporting identities, bounded fractions, and non-increasing residuals.
