# Recoverable reporting-delay nowcast — 27 July 2026

## Scope and frame

This is an offline, counts-only nowcast of recoverable reporting delay, not a forecast of four-week case or death counts and not an estimate of permanent under-ascertainment. `forecast_date` is 2026-07-27 (the supplied run date). The current reporting week is Sunday 19 July through Saturday 25 July 2026, so `current_week_ending` is 2026-07-25; horizons +1 through +4 end on 01, 08, 15, and 22 August.

DRC is anchored on 2026-07-25, the last row of `data/processed/DRC_numerical_data_daily.csv`. Uganda is anchored on 2026-07-21, the last date of both Uganda processed series and the dashboard date recorded in `data/processed/uganda/numerical_data_uganda_metadata.json`; its last four days of the 19--25 July week are therefore structurally right-truncated. Both DRC and Uganda are included as the active affected countries specified for this run. Uganda is not treated as a medevac-only country: the 21 July Uganda snapshot records 5 local cases as well as 15 imported cases. No other country data are present.

## Files read and data limits

* `data/processed/DRC_numerical_data_daily.csv` — daily national cumulative confirmed cases, deaths, suspected/in-isolation, and under-investigation counts through 25 July.
* `data/processed/DRC_numerical_data_daily_metadata.json` — identifies the DRC source as INSP processed daily series and confirms the 25 July latest values (3,200 confirmed cases and 1,405 deaths).
* `data/processed/uganda/numerical_data_uganda_cases.csv` — reported daily case increments and cumulative cases through 21 July.
* `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json` — 21 July Uganda snapshot, including 20 cases, 2 deaths, 5 local cases, 15 imported cases, 0 current admissions, 0 active contacts, and 2,482 tested.
* `data/processed/outdated_INSP_reports.csv` — contains only one superseded 19 May filename record, not a numeric vintage. It supplies no usable prior-week numeric revision measure.

`data/{context,spread,npi,pharma}-summaries/` and `data/web_research/` are absent, as is a prior `reasoning/*_future-underreporting.md`. There is also no onset-date series, report-date/onset-date linkage, laboratory turnaround series, or repeated data vintage in the available files. Consequently the estimates below use only the observed reporting-time pulse, source freshness, and workload indicators; the missing direct delay evidence is represented by broad intervals. No external data were used.

## Observed truncation and catch-up signal

### DRC

All arithmetic below is from the DRC cumulative columns.

* Previous completed week, 12--18 July: cases `2,344 - 1,926 = 418`; deaths `930 - 702 = 228` (18 July minus 11 July).
* Current week, 19--25 July: cases `3,200 - 2,344 = 856`; deaths `1,405 - 930 = 475` (25 July minus 18 July). Thus reported weekly totals rose `856 / 418 = 2.05` fold for cases and `475 / 228 = 2.08` fold for deaths.
* The 22 July increment was `2,905 - 2,536 = 369` cases and `1,269 - 1,033 = 236` deaths. The preceding 19--21 July mean daily increments were `(79 + 50 + 63) / 3 = 64.0` cases and `(37 + 32 + 34) / 3 = 34.3` deaths. Thus the 22 July release was `369 / 64.0 = 5.77` times the immediately preceding case pace and `236 / 34.3 = 6.88` times the death pace; it alone is `369 / 856 = 0.431` of current-week reported cases and `236 / 475 = 0.497` of current-week reported deaths.
* The recorded under-investigation workload rose `12,010 - 10,517 = 1,493` from 18 to 25 July, while suspected cases in isolation rose `773 - 724 = 49`. These are operational workload markers, not confirmed future cases.

The sharp pulse, the twofold reported-week rise, and large unresolved investigation count support substantial current-cohort incompleteness and a predominantly 1--2 week catch-up. The larger death fraction and longer tail reflect that deaths are confirmed/attributed through an additional reporting process; the source contains no direct linkage from a death to its occurrence date, so this is deliberately uncertain.

### Uganda

