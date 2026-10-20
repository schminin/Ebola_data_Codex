# DRC Bundibugyo Ebola: reconciled population-level forecast

This is the offline, non-actionable population-level forecast issued on 2026-10-20, using the frozen issue time `2026-10-20T00:35:36Z`. It estimates reported confirmed counts, reported-series turning points, cross-border reporting events, permanent underreporting, and recoverable reporting delay. I used only the repository's surveillance series and high-level epidemiological summaries, and excluded operational biological, laboratory, diagnostic, clinical, treatment, and pathogen-handling material.

## Evidence and frozen cutoff

I read `run-context.json`; the complete `data/processed/DRC_numerical_data_daily.csv` series and `data/processed/DRC_numerical_data_daily_metadata.json`; both Uganda processed CSVs and their metadata under `data/processed/uganda/`; and the current `context_summary.json`, `spread_summary.json`, `npi_summary.json`, and `pharma_summary.json` in their respective summary directories. I also read the previous same-setting reasoning note, `reasoning/2026-10-13_all-forecast.md`, and all five mounted 2026-10-13 CSVs under `prior_forecasts/all/`. All evidence used was available no later than the frozen issue time.

The DRC processed series is the reference for all DRC counts. Its final, non-blank row before the cutoff is 2026-10-18, with 9,552 national cumulative confirmed cases and 4,602 national cumulative confirmed deaths. The metadata identifies these 18 October values as the INSP fallback update; there is no conflicting DRC national count in the repository to substitute. The Uganda series ends on 2026-07-28 with 20 cumulative confirmed cases; its numerical snapshot records 15 imported cases, 5 local cases, and 2 deaths. I use those Uganda values only as documented cross-border precedent, not as DRC counts.

The newly read high-level summaries show a geographically extended, still active DRC outbreak: active health-zone notifications through 18 October in North Kivu and a newly recorded active Wapinda episode in Nord Ubangi on 16 October. They also record community resistance and access refusal at some locations, transport disruption at an Ituri control point, and gaps in facility readiness and response resources. The NPI summary records continuing community-risk mitigation and hand-hygiene/control-point support. The pharma summary records only uneven, partial vaccination coverage in cited staff groups and ongoing supply constraints; it contains no validated national effect size. I therefore allow intervention-compatible plateau and decline paths but do not apply a pharmaceutical or NPI multiplier to national counts.

## Shared frame

- `forecast_date = 2026-10-20`; information cutoff = `2026-10-20T00:35:36Z`.
- `country = DRC`; `anchor_date = 2026-10-18`; anchors are 9,552 cases and 4,602 deaths.
- `current_week_ending = 2026-10-18`.

| horizon | horizon date | days from anchor |
|---|---|---:|
| +1 | 2026-10-25 | 7 |
| +2 | 2026-11-01 | 14 |
| +3 | 2026-11-08 | 21 |
| +4 | 2026-11-15 | 28 |

The land-border neighbour set is Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia. `ANY_NEIGHBOUR` is a union event in addition to these nine countries; all source-country entries are `DRC`.

## Current reported dynamics and prior comparison

Hand arithmetic from the DRC national series gives the following latest complete weekly reported increments:

| seven-day window | cases | deaths |
|---|---:|---:|
| 2026-09-27 to 2026-10-04 | 8,603 − 8,116 = 487 | 4,148 − 3,924 = 224 |
| 2026-10-04 to 2026-10-11 | 9,066 − 8,603 = 463 | 4,381 − 4,148 = 233 |
| 2026-10-11 to 2026-10-18 | 9,552 − 9,066 = 486 | 4,602 − 4,381 = 221 |

Thus cases are approximately flat at 463–487 per week and deaths at 221–233 per week. The current reported death-to-case ratio is `4,602 / 9,552 = 0.482`; the most recent weekly increment ratio is `221 / 486 = 0.455`. These are reported-series ratios, not complete outcome-fatality estimates. A serial interval is not present in the repository, so I do not label these crude week-to-week ratios an Rt estimate or quote a doubling time.

