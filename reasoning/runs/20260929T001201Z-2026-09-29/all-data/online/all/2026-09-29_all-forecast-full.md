# 2026 Bundibugyo outbreak: complete DRC forecast set

Issue time: **2026-09-29T08:48:40Z**  
Forecast date: **2026-09-29**  
Country forecast: **DRC only**  
Task: **all five deliverables**

This is a non-actionable, population-level forecast of reported confirmed surveillance counts, regime probabilities, cross-border event probabilities, reporting completeness, and reporting delays. No operational biological or clinical protocol information is used.

## Deliverables and reproducibility

- [Numbers](/work/forecasts/all/numbers/2026-09-29_full.csv)
- [Turning points](/work/forecasts/all/turning_points/2026-09-29_full.csv)
- [Spillover](/work/forecasts/all/spread/2026-09-29_full.csv)
- [Present-state underreporting](/work/forecasts/all/underreporting/2026-09-29_full.csv)
- [Recent-week late reporting](/work/forecasts/all/future_underreporting/2026-09-29_full.csv)

The generation contract is [reasoning/code/generate_all_forecasts.py](/work/reasoning/code/generate_all_forecasts.py), run with Python's standard library and seed `20260929`, using 24,000 simulated paths. The structural and coherence checks are [reasoning/code/validate_all_forecasts.py](/work/reasoning/code/validate_all_forecasts.py). The generator reads the repository series, constructs one shared frame, simulates count and delay paths, derives all quantiles and turning points from those paths, and writes the five CSVs. Forecast values were not typed into the script.

## Evidence and source discipline

Current-outbreak counts were taken only from repository files:

