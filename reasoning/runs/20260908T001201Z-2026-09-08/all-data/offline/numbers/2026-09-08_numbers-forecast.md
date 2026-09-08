# Four-week reported-count forecast: 2026-09-08

## Scope and frame

This offline forecast is for **reported, confirmed** case and death counts only. It estimates weekly new reports and cumulative reported counts; it does not estimate infections, under-ascertainment, mechanisms of transmission, spillover, or intervention effects.

The run context fixes the forecast date at 2026-09-08, issue time at 2026-09-08T00:39:10Z, source commit at `79d81d2ebb870673624d6aebb4733bad9988cfda`, and task at `numbers`. The affected-country set stipulated for this run is **DRC and Uganda**. The mounted 1 September forecast uses the Sunday sequence 6, 13, 20 and 27 September, confirming the project reporting-week convention; the next Sunday endings on or after this forecast date are therefore 2026-09-13, 2026-09-20, 2026-09-27 and 2026-10-04. `+0` is each country's anchor date.

## Sources read and safe use

Numerical sources read:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`.
- Calibration-only prior: `reasoning/2026-09-01_numbers-forecast_v2.md` and `prior_forecasts/numbers/2026-09-01.csv`. These were compared for prior framing only and not copied.

High-level population-health context read:

- `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`.
- `data/web_research/acceptance_summary.json`, `data/web_research/effectiveness_summary.json`, `data/web_research/other_findings_summary.json`, and `data/web_research/flexible_summary.json`.
- `data/processed/README_bdbv2026_mobility_data.md`, `data/raw/bdbv2026_mobility_data/manifest.json`, and `data/raw/bdbv2026_mobility_data/data/cross-border-movements/README.md`.

Only high-level findings were used. The recent spread summary records new active DRC health zones through 5 September; the context, acceptance and effectiveness summaries document incomplete reporting, constrained response capacity and access/community uncertainty. Those findings widen DRC uncertainty and do not justify a turning point. Uganda's snapshot is stale, while the mobility README is explicitly a static, incomplete passenger snapshot rather than a case time series; it is not converted into a count multiplier. No operational biological, laboratory, clinical, or protocol information was used.

## Anchors and reconciliation

| Country | Anchor date | Confirmed cases | Confirmed deaths | Basis |
|---|---:|---:|---:|---|
| DRC | 2026-09-05 | 6,604 | 3,175 | Latest paired national values in the daily CSV; metadata gives the same latest date and values. |
| Uganda | 2026-07-28 | 20 | 2 | Latest dashboard-derived cases series and numerical-values snapshot; metadata gives the same case-series end and 20 cases. |

The DRC anchor is used as published. Uganda's last numerical snapshot is 42 days old on the forecast date and 47 days old at the first horizon, so its central forecast remains at zero new reports but its upper tails are deliberately wide.

## Recent reported dynamics and hand arithmetic

The DRC daily series supplies these consecutive seven-day comparisons (the source is daily; the forecast horizons themselves use the Sunday convention above):

- 2026-08-03 to 2026-08-10: cases `4,449 - 3,874 = 575`; deaths `2,061 - 1,751 = 310`.
- 2026-08-10 to 2026-08-17: cases `5,105 - 4,449 = 656`; deaths `2,420 - 2,061 = 359`.
- 2026-08-17 to 2026-08-24: cases `5,656 - 5,105 = 551`; deaths `2,715 - 2,420 = 295`.
- 2026-08-24 to 2026-08-31: cases `6,186 - 5,656 = 530`; deaths `3,007 - 2,715 = 292`.
- 2026-08-31 to 2026-09-05: cases `6,604 - 6,186 = 418` in five days, or `418 / 5 = 83.6` reports/day and `83.6 * 7 = 585.2` reports/week; deaths `3,175 - 3,007 = 168` in five days, or `168 / 5 = 33.6` reports/day and `33.6 * 7 = 235.2` reports/week.

The four full seven-day case changes have mean `(575 + 656 + 551 + 530) / 4 = 578`. The latest five-day case pace is higher at 585.2 per seven days. With active geographic extension and reporting/access uncertainty, neither series supports a central decline. The DRC central case increments are therefore 670 for the first, eight-day, anchor-to-Sunday interval (`83.6 * 8 = 668.8`, rounded to 670), then 600, 610 and 620 for the following seven-day periods.

For DRC reported deaths, the full-week increment ratios are `310 / 575 = 53.9%`, `359 / 656 = 54.7%`, `295 / 551 = 53.5%`, and `292 / 530 = 55.1%`. Their pooled value is `(310 + 359 + 295 + 292) / (575 + 656 + 551 + 530) = 1,256 / 2,312 = 54.3%`. The most recent five-day ratio is `168 / 418 = 40.2%`, plausibly right-truncated relative to the current cases; deaths are lagged rather than treated as a same-day outcome. A conservative 53% reported increment ratio, within the completed-week band, gives central deaths `355 / 670 = 53.0%`, `318 / 600 = 53.0%`, `323 / 610 = 53.0%`, and `329 / 620 = 53.1%`. The anchor reported cumulative ratio is `3,175 / 6,604 = 48.1%` and the +4 median cumulative increment ratio is `(4,500 - 3,175) / (9,104 - 6,604) = 1,325 / 2,500 = 53.0%`.

Uganda's last non-zero new report is one case on 2026-06-21; each listed observation from 2026-06-22 through the 2026-07-28 anchor remains at 20. Its only aggregate reported ratio is `2 / 20 = 10%`, too few events for a precise rate. Hence the median is zero weekly new reports. The +4 paired 90% upper cumulative additions are 72 cases and 8 deaths, or `8 / 72 = 11.1%`, kept close to the only observed aggregate ratio without implying certainty of zero reports.

## Forecast construction and checks

- `lo50`/`hi50` are 25th/75th percentiles; `lo90`/`hi90` are 5th/95th percentiles. All are non-negative integers and meet `lo90 <= lo50 <= median <= hi50 <= hi90`.
- Cumulative rows are exactly the anchor plus the running sum of the matching new-row quantile. For example DRC median cases are `6,604 + 670 = 7,274`, then `+600 = 7,874`, `+610 = 8,484`, and `+620 = 9,104`.
- DRC's +4 matched 90% upper increments are cases `1,050 + 1,200 + 1,450 + 1,750 = 5,450` and deaths `557 + 636 + 769 + 928 = 2,890`; `2,890 / 5,450 = 53.0%`, inside the completed-week reported-ratio band.
- Uganda's cumulative uncertainty widens with horizon despite a zero median. Integer-valued weekly death bounds can tie at low counts, but the cumulative bands widen at every horizon. Its +4 90% upper paired ratio remains 11.1% as above.
- The CSV has the requested header and 32 rows: 16 for DRC and 16 for Uganda. It contains four rows for each country/metric/type combination, and all cumulative values are at least their anchors.
