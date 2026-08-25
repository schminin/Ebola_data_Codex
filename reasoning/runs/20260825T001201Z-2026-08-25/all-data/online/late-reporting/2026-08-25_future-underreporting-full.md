# Recoverable late-report nowcast — 25 August 2026

## Scope and forecast frame

This is a population-level reporting-delay nowcast for the occurrence cohort in the
most recent reporting week, **Monday 17 August through Sunday 23 August 2026**.
It estimates what fraction of that week's true cases and deaths was not represented
in the report for that week, then apportions recoverable late reporting across the
next four week-ending dates.  It is not an incidence forecast and it is not a
total-ascertainment estimate.  The `still_unreported_fraction` at +4 denotes the
part still missing after the four-week reporting window; it is only a bridge to
the separately estimated permanent-undercount tail.

* Forecast date / frozen issue time: **2026-08-25** / `2026-08-25T00:24:36Z`.
  Frozen source commit: `ba6be5703853bc3ad61de0b043758df6e326a461`.
* Countries: **DRC** and **Uganda**, as specified in the run contract.  Uganda is
  included because its frozen dashboard records five local cases alongside imported
  cases; it is not classified as a single imported/recovered medevac-only event.
* Current week ending: **2026-08-23**.  +1 through +4 end on 2026-08-30,
  2026-09-06, 2026-09-13, and 2026-09-20.
* Country-specific anchors: **DRC 2026-08-22**, the date of the newest repository
  data-quality fallback; **Uganda 2026-07-28**, the last dashboard snapshot.  The
  DRC numerical values used as interpretable increments stop earlier (cases 21
  August and deaths 20 August), as documented below.

## Sources and evidence

Outbreak counts and dated reporting signals were taken only from frozen repository
files.