The Uganda daily case file records one new case on 21 June, then `0` on each date 22--30 June and 01--21 July: 30 consecutive zero-increment calendar days through the 21 July anchor. It therefore reports `20 - 20 = 0` additions for the observed 19--21 July portion of the current week. The 21 July snapshot has 20 cumulative confirmed cases, 2 deaths, 0 current admissions, 0 active contacts under follow-up, and 2,482 tested; the same snapshot is repeated for 17, 20, and 21 July.

There is no observed Uganda backlog dump or retrospective revision in the supplied data. The 22--25 July portion is missing because the source stops on 21 July, which is the direct right-truncation signal. Conditional on a true current-week event, the long zero run and testing/contact indicators favour faster 1--2 week reporting than DRC, but the stale anchor and only two recorded deaths make the uncertainty especially wide. This is not evidence that true incidence is zero or that any missing cases are permanent.

## Chosen median delay PMF and mapping

Each row is a fraction of the true occurrence-week cohort. Horizon 0 is the fraction absent from the week-ending report. The four `late_report_fraction` values are incremental shares arriving in each subsequent week; the final residual is still absent after four weeks and is only the bridge to a separately estimated permanent-undercount tail.

| Country / metric | missing at week end | +1 | +2 | +3 | +4 | still missing after +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.460 | 0.220 | 0.110 | 0.060 | 0.030 | 0.040 |
| DRC deaths | 0.530 | 0.210 | 0.140 | 0.080 | 0.040 | 0.060 |
| Uganda cases | 0.340 | 0.180 | 0.080 | 0.040 | 0.015 | 0.025 |
| Uganda deaths | 0.420 | 0.200 | 0.100 | 0.060 | 0.025 | 0.035 |

Hand checks of median coherence:

* DRC cases: `0.220 + 0.110 + 0.060 + 0.030 + 0.040 = 0.460`; still missing is `0.240, 0.130, 0.070, 0.040`.
* DRC deaths: `0.210 + 0.140 + 0.080 + 0.040 + 0.060 = 0.530`; still missing is `0.320, 0.180, 0.100, 0.060`.
* Uganda cases: `0.180 + 0.080 + 0.040 + 0.015 + 0.025 = 0.340`; still missing is `0.160, 0.080, 0.040, 0.025`.
* Uganda deaths: `0.200 + 0.100 + 0.060 + 0.025 + 0.035 = 0.420`; still missing is `0.220, 0.120, 0.060, 0.035`.

These are explicit reporting-delay PMFs, not copied permanent-undercount values. The 50% and 90% intervals in the CSV are subjective evidence-bounded uncertainty envelopes: DRC allows both a more immediate clearance and a persistent backlog because the aggregate series cannot assign the 22 July dump to an occurrence week; Uganda allows a wide high-delay tail because 22--25 July are not yet published and deaths are sparse. All interval endpoints are strictly inside 0 and 1 and ordered `lo90 <= lo50 <= median <= hi50 <= hi90`.

## Counts only as context, not a forecast

For DRC, scaling the 856 reported current-week cases by its on-time share (`1 - 0.460 = 0.540`) gives an illustrative cohort of `856 / 0.540 = 1,585.2`. Its median late case releases would be about `1,585.2 x (0.220, 0.110, 0.060, 0.030) = (348.7, 174.4, 95.1, 47.6)`, with about `63.4` still absent after four weeks. Similarly, `475 / (1 - 0.530) = 1,010.6` illustrative deaths gives late attribution of about `(212.2, 141.5, 80.8, 40.4)` and `60.6` remaining after four weeks. These inversions are contextual only: date-of-report cumulative increments are not an occurrence-date cohort.

For Uganda the observed current-week increment through its 21 July anchor is zero and 22--25 July are unavailable, so a reported-total inversion would divide by zero and would be misleading. Per 100 true current-week events, the median schedule instead implies 18, 8, 4, and 1.5 late case reports (2.5 still absent after +4), and 20, 10, 6, and 2.5 late death reports (3.5 still absent). This conditional scaling is not a claim of 100 events.

## Output validation

`forecasts/future_underreporting/2026-07-27.csv` has the required header and 36 data rows: 18 for DRC and 18 for Uganda. Fractions are three decimals, lie in [0,1], median residuals are non-increasing, and the hand checks above verify the required median conservation identities to three decimals.
