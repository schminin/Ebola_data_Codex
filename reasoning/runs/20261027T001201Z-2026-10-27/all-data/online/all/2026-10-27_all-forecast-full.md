# DRC Bundibugyo outbreak: complete forecast set

Forecast date: **2026-10-27** (UTC). Shared issue time: **2026-10-27T00:39:54Z**. Information cutoff: the same issue time. This is a population-level forecast artifact; it does not contain operational biological or clinical instructions.

## Outputs and reproducibility

The final generated files are:

- [numbers](../forecasts/all/numbers/2026-10-27_full_v5.csv)
- [turning points](../forecasts/all/turning_points/2026-10-27_full_v5.csv)
- [spillover](../forecasts/all/spread/2026-10-27_full_v5.csv)
- [present-state underreporting](../forecasts/all/underreporting/2026-10-27_full_v4.csv)
- [recent-week late reporting](../forecasts/all/future_underreporting/2026-10-27_full_v4.csv)

The runtime contract required version suffixes on reruns; the earlier same-date files are prior generated attempts, while the paths above are the last successful run. The generator is [generate_2026-10-27_all_forecast_full.py](code/generate_2026-10-27_all_forecast_full.py), and the self-check is [validate_2026-10-27_all_forecast_full.py](code/validate_2026-10-27_all_forecast_full.py). The generator uses 60,000 deterministic Monte Carlo paths (`SEED=20261027`) and only the Python standard library.

## Evidence and source discipline

Current DRC confirmed counts come only from `data/processed/DRC_numerical_data_daily.csv`, with provenance and cutoff information in `data/processed/DRC_numerical_data_daily_metadata.json`. The latest usable row on or before cutoff is 2026-10-24: 9,964 cumulative confirmed cases and 4,841 cumulative confirmed deaths. The DRC file has blank cumulative values on 2026-10-07 and 2026-10-08; those days were not filled or interpolated. Uganda context comes from `data/processed/uganda/numerical_data_uganda_cases.csv` and `data/processed/uganda/numerical_data_uganda_numerical_values.csv`: 20 cumulative confirmed cases, 2 deaths, 15 imported cases and 5 local cases by the 2026-07-28 snapshot, with no later confirmed case in that local file.

Aggregate mobility context comes from `data/processed/README_bdbv2026_mobility_data.md`, `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv`, and the Flowminder short-trip files. The mapped Uganda-facing point-of-entry file totals 4,357 mean daily passengers and 30,500 mean weekly passengers. It is a static exposure indicator, not a complete or current border-flow time series, and was not treated as one.

