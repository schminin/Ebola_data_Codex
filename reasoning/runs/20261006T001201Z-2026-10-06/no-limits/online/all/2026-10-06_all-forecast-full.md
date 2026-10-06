# DRC Bundibugyo Ebola forecast — 2026-10-06

## Scope, issue time, and shared frame

This is a non-actionable, population-level forecast of reported confirmed DRC counts, changes in reported-count dynamics, regional event risk, reporting completeness, and notification delay. It uses no operational biological, laboratory, diagnostic, clinical, treatment, or response-protocol detail.

The pipeline fixes `forecast_date` at **2026-10-06** and the frozen information cutoff at **2026-10-06T14:39:38Z**. The latest national observation published before that cutoff is INSP SitRep 143, with reporting date **2026-10-04**; that is the shared `anchor_date`. Its reported confirmed-count anchors are **8,603 cases** and **4,148 deaths**. The first four Sundays strictly after the forecast date are 2026-10-11, 2026-10-18, 2026-10-25, and 2026-11-01, 7/14/21/28 days after the anchor. The completed current reporting week ends Sunday 2026-10-04.

The spillover neighbours are exactly Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia. DRC is the only `source_countries` value. Counts and all other non-spillover quantities are DRC-only.

## Sources, cutoff, and collected surveillance data

The count anchor is the primary source: [DRC INSP SitRep 143, report date 4 October and publication date 5 October 2026](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_143_04_10_2026.pdf). It reports 59 newly confirmed cases and 34 confirmed deaths for the reporting day, and cumulative totals of 8,603 cases and 4,148 deaths. The immediately preceding national PDFs used to form the current seven-day reported level are [SitRep 137, report date 28 September, published 29 September](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_137_28_09_2026.pdf), [SitRep 138, report date 29 September, published 30 September](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_138_29_09_2026.pdf), [SitRep 139, report date 30 September, published 1 October](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_139_30_09_2026.pdf), [SitRep 140, report date 1 October, published 2 October](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_140_01_10_2026.pdf), and [SitRep 141, report date 2 October, published 3 October](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_141_02_10_2026.pdf).

Those reports give daily additions of 55, 53, 76, 76, 66, [102 implied by the 4 October cumulative reconciliation], and 59 cases, and 30, 28, 36, 24, 38, [68 implied], and 34 deaths, over 28 September–4 October. Thus the input level is **487 cases and 258 deaths**. This compares with **383 cases and 192 deaths** for 21–27 September from SitReps 130–136, documented in the mounted prior reasoning file. The implied observed week-to-week ratios are 1.27 for cases and 1.34 for deaths; daily notifications are noisy and may include late notification, so neither is treated as an Rt estimate.

The high-level evidence used to calibrate uncertainty and routes was:

