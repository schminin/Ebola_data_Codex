# Four-week reported-count forecast: Bundibugyo Ebola outbreak

Forecast date: **2026-09-22** (UTC). This is a country-level forecast of *reported confirmed* cases and deaths only. It does not forecast transmission or curve-shape change, spillover, under-ascertainment, or individual risk.

## Evidence and provenance

- Frozen source issue time: `2026-09-22T00:29:23Z`; frozen source commit: `5d8c5f60beb980063a5fc21c652e4582461adfe0`; task `numbers`; mode `online`; setting `counts-only`.
- DRC counts came exclusively from [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv), read 2026-09-22. The accompanying [metadata](../data/processed/DRC_numerical_data_daily_metadata.json) identifies the upstream daily [confirmed-case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed-death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), both ending 2026-09-19 in the frozen metadata. It also records [INSP SitRep 128](https://insp.cd/sitrep-n128-mvebdb-19-09-2026/) (report dated 2026-09-19) as the fallback context for that endpoint. No online count was substituted for the repository data.
- Uganda counts came exclusively from [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv) and [`data/processed/uganda/numerical_data_uganda_numerical_values.csv`](../data/processed/uganda/numerical_data_uganda_numerical_values.csv), read 2026-09-22. Their [metadata](../data/processed/uganda/numerical_data_uganda_metadata.json) identifies a frozen dashboard snapshot dated 2026-07-28 (20 confirmed cases and 2 deaths), but retains no public dashboard URL; no web replacement count was used.
- The prior same-setting artifacts [`reasoning/2026-09-15_numbers-forecast-full.md`](2026-09-15_numbers-forecast-full.md) and [`prior_forecasts/numbers/2026-09-15_full.csv`](../prior_forecasts/numbers/2026-09-15_full.csv) were used only for calibration. In the first seven days after its DRC anchor, the new frozen series added 472 cases and 224 deaths (2026-09-12 to 2026-09-19), versus prior +1 medians of 610 and 295 over an eight-day horizon. This supported lowering the current central path and retaining a broad lower tail; none of the prior values were copied.

## Frame and anchors

The affected countries are **DRC** and **Uganda**, as specified in the run contract: a contained but not formally closed chain remains in scope, while recovered medevac-only cases are excluded. The next Sunday reporting week-endings after 2026-09-22 are 2026-09-27, 2026-10-04, 2026-10-11, and 2026-10-18. `+0` is the anchor and is not emitted.

| country | anchor date | confirmed cases | confirmed deaths | days from anchor to +1..+4 |
|---|---:|---:|---:|---|
| DRC | 2026-09-19 | 7,672 | 3,699 | 8, 15, 22, 29 |
| Uganda | 2026-07-28 | 20 | 2 | 61, 68, 75, 82 |

## Forecast read and arithmetic

### DRC

Complete Sunday-to-Sunday reported additions were 579 cases / 304 deaths (2--9 August), 640 / 367 (9--16 August), 563 / 302 (16--23 August), 516 / 270 (23--30 August), 586 / 276 (30 August--6 September), and 572 / 284 (6--13 September). The latest seven-day anchor-to-anchor addition is **472 / 224** (12--19 September). The daily deaths entry is blank on 16 September, but the endpoint cumulative death count is present; accordingly the forecast uses endpoint weekly additions and gives the tails room for this reporting irregularity.

The median weekly reported-case additions are **475, 470, 465, 460**. They preserve the recent roughly 500-per-week regime, with only a small drift from the latest lower week rather than an asserted turning point. A one-reporting-week death lag is applied in the median: 225 is approximately 47.7% of the latest 472 cases, then 223, 220, and 218 are approximately 47% of the preceding forecast case weeks. The anchor reported CFR is **3,699 / 7,672 = 48.21%**; matched quantile paths remain about 48.0--48.3% cumulatively.

Median cumulative arithmetic is cases `7,672 + (475, 945, 1,410, 1,870) = (8,147, 8,617, 9,082, 9,542)` and deaths `3,699 + (225, 448, 668, 886) = (3,924, 4,147, 4,367, 4,585)`. At +4, the matched low-90, median, and high-90 cumulative scenarios are respectively 8,892 / 4,269 (48.01%), 9,542 / 4,585 (48.05%), and 10,512 / 5,071 (48.24%) cases / deaths. The bands widen with horizon and represent reported-count and right-edge uncertainty, not a prediction of a renewed change in transmission.

### Uganda

The case series is unchanged at 20 from 2026-06-21 through its 2026-07-28 endpoint, and the companion numerical snapshot records 2 deaths. That anchor is 61 days before the first forecast ending and 56 days before the issue date. It cannot identify a current growth rate, death lag, or trend. Consequently, the median and lower quantiles are zero weekly additions, while non-zero and widening upper quantiles reflect only stale-observation uncertainty in future *reported* counts; they do not estimate hidden infections or resurgence.

The only data-estimated reported CFR is the anchor, **2 / 20 = 10.0%**. Upper death scenarios are coupled to the sparse 10%-anchored relationship after integer rounding: at +4, high-50 is 64 cases / 7 deaths (10.9%) and high-90 is 202 / 20 (9.9%). The absence of a fresh Ugandan series is why its interval is much wider relative to its median; it is too thin for a defensible trend-based forecast.

## Method and self-check

This is an empirical quantile-scenario forecast of reported confirmed counts. It uses no external epidemiological parameter, analogue, or web-derived current-outbreak figure. Cumulative values equal each anchor plus the running sum of the same-quantile weekly-new values; death quantiles are paired to country-specific observed cumulative-CFR bands, with the DRC median timing shifted one reporting week as described above.

Validation was run with [`reasoning/code/validate_2026-09-22_numbers_forecast.py`](code/validate_2026-09-22_numbers_forecast.py). It checks the exact header and 32-row structure (16 rows per country), all Sunday horizons, non-negative integers, quantile ordering, anchor floors, non-decreasing cumulative paths, widening weekly and cumulative 90% widths, exact cumulative arithmetic, and matched-scenario CFR bands. Output: [`forecasts/numbers/2026-09-22_full.csv`](../forecasts/numbers/2026-09-22_full.csv).
