# Recoverable reporting-delay nowcast — 1 September 2026 (v2)

## Scope and frame

This offline, counts-only nowcast estimates recoverable reporting delay for the most recent occurrence-week cohort, rather than future incidence or permanent undercount.  The run context fixes `forecast_date = 2026-09-01`, issue time `2026-09-01T16:01:42Z`, frozen source commit `db1d6c81512cfb49f3f95bc5558c64430c33bd41`, and task `late-reporting`.  I read the mounted same-date companion `reasoning/2026-09-01_future-underreporting.md` and `prior_forecasts/future_underreporting/2026-09-01.csv` for calibration only; the current estimate was re-derived from the current processed inputs and is not a copy.  This file has a `_v2` suffix because the companion is mounted read-only under the base filename.

The current occurrence week is Monday 24--Sunday 30 August 2026 (`current_week_ending = 2026-08-30`); horizon weeks end 06, 13, 20, and 27 September.  DRC and Uganda are included as countries with ongoing reported transmission.  Uganda is not excluded as a medevac-only observation: its current snapshot identifies 5 local cases and 15 imported cases.  `still_unreported_fraction` is cumulative absence from reporting of this occurrence-week cohort.  Its `+4` value is a bridge to reports arriving later than four weeks and any ultimately uncaptured share, not a permanent-undercount estimate.

## Evidence and arithmetic

### DRC — anchor 30 August 2026

I read `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`.  The metadata gives the latest valid values and date as 30 August: 6,100 cumulative confirmed cases and 2,950 cumulative confirmed deaths.  It also identifies an INSP fallback for this date, but reports no replacement values and lists the confirmed case/death indicators among the available grid indicators.  I therefore retain the directly matching 30 August values in the daily series as the joint anchor, while treating the fallback flag as endpoint uncertainty rather than substituting any value.

The full current report-week increments are cases `6,100 - 5,584 = 516` and deaths `2,950 - 2,680 = 270` (30 August minus 23 August).  The preceding complete report-week increments are cases `5,584 - 5,021 = 563` and deaths `2,680 - 2,378 = 302` (23 August minus 16 August).  Thus the current-to-prior ratios are `516 / 563 = 0.916` for cases and `270 / 302 = 0.894` for deaths.  The target week has a complete daily endpoint and regular day-to-day additions (cases 57--96 and deaths 29--49 from 24--30 August), so it is much less right-truncated than the stale-Uganda series.  However, the time series contains a conspicuous earlier reporting spike: 21--22 July rose from 2,536 to 2,905 cases (`369`) and from 1,033 to 1,269 deaths (`236`), compared with adjacent one-day changes of cases `63` then `68` and deaths `34` then `40`.  Expressed against the adjacent-change ranges, that is roughly `369 / 68 = 5.4` case-days and `236 / 40 = 5.9` death-days of reporting.  It is a direct series-based backlog/revision signal supporting a non-zero multi-week tail, and the longer death tail is retained because the death spike is relatively larger and death reporting is separately reported.

There are no historical as-of snapshots or onset/report-date linkage in the supplied processed files, so those increments cannot identify a cohort delay distribution mechanically.  I place the DRC median missing share at 0.260 for cases and 0.330 for deaths: modest but material endpoint incompleteness, with broad intervals widened for the fallback flag and earlier spike.

### Uganda — anchor 28 July 2026

I read `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`.  Both the dashboard metadata and snapshot end on 28 July at 20 cumulative cases and 2 deaths; the snapshot reports 5 local and 15 imported cases.  The case series has zero new confirmed cases from 21 June through its 28 July endpoint.  The anchor is therefore `2026-08-30 - 2026-07-28 = 33` calendar days before the current week end and `2026-09-01 - 2026-07-28 = 35` days before the forecast date.

There is no target-week observation, prior-week revision, or onset/report-date linkage for Uganda.  Conditional on true events in the target week, that 33-day reporting gap supports a very high missing-at-week-end estimate and an intentionally wide delay distribution; it does not identify current incidence.  The small cumulative death total adds further uncertainty to the death allocation.

## Median reporting-delay PMF and mapping

Each `+k` figure is the incremental share of true 24--30 August cohort events expected to appear in the subsequent reporting week.

| Country / metric | missing in current-week report | +1 | +2 | +3 | +4 | residual after +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.260 | 0.130 | 0.060 | 0.025 | 0.010 | 0.035 |
| DRC deaths | 0.330 | 0.150 | 0.080 | 0.035 | 0.015 | 0.050 |
| Uganda cases | 0.950 | 0.200 | 0.200 | 0.170 | 0.130 | 0.250 |
| Uganda deaths | 0.970 | 0.170 | 0.200 | 0.190 | 0.140 | 0.270 |

Hand checks of the required median identities:

* DRC cases: `0.130 + 0.060 + 0.025 + 0.010 + 0.035 = 0.260`; still missing at `+1`--`+4` is `0.130`, `0.070`, `0.045`, `0.035`.
* DRC deaths: `0.150 + 0.080 + 0.035 + 0.015 + 0.050 = 0.330`; still missing is `0.180`, `0.100`, `0.065`, `0.050`.
* Uganda cases: `0.200 + 0.200 + 0.170 + 0.130 + 0.250 = 0.950`; still missing is `0.750`, `0.550`, `0.380`, `0.250`.
* Uganda deaths: `0.170 + 0.200 + 0.190 + 0.140 + 0.270 = 0.970`; still missing is `0.800`, `0.600`, `0.410`, `0.270`.

For context only, DRC's reported-week totals translate the median fractions to approximately 697 true case events (`516 / 0.740`) and 403 true death events (`270 / 0.670`), hence expected late reports of about cases `(91, 42, 17, 7)` and deaths `(60, 32, 14, 6)` in weeks `+1`--`+4`.  These are a delay-accounting illustration, not a future count forecast.  Uganda has no current-week observed count from which to make this translation; per 100 true target-week events, its corresponding late reports are cases `(20, 20, 17, 13)` and deaths `(17, 20, 19, 14)`.

## Uncertainty and self-check

DRC's complete week-ending observation and regular recent additions support faster backfill than the mounted prior's partial/corrupt endpoint, but its flagged fallback and 22 July reporting spike preclude a narrow estimate.  Uganda's old dashboard cannot distinguish no current events from no current publication, so its results are explicitly conditional on a true target-week event and have substantially wider bounds.  No operational biological or clinical material was used.

The CSV has the required 13-column header and 36 data rows (18 per country).  All values are in `[0,1]`; each row obeys `lo90 <= lo50 <= median <= hi50 <= hi90`; median still-missing fractions are non-increasing; and the arithmetic above verifies median conservation to 0.001.  This is a recoverable reporting-delay/backfill nowcast, distinct from permanent undercount; the `+4` residual is only the bridge to that separate question.
