# Recoverable reporting-delay nowcast — 18 August 2026

## Scope and frame

This is a counts-only, offline nowcast of **recoverable reporting delay** for the most recent reporting-week cohort.  It is not a forecast of future incidence and it is not an estimate of permanent undercount.  The run context fixes `forecast_date = 2026-08-18`, issue time `2026-08-18T00:22:18Z`, and source commit `f452e5bd3886c550a345dbefcae53b4c5e62c6cc`.

I read `reasoning/2026-08-12_future-underreporting.md` as a prior only, and `prior_forecasts/future_underreporting/2026-08-12.csv` as a calibration comparison only.  The selected values below are newly derived from the current processed endpoints and are not copied from the prior.  No occurrence-date/report-date linkage, testing-turnaround series, or matched revision vintages are present in the available processed inputs.

The most recent reporting week ended Sunday 16 August 2026, so `current_week_ending = 2026-08-16`.  Horizon weeks end 23 August, 30 August, 06 September, and 13 September.  DRC and Uganda are retained as currently affected countries.  Uganda is not a medevac-only exclusion: its final snapshot reports 20 cumulative cases, including 5 local cases and 15 imported cases.

The `still_unreported_fraction` is the cumulative share of this occurrence-week cohort still absent by each horizon.  Its +4 value is a residual: it includes reports that may arrive later than four weeks and any permanently unobserved share.  It is only a bridge to, and not an estimate of, permanent undercount.

## Evidence read and anchor selection

* `data/processed/DRC_numerical_data_daily.csv` is the newest DRC daily numerical series.  Its last internally consistent joint case/death observation is 11 August: 4,566 confirmed cases and 2,128 confirmed deaths.  I use `anchor_date = 2026-08-11` for DRC.
* The later DRC rows are not treated as epidemiological revisions: on 12--15 August the case value is repeatedly `1` (versus 4,566 on 11 August), while death values regress to 1,726--1,791 before jumping to 4,194.  `data/processed/DRC_numerical_data_daily_metadata.json` labels the combined output `fallback_changed_output: true` and identifies these as fallbacks.  They therefore cannot furnish coherent daily increments or a valid later anchor.
* The same DRC series provides the latest usable weekly increment signal.  The 03--09 August changes were 579 cases and 304 deaths, and it contains a large 07--09 August restoration after a fallback record.  An earlier 22 July pulse is also visible.
* `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_cases.csv` both end at the 28 July snapshot: 20 cumulative cases, 2 deaths, 5 local cases, 15 imported cases, and no new confirmed cases listed from 22 June through 28 July.  `data/processed/uganda/numerical_data_uganda_metadata.json` confirms `dashboard_as_of_date = 2026-07-28`; this is Uganda's anchor.

## Hand arithmetic and delay interpretation

### DRC

All values are report-date cumulative observations and not occurrence-week counts.

* Latest fully legible weekly increment: cases `4,381 (09 Aug) - 3,802 (02 Aug) = 579`; deaths `2,011 - 1,707 = 304`.
* Prior-week increment: cases `3,802 (02 Aug) - 3,262 (26 Jul) = 540`; deaths `1,707 - 1,437 = 270`.  The successive-week ratios are `579 / 540 = 1.072` for cases and `304 / 270 = 1.126` for deaths.  These mix changes in incidence with reporting time and therefore signal instability rather than cohort completeness.
* The fallback record on 07 August is 3,636 cases and 1,551 deaths, below the 05 August totals of 4,053 and 1,850 by `417` and `299`.  Restoration from 07 to 09 August is `4,381 - 3,636 = 745` cases and `2,011 - 1,551 = 460` deaths.  This is not allocable to an occurrence cohort, but demonstrates substantial report-time/backfill uncertainty.
* The earlier 22 July pulse was `2,905 - 2,536 = 369` cases and `1,269 - 1,033 = 236` deaths.  The three preceding available daily changes (19--21 July) were 79, 50, and 63 cases (mean `64.0`) and 37, 32, and 34 deaths (mean `34.3`): pulse ratios `369 / 64.0 = 5.77` and `236 / 34.3 = 6.88`.
* For the target week only the first two calendar days have trustworthy post-week-start values: the reports moved from 4,381/2,011 on 09 August to 4,566/2,128 on 11 August, increments `4,566 - 4,381 = 185` cases and `2,128 - 2,011 = 117` deaths.  No credible values exist for 12--16 August.  Thus this is a markedly right-truncated endpoint, not evidence that the occurrence cohort was small.

