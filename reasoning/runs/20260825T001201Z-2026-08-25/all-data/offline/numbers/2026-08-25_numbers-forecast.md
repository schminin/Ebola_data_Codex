# Four-week reported-count forecast: 2026-08-25

## Scope and frame

This is an offline, population-level forecast of **reported confirmed case and death counts**, not infections, under-ascertainment, spillover probabilities, or curve-shape change. The run context sets `forecast_date = 2026-08-25`, issue time `2026-08-25T00:24:36Z`, source commit `ba6be5703853bc3ad61de0b043758df6e326a461`, and task `numbers`.

The affected-country set is **DRC and Uganda**. Uganda is retained because its chain is contained/near-zero but not formally closed in the supplied context; recovered/medevac-only countries are excluded. Sunday is the reporting week-ending used here. The four Sundays on or after the forecast date are 2026-08-30, 2026-09-06, 2026-09-13, and 2026-09-20. `+0` is each country anchor. The first DRC increment spans 10 anchor-to-Sunday days; subsequent increments span seven days. Uganda's much older anchor makes the first increment a 33-day reporting gap, which is explicitly reflected in its wider upper tail.

## Sources actually read

Numerical sources:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`.
- Calibration-only prior: `reasoning/2026-08-18_numbers-forecast.md` and `prior_forecasts/numbers/2026-08-18.csv`; neither was copied.

High-level population-health context read:

- `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`.
- `data/web_research/acceptance_summary.json`, `effectiveness_summary.json`, `other_findings_summary.json`, and `flexible_summary.json`.
- `data/processed/README_bdbv2026_mobility_data.md`, `data/raw/bdbv2026_mobility_data/manifest.json`, and `data/raw/bdbv2026_mobility_data/data/cross-border-movements/README.md`.

The read summaries support ongoing geographic transmission in DRC, inconsistent reporting/harmonisation, incomplete contact follow-up, and access/community constraints. They also describe continued Uganda exposure but no newer Uganda numerical snapshot. The mobility review describes the border/mobility data as static or historical rather than a time-aligned national weekly surveillance series; it is therefore used only to justify retained upside uncertainty, not as a numerical forcing term. No operational biological, laboratory, clinical, or protocol material was used.

## Anchors and reconciliation

| Country | Anchor date | Confirmed cases | Confirmed deaths | Basis |
|---|---:|---:|---:|---|
| DRC | 2026-08-20 | 5,375 | 2,557 | Latest reliable original-series pair in DRC metadata, matching the daily row |
| Uganda | 2026-07-28 | 20 | 2 | Latest local dashboard-derived snapshot |

The DRC CSV contains later fallback/reconciliation rows that are not a coherent cumulative series (for example, `2026-08-22,2642,2065`). The metadata identifies the original-series latest values as 5,375 cases and 2,557 deaths on 20 August, so those are the anchor; the malformed fallback is not extrapolated. Uganda's case series has 20 confirmed cases from 21 June through 28 July, and its numerical-values snapshot gives two deaths on 28 July.

## Recent dynamics and hand arithmetic

DRC Sunday-to-Sunday reported changes from the daily series are:

- 2026-07-20 to 2026-07-27: cases `3360 - 2473 = 887`; deaths `1487 - 999 = 488`.
- 2026-07-27 to 2026-08-03: cases `3874 - 3360 = 514`; deaths `1751 - 1487 = 264`.
- 2026-08-03 to 2026-08-10: cases `4449 - 3874 = 575`; deaths `2061 - 1751 = 310`.
- 2026-08-10 to 2026-08-17: cases `5105 - 4449 = 656`; deaths `2420 - 2061 = 359`.
- Latest endpoint check, 2026-08-15 to 2026-08-20: cases `5375 - 4945 = 430` over five days and deaths `2557 - 2325 = 232` over five days.

The three latest complete weekly case changes average `(514 + 575 + 656) / 3 = 581.7`; their weekly sequence rises by `575 - 514 = 61` then `656 - 575 = 81`. The latest five-day rate is `430 / 5 = 86.0` reported cases/day, close to the latest complete-week rate `656 / 7 = 93.7` cases/day. There is no data-supported turning point. I use central DRC reporting increments of 900 cases for the 10-day first interval (90/day), then 700, 720, and 740 for the next weekly intervals; this is a modest continuation of the recent reported level rather than an exponential fit.

For Uganda, the last non-zero case increment in `numerical_data_uganda_cases.csv` is one case on 2026-06-21; every listed date through 2026-07-28 remains at 20. The median future path is thus zero. The 50% and 90% upper paths are deliberately non-zero and widen because the anchor is 28 days older than the forecast date and DRC transmission/cross-border exposure remain active in the supplied summaries.

## Deaths and CFR compatibility

DRC's anchor crude reported ratio is `2557 / 5375 = 0.476`, or 47.6%. Recent reported ratios are `264 / 514 = 51.4%`, `310 / 575 = 53.9%`, `359 / 656 = 54.7%`, and the latest five-day endpoint `232 / 430 = 54.0%`. Using deaths as a lag-informed reported-count series, central future ratios are `490 / 900 = 54.4%`, `380 / 700 = 54.3%`, `390 / 720 = 54.2%`, and `400 / 740 = 54.1%`. The central death forecast therefore sits in the recent observed 51%–55% reporting-ratio range, while its wider bands cover reporting and surveillance uncertainty.

Uganda's observed crude ratio is `2 / 20 = 10%`, too little data for a stable rate. Its median deaths remain zero; the 90% cumulative upper additions of 1, 2, 4, and 7 deaths accompany 5, 13, 25, and 41 case additions, respectively (about 20%, 15%, 16%, and 17%). This is a deliberately conservative small-count upper tail rather than a claim of changed fatality.

## Forecast construction and assumptions

- The CSV reports non-negative integer increments and cumulative reported confirmed totals. `lo50`/`hi50` are the 25th/75th percentiles and `lo90`/`hi90` are the 5th/95th percentiles.
- Cumulative paths are exactly the anchor plus running sums of the corresponding new-count quantile path. DRC case median, for example, is `5375 + 900 = 6275`, then `6275 + 700 = 6975`, `+720 = 7695`, and `+740 = 8435`.
- DRC uncertainty is wider at longer horizons because of volatile increments, malformed/reconciled tail rows, delayed/incomplete reporting, and documented response constraints. The central trend is not forced downward.
- Uganda's stale local series makes a defensible positive central trend unavailable. Its zero median is retained, with non-zero widening upper tails rather than a falsely certain zero forecast.
- Forecasts are for reported counts only. No under-ascertainment correction, spillover forecast, intervention-effect multiplier, or mobility multiplier is applied.

## Self-check

- The CSV has the requested header and 32 rows: 16 per country (cases/deaths × new/cumulative × four horizons).
- All values are non-negative integers and each row satisfies `lo90 <= lo50 <= median <= hi50 <= hi90`.
- Cumulative medians and interval endpoints equal the stated anchor plus the matching running new-count sums; all DRC cumulative values are at least 5,375 cases or 2,557 deaths, and all Uganda cumulative values are at least 20 cases or 2 deaths.
- Interval widths are non-decreasing across horizons for the cumulative forecasts; the DRC weekly-new bands also widen. Uganda uses discrete small-count bands, so early adjacent new-death bands can tie, while their cumulative uncertainty widens.
- The DRC central death path remains in the data-supported recent reported ratio range; Uganda is explicitly marked as too thin for a stable CFR estimate.
