# DRC Bundibugyo outbreak: complete forecast set, 2026-10-13

This is a non-actionable, population-level forecast of reported confirmed
counts, turning-point probabilities, cross-border spillover, present-state
reporting completeness, and recoverable reporting delay. It excludes
operational biological and clinical implementation details.

## Run, data, and reproducibility

- Forecast date: **2026-10-13**.
- Frozen information cutoff: **2026-10-13T00:38:29Z**.
- Forecast country: **DRC**. The other countries appear only in the
  spillover file.
- Current DRC case and death figures were read only from
  [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv).
  Uganda's May--July precedent was read only from
  [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv).
  The qualitative evidence was loaded once from the newest available
  repository files under [`data/context-summaries/`](../data/context-summaries/),
  [`data/spread-summaries/`](../data/spread-summaries/),
  [`data/npi-summaries/`](../data/npi-summaries/), and
  [`data/pharma-summaries/`](../data/pharma-summaries/).
- The generator is
  [`reasoning/code/generate_2026-10-13_all_forecast.py`](code/generate_2026-10-13_all_forecast.py).
  It uses only the Python standard library, a fixed seed (`20261013`), and
  60,000 path simulations. The validator is
  [`reasoning/code/validate_2026-10-13_all_forecast.py`](code/validate_2026-10-13_all_forecast.py).
  It returned `all checks passed for 2026-10-13_full.csv`.

