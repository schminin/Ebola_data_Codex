# Recoverable reporting-delay nowcast — 28 July 2026

## Scope and frame

This is an offline, counts-only nowcast of **recoverable reporting delay** for the most recent occurrence-week cohort. It is neither a four-week count forecast nor an estimate of cases or deaths permanently missed by surveillance. `forecast_date` is the supplied run date, 2026-07-28. I use the reporting week Sunday 19 July through Saturday 25 July 2026, hence `current_week_ending = 2026-07-25`; horizons +1 to +4 end on 01, 08, 15, and 22 August.

The active affected countries specified in the task are DRC and Uganda, and both are retained. Uganda is not excluded as a medevac-only setting: its latest numerical snapshot records 5 local cases as well as 15 imported cases. There are no data for another currently transmitting country in this repository.

The DRC anchor is 2026-07-25, the final DRC daily row. The Uganda anchor is 2026-07-21, the final date in both Uganda processed series and the dashboard-as-of date in its metadata. Thus the final four days (22--25 July) of Uganda's current reporting week are structurally unavailable at the anchor. The one-day-old prior reasoning note (`reasoning/2026-07-27_future-underreporting.md`) was read as a prior only; the numerical evidence and calculations below were independently re-read from the processed files for this dated output.

## Repository evidence and limits

Files read:

* `data/processed/DRC_numerical_data_daily.csv`: national cumulative confirmed cases, deaths, isolation, and under-investigation values through 25 July.
* `data/processed/DRC_numerical_data_daily_metadata.json`: identifies the processed daily INSP series and confirms final values of 3,200 confirmed cases and 1,405 deaths on 25 July.
* `data/processed/uganda/numerical_data_uganda_cases.csv`: reported daily case increments and cumulative cases through 21 July.
* `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json`: 21 July snapshot and its dashboard date, including 20 cases, 2 deaths, 5 local and 15 imported cases, zero current admissions and contacts under follow-up, and 2,482 tested.
* `data/processed/outdated_INSP_reports.csv`: one superseded 19 May filename record, not a numeric vintage; it does not quantify a revision.

The listed `data/{context,spread,npi,pharma}-summaries/` and `data/web_research/` directories are absent. No supplied file links report date to onset date, records laboratory turnaround, or supplies repeated vintages of a matching weekly cohort. Therefore there is no measured onset-to-report distribution, lab-backlog magnitude, or historical revision rate to calculate. Intervals explicitly remain broad for those missing signals; no internet material or remembered delay distribution is used.

## Observed reporting-time signal and hand arithmetic

### DRC

All figures here are from the cumulative columns in `DRC_numerical_data_daily.csv`.

* Previous completed week (12--18 July): cases `2,344 - 1,926 = 418`; deaths `930 - 702 = 228`.
* Current week (19--25 July): cases `3,200 - 2,344 = 856`; deaths `1,405 - 930 = 475`.
* Thus the current reported weekly total is `856 / 418 = 2.05` times the prior case total and `475 / 228 = 2.08` times the prior death total.
* The 22 July daily change is `2,905 - 2,536 = 369` cases and `1,269 - 1,033 = 236` deaths. For 19--21 July, daily case increments are `79`, `50`, and `63`, mean `(79 + 50 + 63) / 3 = 64.0`; death increments are `37`, `32`, and `34`, mean `34.3`. The 22 July release is consequently `369 / 64.0 = 5.77` times the immediately preceding case pace and `236 / 34.3 = 6.88` times the death pace. It supplies `369 / 856 = 0.431` of the reported current-week cases and `236 / 475 = 0.497` of its deaths.
* The recorded under-investigation value is `12,010 - 10,517 = 1,493` higher on 25 July than on 18 July; isolation is `773 - 724 = 49` higher. These are workload signals, not confirmed future cases.

The 22 July pulse is a report-time catch-up signal but the files do not assign its cases/deaths to occurrence dates, so it cannot be called a measured backlog dump. Together with the twofold weekly increase and unresolved-workload growth, it supports substantial current-cohort incompleteness with most recoverable catch-up in weeks +1 and +2. Death attribution receives a higher missing fraction and slower tail because the same pulse is relatively larger for deaths and its cumulative series provides an additional attribution/reporting stage; this is a cautious inference, not a measured death-delay linkage.

### Uganda

