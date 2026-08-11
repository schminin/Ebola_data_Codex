# Recoverable reporting-delay nowcast — 11 August 2026

## Scope and frame

This offline, counts-only nowcast estimates recoverable **reporting delay** for the most recent reporting-week cohort.  It is not a four-week incidence forecast and does not estimate the permanent surveillance undercount.  The supplied run date is `2026-08-11` and the frozen-data issue time is `2026-08-11T06:55:07Z`.

The newest DRC observation is Saturday 08 August, so `current_week_ending = 2026-08-08` (Sunday 02 August--Saturday 08 August); its country-specific `anchor_date` is `2026-08-08`.  Late-report horizons therefore end 15, 22, 29 August, and 05 September.  Uganda's newest dashboard/case-series observation is 28 July, its country-specific anchor.  It has no source observations for any day of the target week, but is retained because its last snapshot identifies 5 local cases (and 15 imported cases), not merely a single imported/recovered medevac case.  DRC and Uganda are the only active countries represented in the processed repository data.

`still_unreported_fraction` is the portion still absent from the target-week cohort by each horizon.  Its value at +4 is a residual which may include reports arriving after four weeks and/or ultimately never captured; it is only the bridge to, and is **not**, a permanent-undercount estimate.

## Repository evidence read

* `data/processed/DRC_numerical_data_daily.csv`, through 08 August, supplies national cumulative confirmed cases and deaths plus the available workload series.
* `data/processed/DRC_numerical_data_daily_metadata.json` identifies the 06--07 August INSP fallbacks.  It records 06 August as report 84 with cases/recoveries but no deaths, and 07 August as report 85 with `3,636` cases and `1,551` deaths; it also identifies the component-source latest 08 August values, `4,209` cases and `1,916` deaths.  The combined file marks `fallback_changed_output: true`.
* `data/processed/uganda/numerical_data_uganda_cases.csv`, through 28 July, and `data/processed/uganda/numerical_data_uganda_numerical_values.csv`; the latter has unchanged snapshots on 17, 20, 21, and 28 July.  `data/processed/uganda/numerical_data_uganda_metadata.json` documents the 28 July dashboard anchor, 66 case-series rows, 20 cases, and 2,482 persons tested.
* `data/processed/outdated_INSP_reports.csv` contains one superseded 19 May filename, not a repeated numerical-vintage series.
* `reasoning/2026-08-04_future-underreporting.md` and `prior_forecasts/future_underreporting/2026-08-04.csv` were read only as prior calibration.  The values below are newly selected from the current frozen series; they are not copies of the prior output.

There is no onset-date series matched to report date, laboratory turnaround series, or historical revision/vintage table for either country.  Thus the data establish endpoint truncation, source gaps, and report-time pulses, but not an empirically identified occurrence-to-report delay distribution.  The uncertainty intervals deliberately reflect this limitation.

## Hand arithmetic and interpretation

### DRC

All quantities here are cumulative totals from `DRC_numerical_data_daily.csv`.

* The prior completed week (26 July--01 August) reported `3,748 - 3,200 = 548` cases and `1,657 - 1,405 = 252` deaths.
* The target week reports `4,209 - 3,748 = 461` cases and `1,916 - 1,657 = 259` deaths.  Compared with the prior reporting week these are `461 / 548 = 0.841` for cases and `259 / 252 = 1.028` for deaths.  The case slowdown could be epidemiological, delayed reporting, or both; the aggregate report-date series cannot distinguish them.
* The end of the target week is source-unstable: the 06 August row is 4,120 cases and has no death total; the 07 August fallback is 3,636 cases and 1,551 deaths, declines of `4,120 - 3,636 = 484` cases and `1,850 - 1,551 = 299` deaths from the 05 August reported totals.  Cumulative confirmed counts cannot genuinely decline, so those are source-definition/fallback discontinuities, not negative incidence.  The 08 August row then changes by `4,209 - 3,636 = 573` cases and `1,916 - 1,551 = 365` deaths versus the invalid 07 August point.  These figures cannot be allocated to an occurrence cohort, but support broad endpoint uncertainty and a meaningful +1/+2 catch-up component.
* A prior in-series reporting pulse remains visible: 22 July cases are `2,905 - 2,536 = 369`, versus 19--21 July changes of 79, 50, and 63 (mean `(79 + 50 + 63) / 3 = 64.0`), a `369 / 64.0 = 5.77` multiple.  Deaths are `1,269 - 1,033 = 236`, versus 37, 32, and 34 (mean `34.3`), a `236 / 34.3 = 6.88` multiple.  This is a report-time pulse, not a measured onset-week dump.  It justifies an explicit multiweek recovery tail, particularly for retrospective death attribution.

