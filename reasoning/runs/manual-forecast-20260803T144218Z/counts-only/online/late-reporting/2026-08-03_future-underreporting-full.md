# Recoverable reporting-delay nowcast — 3 August 2026

## Scope and reporting frame

This is a **recoverable reporting-delay/backfill nowcast**, not an incidence
forecast and not an estimate of cases/deaths permanently absent from
surveillance.  It estimates the share of an occurrence-week cohort that is
not in that week's report, allocates late arrivals over the next four weekly
reporting steps, and leaves a residual after +4.  The residual mixes reports
that may arrive after four weeks with events that may never be captured; only
a separate ascertainment model can estimate permanent undercount.

* Forecast date / frozen issue time / source commit: **2026-08-03**,
  `2026-08-03T14:42:20Z`, `81c55f87c85c782fa63c2a8875e43b2a1ddbf311`.
* The latest Sunday-ending reporting cohort is **2026-08-02**.  Late-report
  horizons end 2026-08-09, 2026-08-16, 2026-08-23 and 2026-08-30.
* The active-transmission countries in scope are **DRC and Uganda**.  No
  additional single imported/recovered medevac-only country is included.
* Anchors are country-specific: **DRC 2026-08-01** and **Uganda 2026-07-28**.
  These are retained per CSV row because treating the stale Uganda dashboard
  as observed through 2 August would understate right truncation.

## Evidence and provenance

All outbreak quantities below are from the frozen repository, not web
research.  The DRC file is `data/processed/DRC_numerical_data_daily.csv`; its
metadata identifies the official INSP processed-series URLs for
[confirmed cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv)
and [confirmed deaths](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv),
and records the [INSP SitRep 79](https://insp.cd/sitrep-n079-mve-b_01-08-2026/)
of **1 August 2026**.  The data file has 3,748 cases and 1,657 deaths on that
anchor.  The Uganda data are
`data/processed/uganda/numerical_data_uganda_cases.csv` and
`data/processed/uganda/numerical_data_uganda_numerical_values.csv`; its frozen
metadata records a 28 July 2026 dashboard snapshot of 20 cases, 2 deaths, zero
active contacts and zero current admissions.  The frozen Uganda metadata has
no public dashboard URL, so no external Uganda count was substituted.

I read `reasoning/2026-07-28_future-underreporting-full.md` and the mounted
prior CSV strictly as prior calibration information; their delay profiles were
not copied.  The nowcast script is
`tmp/build_late_reporting_forecast.py`.

### Reporting-dynamics signal

DRC is anchored on Saturday (six calendar days of the 27 July–2 August cohort),
but the cumulative series carries dated releases on only 27 July, 30 July, 31
July and 1 August: **486 cases and 220 deaths** in those report-date increments.
There are no records dated 28 or 29 July and no Sunday endpoint.  The 30 July
increment alone is 245 cases and 100 deaths, respectively 3.9 and 2.9 times
the 5 July–1 August medians over dated releases (63 and 35).  The immediately
prior 20–26 July calendar week had 839 and 470 report-date increments, with a
much larger 22 July consolidation (369 cases, 236 deaths).  This persistence
of irregular report-date batching supports material short-lag catch-up, but
the lack of onset dates and report vintages means it cannot identify which
occurrence week supplied each batch.

Uganda reports zero new confirmed cases every dated day from 22 June through
28 July, but its latest extract leaves five of the seven days in the current
cohort unobserved.  Its snapshot's zero contacts/admissions makes a large
current true cohort less likely, but this forecast is conditional on a true
cohort event and therefore still assigns appreciable right truncation.  The
death profiles have a longer tail than the case profiles because outcome
confirmation and retrospective death attribution can occur after case report.

## Method and parameterization

The framework is a discrete delay-distribution nowcast: each true cohort is
partitioned into reports made in week 0, incremental late reports at +1…+4,
and a remainder.  The method is informed by McGough et al.,
["Nowcasting by Bayesian Smoothing"](https://pmc.ncbi.nlm.nih.gov/articles/PMC7162546/)
(2020; accessed 2026-08-03), which explicitly models time-varying reporting
delay and the epidemic curve.  WHO's [*Diagnostic testing for Ebola disease and
Marburg virus disease: interim guidance*](https://www.who.int/publications/i/item/B09834)
(13 July 2026; accessed 2026-08-03) covers the pathway from specimen
collection through analysis and reporting.  It motivates treating confirmation
and reporting as a delay process, but **no numerical delay parameter was
imported from the web**.

Neither frozen country series provides onset/report pairs nor successive
vintages, so a data-fitted Bayesian delay triangle is not identifiable.  I
therefore used an evidence-elicited five-scenario analogue (90% low, 50% low,
median, 50% high, 90% high), with each scenario itself coherent.  The script
writes the CSV and asserts range, quantile order, 36 rows, median accounting,
and monotone cumulative missingness.

Median PMF mass, as fractions of the true current-week cohort:

| Country / metric | Missing week 0 | Late +1 | Late +2 | Late +3 | Late +4 | Still missing after +4 |
|---|---:|---:|---:|---:|---:|---:|
| DRC cases | 0.450 | 0.180 | 0.110 | 0.060 | 0.030 | 0.070 |
| DRC deaths | 0.520 | 0.190 | 0.130 | 0.080 | 0.045 | 0.075 |
| Uganda cases | 0.650 | 0.220 | 0.160 | 0.100 | 0.055 | 0.115 |
| Uganda deaths | 0.710 | 0.220 | 0.180 | 0.120 | 0.070 | 0.120 |

For every scenario, `unreported_this_week = sum(late +1..+4) + still +4`, and
`still +k = unreported_this_week - sum(late +1..+k)`.  For example, DRC cases
are `0.450 - (0.180 + 0.110 + 0.060 + 0.030) = 0.070` at +4.  Intervals are the
corresponding ordered scenario components, rather than independently rounded
intervals, preserving their accounting relationship.

## Count arithmetic for context only

The current DRC quantities are report-date increments, not a date-of-onset
cohort.  If (only illustratively) the 486 case reports were treated as the
on-time 55% of a cohort, the implied cohort is about 884 and the median late
arrivals would be about 159, 97, 53 and 27 cases at +1…+4, with 62 still absent
after +4.  Analogously, treating 220 death reports as the on-time 48% gives an
illustrative 458-death cohort and about 87, 60, 37 and 21 late reports, with 34
still absent after +4.  These figures are not count forecasts or a reassignment
of the 30 July batch.

Uganda has zero reports through its 28 July anchor, so division by an observed
on-time component is uninformative.  Conditional on ten true cohort events,
the median profiles imply 2.20, 1.60, 1.00 and 0.55 late case reports (1.15
still absent after +4); for ten deaths, they imply 2.20, 1.80, 1.20 and 0.70
late reports (1.20 still absent).  These are scale illustrations, not predicted
Uganda counts.

## Main uncertainties

The principal limitation is structural: report-date cumulative increments do
not identify occurrence date, and no frozen revision history identifies how a
given cohort filled over time.  DRC's batching supports an early catch-up peak
but could include real incidence, while Uganda's inactive, stale dashboard
cannot distinguish a delayed zero from delayed true events.  The after-+4
quantity is intentionally a residual bridge to permanent undercount, not an
estimate of permanent undercount itself.
