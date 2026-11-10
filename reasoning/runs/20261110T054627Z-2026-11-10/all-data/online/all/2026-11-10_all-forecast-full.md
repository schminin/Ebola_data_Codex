# DRC Bundibugyo forecast set — 2026-11-10

This is a non-actionable, population-level forecast of reported confirmed counts, turning-point probabilities, cross-border spillover, present-state reporting completeness, and recoverable late reporting. The frozen issue time is **2026-11-10T06:09:12Z** and the forecast date is **2026-11-10**. Current DRC case and death figures below come only from the repository series; web material was used only for bounded, high-level public-health context and methods.

## Shared frame

The repository series [DRC_numerical_data_daily.csv](../data/processed/DRC_numerical_data_daily.csv) has its latest complete case/death record on **2026-11-07**. Therefore:

| field | value |
|---|---|
| country | DRC |
| anchor_date | 2026-11-07 |
| anchor confirmed cases | 10,920 |
| anchor confirmed deaths | 5,323 |
| current_week_ending | 2026-11-08 |
| +1 / +2 / +3 / +4 horizon dates | 2026-11-15 / 2026-11-22 / 2026-11-29 / 2026-12-06 |
| days_from_anchor | 8 / 15 / 22 / 29 |

The current-week cohort ends on 2026-11-08 even though the numerical series is through 2026-11-07. Because the repository has no event-level onset/date-of-death to confirmation line list, the recent seven-day observed notification increment from 2026-10-31 to 2026-11-07 is used as the cohort-size proxy for the late-reporting calibration.

## Evidence and source discipline

Repository inputs were loaded once and reused across all five outputs:

- The DRC numerical series above supplies every current case/death count and all anchor arithmetic.
- [Uganda case series](../data/processed/uganda/numerical_data_uganda_cases.csv) and [Uganda numerical values](../data/processed/uganda/numerical_data_uganda_numerical_values.csv) supply the May–July 2026 importation precedent: 20 cumulative confirmed cases, including 15 imported and 5 local cases in the repository record.
- The latest repository qualitative summaries, including [context](../data/context-summaries/context_summary.json), [spread](../data/spread-summaries/spread_summary.json), [NPI](../data/npi-summaries/npi_summary.json), and [pharma](../data/pharma-summaries/pharma_summary.json), were used for high-level signals about provisional reporting, incomplete contact follow-up, community mortality, access/security barriers, geographic spread, and response capacity. The newest summary records extend through 2026-11-08.
- The static mobility description [README_bdbv2026_mobility_data.md](../data/processed/README_bdbv2026_mobility_data.md), the processed Uganda-border passenger extract [cross_border__poe_passengers__static.csv](../data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv), and the Flowminder destination ranking [short_trips_destination_rankings.csv](../data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/raw/short_trips_destination_rankings.csv) are static aggregate mobility covariates, not a current daily flow series. The seven mapped Uganda-facing PoEs sum to 4,357 mean daily passengers and 30,500 mean weekly passengers in the repository extract; this is not treated as an exhaustive border inventory.

Bounded web context, accessed 2026-11-10:

- CDC, *Scenario assessment: 2026 Ebola disease outbreak caused by Bundibugyo virus in the Democratic Republic of Congo*, published 2026-11-02: <https://www.cdc.gov/cfa-qualitative-assessments/php/data-research/eboladrc2026-scenarioassessment.html>. Only its population-level assessment was used: a broad sustained-outbreak scenario was most likely, a continued-transmission scenario remained plausible, and detection/reporting completeness and geographic heterogeneity were important uncertainties.
- WHO, *Ebola disease caused by Bundibugyo virus — Democratic Republic of the Congo, Kenya and Nigeria*, published 2026-11-06: <https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON625>. Only the high-level findings about sustained/geographically active transmission, community reporting challenges, and the continuing need for cross-border readiness were used; no web case/death number was used in the model.
- WHO AFRO, *Uganda ends Ebola outbreak following completion of 42-day countdown*, published 2026-08-27: <https://www.afro.who.int/countries/uganda/news/uganda-ends-ebola-outbreak-following-completion-42-day-countdown>. Only the high-level findings about close social/economic ties, frequent movement, and the value of preparedness and cross-border surveillance were used; Uganda counts were taken from the repository instead.
- WHO, *World Health Organization handbook for outbreak epidemiology*, accessed 2026-11-10: <https://iris.who.int/bitstream/handle/10665/365730/9789240063587-eng.pdf>. Used only for the safe methodological point that recent curves can be distorted by reporting delay and surveillance changes.

No operational biological or clinical protocol detail was searched for, retained, or used.

## Reproducible model contract

