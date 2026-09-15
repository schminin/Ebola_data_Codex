# Four-week reported-count forecast: Bundibugyo Ebola outbreak

Forecast date: **2026-09-15** (UTC). This is a country-level forecast of *reported confirmed* cases and deaths only. It does not estimate transmission change, spillover, under-ascertainment, or individual risk, and uses no clinical, laboratory, or operational material.

## Evidence and provenance

- Frozen source issue time: `2026-09-15T00:49:06Z`; frozen source commit: `5f29e89228320ed3229b0a017fb1fe86389ee8e5`; task `numbers`; mode `online`; setting `counts-only`.
- DRC input: [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv), read 2026-09-15. The accompanying [metadata](../data/processed/DRC_numerical_data_daily_metadata.json) records the repository's upstream cumulative-series URLs: [confirmed cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed deaths](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), which end 2026-09-10 in that upstream-cache metadata. The repository series adds the more authoritative INSP fallback for 2026-09-12—7,200 cases and 3,475 deaths—from [INSP SitRep 121](https://insp.cd/sitrep-n121-mvebdb-12-09-2026/) (report dated 2026-09-12). Forecast figures use the frozen repository CSV only, not a web-updated count.
- Uganda inputs: [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv) and [`data/processed/uganda/numerical_data_uganda_numerical_values.csv`](../data/processed/uganda/numerical_data_uganda_numerical_values.csv), read 2026-09-15. Their [metadata](../data/processed/uganda/numerical_data_uganda_metadata.json) identifies a dashboard snapshot as of 2026-07-28, with 20 confirmed cases and 2 deaths; its frozen provenance retains no public dashboard URL. No online replacement count was used.
- The prior same-setting artifact [`reasoning/2026-09-08_numbers-forecast-full.md`](2026-09-08_numbers-forecast-full.md) and prior solution [`prior_forecasts/numbers/2026-09-08_full.csv`](../prior_forecasts/numbers/2026-09-08_full.csv) were used only to calibrate the first DRC horizon: over its matching seven days the observed increments reached 596 cases and 300 deaths by 2026-09-12, versus its 660 and 300 medians. They were not copied.

## Frame and anchors

The affected countries are **DRC** and **Uganda**, as specified for this run. A contained but not formally closed chain remains included, while recovered medevac-only cases are excluded. Calendar verification shows the following Sunday reporting week endings: 2026-09-20, 2026-09-27, 2026-10-04, and 2026-10-11. `+0` is the anchor date and is not emitted.

| country | anchor date | confirmed cases | confirmed deaths | days from anchor to +1..+4 |
|---|---:|---:|---:|---|
| DRC | 2026-09-12 | 7,200 | 3,475 | 8, 15, 22, 29 |
| Uganda | 2026-07-28 | 20 | 2 | 54, 61, 68, 75 |

## Forecast read and arithmetic

### DRC

Sunday-to-Sunday additions in the numerical series were 640 cases / 367 deaths (9--16 August), 563 / 302 (16--23 August), 516 / 270 (23--30 August), and 586 / 276 (30 August--6 September). The next six observed days add 514 cases and 249 deaths (6--12 September), equivalent to about 600 / 291 over seven days. Thus the median holds the series near its recent level rather than asserting a turning point: weekly additions are **610, 600, 590, 580** reported cases and **295, 292, 288, 285** reported deaths.

The anchor reported CFR is **3,475 / 7,200 = 48.26%**. Median cumulative arithmetic is cases `7,200 + (610, 1,210, 1,800, 2,380) = (7,810, 8,410, 9,000, 9,580)` and deaths `3,475 + (295, 587, 875, 1,160) = (3,770, 4,062, 4,350, 4,635)`. This gives a 48.27%--48.38% matched-median cumulative reported CFR. Quantile scenarios are coupled: at the low-90 path the end horizon is 8,890 cases / 4,285 deaths (48.20%), and at the high-90 path it is 10,570 / 5,105 (48.30%). Wider tails reflect weekly reporting variation and right-edge uncertainty; they do not assert a renewed change in transmission.

### Uganda

The case series is unchanged at 20 from 2026-06-21 through the 2026-07-28 endpoint; the associated numerical snapshot records 2 deaths. This last observation is 49 days before the forecast date, so the input cannot defensibly identify a current growth rate, a death lag, or a current trend. The weekly-new median and lower quantiles are therefore zero; non-zero, widening upper quantiles represent stale-observation uncertainty in *reported counts* only, not an estimate of hidden infections or resurgence.

The only count-supported reported CFR is the anchor, **2 / 20 = 10.0%**. Upper quantiles are kept coupled to that sparse relationship: the high-50 cumulative paths range from 25 cases / 3 deaths to 56 / 7 (11.9%--12.5%), and the high-90 paths from 36 / 4 to 160 / 17 (10.6%--11.3%). These are deliberately broad because the input is stale, not because a rise is inferred.

## Method and self-check

This is an empirical, quantile-scenario forecast of reported confirmed counts. Weekly central values are anchored to recent reported additions; the DRC range is informed by the four complete recent weeks and the partial latest week, while Uganda uses a zero-centered stale-series scenario. For each quantile, cumulative values equal the anchor plus the running sum of that quantile's weekly-new values. Death scenarios are paired to case scenarios through the observed cumulative CFR rather than an external parameter.

Validation was run with [`tmp/validate_numbers_forecast.py`](../tmp/validate_numbers_forecast.py). It checks the exact header and 32-row structure (16 rows per country), the four Sunday horizons, non-negative integers, quantile ordering, anchor floors, non-decreasing cumulative paths and widening cumulative interval widths, exact cumulative arithmetic, and matched-quantile CFRs. Output: [`forecasts/numbers/2026-09-15_full.csv`](../forecasts/numbers/2026-09-15_full.csv).