Repository web-research summaries were used only for high-level public-health context and uncertainty. The main external references are the [WHO Disease Outbreak News summary dated 10 September 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON617), which describes ongoing transmission, geographic expansion and cross-border risk; the [WHO DRC outbreak overview](https://www.who.int/emergencies/situations/ebola-outbreak---drc-2026), accessed 2026-10-27, for high-level surveillance, mobility and preparedness context; and the [CDC nowcasting explanation dated 30 January 2026](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html), for the reporting-delay logic. The repository also records secondary reports of conflicting contact-follow-up coverage and a reported true-burden multiplier; these were used as uncertainty signals, not as current counts. No web current-outbreak count was substituted for the DRC series.

The context, NPI, pharmaceutical, spread and web-research summaries under `data/{context,npi,pharma,spread}-summaries/` and `data/web_research/` were read for population-level surveillance, access, response and cross-border context. No operational biological or clinical material was used. At cutoff, I found no defensible pharmaceutical effect estimate specific enough to add a discrete intervention shock. High-level response activity supports retaining plateau and decline paths, but uncertainty about access, community acceptance, security and implementation supports a broad mixture rather than a deterministic intervention effect.

## Shared frame

- `forecast_date`: 2026-10-27.
- `anchor_date`: **2026-10-24**, the latest date on or before cutoff with either confirmed cumulative metric present.
- Anchor: **9,964 cases; 4,841 deaths**.
- Horizons: **+1 2026-11-01 (8 days from anchor), +2 2026-11-08 (15 days), +3 2026-11-15 (22 days), +4 2026-11-22 (29 days)**.
- `current_week_ending`: **2026-10-25**. Its +1..+4 week endings are 2026-11-01, 2026-11-08, 2026-11-15 and 2026-11-22.
- Neighbours: **Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda and Zambia**.

The latest complete seven-day reported increments ending at the anchor are 509 cases and 280 deaths. The preceding seven-day increments are 477 cases and 225 deaths, so the simple reported growth comparisons are +6.7% for cases and +24.4% for deaths. The crude confirmed death-to-case ratio at the anchor is 4,841 / 9,964 = **48.6%**. The death series is therefore treated as more volatile and more delay-sensitive than the case series, while retaining a similar reported death-to-case scale in the count forecast.

## 1. Numbers

The generator first draws one path for each metric and horizon. Four named state weights are used, in the order `continued_trend`, `reacceleration`, `plateau`, `peak_decline`:

| metric | continued | reacceleration | plateau | peak/decline |
|---|---:|---:|---:|---:|
| cases | 0.34 | 0.32 | 0.21 | 0.13 |
| deaths | 0.29 | 0.37 | 0.18 | 0.16 |

These are judgment parameters, not output probabilities; turning-point probabilities are recomputed from classified paths below. State-specific weekly multipliers are named in the code. Continued paths have restrained growth (roughly 2–3% per week), reacceleration paths grow by roughly 9.5–15% per week, plateau paths are near flat, and peak-decline paths rise once and then fall by 12% per week. A lognormal process perturbation has standard deviation 0.055 for cases and 0.070 for deaths. Integer counts use a moment-matched overdispersed count draw with variance `mean + mean^2 / size`, with size 24 for cases and 22 for deaths.

The +1 count is an 8-day bridge from 2026-10-24 to 2026-11-01, so the weekly-equivalent mean is multiplied by 8/7. The +2..+4 counts are seven-day intervals. Recoverable late reports from the current cohort are added to these same pathwise reported counts: if `u` is the path's missing-but-eventually-reporting fraction, missing reports are `now*u/(1-u)` and are allocated by the late-reporting draw described in section 5. Thus late reports arriving inside the forecast window are part of the Numbers CSV rather than being counted only in the late-reporting CSV.

The resulting medians and central 90% ranges are:

- Cases, new: +1 **664 [449, 894]**; +4 **532 [343, 741]**.
- Cases, cumulative: +1 **10,628 [10,413, 10,858]**; +4 **12,255 [11,834, 12,715]**.
- Deaths, new: +1 **370 [242, 509]**; +4 **297 [184, 426]**.
- Deaths, cumulative: +1 **5,211 [5,083, 5,350]**; +4 **6,129 [5,875, 6,412]**.

All cumulative values are generated as anchor plus the pathwise sum of new counts. Consequently +1 cumulative quantiles equal anchor plus the corresponding +1 new quantile, while later cumulative quantiles are calculated from the joint paths and are not obtained by adding marginal quantiles. New-count intervals remain broad because of regime and reporting uncertainty; cumulative intervals widen with horizon because path uncertainty accumulates, even where the median new count declines under peak/plateau paths.

## 2. Turning points

Turning points use only the new-count paths from Numbers. For each metric and horizon, each path's new count is converted to a weekly equivalent so the 8-day +1 bridge is comparable with the current seven-day flow. The endpoint is compared with the current reported seven-day increment. A path is `reacceleration` if its endpoint is more than 12% above current; `peak_decline` if its endpoint is more than 12% below current after a higher interim point and a sustained decline; `plateau` if the endpoint is within 4% of current; and the remaining paths are `continued_trend`. This makes an up-then-down path whose endpoint returns near current a plateau, as required, rather than classifying it from its maximum.

The resulting path probabilities are:

| metric | horizon | continued | plateau | peak decline | reacceleration | any change |
|---|---|---:|---:|---:|---:|---:|
| cases | +1 | .35 | .11 | .00 | .54 | .65 |
| cases | +2 | .31 | .13 | .13 | .44 | .69 |
| cases | +3 | .37 | .13 | .10 | .39 | .63 |
| cases | +4 | .44 | .13 | .04 | .38 | .56 |
| deaths | +1 | .34 | .10 | .00 | .56 | .66 |
| deaths | +2 | .28 | .12 | .12 | .48 | .72 |
| deaths | +3 | .33 | .12 | .09 | .45 | .67 |
| deaths | +4 | .42 | .12 | .05 | .41 | .58 |

These are probabilities of the reported new-count curve, not cumulative change. The non-monotone horizon pattern is intentional: peak paths can pass through plateau at an intermediate endpoint, and later horizons can move into peak-decline or back into the continued band.

## 3. Cross-border spillover

For each simulated DRC case path, the country-specific imported-case hazard is `exposure_i × sum(normalized DRC case flow)`, converted to a cumulative probability as `1 - exp(-cumulative hazard)`. The named weekly exposure priors are in the generator. They are calibrated to the prior forecast's order of magnitude and adjusted coherently for the current DRC flow; Uganda is highest because the repository records the May–July Uganda importation precedent and the static Uganda-facing crossing exposure. Local transmission uses the same importation hazard multiplied by a country-specific local-establishment fraction. These fractions range from .20 to .38 and are not clinical or biological parameters; they express preparedness/control uncertainty at population level.

Conditional on a shared DRC path, neighbour events are independent. Marginally they are positively dependent because all neighbours share the DRC trajectory. `ANY_NEIGHBOUR` is calculated pathwise as `1 - product_i(1-p_i)` and then rounded with the max/sum bounds enforced after rounding. This guarantees `max_i p_i ≤ ANY ≤ min(1, sum_i p_i)` in the published CSV, while retaining dependence through the common path.

Selected imported-case probabilities at +4 are Uganda **.126**, Burundi **.071**, Rwanda **.061**, South Sudan **.052**, and `ANY_NEIGHBOUR` **.357**. Corresponding local-transmission probabilities are **.040, .028, .015, .017 and .124**. The lower values for Angola, Republic of the Congo and Zambia reflect weaker assessed exposure in the available aggregate mobility evidence, not zero risk. Complete time-varying movement, border surveillance completeness and comparable preparedness indicators for every neighbour could not be assessed; those limitations are represented by broad hazards and local-establishment fractions.

## 4. Present-state underreporting

Underreporting is separated from late reporting. It is the share of true cases by onset or deaths by date of death up to 2026-10-24 that never becomes confirmed in the reporting system. Reports still pending are not included here.

The evidence is triangulated rather than treated as a direct estimator: the anchor crude CFR is 48.6%; recent death accumulation is more volatile than case accumulation; the repository's qualitative summaries record materially conflicting contact-follow-up coverage; and secondary reports recorded in `data/web_research/other_findings_summary.json` describe a possible true burden above official counts. Community deaths, the complete suspected-case testing cascade, care-seeking barriers and national contact-follow-up denominators could not be quantified from the repository, so uncertainty is deliberately wide.

For each metric, reporting rate is drawn from a logit-normal distribution with named medians .34 for cases and .28 for deaths, and logit standard deviations .62 and .72. The same draws are transformed pathwise:

- Cases: reporting rate median **.339** [0.157, 0.590]; underreporting rate **.661** [0.410, 0.843]; factor **2.95** [1.70, 6.38].
- Deaths: reporting rate median **.280** [0.106, 0.558]; underreporting rate **.720** [0.442, 0.894]; factor **3.57** [1.79, 9.43].

Bounds are transformed with the correct reversal for `1-rate` and `1/rate`; they are not independently typed. Numbers forecast confirmed reported counts with stable ascertainment as the central assumption. Ascertainment uncertainty enters Numbers through the broad regime/process and late-reporting components, not by replacing the anchor with estimated true burden. The reported death-to-case relationship remains close to the observed scale: +1 median new deaths / median new cases is 370/664 = 0.56 versus 280/509 = 0.55 at the anchor-week comparison, with wider death uncertainty.

## 5. Recent-week late reporting

The current cohort is the seven-day onset/death cohort ending 2026-10-25. The generator draws `unreported_this_week` with medians .18 for cases and .22 for deaths. Conditional delay shares across +1, +2, +3, +4 and after +4 are drawn around:

- cases: [.46, .27, .15, .08, .04];
- deaths: [.38, .29, .20, .09, .04].

The scenario identity is exact on every path:

`unreported_this_week = late_report_+1 + late_report_+2 + late_report_+3 + late_report_+4 + still_unreported_+4`,

and `still_unreported_+k = unreported_this_week - sum(late_report_+j, j≤k)`. Published marginal quantiles need not satisfy the identity exactly because quantiles do not add. The medians are close: cases .180 versus .082+.048+.026+.013+.006=.175; deaths .220 versus .082+.062+.043+.019+.008=.214.

Median late-report fractions are cases [.082, .048, .026, .013] and deaths [.082, .062, .043, .019] for +1..+4. Median still-unreported fractions at +4 are .006 for cases and .008 for deaths. Applying the present-state reporting-rate medians to the residual gives the implied share of the true cohort reported by +k, assuming cohort ascertainment matches section 4:

- cases: +1 .339×.904 = **.306**, +2 .339×.953 = **.323**, +3 .339×.980 = **.332**, +4 .339×.994 = **.337**;
- deaths: +1 .280×.864 = **.242**, +2 .280×.929 = **.260**, +3 .280×.973 = **.272**, +4 .280×.992 = **.278**.

This is plausible under the deliberately low present-state ascertainment distribution: most of the recoverable reports arrive within four weeks, but a material share of the true cohort is never confirmed and therefore remains in section 4. The data do not contain event-onset/report-date line lists, so the exact delay shape, right-truncation magnitude and metric-specific reporting mechanism could not be directly estimated. The scenario prior is therefore based on cumulative-series behavior and the CDC nowcasting principle that recent declines can be reporting-delay artifacts.

## Cross-deliverable reconciliation

1. **Numbers ↔ turning points:** both are calculated from the same pathwise new-count matrices. Turning-point rows are sums of path weights, not classifications of the median.
2. **Numbers ↔ underreporting:** Numbers are confirmed reported counts. Stable ascertainment is central; the present-state reporting-rate distribution is not multiplied into the anchor or used to report true case counts. Cases and deaths have separate reporting distributions and separate new-count paths.
3. **Late reporting ↔ underreporting:** the partitions are disjoint: pending but eventually confirmed reports are section 5; never-confirmed reports are section 4. The implied cohort-reported shares above use the requested product of reporting rate and the complement of still-unreported fraction.
4. **Late reporting ↔ Numbers:** the same pathwise late-allocation draws add backlog arrivals to future reported increments. This is why +1 reported counts are above a simple flat continuation from 509 cases and 280 deaths, and why a recent dip should not be read as a clean transmission decline.
5. **Spillover ↔ the rest:** spillover hazards use the same DRC case-flow paths and anchor as Numbers. Uganda is highest because of the repository's documented crossing exposure and prior imported/local cases; Burundi, Rwanda, South Sudan and Tanzania receive intermediate hazards; distant/less-assessed neighbours receive lower hazards. The common DRC path creates cross-neighbour dependence, and local risk is always below imported risk.

## Comparison with the mounted 2026-10-20 forecast

The prior was [reasoning/2026-10-20_all-forecast-full.md](2026-10-20_all-forecast-full.md) with prior CSVs under `prior_forecasts/all/`. Its +1 medians were 491 cases and 232 deaths from a 2026-10-18 anchor. The observed DRC series through the new anchor gives 412 cases and 239 deaths from 2026-10-18 to 2026-10-24, or 509 cases and 280 deaths over the latest complete seven-day comparison ending 2026-10-24 versus 2026-10-17; the case flow was below the old +1 median over the partial interval, while deaths were slightly above it. The new forecast raises the +1 medians to 664 cases and 370 deaths because it moves the anchor forward, uses the higher latest seven-day flow, and adds an explicit recoverable-backlog component; it does not treat the partial dip as a definitive decline.

Turning-point probabilities also change from the prior cases +1 values (.11 continued, .16 plateau, .31 peak decline, .42 reacceleration) to (.35, .11, .00, .54), reflecting the current reported acceleration and a more explicit pathwise classification. The prior Uganda +4 imported probability was .132 and prior `ANY_NEIGHBOUR` was .428; the calibrated new values are .126 and .357, respectively. This is a modest reduction in the union risk while retaining Uganda as the leading single-neighbour risk, reflecting the repository's Uganda no-new-case snapshot and the absence of a full current border-flow series rather than a claim that cross-border risk is absent. Present-state reporting medians move only slightly from the prior .328/.265 to .339/.280 for cases/deaths; late-reporting centers remain close to the prior .173/.187 but now have explicit pathwise partitions and are reconciled with Numbers.

The validator was run after the final generation and reported: **PASS** for row counts, exact headers, interval ordering, shared frame, numbers identities and monotonicity, turning-point partitions, spillover bounds, and late-reporting monotonicity.
