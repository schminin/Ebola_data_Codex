# Four-week reported-count forecast: 2026-08-18

## Scope and frame

This is an offline, population-level forecast of **reported confirmed case and death counts**. It is not a forecast of infections, biological characteristics, spillover, curve-shape change, or under-ascertainment. The run context gives `forecast_date = 2026-08-18`, shared issue time `2026-08-18T00:22:18Z`, frozen source commit `f452e5bd3886c550a345dbefcae53b4c5e62c6cc`, and task `numbers`. The currently affected-country set is DRC and Uganda: Uganda is retained as a contained/near-zero chain rather than treated as closed.

The next four Sunday reporting week-endings on or after the forecast date are 2026-08-23, 2026-08-30, 2026-09-06, and 2026-09-13. The CSV treats the first horizon as the first reporting increment after the anchor, then adds one reporting week at each subsequent Sunday. Day offsets from the country-specific anchors are DRC `12, 19, 26, 33` and Uganda `26, 33, 40, 47` days. `+0` is the anchor; every cumulative forecast is anchor plus the running sum of its displayed weekly-new quantile path.

## Sources actually read

Numerical evidence:

- `data/processed/DRC_numerical_data_daily.csv`, using `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`.
- `data/processed/DRC_numerical_data_daily_metadata.json`, which records the latest reliable DRC date/value pair as 2026-08-11, 4,566 cases and 2,128 deaths, and documents the later fallback/reconciliation problem.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`.
- Prior companion for calibration only: `reasoning/2026-08-12_numbers-forecast.md` and `prior_forecasts/numbers/2026-08-12.csv`. Neither was copied as the current forecast.

Population-health context and uncertainty evidence:

- `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, `data/pharma-summaries/pharma_summary.json`, and the read `data/web_research/*summary.json` files. The safe findings used were ongoing DRC transmission, delayed/uneven detection, incomplete contact listing and follow-up, data harmonisation problems, and response/access constraints through the latest summaries. These findings widen the intervals and argue against treating a short apparent change as a confirmed turning point.
- `data/processed/README_bdbv2026_mobility_data.md` and the local mobility manifest/files were read for recency and coverage. They describe static or historical mobility products, not a time-aligned national weekly surveillance series, so no mobility number is used as a forcing term.

Operational biological, laboratory, clinical-protocol, treatment-regimen, and experimental-implementation content was not used or reproduced.

## Anchors and reconciliation

| Country | Anchor date | Confirmed cases | Confirmed deaths | Basis |
|---|---:|---:|---:|---|
| DRC | 2026-08-11 | 4,566 | 2,128 | Latest reliable pair identified by the local processed DRC metadata and the corresponding daily rows |
| Uganda | 2026-07-28 | 20 | 2 | Latest local Uganda snapshot; case series and numerical-values snapshot |

The DRC CSV is not reliable as a simple cumulative series after 2026-08-11. For example, its later rows include `2026-08-12,1,1726,3979` and the metadata explicitly records a fallback change with the latest reliable original series at 2026-08-11. I therefore do not interpret the later shifted rows as cases or deaths, and I do not use them as an anchor. This is why the DRC anchor is earlier than the forecast run date. The Uganda series is static at 20 cumulative confirmed cases from 2026-06-21 through its latest listed date, 2026-07-28; its numerical-values snapshot gives 2 cumulative deaths.

## Recent dynamics and hand arithmetic

The DRC daily file gives these Sunday-to-Sunday cumulative changes:

- Cases/deaths, 2026-07-19 to 2026-07-26: `3262 - 2423 = 839` cases and `1437 - 967 = 470` deaths.
- Cases/deaths, 2026-07-26 to 2026-08-02: `3802 - 3262 = 540` cases and `1707 - 1437 = 270` deaths.
- Cases/deaths, 2026-08-02 to 2026-08-09: `4381 - 3802 = 579` cases and `2011 - 1707 = 304` deaths.
- Endpoint check over the latest reliable seven-day window, 2026-08-04 to 2026-08-11: `4566 - 3973 = 593` cases and `2128 - 1801 = 327` deaths. The daily death field is missing on 2026-08-06, so this endpoint change is treated as a broad check, not as a clean daily sum.

