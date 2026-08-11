# Recoverable reporting-delay nowcast — 11 August 2026 (v2)

## Scope and frame

This offline, counts-only nowcast estimates the recoverable reporting delay of the latest seven-day reporting cohort, rather than future incidence or permanent surveillance undercount.  The run context fixes `forecast_date = 2026-08-11`, frozen issue time `2026-08-11T12:54:48Z`, and source commit `a4c3addf743740108407d3f95c872b15bcb3e7c1`.  I read the mounted same-date companion reasoning file only as a prior calibration; it had a 08 August DRC endpoint, whereas the currently supplied processed series has a newer 09 August endpoint.

The most recent seven-day reporting week is 03--09 August 2026, so `current_week_ending = 2026-08-09`.  DRC's `anchor_date` is 09 August, the latest data row.  Uganda's `anchor_date` is 28 July, the last case-series and dashboard snapshot, so it has no reported observations for the target week.  The four later reporting weeks end 16, 23, and 30 August, and 06 September.  Both DRC and Uganda are retained: Uganda's final snapshot lists 5 local cases as well as 15 imported cases, so it is not a single imported/recovered medevac-only event.  No other affected-country series are present in the repository.

`still_unreported_fraction` is cumulative absence from the 03--09 August cohort at each horizon.  Its +4 value is a residual that can contain arrivals after four weeks and cases never captured; it is a bridge to, not an estimate of, permanent undercount.

## Repository evidence

* `data/processed/DRC_numerical_data_daily.csv` supplies daily national cumulative confirmed cases and deaths through 09 August.  Its final values are 4,381 cases and 2,011 deaths; the 02 August values are 3,802 and 1,707, respectively.
* `data/processed/DRC_numerical_data_daily_metadata.json` says the confirmed-case, death, recovery, and isolation component series each have `latest_date: 2026-08-09` and that the combined output had `fallback_changed_output: true`.  It documents INSP fallbacks for 06 and 07 August: report 84 has 4,120 cases but no deaths, and report 85 has 3,636 cases and 1,551 deaths.
* `data/processed/uganda/numerical_data_uganda_cases.csv` has 37 consecutive listed zero-addition days from 22 June through 28 July, and ends at 20 cumulative cases.  `data/processed/uganda/numerical_data_uganda_numerical_values.csv` has identical 17, 20, 21, and 28 July snapshots: 20 cases, 2 deaths, 5 local cases, 15 imported cases, no admissions or active contacts, and 2,482 persons tested.  `data/processed/uganda/numerical_data_uganda_metadata.json` confirms its 28 July dashboard anchor and 66 case-series rows.
* `data/processed/outdated_INSP_reports.csv` contains one superseded 19 May filename, not a numerical-vintage history usable to measure revision delays.

There is no matched onset-date/report-date series, laboratory turnaround time series, or successive vintage table in the supplied repository.  Consequently, the evidence identifies right truncation, reporting pulses, and source discontinuity but does not identify a literal occurrence-to-report delay distribution.  The wide intervals reflect that constraint.

## Hand arithmetic and interpretation

### DRC

All numbers below are cumulative values in `DRC_numerical_data_daily.csv`.

* Target-week reported increments are cases `4,381 - 3,802 = 579` and deaths `2,011 - 1,707 = 304`.
* The preceding seven-day reporting increments (27 July--02 August) are cases `3,802 - 3,262 = 540` and deaths `1,707 - 1,437 = 270`.  Thus the latest week / prior week ratios are `579 / 540 = 1.072` for cases and `304 / 270 = 1.126` for deaths.  These aggregate report-date ratios may be genuine incidence, reporting delay, or both; they do not identify the occurrence cohort by themselves.
* Near the endpoint, 07 August fallback totals are below the 05 August values by cases `4,053 - 3,636 = 417` and deaths `1,850 - 1,551 = 299`; versus the 06 August case total they are down `4,120 - 3,636 = 484`.  Cumulative confirmed totals cannot really decline: this is a source/fallback discontinuity.  The next two observations rise from the fallback to cases `4,381 - 3,636 = 745` and deaths `2,011 - 1,551 = 460`.  Those are report-time/source changes, not allocable occurrence-week backlog counts, but support a sizeable near-term recovery component.
* An earlier report-time pulse is 22 July: cases `2,905 - 2,536 = 369`, against changes of 79, 50, and 63 on 19--21 July (mean `(79 + 50 + 63)/3 = 64.0`; multiple `369/64.0 = 5.77`).  Deaths are `1,269 - 1,033 = 236`, against 37, 32, and 34 (mean `34.3`; multiple `236/34.3 = 6.88`).  It supports a multiweek tail but is not an onset-week revision measurement.