1. `data/processed/DRC_numerical_data_daily.csv` and
   `data/processed/DRC_numerical_data_daily_metadata.json` are the primary DRC
   time series and provenance record.  The metadata identifies the INRB/INSP
   processed cumulative-confirmed-case and -death sources (latest machine-readable
   values dated 20 August) and the 22 August fallback report, [INSP SitRep
   100](https://insp.cd/sitrep-n0100-mvebdb-22-08-2026/) (report date 2026-08-22).
   The two source endpoints recorded in the metadata are [confirmed
   cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv)
   and [confirmed
   deaths](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv).
2. `data/processed/uganda/numerical_data_uganda_cases.csv`,
   `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and
   `data/processed/uganda/numerical_data_uganda_metadata.json` provide the Uganda
   dashboard series.  Its recorded dashboard-as-of date is 2026-07-28 (snapshot
   cumulative 20 confirmed cases and two deaths); the case series is flat after
   21 June.  No more recent Uganda numerator is present in the frozen repository.
3. `data/context-summaries/context_summary.json` (records consolidated through
   22 August 2026) supplies the qualitative reporting signal.  It records that
   figures remain provisional during cross-level harmonisation, confirmed deaths
   can be understated when confirmation occurs late, and community deaths can be
   detected retrospectively.  It also records intermittent provincial reporting,
   incomplete contact follow-up, constrained field access, and on 21 August a
   field-access incident in Rwampara.  These are delay-tail evidence, not inputs
   for an incidence count.
4. `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`,
   `data/pharma-summaries/pharma_summary.json`, `data/web_research/acceptance_summary.json`, and
   `data/web_research/{effectiveness_summary,other_findings_summary,flexible_summary}.json`
   were reviewed for reporting context only.  The acceptance summary records
   qualitative, unquantified barriers to prompt reporting and contact follow-up,
   while the latter records a 15 August 2026
   [AP report](https://apnews.com/article/congo-ebola-contact-tracing-surveillance-workers-57c20999e2acfb4e8e3ea576078d063d)
   (repository-accessed 2026-08-18) describing surveillance/access constraints,
   and a [WHO Weekly Epidemiological Record issue 33](https://www.who.int/publications/journals/weekly-epidemiological-record/wer101-33)
   (repository-accessed 2026-08-25) on historical recognition delays.  No web
   case or death count was used.
5. `data/processed/README_bdbv2026_mobility_data.md` and the files under
   `data/raw/bdbv2026_mobility_data/` were reviewed.  They are historical/static
   movement or access covariates, not a report-date/occurrence-date line list;
   therefore no mobility value was used in the PMF.
6. For method framing, not parameter importation, the repository's
   `data/web_research/flexible_summary.json` records the aggregate-data nowcast
   at [Epiforecasts BVDOutbreakSize](https://epiforecasts.io/BVDOutbreakSize/stable/index)
   (source record dated 2026-07-28, accessed 2026-08-04) and the [ECDC modelling
   evidence synthesis](https://www.ecdc.europa.eu/sites/default/files/documents/modelling-evidence-bundibugyo-virus.pdf)
   (published 2026-06-17, accessed 2026-08-12).  They support explicit delay
   uncertainty for revised aggregate surveillance series; neither supplied a
   delay distribution, count, or multiplier here.

The read-only prior 18 August forecast and its reasoning file were consulted only
as a calibration comparator.  This run recalculates the current-week frame and
uses the newer 17--22 August reporting evidence; no prior forecast value was
copied.

## Right truncation and delay shape

### DRC

The source series is a report/reconciliation series, not a clean occurrence-date
series.  The directly observed cumulative changes were +245 cases / +100 deaths
between 27 and 30 July, then +579 / +304 over 2--9 August.  Within the latter
span, cumulative cases fell from 4,120 on 6 August to 3,636 on 7 August and rose
to 4,209 on 8 August; deaths similarly fell from 1,850 to 1,551 and rose to
1,916.  These changes demonstrate batch reconciliation and rule out interpreting
daily net changes as occurrence-week incidence.

For the current week, interpretable DRC case values rise from 5,105 on 17 August
to 5,458 on 21 August (+353 report-date additions).  Deaths rise from 2,420 on
17 August to 2,557 on 20 August (+137), with the 21 August death value blank.
The later entries are not valid evidence of a decline: the case field is `1` on
12--14 and 16 August, then 2,642 on 22 August, while associated values are
incompatible with the surrounding cumulative series.  They are metadata-labelled
fallback extraction output, and the 22 August row is retained only as evidence
that the newest report needs reconciliation.  Thus the 17--23 August cohort has
two end-of-week days without an interpretable national case value and three days
without an interpretable death value, on top of documented field and provincial
reporting gaps.

The central DRC distribution is consequently front-loaded at +1/+2 but retains a
material +3/+4 tail.  Death attribution is assigned lower on-time completeness
and a slower tail than cases because the qualitative source specifically identifies
late confirmation and retrospective community-death attribution.  Wide intervals
also reflect the possibility that a later release is a mixed reconciliation batch
rather than recoverable reports from one occurrence week.

### Uganda

The last frozen Uganda dashboard observation is 28 days before the forecast date;
it reports 20 cumulative confirmed cases, two deaths, zero active contacts, and a
flat case series after 21 June.  This supports a conditionally more front-loaded
delay profile than DRC, but the stale cut prevents any direct assessment of the
17--23 August report and even leaves the existence of a nonzero current cohort
unobserved.  The central on-time shares are therefore modestly lower than a
fully current, stable dashboard would justify, and the intervals are deliberately
broad.  Fractions are conditional on a true current-week cohort and do not imply
that Uganda necessarily had a nonzero cohort.

## Elicited reporting-delay PMF and mapping

Every PMF is `[on time, +1, +2, +3, +4, later than +4]`, as fractions of the true
occurrence-week cohort.  These are recoverable reporting-delay distributions,
not permanent-undercount distributions.

| Country / metric | Central PMF | Missing from current-week report |
|---|---:|---:|
| DRC cases | [0.230, 0.330, 0.200, 0.110, 0.070, 0.060] | 0.770 |
| DRC deaths | [0.140, 0.280, 0.240, 0.160, 0.100, 0.080] | 0.860 |
| Uganda cases | [0.580, 0.210, 0.095, 0.045, 0.025, 0.045] | 0.420 |
| Uganda deaths | [0.460, 0.210, 0.130, 0.075, 0.045, 0.080] | 0.540 |

The CSV maps these values as follows: `unreported_this_week = 1 - on_time`;
`late_report_fraction(+k)` is the incremental PMF entry at +k; and
`still_unreported_fraction(+k) = unreported_this_week - sum(late +1...+k)`.
For DRC cases, for example, `0.770 - 0.330 = 0.440` remains after +1 and
`0.770 - (0.330 + 0.200 + 0.110 + 0.070) = 0.060` remains after +4.  The
corresponding DRC death sequence is 0.580, 0.340, 0.180 and 0.080.  Marginal 50%
and 90% intervals are uncertainty summaries for each reported quantity; the
medians are the coherent accounting distribution.

## Implied counts for diagnostic context only

The current partial DRC report-date additions must not be assigned to the 17--23
August occurrence cohort.  Solely to translate scale, dividing the observed +353
case additions (17--21 August) by the 0.230 on-time share gives about 1,535
case-equivalents: approximately 507, 307, 169 and 107 would map to +1...+4, with
92 later than +4.  Dividing +137 observed death additions (17--20 August) by the
0.140 on-time share gives about 979 death-equivalents: approximately 274, 235,
157 and 98 at +1...+4, with 78 later than +4.  These are diagnostic scale
translations only, not forecasts of counts or future incidence.  Uganda has no
current numerator from which to make an analogous translation.

## Output and self-checks

`tmp/build_late_reporting_forecast.py` generated
`forecasts/future_underreporting/2026-08-25_full.csv`.  It checks the exact header,
36 rows (18 per country), all fraction bounds, ordered intervals, PMF sums, the
central accounting identity, non-increasing still-missing medians, and correct
Sunday week endings.  Its +4 residual is explicitly a reporting-delay remainder,
not a permanent-undercount estimate.
