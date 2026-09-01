# Reported-count forecast — 2026-09-01

## Scope and issue time

This is a four-week probabilistic forecast of **reported weekly-new and cumulative confirmed cases and confirmed deaths**. It forecasts reported counts only; it does not estimate total infections, curve-shape change, spillover probability, or under-ascertainment. The forecast date is 2026-09-01, the supplied frozen issue time is 2026-09-01T00:41:05Z, and the supplied frozen source commit is `fea3e23421d22c399e9c3d8f8cdb382975fb66c0`. The task-defined affected countries are DRC and Uganda.

The reporting week-endings are Sundays: 2026-09-06, 2026-09-13, 2026-09-20, and 2026-09-27. `+0` is the country-specific anchor. Thus `days_from_anchor` is 9, 16, 23, and 30 for DRC and 40, 47, 54, and 61 for Uganda. The `+1` increment spans from the anchor to the first following Sunday; later increments cover seven days. Every cumulative quantile is the anchor plus its own running new-count quantile path.

## Evidence and anchors

| Country | Anchor date | Confirmed cases | Confirmed deaths | Evidence |
|---|---:|---:|---:|---|
| DRC | 2026-08-28 | 5,945 | 2,862 | `data/processed/DRC_numerical_data_daily.csv`; provenance and the two retained source series are recorded in `data/processed/DRC_numerical_data_daily_metadata.json`: [INSP confirmed-case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [INSP confirmed-death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), both latest dated 2026-08-28. |
| Uganda | 2026-07-28 | 20 | 2 | `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and metadata. The frozen metadata says the [Uganda MoH Ebola Updates dashboard](https://evd-daily.health.go.ug/) was as of 2026-07-28; all figures here are from the in-repository files. |

The DRC combined table contains incompatible fallback values after otherwise valid reports (for example, case values of `1` and cumulative reversals); its metadata labels the combined fallback as `fallback_changed_output`. These are excluded. The latest matching authoritative values, 5,945 and 2,862 on 28 August, are used. The Uganda series has no reported new confirmed cases after 21 June, and the 28 July snapshot records zero active contacts under follow-up and zero current admissions; it is stale, so it supports a zero central path but not a zero upper tail.

I also reviewed the newest in-repository qualitative files: `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`. I used only high-level population-level context: the spread and context files continue to record a geographically broad DRC outbreak and surveillance/access uncertainty through late August, while the NPI summary records ongoing response activities through 30 August. No operational biological, diagnostic, or clinical material was used.

The prior `reasoning/2026-08-25_numbers-forecast-full.md` and `prior_forecasts/numbers/2026-08-25_full.csv` were used only as calibration comparators; none of their forecast values were copied.

## Quantitative read and construction

For DRC, the usable matched series rose from 5,375 cases and 2,557 deaths on 20 August to 5,945 and 2,862 on 28 August: `(5,945 - 5,375) / 8 = 71.25` reported cases/day and `(2,862 - 2,557) / 8 = 38.125` reported deaths/day. The shorter latest usable period is consistent: 24--28 August added 289 cases (72.25/day) and 147 deaths (36.75/day). The central case increments are therefore 630 for the 9-day first period (70/day), then 500, 480, and 460 weekly; this is a modest, explicitly uncertain taper from the observed reporting rate, not an asserted epidemiological turning point. The broad bands retain substantial upside because reporting is irregular and qualitative sources record continuing geographic spread and data-quality constraints.

The DRC anchor reported CFR is `2,862 / 5,945 = 48.1%`, and the matched 20--28 August increment ratio is `305 / 570 = 53.5%` (noting that reported deaths can lag reported cases). Median death increments are 340, 270, 255, and 245. At +4, the cumulative totals range from 6,485 cases and 3,067 deaths at the 90% lower quantile to 10,495 and 5,382 at the 90% upper quantile; the corresponding total reported CFR range is 47.3--51.3%, which brackets the anchor and remains consistent with the recent matched report ratio.

Uganda’s anchor reported CFR is `2 / 20 = 10%`. Its median new-count path is zero in every week, but its case 90% upper increments are 7, 10, 13, and 16 and its death 90% upper increments are one per period. At +4 that gives 66 cases and 6 deaths (9.1% total reported CFR). This is reporting and chain-status uncertainty under the task-required country scope, not a claim of a new transmission chain.

The standard-library construction and validation script is `tmp/numbers_forecast_2026-09-01.py`; it writes `forecasts/numbers/2026-09-01_full.csv`.

## Checks

The script asserts the exact requested header, 32 total rows and 16 per country, non-negative integers, quantile ordering (`lo90 <= lo50 <= median <= hi50 <= hi90`), non-decreasing cumulative 90% interval widths, cumulative values no less than their anchors, and exact anchor-plus-running-new arithmetic at every horizon. It completed successfully for the delivered CSV.