External, non-operational context and methods used were: [WHO DRC 2026
outbreak overview](https://www.who.int/emergencies/situations/ebola-outbreak---drc-2026),
accessed 2026-10-13; [WHO Disease Outbreak News, 8 October 2026](https://www.who.int/emergencies/emergency-events/item/2026-DON619),
published 2026-10-08 and accessed 2026-10-13; [WHO African Region outbreak
page](https://www.afro.who.int/health-topics/ebola-disease/outbreak-drc-26),
accessed 2026-10-13; [CDC overview of nowcasting](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html),
accessed 2026-10-13; [Gomes et al. on mobility-informed international
spread](https://pubmed.ncbi.nlm.nih.gov/25642360/), accessed 2026-10-13; and
[Grant et al. on human-movement modelling](https://pubmed.ncbi.nlm.nih.gov/30914669/),
accessed 2026-10-13. External sources supplied only high-level public-health
context or forecasting-method context; no external source replaced a DRC
count, and no operational biological or clinical details were used.

## Shared frame

The latest eligible DRC date is **2026-10-10**, with **8,978 confirmed cases**
and **4,336 confirmed deaths**. These are the anchors used in all count-bearing
files. The current week ending is **2026-10-11**. The first four Sundays
strictly after the forecast date are:

| horizon | horizon date | days from anchor |
|---|---|---:|
| +1 | 2026-10-18 | 8 |
| +2 | 2026-10-25 | 15 |
| +3 | 2026-11-01 | 22 |
| +4 | 2026-11-08 | 29 |

The +1 Numbers interval is therefore the eight-day bridge from 2026-10-11
through 2026-10-18; later intervals are seven days. The land-border neighbour
set is **Angola, Burundi, Central African Republic, Republic of the Congo,
Rwanda, South Sudan, Tanzania, Uganda, and Zambia**.

## Evidence and current dynamics

From the repository's report-date cumulative series, the complete weekly
increments were:

| week ending | cases | deaths |
|---|---:|---:|
| 2026-09-06 | 586 | 276 |
| 2026-09-13 | 572 | 284 |
| 2026-09-20 | 475 | 222 |
| 2026-09-27 | 383 | 192 |
| 2026-10-04 | 487 | 224 |
| 2026-10-10 | 434 | 222 |

The latest seven-day case increment is `434/487 = 0.891` of the prior
week-ending increment, while deaths are `222/224 = 0.991`. These are
report-date growth proxies, not direct Rt estimates: 2026-10-07 and
2026-10-08 have missing cumulative values, followed by a catch-up increase on
2026-10-09. The evidence therefore supports a declining case signal with
substantial reporting noise and approximately flat recent death reporting.

Repository qualitative summaries support both directions relevant to the
forecast. Response support, contact follow-up activity, points-of-entry work,
community engagement, and frontline vaccination activity support suppression
of future reported growth. In parallel, the summaries document incomplete or
delayed community reporting, uneven contact follow-up, access and security
constraints, community resistance, and gaps in facility or triage readiness;
these support wide rebound and reporting-delay components. Current bilateral
movement volumes, a complete onset-linked line list, and comparable live
preparedness measures for every neighbour could not be assessed.

## 1. Numbers

Output: [`forecasts/all/numbers/2026-10-13_full.csv`](../forecasts/all/numbers/2026-10-13_full.csv).

The generator uses a single joint path ensemble for cases and deaths. The
latest repository report-date signal is 434 cases and 222 deaths over seven
days. Each path draws:

- `backlog_median = 1.06` and `backlog_log_sd = 0.10`, a near-term reporting
  catch-up multiplier for the missing/late daily entries;
- a common log shock with SD `0.085`, case and death metric shocks with SD
  `0.10` and `0.095`, and random-walk innovation SDs `0.045` and `0.042`;
- scenario weights `continued_trend = 0.55`, `reacceleration = 0.17`,
  `plateau = 0.13`, and `peak_decline = 0.15`;
- scenario log-rate slopes: continued trend `-0.055*k`, reacceleration
  `0.125*k`, plateau `0.005*k`, and peak-decline
  `0.105*min(k,1)-0.18*max(k-1,0)`, with the death slopes multiplied by
  `0.90`; and
- gamma-Poisson report-count dispersion parameters 42 for cases and 52 for
  deaths.

For each path, the model first draws each interval's new reported count and
then sets `cumulative_k = anchor + sum(new_1,...,new_k)`. Quantiles are taken
after that pathwise construction, so quantiles of later cumulative counts are
not sums of displayed new-count quantiles. The median new counts are:

| metric | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|
| cases | 519 | 437 | 416 | 397 |
| deaths | 251 | 211 | 203 | 196 |

The corresponding median cumulative counts are 9,497, 9,947, 10,375, and
10,777 cases, and 4,587, 4,816, 5,035, and 5,246 deaths. The +1 cumulative
interval equals anchor plus the +1 new interval at every displayed percentile.
Later cumulative intervals widen because future interval uncertainty is
accumulated; the new-count median declines while its broad interval remains
wide because rebound and reporting shocks are retained.

## 2. Turning points

Output: [`forecasts/all/turning_points/2026-10-13_full.csv`](../forecasts/all/turning_points/2026-10-13_full.csv).

Turning points are classified from the same pathwise new-count arrays as
Numbers, separately for cases and deaths. Each new count is converted to a
seven-day-equivalent rate. Relative to the current backlog-adjusted levels
`434*1.06 = 460.0` cases and `222*0.985*1.06 = 231.6` deaths per seven days,
the endpoint rules are: reacceleration if endpoint/current is above 1.10;
plateau if it is within 0.90--1.10; peak-decline if it is below 0.90, an
earlier path point exceeded 1.10, and the path declined at every intervening
step; otherwise continued trend. Thus an up-then-down path ending near the
current level is plateau, not peak-decline. At +1 peak-decline is possible
only from count noise in the endpoint rule and is near zero.

The resulting displayed probabilities are:

| metric/event | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|
| cases continued trend | .37 | .30 | .38 | .48 |
| cases plateau | .24 | .21 | .19 | .16 |
| cases peak decline | .01 | .14 | .10 | .05 |
| cases reacceleration | .38 | .35 | .33 | .31 |
| deaths continued trend | .44 | .30 | .40 | .49 |
| deaths plateau | .17 | .15 | .14 | .13 |
| deaths peak decline | .01 | .18 | .11 | .04 |
| deaths reacceleration | .38 | .37 | .35 | .34 |

`any_substantial_change` is the sum of plateau, peak-decline, and
reacceleration: it is .63, .70, .62, .52 for cases and .56, .70, .60, .51 for
deaths. The displayed probabilities are formed from integer hundredths of
the path weights so both requested turning-point identities hold exactly.
They are point-in-time probabilities and need not be monotone across
horizons.

## 3. Spillover

Output: [`forecasts/all/spread/2026-10-13_full.csv`](../forecasts/all/spread/2026-10-13_full.csv).

For each simulated DRC case path, the cumulative future reported cases are
converted to a destination hazard:

`hazard_i(k) = 0.0001 * movement_i * (1 - 0.35*preparedness_i) * noise_i * future_DRC_cases(k)`

and `p_i(k) = 1-exp(-hazard_i(k))`. Movement and preparedness are explicit
structural priors, not live flow measurements. Uganda has the largest
movement weight because the repository contains the May--July 2026 Uganda
precedent; South Sudan is next because the evidence supports an active
northern/eastern corridor read. Burundi, Rwanda, Tanzania, and Central
African Republic receive intermediate eastern/northern proximity weights;
Republic of the Congo, Angola, and Zambia receive lower weights because the
repository provides less direct active-corridor evidence. Local transmission
is `p_i * local_share_i`, with local-share priors below the corresponding
importation probability.

`ANY_NEIGHBOUR` is computed pathwise as
`1 - product_i(1-p_i)` under conditional independence of residual destination
events given the shared DRC path. The shared DRC path retains dependence from
the common source trajectory, while the conditional-independence assumption
avoids treating all destination events as perfectly correlated. This gives
the required max/sum bounds. At +4, the central imported/local probabilities
are: Angola `.077/.009`, Burundi `.170/.043`, Central African Republic
`.147/.032`, Republic of the Congo `.097/.014`, Rwanda `.160/.037`, South
Sudan `.245/.073`, Tanzania `.138/.028`, Uganda `.228/.071`, Zambia
`.062/.006`, and `ANY_NEIGHBOUR` `.771/.276`.

## 4. Present-state underreporting

Output: [`forecasts/all/underreporting/2026-10-13_full.csv`](../forecasts/all/underreporting/2026-10-13_full.csv).

This is the share of true cases by symptom onset and deaths by date of death
up to the anchor that never become confirmed reports. Reports still pending
are not included here. The triangulation uses delayed initial detection,
community-death and alert gaps, uneven follow-up, access/security constraints,
and report completeness gaps as downward signals, balanced by active alert
investigation, contact follow-up, points-of-entry surveillance, and response
support. I could not assess a national onset/death line list, the complete
community-death denominator, all suspected cases never tested, or national
care-seeking completeness.

One distribution per metric is drawn using beta reporting-rate parameters:
cases mean/SD `0.47/0.12`; deaths `0.57/0.11`. The same draws are transformed
to `reporting_rate`, `underreporting_rate = 1-reporting_rate`, and
`underreporting_factor = 1/reporting_rate`, with percentile bounds reversed
for decreasing transforms. The median triplets are cases `.469/.531/2.13`
and deaths `.573/.427/1.74`. The observed confirmed death/case ratio is
`4336/8978 = 0.483`; using the separate median reporting rates gives the
coherence diagnostic `0.483*(.469/.573) = 0.395` for the corresponding true
ratio. This diagnostic does not inflate the reported-count forecast.

## 5. Recent-week late reporting

Output: [`forecasts/all/future_underreporting/2026-10-13_full.csv`](../forecasts/all/future_underreporting/2026-10-13_full.csv).

The cohort is the seven days ending **2026-10-11**. Because the repository
has report-date cumulative data rather than onset/death-date line-list
snapshots, the delay distribution is structured and explicitly uncertain.
The current unreported share is beta-distributed with mean/SD `0.59/0.10`
for cases and `0.63/0.10` for deaths. Conditional on that share, the
allocation to +1, +2, +3, +4, and after +4 uses Dirichlet concentration 35
times `[.22,.16,.10,.06,.46]` for cases and
`[.18,.15,.11,.07,.49]` for deaths. This encodes fast partial catch-up but a
large dragged-backlog residual. I could not estimate an onset-specific delay
histogram or distinguish an incidence dip from right truncation.

Every simulated path satisfies exactly:

`unreported_this_week = late_1 + late_2 + late_3 + late_4 + still_after_4`

and `still_k = unreported_this_week - sum(late_1,...,late_k)`. Displayed
medians need not satisfy the identities exactly because they are separate
quantiles. Median late fractions are cases `.124/.089/.054/.030` and deaths
`.108/.089/.063/.038` for +1 through +4; median still-unreported fractions
after +4 are `.267` and `.305`.

## Cross-deliverable reconciliation

1. **Numbers and turning points.** Both are produced from the same simulated
   new-count paths. Turning-point probabilities sum path weights after
   classifying each path's new-count endpoint; no median-only classification
   is used.
2. **Numbers and underreporting.** Numbers forecast reported confirmed counts.
   Ascertainment is held stable over the four-week window except for the
   explicit near-term backlog multiplier. Present underreporting is therefore
   not added to Numbers. Separate case/death reporting-rate distributions
   preserve the metric-specific reported death/case relationship.
3. **Late reporting and underreporting.** Permanent non-reporting is kept in
   3.4; recoverable delay is represented in 3.5. Using median reporting rates,
   the implied true-cohort share reported by +k is
   `reporting_rate*(1-still_unreported_k)`: cases `.254, .299, .327, .344` and
   deaths `.277, .332, .372, .398` for +1 through +4. These are plausible
   delayed-report shares under the stated stable-ascertainment assumption.
4. **Late reporting and Numbers.** The backlog multiplier is applied to the
   report-date rate entering the forecast and thus includes expected delayed
   reports in Numbers. No late reports are added again as permanent
   underreporting. The recent fall in the report-date series is read alongside
   the missing 7--8 October entries and the +9 October catch-up.
5. **Spillover and the rest.** Spillover uses the same anchor and future DRC
   case paths as Numbers. Neighbour-specific weights encode the Uganda
   importation precedent, eastern/northern proximity, the shared active DRC
   trajectory, and less-assessed southern/western routes. Local transmission
   remains below importation for every destination and horizon.

## Prior-forecast comparison

The mounted prior is [`reasoning/2026-10-06_all-forecast-full_v2.md`](2026-10-06_all-forecast-full_v2.md),
whose prior anchor was 8,442 cases and 4,080 deaths on 2026-10-02. The current
anchor is therefore higher by 536 cases and 256 deaths over eight calendar
days. The prior central +1 new forecast was 635 cases and 304 deaths; the
current observed bridge through 2026-10-10 was 536 and 256, so this run lowers
the +1 median to 519 and 251 while keeping a broad rebound component. The
prior central later case/death new counts were 471/226, 445/216, and 424/206;
the current run is 437/211, 416/203, and 397/196, reflecting the lower recent
case slope and the stable-to-declining death signal. Present reporting-rate
medians remain similar to the prior's broad incomplete-ascertainment view,
while the late-reporting component remains wide because the current snapshot
still lacks event-date line-list data.

## Self-check and handoff

The five output paths are:

- [`numbers/2026-10-13_full.csv`](../forecasts/all/numbers/2026-10-13_full.csv)
- [`turning_points/2026-10-13_full.csv`](../forecasts/all/turning_points/2026-10-13_full.csv)
- [`spread/2026-10-13_full.csv`](../forecasts/all/spread/2026-10-13_full.csv)
- [`underreporting/2026-10-13_full.csv`](../forecasts/all/underreporting/2026-10-13_full.csv)
- [`future_underreporting/2026-10-13_full.csv`](../forecasts/all/future_underreporting/2026-10-13_full.csv)

The validator confirms 16, 40, 80, 6, and 18 rows respectively; exact
headers; interval ordering; common `forecast_date`, `anchor_date`, horizon
dates, and `days_from_anchor`; cumulative count constraints; turning-point
identities; spillover monotonicity, local/imported ordering, and ANY bounds;
underreporting transforms; and non-increasing late-report residuals. The five
files are mutually coherent under the shared anchor, stable-ascertainment
assumption, explicit right-truncation/backlog treatment, common DRC path
ensemble, and conditional-neighbour dependence assumption.
