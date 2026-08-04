# Recoverable reporting-delay nowcast — 4 August 2026

## Scope and reporting frame

This is a **recoverable reporting-delay/backfill nowcast**, not an incidence
forecast and not an estimate of the permanent surveillance undercount.  It
partitions a true occurrence-week cohort into what made that week's report,
incremental late reports in the next four weekly reporting steps, and a
residual still missing after four weeks.  The last component can include
reports later than +4 as well as events never captured; it is only a bridge to
a separately estimated permanent-undercount tail.

* Forecast date / frozen issue time / source commit: **2026-08-04**,
  `2026-08-04T07:57:49Z`,
  `d695c2d35e5c4eeb195b0f95cdcf2554c32df5aa`.
* The most recent Sunday-ending reporting cohort is **2026-08-02**.  The late
  horizons end 2026-08-09, 2026-08-16, 2026-08-23, and 2026-08-30.
* The affected countries with active/ongoing reported transmission are **DRC**
  and **Uganda**.  No single imported/recovered medevac-only country was
  included.
* Country-specific anchors are **DRC 2026-08-02** and **Uganda 2026-07-28**:
  the DRC series includes its 2 August entry, whereas the Uganda extract is a
  28 July dashboard snapshot and must not be treated as observed through 2
  August.

## Evidence and provenance

