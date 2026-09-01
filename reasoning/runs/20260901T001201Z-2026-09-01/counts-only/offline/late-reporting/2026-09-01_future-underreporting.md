# Recoverable reporting-delay nowcast — 1 September 2026

## Scope and frame

This offline, counts-only nowcast estimates the **recoverable reporting delay** of the most recent reporting-week cohort, not future incidence or permanent undercount.  The run context fixes `forecast_date = 2026-09-01`, issue time `2026-09-01T00:41:05Z`, frozen source commit `fea3e23421d22c399e9c3d8f8cdb382975fb66c0`, and task `late-reporting`.  I read the companion prior `reasoning/2026-08-25_future-underreporting.md` and `prior_forecasts/future_underreporting/2026-08-25.csv` for calibration only; no prior estimate was copied.

The current week is Monday 24--Sunday 30 August 2026 (`current_week_ending = 2026-08-30`), with horizon weeks ending 06, 13, 20, and 27 September.  DRC and Uganda are retained as affected countries.  Uganda is not a medevac-only observation: `data/processed/uganda/numerical_data_uganda_numerical_values.csv` records 5 local cases as well as 15 imported cases at its last snapshot.  `still_unreported_fraction` is cumulative absence of this occurrence-week cohort; its `+4` value is a residual for reports beyond four weeks and any ultimately unobserved share, only a bridge to—not an estimate of—permanent undercount.

## Evidence and anchors

### DRC — anchor 28 August 2026

I read `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`.  The metadata identifies 28 August as the latest valid date for both confirmed cases (5,945) and deaths (2,862).  I use that joint endpoint as the anchor.  The August 29 and 30 rows (`2,911/61` and `39/44`) decline sharply below the valid cumulative series and match the metadata's `fallback_changed_output: true` / `insp_fallback` condition, so cannot be cumulative revisions and are excluded from arithmetic.

The readable target-week endpoint observations are 24 August `5,656/2,715`, 25 August `5,713/2,755`, 26 August `5,794/2,786`, and 28 August `5,945/2,862`; the 27 August row (`2,824/43`) is likewise incompatible.  Hand arithmetic gives the valid partial-week increase through Friday as cases `5,945 - 5,656 = 289` and deaths `2,862 - 2,715 = 147`, across four calendar intervals.  For comparison, the last readable run across the preceding week is 17--22 August: cases `5,514 - 5,105 = 409` and deaths `2,642 - 2,420 = 222`, across five calendar intervals; the earlier usable 15--20 August run is `5,375 - 4,945 = 430` cases and `2,557 - 2,325 = 232` deaths across five days.  The target is therefore right-truncated at the two weekend days and has a corrupt in-week record, with its observed partial increase smaller than both preceding usable runs.  This supports a substantial immediate missing share; death attribution receives the longer tail.

### Uganda — anchor 28 July 2026

I read `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`.  Both series and the dashboard metadata end on 28 July, at 20 cumulative cases and 2 deaths; the case series records no new confirmed cases from 21 June through that end date.  The anchor is therefore 33 calendar days before the current week end (`2026-08-30 - 2026-07-28 = 33`) and 35 days before the 1 September forecast date (`2026-09-01 - 2026-07-28 = 35`).  There is no target-week observation, weekly revision, or event-date/report-date link with which to measure a country-specific delay PMF.  Conditional on true target-week events, this stale dashboard supports a very high missing-at-week-end estimate with broad catch-up uncertainty, particularly for deaths.

## Median delay PMF and mapping

Each `+k` value is the incremental fraction of the 24--30 August occurrence-week cohort expected to appear during that later reporting week.  It is a fraction of true cases/deaths, not a count.

| Country / metric | missing at week end | +1 | +2 | +3 | +4 | residual after +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.500 | 0.250 | 0.120 | 0.065 | 0.030 | 0.035 |
| DRC deaths | 0.560 | 0.250 | 0.150 | 0.080 | 0.040 | 0.040 |
| Uganda cases | 0.940 | 0.250 | 0.230 | 0.170 | 0.110 | 0.180 |
| Uganda deaths | 0.960 | 0.230 | 0.230 | 0.190 | 0.120 | 0.190 |

Hand-checked conservation and cumulative absence:

* DRC cases: `0.250 + 0.120 + 0.065 + 0.030 + 0.035 = 0.500`; still missing is `0.250`, `0.130`, `0.065`, `0.035`.
* DRC deaths: `0.250 + 0.150 + 0.080 + 0.040 + 0.040 = 0.560`; still missing is `0.310`, `0.160`, `0.080`, `0.040`.
* Uganda cases: `0.250 + 0.230 + 0.170 + 0.110 + 0.180 = 0.940`; still missing is `0.690`, `0.460`, `0.290`, `0.180`.
* Uganda deaths: `0.230 + 0.230 + 0.190 + 0.120 + 0.190 = 0.960`; still missing is `0.730`, `0.500`, `0.310`, `0.190`.

For context only, per 100 true target-week events, median late reports at `+1`--`+4` are DRC cases `(25, 12, 6.5, 3)`, DRC deaths `(25, 15, 8, 4)`, Uganda cases `(25, 23, 17, 11)`, and Uganda deaths `(23, 23, 19, 12)`.  The inputs do not identify a defensible true target-week count, so these are scale illustrations rather than count forecasts.

## Uncertainty and self-check

The DRC daily data contain source-fallback records at the current endpoint; valid increments cannot separate newly occurring events from delayed administrative inclusion.  Uganda's 35-day-old dashboard is even less informative: the prolonged zero-run cannot distinguish absent events from absent refreshes.  These limitations justify wide intervals, and the small Uganda death total further broadens death-delay uncertainty.

The CSV has the required 13-column header and 36 data rows (18 per country).  Every reported fraction is in `[0,1]`, bounds obey `lo90 <= lo50 <= median <= hi50 <= hi90`, median still-missing values are non-increasing, and the arithmetic above verifies median conservation (allowing CSV rounding).  This is a recoverable reporting-delay/backfill nowcast; the residual at `+4` is not a permanent-undercount estimate.