These facts support missing-at-week-end medians of 0.700 for cases and 0.760 for deaths, higher than the prior week's profile because five of the seven target-week days lack coherent data.  The median PMF puts most recoverable reporting in +1 and +2, retains an extended +3/+4 tail because of the observed pulses, and gives deaths a slower profile owing to their larger relative pulse and the loss of a coherent death endpoint.

### Uganda

The last usable Uganda report (28 July) precedes the 16 August target-week end by `19` calendar days and the forecast date by `21` days.  There is therefore no target-week increment, endpoint pulse, or revision series with which to estimate a country-specific empirical delay distribution.  Conditional on a true target-week event, dashboard staleness supports very high missing-at-week-end fractions.  The long listed zero-run is consistent with reports, if they resume, concentrating initially in +1/+2, while the prolonged reporting gap supports a material +3/+4 tail.  The two cumulative recorded deaths make the death profile especially uncertain.

## Chosen median delay PMF and mapping

Each `+k` figure is the incremental fraction of the 10--16 August occurrence cohort expected to be reported during that subsequent reporting week.

| Country / metric | missing at week end | +1 | +2 | +3 | +4 | residual after +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.700 | 0.280 | 0.175 | 0.105 | 0.050 | 0.090 |
| DRC deaths | 0.760 | 0.255 | 0.195 | 0.145 | 0.075 | 0.090 |
| Uganda cases | 0.840 | 0.260 | 0.215 | 0.150 | 0.090 | 0.125 |
| Uganda deaths | 0.875 | 0.250 | 0.225 | 0.165 | 0.105 | 0.130 |

Median conservation and cumulative absence, by hand:

* DRC cases: `0.280 + 0.175 + 0.105 + 0.050 + 0.090 = 0.700`; still missing is `0.420`, `0.245`, `0.140`, `0.090`.
* DRC deaths: `0.255 + 0.195 + 0.145 + 0.075 + 0.090 = 0.760`; still missing is `0.505`, `0.310`, `0.165`, `0.090`.
* Uganda cases: `0.260 + 0.215 + 0.150 + 0.090 + 0.125 = 0.840`; still missing is `0.580`, `0.365`, `0.215`, `0.125`.
* Uganda deaths: `0.250 + 0.225 + 0.165 + 0.105 + 0.130 = 0.875`; still missing is `0.625`, `0.400`, `0.235`, `0.130`.

## Implied late reports for context

Neither country has a defensible target-week occurrence-cohort count: DRC has only two trustworthy report-date observations inside the target week and Uganda has none after 28 July.  Accordingly, count inversion would falsely treat reporting cadence as on-time cohort reporting.  On a neutral scale of 100 true target-week events, the median late reports are respectively DRC cases `(28.0, 17.5, 10.5, 5.0)`, DRC deaths `(25.5, 19.5, 14.5, 7.5)`, Uganda cases `(26.0, 21.5, 15.0, 9.0)`, and Uganda deaths `(25.0, 22.5, 16.5, 10.5)` at +1 through +4; the final values in the table remain absent after +4.  These are delay-profile scale illustrations, not count or incidence forecasts.

## Main uncertainties and self-check

The central uncertainty is data availability rather than an observed event-level delay distribution: DRC's corrupted fallbacks obscure five days of the latest reporting week, and Uganda's dashboard is 21 days old at forecast issue.  DRC daily pulses may combine true incidence with backlog release; Uganda's zero-run cannot distinguish no events from no fresh reporting.  Intervals are therefore intentionally wide, especially for Uganda deaths, and should not be interpreted as permanent-undercoverage bounds.

`forecasts/future_underreporting/2026-08-18.csv` has the required 13-field header and 36 data rows (18 per country).  Every fraction is in `[0,1]`, has three decimals, and obeys `lo90 <= lo50 <= median <= hi50 <= hi90`.  The median arithmetic above verifies conservation, the cumulative still-missing identity, and non-increasing `still_unreported_fraction`.  This remains a recoverable reporting-delay/backfill nowcast; the +4 residual is not a permanent-undercount estimate.