- [WHO Disease Outbreak News 618, 25 September 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON618): 7,890 DRC cases and 3,799 deaths at 23 September; renewed/heterogeneous transmission across provinces, high community-death burden, incomplete contact monitoring, insecurity and access constraints. It reports gradual decline in Ituri but recently high North Kivu activity, sustained Haut-Uélé transmission and renewed Tshopo activity. It rates risk very high in DRC and high in land-border neighbours.
- [WHO rapid risk assessment v4, 20 August 2026](https://www.who.int/publications/m/item/who-rapid-risk-assessment-ebola-disease-caused-by-bundibugyo-virus--democratic-republic-of-the-congo-v4): unidentified transmission chains, constraints to surveillance, documented imported cases, and high neighbouring-country risk. This is used for broad uncertainty, not as a replacement for the newer INSP totals.
- [WHO/Africa CDC Uganda end-of-outbreak release, 27 August 2026](https://www.afro.who.int/countries/uganda/news/uganda-ends-ebola-outbreak-following-completion-42-day-countdown): Uganda had interrupted its earlier outbreak after 42 days without a new confirmed case. Along with [WHO DON 613, 20 July 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON613), which reports 15 imported and five locally acquired Ugandan confirmed cases, this supplies an importation precedent but also evidence that local chains can be contained.
- [CDC current outbreak summary, updated 5 October 2026](https://www.cdc.gov/ebola/situation-summary/index.html) identifies the affected DRC provinces and notes population movement/cross-border travel as a risk. [ECDC CDTR week 40, 2 October 2026](https://www.ecdc.europa.eu/sites/default/files/documents/communicable-disease-threats-report-week-40-2026.pdf) likewise notes high risk for DRC land-border neighbours from mobility, trade/travel links, and uncertainty in transmission chains.

No source available by the cutoff gives a complete national symptom-onset/death-date line list, a notification-delay distribution, national denominators for never-confirmed suspected cases, route-specific cross-border volumes, or a directly comparable preparedness score by neighbour. Those gaps are parameter uncertainty, not observations.

## Reproducible method

All artifacts are generated, not hand-entered, by [generate_all_forecast.py](code/generate_all_forecast.py), with standard-library seed `20261006` and 50,000 paths. [validate_all_forecast.py](code/validate_all_forecast.py) checks the exact schema, row counts, interval order, translation of +1 cumulative values, regime identities, spillover bounds, transform coherence, and delay monotonicity. Run:

```bash
python reasoning/code/generate_all_forecast.py
python reasoning/code/validate_all_forecast.py
```

The quantiles are inverse-ECDF central 10% through 90% intervals (5th, 10th, …, 95th percentiles). They are derived from individual paths, which is why cumulative quantiles after +1 are not sums of the displayed marginal `new` quantiles.

### Reported Numbers

For each metric, each path samples one named state with these weights:

| metric | continued trend | reacceleration | plateau | peak/decline |
|---|---:|---:|---:|---:|
| cases | 0.36 | 0.26 | 0.18 | 0.20 |
| deaths | 0.36 | 0.23 | 0.18 | 0.23 |

The exact weekly multipliers relative to the current weekly counts are named `FACTORS` in the code. For cases they are, by horizons +1..+4: continued `[1.27, 1.61, 2.04, 2.59]`; reacceleration `[1.35, 1.90, 2.70, 3.75]`; plateau `[0.98, 0.96, 0.94, 0.92]`; peak/decline `[0.93, 0.80, 0.66, 0.54]`. Death continued/reacceleration factors are `[1.34,1.80,2.41,3.23]` and `[1.43,2.10,3.00,4.25]`, with the same plateau and decline factors. These judgement parameters retain the newly observed growth while admitting evidence-supported response/ascertainment stabilization or decline; they do not assume a deterministic pharmaceutical effect. A shared lognormal reporting-intensity multiplier (SD 0.16 cases, 0.18 deaths) and gamma-Poisson count noise (shapes 36 and 31) widen paths over time.

The forecast medians for weekly reported new counts are **571, 687, 870, 1,111 cases** and **302, 372, 491, 664 deaths**. Case 90% central bounds widen from 338–916 at +1 to 221–2,189 at +4; cumulative case bounds widen from 8,941–9,519 to 9,827–14,166. This widening comes from state uncertainty and the persistent path-specific intensity, not from adding marginal interval endpoints. Cumulative counts are created on each path as anchor plus the running total. At +1 every cumulative quantile is exactly anchor plus the corresponding new-count quantile.

### Turning points

The current reported weekly ratios are the deliberately limited growth proxies: 487/383=1.27 cases and 258/192=1.34 deaths. An Rt estimate is not made because the frozen public data do not provide the appropriate current onset series. On each exact Numbers path, at each horizon the endpoint is classified as: `plateau` if within ±12% of the current weekly level; `peak_decline` if below 88% and declining (the observed current week is the peak at +1); `reacceleration` if more than 15% above the continued-growth endpoint; otherwise `continued_trend`. The 12%/15% cutoffs are named parameters in the generator. Thus classifications use path-level new reported counts, never cumulative counts and never only a median.

The resulting case `continued_trend` probabilities at +1..+4 are 0.33/0.48/0.44/0.42 and death values are 0.37/0.49/0.47/0.47. The corresponding `any_substantial_change` is the exact displayed complement; its displayed components (`plateau`, `peak_decline`, `reacceleration`) sum to it. Probabilities need not be monotone: classification is point-in-time endpoint behavior of a reported series.

### Spillover

For each route, a four-week importation prior is a named `ROUTE_P4` parameter: Angola .090, Burundi .180, Central African Republic .150, Republic of the Congo .060, Rwanda .250, South Sudan .420, Tanzania .200, Uganda .580, and Zambia .130. The ordering weights active eastern/northeastern DRC transmission and corridors, the WHO high-neighbour-risk assessment, and Uganda’s realized earlier importations; lower values reflect distance/connectivity and known preparedness/containment evidence. Route-specific traffic and readiness data were unavailable, so the values are explicitly judgemental rather than measured travel probabilities.

The generator converts each four-week prior to a hazard and scales its cumulative exposure by the **mean case-intensity from the Numbers paths**. `local_transmission` is that importation probability multiplied by a named local fraction (.15–.30), so it is always no larger than importation. At +4, importation probabilities are highest for Uganda (.580) and South Sudan (.420); `ANY_NEIGHBOUR` is .924 imported case and .414 local transmission. The `ANY_NEIGHBOUR` aggregation is conditional independence of routes given the shared DRC intensity; it is an approximation, while the common DRC trajectory partially represents shared shocks. Every row obeys `max(country risks) ≤ ANY ≤ min(1, sum(country risks))`.

### Present-state underreporting

The current never-confirmed reporting rate is separately sampled as `Beta(5.2,12.8)` for cases and `Beta(8.2,9.8)` for deaths. These broad priors triangulate the high crude CFR/community-death and access signals in WHO DON618 with the absence of a national never-confirmed denominator. Case ascertainment is assigned lower completeness than death ascertainment, because deaths are generally more visible to surveillance while still incomplete. Median reporting rates are **0.280 cases** and **0.454 deaths**; median underreporting rates are .720 and .546; factors 3.57 and 2.20. At median rates, the implied reported-to-true adjustment gives a true-case fatality ratio of approximately `(4148/.454)/(8603/.280)=0.297`, a plausibility check rather than an asserted true rate.

For every simulated reporting-rate path, `underreporting_rate=1-rate` and `underreporting_factor=1/rate`; re-sorting transformed paths gives reversed correct bound sides. Reporting completeness is assumed stable over the four forecast weeks. Therefore it does not create an unannounced trend in Numbers: only the explicit recoverable notification backlog changes reported timing.

### Recent-week late reporting

Late reporting concerns the 28 September–4 October onset/death-date cohort among reports that will eventually be confirmed; it excludes never-confirmed cases/deaths. The pending fraction is `Beta(6.2,7.0)` for cases and `Beta(7,12)` for deaths. Its median is .468 for cases and .363 for deaths. Conditional delay shares across +1,+2,+3,+4,after +4 have means `[.31,.23,.15,.10,.21]` for cases and `[.37,.25,.15,.09,.14]` for deaths; a Dirichlet concentration of 80 allows moderate shape uncertainty without unsupported extreme weekly patterns.

Every scenario defines `late_k=u×weight_k` and `still_k=u×(1−Σweight_1:k)`, so `u=Σlate_1:4+still_4` exactly on paths. The published medians are case still-pending .321/.213/.142/.095 and death .228/.136/.081/.049 at +1..+4. With the cohort reporting rate set equal to the present-state median, the implied true-cohort share reported by +1..+4 is cases **.190/.220/.240/.253** and deaths **.350/.392/.417/.432**, via `reporting_rate × (1-still)`. This is consistent with cases having lower completeness and a larger delay component. Complete date-specific notification curves were not public, so both the delay parameters and this stable-ascertainment reconciliation remain judgmental.

The exact same per-path `u` and delay weights are used in Numbers: expected eventual reports are `current_week/(1-u)`, and the modeled +1..+4 backlog arrivals are included in new reported counts. The fresh-report mean is reduced by the expected backlog component, preventing double counting. Thus a recent notification acceleration is neither forced to be all transmission nor treated as invisible to future reported counts.

## Prior-run comparison and reconciliation

The mounted 29 September forecast is a useful calibration result. It anchored at 8,116 cases/3,924 deaths on 27 September and predicted median cumulative totals of 8,505/4,118 by 4 October (its 90% intervals: 8,428–8,599 and 4,075–4,170). The observed INSP 4 October anchor is 8,603/4,148: cases were just above that prior 95th percentile and deaths above its median. This run therefore replaces the stale level with the official anchor, raises the current weekly basis to 487/258, and shifts its short-horizon state mixture toward continued growth/reacceleration while retaining sizeable plateau/decline mass.

- **Numbers ↔ turning points:** both use the identical path-level `new` arrays; turning probabilities are counts of their classifications.
- **Numbers ↔ underreporting:** Numbers forecast reported confirmed counts and stable ascertainment. Different case/death reporting-rate distributions preserve the reported death-to-case relationship rather than applying a common multiplier.
- **Late reporting ↔ underreporting:** permanent non-confirmation is only the underreporting model; pending eventual reports are only the delay model. The reported-by-horizon values above are the explicit partition check.
- **Late reporting ↔ Numbers:** per-path future backlog arrivals enter the Numbers `new` counts directly, so notification catch-up is included once.
- **Spillover ↔ rest:** the same mean DRC case-intensity trajectory from Numbers scales every route. WHO’s evidence of active eastern/northeastern transmission, Dungu near South Sudan, and earlier Uganda importation informs highest-route priors; route data unavailable at cutoff is not fabricated.

## Self-check and deliverables

`python reasoning/code/validate_all_forecast.py` returned:

```text
PASS: headers/rows, interval order, shared dates, count translation, turning identities, spillover, transforms, and delay monotonicity
```

The five deliverables are:

- `forecasts/all/numbers/2026-10-06_full.csv` (16 rows)
- `forecasts/all/turning_points/2026-10-06_full.csv` (40 rows)
- `forecasts/all/spread/2026-10-06_full.csv` (80 rows)
- `forecasts/all/underreporting/2026-10-06_full.csv` (6 rows)
- `forecasts/all/future_underreporting/2026-10-06_full.csv` (18 rows)

They use the same `forecast_date`, anchor date, days-from-anchor and Sunday horizons wherever those fields occur. They are mutually coherent: reported-count paths generate regimes and spillover intensity; notification delays are embedded in counts; and permanent underreporting remains distinct from recovery of delayed notifications.
