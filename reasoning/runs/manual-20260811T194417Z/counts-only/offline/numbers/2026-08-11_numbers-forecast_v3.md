# Four-week reported-numbers forecast — 11 August 2026

## Scope, evidence, and anchors

This offline, counts-only forecast covers reported **confirmed cases** and reported deaths, both as weekly reported increments and cumulative totals. It does not estimate infections, under-ascertainment, spillover, or a curve-shape change. The task identifies the affected countries as DRC and Uganda; Uganda is retained because the supplied numerical snapshot records five local cases, so it is not a recovered-medevac-only situation.

Files read:

* `data/processed/DRC_numerical_data_daily.csv` — national cumulative confirmed cases and deaths.
* `data/processed/DRC_numerical_data_daily_metadata.json` — identifies the processed DRC confirmed-count inputs and gives 9 August 2026 as the latest date for both confirmed cases (4,381) and deaths (2,011).
* `data/processed/uganda/numerical_data_uganda_cases.csv` — Uganda's confirmed-case series through 28 July 2026.
* `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json` — the 28 July Uganda snapshot: 20 confirmed cases, two deaths, 15 imported cases, and five local cases.
* `reasoning/2026-08-11_numbers-forecast_v2.md` and `prior_forecasts/numbers/2026-08-11.csv` — prior forecast artifacts read only for calibration context, not as numerical evidence or as values to copy.

The DRC 7 August record (3,636 cases, 1,551 deaths) is below the complete 5 August record (4,053, 1,850), hence a non-monotonic reporting artifact. I anchor instead on the metadata-confirmed 9 August values, also present in the time series. The anchors are:

| Country | Anchor date | Reported confirmed cases | Reported deaths | Days to +1 / +2 / +3 / +4 |
|---|---:|---:|---:|---|
| DRC | 2026-08-09 | 4,381 | 2,011 | 7 / 14 / 21 / 28 |
| Uganda | 2026-07-28 | 20 | 2 | 19 / 26 / 33 / 40 |

The reporting week-ending is Sunday. The four Sundays on or after the 11 August issue date are 16, 23, and 30 August, and 6 September. `+0` is the anchor date; each cumulative forecast is the anchor plus its running weekly-new total.

## DRC numerical read and forecast

The following direct differences from `DRC_numerical_data_daily.csv` describe the recent reporting pace:

| Period | Case arithmetic | Death arithmetic | Cases per seven days | Deaths per seven days |
|---|---|---|---:|---:|
| 24 Jul–9 Aug (16 days) | `4,381 - 3,075 = 1,306` | `2,011 - 1,354 = 657` | `1,306 × 7 / 16 = 571.4` | `657 × 7 / 16 = 287.4` |
| 25 Jul–9 Aug (15 days) | `4,381 - 3,200 = 1,181` | `2,011 - 1,405 = 606` | `1,181 × 7 / 15 = 551.1` | `606 × 7 / 15 = 282.8` |
| 2–9 Aug (7 days) | `4,381 - 3,802 = 579` | `2,011 - 1,707 = 304` | `579 × 7 / 7 = 579.0` | `304 × 7 / 7 = 304.0` |
| 4–9 Aug (5 days) | `4,381 - 3,973 = 408` | `2,011 - 1,801 = 210` | `408 × 7 / 5 = 571.2` | `210 × 7 / 5 = 294.0` |

The numerical series has batching: on 22 July, cases increased by `2,905 - 2,536 = 369` and deaths by `1,269 - 1,033 = 236` in one day. Along with the 7 August reversal, this supports wide, asymmetric upper intervals rather than treating the series as a smooth daily process. The 551–579 recent seven-day-equivalent case read supports median weekly reported-case increments of 575, 560, 545, and 530. The small deceleration is deliberately modest: the data do not support an abrupt turning point.

For deaths, the observed reported ratios are:

* Anchor CFR: `2,011 / 4,381 = 0.4590 = 45.9%`.
* 2–9 August added-count CFR: `304 / 579 = 0.5250 = 52.5%`.
* 25 July–9 August added-count CFR: `606 / 1,181 = 0.5131 = 51.3%`.
* Forecast central increment CFR: `(295 + 285 + 275 + 265) / (575 + 560 + 545 + 530) = 1,120 / 2,210 = 0.5068 = 50.7%`.

Deaths use this recent reported-count relationship, allowing for aggregate reporting lag without asserting a specific individual-level delay model. The paired +4 lower-90, median, and upper-90 cumulative CFRs are `2,341 / 5,096 = 45.9%`, `3,131 / 6,591 = 47.5%`, and `4,796 / 9,581 = 50.1%`, within the 45.9%–52.5% data-supported read.

## Uganda numerical read and forecast

`numerical_data_uganda_cases.csv` reaches 20 cases on 21 June (`20 - 19 = 1`) and then lists zero new confirmed cases for every daily record from 22 June through 28 July: 37 zero-new observations. The separate 28 July numerical snapshot agrees on 20 confirmed cases and two deaths, with five local cases and zero active contacts. The observed reported CFR is `2 / 20 = 0.100 = 10.0%`.

There is no numerical basis for a positive median of new reported cases or deaths, so both medians remain zero and median cumulative counts stay at their anchors. The 19-day gap between the latest source and the first horizon warrants an uncertainty allowance: one case per week at the 75th percentile and five per week at the 95th percentile. A one-death-per-week 95th-percentile allowance is retained. These are uncertainty allowances for sparse, delayed reported counts, not a central prediction of renewed transmission. The upper-90 +4 endpoints imply `6 / 40 = 15.0%`, which remains compatible with the sparse anchor ratio while the data are too thin to support a defensible death-lag estimate.

## Construction and self-check

For every country, metric, and quantile, cumulative equals anchor plus the running weekly-new totals. For example, DRC +4 median cases are `4,381 + 575 + 560 + 545 + 530 = 6,591`; DRC +4 upper-90 deaths are `2,011 + 540 + 650 + 750 + 845 = 4,796`; Uganda +4 upper-90 cases are `20 + 5 + 5 + 5 + 5 = 40`.

The CSV has the requested 13-column header and 32 data rows (16 per country). All figures are non-negative integers, all rows satisfy `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`, interval widths widen by horizon, and cumulative values do not fall below anchors. This is a forecast of reported counts only, not curve-shape change, spillover, or under-ascertainment.
