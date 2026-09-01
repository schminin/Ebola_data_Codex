# Four-week reported-count forecast: 2026-09-01

## Scope and frame

This offline forecast concerns **reported, confirmed cumulative cases and deaths**, plus the associated weekly new reported counts. It does not estimate infections, under-ascertainment, spillover, intervention effects, or curve-shape change. The run context fixes the forecast date at 2026-09-01, issue time at 2026-09-01T16:01:42Z, source commit at `db1d6c81512cfb49f3f95bc5558c64430c33bd41`, and task at `numbers`.

The affected-country set specified for this run is **DRC and Uganda**. Sunday is the weekly reporting ending: the four Sunday horizons on or after the forecast date are 2026-09-06, 2026-09-13, 2026-09-20, and 2026-09-27. `+0` is the country anchor date.

## Sources read and safe use

Numerical sources actually read:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`.
- Calibration-only prior: the mounted exact-date `reasoning/2026-09-01_numbers-forecast.md` and `prior_forecasts/numbers/2026-09-01.csv`, read before preparing this new version and not copied.

High-level population-health context actually read:

- `data/spread-summaries/spread_summary.json`, `data/context-summaries/context_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`.
- `data/web_research/acceptance_summary.json`, `data/web_research/effectiveness_summary.json`, `data/web_research/other_findings_summary.json`, and `data/web_research/flexible_summary.json`.
- `data/processed/README_bdbv2026_mobility_data.md`, `data/raw/bdbv2026_mobility_data/manifest.json`, and `data/raw/bdbv2026_mobility_data/data/cross-border-movements/README.md`.

Only high-level findings were used: active DRC health zones, incomplete/variable follow-up and reporting, constrained response capacity, and the stale Uganda snapshot. The mobility sources are static or historical and not a time-aligned national case series; they were not converted into a case multiplier or a spillover forecast. No operational biological, laboratory, clinical, or protocol material was used.

## Anchors and reconciliation

| Country | Anchor date | Confirmed cases | Confirmed deaths | Basis |
|---|---:|---:|---:|---|
| DRC | 2026-08-30 | 6,100 | 2,950 | Latest pair in the national daily CSV; metadata identifies both as latest original-series values. |
| Uganda | 2026-07-28 | 20 | 2 | Latest dashboard-derived case-series and numerical-values snapshot. |

The DRC metadata reports `latest_date: 2026-08-30`, `latest_value: 6100` for confirmed cases and `latest_value: 2950` for confirmed deaths. The corresponding daily CSV row carries the same pair, so no cross-source reconciliation adjustment is needed. The Uganda metadata gives a 28 July case-series end and 20 cumulative confirmed cases; the 28 July numerical-values row supplies the matching two cumulative deaths. The Uganda anchor is 40 days old at the first horizon, so its uncertainty is deliberately asymmetric.

## Recent reported dynamics and hand arithmetic

For DRC, the current coherent daily series gives these reported changes:

- 2026-08-03 to 2026-08-10: cases `4,449 - 3,874 = 575`; deaths `2,061 - 1,751 = 310`.
- 2026-08-10 to 2026-08-17: cases `5,105 - 4,449 = 656`; deaths `2,420 - 2,061 = 359`.
- 2026-08-17 to 2026-08-24: cases `5,656 - 5,105 = 551`; deaths `2,715 - 2,420 = 295`.
- 2026-08-24 to 2026-08-30: cases `6,100 - 5,656 = 444` in six days, or `444 / 6 = 74.0` reported cases/day; deaths `2,950 - 2,715 = 235` in six days, or `235 / 6 = 39.17` reported deaths/day.

The three complete-week means are cases `(575 + 656 + 551) / 3 = 594.0` and deaths `(310 + 359 + 295) / 3 = 321.3`. The current six-day pace translates to `74.0 × 7 = 518` cases/week, below that three-week mean but not sufficiently sustained to support a sharp turning point. Central weekly new reported cases are therefore 540, 530, 520, and 510: a modest easing bracketed by the 518-equivalent current pace and recent complete weeks. The high intervals expand because the context source records newly active health zones, incomplete follow-up, reporting gaps, response constraints, and variable reporting.

The anchor crude reported ratio is `2,950 / 6,100 = 0.4836`, or 48.4%. Recent same-period reported ratios are `310 / 575 = 53.9%`, `359 / 656 = 54.7%`, `295 / 551 = 53.5%`, and `235 / 444 = 52.9%`. A 53.5% reported death-to-case increment ratio is used for the DRC central path: `289 / 540 = 53.5%`, `284 / 530 = 53.6%`, `278 / 520 = 53.5%`, and `273 / 510 = 53.5%`. This is a timing-aware reported-count convention, not an individual-level prognosis estimate.

Uganda's last non-zero new confirmed case is one on 2026-06-21; every listed observation from 2026-06-22 through 2026-07-28 remains at 20. Its observed anchor ratio is `2 / 20 = 10%`, which is too few events to estimate a precise rate. The median is consequently zero weekly new reports. To avoid treating an old snapshot as evidence of certain zero future reporting, the 90% upper cumulative additions are 7, 17, 31, and 49 cases and 1, 2, 4, and 6 deaths; at +4 this paired upper-tail ratio is `6 / 49 = 12.2%`, close to the observed small-count ratio but explicitly uncertain.

## Forecast construction and self-check

- `lo50`/`hi50` are the 25th/75th percentiles and `lo90`/`hi90` are the 5th/95th percentiles. Every bound is a non-negative integer and satisfies `lo90 <= lo50 <= median <= hi50 <= hi90`.
- Cumulative values equal the anchor plus the running sum of their matching new-count quantile path. For example, DRC median cases are `6,100 + 540 = 6,640`, then `+530 = 7,170`, `+520 = 7,690`, and `+510 = 8,200`.
- DRC matched-quantile death increments apply approximately 53.5% of the respective case increments; at +4 the 90% upper additions are `2,701 / 5,050 = 53.5%`. The central and matched intervals therefore remain within the recent reported-ratio band.
- The Uganda median remains zero while its upper bounds increase with horizon. Its data are too thin and stale for a defensible stable CFR estimate; the outer paired tail is kept near the only observed aggregate ratio.
- The CSV has the exact requested header and 32 rows: 16 each for DRC and Uganda. Cumulative values are at least their anchors, cumulative widths widen with horizon, and the increment uncertainty does not collapse to zero in Uganda's upper tail.
