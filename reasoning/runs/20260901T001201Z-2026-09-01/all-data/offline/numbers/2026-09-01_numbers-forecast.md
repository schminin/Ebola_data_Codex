# Four-week reported-count forecast: 2026-09-01

## Scope and frame

This is an offline, population-level forecast of **reported confirmed case and death counts**. It does not estimate infections, under-ascertainment, spillover, intervention effects, or changes in the epidemic curve. The supplied run context fixes `forecast_date` at 2026-09-01, issue time at 2026-09-01T00:41:05Z, source commit at `fea3e23421d22c399e9c3d8f8cdb382975fb66c0`, and task at `numbers`.

The affected-country set is **DRC and Uganda**. The spread summary records active DRC transmission through 30 August and retains Uganda as the affected cross-border country; recovered medevac-only countries are excluded. Sunday is the reporting week-ending: the four Sundays on or after the forecast date are 2026-09-06, 2026-09-13, 2026-09-20, and 2026-09-27. `+0` is each country anchor.

## Sources read and safe use

Numerical sources actually read:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`.
- Calibration-only prior: `reasoning/2026-08-25_numbers-forecast.md` and `prior_forecasts/numbers/2026-08-25.csv`; neither was copied.

High-level population-health context actually read:

- `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`.
- `data/web_research/acceptance_summary.json`, `data/web_research/effectiveness_summary.json`, `data/web_research/other_findings_summary.json`, and `data/web_research/flexible_summary.json`.
- `data/processed/README_bdbv2026_mobility_data.md`, `data/raw/bdbv2026_mobility_data/manifest.json`, and `data/raw/bdbv2026_mobility_data/data/cross-border-movements/README.md`.

Only safe, high-level surveillance context was used: ongoing DRC transmission, reporting/harmonisation issues, incomplete reporting along some mobility routes, and a stale Uganda snapshot. The mobility material is static or historical, rather than a time-aligned national case series, so it is used only to retain uncertainty in Uganda's upper tail. No operational biological, laboratory, clinical, or protocol material was used.

## Anchors and reconciliation

| Country | Anchor date | Confirmed cases | Confirmed deaths | Basis |
|---|---:|---:|---:|---|
| DRC | 2026-08-28 | 5,945 | 2,862 | Metadata's latest original-series pair, matching the daily CSV row |
| Uganda | 2026-07-28 | 20 | 2 | Latest dashboard-derived snapshot |

The DRC metadata gives 28 August as the latest original-series date for both confirmed cases and deaths. Later CSV rows (29-30 August) are fallback extractions with non-coherent cumulative values; the metadata labels fallback changes and identifies values that cannot be a continuation of the original series. They are therefore not used as anchors or increments. The Uganda case series and metadata both end on 28 July; the separate numerical-values snapshot gives two cumulative deaths on that date.

## Recent reported dynamics and hand arithmetic

DRC changes in the coherent daily cumulative series are:

- 2026-08-03 to 2026-08-10: cases `4,449 - 3,874 = 575`; deaths `2,061 - 1,751 = 310`.
- 2026-08-10 to 2026-08-17: cases `5,105 - 4,449 = 656`; deaths `2,420 - 2,061 = 359`.
- 2026-08-17 to 2026-08-24: cases `5,656 - 5,105 = 551`; deaths `2,715 - 2,420 = 295`.
- 2026-08-24 to 2026-08-28: cases `5,945 - 5,656 = 289` in four days, or `289 / 4 = 72.25` reported cases/day; deaths `2,862 - 2,715 = 147` in four days, or `147 / 4 = 36.75` reported deaths/day.

The three complete-week averages are cases `(575 + 656 + 551) / 3 = 594.0` and deaths `(310 + 359 + 295) / 3 = 321.3`. The final four-day observation is lower in daily reported cases, but it is too short and the source notes reporting/completeness constraints; it does not support a firm turning point. I therefore use central DRC new-case increments of 600 for the nine-day first interval, then 570, 560, and 550 for the subsequent weeks: a modest easing from the recent reported level, not an exponential projection.

For DRC deaths, the anchor crude reported ratio is `2,862 / 5,945 = 0.4814`, or 48.1%. Recent same-period reported ratios are `310 / 575 = 53.9%`, `359 / 656 = 54.7%`, `295 / 551 = 53.5%`, and `147 / 289 = 50.9%`. The central future increments use the recent 54% range: `324 / 600 = 54.0%`, `307 / 570 = 53.9%`, `302 / 560 = 53.9%`, and `297 / 550 = 54.0%`. This is a reporting-ratio convention, not a claim about individual prognosis.

Uganda reported its last non-zero confirmed-case increment (one case) on 2026-06-21; every subsequently listed observation through 2026-07-28 remains at 20. Its observed crude ratio is `2 / 20 = 10%`, far too few events for a stable rate. The central path is consequently zero new reported cases and deaths, but the stale anchor (40 days old at the first horizon) and retained cross-border exposure justify non-zero, widening upper tails. At the 90% upper cumulative path, six deaths accompany 49 case additions by +4 (`6 / 49 = 12.2%`), close to the only observed small-count ratio without treating it as precise.

## Forecast construction

- `lo50` and `hi50` are the 25th and 75th percentiles; `lo90` and `hi90` are the 5th and 95th percentiles.
- All increments and totals are non-negative integers. Cumulative values are the anchor plus the running sum of the matching new-count quantile path. For example, DRC case medians are `5,945 + 600 = 6,545`, then `+570 = 7,115`, `+560 = 7,675`, and `+550 = 8,225`.
- DRC bands widen with horizon to reflect variable recent reporting, the malformed/reconciled tail extractions, and documented incomplete surveillance. At every DRC quantile, future deaths are approximately 54% of the corresponding case increments; for example, the 90% upper additions at +4 are `2,916 / 5,400 = 54.0%`.
- Uganda's bands are intentionally asymmetric: a zero median is supported by its last observed series, while non-zero upper bounds avoid treating the old snapshot as proof of no future reported cases. The forecast does not apply a mobility multiplier, correction for missing cases, or a quantitative spillover forecast.

## Self-check

- The CSV header exactly matches the requested schema and has 32 rows: 16 for DRC and 16 for Uganda.
- Every row is a non-negative integer forecast satisfying `lo90 <= lo50 <= median <= hi50 <= hi90`.
- Each cumulative endpoint equals its country anchor plus the running sum of the matching new-count endpoints, and is at least the anchor.
- Cumulative interval widths widen across horizons. New-count upper uncertainty remains non-zero in Uganda despite a zero median.
- DRC central and matched-quantile death increments remain within the data-supported recent reported-ratio range; Uganda is explicitly too thin for a defensible stable CFR estimate.
