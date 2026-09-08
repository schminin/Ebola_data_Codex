# Recoverable late-report nowcast — 8 September 2026

## Scope and frame

This is a population-level nowcast of **recoverable reporting delay** for the
occurrence cohort in the most recent reporting week, Monday 31 August through
Sunday 6 September 2026. It estimates the fraction absent from that cohort's
own week report and the incremental fractions expected to arrive during the
following four weekly reporting steps. It is neither a transmission/count
forecast nor an estimate of permanent under-ascertainment.

* Forecast date / frozen issue time / source commit: **2026-09-08** /
  **2026-09-08T00:39:10Z** /
  `79d81d2ebb870673624d6aebb4733bad9988cfda`.
* Current-week ending: **2026-09-06**. Horizons +1 through +4 end on
  2026-09-13, 2026-09-20, 2026-09-27, and 2026-10-04.
* Countries: **DRC** and **Uganda**, the two countries in scope with
  active/ongoing reported transmission. A single imported, recovered
  medevac-only case in any other country is excluded; it is not evidence of
  ongoing local transmission. Uganda remains in scope because its frozen
  dashboard records five local cases in addition to 15 imported cases, but
  its current-week result is conditional on a true current cohort and does
  not assert new transmission in this week.
* `anchor_date` is country-specific: **2026-09-05** for DRC and
  **2026-07-28** for Uganda. This preserves the actual date of the latest
  country-specific observation rather than treating the issue date as an
  observation date.

`still_unreported_fraction(+4)` is the four-week delay remainder: reports
arriving after four weeks and/or events not ultimately captured by this
stream. It is only a bridge to permanent undercount, not an estimate of that
separate quantity.

## Sources and evidence used

All outbreak counts are from the frozen repository; no web count was used.
Only population-surveillance findings were retained.

