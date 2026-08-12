# Recoverable reporting-delay nowcast — 12 August 2026

## Scope and frame

This is a counts-only, offline nowcast of **recoverable reporting delay** for the latest seven-day reporting cohort.  It is not a forecast of future incidence or a permanent-undercoverage estimate.  The run context fixes `forecast_date = 2026-08-12`, issue time `2026-08-12T15:46:48Z`, and source commit `59a55cc42b97df638d8a414001e7f8b1fd45199b`.

I read the supplied same-setting companion prior, `reasoning/2026-08-11_future-underreporting_v3.md`, as a prior and the prior solution `prior_forecasts/future_underreporting/2026-08-11_v2.csv` only as a calibration comparison.  The values below were selected from the newly read processed endpoint and its stated evidence, not copied from either prior output.

The most recent completed reporting week is Monday 03 August--Sunday 09 August 2026, so `current_week_ending = 2026-08-09`.  The country-specific anchors are the latest observations actually used: DRC `2026-08-10` and Uganda `2026-07-28`.  Horizon weeks end 16, 23, and 30 August and 06 September.  DRC and Uganda are retained as the currently affected countries.  Uganda is not excluded as a single imported/recovered medevac-only event: its final dashboard snapshot contains 20 cumulative cases, of which 5 are local and 15 imported.

`still_unreported_fraction` is cumulative absence of the 03--09 August occurrence cohort after a horizon.  Its +4 value includes the part that may be reported after four weeks and the part that may never be captured; it is therefore only a bridge to permanent undercount, not a permanent-undercount estimate.

## Evidence read

* `data/processed/DRC_numerical_data_daily.csv` is the newest DRC numerical series.  It reaches 10 August at 4,449 confirmed cases and 2,061 confirmed deaths; on 09 August it records 4,381 and 2,011, and on 02 August 3,802 and 1,707.
* The DRC endpoint has a clear source/reporting discontinuity: 05 August records 4,053 cases and 1,850 deaths; 06 August records 4,120 cases with a missing death value; the fallback observation for 07 August is 3,636 cases and 1,551 deaths; the series then reaches 4,381 and 2,011 on 09 August and 4,449 and 2,061 on 10 August.  The corresponding fallback provenance and the DRC component latest-date/value pairs are documented in `data/processed/DRC_numerical_data_daily_metadata.json`; that metadata labels the combined output `fallback_changed_output: true`.
* The same DRC series shows an earlier report-time pulse: 22 July is 2,905 cases and 1,269 deaths, versus 2,536 and 1,033 on 21 July.  The preceding changes on 19--21 July can be read directly from the file.
* `data/processed/uganda/numerical_data_uganda_cases.csv` ends on 28 July at 20 cases, with zero new cases on every listed day from 22 June onward.  `data/processed/uganda/numerical_data_uganda_numerical_values.csv` repeats the 17, 20, 21, and 28 July snapshot: 20 cases, 2 deaths, 5 local cases, 15 imported cases, zero admissions and zero active contacts.  `data/processed/uganda/numerical_data_uganda_metadata.json` confirms the 28 July anchor and 66 case-series rows.
* `data/processed/outdated_INSP_reports.csv` has one superseded May filename only.  It does not supply matched successive numerical vintages.  None of the processed inputs provides occurrence-date/report-date linkage, test-turnaround data, or a directly estimable revision distribution.

## Hand arithmetic and delay interpretation

### DRC

All numbers here are report-date cumulative observations from `DRC_numerical_data_daily.csv`, not occurrence-week counts.

* Current-week observed increments: cases `4,381 - 3,802 = 579`; deaths `2,011 - 1,707 = 304`.
* Preceding reporting-week increments: cases `3,802 - 3,262 = 540`; deaths `1,707 - 1,437 = 270`.  Thus target/preceding ratios are `579 / 540 = 1.072` and `304 / 270 = 1.126`.  These confound incidence and reporting timing, so they are a truncation signal rather than direct cohort completeness.
* Fallback discontinuity: the 07 August entry is lower than 05 August by `4,053 - 3,636 = 417` cases and `1,850 - 1,551 = 299` deaths.  It is lower than the 06 August case entry by `4,120 - 3,636 = 484`.  The visible restoration from 07 to 09 August is `4,381 - 3,636 = 745` cases and `2,011 - 1,551 = 460` deaths; the next-day change is `4,449 - 4,381 = 68` and `2,061 - 2,011 = 50`.  These are not allocable to an occurrence cohort, but support substantial endpoint delay/backfill uncertainty.
* Earlier pulse: the 22 July changes are `2,905 - 2,536 = 369` cases and `1,269 - 1,033 = 236` deaths.  The 19--21 July case changes are 79, 50, and 63 (mean `(79 + 50 + 63)/3 = 64.0`; pulse ratio `369/64.0 = 5.77`).  Death changes are 37, 32, and 34 (mean `34.3`; pulse ratio `236/34.3 = 6.88`).