The 13 October prior forecast was anchored at 8,978 cases and 4,336 deaths. Its +1 median predicted 520 additional cases and 260 additional deaths through 18 October. The observed increases are `9,552 − 8,978 = 574` cases and `4,602 − 4,336 = 266` deaths: 54 above its case median and 6 above its death median, both inside its central uncertainty. This validates retaining a broad upper tail but, because the three subsequent weekly increments are flat rather than accelerating, the new medians are set near 490 cases and 225 deaths per week. The former underreporting and delay nowcasts have no subsequently observed true onset/death denominator in the repository, and the repository provides no post-forecast country outcome to score the former spillover probabilities; I instead update their judgments for new evidence of geographic extension, access barriers, and continuous daily national reporting.

## Numbers: reported confirmed counts

I constructed one calibrated joint, hand-built ensemble with four endpoint regimes: persistent current reported pace, reacceleration, plateau, and peak followed by decline. Its marginal central weekly reported-count path is cases `490, 490, 500, 510` and deaths `225, 225, 230, 235` across +1 to +4. The first row is a seven-day bridge from the 18 October anchor; later `new` rows are individual seven-day increments. The quantile paths have increasing upper-tail divergence over time to represent ongoing geographic extension, access/reporting disruption, and the possibility that the continuing response helps produce a plateau or decline.

Median cumulative arithmetic is:

- cases: `9,552 + 490 = 10,042`; `10,042 + 490 = 10,532`; `10,532 + 500 = 11,032`; `11,032 + 510 = 11,542`;
- deaths: `4,602 + 225 = 4,827`; `4,827 + 225 = 5,052`; `5,052 + 230 = 5,282`; `5,282 + 235 = 5,517`.

At +1 every cumulative percentile is exactly anchor plus the same-percentile new increment. For example, the case 5th/50th/95th values are `9,552 + 300 = 9,852`, `9,552 + 490 = 10,042`, and `9,552 + 1,120 = 10,672`; death equivalents are `4,602 + 130 = 4,732`, `4,602 + 225 = 4,827`, and `4,602 + 620 = 5,222`. At later horizons the cumulative quantiles were read from the joint paths rather than by adding marginal quantiles, so they need not equal sums of displayed marginal quantiles. They are nevertheless non-negative, at least the anchor, and non-decreasing through time on every path. New-count intervals are broadest in the upper tail as a rebound becomes more distinguishable; cumulative intervals widen with accumulated path differences.

The reported-count projection assumes stable **permanent** ascertainment over four weeks. It forecasts reports, not true incidence, so the underreporting distribution does not multiply the count path. Recoverable late reports are explicitly included in the arrival process, especially in the +1 upper tail. Cases and deaths are forecast separately, preserving their distinct observed levels, reporting-rate distributions, and delay partitions. The 16 rows are in `forecasts/all/numbers/2026-10-20.csv`.

## Turning points

Turning points refer only to endpoint new reported confirmed cases or deaths—not cumulative totals. For each joint ensemble path used in the numbers forecast, I classified the endpoint at each horizon against the current approximately flat reported regime: persistent pace = `continued_trend`; net upward/rebound = `reacceleration`; near-zero net change = `plateau`; and a peak followed by sustained lower endpoint = `peak_decline`. A path which rises then returns to its starting pace is a plateau, not reacceleration.

The same path weights give:

| metric | horizon | continued | plateau | peak/decline | reacceleration | any change |
|---|---|---:|---:|---:|---:|---:|
| cases | +1 | .52 | .18 | .12 | .18 | .48 |
| cases | +2 | .48 | .20 | .14 | .18 | .52 |
| cases | +3 | .44 | .21 | .17 | .18 | .56 |
| cases | +4 | .40 | .22 | .21 | .17 | .60 |
| deaths | +1 | .55 | .18 | .10 | .17 | .45 |
| deaths | +2 | .50 | .20 | .12 | .18 | .50 |
| deaths | +3 | .47 | .21 | .15 | .17 | .53 |
| deaths | +4 | .43 | .23 | .18 | .16 | .57 |

