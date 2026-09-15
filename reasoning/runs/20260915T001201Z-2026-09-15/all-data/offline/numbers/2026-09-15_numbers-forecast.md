# Four-week reported-count forecast: 2026-09-15

## Scope and frame

This offline forecast is for **reported, confirmed** case and death counts only. It estimates weekly new reports and cumulative reported counts; it does not estimate infections, under-ascertainment, curve-shape changes, spillover, or intervention effects.

The run context fixes `forecast_date` at 2026-09-15, issue time at 2026-09-15T00:49:06Z, source commit at `5f29e89228320ed3229b0a017fb1fe86389ee8e5`, task at `numbers`, and setting at offline/all-data. The affected-country set stipulated for the run is **DRC and Uganda**. The prior 2026-09-08 forecast is calibration-only and was not copied.

The project convention is Sunday reporting week-endings (also shown by the prior forecast). The next Sundays on or after the forecast date are 2026-09-20, 2026-09-27, 2026-10-04 and 2026-10-11. `+0` is the country anchor date.

## Sources read and safe use

Numerical sources read:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`.
- Calibration-only prior: `reasoning/2026-09-08_numbers-forecast.md` and `prior_forecasts/numbers/2026-09-08.csv`.

High-level population-health context read:

- `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`.
- `data/web_research/acceptance_summary.json`, `data/web_research/effectiveness_summary.json`, `data/web_research/other_findings_summary.json`, and `data/web_research/flexible_summary.json`.
- `data/processed/README_bdbv2026_mobility_data.md`, `data/raw/bdbv2026_mobility_data/manifest.json`, and `data/raw/bdbv2026_mobility_data/data/cross-border-movements/README.md`.

Only safe, high-level population-health findings influenced the forecast. The DRC spread summary records active health zones with reports through 12 September and a newly affected province on 10 September. The context and web summaries record incomplete surveillance entry, community/access constraints, and recent response interruptions; these support wide DRC bands and do not support a central turning point. The Uganda numerical snapshot is stale. The mobility README describes a static, incomplete border-passenger snapshot rather than a case time series, so it is not transformed into a count multiplier. No operational biological, laboratory, or clinical material was used.

## Anchors and reconciliation

| Country | Anchor date | Confirmed cases | Confirmed deaths | Basis |
|---|---:|---:|---:|---|
| DRC | 2026-09-12 | 7,200 | 3,475 | Latest paired national values in the DRC daily CSV; the metadata identifies the same fallback value and date. |
| Uganda | 2026-07-28 | 20 | 2 | Latest dashboard-derived cases series and numerical-values snapshot; metadata identifies the same series end and cumulative cases. |

The DRC source is an INSP-based national confirmed-count series and takes precedence over aggregate summaries. The Uganda anchor is 49 days old on the forecast date and 54 days old at the first horizon. Its central forecast is therefore zero new reports, but the upper tails widen materially rather than treating the stale snapshot as evidence of no possible reports.

## Recent reported dynamics and hand arithmetic

The DRC series gives these consecutive seven-day changes:

- 2026-08-03 to 2026-08-10: cases `4,449 - 3,874 = 575`; deaths `2,061 - 1,751 = 310`.
- 2026-08-10 to 2026-08-17: cases `5,105 - 4,449 = 656`; deaths `2,420 - 2,061 = 359`.
- 2026-08-17 to 2026-08-24: cases `5,656 - 5,105 = 551`; deaths `2,715 - 2,420 = 295`.
- 2026-08-24 to 2026-08-31: cases `6,186 - 5,656 = 530`; deaths `3,007 - 2,715 = 292`.
- 2026-08-31 to 2026-09-07: cases `6,757 - 6,186 = 571`; deaths `3,267 - 3,007 = 260`.
- 2026-09-07 to 2026-09-12: cases `7,200 - 6,757 = 443` in five days, or `443 / 5 = 88.6` reports/day and `88.6 * 7 = 620.2` reports/week; deaths `3,475 - 3,267 = 208` in five days, or `208 / 5 = 41.6` reports/day and `41.6 * 7 = 291.2` reports/week.

The five completed weekly case increments average `(575 + 656 + 551 + 530 + 571) / 5 = 2,883 / 5 = 576.6`. The latest incomplete-week pace is 620.2 per seven days. Continued reported activity and the qualitative record do not support imposing a decline. The central case increments are therefore 710 for the first, eight-day, anchor-to-Sunday interval (`88.6 * 8 = 708.8`, rounded to 710), then 640, 650 and 660 for the following seven-day periods. These are modestly above recent observed weekly reporting, not an assumed acceleration.

For DRC reported deaths, the completed-week increment ratios are `310 / 575 = 53.9%`, `359 / 656 = 54.7%`, `295 / 551 = 53.5%`, `292 / 530 = 55.1%`, and `260 / 571 = 45.5%`. Their pooled value is `(310 + 359 + 295 + 292 + 260) / (575 + 656 + 551 + 530 + 571) = 1,516 / 2,883 = 52.6%`. The most recent five-day ratio is `208 / 443 = 47.0%`, which may be right-truncated relative to the corresponding case reports. A 51% central reported-increment ratio, inside the completed-week range, gives central deaths `362 / 710 = 51.0%`, `326 / 640 = 50.9%`, `332 / 650 = 51.1%`, and `337 / 660 = 51.1%`. The anchor cumulative ratio is `3,475 / 7,200 = 48.3%`, while the +4 median increment ratio is `(4,832 - 3,475) / (9,860 - 7,200) = 1,357 / 2,660 = 51.0%`.

Uganda's last non-zero listed new report is one case on 2026-06-21; each listed observation from 2026-06-22 through the 2026-07-28 anchor remains at 20. The same snapshot has 20 cumulative confirmed cases, 2 cumulative deaths, zero current admissions, and zero active contacts under follow-up. Its only aggregate reported death ratio is `2 / 20 = 10%`, too few events to estimate a precise rate. The central forecast is zero weekly new reports. The +4 paired 90% upper cumulative additions are 90 cases and 10 deaths, or `10 / 90 = 11.1%`, kept close to that observed aggregate ratio while recognizing the exceptionally stale data.

## Forecast construction and checks

- `lo50`/`hi50` are 25th/75th percentiles; `lo90`/`hi90` are 5th/95th percentiles. Every value is a non-negative integer and satisfies `lo90 <= lo50 <= median <= hi50 <= hi90`.
- Cumulative rows are exactly the anchor plus the running sum of the matching new-row quantile. For example DRC median cases are `7,200 + 710 = 7,910`, then `+640 = 8,550`, `+650 = 9,200`, and `+660 = 9,860`.
- DRC's +4 matched 90% upper increments are cases `1,110 + 1,290 + 1,540 + 1,850 = 5,790` and deaths `566 + 658 + 785 + 944 = 2,953`; `2,953 / 5,790 = 51.0%`, inside the recent data-supported reported-increment band.
- Cumulative interval widths widen at every horizon for both countries. Uganda's low bounds and medians tie at zero because of its stale zero-incidence central path, but its upper bands widen at every horizon and do not collapse to zero.
- The CSV has the requested header and 32 rows: 16 for DRC and 16 for Uganda. It has four rows for each country/metric/type combination; all cumulative values are at least their country anchor.
