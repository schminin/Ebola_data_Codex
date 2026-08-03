# Recoverable reporting-delay nowcast — 3 August 2026

## Scope and frame

This offline, counts-only output estimates **recoverable reporting delay** for the most recent occurrence-week cohort.  It is not a four-week count forecast and it is not an estimate of cases or deaths permanently missed by surveillance.  `forecast_date` is the supplied run date, 2026-08-03; the most recent reporting week is Sunday 26 July--Saturday 1 August 2026, so `current_week_ending = 2026-08-01`.  The +1 to +4 horizons therefore end on 08, 15, 22, and 29 August.

The active countries specified in the task are DRC and Uganda, so both are retained.  Uganda is not treated as a medevac-only country: its latest numerical snapshot records 5 local cases in addition to 15 imported cases.  There is no processed source for another active country.

The DRC anchor is 2026-08-01, the last row of the national daily series.  The Uganda anchor is 2026-07-28, the last date of both its case series and numerical snapshot and the dashboard-as-of date in its metadata.  Uganda consequently lacks source observations for 29 July--1 August (four of the seven target-week days), despite the common frozen-data issue time of 2026-08-03T14:42:20Z.

## Files actually read

* `data/processed/DRC_numerical_data_daily.csv`: national cumulative confirmed cases, deaths, recovered cases, suspected cases, isolation, and under-investigation through 01 August.
* `data/processed/DRC_numerical_data_daily_metadata.json`: identifies the daily INSP series and records the 01 August fallback report (No. 79), with 3,748 confirmed cases and 1,657 confirmed deaths.  The metadata also shows that the directly downloaded component series stop on 31 July, so the final row is a documented fallback rather than a hidden revision vintage.
* `data/processed/uganda/numerical_data_uganda_cases.csv`: daily reported case increments through 28 July.
* `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json`: 28 July snapshot / dashboard date, including 20 confirmed cases, 2 deaths, 5 local and 15 imported cases, 0 current admissions, 0 contacts under follow-up, and 2,482 persons tested.
* `data/processed/outdated_INSP_reports.csv`: one superseded 19 May filename, which is not a numerical revision.
* `reasoning/2026-07-28_future-underreporting.md` and `prior_forecasts/future_underreporting/2026-07-28.csv`: compatible prior only.  Their values were not copied; they establish that the preceding output had already identified the absence of onset-date, laboratory-turnaround, and repeated-vintage data.

No processed file links a report date to an onset/occurrence date, measures laboratory turnaround, or gives a matched sequence of historical revisions for the same weekly cohort.  Thus the data measure reporting-time volatility and structural truncation, not a directly observed delay distribution.  The wide intervals below expressly reflect that limitation; no internet or remembered delay distribution is used.

## Reporting-time evidence and hand arithmetic

### DRC

All arithmetic uses cumulative values in `DRC_numerical_data_daily.csv`.

* Previous completed reporting week (19--25 July): cases `3,200 - 2,344 = 856`; deaths `1,405 - 930 = 475`.
* Target reporting week (26 July--01 August): cases `3,748 - 3,200 = 548`; deaths `1,657 - 1,405 = 252`.
* Relative to the immediately preceding week, the target week's observed reports are `548 / 856 = 0.640` for cases and `252 / 475 = 0.531` for deaths.  This abrupt reduction at the right edge is compatible with incomplete reporting but cannot be separated from a real reduction in occurrence from these aggregate data.
* The prior week contains an unmistakable dated reporting pulse: 22 July cases are `2,905 - 2,536 = 369` and deaths are `1,269 - 1,033 = 236`.  The 19--21 July case changes were `79`, `50`, and `63`, mean `(79 + 50 + 63) / 3 = 64.0`; deaths were `37`, `32`, and `34`, mean `34.3`.  Hence the 22 July release was `369 / 64.0 = 5.77` times the preceding case pace and `236 / 34.3 = 6.88` times the death pace, accounting for `369 / 856 = 0.431` of that week's cases and `236 / 475 = 0.497` of its deaths.  It is a report-time pulse, not a measured occurrence-week backlog dump.
* Do not read 30 July as a one-day pulse: the series jumps from 27 to 30 July.  Its `3,605 - 3,360 = 245` cases and `1,587 - 1,487 = 100` deaths span three unobserved calendar dates, equivalent only to `245 / 3 = 81.7` cases/day and `100 / 3 = 33.3` deaths/day.  This guards against falsely creating a second measured backlog signal.
* Under-investigation is `13,988 - 13,882 = 106` higher on 01 August than on 27 July, while isolation is `690 - 733 = -43`.  These are workload indicators, not future confirmed cases.