For example, case +3 uses `.21 + .17 + .18 = .56` for `any_substantial_change`, and `.44 + .56 = 1.00`; death +4 uses `.23 + .18 + .16 = .57`, and `.43 + .57 = 1.00`. These are probabilities from the same scenario ensemble behind the numbers intervals, not classifications of the median trajectory alone; they are endpoint probabilities and are not required to be monotone. The 40 rows are in `forecasts/all/turning_points/2026-10-20.csv`.

## Spillover to land neighbours

`imported_case` is the cumulative chance of at least one new officially confirmed BDBV case, of any origin, reported in the neighbour after the issue cutoff and by the horizon. `local_transmission` is the analogous chance of at least one confirmed locally acquired case. The DRC source-side input is the same flat-but-geographically-extended trajectory above. Uganda is highest because the repository records 15 imported and 5 local cases there in the May–July episode. South Sudan, Rwanda, Burundi, and Tanzania receive the next higher probabilities because of eastern/northern border connectivity and the active eastern/northeastern DRC picture; the new northern extension raises uncertainty for Central African Republic as well. Angola and Zambia remain lowest because this frozen repository lacks an equivalent recent, proximal corridor signal. Country-specific contemporary movement volumes, surveillance sensitivity, and preparedness are not measured uniformly in the repository and were not imputed.

For `ANY_NEIGHBOUR` I assumed positive dependence: source-side expansion and regional movement conditions jointly raise risk across neighbours, so independence would overstate the union. Hand checks of the nine-country sums and the selected union are:

| event | country sums, +1 / +2 / +3 / +4 | ANY_NEIGHBOUR, +1 / +2 / +3 / +4 |
|---|---|---|
| imported case | .325 / .660 / 1.046 / 1.463 | .230 / .410 / .550 / .670 |
| local transmission | .069 / .152 / .259 / .391 | .055 / .115 / .180 / .250 |

At +4, for example, the maximum single-country imported probability is Uganda `.320`, so `.320 ≤ .670 ≤ min(1, 1.463)`; the local equivalent is `.105 ≤ .250 ≤ .391`. Local transmission is below imported confirmation for every country and horizon. The 80 rows are in `forecasts/all/spread/2026-10-20.csv`.

## Present-state underreporting nowcast

Underreporting is permanent non-reporting of true cases by symptom onset or true deaths by date of death through the anchor, not a report that is merely late. I triangulated the high reported death-to-case ratio with the documented delayed early detection, active geographic extension, community resistance, access and facility-readiness problems, and continuing response activities. The repository has no linked symptom-onset/death-date true denominator, current community-death share, complete contact-follow-up gap series, or quantified suspected-never-confirmed series; those signals cannot be separated or directly measured.

I use judgmental, calibrated reporting-rate distributions whose medians are .430 for cases and .560 for deaths; their 5th–95th ranges are .200–.720 and .280–.800. Lower case ascertainment reflects the likelihood that non-severe community cases are less visible than deaths, while retaining wide uncertainty. The other rows are exact monotone transforms of the same unrounded scenario values: `underreporting_rate = 1 − reporting_rate` and `underreporting_factor = 1 / reporting_rate`. For cases the median arithmetic is `1 − .430 = .570` and `1/.430 = 2.33`; 5th–95th factor bounds are `1/.720 = 1.39` and `1/.200 = 5.00`. For deaths it is `1 − .560 = .440`, `1/.560 = 1.79`, with factor bounds `1/.800 = 1.25` and `1/.280 = 3.57`. Bound directions reverse for complements and reciprocals; rounded CSV values preserve ordered transforms. The six rows are in `forecasts/all/underreporting/2026-10-20.csv`.

