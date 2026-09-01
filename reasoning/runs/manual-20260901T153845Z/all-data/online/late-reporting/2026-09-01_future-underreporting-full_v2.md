# Recoverable late-report nowcast — 1 September 2026 (v2)

## Scope and frame

This is a population-level nowcast of **recoverable reporting delay** for the
occurrence cohort in the latest reporting week, Monday 24 August through Sunday
30 August 2026. It estimates what fraction of that cohort is absent from its
own week-ending report and how that missing fraction is expected to arrive over
the next four weekly reporting steps. It is not a transmission forecast, an
estimate of true weekly counts, or an estimate of permanent under-ascertainment.

* Forecast date / frozen issue time / source commit: **2026-09-01** /
  **2026-09-01T16:01:42Z** / `db1d6c81512cfb49f3f95bc5558c64430c33bd41`.
* Current-week ending: **2026-08-30**. Horizons +1…+4 end on 2026-09-06,
  2026-09-13, 2026-09-20, and 2026-09-27.
* Countries: **DRC** and **Uganda**, per the task's active/ongoing-transmission
  frame. Uganda is retained rather than treated as medevac-only: its frozen
  dashboard contains 5 local cases as well as 15 imported cases. Its forecast
  is conditional on a true current-week cohort; it does not claim new Ugandan
  transmission occurred this week.
* Country-specific data anchors: **2026-08-30** for DRC and **2026-07-28** for
  Uganda. The 33-day gap between Uganda's latest data and the current-week end
  is itself the dominant Uganda right-truncation signal.

`still_unreported_fraction(+4)` is the four-week reporting-delay remainder. It
may include reports that arrive later than four weeks and/or events not captured
by this surveillance stream. It is a bridge to, **not an estimate of**, the
separately estimated permanent undercount.

## Evidence and provenance

All outbreak counts came from frozen repository files; no web count was used.

