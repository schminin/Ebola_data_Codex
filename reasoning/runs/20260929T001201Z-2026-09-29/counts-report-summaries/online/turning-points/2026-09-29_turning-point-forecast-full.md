# DRC reported-curve turning-point forecast — 2026-09-29

## Scope, issue time, and interpretation

This is a non-actionable, population-level forecast of a **change in the shape of reported new confirmed cases or deaths** in the DRC. It does not forecast count levels, clinical outcomes, individual risk, biological processes, or operational response actions. The frozen issue time is **2026-09-29T08:48:40Z** and the forecast date is **2026-09-29**. Each `+k` value is the net reported-curve regime at its Sunday endpoint relative to the anchor trajectory, not the chance a change will have appeared at any point before then. Thus no monotonicity constraint is used.

`continued_trend` means the present, still-positive but decelerating reported-growth trajectory persists. `plateau`, `peak_decline`, and `reacceleration` are mutually exclusive endpoint classifications; their sum is `any_substantial_change`.

## Sources and data discipline

### Current-outbreak evidence and counts (repository only)

* The sole source for present-outbreak cumulative confirmed cases and deaths is `data/processed/DRC_numerical_data_daily.csv`. Its provenance file, `data/processed/DRC_numerical_data_daily_metadata.json`, records the 26 September source snapshot and its official source page: [INSP SitRep 135](https://insp.cd/sitrep-n135-mve-bdbv-26-09-2026/) (reporting date 26 September 2026; publication date in the repository metadata is after the reporting day). It records 8,067 confirmed cases and 3,901 confirmed deaths. No web-obtained outbreak figure was used.
* I read the newest available high-level repository summaries: `data/context-summaries/context_run_2026-09-26.json` and `context_summary.json`; `data/spread-summaries/run_output_2026-09-28.json` and `spread_summary.json`; and `data/npi-summaries/npi_summary.json`. They report continued recent confirmations in multiple previously affected areas, no newly affected health zone in the two latest reporting-day summaries, ongoing response/surveillance activity, and continuing surveillance-quality and access constraints in several areas. These sources inform direction and uncertainty only, not numerical counts.
* The newest `data/pharma-summaries/run_output_2026-09-28.json` was checked for its status only. Its detailed content is not used because it can mix material outside this forecast's public-health safety boundary.

### Method context (not outbreak counts)

* [EpiNow2 model features](https://epiforecasts.io/EpiNow2/articles/model_features.html), accessed 29 September 2026: recent reported observations can be incomplete because of right truncation; correction normally needs multiple snapshots.
* [EpiNow2 estimation workflow](https://epiforecasts.io/EpiNow2/articles/estimate_infections_workflow.html), accessed 29 September 2026: explicitly distinguishes reporting delay/right truncation from underlying growth estimation.
* [Best practices for epidemiological delay distributions](https://pmc.ncbi.nlm.nih.gov/articles/PMC11516000/), accessed 29 September 2026: reporting processes and interventions can change observed delays, and right truncation and censoring can bias real-time interpretation.

These external sources provide only generic forecasting-method context. The model does not import a current-outbreak value from them and does not estimate a biological reproduction number. In particular, I do **not** report an Rt proxy: the observed series is by report date and this task needs reported-curve regimes, so imposing a generation-time assumption would add unsupported detail without improving the endpoint classification.

## Anchor and horizons

The latest date on or before the issue time at which the DRC series reports either cumulative confirmed cases or deaths is **2026-09-26**. Both measures are present on that date, so the metric-specific anchors are 8,067 cumulative confirmed cases and 3,901 cumulative confirmed deaths. The first four Sundays strictly after the forecast date are 4, 11, 18, and 25 October 2026, at 8, 15, 22, and 29 days after the anchor.

| Metric | Anchor date | Anchor | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|---:|---:|
| Cases | 2026-09-26 | 8,067 | 2026-10-04 | 2026-10-11 | 2026-10-18 | 2026-10-25 |
| Deaths | 2026-09-26 | 3,901 | 2026-10-04 | 2026-10-11 | 2026-10-18 | 2026-10-25 |

## Recent reported dynamics

I use same-weekday seven-day cumulative differences, which avoids interpreting missing daily rows as zero. The one blank death observation on 16 September is treated as missing, never as zero.

### Cases

Saturday cumulative totals from 29 August through 26 September were 6,041, 6,604, 7,200, 7,672, and 8,067. Consecutive seven-day reported additions are therefore `563, 596, 472, 395`. The current increment is 16.31% lower than the previous one: `1 − 395/472 = 0.1631`; equivalently, the latest week-to-week addition ratio is `395/472 = 0.8369`.

The seven-day descriptive reported-growth rate is `ln(8,067/7,672)/7 = 0.007172/day`, for a doubling-time proxy of `ln(2)/0.007172 = 96.65 days`. The corresponding 14-day rate is `ln(8,067/7,200)/14 = 0.008121/day`. Read: reported new cases are **still growing but materially decelerating**; one completed low-growth week alone is insufficient to declare a plateau or peak.

### Deaths

Comparable cumulative death totals are 2,911, 3,175, 3,475, 3,699, and 3,901, giving seven-day additions `264, 300, 224, 202`. The most recent weekly addition is 9.82% below the prior one: `1 − 202/224 = 0.0982`, or a ratio of `0.9018`.

The seven-day descriptive reported-growth rate is `ln(3,901/3,699)/7 = 0.007596/day`, with doubling-time proxy `91.25 days`; the 14-day rate is `ln(3,901/3,475)/14 = 0.008260/day`. Read: new reported deaths are **still growing and decelerating**, but their curve is assessed separately and is given a later soft-turn/decline profile than cases because reported deaths can lag reported cases and are vulnerable to backfill.

## Calibration against the prior forecast

The mounted prior is `reasoning/2026-09-22_turning-point-forecast-full.md` with `prior_forecasts/turning_points/2026-09-22_full.csv`. Its first DRC endpoint was 27 September. The frozen current series stops at 26 September, so no prior endpoint is yet observable and no scored calibration is possible. A useful partial directional check is available: from the old 19 September anchor to the new 26 September anchor, reported weekly additions fell from 472 to 395 for cases and from 224 to 202 for deaths. I therefore increase the near-term DRC case change mass relative to the prior's more weakly decelerating read, while retaining substantial continued-trend mass because this is only one additional completed week and recent reports remain dispersed.

## Explicit probability method

The reproducible runtime contract is [`reasoning/code/turning_points_2026-09-29.py`](/work/reasoning/code/turning_points_2026-09-29.py). It reads the repository series, computes the preceding arithmetic, generates the four Sunday horizons, writes the CSV, and validates the exact header, 40 rows, bounds, and both probability identities. It contains no count-forecast model.

For each metric define the observed deceleration signal

`D = max(0, 1 − latest 7-day addition / preceding 7-day addition)`.

Thus `D_cases = 0.1631356` and `D_deaths = 0.0982143`. Let `h` be 1 through 4. The script calculates and rounds the three component regimes before calculating the aggregate, yielding coherent two-decimal outputs:

* Cases: `plateau = .110 + .550D + .040 + .010×I(h in {2,3})`; `peak_decline = .050 + .550D + .020 + .030h`; `reacceleration = .160 − .120D − .010(h−1)`.
* Deaths: `plateau = .100 + .500D + .030 + .020(h−1)`; `peak_decline = .040 + .400D + .010 + .060 + .030(h−1)`; `reacceleration = .110 − .100D − .010(h−1)`.
* In both: `any_substantial_change = plateau + peak_decline + reacceleration`; `continued_trend = 1 − any_substantial_change`.

The named constants are deliberate forecast judgments, not fitted count-model coefficients. `*_deceleration_weight` transfers the objectively observed slowing to plateau/peak mass. The `response_bonus` values transfer a small amount to improvement because high-level surveillance and response activity remains documented. The cases `plateau_early_horizon_increment` gives a soft inflection its highest relative role at intermediate endpoints; at week four a persistent improvement is more likely to classify as a peak followed by decline. The death `peak_first_week_increment` and later increment make its turn later. `reacceleration_base` retains mass for continued geographic activity plus surveillance/access variability; its deceleration penalty avoids treating the latest slowing as evidence for an upward change. Death reacceleration starts lower because the metric is lagged and backfilled. These choices are intentionally transparent and may be revised as additional comparable weeks accrue.

## Endpoint vectors and balance of forces

Each vector is `(continued_trend, any_substantial_change, plateau, peak_decline, reacceleration)`.

| Metric | +1 (4 Oct) | +2 (11 Oct) | +3 (18 Oct) | +4 (25 Oct) |
|---|---|---|---|---|
| Cases | (0.43, 0.57, 0.24, 0.19, 0.14) | (0.40, 0.60, 0.25, 0.22, 0.13) | (0.38, 0.62, 0.25, 0.25, 0.12) | (0.37, 0.63, 0.24, 0.28, 0.11) |
| Deaths | (0.57, 0.43, 0.18, 0.15, 0.10) | (0.53, 0.47, 0.20, 0.18, 0.09) | (0.49, 0.51, 0.22, 0.21, 0.08) | (0.45, 0.55, 0.24, 0.24, 0.07) |

The down/soft-turn forces are the two successive lower weekly additions in both measures and the documented continuation of high-level response activity. The countervailing forces are continued very recent confirmations in multiple existing areas, no basis to assume all chains have stopped, and surveillance-quality/access constraints. The latter are also why a true reduction in reports and an apparent reduction caused by delayed/reconciled reporting cannot be separated with this single frozen snapshot.

The leading artifacts are right truncation of the newest reporting dates, delayed reconciliation/backfill, intermittent reporting, and death backfill. The most informative updates would be two or more comparable weekly additions after reconciliation, whether the decline persists in deaths after the expected reporting lag, and whether recent geographically dispersed confirmations contract or widen. These indicators change a reported-curve classification; they are not used to project numbers.

## Output and self-check

The written artifact is [`forecasts/turning_points/2026-09-29_full.csv`](/work/forecasts/turning_points/2026-09-29_full.csv). The validator passed: 40 rows, the required header, all values in `[0,1]`, and at every metric/horizon both `continued_trend + any_substantial_change = 1` and `any_substantial_change = plateau + peak_decline + reacceleration` within 0.01 (in fact, exactly after two-decimal rounding).
