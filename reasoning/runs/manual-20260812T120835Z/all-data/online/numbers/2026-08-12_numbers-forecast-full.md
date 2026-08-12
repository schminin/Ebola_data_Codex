# Reported confirmed counts: four-week forecast, 12 August 2026

## Scope and time frame

This is a population-level forecast of **reported confirmed case and death counts** only, not all infections, under-ascertainment, a curve-shape change, or spillover. The frozen issue time is 2026-08-12T15:46:48Z and the source commit is `59a55cc42b97df638d8a414001e7f8b1fd45199b`. The affected-country scope specified for this run is DRC and Uganda; Uganda is retained as the cross-border country despite its stale, contained-chain series. Sunday is the reporting week-ending: +1 to +4 are 16, 23 and 30 August and 6 September. `days_from_anchor` therefore reflects each country-specific anchor.

## Data and sources

All outbreak count inputs are from the frozen repository, not from the web:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`. The metadata identifies the INRB/INSP processed series for [confirmed cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed deaths](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), each latest through 2026-08-10.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`, frozen dashboard snapshot dated 2026-07-28. The metadata records no source URL, so no external figure was substituted.
- Qualitative widening/context: `data/{context,spread,npi,pharma}-summaries/`, `data/web_research/{acceptance,effectiveness,other_findings}_summary.json` (read 2026-08-12), and `data/processed/README_bdbv2026_mobility_data.md` (review dated 2026-08-12). The latest summaries record surveillance/reporting uncertainty, access and response constraints, and unresolved reporting discrepancies. The mobility review says cross-border passenger measures are static/incomplete covariates; they were not used as incidence inputs.
- General method context only, accessed 2026-08-12: WHO, [*Estimating mortality from COVID-19*](https://www.who.int/news-room/commentaries/detail/estimating-mortality-from-covid-19), 4 August 2020. It notes that an ongoing-outbreak reported CFR is conditional on detection and case/death reporting lags. It supplied no outbreak numbers.

The build script is `tmp/build_numbers_forecast_2026-08-12.py`; it reads the stated anchors/forecast inputs and writes `forecasts/numbers/2026-08-12_full.csv`.

## Anchors and recent reported-count read

| Country | Anchor date | Confirmed cases | Confirmed deaths | Read of frozen series |
|---|---:|---:|---:|---|
| DRC | 2026-08-10 | 4,449 | 2,061 | Sunday-to-Sunday case increments were +339, +460, +839, +540 and +579 for 12 July–9 August; deaths were +198, +248, +470, +270 and +304. The 7 August retrospective lower cumulative entry (3,636 / 1,551) and gaps indicate revisions/batch reporting, not a smooth incidence curve. |
| Uganda | 2026-07-28 | 20 | 2 | The confirmed series was unchanged from 21 June through the 28 July snapshot; the frozen snapshot has zero active contacts under follow-up. It is too thin for a fitted domestic growth rate. |

The DRC anchor reported CFR is `2,061 / 4,449 = 46.3%`; across the five stated weekly increments it is `1,490 / 2,757 = 54.0%`. Death medians retain a lag-aware, reported-count ratio near 51–52% of weekly case medians. At +4 the matching-quantile cumulative DRC CFRs range from 45.5% to 48.7%, including 48.6% at the median. Uganda’s observed anchor reported CFR is `2 / 20 = 10.0%`; its non-zero high tail reaches 13/51 = 25.5% at matching +4 90th-percentile totals, while the median remains at the anchor.

## Forecast construction and assumptions

For DRC, central weekly reported cases are 650, 670, 690 and 710. This is a modest continuation from the recent 540–579 weekly range, rather than projecting the +839 reporting jump. Central weekly deaths are 330, 340, 350 and 365; intervals expand by horizon for reporting revisions, incomplete surveillance, access constraints, and unresolved count discrepancies. No turning point is imposed because the reported series does not support one.

For Uganda, weekly case and death medians are zero because its frozen series is unchanged and the domestic chain is contained, but non-zero upper intervals preserve an explicitly labelled cross-border re-detection/reintroduction reporting tail. These are not estimates of importation risk, transmission, or true burden. No under-ascertainment adjustment is applied anywhere.

For each quantile separately, cumulative count at horizon *h* equals the anchor plus the running sum of weekly-new reported counts. Hence the cumulative bands are bands on cumulative increments and never fall below the anchor.

## Checks

The script asserts the exact header; 32 total rows and 16 rows per country; Sunday horizons; non-negative integer values; `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`; widening weekly and cumulative 90% widths; anchor-plus-running-sum arithmetic; and the stated DRC matching-quantile cumulative CFR band. It writes no operational biological or clinical material.