Outbreak counts are exclusively from the frozen repository.  The DRC source is
`data/processed/DRC_numerical_data_daily.csv` and its metadata file
`data/processed/DRC_numerical_data_daily_metadata.json`.  The latter records
the official processed-series URLs for [confirmed cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv)
and [confirmed deaths](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv),
plus the [INSP SitRep 80](https://insp.cd/sitrep-n080-mve-b_02-08-2026/), all
as frozen for this run on 2026-08-04.  It has cumulative 3,802 confirmed cases
and 1,707 confirmed deaths on 2 August.  The Uganda sources are
`data/processed/uganda/numerical_data_uganda_cases.csv`,
`data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and
`data/processed/uganda/numerical_data_uganda_metadata.json`; their frozen
28 July snapshot has 20 cases, 2 deaths, zero active contacts, zero current
admissions, and 2,482 persons tested.  The metadata supplies no public
dashboard URL, so no external count was substituted.

I read `reasoning/2026-08-03_future-underreporting-full.md` and the mounted
`prior_forecasts/future_underreporting/2026-08-03_full.csv` as prior
calibration only, not as values to copy.  The new DRC anchor includes the
previously unavailable 2 August release; the unchanged Uganda anchor leaves
the current-week right edge stale.

### Reporting-dynamics signal

For DRC, the 27 July–2 August calendar cohort has **540** case and **270**
death report-date increments (3,262 to 3,802; 1,437 to 1,707).  Dated releases
within it are 27 July: 98/50, 30 July: 245/100, 31 July: 69/34, 1 August:
74/36, and 2 August: 54/50 (cases/deaths); there are no entries dated 28 or 29
July.  The 30 July release alone is 45%/37% of the current-week report-date
increments.  The previous calendar week (20–26 July) added 789/438 and
contained a 22 July consolidation of 369/236.  These repeated batches, and
the large 27 July jump in suspected cases under investigation (12,122 to
13,882), support substantial short-lag catch-up and an uncertain longer tail.
Because these are report dates rather than event dates, neither batch can be
assigned to the 27 July–2 August occurrence cohort.

For Uganda, the case series records zero new confirmed cases on every dated
day from 22 June through 28 July, but provides no observations for 29 July–2
August: five of the seven days of the assessed cohort are unobserved.  The
zero contacts and admissions reduce the plausibility of a large current true
cohort, but the requested fraction is conditional on a true cohort event; the
stale right edge therefore still implies high incompleteness.  Death outcome
confirmation/retrospective attribution is assigned a longer and more uncertain
tail than case confirmation in both countries.

## Method and parameterization

The framework is the discrete delay-distribution approach used in Bayesian
nowcasting: a cohort is split by reporting delay while the epidemic curve is
handled separately.  It follows the structure in McGough et al.,
["Nowcasting by Bayesian Smoothing"](https://pmc.ncbi.nlm.nih.gov/articles/PMC7162546/)
(2020; accessed 2026-08-04), which models reporting delays and cautions that
nowcasting is difficult when delay-zero reporting is low and variable.  WHO's
[Diagnostic testing for Ebola disease and Marburg virus disease: interim guidance](https://www.who.int/publications/i/item/B09834)
(9 July 2026; accessed 2026-08-04) covers the pathway from specimen collection
through diagnostic analysis and reporting.  It supports treating confirmation
as a reporting process, but **no numerical EVD delay distribution was imported
from the web**.

The frozen data contain neither onset/report-date pairs nor a sequence of
revised vintages; an empirical Bayesian delay triangle is consequently not
identifiable.  I instead applied five evidence-elicited ordered delay-PMF
scenarios (90% low, 50% low, median, 50% high, 90% high), encoded and checked
in `tmp/build_late_reporting_forecast.py`.  Every scenario conserves the
cohort: `missing_0 = late_1 + late_2 + late_3 + late_4 + residual_4`.  Reported
intervals are the corresponding ordered scenario components, so they preserve
quantile ordering; the CSV additionally validates bounds, 36 rows, median
accounting, and monotone cumulative missingness.

Median delay PMFs, fractions of the true 27 July–2 August cohort:

| Country / metric | Missing week 0 | Late +1 | Late +2 | Late +3 | Late +4 | Still missing after +4 |
|---|---:|---:|---:|---:|---:|---:|
| DRC cases | 0.380 | 0.170 | 0.090 | 0.045 | 0.025 | 0.050 |
| DRC deaths | 0.440 | 0.180 | 0.110 | 0.070 | 0.035 | 0.045 |
| Uganda cases | 0.670 | 0.240 | 0.170 | 0.100 | 0.055 | 0.105 |
| Uganda deaths | 0.730 | 0.240 | 0.190 | 0.120 | 0.065 | 0.115 |

For example, the DRC case profile maps as
`0.380 - (0.170 + 0.090 + 0.045 + 0.025) = 0.050` still missing at +4;
the intermediate cumulative values are 0.210, 0.120, 0.075, and 0.050.
`unreported_this_week` is supplied only at horizon 0; each subsequent horizon
has an incremental `late_report_fraction` and a cumulative
`still_unreported_fraction`.

## Count arithmetic for context only

The current DRC values are report-date increments, not event-date cohorts.  If
the 540 case reports were illustratively the on-time 62% of the cohort, the
implied cohort would be about 871; the median late arrivals would be about
148, 78, 39, and 22 cases, with 44 still absent after +4.  If 270 death reports
were the on-time 56%, the corresponding illustrative cohort is about 482, with
about 87, 53, 34, and 17 late deaths and 22 still absent after +4.  These are
not count forecasts and do not reassign the dated DRC batches.

Uganda has no new observed reports through its 28 July anchor, making an
on-time denominator uninformative.  Conditional on ten true cohort events,
the median profiles imply 2.40, 1.70, 1.00, and 0.55 late case reports (1.05
still missing after +4), or 2.40, 1.90, 1.20, and 0.65 late death reports (1.15
still missing after +4).  These are scale illustrations rather than forecast
counts.

## Main uncertainties

The core uncertainty is structural: the repository contains cumulative
report-date releases, not an occurrence-by-reporting-date delay triangle or
revision vintages.  DRC's batches demonstrate catch-up but mix older backlog
with real incidence; the 2 August report improves endpoint completeness but
does not resolve that allocation.  Uganda's stale but apparently inactive
dashboard cannot distinguish a delayed zero from a delayed true event.  The
after-+4 residual deliberately remains a recoverable-delay bridge, **not** an
estimate of permanent undercount.
