# Reported-count forecast — 2026-08-18

## Scope and issue time

This is a four-week probabilistic forecast of **reported weekly-new and cumulative confirmed cases and confirmed deaths**. It does not estimate total infections, curve-shape change, spillover probability, or under-ascertainment. The forecast date is 2026-08-18; the frozen issue time is 2026-08-18T00:22:18Z and the supplied source commit is `f452e5bd3886c550a345dbefcae53b4c5e62c6cc`. Affected countries specified for this run are the Democratic Republic of the Congo (DRC) and Uganda.

The reporting week-endings are Sundays: 2026-08-23, 2026-08-30, 2026-09-06, and 2026-09-13. `+0` is the country-specific anchor. Thus `days_from_anchor` is 12, 19, 26, and 33 for DRC, and 26, 33, 40, and 47 for Uganda.

## Evidence and anchors

| Country | Anchor date | Confirmed cases | Confirmed deaths | Basis |
|---|---:|---:|---:|---|
| DRC | 2026-08-11 | 4,566 | 2,128 | `data/processed/DRC_numerical_data_daily.csv`; corroborating provenance and source URLs are retained in `data/processed/DRC_numerical_data_daily_metadata.json`: [confirmed cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed deaths](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), both dated 2026-08-11. |
| Uganda | 2026-07-28 | 20 | 2 | `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`. The frozen metadata identifies the dashboard as-of date as 2026-07-28; it retains no upstream URL, so none is inferred or substituted. |

The DRC rows after 11 August were not used as anchors: they contain incompatible values (for example, a confirmed-case value of 1 on 12--14 August and a confirmed-death value of 4,194 on 15 August), while the metadata identifies 11 August as the latest date and 4,566/2,128 as the latest values in both upstream series. This is a data-parsing/reconciliation artifact rather than credible reported-count movement.

All four supplied qualitative summary files were read: `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`. Their report histories contain INSP, WHO AFRO, and Africa CDC material through 2026-08-16. The population-level findings used were incomplete and internally inconsistent DRC reporting in early August, uneven contact follow-up and surveillance coverage, and continuing access/community constraints; these widen the DRC predictive bands. For Uganda, the summaries record that all listed contacts had completed follow-up and none was active in early July, while the numerical dashboard is stale. No operational biological, diagnostic, or clinical material was used. The 2026-08-12 prior reasoning/CSV were read only as a calibration comparator and were not copied.

## Quantitative read and construction

For DRC, reported cumulative confirmed cases rose from 3,748 on 1 August to 4,566 on 11 August: `(4,566 - 3,748) / 10 = 81.8` cases per calendar day. Reported deaths rose from 1,657 to 2,128 over the same interval: `(2,128 - 1,657) / 10 = 47.1` deaths per day. The last reliably observed five calendar days for cases (6--11 August) add 446 cases, or `89.2/day`; therefore the central weekly case path of 620, 640, 660, 680 retains the observed increasing reported-count pace rather than imposing a turn. Its central death path is 330, 340, 350, 360 weekly; deaths are projected as a separately lag-compatible reported series, not as same-day clinical outcomes.

The anchor reported CFR is `2,128 / 4,566 = 46.6%`; the 1--11 August matched increment ratio is `471 / 818 = 57.6%`, subject to reporting timing. At +4, the five matched cumulative-increment paths have case/death ratios of `440/890 = 49.4%`, `980/1,760 = 55.7%`, `1,380/2,600 = 53.1%`, `1,830/3,410 = 53.7%`, and `2,640/5,450 = 48.4%`. The corresponding total reported CFR range is 47.1--49.6%, keeping the forecast within the observed anchor/recent reporting band while allowing wide count uncertainty.

Uganda has no daily reported confirmed cases from 22 June through its 28 July freeze, and its snapshot has 20 cases and 2 deaths (anchor reported CFR 10%). Its median weekly new count remains zero. Because the anchor is 21 days old at forecast issue and DRC transmission remains ongoing, positive upper tails are retained: by +4 the 90% cumulative upper endpoints are 60 reported cases and 8 reported deaths. Those tails express reported-count uncertainty, not a claim of a new chain.

For each country, metric, and horizon, the CSV uses integer weekly-increment quantiles `(median, q25, q75, q05, q95)`. Each cumulative quantile is calculated as `anchor + sum(weekly-new quantile through that horizon)`. This preserves the required relationship between new and cumulative rows and yields non-negative, ordered bands; cumulative 90% bands widen across all horizons.

## Output and checks

The standard-library calculation and validation script is `tmp/numbers_forecast_2026-08-18.py`. It wrote `forecasts/numbers/2026-08-18_full.csv` and asserts the exact header, 32 total rows / 16 rows per country, non-negative integer values, quantile ordering, non-shrinking cumulative 90% widths, cumulative values at least as large as anchors, and exact anchor-plus-running-new arithmetic. The script completed successfully.