I select a median week-end missing fraction of 0.520 for cases and 0.605 for deaths.  Deaths are higher and slower because their observed pulse is proportionally larger and attribution entails an extra reporting stage; this is cautious model judgment rather than an observed linkage.

### Uganda

The target week's end is `2026-08-09`, which is 12 calendar days after the last Uganda observation on 28 July.  Thus every target-week day is unobserved in the supplied country series.  There is no Uganda current-week increment to invert and no observed backlog dump or numerical revision.  Conditional on a true target-week event, this supports a high, deliberately broad missing fraction.  The long zero-run means reports, if they resume, are placed mainly in +1/+2; staleness retains a longer tail.  With only two cumulative deaths the death delay profile is still wider and slightly slower.

## Chosen median delay PMF and mapping

All entries are fractions of the **true 03--09 August cohort**.  +1 through +4 are incremental late reports, not cumulative shares.

| Country / metric | missing at week end | +1 | +2 | +3 | +4 | residual after +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.520 | 0.245 | 0.135 | 0.070 | 0.035 | 0.035 |
| DRC deaths | 0.605 | 0.220 | 0.160 | 0.105 | 0.055 | 0.065 |
| Uganda cases | 0.700 | 0.285 | 0.185 | 0.110 | 0.055 | 0.065 |
| Uganda deaths | 0.760 | 0.280 | 0.205 | 0.125 | 0.070 | 0.080 |

Median coherence, calculated by hand:

* DRC cases: `0.245 + 0.135 + 0.070 + 0.035 + 0.035 = 0.520`; cumulative still missing is `0.275`, `0.140`, `0.070`, `0.035`.
* DRC deaths: `0.220 + 0.160 + 0.105 + 0.055 + 0.065 = 0.605`; cumulative still missing is `0.385`, `0.225`, `0.120`, `0.065`.
* Uganda cases: `0.285 + 0.185 + 0.110 + 0.055 + 0.065 = 0.700`; cumulative still missing is `0.415`, `0.230`, `0.120`, `0.065`.
* Uganda deaths: `0.280 + 0.205 + 0.125 + 0.070 + 0.080 = 0.760`; cumulative still missing is `0.480`, `0.275`, `0.150`, `0.080`.

## Implied late reports for scale only

Mechanically using DRC's reported target-week increment as its on-time portion gives a case cohort of `579 / (1 - 0.520) = 1,206.25` and a death cohort of `304 / (1 - 0.605) = 769.62`.  The case PMF therefore corresponds to illustrative late arrivals of `1,206.25 × (0.245, 0.135, 0.070, 0.035) = (295.53, 162.84, 84.44, 42.22)`, with 42.22 residual after +4.  The death PMF maps to `769.62 × (0.220, 0.160, 0.105, 0.055) = (169.32, 123.14, 80.81, 42.33)`, with 50.03 residual.

Uganda has no target-week reported total, so that inversion is undefined.  Per 100 true cohort events, its case profile implies 28.5, 18.5, 11.0, and 5.5 later reports (6.5 residual), and its death profile implies 28.0, 20.5, 12.5, and 7.0 (8.0 residual).  These are scale illustrations only, not event-count forecasts.

## Checks

`forecasts/future_underreporting/2026-08-11.csv` has the prescribed 13-field header and 36 rows (18 per country).  All values are three-decimal fractions in `[0,1]`; each row has `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`.  The hand calculations above verify each median conservation identity, the cumulative still-missing identity, and non-increasing median still-missing shares.  The +4 residual remains distinct from permanent undercount.
