# Four-week reported-count forecast: Bundibugyo Ebola outbreak

Forecast date: **2026-09-01** (UTC). This artifact forecasts reported **confirmed** cumulative and weekly-new counts only, at country level. It is not a forecast of curve-shape change, spillover, or under-ascertainment, and it contains no operational, clinical, laboratory, or individual-level material.

## Evidence and source dates

- Frozen source issue time: `2026-09-01T00:41:05Z`; frozen source commit: `fea3e23421d22c399e9c3d8f8cdb382975fb66c0`; task: `numbers`; mode: online; setting: counts-only.
- DRC numerical input: [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv), provenance: [`data/processed/DRC_numerical_data_daily_metadata.json`](../data/processed/DRC_numerical_data_daily_metadata.json). The metadata identifies the published cumulative-confirmed cases and deaths series at [cases CSV](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [deaths CSV](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), both ending **2026-08-28** in this frozen input. Metadata `checked_at` is 2026-07-17; the snapshot itself records the later endpoint and values. The fallback reports for 2026-08-29 and 2026-08-30 are recorded in the input as impossible decreases and are excluded.
- Uganda numerical inputs: [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv) and [`data/processed/uganda/numerical_data_uganda_numerical_values.csv`](../data/processed/uganda/numerical_data_uganda_numerical_values.csv), with endpoint and provenance in [`data/processed/uganda/numerical_data_uganda_metadata.json`](../data/processed/uganda/numerical_data_uganda_metadata.json). The frozen dashboard snapshot is dated **2026-07-28** and reports 20 cumulative confirmed cases and 2 cumulative deaths. The repository metadata contains no external dashboard URL, so no current-outbreak figure was reconstructed from the web.
- The same-setting prior reasoning file [`reasoning/2026-08-25_numbers-forecast-full.md`](2026-08-25_numbers-forecast-full.md) and prior forecast [`prior_forecasts/numbers/2026-08-25_full.csv`](../prior_forecasts/numbers/2026-08-25_full.csv) were used only to assess calibration. Up to the new reliable DRC anchor, the observed increase was 570 cases in eight days, inside that artifact's first 50% incremental band (500--800); its 2026-08-30 endpoint cannot be assessed because the supplied later rows are corrupted. No prior forecast value was copied.

No external parameter or current-outbreak count was used. The source URLs above are repository-recorded provenance only.

## Frame and anchors

Affected countries are **DRC and Uganda**, as specified for this run: Uganda is included because a contained-but-not-closed chain counts, while recovered medevac-only cases are excluded. Sunday is the reporting week-ending (verified from the UTC calendar). The next four Sunday endings after the 2026-09-01 issue date are **2026-09-06, 2026-09-13, 2026-09-20, and 2026-09-27**. `+0` is the anchor date and is not emitted.

| country | anchor date | confirmed cases | confirmed deaths | days from anchor to +1..+4 |
|---|---:|---:|---:|---|
| DRC | 2026-08-28 | 5,945 | 2,862 | 9, 16, 23, 30 |
| Uganda | 2026-07-28 | 20 | 2 | 40, 47, 54, 61 |

## Forecast read and arithmetic

### DRC

The last reliable DRC values are 5,375 cases / 2,557 deaths on 2026-08-20 and 5,945 / 2,862 on 2026-08-28. This is an increment of **570 cases and 305 deaths in eight days**, or about **499 cases and 267 deaths per seven days**. The immediately preceding reliable increments were 569 cases / 317 deaths from 2026-08-15 to 2026-08-22 and 431 / 220 from 2026-08-22 to 2026-08-28 (six days). These counts support a slower central trajectory, not a forced turning point: case increments to the four reporting endings are **640, 500, 480, 460** (the initial nine-day anchor-to-Sunday interval is scaled from the latest daily pace); deaths are **345, 270, 260, 250**.

The anchor reported CFR is **2,862 / 5,945 = 48.1%**. The latest eight-day increment ratio is **305 / 570 = 53.5%**. Central death-to-case incremental ratios are 53.9%, 54.0%, 54.2%, and 54.3%, a count-derived relationship that allows for lagged reporting. At +4, the central arithmetic is 5,945 + (640 + 500 + 480 + 460) = **8,025** cases and 2,862 + (345 + 270 + 260 + 250) = **3,987** deaths (49.7% cumulative reported CFR). Matching +4 90% low and high endpoints are 3,422/7,085 = **48.3%** and 5,422/10,715 = **50.6%**.

The case rows on 2026-08-07, 2026-08-12--14, 2026-08-16, 2026-08-23, 2026-08-27, 2026-08-29, and 2026-08-30 contain reversals or otherwise impossible values; they are treated as reporting artifacts rather than incidence. The broadening DRC intervals reflect those artifacts, uneven report dates, and right-edge uncertainty.

### Uganda

The supplied confirmed-case series is unchanged at 20 from 2026-06-21 through the 2026-07-28 endpoint, while the associated values snapshot reports 2 deaths and zero active contacts under follow-up at that endpoint. Weekly-new medians are therefore zero. The series is 35 days stale at issue time and cannot estimate a current reporting trend or death lag defensibly; non-zero upper quantiles represent that missing-update/reporting uncertainty only and are deliberately wider at later horizons. They do not assert a resurgence.

The observed anchor reported CFR is **2 / 20 = 10.0%**. At +4 the matched high endpoints are 15 deaths and 97 cases (15.5%); the central path remains 2 deaths and 20 cases. The sparse Uganda counts do not support a more precise CFR model.

## Method and self-check

This is a transparent, empirical quantile-scenario forecast of reported confirmed counts. For each country and metric, cumulative quantiles equal the anchor plus the running sum of the matching weekly-new quantiles. The generator is [`tmp/generate_numbers_forecast.py`](../tmp/generate_numbers_forecast.py); it checks the exact 32-row structure (16 rows/country), exact header, non-negative integers, ordered quantiles (`lo90 <= lo50 <= median <= hi50 <= hi90`), cumulative arithmetic and anchors, non-decreasing cumulative paths, non-decreasing 90% interval widths, and the matching DRC cumulative-CFR band. It writes [`forecasts/numbers/2026-09-01_full.csv`](../forecasts/numbers/2026-09-01_full.csv).
