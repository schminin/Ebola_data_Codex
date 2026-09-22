# Four-week reported-count forecast: 2026-09-22

## Scope and frame

This offline forecast covers reported, confirmed cases and deaths only. It is a population-level count forecast; it does not estimate infections, under-ascertainment, spillover, intervention effects, or a change in epidemic curve shape. The run context fixes `forecast_date` at 2026-09-22, issue time at 2026-09-22T00:29:23Z, source commit at `5d8c5f60beb980063a5fc21c652e4582461adfe0`, task `numbers`, and setting `offline/all-data`.

The affected-country set is DRC and Uganda, as stipulated by the run context. DRC transmission is active in the repository's latest spread summary. Uganda is retained as a contained-but-not-closed cross-border chain despite its stale numerical snapshot and zero recent new reports. The repository convention is Sunday reporting week-endings. From 2026-09-22, the horizons are 2026-09-27, 2026-10-04, 2026-10-11, and 2026-10-18. `+0` is each country's anchor date.

## Sources read and safe use

Numerical sources:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`.
- Prior calibration only: `reasoning/2026-09-15_numbers-forecast.md` and `prior_forecasts/numbers/2026-09-15.csv`.

Population-health context:

- `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`.
- `data/web_research/acceptance_summary.json`, `data/web_research/effectiveness_summary.json`, `data/web_research/other_findings_summary.json`, and `data/web_research/flexible_summary.json`.
- `data/processed/README_bdbv2026_mobility_data.md`, `data/raw/bdbv2026_mobility_data/manifest.json`, and `data/raw/bdbv2026_mobility_data/data/cross-border-movements/README.md`.

The latest spread-summary entries through 19 September record ongoing confirmed cases in multiple DRC health zones, supporting continued active reporting rather than a forced turning point. The latest context-summary entry read for 18 September describes constrained case-management capacity in Tshopo; the broader summaries also document surveillance, access, and community-acceptance limitations. These findings widen uncertainty but do not provide a defensible numerical multiplier. The mobility material is a static, sparse passenger snapshot for seven points of entry, not a case time series, so it was not converted into case or death counts. Operational biological, laboratory, and clinical material was not used.

## Anchors and reconciliation

| Country | Anchor date | Confirmed cases | Confirmed deaths | Basis |
|---|---:|---:|---:|---|
| DRC | 2026-09-19 | 7,672 | 3,699 | Latest paired national values in the DRC daily CSV; the metadata records the same latest date and values. |
| Uganda | 2026-07-28 | 20 | 2 | Latest available repository dashboard-derived cases series and numerical-values snapshot; metadata gives the same series end and cumulative cases. |

The DRC series is the national confirmed-count series sourced from INSP situation reports and is preferred over aggregators. Uganda has no newer numerical file in the repository: the cases series ends on 28 July, and the metadata labels the snapshot as of that date. No omitted current data were reconstructed.

## Recent dynamics and hand arithmetic

For DRC, the latest four complete seven-day differences in the daily cumulative series are:

- 22 to 29 August: cases `6041 - 5514 = 527`; deaths `2911 - 2642 = 269`.
- 29 August to 5 September: cases `6604 - 6041 = 563`; deaths `3175 - 2911 = 264`.
- 5 to 12 September: cases `7200 - 6604 = 596`; deaths `3475 - 3175 = 300`.
- 12 to 19 September: cases `7672 - 7200 = 472`; deaths `3699 - 3475 = 224`.

The case mean is `(527 + 563 + 596 + 472) / 4 = 2158 / 4 = 539.5` reported cases per seven days. The death mean is `(269 + 264 + 300 + 224) / 4 = 1057 / 4 = 264.25` per seven days. The pooled reported death-to-case increment ratio is `1057 / 2158 = 0.490 = 49.0%`; the four observed ratios are `269/527 = 51.0%`, `264/563 = 46.9%`, `300/596 = 50.3%`, and `224/472 = 47.5%`. The anchor cumulative ratio is `3699 / 7672 = 48.2%`.

The first horizon spans eight days from 19 to 27 September. A robust weekly case level near the recent mean would scale to roughly `539.5 x 8/7 = 616.6`; the central first increment is rounded to 600 after allowing for the latest lower 472-case week. The following central weekly increments are 550, 560, and 570 cases: a flat-to-slightly-up path consistent with continued activity in the latest spread summary, without assuming acceleration. Death central increments use the data-estimated 49% ratio: `600 x 0.49 = 294`, `550 x 0.49 = 269.5` rounded to 270, `560 x 0.49 = 274.4` rounded to 274, and `570 x 0.49 = 279.3` rounded to 279.

The DRC 90% bands are intentionally wide because active geographic spread, reporting completeness, delayed or uneven reporting, and the latest health-system constraint make the count curve noisy. The death bands preserve the recent reported-increment ratio approximately: at +4 the lower and upper 90% increment ratios are `57/120 = 47.5%` and `850/1700 = 50.0%`; across all four horizons the central cumulative increment ratio is `1117/2280 = 49.0%`.

For Uganda, the cases CSV records the last non-zero new report as 1 case on 21 June and zero new reports on every listed date through 28 July. The numerical-values snapshot at the same anchor has 20 cumulative confirmed cases, 2 cumulative deaths, zero current admissions, and zero active contacts under follow-up. Thus the central path is zero new reports. The only observed aggregate death ratio is `2/20 = 10%`, too sparse for a precise estimate. The upper case tails widen with the 56-day-old snapshot and cross-border context; the +4 upper 90% additions are 55 cases and 6 deaths, giving `6/55 = 10.9%`, close to the observed 10% ratio. The mobility README describes only a static, incomplete passenger snapshot and was not used to create a deterministic uplift.

## Forecast construction and self-check

- `lo50` and `hi50` represent the 25th and 75th percentiles; `lo90` and `hi90` represent the 5th and 95th percentiles. All output values are non-negative integers and were ordered as `lo90 <= lo50 <= median <= hi50 <= hi90`.
- Cumulative rows equal the anchor plus the running sum of the matching new-row quantiles. For example, DRC median cases are `7672 + 600 = 8272`, then `+550 = 8822`, `+560 = 9382`, and `+570 = 9952`; DRC median deaths are `3699 + 294 = 3993`, then `+270 = 4263`, `+274 = 4537`, and `+279 = 4816`.
- DRC cumulative 90% interval widths widen at each horizon for cases (`890, 2000, 3350, 4930`) and deaths (`435, 995, 1683, 2476`). Uganda upper tails widen at every horizon despite zero central incidence; they do not collapse to zero.
- The CSV contains 32 rows: 16 for DRC and 16 for Uganda, with four horizons for each country/metric/type combination. The requested header and field domains are used.
- The Uganda case and death forecasts are explicitly thin-data forecasts. The DRC reported-death path uses contemporaneous cumulative reported increments because the available aggregate files do not expose a usable case-to-death lag series; no clinical lag assumptions were imported.

