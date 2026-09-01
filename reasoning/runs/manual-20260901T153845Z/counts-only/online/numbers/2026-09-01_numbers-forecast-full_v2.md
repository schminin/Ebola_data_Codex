# Four-week reported-count forecast: Bundibugyo Ebola outbreak

Forecast date: **2026-09-01** (UTC). This artifact forecasts country-level, reported **confirmed** cases and deaths only. It does not forecast curve-shape change, spillover, or under-ascertainment, and it uses no operational, clinical, laboratory, or individual-level material.

## Evidence and sources

- Frozen source issue time: `2026-09-01T16:01:42Z`; frozen source commit: `db1d6c81512cfb49f3f95bc5558c64430c33bd41`; task `numbers`; mode `online`; setting `counts-only`.
- DRC numerical input: [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv), read on 2026-09-01. The accompanying [metadata](../data/processed/DRC_numerical_data_daily_metadata.json) records the repository's published-source provenance: [confirmed cases CSV](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed deaths CSV](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv). Both have frozen-input endpoints of **2026-08-30**, with 6,100 cases and 2,950 deaths. No web-derived current-outbreak count was used.
- Uganda numerical inputs: [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv) and [`data/processed/uganda/numerical_data_uganda_numerical_values.csv`](../data/processed/uganda/numerical_data_uganda_numerical_values.csv), read on 2026-09-01. Their [metadata](../data/processed/uganda/numerical_data_uganda_metadata.json) says the frozen dashboard snapshot is **2026-07-28**: 20 cumulative confirmed cases and 2 cumulative deaths. It has no repository-recorded external dashboard URL, so no external replacement was sought.
- The mounted same-setting prior reasoning artifact and [`prior_forecasts/numbers/2026-09-01_full.csv`](../prior_forecasts/numbers/2026-09-01_full.csv) were consulted only for calibration, not copied. Its DRC anchor was 2026-08-28; the subsequently supplied 2026-08-29--30 increase was 155 cases and 88 deaths in two days. That is only a partial first horizon, so it is not treated as a completed-horizon score.

## Frame and anchors

Affected countries are **DRC** and **Uganda**, as specified for this run: a contained but not formally closed chain remains in scope, while recovered medevac-only cases are excluded. The reporting week ending is Sunday (verified from the UTC calendar). The four week endings on or after the issue date are 2026-09-06, 2026-09-13, 2026-09-20, and 2026-09-27. `+0` is each country anchor date and is not emitted.

| country | anchor date | reported confirmed cases | reported confirmed deaths | days from anchor to +1..+4 |
|---|---:|---:|---:|---|
| DRC | 2026-08-30 | 6,100 | 2,950 | 7, 14, 21, 28 |
| Uganda | 2026-07-28 | 20 | 2 | 40, 47, 54, 61 |

## Forecast read and arithmetic

### DRC

The consecutive Sunday-to-Sunday increments in the numerical series are 579 cases / 304 deaths (2--9 August), 640 / 367 (9--16 August), 563 / 302 (16--23 August), and 516 / 270 (23--30 August). The latest three-week averages are 573 cases and 313 deaths per week. Because the latest three reported case totals, and the latest two reported death totals, step down while daily reporting remains available through the anchor, the median projects a supported gradual easing rather than an abrupt turning point: weekly-new cases of **500, 470, 440, 420** and deaths of **270, 250, 235, 225**.

The anchor reported CFR is **2,950 / 6,100 = 48.36%**. The weekly incremental reported ratios are 52.5%, 57.3%, 53.6%, and 52.3%; the median forward increment is **980 / 1,830 = 53.55%**, allowing for the observed timing difference between reported cases and deaths. Thus the +4 medians are 6,100 + 1,830 = **7,930 cases** and 2,950 + 980 = **3,930 deaths**, a 49.56% cumulative reported CFR. Matching +4 90% endpoints are 3,450 / 7,050 = **48.94%** and 5,140 / 9,990 = **51.45%**. Broadening upper intervals reflect cumulative-reporting variability and right-edge uncertainty, not a claimed change in transmission.

### Uganda

The supplied confirmed-case series is unchanged at 20 from 2026-06-21 through the 2026-07-28 endpoint; the associated values snapshot reports 2 deaths and zero active contacts under follow-up at that endpoint. The source is 35 days behind the issue date, so it cannot support estimation of a current trend or a more precise death lag. Weekly-new medians are consequently zero. Its non-zero upper quantiles are deliberately increasing reporting-staleness uncertainty; they do not assert a resurgence or estimate hidden infections.

The observed anchor reported CFR is **2 / 20 = 10.0%**. At +4 the matching 90% high endpoints are 15 deaths and 97 cases (15.5%). Given the very sparse and stale Uganda data, this deliberately broad count-only range is more defensible than a parameterized trend model.

## Method and self-check

This is an empirical quantile-scenario forecast of reported confirmed counts. Cumulative values equal the anchor plus the running sum of the matching weekly-new quantile; they are not independently rounded forecasts. The generator, validation checks, and forecast values are in [`tmp/generate_numbers_forecast.py`](../tmp/generate_numbers_forecast.py). It verifies the exact 32-row structure (16 rows per country), required header, integer non-negativity, ordered quantiles (`lo90 <= lo50 <= median <= hi50 <= hi90`), cumulative arithmetic and anchor floors, non-decreasing cumulative medians, non-decreasing 90% widths, and DRC matching-quantile cumulative reported-CFR bounds of 48--52%.

Output: [`forecasts/numbers/2026-09-01_full.csv`](../forecasts/numbers/2026-09-01_full.csv).