`numerical_data_uganda_cases.csv` reports a single new case on 21 June and zero new cases on every date from 22 June through 21 July: 30 consecutive calendar days of zero increments. It therefore reports `20 - 20 = 0` additions over the observed 19--21 July portion of the target week. The 17, 20, and 21 July snapshots are unchanged at 20 cumulative cases, 2 deaths, 0 admissions, 0 contacts under follow-up, and 2,482 tested. There is no reported backlog pulse or numerical revision in the supplied Uganda files.

The missing 22--25 July source days are direct right-truncation, whereas the long zero run and quiet admissions/contact indicators favour faster catch-up conditional on a current-week event than for DRC. They do not establish that incidence is zero. Sparse deaths (two cumulative) and the stale anchor make the death estimate particularly uncertain, giving it a wider high-delay tail than cases.

## Chosen median delay PMF and conversion to output fields

Each number is a fraction of the true 19--25 July occurrence-week cohort. `missing at week end` is the headline `unreported_this_week`; +1 through +4 are incremental `late_report_fraction` values, not cumulative releases. The final column is the median `still_unreported_fraction` after four weeks.

| Country / metric | missing at week end | +1 | +2 | +3 | +4 | still missing after +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.460 | 0.220 | 0.110 | 0.060 | 0.030 | 0.040 |
| DRC deaths | 0.530 | 0.210 | 0.140 | 0.080 | 0.040 | 0.060 |
| Uganda cases | 0.340 | 0.180 | 0.080 | 0.040 | 0.015 | 0.025 |
| Uganda deaths | 0.420 | 0.200 | 0.100 | 0.060 | 0.025 | 0.035 |

Median conservation and residual calculations (shown by hand):

* DRC cases: `0.220 + 0.110 + 0.060 + 0.030 + 0.040 = 0.460`; residuals are `0.460 - 0.220 = 0.240`, then `0.130`, `0.070`, `0.040`.
* DRC deaths: `0.210 + 0.140 + 0.080 + 0.040 + 0.060 = 0.530`; residuals are `0.320`, `0.180`, `0.100`, `0.060`.
* Uganda cases: `0.180 + 0.080 + 0.040 + 0.015 + 0.025 = 0.340`; residuals are `0.160`, `0.080`, `0.040`, `0.025`.
* Uganda deaths: `0.200 + 0.100 + 0.060 + 0.025 + 0.035 = 0.420`; residuals are `0.220`, `0.120`, `0.060`, `0.035`.

The CSV's 50% and 90% limits are evidence-bounded judgement intervals around this PMF. They allow both a prompt clearance and a longer reporting drag because the available aggregate data cannot match reports to their occurrence week. Every endpoint is inside `[0,1]` and ordered `lo90 <= lo50 <= median <= hi50 <= hi90`.

## Implied late releases for context only

For DRC, the reported target-week totals permit a purely illustrative inversion. Cases: `856 / (1 - 0.460) = 1,585.2` implied cohort events, so median releases are `1,585.2 x (0.220, 0.110, 0.060, 0.030) = (348.7, 174.4, 95.1, 47.6)` and `1,585.2 x 0.040 = 63.4` still absent after +4. Deaths: `475 / (1 - 0.530) = 1,010.6`, giving `(212.2, 141.5, 80.8, 40.4)` late reports and `60.6` still absent after +4. These are not predictions of future counts: date-of-report increments cannot identify the occurrence cohort.

Uganda has zero reported additions in the observed 19--21 July segment and no data for 22--25 July, so a reported-total inversion would divide by zero and is inappropriate. Per 100 true target-week events, the PMF implies 18, 8, 4, and 1.5 late case reports (2.5 absent after +4), and 20, 10, 6, and 2.5 late death reports (3.5 absent after +4). This conditional scale is not an assertion that 100 events occurred.

`still_unreported_fraction` at +4 is only the residual after the four-week window: it can include reports arriving later and is the bridge to, but is not an estimate of, separately modelled permanent undercount.

## Output checks

`forecasts/future_underreporting/2026-07-28.csv` has the specified 13-column header and 36 data rows (18 each for DRC and Uganda). All values are three-decimal fractions in `[0,1]`. The four hand calculations above verify the median conservation identities; their listed residuals are non-increasing. Each interval row was checked against the stated endpoint ordering.