The latest two complete weekly case increments average `(540 + 579) / 2 = 559.5`; the corresponding death increments average `(270 + 304) / 2 = 287`. The latest complete-week case change is `579 / 540 - 1 = 7.2%`, while the prior change is `540 / 839 - 1 = -35.6%`. The latest seven-day endpoint is only `593 / 579 - 1 = 2.4%` above the preceding complete week. This is volatile, approximately level reported growth rather than a defensible exponential trend. I use a rounded central DRC case path of `600, 600, 590, 580`, with modest easing, and do not impose a sharp turning point.

For Uganda, the case series records the last non-zero daily increment as 1 on 2026-06-21 and then cumulative cases of 20 on every listed date through 2026-07-28. The central case path is therefore `0, 0, 0, 0`. Its 50% upper path is `1, 2, 2, 3`; its 90% upper path is `4, 6, 8, 10`, preserving upside uncertainty despite the zero median.

## Death path and CFR compatibility

The DRC anchor crude confirmed death-to-case ratio is `2128 / 4566 = 0.466`, or 46.6%. Recent complete-week ratios are `270 / 540 = 0.500` and `304 / 579 = 0.525`; the latest endpoint check is `327 / 593 = 0.551`, affected by the missing 2026-08-06 daily death field. The central death path `315, 315, 310, 305` corresponds to `315 / 600 = 52.5%`, `315 / 600 = 52.5%`, `310 / 590 = 52.5%`, and `305 / 580 = 52.6%`. This is a lag-informed reported-count relationship, not a same-cohort fatality estimate.

The DRC endpoint bands are deliberately broad but remain compatible with a roughly 49%-60% reported CFR band: 50% lower endpoints are `205/420 = 48.8%`, `195/400 = 48.8%`, `185/380 = 48.7%`, and `175/360 = 48.6%`; 50% upper endpoints are `430/780 = 55.1%`, `450/800 = 56.3%`, `475/830 = 57.2%`, and `500/860 = 58.1%`. The 90% lower endpoint ratios are 50% in each week, and the 90% upper endpoint ratios are `680/1250 = 54.4%`, `780/1450 = 53.8%`, `880/1650 = 53.3%`, and `980/1850 = 53.0%`.

Uganda's observed crude ratio is `2 / 20 = 10%`, but the denominator and recent incident-count data are small. Death medians remain zero. The 50% upper death path is `0, 0, 1, 1`; the 90% upper path is `1, 1, 2, 2`. The corresponding 90% cumulative upper additions are 1, 2, 4, and 6 deaths against 4, 10, 18, and 28 case additions, so the sparse-data upper tail remains compatible with the observed 10% ratio without pretending that a stable CFR has been estimated.

## Forecast construction and assumptions

- The CSV reports non-negative integer weekly reported confirmed increments and cumulative totals. For each country and metric, the 25th/75th percentile band is labelled `lo50/hi50`; the 5th/95th band is `lo90/hi90`.
- DRC intervals widen with horizon and are wider because of the non-monotone/malformed numerical tail, missing daily death entry, delayed detection, harmonisation issues, incomplete listing, and access constraints documented in the read repository summaries.
- Uganda's median remains zero because the latest local series has a long zero run. Its upper case tail grows with horizon rather than collapsing to zero; the death upper tail is kept small-count and consistent with the case tail.
- No mobility multiplier, spillover probability, intervention-effect multiplier, or under-ascertainment correction is applied. The output forecasts reported confirmed counts only.

## Self-check

- Header matches the requested schema and there are 32 rows: 16 per country.
- Countries are DRC and Uganda; each has cases/deaths × new/cumulative × four horizons.
- All values are non-negative integers and all rows satisfy `lo90 <= lo50 <= median <= hi50 <= hi90`.
- DRC cumulative cases are anchor 4,566 plus running case-new paths; DRC cumulative deaths are anchor 2,128 plus running death-new paths. Uganda cumulative cases are anchor 20 plus running case-new paths; Uganda cumulative deaths are anchor 2 plus running death-new paths.
- Cumulative intervals widen with horizon for both countries and metrics. Upper bounds remain non-zero where the median is zero.
- The DRC death path is compatible with the stated broad CFR band; Uganda's death tail is explicitly treated as sparse-data uncertainty.
- Every count used as an anchor or trend input traces to a repository file read in this run; forecast values are the documented hand-derived paths.
