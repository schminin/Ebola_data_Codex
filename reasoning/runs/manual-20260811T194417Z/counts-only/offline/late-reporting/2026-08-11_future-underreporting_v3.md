# Recoverable reporting-delay nowcast — 11 August 2026 (v3)

## Scope and frame

This offline, counts-only nowcast concerns recoverable reporting delay for the latest seven-day reporting cohort, not future incidence or permanent surveillance undercount. The run context fixes `forecast_date = 2026-08-11`, frozen issue time `2026-08-11T20:16:00Z`, and frozen source commit `06f36b347e4fdac7aeeee9dac65ae9a605d30113`.

I read `reasoning/2026-08-11_future-underreporting_v2.md` as the specified same-setting prior and `prior_forecasts/future_underreporting/2026-08-11.csv` only for calibration comparison. The estimates below are independently selected from the current processed series; no prior values are copied into this output.

The most recent complete reporting week in the available DRC series is Monday 03 August through Sunday 09 August 2026, so `current_week_ending = 2026-08-09`. The DRC anchor is `2026-08-09`. The supplied Uganda numerical series and dashboard snapshot end on `2026-07-28`, therefore its country-specific anchor is `2026-07-28`; there are no Uganda observations for any day of the target week. Horizons +1 to +4 end on 16, 23, and 30 August and 06 September.

The countries are DRC and Uganda. Uganda is retained because its final dashboard snapshot records 5 local cases alongside 15 imported cases, so it is not a single imported/recovered medevac-only case. No other current affected-country numerical series is supplied.

`still_unreported_fraction` is cumulative absence of the 03--09 August occurrence cohort at each horizon. Its +4 value can include reports arriving after four weeks and events never captured; it is a bridge to, and is not an estimate of, permanent undercount.

## Evidence read

* `data/processed/DRC_numerical_data_daily.csv` is the newest supplied DRC numerical series. It gives 3,802 confirmed cases and 1,707 confirmed deaths on 02 August, rising to 4,381 and 2,011 on 09 August.
* The same file shows an endpoint discontinuity: on 05 August it lists 4,053 cases and 1,850 deaths; on 06 August cases are 4,120 (death missing); on 07 August it falls to 3,636 cases and 1,551 deaths; then it rises to 4,381 and 2,011 by 09 August. Cumulative totals should not decline, so this must be treated as a reporting/source discontinuity rather than occurrence-week incidence.
* `data/processed/DRC_numerical_data_daily_metadata.json` says the confirmed case/death component series have `latest_date` 2026-08-09 and that `fallback_changed_output` is true. Its INSP fallback entries identify report 84 on 06 August (4,120 cases and no death value) and report 85 on 07 August (3,636 cases, 1,551 deaths). This corroborates the endpoint source break.
* `data/processed/uganda/numerical_data_uganda_cases.csv` ends on 28 July at 20 cumulative cases and has zero added cases for each listed date from 22 June through 28 July. `data/processed/uganda/numerical_data_uganda_numerical_values.csv` has identical 17, 20, 21, and 28 July snapshots: 20 cases, 2 deaths, 5 local cases, 15 imported cases, zero current admissions, and zero active contacts. `data/processed/uganda/numerical_data_uganda_metadata.json` confirms the 28 July dashboard anchor and 66 case-series rows.
* `data/processed/outdated_INSP_reports.csv` holds one superseded May filename. It is not a successive numerical-vintage series, so it cannot identify a revision-delay distribution.

There is no matched onset-date/report-date data, laboratory-turnaround series, or successive-vintage table in the repository. The data consequently support a nowcast based on right truncation, report pulses, source discontinuity, and dashboard staleness, but do not directly identify occurrence-to-report lags. Intervals are deliberately broad for that reason.

## Hand arithmetic and delay interpretation

### DRC

All figures in this subsection are cumulative observations from `DRC_numerical_data_daily.csv`.

* The target-week report-date increments are cases `4,381 - 3,802 = 579` and deaths `2,011 - 1,707 = 304`.
* The preceding Monday--Sunday reporting-week increments are cases `3,802 - 3,262 = 540` and deaths `1,707 - 1,437 = 270`. The endpoint week / preceding-week ratios are therefore `579 / 540 = 1.072` and `304 / 270 = 1.126`. These ratios combine possible incidence change and delayed reporting; they are not direct cohort-completeness measurements.
* The 07 August fallback is below the 05 August value by `4,053 - 3,636 = 417` cases and `1,850 - 1,551 = 299` deaths, and is below the 06 August case value by `4,120 - 3,636 = 484`. From the 07 August fallback to 09 August, the recorded rise is `4,381 - 3,636 = 745` cases and `2,011 - 1,551 = 460` deaths. These magnitudes cannot be allocated to an occurrence week, but imply material near-endpoint reporting uncertainty.
* Earlier report-time pulses demonstrate a non-negligible delayed component: the case change on 22 July is `2,905 - 2,536 = 369`, compared with changes of 79, 50, and 63 on 19--21 July (mean `(79 + 50 + 63) / 3 = 64.0`; `369 / 64.0 = 5.77`). The corresponding death change is `1,269 - 1,033 = 236`, versus 37, 32, and 34 (mean `34.3`; `236 / 34.3 = 6.88`). Again, these are report-time pulses, not known onset-week revisions.

