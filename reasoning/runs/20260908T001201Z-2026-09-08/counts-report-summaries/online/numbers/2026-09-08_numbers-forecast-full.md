# Reported-count forecast — 2026-09-08

## Scope and timing

This is a four-week probabilistic forecast of **reported weekly-new and cumulative confirmed cases and confirmed deaths**. It forecasts reported counts only: it does not forecast curve-shape change, spillover, total infections, or under-ascertainment. The supplied frozen-data issue time is 2026-09-08T00:39:10Z and source commit is `79d81d2ebb870673624d6aebb4733bad9988cfda`. The task-defined currently affected countries are the Democratic Republic of the Congo (DRC) and Uganda; Uganda remains included because its chain is contained but not closed, while recovered medevac-only cases are excluded.

The weekly reporting week-ends are Sundays: 2026-09-13, 2026-09-20, 2026-09-27, and 2026-10-04. `+0` is the country-specific anchor, so cumulative forecasts are the anchor plus the running sum of the corresponding weekly-new forecast quantile. This gives `days_from_anchor` values of 8, 15, 22, and 29 for DRC and 47, 54, 61, and 68 for Uganda.

## Evidence and anchors

| Country | Anchor date | Confirmed cases | Confirmed deaths | In-repository evidence |
|---|---:|---:|---:|---|
| DRC | 2026-09-05 | 6,604 | 3,175 | `data/processed/DRC_numerical_data_daily.csv`; provenance in `data/processed/DRC_numerical_data_daily_metadata.json` identifies the [INSP daily confirmed-case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [INSP daily confirmed-death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), both latest dated 2026-09-05. |
| Uganda | 2026-07-28 | 20 | 2 | `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`; its [Uganda MoH Ebola Updates dashboard](https://evd-daily.health.go.ug/) snapshot is dated 2026-07-28. |

I reviewed the newest repository summaries: `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`, plus the 2026-09-01 prior reasoning and forecast solely for calibration. The high-level evidence used is that reported DRC transmission remained geographically active through 6 September, while surveillance and response coverage remained uneven; the summary files describe incomplete contact follow-up and intermittent response coverage in several provinces. That supports a broad DRC reporting upper tail. I used no operational biological, diagnostic, or clinical material, and used no current-outbreak counts from the internet.

## Quantitative read and construction

The DRC reported cumulative series was 4,945 cases / 2,325 deaths on 15 August, 5,514 / 2,642 on 22 August, 6,041 / 2,911 on 29 August, and 6,604 / 3,175 on 5 September. The latest three complete seven-day reported increments are therefore 569, 527, and 563 cases, and 317, 269, and 264 deaths. The latest case rate is `563 / 7 = 80.4` reports/day and the death rate is `264 / 7 = 37.7` reports/day. This stable, high recent reporting pace does not support imposing a turning point.

The DRC central weekly-new case path is 570, 565, 560, and 555; the central weekly-new death path is 270, 265, 260, and 255. The central case path is a rounded continuation of the most recent three weekly increments, with a shallow taper only; death reporting is allowed to remain high while declining modestly. The anchor reported CFR is `3,175 / 6,604 = 48.1%`; the latest weekly increment ratio is `264 / 563 = 46.9%`. At +4 the central cumulative forecast is 8,854 cases and 4,225 deaths (`4,225 / 8,854 = 47.7%`). The paired +4 90% cumulative bounds are 7,574 cases / 3,585 deaths (`47.3%`) and 11,084 / 5,275 (`47.6%`), retaining a data-supported reported-CFR range while widening for reporting and geographic uncertainty.

Uganda's last repository snapshot is old: it records 20 cumulative confirmed cases, two deaths, zero active contacts under follow-up, and zero current admissions on 28 July. Its median weekly-new path is consequently zero, but its upper intervals are non-zero (case 90% weekly upper path: 8, 12, 16, 20; death 90% weekly upper path: 1, 1, 2, 2) because no more recent in-repository count can establish closure or exclude delayed reporting. The +4 90% upper cumulative result is 76 cases and eight deaths, a reported CFR of `8 / 76 = 10.5%`, close to the 10% anchor CFR. These are uncertainty allowances, not a claim that additional transmission has occurred.

The standard-library construction and validation script is `tmp/numbers_forecast_2026-09-08.py`. It writes `forecasts/numbers/2026-09-08_full.csv`.

## Validation

The construction script checks the exact requested header; 32 total rows and 16 per country; non-negative integer values; quantile order (`lo90 <= lo50 <= median <= hi50 <= hi90`); Sunday horizon dates; cumulative values at or above anchors; non-decreasing cumulative 90% interval widths; and exact anchor-plus-running-new arithmetic at each quantile. It completed successfully for the delivered CSV.
