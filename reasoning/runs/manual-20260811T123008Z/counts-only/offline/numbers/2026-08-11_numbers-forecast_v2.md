# Four-week reported-numbers forecast — 11 August 2026

## Scope, evidence, and anchors

This offline, counts-only forecast covers reported **confirmed cases** and reported deaths, with their reported weekly increments. It is not a forecast of infections, under-ascertainment, spillover, or curve-shape change. The task scope identifies the affected countries as DRC and Uganda. Uganda remains in scope because the supplied numerical snapshot records five local cases, a contained-but-not-closed local chain, rather than only a recovered medevac record.

Files read:

* `data/processed/DRC_numerical_data_daily.csv` — national cumulative confirmed cases and deaths.
* `data/processed/DRC_numerical_data_daily_metadata.json` — identifies the input as processed INSP sitrep indicators and records 9 August 2026 as the latest date for both confirmed cases (4,381) and deaths (2,011).
* `data/processed/uganda/numerical_data_uganda_cases.csv` — Uganda confirmed-case series through 28 July 2026.
* `data/processed/uganda/numerical_data_uganda_numerical_values.csv` — Uganda snapshot, including 20 confirmed cases, two deaths, five local cases, zero active contacts, and zero current admissions on 28 July.
* `data/processed/uganda/numerical_data_uganda_metadata.json` — confirms 28 July as the latest dashboard and case-series date.
* `reasoning/2026-08-11_numbers-forecast.md` and `prior_forecasts/numbers/2026-08-11.csv` — supplied prior forecast artifacts, read only for calibration context. They were not numerical source data and no forecast values were copied.

The DRC row dated 7 August (3,636 cases and 1,551 deaths) is lower than the complete 5 August row (4,053 and 1,850), so it is a non-monotonic reporting/source artifact and is not used as an anchor. The following values are monotonic: 8 August (4,209, 1,916) and 9 August (4,381, 2,011). The metadata independently confirms the latter as the latest value for both fields. The anchors are therefore:

| Country | Anchor date | Reported confirmed cases | Reported deaths | +1 / +2 / +3 / +4 days from anchor |
|---|---:|---:|---:|---|
| DRC | 2026-08-09 | 4,381 | 2,011 | 7 / 14 / 21 / 28 |
| Uganda | 2026-07-28 | 20 | 2 | 19 / 26 / 33 / 40 |

The reporting week ends Sunday. The four Sundays on or after the 11 August issue date are 16, 23, and 30 August and 6 September. `+0` is each country's anchor date; cumulative values equal the anchor plus the running sum of the corresponding weekly-new quantile.

## DRC numerical read and forecast

The following differences are directly from `DRC_numerical_data_daily.csv` (cases, then deaths):

| Period | Case arithmetic | Death arithmetic | Cases per seven days | Deaths per seven days |
|---|---|---|---:|---:|
| 24 Jul–9 Aug (16 days) | `4,381 - 3,075 = 1,306` | `2,011 - 1,354 = 657` | `1,306 × 7 / 16 = 571.4` | `657 × 7 / 16 = 287.4` |
| 25 Jul–9 Aug (15 days) | `4,381 - 3,200 = 1,181` | `2,011 - 1,405 = 606` | `1,181 × 7 / 15 = 551.1` | `606 × 7 / 15 = 282.8` |
| 2–9 Aug (7 days) | `4,381 - 3,802 = 579` | `2,011 - 1,707 = 304` | `579 × 7 / 7 = 579.0` | `304 × 7 / 7 = 304.0` |
| 4–9 Aug (5 days) | `4,381 - 3,973 = 408` | `2,011 - 1,801 = 210` | `408 × 7 / 5 = 571.2` | `210 × 7 / 5 = 294.0` |

The series contains sizeable reporting artifacts, including the 22 July single-day increase of `2,905 - 2,536 = 369` cases and `1,269 - 1,033 = 236` deaths, as well as the invalid 7 August decrease. Recent seven-day-equivalent reports otherwise center around 551–579 cases and 283–304 deaths. The central weekly reported-case increments are 580, 560, 540, and 520, with deaths of 300, 290, 280, and 270: a slight deceleration, but no unsupported abrupt turning point. The widening asymmetric upper tails accommodate visible batching, backlog, and reporting-date effects.

Reported CFR calculations are:

* Anchor: `2,011 / 4,381 = 0.4590 = 45.9%`.
* 2–9 August added counts: `304 / 579 = 0.5250 = 52.5%`.
* 25 July–9 August added counts: `606 / 1,181 = 0.5131 = 51.3%`.
* Central four-week increment: `(300 + 290 + 280 + 270) / (580 + 560 + 540 + 520) = 1,140 / 2,200 = 0.5182 = 51.8%`.

The central death forecast uses this recent reporting relationship without claiming an individual-level delay model. At +4, paired cumulative lower-90, median, and upper-90 endpoints have reported CFRs `2,351 / 5,111 = 46.0%`, `3,151 / 6,581 = 47.9%`, and `4,836 / 9,621 = 50.3%`; all are within the source-supported 45.9%–52.5% read.

## Uganda numerical read and forecast

`numerical_data_uganda_cases.csv` reaches 20 cases on 21 June (`20 - 19 = 1`) and then shows zero new confirmed cases in every listed daily record from 22 June through 28 July: 37 zero-new observations. The independent 28 July numerical snapshot agrees on 20 confirmed cases and reports two deaths, 18 recoveries, zero current admissions, zero active contacts, 15 imported cases, and five local cases. Its observed reported CFR is `2 / 20 = 0.10 = 10.0%`.

There is no numerical basis for a positive median of new reported cases or deaths. Both medians therefore remain zero and cumulative medians remain at the anchors. Since the last source date is 19 days before the first horizon, the case uncertainty retains a 50% upper allowance of one report per horizon. A one-death-per-horizon 90% reporting tail is retained; its paired 90% case allowance is five reports per horizon, so the paired high endpoints are 3/25 = 12.0%, 4/30 = 13.3%, 5/35 = 14.3%, and 6/40 = 15.0% CFR. This is compatible with the sparse source estimate: for 2 deaths in 20 cases, a hand-calculated 90% Wilson interval is `(0.10 + 1.645²/(2×20) ± 1.645×sqrt(0.10×0.90/20 + 1.645²/(4×20²))) / (1 + 1.645²/20) = 0.034 to 0.262` (3.4%–26.2%). The data are too thin for a defensible death-lag model. These are uncertainty allowances rather than a central prediction of renewed transmission.

## Construction and self-check

For every country, metric, and quantile, cumulative equals its anchor plus the running weekly-new totals. Examples: DRC +4 median cases are `4,381 + 580 + 560 + 540 + 520 = 6,581`; DRC +4 upper-90 deaths are `2,011 + 550 + 660 + 760 + 855 = 4,836`; Uganda +4 upper-90 cases are `20 + 5 + 5 + 5 + 5 = 40`.

The CSV has the requested 13-column header and 32 data rows (16 per country). Values are non-negative integers and every row satisfies `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`. Cumulative forecasts are no less than their anchors, interval widths widen with horizon, and the DRC paired cumulative case/death outcomes preserve a CFR within the source-derived range. This forecasts reported counts only, not changes in curve shape, spillover, or under-ascertainment.

The required base reasoning filename is occupied by a read-only mounted prior; this run's reasoning is therefore saved with the `_v2` suffix.
