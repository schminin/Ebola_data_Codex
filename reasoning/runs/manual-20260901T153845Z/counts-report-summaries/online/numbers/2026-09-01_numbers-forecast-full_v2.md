# Reported-count forecast — 2026-09-01 (v2)

## Scope and timing

This is a four-week probabilistic forecast of **reported weekly-new and cumulative confirmed cases and confirmed deaths**. It forecasts reported counts only, not total infections, curve-shape change, spillover probability, or under-ascertainment. The issue time supplied for the frozen data is 2026-09-01T16:01:42Z and the frozen source commit is `db1d6c81512cfb49f3f95bc5558c64430c33bd41`. The task-defined affected countries are the Democratic Republic of the Congo (DRC) and Uganda.

The reporting week-ends are Sundays, verified in the construction script using the ISO calendar: 2026-09-06, 2026-09-13, 2026-09-20, and 2026-09-27. `+0` is each country's anchor; therefore the `days_from_anchor` fields are 7, 14, 21 and 28 for DRC, and 40, 47, 54 and 61 for Uganda. Cumulative forecasts equal the anchor plus the running sum of their corresponding weekly-new quantile path.

## Evidence and anchors

| Country | Anchor date | Confirmed cases | Confirmed deaths | In-repository evidence |
|---|---:|---:|---:|---|
| DRC | 2026-08-30 | 6,100 | 2,950 | `data/processed/DRC_numerical_data_daily.csv`, with provenance in `data/processed/DRC_numerical_data_daily_metadata.json`: [INSP confirmed-case daily series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [INSP confirmed-death daily series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), both latest dated 2026-08-30. |
| Uganda | 2026-07-28 | 20 | 2 | `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`. The metadata records the [Uganda MoH Ebola Updates dashboard](https://evd-daily.health.go.ug/) snapshot as of 2026-07-28. |

I used the authoritative DRC series columns for confirmed cases and deaths; the combined metadata warns that its fallback output changed, but the two retained source-series values match the 30 August anchor. Uganda's dashboard series ends on 28 July, with its final snapshot recording 20 cumulative confirmed cases, two deaths, no active contacts under follow-up, and no current admissions. It is too old to justify a precise trend estimate, but the task requires Uganda to remain in scope because its chain is contained but not closed.

The latest qualitative summaries reviewed were `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`. The safe, population-level evidence used here is that multiple DRC areas remained affected and response/surveillance constraints persisted in late August: on 24--30 August the Ituri treatment centres were reported saturated; point-of-control reporting completeness in Bas-Uele was 45% on 29 August and 55% on 30 August; and ongoing community outreach and decontamination activity was reported through 30 August. These conditions support a still-material DRC upper tail and wide reporting uncertainty. I did not use operational biological, diagnostic, or clinical information. The same-date prior reasoning file and prior forecast CSV were inspected only as calibration references and were not copied.

## Quantitative read and forecast construction

The DRC usable cumulative series increased as follows: 3,802 cases / 1,707 deaths on 2 August; 4,381 / 2,011 on 9 August; 5,021 / 2,378 on 16 August; 5,584 / 2,680 on 23 August; and 6,100 / 2,950 on 30 August. Thus the latest two completed seven-day increments were 563 then 516 reported cases, and 302 then 270 reported deaths. The latest weekly reporting rates are `516 / 7 = 73.7` cases/day and `270 / 7 = 38.6` deaths/day, declining modestly from the preceding week but without enough evidence for an asserted epidemiological turning point.

The DRC central weekly-new case path is 490, 455, 420, and 390, a conservative continuation of the observed reporting-rate slowdown. The central weekly-new death path is 250, 235, 220, and 205; it follows the same reported-count taper while allowing for the fact that death reporting can lag case reporting. The anchor reported CFR is `2,950 / 6,100 = 48.4%`; the 23--30 August increment ratio is `270 / 516 = 52.3%`. The central +4 cumulative CFR is `3,860 / 7,855 = 49.1%`; the paired +4 90% quantiles imply `3,200 / 6,730 = 47.5%` at the lower bound and `5,020 / 9,900 = 50.7%` at the upper bound. This band is consistent with the anchor and recent increment ratios while respecting reporting delay uncertainty.

Uganda's 28 July anchor CFR is `2 / 20 = 10%`. Its central weekly-new path is zero because the last in-repository case signal was well before the stale dashboard snapshot, and the snapshot had zero active contacts and admissions. Its non-zero upper intervals (cases: 90% weekly upper values 7, 10, 13, 16; deaths: one in each weekly period) express reporting and not-yet-closed-chain uncertainty rather than an asserted new transmission event. The +4 90% upper cumulative value is 66 cases and six deaths (9.1% reported CFR).

The standard-library construction and validation script is `tmp/numbers_forecast_2026-09-01_v2.py`; it writes `forecasts/numbers/2026-09-01_full_v2.csv`.

## Validation

The script validates the requested header; 32 total rows and 16 rows for each country; non-negative integer values; quantile order (`lo90 <= lo50 <= median <= hi50 <= hi90`); non-decreasing cumulative 90% interval widths; Sunday horizon dates; cumulative forecasts no lower than their anchors; and exact anchor-plus-running-new arithmetic for every quantile and horizon. It completed successfully for the delivered CSV.