1. `data/processed/DRC_numerical_data_daily.csv` is the primary DRC series.
   Its metadata (`data/processed/DRC_numerical_data_daily_metadata.json`)
   identifies the INRB/INSP machine-readable [confirmed-case](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv)
   and [confirmed-death](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv)
   sources, and [INSP SitRep 108, 30 August 2026](https://insp.cd/sitrep-n108-mvebdb-30-08-2026/).
   The frozen processed series has usable values through 30 August: 6,100
   cumulative cases and 2,950 deaths.
2. `data/processed/uganda/numerical_data_uganda_cases.csv`,
   `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and
   `data/processed/uganda/numerical_data_uganda_metadata.json` are the Uganda
   dashboard snapshot. They end on 28 July (20 cumulative cases, 2 deaths,
   0 active contacts under follow-up). The metadata says “Updated 35 days ago”
   at the issue date; it preserves no public URL, so none is invented here.
3. I reviewed the newest qualitative material in
   `data/{context,spread,npi,pharma}-summaries/` and the acceptance,
   effectiveness, other-findings, and flexible web-research summaries. The
   retained delay evidence is: INSP-derived context (report days 29–30 August)
   gives point-of-entry/control reporting completeness of 45% and 55% in
   Bas-Uele and a non-functional Ituri point of control for security reasons;
   spread summaries record newly affected health zones during 24–30 August.
   A locally retained AP report, dated 31 August ([source](https://apnews.com/article/congo-ebola-virus-outbreak-e3bd4026809c9b59199b2bbeae9ac1f9)),
   documents interruption of a local operation on 29 August. These support
   tail uncertainty but supply no numerical occurrence-to-report delay PMF.
   No clinical or operational biological content was used.
4. `data/processed/README_bdbv2026_mobility_data.md` and the local mobility
   datasets were reviewed. They are static/historical movement or access
   covariates—not linked report-date/occurrence-date records—so no mobility
   value was converted into a reporting-delay probability.
5. For method framing only, the repository's
   `data/web_research/other_findings_summary.json` cites the [ECDC modelling
   evidence synthesis, 17 June 2026](https://www.ecdc.europa.eu/sites/default/files/documents/modelling-evidence-bundibugyo-virus.pdf),
   which cautions that aggregate-surveillance estimates can be sensitive to
   later revisions. It supplied no PMF or current-outbreak count here.

The mounted prior reasoning and forecast were calibration comparators only.
Their figures were not copied: this frozen DRC series now has consistent
machine-readable 29–30 August values, changing the truncation assessment.

## Recent reporting signal and interpretation

In DRC, usable cumulative values rise from 5,656 cases and 2,715 deaths on
24 August to 6,100 and 2,950 on 30 August: report-date additions of **444
cases** and **235 deaths**. Daily updates throughout the week reduce the
extreme “missing final days” concern in the prior frozen version. However,
these are report-date rather than occurrence-date additions; no linked revision
history is available; new areas and reporting-completeness gaps persist; and
death attribution can be retrospective. I therefore use moderate case
right-truncation and a lower on-time share/slower tail for deaths.

Uganda has no observation at all for 24–30 August: its latest source date is
33 days earlier. Reports were flat from 21 June and show zero active contacts
on 28 July—weak evidence against a broad fast-moving current cohort—but cannot
establish reporting completeness. Conditional on a true case/death, the absent
current reporting stream dominates and leaves a large +4 remainder. This is a
reporting-status uncertainty, not evidence of unreported incidence.

## Elicited delay PMFs and arithmetic

Each central PMF is `[on time, +1, +2, +3, +4, later than +4]`, fractions of
the true occurrence-week cohort. It is an evidence-based elicitation from the
right-truncation/access evidence above, not a borrowed biological or clinical
delay distribution.

| Country / metric | Central PMF | `unreported_this_week` |
|---|---:|---:|
| DRC cases | [0.400, 0.270, 0.160, 0.080, 0.040, 0.050] | 0.600 |
| DRC deaths | [0.300, 0.260, 0.180, 0.110, 0.070, 0.080] | 0.700 |
| Uganda cases | [0.100, 0.160, 0.160, 0.110, 0.080, 0.390] | 0.900 |
| Uganda deaths | [0.070, 0.120, 0.140, 0.120, 0.100, 0.450] | 0.930 |

For every group, `unreported_this_week = 1 − on_time`; late report fraction is
the incremental PMF mass; and `still_unreported(+k) = unreported_this_week −
Σ(late +1…+k)`. For example DRC cases give 0.600 − 0.270 = 0.330 at +1 and
0.600 − (0.270 + 0.160 + 0.080 + 0.040) = 0.050 at +4. Interval columns are
marginal uncertainty summaries; the median columns are the coherent accounting
PMFs.

## Diagnostic count translation only

If the DRC’s 444 weekly report-date case additions were treated *solely* as the
on-time portion of this cohort, 444 / 0.400 = **1,110 case-equivalents** and
the implied +1…+4 late amounts are about 300, 178, 89, and 44 (56 after +4).
Treating 235 deaths likewise gives 235 / 0.300 = **783 death-equivalents** and
about 204, 141, 86, and 55 at +1…+4 (63 after +4). These diagnostics are not a
four-week count forecast: report-date totals cannot identify the occurrence
cohort. Uganda has no current-week numerator, so no translation is made.

## Output and checks

`tmp/build_late_reporting_forecast.py` writes
`forecasts/future_underreporting/2026-09-01_full_v2.csv`. It asserts the exact
header and 36 rows (18/country), valid ordered intervals, the median accounting
identity, non-increasing still-missing medians, and Sunday horizon dates.

The key structural uncertainty is that neither country supplies a linked
occurrence-date/report-date revision history. DRC’s daily reports support less
severe central truncation than the prior frozen data, but cannot distinguish
new reports from cleared backlog; Uganda’s stale dashboard makes its conditional
delay decomposition especially uncertain.