The central profile sets missing-at-week-end to 0.510 for cases and 0.590 for deaths.  The relatively rapid restoration after the fallback assigns most recoverable delay to +1 and +2, with a smaller +3/+4 tail reflecting the large earlier pulses.  Deaths have a higher, slower profile because the endpoint death field is missing on 06 August and death reporting shows a proportionately larger pulse.  These allocations are explicitly model judgements from aggregate reporting evidence, not observed individual event linkages.

### Uganda

The final Uganda observation precedes the target week end by 12 calendar days (and precedes the forecast date by 15 days).  No target-week report-date increment, endpoint pulse, or revision history is available.  Conditional on a true event in the target cohort, this dashboard staleness supports a high current missing share.  The long zero-run supports concentrating eventual resumption-related reports in +1/+2, but retaining a wider +3/+4 tail than DRC because the dashboard may remain stale.  The two recorded deaths leave the death distribution especially uncertain, hence its somewhat higher central missing share and broad intervals.

## Chosen median delay PMF and mapping

Each `+k` number is the incremental fraction of the true 03--09 August cohort newly reported in that subsequent reporting week.

| Country / metric | missing at week end | +1 | +2 | +3 | +4 | residual after +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.510 | 0.235 | 0.130 | 0.080 | 0.030 | 0.035 |
| DRC deaths | 0.590 | 0.205 | 0.155 | 0.115 | 0.060 | 0.055 |
| Uganda cases | 0.760 | 0.280 | 0.205 | 0.125 | 0.070 | 0.080 |
| Uganda deaths | 0.810 | 0.275 | 0.220 | 0.145 | 0.080 | 0.090 |

Median coherence, by hand:

* DRC cases: `0.235 + 0.130 + 0.080 + 0.030 + 0.035 = 0.510`; still missing is `0.275`, `0.145`, `0.065`, `0.035`.
* DRC deaths: `0.205 + 0.155 + 0.115 + 0.060 + 0.055 = 0.590`; still missing is `0.385`, `0.230`, `0.115`, `0.055`.
* Uganda cases: `0.280 + 0.205 + 0.125 + 0.070 + 0.080 = 0.760`; still missing is `0.480`, `0.275`, `0.150`, `0.080`.
* Uganda deaths: `0.275 + 0.220 + 0.145 + 0.080 + 0.090 = 0.810`; still missing is `0.535`, `0.315`, `0.170`, `0.090`.

## Implied late reports for scale only

For DRC only, mechanically treating the current report-date increments as the on-time shares gives a case cohort scale of `579 / (1 - 0.510) = 1,181.633` and a death cohort scale of `304 / (1 - 0.590) = 741.463`.  The median DRC case PMF corresponds to illustrative late arrivals of `1,181.633 x (0.235, 0.130, 0.080, 0.030) = (277.684, 153.612, 94.531, 35.449)`, with `41.357` residual after +4.  The death profile maps to `741.463 x (0.205, 0.155, 0.115, 0.060) = (152.000, 114.927, 85.268, 44.488)`, with `40.780` residual.  Because the data do not assign report-date totals to occurrence weeks, these are scale illustrations only, not count forecasts.

Uganda has no observed target-week report count, so that inversion is undefined.  Per 100 true target-week events, the case profile represents 28.0, 20.5, 12.5, and 7.0 late reports (8.0 residual); the death profile represents 27.5, 22.0, 14.5, and 8.0 (9.0 residual).  Again, these are delay-profile illustrations rather than forecasts of cases or deaths.

## Self-check

`forecasts/future_underreporting/2026-08-12.csv` has the required 13-field header and 36 data rows: 18 per country.  Every displayed fraction is in `[0,1]` and has three decimals.  The median hand arithmetic above verifies conservation, each cumulative still-missing identity, and non-increasing still-missing medians.  Each CSV row obeys `lo90 <= lo50 <= median <= hi50 <= hi90`.  This is a recoverable reporting-delay/backfill nowcast; the +4 residual is not a permanent-underreporting estimate.
