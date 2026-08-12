# Reported-count forecast — 2026-08-12

## Scope and issue time

This is a four-week probabilistic forecast of **reported cumulative and weekly-new confirmed cases and confirmed deaths**, not total infections, curve-shape change, spillover probability, or under-ascertainment.  The issue date is 2026-08-12 (frozen-data issue time: 2026-08-12T15:46:48Z; source commit `59a55cc42b97df638d8a414001e7f8b1fd45199b`).  The affected countries specified for this run are the Democratic Republic of the Congo (DRC) and Uganda.

The weekly cut-offs are Sundays, verified from the calendar: 2026-08-16, 2026-08-23, 2026-08-30, and 2026-09-06.  `+0` is each country's anchor date; `days_from_anchor` in the CSV is consequently 6/13/20/27 for DRC and 19/26/33/40 for Uganda.

## Evidence and anchors

| Country | Anchor date | Confirmed cases | Confirmed deaths | Evidence used |
|---|---:|---:|---:|---|
| DRC | 2026-08-10 | 4,449 | 2,061 | `data/processed/DRC_numerical_data_daily.csv`, latest non-missing confirmed values; metadata identifies the upstream [INRB/INSP confirmed-case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed-death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), each with latest date 2026-08-10. |
| Uganda | 2026-07-28 | 20 | 2 | `data/processed/uganda/numerical_data_uganda_cases.csv` and `data/processed/uganda/numerical_data_uganda_numerical_values.csv`.  The accompanying metadata records dashboard-as-of 2026-07-28; no upstream URL is retained in the frozen repository, so none is inferred here. |

The four qualitative input files were read: `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`.  Only population-level surveillance and response context was used.  The most recent report provenance represented in the first three includes INSP reports through 2026-08-08 and Africa CDC reports through 2026-08-10 (as recorded in their `report_history` fields).  Important forecast-relevant context is incomplete surveillance and reporting in several newly affected areas, continuing community resistance/access constraints, low readiness in health facilities, and ongoing response expansion; these support broad rather than narrow predictive intervals.  No operational biological, diagnostic, or clinical material was used.

## Quantitative read and forecast construction

DRC's reported confirmed-case series rose from 3,748 on 1 August to 4,053 on 5 August: `305 / 4 = 76.25` reported cases per observed reporting-day interval.  From 5 to 10 August it rose by `396 / 5 = 79.2` per calendar day despite missing values and a 7 August downward revision (4,120 on 6 August, 3,636 on 7 August, then 4,209 on 8 August).  The central weekly case path is therefore 550, 565, 580, and 600, or about 79–86 per day; it does not impose a turning point.  The 5th/95th weekly case paths are 290/920, 270/1,000, 250/1,100, and 240/1,220.  Their decline/rise respectively carries the reporting-revision and extension uncertainty forward, so the cumulative 90% band widens from 4,739–5,369 at +1 to 5,499–8,689 at +4.

DRC's cumulative observed reported CFR at the anchor is `2,061 / 4,449 = 46.3%`.  The same-date increments from 1 to 5 August were `193 / 305 = 63.3%`, a noisy reporting-period measure influenced by reporting timing.  Death forecasts are therefore lag-compatible reported-count paths rather than a fixed contemporaneous clinical risk: median weekly deaths are 300, 310, 320, and 330.  In matched cumulative-increment quantiles, the implied CFR ranges from 47.6% (5th path at +4: `500 / 1,050`) to 55.7% (75th path at +4: `1,665 / 2,990`); the median +4 total CFR is `(2,061 + 1,260) / (4,449 + 2,295) = 49.2%`.  This stays between the anchor CFR and the recent high reported increment ratio without assuming that deaths are newly occurring on the same day as cases.

Uganda's frozen daily series has no new reported confirmed cases from 22 June through 28 July, and its snapshot gives 20 confirmed cases and 2 deaths (observed CFR 10%).  Its median remains zero weekly reported new cases/deaths, but the positive upper bounds preserve tail risk because the country remains in scope and its surveillance data are 15 days old at issue time.  The +4 90% cumulative upper path is 49 cases and 9 deaths; it is a deliberately broad reported-count tail, not a claim that a new chain will occur.

For every country/metric/horizon, I specified integer weekly-increment quantiles in the order `(median, q25, q75, q05, q95)`.  Cumulative values were then calculated independently for each quantile as `anchor + running sum of weekly-new quantile`; this preserves the required new-to-cumulative arithmetic.  The 50% and 90% labels in the CSV correspond to q25–q75 and q05–q95 respectively.

## Output and checks

Calculation/validation script: `tmp/numbers_forecast_2026-08-12.py` (standard library only).  It writes `forecasts/numbers/2026-08-12_full.csv` and asserts the header, 32 total rows / 16 rows per country, non-negative integers, interval ordering, non-shrinking cumulative 90% widths, cumulative values no lower than their anchors, and exact cumulative-equals-anchor-plus-running-new arithmetic.  The script completed successfully and wrote 32 rows.

The previous solution under `prior_forecasts/numbers/2026-08-11_full.csv` was inspected only for calibration comparison.  It was not copied: this forecast uses the newer DRC anchor (10 August rather than 9 August) and re-calculates all cumulative paths from the stated anchors.