- DRC cumulative confirmed cases and deaths: [data/processed/DRC_numerical_data_daily.csv](/work/data/processed/DRC_numerical_data_daily.csv). The accompanying [metadata](/work/data/processed/DRC_numerical_data_daily_metadata.json) identifies the latest source as INSP SitRep 135, dated 2026-09-26, with the [INSP page](https://insp.cd/sitrep-n135-mve-bdbv-26-09-2026/) and [PDF](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_135_26_09_2026.pdf). Web sources were not used to replace or supplement the DRC numerical series.
- Uganda's May--July outbreak precedent is from [data/processed/uganda/numerical_data_uganda_cases.csv](/work/data/processed/uganda/numerical_data_uganda_cases.csv) and [data/processed/uganda/numerical_data_uganda_numerical_values.csv](/work/data/processed/uganda/numerical_data_uganda_numerical_values.csv): 20 confirmed cases and 2 deaths in the repository snapshot. Uganda is not a forecast country here.
- The latest repository qualitative material was read once and reused across the five outputs: [context summaries](/work/data/context-summaries/context_summary.json) (run 2026-09-26), [spread summaries](/work/data/spread-summaries/spread_summary.json) (run 2026-09-28), [NPI summaries](/work/data/npi-summaries/npi_summary.json) (run 2026-09-28), [pharmaceutical summaries](/work/data/pharma-summaries/pharma_summary.json) (run 2026-09-28), and the [web-research summaries](/work/data/web_research/) (latest files dated 2026-09-29). Safe high-level signals include mixed local downtrends, geographically heterogeneous active transmission, weak community-engagement/reporting coverage in parts of Ituri, weak ambulance-movement visibility, access and logistics constraints, and some improving response capacity.
- Mobility was read from [README_bdbv2026_mobility_data.md](/work/data/processed/README_bdbv2026_mobility_data.md), the cross-border README, and processed files under [data/raw/bdbv2026_mobility_data](/work/data/raw/bdbv2026_mobility_data). The extract is a static, partial snapshot of seven DRC--Uganda points of entry totaling 30,500 mean weekly passengers; it is used only as a relative corridor-exposure signal, not as a current forcing series. Its public provenance is the [Imperial College London MRC GIDA report](https://www.imperial.ac.uk/mrc-global-infectious-disease-analysis/research-themes/preparedness-and-response-to-emerging-threats/report-ebola-18-05-2026/), dated 2026-05-18.

Bounded external context used only for population-health forecasting methods and high-level epidemiology:

- ECDC, [Overview of available modelling evidence](https://www.ecdc.europa.eu/sites/default/files/documents/modelling-evidence-bundibugyo-virus.pdf), 2026-06-17: compatible outbreak trajectories remain highly uncertain and independent models imply a large reported-versus-true burden gap. This supports broad underreporting uncertainty; no web count is copied into the CSVs.
- WHO, [Disease Outbreak News DON612](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON612), 2026-07-03: high-level documentation of DRC-to-Uganda linkage and the warning that newly reported confirmed counts may include backlog. This supports the spillover precedent and the interpretation of report-date increments.
- CDC, [Nowcasting overview](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html), accessed 2026-09-29, and [MMWR nowcasting report](https://www.cdc.gov/mmwr/volumes/75/wr/mm7533a1.htm), 2026-08-27: recent surveillance can be right-truncated; event-date/report-date histories are needed to fit a reporting-delay distribution. The DRC repository does not contain a current line list with both dates, so late reporting is structural rather than a fitted line-list nowcast.

No operational biological or clinical details were searched for, used, or stored. The pharmaceutical/effectiveness material supports no quantified in-window causal effect that can be safely and defensibly translated into a DRC national count multiplier. The model therefore allows decline, plateau, rebound, and peak-then-decline reporting trajectories without imposing a pharmaceutical step change. Other response effects are represented as uncertainty over those trajectories: repository material supports some local improvements, but also records uneven coverage, access interruptions, and continuing newly affected areas, so no single national intervention effect is assumed.

## Shared frame

The latest nonmissing DRC row on or before the cutoff is 2026-09-26. Both metrics are available on that date, so:

| Field | Value |
|---|---:|
| `forecast_date` | 2026-09-29 |
| `anchor_date` | 2026-09-26 |
| confirmed cases anchor | 8,067 |
| confirmed deaths anchor | 3,901 |
| `current_week_ending` | 2026-09-27 |
| reports observed in current cohort | 6 days, 2026-09-21--2026-09-26 |
| current partial-week reported increments | 334 cases, 169 deaths |
| latest complete week ending | 2026-09-20 |
| latest complete-week increments | 475 cases, 222 deaths |

The first four Sundays strictly after the forecast date are 2026-10-04, 2026-10-11, 2026-10-18, and 2026-10-25. Their `days_from_anchor` values are 8, 15, 22, and 29. These dates, the anchor date, and the days-from-anchor values are shared across the numbers, turning-point, and spread files. The late-reporting file uses the same four week endings and the current week ending 2026-09-27. The land-border neighbour set is exactly **Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia**.

## 1. Reported numbers

### Observed dynamics and method

The DRC report-date series gives these complete Sunday-ending increments immediately before the current partial week:

| Week ending | New confirmed cases | New confirmed deaths |
|---|---:|---:|
| 2026-08-30 | 516 | 270 |
| 2026-09-06 | 586 | 276 |
| 2026-09-13 | 572 | 284 |
| 2026-09-20 | 475 | 222 |
| 2026-09-21--09-26 partial | 334 | 169 |

The latest complete-week report-rate ratios are `475/572 = 0.83` for cases and `222/284 = 0.78` for deaths. If treated only as descriptive report-rate ratios, these imply approximate halving times of `7*ln(2)/abs(ln(0.83)) = 3.7` and `7*ln(2)/abs(ln(0.78)) = 2.8` days. These are not biological doubling or halving times and are not treated as a fitted (R_t): they are contaminated by report delays, geographic mixing, and changing ascertainment. The anchor crude reported death-to-case ratio is `3901/8067 = 0.484`; complete-week death/case ratios are 0.523, 0.471, 0.497, and 0.467, which supports a reported death path near one-half of the reported case path while not identifying a clinical CFR.

The simulation has named parameters in the generator:

1. **Current reported baseline.** Ordinary future weekly report means are `[430, 420, 410, 405]` for cases and `[195, 190, 185, 180]` for deaths.
2. **Dynamic mixture.** Four path profiles have weights 0.43 continued decline, 0.25 plateau, 0.17 rebound, and 0.15 peak-then-decline. Their relative weekly multipliers are, respectively, `[1.00,0.96,0.92,0.89]`, `[1.02,1.02,1.02,1.02]`, `[0.96,1.04,1.12,1.20]`, and `[1.10,1.18,1.05,0.90]`.
3. **Right-truncated backfill.** Each path draws a recoverable missing fraction (u) from a beta distribution: cases Beta(6,12), deaths Beta(7,10). A Dirichlet-like split allocates that fraction over the next four weeks plus a residual after +4. The inferred recoverable cohort size is `round(current_partial/(1-u))`; the allocated backfill in each horizon is added to the ordinary report draw. This is the same delay mechanism emitted by the late-reporting file.
4. **Count uncertainty and dependence.** Ordinary counts are Poisson-like draws with a shared gamma reporting/transmission multiplier (CV 0.16), a dynamic-path multiplier (CV 0.20), and metric-specific gamma multipliers (CV 0.13). The shared multiplier makes cases and deaths co-move while the separate metric multiplier preserves distinct ascertainment. Death ordinary means are about 0.45--0.50 of case ordinary means and the common backfill mechanism keeps the reported death/case relationship near 0.49--0.50 in the central path.

For every simulated path and metric, `cumulative[k] = anchor + sum(new[1..k])`. Quantiles are taken only after pathwise accumulation. Thus the +1 cumulative quantiles equal anchor plus the +1 new quantiles, while later cumulative quantiles are not formed by adding separately rounded quantiles.

The median reported paths in the numbers CSV are:

- cases, new: **496, 465, 424, 392**; cumulative: **8,563, 9,027, 9,453, 9,847**;
- deaths, new: **240, 224, 201, 182**; cumulative: **4,141, 4,365, 4,567, 4,750**.

The central count path declines after the right-truncated current week, while the +1 bridging interval still contains recoverable backfill. New-count 90% widths are about 444 to 409 cases and 217 to 189 deaths because the ordinary baseline declines slightly across horizons; cumulative 90% widths grow from 444 to 1,638 cases and from 217 to 761 deaths because independent future increments accumulate pathwise. The wide tails reflect data quality and reporting uncertainty, not an assertion that the true incidence equals the reported count.

## 2. Turning points

Turning points are calculated from the same `new` path arrays used for the numbers file. For each path, each horizon's interval count is converted to a seven-day equivalent (`new * 7 / interval_days`) and compared with the latest complete-week reported rate (475 cases or 222 deaths). The endpoint classification is:

- `reacceleration`: endpoint at least 10% above the current reference;
- `plateau`: endpoint within ±10% of the current reference;
- `continued_trend`: endpoint below 90% of the reference without a prior path peak;
- `peak_decline`: endpoint below 90% after that path had exceeded 110% of the reference.

This is an endpoint rule; a path that rises and then ends near or below the current reference is classified as plateau or peak-decline, not by its maximum alone. The output is point-in-time and need not be monotone in horizon. At every horizon, the script counts regime labels across all paths, rounds the four regime masses to hundredths by largest remainder, and writes `any_substantial_change = plateau + peak_decline + reacceleration` and `continued_trend = 1 - any_substantial_change`.

The resulting probabilities are:

| Metric | Horizon | continued trend | reacceleration | plateau | peak decline | any substantial change |
|---|---|---:|---:|---:|---:|---:|
| cases | +1 | 0.47 | 0.24 | 0.29 | 0.00 | 0.53 |
| cases | +2 | 0.38 | 0.33 | 0.29 | 0.00 | 0.62 |
| cases | +3 | 0.50 | 0.23 | 0.26 | 0.01 | 0.50 |
| cases | +4 | 0.55 | 0.17 | 0.22 | 0.06 | 0.45 |
| deaths | +1 | 0.43 | 0.28 | 0.29 | 0.00 | 0.57 |
| deaths | +2 | 0.34 | 0.38 | 0.28 | 0.00 | 0.66 |
| deaths | +3 | 0.45 | 0.25 | 0.26 | 0.04 | 0.55 |
| deaths | +4 | 0.51 | 0.16 | 0.22 | 0.11 | 0.49 |

The death regimes are computed from the death paths, never from cumulative cases or cumulative deaths. The material early substantial-change mass is consistent with the partial-week dip being partly a reporting artifact; the later peak-decline mass appears when some paths first rebound and then fall.

## 3. Cross-border spillover

The spillover event is cumulative from after the cutoff through each horizon. `imported_case` means at least one new officially confirmed BDBV case of any origin in the neighbour after the cutoff; this definition also applies to Uganda, which had cases before the cutoff. `local_transmission` is a downstream event and is constrained below importation.

The +4 imported-case priors encoded in the script are: Angola 0.010, Burundi 0.070, Central African Republic 0.030, Republic of the Congo 0.020, Rwanda 0.080, South Sudan 0.105, Tanzania 0.060, Uganda 0.120, and Zambia 0.015. Local-transmission fractions conditional on importation are 0.15, 0.22, 0.18, 0.18, 0.22, 0.25, 0.20, 0.30, and 0.20 in that same order. These are explicit structural judgments, not current case counts: they reflect the DRC trajectory, proximity of active DRC areas to Uganda and South Sudan, the realized DRC-to-Uganda precedent, eastern movement corridors, the static mobility extract, and differences in preparedness/access signals. Current neighbour-specific surveillance and readiness were not available in a comparable, time-aligned form and could not be assessed directly.

For each neighbour, the +4 prior is converted into a weekly discrete hazard. Hazard shares across horizons are proportional to the median DRC case trajectory from the numbers simulation, so the spillover curve uses the same hotspot and trajectory read. The working dependence assumption for `ANY_NEIGHBOUR` is conditional independence of neighbour event indicators given the shared DRC risk state; it is a transparent approximation for separate national reporting systems and likely understates some common-shock dependence. Under this assumption, `ANY = 1 - product(1-p_i)`.

The aggregate results are:

| Horizon | Any neighbour imported case | Any neighbour local transmission |
|---|---:|---:|
| +1 | 0.126 | 0.031 |
| +2 | 0.243 | 0.063 |
| +3 | 0.337 | 0.091 |
| +4 | 0.413 | 0.115 |

At +4, imported `ANY_NEIGHBOUR` satisfies `0.120 <= 0.413 <= 0.510` (largest individual probability and sum of individual probabilities); local transmission satisfies `0.036 <= 0.115 <= 0.121`. All neighbour-level probabilities are cumulative and local transmission is no greater than importation. Uganda receives the highest single-country prior because the repository documents 20 May--July cases and the eastern DRC corridor precedent; South Sudan is next because the repository spread summary records active Dungu near that border. Rwanda, Burundi, and Tanzania retain material eastern-corridor risk, while the western and south-western neighbours are lower because active DRC transmission is less proximate in the available summaries.

## 4. Present-state underreporting

The latent quantity is a reporting-rate distribution for cases by symptom onset and deaths by date of death that will ever become confirmed reports. Reports still pending are not placed here; they are represented by the late-reporting artifact. Reporting-rate draws are Beta(6,14) for cases and Beta(6,16) for deaths, chosen as broad distributions around the repository/web triangulation rather than as a fitted line-list estimate.

The resulting central values are:

- cases: reporting rate **0.294**, underreporting rate **0.706**, factor **3.40**;
- deaths: reporting rate **0.266**, underreporting rate **0.734**, factor **3.75**.

The 90% reporting-rate intervals are 0.147--0.478 for cases and 0.133--0.436 for deaths; factor intervals are 2.09--6.78 and 2.30--7.49. These are coherent transforms of the same path distribution: `underreporting_rate = 1 - reporting_rate` and `underreporting_factor = 1/reporting_rate`, with interval bounds reversing under monotone decreasing transforms.

Evidence triangulation supports a low and uncertain ascertainment state: ECDC's 2026-06-17 modelling review reports compatible models with substantial reported-versus-true burden multipliers; repository context and acceptance summaries record delayed outbreak recognition, community deaths, weak community-engagement reporting, incomplete contact-list denominators, care-seeking/access barriers, and recent weak visibility of ambulance movements; the observed crude CFR is high but mixes reporting, timing, and geographic composition. The web/repository evidence does not provide a current denominator for community deaths, a complete suspected-case testing history, a line-list estimate of never-reported confirmed cases, or a stable contact-follow-up denominator, so those components could not be separately quantified. The death reporting rate is set below the case rate to reflect poorer visibility of deaths outside the reporting system, while the count forecast itself remains a forecast of reported counts rather than an estimate of true incidence.

## 5. Recent-week late reporting

The cohort is the seven days ending **2026-09-27**. The repository has report-date data through 2026-09-26, so the current week is right-truncated by at least one day. Because no current DRC line list contains both onset/death dates and report dates, the generator uses structural beta/Dirichlet delay scenarios rather than claiming a fitted delay distribution.

Median output fractions are:

| Metric | unreported at current week end | late +1 | late +2 | late +3 | late +4 | still unreported after +4 |
|---|---:|---:|---:|---:|---:|---:|
| cases | 0.327 | 0.134 | 0.090 | 0.051 | 0.022 | 0.009 |
| deaths | 0.410 | 0.151 | 0.113 | 0.069 | 0.036 | 0.016 |

For every simulated path, the construction is exact:

`unreported_this_week = late_report_+1 + late_report_+2 + late_report_+3 + late_report_+4 + still_unreported_+4`,

and `still_unreported_+k = unreported_this_week - sum(late_report_+j, j <= k)`. The displayed medians need not add exactly because quantiles of component distributions are not additive; for example, the case median components sum to 0.306 versus the separately displayed 0.327, and the death components sum to 0.385 versus 0.410. The scenario-level identities, not the rounded marginal quantiles, are the reconciliation target. Still-unreported medians decline from 0.187 to 0.009 for cases and 0.251 to 0.016 for deaths.

Assuming the recent cohort has the present-state reporting rates, the implied share of all true cohort events reported by +k is `reporting_rate * (1 - still_unreported_+k)`. Using the reporting medians, cases are approximately 0.239, 0.267, 0.284, and 0.291 by +1 through +4; deaths are approximately 0.199, 0.231, 0.251, and 0.262. The low +4 values are plausible under the explicit separation of permanent underreporting from recoverable delay: most of the remaining true cohort is never confirmed, not merely late.

The metric difference is intentional. Death reporting is given a higher current unreported fraction and heavier delay tail because deaths have more community-ascertainment and date-resolution uncertainty in the repository context. Signals that could not be assessed are the actual onset/death-to-report delay distribution, the size of the final cohort by onset/date of death, and whether the missing 2026-09-27 report would be a routine day or a backlog update.

## Cross-deliverable reconciliation

1. **Numbers and turning points:** regimes are sums of path labels from the exact new-count distribution underlying the numbers CSV. No median-only classification is used. The +1 bridging interval includes the same backfill mechanism as the late-reporting file, so the current dip does not automatically become a peak declaration.
2. **Numbers and underreporting:** numbers are reported confirmed counts. The baseline permanent ascertainment rate is held stable over the four-week window; only transient delay/backfill and dynamic report-rate shocks vary. The separate case/death reporting-rate distributions are not used to inflate the count forecast, and the central death increments remain about one-half of case increments, consistent with the recent reported series.
3. **Late reporting and underreporting:** the two partitions are disjoint by construction. Underreporting is the never-confirmed share; late reporting is the delay distribution conditional on eventual confirmation. The implied reported-by-+k fractions above use `reporting_rate * (1-still_unreported)` and therefore do not double-count the residual never-reported share.
4. **Late reporting and numbers:** the count generator estimates the current recoverable cohort from `current_partial/(1-u)` and adds the same path-specific late fractions to the future report increments. The partial 334-case/169-death week is therefore interpreted as a provisional report-date dip, not as a complete incidence week.
5. **Spillover and the rest:** spillover uses the same 2026-09-26 anchor and the median case trajectory from the numbers paths. Active DRC transmission near Uganda and South Sudan, the newly active Dungu border signal, eastern corridors, and the prior Uganda linkage raise those probabilities; broader DRC activity and mobility keep the other neighbours nonzero. Local transmission remains below importation because it is modeled as a downstream conditional event.

## Prior forecast comparison

The mounted prior was [reasoning/2026-09-22_all-forecast-full.md](/work/reasoning/2026-09-22_all-forecast-full.md) with prior DRC/ Uganda mixed scope and an older anchor. Its DRC central reported medians were about 590 cases and 295 deaths for its first forecast interval, rising to 610 and 305 in the next interval. Since then the repository DRC series recorded 334 cases and 169 deaths from 2026-09-21 through 2026-09-26, with the current Sunday still absent. The present run therefore lowers the central DRC count path to 496 cases/240 deaths at +1 and 392/182 at +4, adds an explicit current-week right-truncation/backfill mechanism, removes Uganda from the numbers/turning-point/underreporting deliverables, and replaces the prior neighbour set with the requested nine land-border neighbours. The prior's qualitative warning about right truncation and uncertain ascertainment remains useful; the current anchor and current data-quality signals are what changed the numerical path.

## Self-check and final summary

The validator passes:

- 16 numbers rows, with nonnegative integer intervals, cumulative values at or above the anchor, nondecreasing cumulative paths, and exact +1 cumulative quantile identities;
- 40 turning-point rows, with `continued_trend + any_substantial_change = 1` and `any_substantial_change = plateau + peak_decline + reacceleration` at two-decimal precision;
- 80 spillover rows, cumulative by horizon, local transmission no greater than importation, and aggregate union bounds;
- 6 present-state underreporting rows with coherent transforms;
- 18 late-reporting rows with pathwise partition identities and nonincreasing still-unreported paths;
- exact requested headers and consistent shared frame dates.

In short, the DRC report-date curve has recently slowed, but the latest week is incomplete and the repository records heterogeneous active transmission and uneven surveillance visibility. The central reported path is therefore a modest decline after near-term backfill, with meaningful probabilities of plateau or rebound and broad count intervals. Present-state ascertainment is estimated at about 0.294 for cases and 0.266 for deaths, while recoverable current-week delay is about 0.327 and 0.410 of eventually reportable events at the current week boundary. Cross-border risk is highest for Uganda and South Sudan, followed by the eastern neighbours, with any-neighbour importation reaching 0.413 by +4 under the stated conditional-independence approximation. The five artifacts use one anchor, one trajectory simulation, and explicit disjoint partitions for permanent underreporting versus late reporting, so they are mutually coherent.

