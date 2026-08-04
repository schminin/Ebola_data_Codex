# Recoverable reporting-delay nowcast — 4 August 2026

## Scope and frame

This is an offline, counts-only estimate of **recoverable reporting delay** for the most recent completed occurrence/reporting-week cohort.  It is not a four-week count forecast and does not estimate the permanent surveillance undercount.  The supplied forecast date and frozen issue time are 2026-08-04 and 2026-08-04T07:57:49Z.

I use Sunday 26 July--Saturday 1 August as the last completed reporting week, so `current_week_ending = 2026-08-01`; the four weekly late-report horizons end on 08, 15, 22, and 29 August.  DRC has a later data anchor, 2026-08-02; Uganda's latest available dashboard/case-series date is 2026-07-28.  The DRC 2 August point is used as an after-week reporting-tempo check, not as part of the 26 July--1 August cohort.  Uganda is retained as an affected country because the supplied snapshot records 5 local cases as well as 15 imported cases, rather than only a single imported/recovered medevac case.  No other active country is present in the processed data.

## Repository evidence read

* `data/processed/DRC_numerical_data_daily.csv`, through 02 August: national cumulative confirmed cases/deaths and workload measures.  The row on 02 August is 3,802 cases and 1,707 deaths.
* `data/processed/DRC_numerical_data_daily_metadata.json`: the ordinary component series end on 01 August, while the 02 August row is the documented INSP report-80 fallback (`fallback_changed_output: true`); it is a known source completion, not a historical-vintage revision.
* `data/processed/uganda/numerical_data_uganda_cases.csv`, through 28 July; `data/processed/uganda/numerical_data_uganda_numerical_values.csv`; and `data/processed/uganda/numerical_data_uganda_metadata.json`, all showing 20 cases, 2 deaths, 5 local / 15 imported cases, no admissions or contacts under follow-up, and 2,482 tested at the last snapshot.
* `data/processed/outdated_INSP_reports.csv`: it identifies one superseded 19 May filename, not a numerical revision series.
* `reasoning/2026-08-03_future-underreporting.md` and `prior_forecasts/future_underreporting/2026-08-03.csv`, used only as a prior calibration check.  I re-derived the present estimates from the current series rather than copying those values.

There is no processed onset-date series matched to report dates, laboratory turnaround measurement, or repeated data vintage showing revisions to the same occurrence-week cohort.  The evidence below therefore identifies right-edge report-time volatility and source staleness, not an observed delay distribution; the wide intervals explicitly reflect that limitation.

## Reporting-time evidence and hand arithmetic

### DRC

All quantities below come from cumulative values in `DRC_numerical_data_daily.csv`.

* Previous completed week (19--25 July): cases `3,200 - 2,344 = 856`; deaths `1,405 - 930 = 475`.
* Target week (26 July--01 August): cases `3,748 - 3,200 = 548`; deaths `1,657 - 1,405 = 252`.  Relative to the previous week, observed reporting is `548 / 856 = 0.640` for cases and `252 / 475 = 0.531` for deaths.  The lower right-edge total is compatible with delayed reporting but is not proof, because a genuine decline cannot be separated in this aggregate report-date series.
* The target-week daily-equivalent reporting pace is `548 / 7 = 78.3` cases/day and `252 / 7 = 36.0` deaths/day.  The post-week 02 August fallback adds `3,802 - 3,748 = 54` cases and `1,707 - 1,657 = 50` deaths: `54 / 78.3 = 0.689` of the target case pace and `50 / 36.0 = 1.389` of the target death pace.  This supports retaining a slower/higher death-delay component, while it cannot allocate any 02 August reports to the target occurrence cohort.
* The strongest report-time pulse is 22 July: cases `2,905 - 2,536 = 369`, compared with preceding 19--21 July changes of 79, 50, and 63, mean `(79 + 50 + 63) / 3 = 64.0`; `369 / 64.0 = 5.77`.  Deaths are `1,269 - 1,033 = 236`, versus 37, 32, and 34, mean `34.3`; `236 / 34.3 = 6.88`.  The single-day pulse represents `369 / 856 = 0.431` of the prior week's cases and `236 / 475 = 0.497` of deaths.  It is a reporting pulse, not a measured onset-week backlog dump.
* The apparent 30 July change must not be treated as a one-day dump: `3,605 - 3,360 = 245` cases and `1,587 - 1,487 = 100` deaths span the three unlisted dates 28--30 July, or only `81.7` and `33.3` per calendar day.  Workload measures rose from 13,882 to 13,988 under investigation between 27 July and 01 August (`+106`) while isolation fell 733 to 690 (`-43`); these are workload signals, not future confirmed cases.

