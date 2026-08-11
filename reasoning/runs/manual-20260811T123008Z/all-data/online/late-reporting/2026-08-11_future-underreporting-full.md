# Recoverable late-report nowcast — 11 August 2026

## Scope and data cut

This is a population-level reporting-delay/backfill nowcast, not a forecast of
future incident cases or deaths.  It estimates the fraction of the occurrence
week ending **2026-08-09** that was absent from the report available in that
week and the portions expected to be subsequently recorded in the four
following report weeks.  `still_unreported_fraction` at +4 is the residual
after this recoverable-backfill window; it is a bridge to, but is **not**, an
estimate of permanent undercount.

* Forecast date: 2026-08-11; frozen issue time: 2026-08-11T12:54:48Z.
* DRC anchor: 2026-08-09.  The primary series is
  `data/processed/DRC_numerical_data_daily.csv`; its metadata identifies the
  authoritative INRB/INSP daily confirmed-case and confirmed-death series,
  latest date 2026-08-09, at
  https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv
  and
  https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv
  (source-date 2026-08-09; accessed in the frozen repository 2026-08-11).
* Uganda anchor: 2026-07-28, the final date in
  `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and
  `data/processed/uganda/numerical_data_uganda_cases.csv`.  The accompanying
  metadata says the dashboard was "Updated 12 days ago" and gives 20
  cumulative confirmed cases and 2 deaths.  The current-week fraction is thus
  conditional on a potentially unobserved/reported cohort, rather than an
  assertion that a case occurred.
* The task scope requests DRC and Uganda.  `data/spread-summaries/spread_summary.json`
  records that Uganda declared its outbreak over on 2026-07-28, and the
  2026-08-02 WHO summary in `data/context-summaries/context_summary.json`
  records no new Ugandan infections and completed follow-up from the previous
  imported event, while retaining a high reintroduction risk.  This differs
  from a medevac-only country: Uganda previously had 5 locally classified
  cases in its numerical data, so it is retained as directed.  Its end-state
  and stale dashboard lower the central recoverable-delay estimate and greatly
  widen the intervals.

## Evidence informing right truncation and delay shape

The DRC cumulative series rose from 3,802 cases and 1,707 deaths on 2 August
to 4,381 and 2,011 on 9 August: a report-date net change of 579 cases and 304
deaths.  It is not an onset-week series.  The same week contains +67 cases on
6 August, a -484 case reconciliation on 7 August, then +573 on 8 August and
+172 on 9 August; deaths changed +365 on 8 August and +95 on 9 August.  These
large corrections relative to the net weekly increase make the last point
right-truncated and preclude treating its daily increments as occurrence
incidence.

The local surveillance summary, drawing on INSP reports dated 5--8 August and
Africa CDC reports dated 4--7 August, says figures are provisional and revised
through laboratory investigation, reclassification, retrospective allocation,
harmonisation, and batch reporting; it explicitly attributes recent
fluctuations to reporting delays/progressive consolidation
(`data/context-summaries/context_summary.json`).  The same source reports
incomplete laboratory results in North Kivu and no Tshopo laboratory data by
7 August.  It also reports only 34% (10/29 health zones) burial-pillar
reporting in Ituri on 7 August, and an earlier WHO/INSP summary says 55.4% of
confirmed deaths through 2 August were outside treatment facilities.  Those
are reasons to make death attribution more delayed than case confirmation,
not to treat the difference as permanently missing.

Mobility was considered only as surveillance context: the reviewed
`data/processed/README_bdbv2026_mobility_data.md` describes 30,500 mean weekly
passengers through seven selected Uganda-side points of entry, from the
Imperial College report dated 2026-05-18
(https://www.imperial.ac.uk/mrc-global-infectious-disease-analysis/research-themes/preparedness-and-response-to-emerging-threats/report-ebola-18-05-2026/).
It has no time-aligned reporting-delay distribution and was not used as a
numeric delay parameter.  The 3 August prior CSV under
`prior_forecasts/future_underreporting/` was used only as a calibration check:
the current DRC central missing share is slightly higher because the new
reconciliation/incomplete-data evidence is stronger; its values were not
copied.  No earlier same-setting reasoning file was present.

For method framing only, the repository identifies Epiforecasts' versioned
real-time report as a Bayesian source publishing ascertainment estimates
(https://epiforecasts.io/BVDOutbreakSize/stable/index; accessed 2026-08-04 in
`data/web_research/flexible_summary.json`).  I used the standard cohort-delay
accounting identity below, not any external fitted delay distribution or
external outbreak count.

## Chosen delay PMFs and arithmetic

All entries are fractions of the true 9-August occurrence-week cohort.  The
central vectors are `[on-time, +1, +2, +3, +4, residual-after-+4]`:

| Country / metric | Cohort reporting-delay PMF | `unreported_this_week` |
| --- | --- | --- |
| DRC cases | [0.380, 0.300, 0.160, 0.090, 0.040, 0.030] | 0.620 |
| DRC deaths | [0.280, 0.260, 0.210, 0.130, 0.070, 0.050] | 0.720 |
| Uganda cases | [0.650, 0.200, 0.075, 0.035, 0.015, 0.025] | 0.350 |
| Uganda deaths | [0.580, 0.190, 0.105, 0.060, 0.030, 0.035] | 0.420 |

For each row, `still_unreported(+k) = unreported_this_week - sum(late +1 ...
+k)`.  Thus, for example, DRC cases are 0.620 - 0.300 = 0.320 still missing
at +1, and 0.620 - (0.300 + 0.160 + 0.090 + 0.040) = 0.030 at +4.  DRC deaths
are deliberately slower: 0.720 - (0.260 + 0.210 + 0.130 + 0.070) = 0.050 at
+4.  Intervals represent uncertainty in both latest-week truncation and the
allocation of backlog to the occurrence cohort; they are not independent
component forecasts, so the interval endpoints are not summed.

For scale only, applying the DRC central on-time shares to the report-date net
weekly changes gives an illustrative cohort size of about 1,524 cases
(579/0.380) and 1,086 deaths (304/0.280).  The corresponding implied late
reports are approximately 457, 244, 137 and 61 cases in +1 to +4 (46 after
+4), and 282, 228, 141 and 76 deaths (54 after +4).  These are diagnostic
translations of a report-date total that contains reconciliation; they are
not incidence or four-week count forecasts.  Uganda has no issued current-week
total after its 28-July dashboard snapshot, so an implied-count translation is
not identifiable and is intentionally omitted.

## Output and checks

Output: `forecasts/future_underreporting/2026-08-11_full.csv`.

The file has 36 rows: 18 for each requested country (9 per metric), the
required header, 3-decimal fractions, correct weekly horizon dates, and
country-specific anchors.  I checked that all values are in [0,1], every row's
interval is ordered `lo90 <= lo50 <= median <= hi50 <= hi90`, and each central
PMF sums to one.  Hence every central `unreported_this_week` equals the four
late fractions plus the +4 residual (to 0.001), and every central still-missing
series is non-increasing.  No generated calculation script was used; the
source paths and arithmetic above are the reproducibility record.

Main uncertainty is attribution: the DRC reconciliation can represent older
backlog, reclassification, or a current occurrence cohort, while Uganda's
stale post-declaration dashboard means both a zero cohort and an unreported
reintroduction remain compatible with the data.  The +4 residual should not
be read as the permanent undercount; it is simply what has not yet arrived
within this four-week recoverable-delay window.