The resulting median missing share is 0.535 for cases and 0.620 for deaths. I put most recoverable DRC case delay in +1/+2 because the post-fallback recovery occurs within two observations, while retaining a small +3/+4 tail because earlier pulses are large. Deaths are assigned a larger, slower tail because their pulse is proportionally larger and the endpoint has a missing 06 August death observation. Those differential weights are model judgements constrained by the cited aggregate reporting evidence, not individual-level linkage.

### Uganda

The target week ends 12 calendar days after the final Uganda observation. Thus all seven target-week days are unobserved in the supplied country series. There is no current-week increment, observed endpoint backlog dump, or numerical revision history to invert. Conditional on a true target-week event, the stale source supports a high missing fraction; the long prior zero-run supports most resumption-related reporting in +1/+2, with substantial +3/+4 uncertainty because the dashboard could remain stale. The two recorded cumulative deaths make the death profile especially uncertain, so its central share and tail are both higher.

## Chosen median delay PMF and mapping

Each entry is a fraction of the true 03--09 August cohort. The +1 through +4 columns are **incremental** late reports.

| Country / metric | missing at week end | +1 | +2 | +3 | +4 | residual after +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.535 | 0.250 | 0.140 | 0.070 | 0.035 | 0.040 |
| DRC deaths | 0.620 | 0.220 | 0.165 | 0.110 | 0.060 | 0.065 |
| Uganda cases | 0.740 | 0.290 | 0.200 | 0.115 | 0.060 | 0.075 |
| Uganda deaths | 0.790 | 0.290 | 0.215 | 0.135 | 0.070 | 0.080 |

Median coherence, by hand:

* DRC cases: `0.250 + 0.140 + 0.070 + 0.035 + 0.040 = 0.535`; still missing at +1...+4 is `0.285`, `0.145`, `0.075`, `0.040`.
* DRC deaths: `0.220 + 0.165 + 0.110 + 0.060 + 0.065 = 0.620`; still missing is `0.400`, `0.235`, `0.125`, `0.065`.
* Uganda cases: `0.290 + 0.200 + 0.115 + 0.060 + 0.075 = 0.740`; still missing is `0.450`, `0.250`, `0.135`, `0.075`.
* Uganda deaths: `0.290 + 0.215 + 0.135 + 0.070 + 0.080 = 0.790`; still missing is `0.500`, `0.285`, `0.150`, `0.080`.

## Implied late reports for scale only

For DRC only, mechanically treating the 579 and 304 target-week report-date increments as on-time shares gives case cohort scale `579 / (1 - 0.535) = 1,245.16` and death cohort scale `304 / (1 - 0.620) = 800.00`. The case PMF then corresponds to illustrative late report arrivals of `1,245.16 x (0.250, 0.140, 0.070, 0.035) = (311.29, 174.32, 87.16, 43.58)`, with 49.81 residual after +4. The death PMF maps to `800.00 x (0.220, 0.165, 0.110, 0.060) = (176.00, 132.00, 88.00, 48.00)`, with 52.00 residual.

Uganda has no report-date count for the target week, so the same inversion is undefined. Per 100 true target-week events, its case profile represents 29.0, 20.0, 11.5, and 6.0 later reports (7.5 residual), and the death profile 29.0, 21.5, 13.5, and 7.0 (8.0 residual). These are scale illustrations, not count forecasts.

## Self-check

`forecasts/future_underreporting/2026-08-11_v2.csv` has the prescribed 13-field header and 36 data rows: 18 per country. Every fraction is in `[0,1]` and shown to three decimals. For each country-metric the hand arithmetic above verifies median conservation (`missing at week end = four incremental late shares + +4 residual`), the cumulative still-missing identity, and non-increasing median still-missing shares. Each interval row is ordered `lo90 <= lo50 <= median <= hi50 <= hi90`. This remains a recoverable reporting-delay/backfill nowcast; the +4 residual is not permanent undercount.