1. `data/processed/DRC_numerical_data_daily.csv` and
   `data/processed/DRC_numerical_data_daily_metadata.json` are the primary
   DRC series. The metadata identifies INRB/INSP machine-readable
   [confirmed cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv)
   and [confirmed deaths](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv).
   The last matching source date is 5 September 2026 (6,604 cases; 3,175
   deaths); the metadata also records [INSP SitRep 114](https://insp.cd/sitrep-n114-mvebdb-06-09-2026/),
   published 6 September for the 5 September reporting day.
2. `data/processed/uganda/numerical_data_uganda_cases.csv`,
   `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and
   `data/processed/uganda/numerical_data_uganda_metadata.json` are the frozen
   Uganda dashboard snapshot. They end 28 July 2026, with 20 cumulative
   confirmed cases, two deaths, five local cases, 15 imported cases, and zero
   active contacts under follow-up. The metadata says “Updated 42 days ago” at
   this run; it does not preserve a public dashboard URL, so none is inferred.
3. I reviewed the newest entries in `data/context-summaries/context_summary.json`
   and `data/spread-summaries/spread_summary.json`. INSP reports dated 30
   August–6 September document point-of-control reporting completeness of
   45% then 55% in Bas-Uele, followed by missing completeness submissions on
   4–5 September; contact follow-up in Bas-Uele of 67.0–70.4% on 2–5
   September; unavailable Ituri points of control for security reasons; and
   new/continuing cases in newly affected North Kivu zones through 5
   September. These are access and surveillance-completeness signals, not a
   numeric report-delay distribution.
4. `data/processed/README_bdbv2026_mobility_data.md` and the local mobility
   files were reviewed. They are historical/static movement and access
   covariates with no linked occurrence-date/report-date records, so no
   mobility value was converted into a delay probability.
5. For method context only, the repository's web-research record cites the
   [ECDC modelling evidence synthesis (17 June 2026)](https://www.ecdc.europa.eu/sites/default/files/documents/modelling-evidence-bundibugyo-virus.pdf),
   which warns that aggregate-surveillance estimates are sensitive to later
   revisions. The retained web-research record also documents earlier sample
   backlog and >5-day reporting delays from a non-peer-reviewed reconstruction
   ([Preprints.org, 3 August 2026](https://doi.org/10.20944/preprints202608.0100.v1)).
   Neither source provides a current, linked delay PMF; they justify broad
   uncertainty and do not supply a parameter. A WHO assessment of surveillance
   under-ascertainment ([28 August 2026](https://www.who.int/news/item/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo---meeting-report))
   was likewise not translated into this four-week residual, because permanent
   undercount and recoverable late reporting are distinct.

The 1 September reasoning/forecast is a calibration comparator only. Its
numbers were not copied; this run moves the cohort one week forward and uses
the new 31 August–5 September DRC observations.

## Recent reporting signal and chosen delay shape

The DRC current cohort is right-truncated at its last day: the latest series
point is Friday 5 September, not the Sunday week end. From the 30 August
cumulative total to the 5 September total, the source reports **504 cases**
and **225 deaths** in six days. The preceding complete week (24–30 August)
reported 516 cases and 270 deaths; the one before it (17–23 August) reported
563 cases and 302 deaths. Thus daily reporting continues at a material rate,
but report-date increments cannot distinguish current occurrence from earlier
clearance, and the missing Sunday point plus new-area/access signals make a
high on-time fraction unsupported. I use moderate-to-high right truncation,
with a front-loaded one-to-two-week catch-up and a non-negligible 3–4-week
tail. Death attribution is assigned a lower on-time share and slower tail than
case confirmation because retrospective attribution is more plausible.

Uganda has no observation in the 31 August–6 September cohort: its anchor is
40 days before the cohort end and 42 days before forecast date. The dashboard
was flat from 21 June through 28 July and showed zero active contacts on 28
July, which weakly argues against a large contemporaneous cohort but cannot
measure the completeness of one. Conditional on a true case/death, an absent
current reporting stream therefore dominates: only small, uncertain +1–+4
recovery is allocated, and much remains after +4.

## Elicited PMFs and accounting

Each central PMF is `[on time, +1, +2, +3, +4, later than +4]`, as a fraction
of the true occurrence-week cohort. It is an evidence-based elicitation from
the right-truncation, reporting cadence, access, and stale-dashboard evidence
above—not a borrowed biological or clinical delay distribution.

| Country / metric | Central PMF | Unreported in week 0 |
|---|---:|---:|
| DRC cases | [0.360, 0.280, 0.170, 0.090, 0.050, 0.050] | 0.640 |
| DRC deaths | [0.250, 0.270, 0.200, 0.130, 0.070, 0.080] | 0.750 |
| Uganda cases | [0.080, 0.150, 0.160, 0.120, 0.090, 0.400] | 0.920 |
| Uganda deaths | [0.050, 0.120, 0.140, 0.120, 0.090, 0.480] | 0.950 |

For every country/metric, `unreported_this_week = 1 − on_time`;
`late_report_fraction(+k)` is the PMF's incremental mass at +k; and
`still_unreported_fraction(+k) = unreported_this_week − sum(late +1...+k)`.
For example, DRC cases are 0.640 − 0.280 = 0.360 still missing at +1 and
0.640 − (0.280 + 0.170 + 0.090 + 0.050) = 0.050 at +4. The 50% and 90%
columns are deliberately broad *marginal* elicitation intervals; their
medians, not their endpoints, are the coherent accounting PMFs.

## Diagnostic count translations (not a count forecast)

If the six observed DRC report-date additions were, counterfactually, only the
on-time part of this occurrence cohort, 504 / 0.360 = **1,400 case-equivalents**.
The PMF would imply approximately 389, 236, 125, and 69 late
case-equivalents in +1...+4 and 69 after +4. Similarly, 225 / 0.250 = **900
death-equivalents**, with approximately 243, 180, 117, and 63 in +1...+4 and
72 after +4. These are arithmetic diagnostics only: the numerator is a
six-day report-date total, not a linked occurrence cohort, and must not be
read as a four-week count prediction. Uganda has no current-week report-date
numerator, so no count translation is made.

## Output and validation

`tmp/build_late_reporting_forecast.py` generated
`forecasts/future_underreporting/2026-09-08_full.csv`. It asserts the exact
header, 36 rows (18 per country), valid ordered `[lo90, lo50, median, hi50,
hi90]` intervals, the median accounting identity, non-increasing
still-missing medians, and Sunday horizon dates.

The key uncertainty is the absence of a linked occurrence-date/report-date
revision history. DRC's six consecutive source days prove continued national
reporting, but not cohort completeness; Uganda's stale dashboard makes the
conditional reporting-delay decomposition especially uncertain. The +4 tail
is deliberately not equated with permanent undercount.