The outputs were generated by [generate_all_forecast.py](code/generate_all_forecast.py) with seed `20261110` and 40,000 paths. The validator is [validate_all_forecast.py](code/validate_all_forecast.py). All judgement parameters are explicit in the generator:

1. The observed reported weekly increments are cases **10,467 − 9,964 = 503** and deaths **5,103 − 4,841 = 262** for 2026-10-24→2026-10-31, followed by cases **10,920 − 10,467 = 453** and deaths **5,323 − 5,103 = 220** for 2026-10-31→2026-11-07. Week-on-week ratios are therefore **453/503 = 0.9006** for cases and **220/262 = 0.8397** for deaths. These are reported-series dynamics, not estimates of true incidence.
2. A shared latent state has weights **0.36 stable, 0.20 decline, 0.26 growth, 0.18 reacceleration**, with weekly log-drift shifts **0, −0.035, +0.035, +0.085**. Metric-specific rate noise is 0.050 for cases and 0.070 for deaths, plus a small common component. The mixture keeps a central stabilization/decline signal while retaining a substantial rebound tail consistent with the bounded public scenario assessment.
3. For each path and horizon, the reported stream is `recent_week/7 × duration × exp(drift × midpoint_weeks)`. The first duration is 8 days and later durations are 7 days. The same pathwise late reports are added as `recent_week × late_report_fraction`; this keeps the late-reporting and Numbers deliverables linked.
4. Count increments are non-negative mean/variance Poisson approximations, and cumulative paths are exactly `anchor + cumulative sum(new)`. Quantiles are calculated only after pathwise accumulation, so later cumulative quantiles are not obtained by adding marginal quantiles.
5. There is no deterministic pharmaceutical multiplier. The evidence supports ongoing surveillance, response, and cross-border coordination effects as part of the scenario mixture, but not a validated fixed four-week Bundibugyo-specific pharmaceutical reduction. This is a modelling choice about evidence strength, not a claim that response has no effect.

## 1. Reported Numbers

Output: [numbers/2026-11-10_full.csv](../forecasts/all/numbers/2026-11-10_full.csv).

Selected pathwise medians and central 90% intervals are:

| metric | +1 new | +2 new | +3 new | +4 new | +4 cumulative |
|---|---:|---:|---:|---:|---:|
| cases | 539 (474–609) | 439 (359–536) | 409 (305–552) | 384 (261–576) | 12,691 (12,353–13,155) |
| deaths | 256 (215–302) | 203 (155–261) | 181 (124–263) | 161 (97–265) | 6,124 (5,937–6,390) |

The central 90% width for new cases is 135, 177, 247, and 315 across +1…+4; for deaths it is 87, 106, 139, and 168. The widening is produced by compounding scenario/drift uncertainty, count noise, and late-reporting uncertainty. The +1 cumulative quantiles equal the anchor plus the +1 new quantiles at every published quantile; later cumulative values are pathwise sums and remain non-decreasing.

## 2. Turning points

Output: [turning_points/2026-11-10_full.csv](../forecasts/all/turning_points/2026-11-10_full.csv).

Turning points use only new reported counts. Each path’s interval is normalized to a seven-day equivalent and compared with its metric’s current seven-day total (453 cases, 220 deaths). The endpoint rules are:

- `reacceleration`: endpoint at least 15% above current;
- `peak_decline`: endpoint at least 10% below current after an earlier path endpoint was at least 5% above current;
- `plateau`: endpoint within ±10% of current after excluding peak-decline paths;
- `continued_trend`: all remaining paths, including a continuation of the present decline without a prior simulated peak.

This is an endpoint classification: an up-then-down path is plateau unless it ends sufficiently below current after a simulated peak. The regime probabilities are sums of the same path weights as Numbers, never classifications of the median.

| metric | horizon | continued trend | plateau | peak decline | reacceleration | any substantial change |
|---|---|---:|---:|---:|---:|---:|
| cases | +1 | .17 | .74 | .00 | .09 | .83 |
| cases | +2 | .30 | .58 | .04 | .08 | .70 |
| cases | +3 | .41 | .37 | .13 | .09 | .59 |
| cases | +4 | .45 | .26 | .18 | .11 | .55 |
| deaths | +1 | .24 | .66 | .00 | .11 | .76 |
| deaths | +2 | .41 | .43 | .08 | .08 | .59 |
| deaths | +3 | .51 | .25 | .17 | .07 | .49 |
| deaths | +4 | .53 | .16 | .24 | .07 | .47 |

The current reported curve is below the prior week for both metrics, more sharply for deaths. Cases retain a material rebound probability because the reported curve is compatible with stabilization plus detection/reporting changes and because the high-level public assessment leaves sustained growth plausible. Deaths have a larger later `peak_decline` share because their recent decline is stronger and their path noise is wider.