## Recent-week late reporting

The cohort is cases by symptom onset and deaths by date of death in the seven days ending 2026-10-18. The series reports a daily national cumulative increment through that date, which modestly lowers the central recoverable-delay estimate relative to the prior missing-day context, but it does not provide onset/death-cohort reporting delays. I cannot measure an empirical delay distribution, backfill revision history, or metric-specific onset-to-confirmation curve from the repository. I therefore use a hand-built scenario partition with a fast initial catch-up and a residual tail; this is recoverable delay only, and never-reported events remain in the underreporting file.

The median scenario partitions are:

- cases: `.320 = .110 + .065 + .045 + .030 + .070` (initially unreported; arriving in +1, +2, +3, +4; residual after +4). Thus still unreported is `.210, .145, .100, .070`.
- deaths: `.340 = .105 + .065 + .045 + .030 + .095`. Thus still unreported is `.235, .170, .125, .095`.

These identities hold on each pre-quantile scenario: `unreported_this_week = sum(late_report_fraction +1..+4) + still_unreported_fraction +4`, and each later residual subtracts arrivals through that week. The displayed rows are marginal quantiles, so only the medians happen to retain the exact identities. At every displayed percentile, residuals are non-increasing across horizons and no greater than the initial unreported fraction.

With stable cohort ascertainment, the implied share of the true cohort reported by each horizon is `reporting_rate × (1 − still_unreported)`. At the medians this is cases `.430 × (.790, .855, .900, .930) = (.340, .368, .387, .400)` and deaths `.560 × (.765, .830, .875, .905) = (.428, .465, .490, .507)`. Each rises toward but remains below its permanent reporting-rate median, as required. The near-term report arrivals are incorporated in the numbers ensemble rather than interpreted as real-time incidence acceleration. The 18 rows are in `forecasts/all/future_underreporting/2026-10-20.csv`.

## Cross-deliverable reconciliation and self-check

1. **Numbers ↔ turning points:** The four regime probabilities are the path-weight totals from the same joint reported-count ensemble used for the numerical quantiles. Both use new reported confirmed counts and separate case/death paths.
2. **Numbers ↔ underreporting:** Counts stay on the reported-confirmed scale under stable permanent ascertainment. Different case and death ascertainment distributions do not alter that reported scale or force their observed increments to be equal.
3. **Late reporting ↔ underreporting:** Permanent non-reporting and recoverable delay are disjoint. The implied cohort reporting fractions above rise plausibly toward .430 (cases) and .560 (deaths), without exceeding them.
4. **Late reporting ↔ numbers:** The +1 and upper-tail numbers paths admit reports from recent cohorts arriving late. Continuous daily national reporting supports smaller central late delay than last week, while access disruption and geographic expansion retain a tail.
5. **Spillover ↔ the rest:** All spread rows use the 18 October anchor and the same stable-central/reacceleration-tail source picture. The active extension raises the uncertainty for northern and eastern neighbours; the prior Uganda episode gives it the largest probability.

Manual output checks: the numbers CSV has 16 rows and ordered intervals; every +1 cumulative percentile equals its anchor plus the corresponding new percentile; all cumulative rows are at least the anchor and increase by horizon. The turning-point CSV has 40 rows and, for all eight metric-horizons, `continued + any = 1.00` and `any = plateau + peak_decline + reacceleration`. The spread CSV has 80 rows, is cumulative by country/event, satisfies local ≤ imported, and meets the stated max/sum union bounds. The underreporting CSV has 6 coherent-transform rows, and the late-reporting CSV has 18 fraction rows with ordered intervals and non-increasing residuals. The shared frame (`forecast_date`, `anchor_date`, horizon date, and days-from-anchor) is identical wherever applicable. The five deliverables are mutually coherent.
