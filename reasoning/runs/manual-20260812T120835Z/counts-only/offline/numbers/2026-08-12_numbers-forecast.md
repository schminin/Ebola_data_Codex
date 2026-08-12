# Four-week reported-numbers forecast — 12 August 2026

## Scope and evidence

This offline, counts-only forecast estimates reported confirmed cases and reported deaths at population level. It does not estimate infections, under-ascertainment, spillover, or any curve-shape change. The affected countries in scope are DRC and Uganda, as specified for the ongoing cross-border outbreak; no recovered medevac-only country is added.

Files read for this run:

* `data/processed/DRC_numerical_data_daily.csv` — DRC national cumulative confirmed cases and deaths.
* `data/processed/DRC_numerical_data_daily_metadata.json` — records 10 August 2026 as the latest DRC confirmed-count date and values of 4,449 cases and 2,061 deaths.
* `data/processed/uganda/numerical_data_uganda_cases.csv` — Uganda's dated new and cumulative confirmed-case series through 28 July 2026.
* `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json` — Uganda's 28 July snapshot: 20 confirmed cases and two deaths.
* `reasoning/2026-08-11_numbers-forecast_v3.md` and `prior_forecasts/numbers/2026-08-11.csv` — prior artifacts read for comparison and calibration context only; their forecast values were not copied as current observations.

The reporting week-ending is Sunday. From the 12 August issue date, the horizons are 16 August, 23 August, 30 August, and 6 September. `+0` is the country-specific anchor date; `days_from_anchor` is consequently 6, 13, 20, and 27 for DRC, and 19, 26, 33, and 40 for Uganda.

Anchors used:

| Country | Anchor date | Confirmed cases | Confirmed deaths | Basis |
|---|---:|---:|---:|---|
| DRC | 2026-08-10 | 4,449 | 2,061 | Latest metadata-confirmed row in the DRC cumulative series |
| Uganda | 2026-07-28 | 20 | 2 | Latest Uganda numerical snapshot and matching case series |

The DRC series contains a reporting artifact: 5 August has 4,053 cases and 1,850 deaths, 6 August has a blank death value, and 7 August falls to 3,636 cases and 1,551 deaths before rising to 4,209/1,916 on 8 August. Because the metadata and the series both identify 10 August as the latest endpoint, I use 10 August as the anchor and widen the DRC intervals for revision and batching risk rather than smoothing the downward revision into a biological turning point.

## DRC read, growth arithmetic, and forecast

Recent source-derived rates are:

* 2–10 August cases: `4,449 - 3,802 = 647`; weekly equivalent `647 / 9 × 7 = 503.7`.
* 2–10 August deaths: `2,061 - 1,707 = 354`; weekly equivalent `354 / 9 × 7 = 275.3`.
* 4–10 August cases: `4,449 - 3,973 = 476`; weekly equivalent `476 / 6 × 7 = 555.3`.
* 4–10 August deaths: `2,061 - 1,801 = 260`; weekly equivalent `260 / 6 × 7 = 303.3`.
* 8–10 August cases: `4,449 - 4,209 = 240`; weekly equivalent `240 / 2 × 7 = 840`.
* 8–10 August deaths: `2,061 - 1,916 = 145`; weekly equivalent `145 / 2 × 7 = 507.5`.

The 2–10 and 4–10 August windows suggest roughly 500–555 reported cases and 275–303 reported deaths per seven days. The very short 8–10 August rate is treated as batch-sensitive, consistent with the 7 August reversal, so the central path uses a modest deceleration rather than extrapolating 840/507.5 per week: cases `520, 510, 500, 490`; deaths `285, 280, 275, 270`. The case median total increment is `520 + 510 + 500 + 490 = 2,020`; the death median total increment is `285 + 280 + 275 + 270 = 1,110`.

The observed reported-count CFR reads are:

* Anchor CFR: `2,061 / 4,449 = 0.4633`, or 46.3%.
* 2–10 August added-count CFR: `354 / 647 = 0.5471`, or 54.7%.
* 4–10 August added-count CFR: `260 / 476 = 0.5462`, or 54.6%.
* Central forecast increment CFR: `1,110 / 2,020 = 0.5495`, or 55.0%.

Deaths are projected from this aggregate reported-count relationship, allowing for reporting lag without specifying an individual-level lag. The +4 paired cumulative endpoints give CFRs of approximately 46.6% at the lower 90th endpoint (`2,341 / 5,019`), 47.6% at the lower 50th endpoint (`2,731 / 5,739`), 49.0% at the median (`3,171 / 6,469`), 52.1% at the upper 50th endpoint (`3,961 / 7,599`), and 54.6% at the upper 90th endpoint (`4,991 / 9,149`). These remain within the observed anchor-to-recent-added-count range, allowing rounding.

The 50% and 90% bands widen with horizon and are asymmetric because the reporting curve has batching and a material revision. Cumulative values are formed separately at every reported quantile as anchor plus the running sum of the corresponding weekly-new values; therefore they do not fall below the anchor.

## Uganda read, growth/CFR arithmetic, and forecast

The Uganda case series records 20 cumulative confirmed cases on 21 June after one added case (`20 - 19 = 1`) and then zero new confirmed cases on every dated observation from 22 June through 28 July (37 zero-new observations). The separate 28 July snapshot gives 20 confirmed cases and two deaths. The observed reported CFR is `2 / 20 = 0.100`, or 10.0%.

There is no source-supported positive central weekly increment: medians for new cases and deaths are zero, and median cumulative counts remain at 20 cases and two deaths. The first horizon is 19 days after the last Uganda observation, so the upper bands retain non-zero allowance for delayed or sparse reporting. Case upper-90 weekly allowances are 5, 7, 9, and 11; death upper-90 allowances are 1, 1, 2, and 2. These are uncertainty bounds, not a central prediction of renewed transmission. The data are too thin to estimate a defensible death-lag distribution; the death uncertainty is therefore kept small in absolute terms but non-zero.

At +4, the paired upper-90 cumulative endpoint is 8 deaths over 52 cases, or 15.4%; the median remains 2/20 = 10.0%. This is a deliberately broad sparse-count band around the observed CFR, not an estimate of under-ascertainment.

## Self-check

The output file `forecasts/numbers/2026-08-12.csv` has the requested header and 32 rows: 16 rows for each of DRC and Uganda. All values are non-negative integers, each row is ordered as `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`, and the cumulative rows equal the anchor plus the running sum of their corresponding weekly-new rows. Cumulative interval widths increase by horizon; DRC weekly-new widths also widen, while Uganda's cumulative widths widen as the sparse-count allowances accumulate. This forecasts reported counts only — not curve-shape change, spillover, or under-ascertainment.