The combination of a 36--47% right-edge shortfall relative to the prior week, lumpy report timing, and a documented fallback supports substantial +1/+2 recovery and a material +3/+4 tail.  Deaths receive a higher and slower missing fraction: the only measured pulse is proportionally larger for deaths, and confirmation/attribution is an extra reporting stage.  The latter is a cautious metric distinction, not a directly observed linkage.

### Uganda

`numerical_data_uganda_cases.csv` reports zero additions on every listed date from 22 June through 28 July: 37 listed zero-report dates, including 26--28 July.  Thus the observed target-week addition is `20 - 20 = 0`; four target-week days (29 July--1 August) have no source observations.  Its 17, 20, 21, and 28 July numerical snapshots are unchanged at 20 cumulative cases, 2 deaths, no current admissions, no active contacts, and 2,482 tested.  The metadata makes the dashboard date 28 July, six calendar days behind the supplied issue time.

There is no report-time pulse or numeric revision in the supplied Uganda files.  The directly observed four-day right truncation and stale dashboard warrant a high/wide missing share conditional on a target-week event.  Conversely, the long zero run and quiet snapshot favour relatively fast recovery once a report is made.  Only two cumulative deaths make the death-delay uncertainty especially wide.

## Selected median delay PMF and mapping

Each entry is a fraction of the true 26 July--1 August cohort.  `+1` through `+4` are **incremental late reports** in those weeks.  The residual after +4 may include reports arriving later; it is only a bridge to the separately estimated permanent-undercount tail, not that tail itself.

| Country / metric | unreported at week end | +1 | +2 | +3 | +4 | residual after +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.530 | 0.240 | 0.135 | 0.080 | 0.035 | 0.040 |
| DRC deaths | 0.620 | 0.225 | 0.165 | 0.105 | 0.055 | 0.070 |
| Uganda cases | 0.550 | 0.250 | 0.135 | 0.070 | 0.035 | 0.060 |
| Uganda deaths | 0.630 | 0.240 | 0.165 | 0.100 | 0.055 | 0.070 |

Hand conservation and cumulative still-missing arithmetic:

* DRC cases: `0.240 + 0.135 + 0.080 + 0.035 + 0.040 = 0.530`; still missing is `0.530 - 0.240 = 0.290`, then `0.155`, `0.075`, `0.040`.
* DRC deaths: `0.225 + 0.165 + 0.105 + 0.055 + 0.070 = 0.620`; still missing is `0.395`, `0.230`, `0.125`, `0.070`.
* Uganda cases: `0.250 + 0.135 + 0.070 + 0.035 + 0.060 = 0.550`; still missing is `0.300`, `0.165`, `0.095`, `0.060`.
* Uganda deaths: `0.240 + 0.165 + 0.100 + 0.055 + 0.070 = 0.630`; still missing is `0.390`, `0.225`, `0.125`, `0.070`.

## Implied late releases for context only

For DRC, mechanically treating its reported target-week totals as on-time fractions gives an illustrative true cohort of `548 / (1 - 0.530) = 1,166.0` cases and `252 / (1 - 0.620) = 663.2` deaths.  Applying the PMF gives late case releases of `1,166.0 x (0.240, 0.135, 0.080, 0.035) = (279.8, 157.4, 93.3, 40.8)`, with 46.6 after +4; deaths give `663.2 x (0.225, 0.165, 0.105, 0.055) = (149.2, 109.4, 69.6, 36.5)`, with 46.4 after +4.  These are context calculations only: report-date totals cannot establish which occurrence cohort a later report belongs to.

Uganda has no reported target-week additions through its 28 July anchor, so inversion is undefined.  Conditional per 100 true cohort events, the PMFs correspond to late case reports of 25.0, 13.5, 7.0, and 3.5 (6.0 residual), and late death reports of 24.0, 16.5, 10.0, and 5.5 (7.0 residual).  This scaling does not assert that 100 events occurred.

## Checks

`forecasts/future_underreporting/2026-08-04.csv` has the exact 13-field header and 36 data rows: 18 per country.  All values are three-decimal fractions in `[0,1]`; every row has `lo90 <= lo50 <= median <= hi50 <= hi90`.  The four calculations above verify median conservation, the required cumulative identity, and non-increasing still-unreported fractions.  The +4 residual is not a permanent-undercount estimate.