I therefore use a case missing share of 0.550 and death missing share of 0.640 at week end.  Deaths are given a slower/higher profile because their only observed pulse is relatively larger and attribution adds a reporting stage; that metric distinction is a cautious inference, not observed linkage data.

### Uganda

`numerical_data_uganda_cases.csv` lists no additions from 22 June through 28 July: 37 listed zero-report dates, including 26--28 July.  Its last cumulative case count is 20.  The numerical snapshot is unchanged on 17, 20, 21, and 28 July at 20 cases, 2 deaths, 5 local cases, 15 imported cases, zero admissions and active contacts, and 2,482 persons tested.  The metadata confirms that 28 July is the dashboard date.

The gap from 28 July to the 08 August target-week end is `11` calendar days; every target-week day is after the latest supplied Uganda observation.  Consequently there is no current-week reported addition to invert and no observed Uganda backlog dump or revision.  Conditional on a true target-week event, that total lack of current-week observation supports a higher, much wider missing share.  The long quiet series supports concentration in +1/+2 once a report is made, with a retained tail because the data are stale.  With only two cumulative deaths, the death profile is more uncertain and slightly slower.

## Chosen median delay PMF and required mapping

Each number is a fraction of the **true 02--08 August cohort**.  The +1 through +4 columns are incremental reports during each later week, not cumulative proportions.

| Country / metric | missing at week end | +1 | +2 | +3 | +4 | residual after +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.550 | 0.250 | 0.145 | 0.080 | 0.035 | 0.040 |
| DRC deaths | 0.640 | 0.235 | 0.170 | 0.110 | 0.060 | 0.065 |
| Uganda cases | 0.680 | 0.280 | 0.180 | 0.100 | 0.050 | 0.070 |
| Uganda deaths | 0.740 | 0.275 | 0.200 | 0.120 | 0.065 | 0.080 |

Median coherence, calculated by hand:

* DRC cases: `0.250 + 0.145 + 0.080 + 0.035 + 0.040 = 0.550`; still missing: `0.550 - 0.250 = 0.300`, then `0.155`, `0.075`, and `0.040`.
* DRC deaths: `0.235 + 0.170 + 0.110 + 0.060 + 0.065 = 0.640`; still missing: `0.405`, `0.235`, `0.125`, and `0.065`.
* Uganda cases: `0.280 + 0.180 + 0.100 + 0.050 + 0.070 = 0.680`; still missing: `0.400`, `0.220`, `0.120`, and `0.070`.
* Uganda deaths: `0.275 + 0.200 + 0.120 + 0.065 + 0.080 = 0.740`; still missing: `0.465`, `0.265`, `0.145`, and `0.080`.

## Implied late releases for context only

For DRC, mechanically treating the target-week totals as the on-time shares implies a case cohort of `461 / (1 - 0.550) = 1,024.4` and a death cohort of `259 / (1 - 0.640) = 719.4`.  The median PMF maps to illustrative late case reports of `1,024.4 x (0.250, 0.145, 0.080, 0.035) = (256.1, 148.5, 82.0, 35.9)`, with 41.0 residual after +4.  For deaths it is `719.4 x (0.235, 0.170, 0.110, 0.060) = (169.1, 122.3, 79.1, 43.2)`, with 46.8 residual.

Uganda has no target-week observation, so inversion is undefined.  Per 100 true cohort events, its case PMF corresponds to 28.0, 18.0, 10.0, and 5.0 later reports (7.0 residual); the death PMF corresponds to 27.5, 20.0, 12.0, and 6.5 (8.0 residual).  These are scale illustrations, not event-count forecasts.

## Output checks

`forecasts/future_underreporting/2026-08-11.csv` has the exact 13-field header and 36 data rows (18 per country).  All fractions are three-decimal values in `[0,1]`; every row has `lo90 <= lo50 <= median <= hi50 <= hi90`.  The hand calculations above verify the median conservation identity, the required cumulative still-missing identity, and non-increasing median `still_unreported_fraction` across horizons.  The +4 residual remains distinct from a permanent-undercount estimate.