The latest weekly point is intrinsically right-truncated and comes after a strongly lumpy earlier reporting week.  I therefore place most recoverable DRC clearance in weeks +1 and +2, retain a material +3/+4 tail, and set deaths higher/slower than cases because the empirical pulse was proportionally larger for deaths and retrospective death attribution is an additional reporting stage.  This last metric distinction is cautious judgement, not a measured linkage.

### Uganda

`numerical_data_uganda_cases.csv` has zero new cases on every listed date from 22 June through 28 July: 37 listed zero-report dates, including all observed target-week dates, 26--28 July.  Thus the observed target-week increment is `20 - 20 = 0`.  The 17, 20, 21, and 28 July numerical snapshots are unchanged at 20 cases, 2 deaths, 0 admissions, 0 contacts under follow-up, and 2,482 tested.  There is no report-date pulse and no numerical revision in the supplied Uganda files.

The four unobserved target-week days are direct right truncation, strengthened by the dashboard being six calendar days behind the supplied issue date.  The long zero run and quiet snapshot favour a shorter recoverable tail conditional on a current-week event than in DRC, but do not demonstrate zero true incidence.  Sparse deaths (two cumulative) and the same stale anchor justify a wider, higher death-delay interval.

## Selected median reporting-delay PMF

Each entry is a fraction of the true 26 July--01 August occurrence-week cohort.  `missing at week end` is the headline `unreported_this_week`; +1...+4 are *incremental* late reports, not cumulative reports.  The final column is the residual after four weeks, which may include later reports and is only a bridge to a separately estimated permanent undercount.

| Country / metric | missing at week end | +1 | +2 | +3 | +4 | residual after +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.520 | 0.240 | 0.130 | 0.075 | 0.035 | 0.040 |
| DRC deaths | 0.600 | 0.220 | 0.160 | 0.100 | 0.050 | 0.070 |
| Uganda cases | 0.540 | 0.250 | 0.130 | 0.070 | 0.030 | 0.060 |
| Uganda deaths | 0.620 | 0.240 | 0.160 | 0.100 | 0.050 | 0.070 |

Median conservation and cumulative residuals, calculated by hand:

* DRC cases: `0.240 + 0.130 + 0.075 + 0.035 + 0.040 = 0.520`; residuals are `0.520 - 0.240 = 0.280`, then `0.150`, `0.075`, and `0.040`.
* DRC deaths: `0.220 + 0.160 + 0.100 + 0.050 + 0.070 = 0.600`; residuals are `0.380`, `0.220`, `0.120`, `0.070`.
* Uganda cases: `0.250 + 0.130 + 0.070 + 0.030 + 0.060 = 0.540`; residuals are `0.290`, `0.160`, `0.090`, `0.060`.
* Uganda deaths: `0.240 + 0.160 + 0.100 + 0.050 + 0.070 = 0.620`; residuals are `0.380`, `0.220`, `0.120`, `0.070`.

All interval endpoints are evidence-bounded judgement intervals around these PMFs, ordered `lo90 <= lo50 <= median <= hi50 <= hi90` within `[0,1]`.

## Implied late releases for context only

For DRC, mechanically inverting the reported target-week totals gives an illustrative cohort size of `548 / (1 - 0.520) = 1,141.7` cases and `252 / (1 - 0.600) = 630.0` deaths.  The median case late releases are `1,141.7 x (0.240, 0.130, 0.075, 0.035) = (274.0, 148.4, 85.6, 40.0)`, with `45.7` still absent after +4.  The median death releases are `630.0 x (0.220, 0.160, 0.100, 0.050) = (138.6, 100.8, 63.0, 31.5)`, with `44.1` still absent after +4.  These are not forecasts of future counts because report-date totals cannot assign reports to this occurrence cohort.

Uganda has zero reported additions through the 28 July anchor and four unobserved target-week days, so a total inversion is not defined.  Conditional per 100 true cohort events, its PMF gives 25, 13, 7, and 3 late case reports (6 residual after +4), and 24, 16, 10, and 5 late death reports (7 residual after +4).  That conditional scaling does not assert that 100 events occurred.

## Checks

`forecasts/future_underreporting/2026-08-03.csv` has the required 13-column header and 36 data rows (18 for each country).  All fractions are three-decimal values in `[0,1]`; the four hand calculations above verify median conservation and non-increasing residuals.  Each CSV row has ordered 50% and 90% endpoints.  The `still_unreported_fraction` at +4 is a four-week residual, not a permanent-undercount estimate.
