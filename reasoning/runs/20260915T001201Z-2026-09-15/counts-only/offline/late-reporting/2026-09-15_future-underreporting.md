# Recoverable reporting-delay nowcast — 15 September 2026

## Scope and frame

This is a population-level, offline counts-only nowcast of **recoverable reporting delay** for the occurrence-week cohort ending 13 September 2026.  It is neither an incidence/count forecast nor an estimate of permanent undercount.  The run context fixes `forecast_date = 2026-09-15`, shared issue time `2026-09-15T00:49:06Z`, frozen commit `5f29e89228320ed3229b0a017fb1fe86389ee8e5`, and task `late-reporting`.

I read the matching offline prior `reasoning/2026-09-08_future-underreporting.md` as a prior calibration, and `prior_forecasts/future_underreporting/2026-09-08.csv` only for comparison; no current figure was copied from them.  DRC and Uganda are retained because the supplied Uganda numerical snapshot records 5 local and 15 imported confirmed cases.  It is therefore not a single imported/recovered medevac-only observation.  There are no other country files indicating ongoing transmission.

`current_week_ending` is Sunday 13 September.  The successive late-report weeks end 20 and 27 September, 4 October, and 11 October.  The latest DRC record is 12 September (`anchor_date = 2026-09-12`); hence the last daily report in the target week is unavailable.  The Uganda dashboard/case snapshot ends 28 July (`anchor_date = 2026-07-28`), so it has no contemporary reporting observation for this cohort.

## Repository evidence and hand arithmetic

### DRC

Sources: `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`.  The daily series gives 7,200 cumulative confirmed cases and 3,475 deaths on 12 September.  The metadata records that the combined output changed through an INSP fallback and identifies the 12 September fallback values as those same totals; this is an authoritative national-source fallback, but keeps endpoint uncertainty above zero.

For the six observed report-days of the target week (7--12 September), the series adds cases `7,200 - 6,686 = 514` and deaths `3,475 - 3,226 = 249`, using the 6 September baseline.  For the six corresponding days of the preceding week (31 August--5 September), it adds cases `6,604 - 6,100 = 504` and deaths `3,175 - 2,950 = 225`.  The current-to-prior six-day ratios are therefore `514 / 504 = 1.020` for cases and `249 / 225 = 1.107` for deaths.  The preceding complete weeks also rose: 31 August--6 September has `6,686 - 6,100 = 586` cases and `3,226 - 2,950 = 276` deaths, versus 24--30 August's `6,100 - 5,584 = 516` cases and `2,950 - 2,680 = 270` deaths.  These ratios, `586 / 516 = 1.136` and `276 / 270 = 1.022`, show sustained, regular publication rather than an apparent current backlog dump.

The same series contains an older revision/backlog signal: on 22 July it jumps by `2,905 - 2,536 = 369` cases and `1,269 - 1,033 = 236` deaths.  The following day's additions are 68 cases and 40 deaths, so those jumps are `369 / 68 = 5.43` and `236 / 40 = 5.90` adjacent-day additions.  That evidence supports a non-zero 3--4-week tail, relatively larger and slower for deaths.  The repository has no historical as-of snapshots matched to onset date, so it cannot mechanically identify a cohort delay curve; the endpoint truncation and this documented dump bound the judgemental PMF below.

### Uganda

Sources: `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`.  They end on 28 July with 20 confirmed cases, 2 deaths, 5 local cases, 15 imported cases, and 3,525 persons tested.  The numerical values file gives 2,482 persons tested on 17 July, so the published testing total changed by `3,525 - 2,482 = 1,043` by 28 July while the cumulative confirmed cases stayed at 20.  The case series has no new confirmed case from 22 June through 28 July (the last non-zero entry is one case on 21 June).

The target week ends `13 September - 28 July = 47` calendar days after Uganda's anchor, and the 15 September issue date is 49 days after it.  Thus there is no target-week report, current-week revision, death increment, or onset-to-report linkage from which to measure completeness.  Conditional on a true target-week event, the estimate accordingly has a very high missing fraction and broad, multi-week recoverable allocation.  It does not assert that such events occurred or forecast their number.

## Delay PMF and mapping

Each `+k` figure is the incremental fraction of the true 7--13 September cohort expected to arrive during that later report week.  The `still_unreported_fraction` is cumulative absence at the end of that horizon.

| Country / metric | missing in week report | +1 | +2 | +3 | +4 | residual after +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.220 | 0.105 | 0.050 | 0.023 | 0.010 | 0.032 |
| DRC deaths | 0.280 | 0.122 | 0.067 | 0.034 | 0.018 | 0.039 |
| Uganda cases | 0.970 | 0.180 | 0.210 | 0.180 | 0.140 | 0.260 |
| Uganda deaths | 0.980 | 0.160 | 0.210 | 0.195 | 0.145 | 0.270 |

The DRC allocation places about half of the current missing share in `+1`, because six days are already published and recent reporting is steady; the older July jump preserves the small later tail.  Deaths receive a lower on-time share and a relatively more persistent tail, consistent with the observed death jump.  Uganda uses a broad delayed allocation because the stale endpoint offers no evidence that a current event would be reported within the same week; its death allocation is slightly more delayed than its case allocation.

Median coherence, shown by hand: DRC cases `0.105 + 0.050 + 0.023 + 0.010 + 0.032 = 0.220`, with still missing `(0.115, 0.065, 0.042, 0.032)`.  DRC deaths `0.122 + 0.067 + 0.034 + 0.018 + 0.039 = 0.280`, with `(0.158, 0.091, 0.057, 0.039)`.  Uganda cases `0.180 + 0.210 + 0.180 + 0.140 + 0.260 = 0.970`, with `(0.790, 0.580, 0.400, 0.260)`.  Uganda deaths `0.160 + 0.210 + 0.195 + 0.145 + 0.270 = 0.980`, with `(0.820, 0.610, 0.415, 0.270)`.

For DRC scale only, treating the six observed current-week reports as on-time reports gives illustrative cohort totals of `514 / (1 - 0.220) = 659` cases and `249 / (1 - 0.280) = 346` deaths.  The implied late reports are then about cases `659 x (0.105, 0.050, 0.023, 0.010) = (69, 33, 15, 7)` and deaths `346 x (0.122, 0.067, 0.034, 0.018) = (42, 23, 12, 6)`.  These are only a conversion of fractions for context, not a count forecast, and they omit the unavailable 13 September report.  Uganda has no target-week reported count; per 100 true events its incremental late reports are cases `(18, 21, 18, 14)` and deaths `(16, 21, 19.5, 14.5)`.

## Uncertainty and self-check

DRC's missing final report day, fallback provenance, and the lack of report-date/onset-date linkage dominate the DRC interval widths; the older dump prevents treating steady recent daily increments as proof of no late tail.  Uganda's 49-day stale issue-date gap is the dominant uncertainty, and it cannot distinguish no target-week event from non-publication.  Intervals are intentionally wide without 0 or 1 extremes.

`forecasts/future_underreporting/2026-09-15.csv` has the required 13-column header and 36 rows (18 for each country).  All fractions lie in `[0,1]`; each row obeys `lo90 <= lo50 <= median <= hi50 <= hi90`; all median still-missing sequences are non-increasing; and the hand sums above verify median conservation to 0.001.  The `+4` residual is the fraction still missing after four report weeks: it is the bridge to later recovery and potentially permanent undercount, not itself a permanent-undercount estimate.
