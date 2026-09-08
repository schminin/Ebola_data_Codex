# Four-week reported-count forecast: Bundibugyo Ebola outbreak

Forecast date: **2026-09-08** (UTC). This is a country-level forecast of *reported confirmed* cases and deaths only. It does not estimate transmission change, spillover, under-ascertainment, or individual risk, and it uses no clinical, laboratory, or operational material.

## Evidence and provenance

- Frozen source issue time: `2026-09-08T00:39:10Z`; frozen source commit: `79d81d2ebb870673624d6aebb4733bad9988cfda`; task `numbers`; mode `online`; setting `counts-only`.
- DRC input: [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv), read 2026-09-08. Its accompanying [metadata](../data/processed/DRC_numerical_data_daily_metadata.json) identifies the repository's published-source URLs: [confirmed-case cumulative series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed-death cumulative series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), both ending **2026-09-05** in the frozen input. The metadata also records the corresponding INSP report dated 2026-09-05: [SitRep 114](https://insp.cd/sitrep-n114-mvebdb-06-09-2026/). The forecast uses the repository CSV, not a web-updated count.
- Uganda inputs: [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv) and [`data/processed/uganda/numerical_data_uganda_numerical_values.csv`](../data/processed/uganda/numerical_data_uganda_numerical_values.csv), read 2026-09-08. Their [metadata](../data/processed/uganda/numerical_data_uganda_metadata.json) records a dashboard snapshot as of **2026-07-28**, with 20 confirmed cases and 2 deaths. The frozen provenance does not retain an external dashboard URL; per the task's data discipline, no web replacement count was used.
- The same-setting previous reasoning artifact, [`reasoning/2026-09-01_numbers-forecast-full_v2.md`](2026-09-01_numbers-forecast-full_v2.md), and prior solution [`prior_forecasts/numbers/2026-09-01_full.csv`](../prior_forecasts/numbers/2026-09-01_full.csv) were read for calibration only, not copied. DRC's next available frozen observations through 2026-09-05 are consistent with the previous first-horizon central interval but do not complete a like-for-like Sunday endpoint score.

## Frame and anchors

The affected countries are **DRC** and **Uganda**, as stipulated for this run. A contained but not formally closed chain remains included; recovered medevac-only cases are not included. UTC calendar verification gives Sunday week endings of 2026-09-13, 2026-09-20, 2026-09-27, and 2026-10-04. `+0` is the country anchor and is not emitted. Since the latest DRC input is a Saturday, its first anchor-to-Sunday horizon spans eight days; the other successive increments span seven days.

| country | anchor date | confirmed cases | confirmed deaths | days from anchor to +1..+4 |
|---|---:|---:|---:|---|
| DRC | 2026-09-05 | 6,604 | 3,175 | 8, 15, 22, 29 |
| Uganda | 2026-07-28 | 20 | 2 | 47, 54, 61, 68 |

## Forecast read and arithmetic

### DRC

Sunday-to-Sunday additions in the numerical series are 579 cases / 304 deaths (2--9 August), 640 / 367 (9--16 August), 563 / 302 (16--23 August), and 516 / 270 (23--30 August). The first six days after the last Sunday add 504 cases and 225 deaths (30 August--5 September), or approximately 588 / 263 on a seven-day equivalent basis. That recent pickup prevents extrapolating a sharp decline, while the prior three full weeks remain below the 640-case peak. The median therefore uses 8-day then 7-day new reported case additions of **660, 570, 550, 530** and reported deaths of **300, 275, 265, 255**.

The anchor reported CFR is **3,175 / 6,604 = 48.08%**. The latest six-day incremental ratio is **225 / 504 = 44.64%**, whereas the four full weekly incremental ratios are 52.5%, 57.3%, 53.6%, and 52.3%. I treat that latest low ratio as compatible with timing and right-edge reporting differences, rather than a verified change in outcomes: the first death increment is held lower, then subsequent increments return toward the recent cumulative ratio. The median cumulative paths are therefore 6,604 + (660, 1,230, 1,780, 2,310) = **7,264, 7,834, 8,384, 8,914** cases and 3,175 + (300, 575, 840, 1,095) = **3,475, 3,750, 4,015, 4,270** deaths. Their cumulative reported CFR runs 47.84%--47.90%; all matched-quantile cumulative CFRs remain 47.16%--49.55% (within the validator's 46%--51% data-supported band).

The upper tails expand by horizon to cover daily reporting variation, right-edge incompleteness, and the earlier high weekly increment; they do not claim a renewed change in transmission. For each quantile, cumulative values are exactly the anchor plus the running sum of its corresponding weekly-new values.

### Uganda

The supplied case series remains unchanged at 20 from 2026-06-21 through its 2026-07-28 endpoint. The associated numerical snapshot reports 2 deaths and zero active contacts under follow-up at the endpoint. Its observation is 42 days older than the forecast date, so it cannot defensibly identify a current growth rate, death lag, or trend. The weekly-new median and lower quantiles are consequently zero; non-zero and widening upper quantiles represent reporting staleness uncertainty in *reported counts*, not a claim of resurgence or an estimate of hidden infections.

The only data-estimable reported CFR is the anchor value, **2 / 20 = 10.0%**. The conservative upper increment scenarios keep cumulative high-90 reported CFRs at 11.76%, 12.50%, 12.36%, and 13.14% at +1 through +4 (4/34, 7/56, 11/89, and 18/137), keeping death uncertainty coupled to the sparse observed count relationship rather than applying a growth model unsupported by the data.

## Method and self-check

This is an empirical quantile-scenario forecast of reported confirmed counts. The generator and validation logic are [`tmp/generate_numbers_forecast.py`](../tmp/generate_numbers_forecast.py). It checks the exact 32-row structure (16 rows per country), required header, Sunday horizons, non-negative integers, quantile ordering (`lo90 <= lo50 <= median <= hi50 <= hi90`), anchor floors, non-decreasing cumulative values, non-decreasing cumulative 90% widths, exact cumulative arithmetic from weekly-new values, and DRC matched-quantile cumulative CFRs.

Output: [`forecasts/numbers/2026-09-08_full.csv`](../forecasts/numbers/2026-09-08_full.csv).