## 3. Cross-border spillover

Output: [spread/2026-11-10_full.csv](../forecasts/all/spread/2026-11-10_full.csv).

The land-border neighbour set is **Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia**. Each country’s cumulative hazard is driven by the same pathwise DRC case flow as Numbers. The generator calibrates the central +4 imported-case priors to: Angola .025, Burundi .075, Central African Republic .035, Republic of the Congo .018, Rwanda .065, South Sudan .055, Tanzania .045, Uganda .135, Zambia .018. Local-establishment priors are lower: .008, .028, .012, .006, .016, .018, .014, .042, .006 in the same order. Therefore local transmission is pathwise below importation.

The largest +4 risks are Uganda **.135 imported / .042 local**, Burundi **.075 / .028**, Rwanda **.065 / .016**, South Sudan **.055 / .018**, and Tanzania **.045 / .014**. The +4 `ANY_NEIGHBOUR` risks are **.387 imported** and **.141 local**. Uganda is highest because the repository records the importation/local-transmission precedent and the static border extract has the largest measured passenger volumes at Busunga and Mpondwe, with additional flows at Goli, Vurra, Odramacaku and Ntoroko Main. Burundi and Rwanda are elevated by eastern-DCR proximity and connected movement; South Sudan and Tanzania are intermediate; the other neighbours have lower assessed exposure in the available aggregate evidence.

Conditional on each shared DRC path, neighbour events are independent. Marginally, they are positively dependent because all countries share the DRC flow path. `ANY_NEIGHBOUR` is computed pathwise as `1 − product_i(1 − p_i)`, then published with the required `max_i p_i ≤ ANY ≤ min(1, sum_i p_i)` bounds. Probabilities are cumulative and non-decreasing across horizons. I could not assess a comparable current time-varying border-flow series, surveillance completeness, or preparedness index for every neighbour; those gaps are represented by broad DRC path uncertainty and conservative country-specific hazard priors.

## 4. Present-state underreporting

Output: [underreporting/2026-11-10_full.csv](../forecasts/all/underreporting/2026-11-10_full.csv).

This nowcast covers true cases by symptom onset and deaths by date of death through the anchor. Never-confirmed events are separated from reports still pending. Signals were triangulated rather than treating the observed CFR as an ascertainment estimator: the anchor confirmed CFR is **5,323/10,920 = 48.7%**, and the recent reported death/case increment is **220/453 = 48.6%**, but recent deaths can still be pending and community deaths, incomplete follow-up, suspected cases never confirmed, access barriers, and changing surveillance make direct inversion unsafe. The repository does not provide a complete national suspected-case testing cascade, community-death denominator, onset-to-report line list, or comparable contact-follow-up completeness for every area.

The one reporting-rate distribution per metric is logistic-normal. Named parameters are median reporting rates **0.34 cases / 0.28 deaths** and logit standard deviations **0.62 / 0.72**. These are broad judgement parameters informed by the repository surveillance gaps and the high-level CDC/WHO context. The published quantities are transforms of the same draws:

- cases: reporting rate median **.341** (central 90% **.158–.589**), underreporting rate median **.659**, factor median **2.94** (central 90% **1.70–6.34**);
- deaths: reporting rate median **.281** (central 90% **.106–.558**), underreporting rate median **.719**, factor median **3.56** (central 90% **1.79–9.42**).

The bounds reverse correctly for `1 − reporting_rate` and `1/reporting_rate`; no independently typed margins are used. Numbers remain reported counts: stable ascertainment is the central assumption over the four-week forecast window, so these present-state reporting draws do not inflate the Numbers anchor or turn it into a true-burden forecast.

## 5. Recent-week late reporting

Output: [future_underreporting/2026-11-10_full.csv](../forecasts/all/future_underreporting/2026-11-10_full.csv).

The cohort is the seven days ending **2026-11-08**, with size proxied by the latest observed seven-day notification increments (453 cases and 220 deaths). The pathwise unreported-this-week fractions use Beta distributions with means approximately **.182 cases** and **.225 deaths**. Delay allocations across +1, +2, +3, +4, and after +4 use Dirichlet weights **[.45,.27,.15,.08,.05]** for cases and **[.38,.29,.20,.08,.05]** for deaths. This represents a fast catch-up component plus a small dragged tail; deaths have the slower early profile.

Median late-report fractions are cases **.079, .047, .025, .013** and deaths **.083, .063, .043, .016** across +1…+4. Median still-unreported fractions at +1…+4 are cases **.097, .048, .022, .008** and deaths **.136, .071, .027, .010**. On every simulated path:

`unreported_this_week = late_+1 + late_+2 + late_+3 + late_+4 + still_+4`

and `still_+k = unreported_this_week − sum(late_+j, j≤k)`. Published marginal medians do not add exactly because quantiles do not add: the case median right side is **.172** versus **.177**, and the death median right side is **.215** versus **.220**. The exact pathwise identities, monotonicity, and bounds are checked by the validator contract.

Using reporting-rate medians and the published median still-unreported values, the implied share of the cohort reported by +k is `reporting_rate × (1 − still_unreported_+k)`: cases **.308, .325, .334, .338** and deaths **.243, .261, .273, .278** for +1…+4. These are plausible under low present-state ascertainment with most recoverable reports arriving within four weeks. Exact delay shape and right-truncation magnitude could not be estimated because no event-level onset/report-date line list is in the repository.

## Cross-deliverable reconciliation

1. **Numbers ↔ turning points.** Turning-point regimes are classified path by path from the four new-count arrays used for Numbers. No cumulative series is used.
2. **Numbers ↔ underreporting.** Numbers forecast reported confirmed counts. Stable ascertainment is the central forecast assumption; underreporting distributions describe current completeness and do not inflate reported anchors. Cases and deaths retain separate reporting and count-noise distributions while sharing a latent trajectory component, preserving the observed reported death/case relationship without equating case and death ascertainment.
3. **Late reporting ↔ underreporting.** Never-confirmed events are in present-state underreporting; eventually confirmed but pending events are in late reporting. The late-reporting path is separate from the never-reported share, and the implied `reporting_rate × (1 − still_unreported)` checks the partition.
4. **Late reporting ↔ Numbers.** The same late-report fractions are added to the matching Numbers interval as `recent_week_total × late_report_fraction`. Thus a recent dip is interpreted as a reported-stream dip with a recoverable backlog component, not as a clean transmission decline.
5. **Spillover ↔ the rest.** Spillover uses the same anchor and DRC case-flow paths as Numbers. Neighbour hazard priors encode the border-specific mobility/importation evidence, while the shared trajectory makes high-flow paths raise risks across neighbours together. Uganda is highest, and the eastern border neighbours are elevated; no isolated imported/medevac country without a DRC land border is included.

## Comparison with the mounted prior

The mounted prior is [2026-11-03_all-forecast-full.md](2026-11-03_all-forecast-full.md), with prior CSVs under `prior_forecasts/all/`. Its +1 medians were 619 cases and 318 deaths from the 2026-10-31 anchor; its +4 medians were 512 cases and 240 deaths. The newly observed 2026-10-31→2026-11-07 increments were 453 cases and 220 deaths, below those prior central expectations, so this run lowers the new-count medians to 539/256 at +1 and 384/161 at +4 while retaining a rebound tail. Reporting-rate medians are essentially unchanged for cases (.341) and slightly higher for deaths (.281 versus .280); late-reporting medians are cases .177 and deaths .220, close to the prior. The prior +4 `ANY_NEIGHBOUR` imported risk was .401; the updated shared case-flow calibration gives .387, reflecting the lower observed recent stream despite the later new +4 date.

## Self-check

`python reasoning/code/validate_all_forecast.py 2026-11-10_full` returned:

**PASS — row counts 16, 40, 80, 6, 18; exact headers; interval ordering; shared frame; Numbers identities and cumulative monotonicity; Turning-point partitions; spillover monotonicity/local bounds/ANY bounds; and late-reporting monotonicity/identities.**

The five outputs are:

1. [forecasts/all/numbers/2026-11-10_full.csv](../forecasts/all/numbers/2026-11-10_full.csv)
2. [forecasts/all/turning_points/2026-11-10_full.csv](../forecasts/all/turning_points/2026-11-10_full.csv)
3. [forecasts/all/spread/2026-11-10_full.csv](../forecasts/all/spread/2026-11-10_full.csv)
4. [forecasts/all/underreporting/2026-11-10_full.csv](../forecasts/all/underreporting/2026-11-10_full.csv)
5. [forecasts/all/future_underreporting/2026-11-10_full.csv](../forecasts/all/future_underreporting/2026-11-10_full.csv)

Together they describe a reported DRC curve whose central trajectory declines from the latest observed week but remains compatible with plateau or rebound. Current reporting completeness is low and uncertain, especially for deaths; most recoverable late reports arrive by four weeks. Uganda is the highest-risk neighbour, with the union risk reflecting shared DRC trajectory dependence rather than treating countries as unconditionally independent. All five deliverables use one anchor, one horizon frame, and shared pathwise assumptions, so they are mutually coherent.
