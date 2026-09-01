# Four-week reported-numbers forecast — 1 September 2026

## Scope, evidence, and anchors

This offline, counts-only forecast is for population-level **reported confirmed cases and reported deaths**. It forecasts reported counts only, not infections, under-ascertainment, spillover, or curve-shape change. The run brief identifies the currently affected countries as DRC and Uganda; both are included and no medevac-only country is included.

Files read from this repository:

* `data/processed/DRC_numerical_data_daily.csv` — DRC dated national cumulative confirmed case and death series, including values through 30 August.
* `data/processed/DRC_numerical_data_daily_metadata.json` — identifies the structured case and death series as current through 28 August with 5,945 cases and 2,862 deaths, and labels the 29--30 August entries as INSP fallbacks.
* `data/processed/uganda/numerical_data_uganda_cases.csv` — Uganda's dated reported confirmed-case series through 28 July.
* `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json` — matching 28 July snapshot of 20 confirmed cases and two deaths.
* `reasoning/2026-08-25_numbers-forecast.md` and `prior_forecasts/numbers/2026-08-25.csv` — prior companion artifacts consulted for calibration comparison only; no observation or current forecast value was copied from them.

The DRC metadata is the governing reliability check: its structured case and death sources both end on 28 August at 5,945 and 2,862. The later combined-file entries are 2,911 cases/61 deaths on 29 August and 39 cases/44 deaths on 30 August; the metadata labels the latter an INSP fallback and these values conflict with the monotonic structured series. They are therefore excluded as non-comparable fallback artifacts. The anchors are consequently the matching 28 August structured values.

| Country | Anchor date | Confirmed-case anchor | Confirmed-death anchor | Basis |
|---|---|---:|---:|---|
| DRC | 2026-08-28 | 5,945 | 2,862 | Latest reliable matching structured-series endpoints |
| Uganda | 2026-07-28 | 20 | 2 | Latest numerical snapshot; case series agrees |

The run date is Tuesday, 1 September 2026. The reporting week end is Sunday, as evidenced by the preceding companion forecast's Sunday endpoints. The four next Sunday endpoints are 6, 13, 20, and 27 September; they are 9, 16, 23, and 30 days after the DRC anchor, and 40, 47, 54, and 61 days after the Uganda anchor. `+0` is each anchor date.

## DRC recent-count read and arithmetic

The usable recent DRC values are 5,105 cases/2,420 deaths (17 August), 5,375/2,557 (20 August), 5,656/2,715 (24 August), 5,794/2,786 (26 August), and 5,945/2,862 (28 August). The direct reported-count readings are:

* 20--28 August cases: `5,945 - 5,375 = 570` in eight days, or `570 / 8 x 7 = 498.8` cases/week.
* 20--28 August deaths: `2,862 - 2,557 = 305` in eight days, or `305 / 8 x 7 = 266.9` deaths/week.
* 24--28 August cases: `5,945 - 5,656 = 289` in four days, or `289 / 4 x 7 = 505.8` cases/week.
* 24--28 August deaths: `2,862 - 2,715 = 147` in four days, or `147 / 4 x 7 = 257.3` deaths/week.
* 17--28 August cases: `5,945 - 5,105 = 840` in 11 days, or `840 / 11 x 7 = 534.5` cases/week.
* 17--28 August deaths: `2,862 - 2,420 = 442` in 11 days, or `442 / 11 x 7 = 281.3` deaths/week.

These compatible readings support central weekly-new paths with only a small taper: cases `505, 500, 495, 490`; deaths `265, 262, 259, 256`. Case cumulative arithmetic is `5,945 + 505 = 6,450`, then `+500 = 6,950`, `+495 = 7,445`, and `+490 = 7,935`. Death cumulative arithmetic is `2,862 + 265 = 3,127`, then `+262 = 3,389`, `+259 = 3,648`, and `+256 = 3,904`.

The data-derived reported-count CFR checks are:

* 28 August anchor: `2,862 / 5,945 = 0.4814`, or 48.1%.
* 20--28 August added counts: `305 / 570 = 0.5351`, or 53.5%.
* 24--28 August added counts: `147 / 289 = 0.5087`, or 50.9%.
* 17--28 August added counts: `442 / 840 = 0.5262`, or 52.6%.
* Central forecast increment: `(265 + 262 + 259 + 256) / (505 + 500 + 495 + 490) = 1,042 / 1,990 = 0.5236`, or 52.4%.

The central forecast follows the convergent recent read. Its quantile bands broaden by horizon, including for the known fallback/revision and missing-value artifacts (such as the missing death values on 18 and 21 August), without treating the incompatible fallback entries as observations. At +4, paired same-quantile cumulative CFRs are lower 90% `3,302 / 6,695 = 49.3%`, lower 50% `3,587 / 7,315 = 49.0%`, median `3,904 / 7,935 = 49.2%`, upper 50% `4,372 / 8,785 = 49.8%`, and upper 90% `4,982 / 10,305 = 48.3%`. All remain within the data-supported 48.1--53.5% range.

## Uganda recent-count read and uncertainty

Uganda reaches 20 cumulative confirmed cases on 21 June after one reported case (`20 - 19 = 1`). The case series records zero new confirmed cases for every dated observation from 22 June through 28 July (37 zero-new observations), and the 28 July numerical snapshot records 20 confirmed cases and two deaths. The observed reported CFR is `2 / 20 = 0.10`, or 10.0%.

There is no repository-supported positive central weekly increment, so median new reported cases/deaths are zero and median cumulative counts remain 20 cases and two deaths. The last snapshot is already 40 days old at the first forecast endpoint; the series is too stale and thin to estimate a defensible non-zero central trend or a detailed delay process. Widening upper quantiles allow delayed or renewed **reported** notifications. At +4, same-quantile upper-50 counts are four deaths over 30 cases (`4 / 30 = 13.3%`) and upper-90 counts are seven deaths over 56 cases (`7 / 56 = 12.5%`), close to the observed 10.0% relationship given integer counts and reporting uncertainty.

## Construction and self-check

The CSV has the requested header and 32 rows: 16 per country (four horizons for each of case/death x new/cumulative). Each cumulative quantile equals its metric-specific anchor plus the running sum of the corresponding weekly-new quantile. For example, DRC +4 case upper 90% is `5,945 + 820 + 1,000 + 1,180 + 1,360 = 10,305`; DRC +4 death upper 90% is `2,862 + 440 + 500 + 560 + 620 = 4,982`; Uganda +4 death upper 90% is `2 + 1 + 1 + 1 + 2 = 7`.

All outputs are non-negative integers, and every row has `lo90 <= lo50 <= median <= hi50 <= hi90`. Cumulative values are at least their anchors and cumulative interval widths widen at each horizon. The DRC paired cumulative CFR check above is data-supported; Uganda's sparse data support only the observed 10.0% reference plus deliberately broad notification uncertainty. This forecasts reported counts only, not curve-shape change, spillover, or under-ascertainment.
