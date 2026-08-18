# Recoverable late-report nowcast — 18 August 2026

## Scope

This is a population-level, reporting-delay nowcast for the occurrence cohort in the most recent reporting week, **Monday 10 August through Sunday 16 August 2026**.  It estimates the fraction of that cohort absent from that week's report, and the fraction expected to be added as late reports in each of the following four reporting weeks.  It is neither a forecast of future incidence nor an estimate of total ascertainment.  In particular, the `still_unreported_fraction` at +4 is the share not yet captured inside this four-week recoverable-delay window; it is a bridge to, but not an estimate of, permanent undercount.

* Forecast date and frozen issue time: **2026-08-18**, `2026-08-18T00:22:18Z`; frozen source commit: `f452e5bd3886c550a345dbefcae53b4c5e62c6cc`.
* Countries: **DRC** and **Uganda**, as required by the run contract.  Uganda is retained despite the stale/post-declaration dashboard and a summary record of an end-of-outbreak declaration: its frozen dashboard records five local cases as well as 15 imported cases, so it is not treated as a single imported/recovered medevac-only event.  The Uganda nowcast is explicitly conditional on a current cohort existing after its data cut.
* Current-week ending: **2026-08-16**.  The horizon week endings are 2026-08-23, 2026-08-30, 2026-09-06 and 2026-09-13.
* Anchors: **DRC 2026-08-15** (latest dated INSP fallback report in the repository, but with invalid numerical extraction after 11 August); **Uganda 2026-07-28** (latest dashboard snapshot).  The later DRC fallback report date is used as the as-of/data-quality anchor, while the last internally consistent cumulative numbers are used only through 11 August.

## Sources and evidence

All outbreak counts and reporting dates below come from the frozen repository, not from the web.

1. `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`.  The metadata identifies the source series as INSP/INRB and retains the source URLs for [confirmed cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed deaths](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), latest internally consistent source values dated 2026-08-11.  It also records the 15 August INSP report, [SitRep 93](https://insp.cd/sitrep-n093-mvebdb-15-08-2026/), dated 2026-08-15.
2. `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`: dashboard as of 2026-07-28, 20 cumulative confirmed cases and two deaths.  The case series is flat after its final increase on 2026-06-21.  No newer Uganda numerator is available in the frozen repository.
3. `data/{context,spread,npi,pharma}-summaries/` and `data/web_research/{effectiveness_summary,other_findings_summary}.json`, read in the 18 August frozen workspace.  The standing INSP/WHO evidence says figures are provisional and revised after cross-level harmonisation and investigation; the context summary also records that confirmed-death figures can be underestimated when confirmation is late and that community deaths can be found retrospectively.  A 30 July 2026 [Al Jazeera report](https://www.aljazeera.com/news/2026/7/30/congos-ebola-death-toll-passes-1500-as-it-struggles-to-halt-spread) attributes a large weekly increase to an Africa CDC-described backlog of cases and deaths not yet confirmed or recorded.  The newest relevant frozen context is an [AP report of 15 August 2026](https://apnews.com/article/congo-ebola-contact-tracing-surveillance-workers-57c20999e2acfb4e8e3ea576078d063d): 60–70% of new Nizi cases were detected outside monitored contacts, with staff, access, road and insecurity constraints; it is used qualitatively as evidence of a multi-week tail, not for a count.
4. `data/processed/README_bdbv2026_mobility_data.md` and `data/raw/bdbv2026_mobility_data/` were reviewed.  They are static/historical movement and access covariates, not report-date/occurrence-date line lists, so no mobility value was entered into the delay PMF.
5. For bounded method context only, `data/web_research/flexible_summary.json` records the live [Epiforecasts BVDOutbreakSize nowcast](https://epiforecasts.io/BVDOutbreakSize/stable/index) (repository record accessed 2026-08-04; project source dated 2026-07-28) and the [ECDC modelling-evidence synthesis](https://www.ecdc.europa.eu/sites/default/files/documents/modelling-evidence-bundibugyo-virus.pdf) (published 2026-06-17; accessed 2026-08-12).  These support treating aggregate surveillance time series as revised/noisy and using explicit uncertainty; no external case count, ascertainment multiplier, or delay distribution was imported.

## Right truncation and delay shape

The DRC series gives direct reporting-instability evidence.  Its cumulative value rose from 3,802 cases / 1,707 deaths on 2 August to 4,381 / 2,011 on 9 August: a report-date net change of **+579 cases and +304 deaths** over the prior completed week.  Within that interval, the series dropped on 7 August from 4,120 to 3,636 cases and from 1,850 to 1,551 deaths, then rebounded on 8 August to 4,209 and 1,916.  This is inconsistent with a pure occurrence-date series and indicates active reconciliation/batch reporting.

For the current cohort, internally consistent values show only +68 cases / +50 deaths on 10 August and +117 / +67 on 11 August (a partial +185 / +117 through the first two days).  The 12–15 August fallback entries instead contain cumulative confirmed cases of `1` alongside incompatible death/recovery fields (for example the 15 August row has cases `1`, deaths `4194`); the metadata labels these as fallback extraction.  They are therefore not interpreted as true negative revisions or as a current-week numerator.  With no valid 16 August value and four invalid fallback days, current-week right truncation is more severe than at the prior run.

Accordingly DRC has a large +1/+2 catch-up, then a material +3/+4 tail.  Deaths have lower on-time completeness and a slower tail than cases because the repository's qualitative evidence specifically flags late confirmation and retrospective community-death attribution.  The late-July backlog report, current invalid fallback extraction, and the 15 August surveillance/access signal support broad intervals rather than treating daily cumulative differences as occurrence counts.

Uganda's last dashboard observation is 21 days before the forecast date and gives no August report-date data.  Its historically flat post-21-June series supports a more front-loaded conditional delay PMF than DRC, but the stale cut makes both the existence and size of the assessed cohort unknown.  Its interval widths therefore span both a well-reported small cohort and a delayed/undocumented current report.

## Elicited reporting-delay PMFs and arithmetic

The central PMF is `[on time, +1, +2, +3, +4, residual after +4]`, with every element expressed as a fraction of the true occurrence-week cohort.

| Country / metric | Central PMF | Unreported in current-week report |
|---|---:|---:|
| DRC cases | [0.250, 0.330, 0.200, 0.110, 0.055, 0.055] | 0.750 |
| DRC deaths | [0.170, 0.290, 0.240, 0.160, 0.080, 0.060] | 0.830 |
| Uganda cases | [0.620, 0.205, 0.085, 0.040, 0.020, 0.030] | 0.380 |
| Uganda deaths | [0.520, 0.200, 0.115, 0.065, 0.035, 0.065] | 0.480 |

For every country and metric, `unreported_this_week = 1 - on_time`; `late_report_fraction(+k)` is the incremental PMF component; and `still_unreported_fraction(+k) = unreported_this_week - sum(late_report_fraction(+1...+k))`.  For example, DRC cases have `0.750 - 0.330 = 0.420` still missing by +1 and `0.750 - (0.330 + 0.200 + 0.110 + 0.055) = 0.055` by +4.  DRC deaths analogously have 0.540, 0.300, 0.140 and 0.060 still missing at +1 through +4.  The CSV's 50% and 90% intervals are marginal summaries of delay uncertainty; only the medians are intended to meet the additive accounting identity.

## Implied counts for diagnostic context only

The partial DRC current-week report-date additions (+185 cases and +117 deaths through 11 August) cannot be assigned to the 10–16 August occurrence cohort because the series mixes backfill, reclassification and later-invalid rows.  Purely as a scale translation, dividing those partial additions by the central on-time shares gives about 740 cases and 688 deaths.  Applying the PMF would correspond to roughly **244, 148, 81 and 41** late case reports at +1...+4 (41 after +4), and **200, 165, 110 and 55** late death reports (41 after +4).  These are not forecasts of case/death counts and are not used in the CSV; Uganda has no current-week numerator for an analogous translation.

## Output and checks

`tmp/build_late_reporting_forecast.py` generated `forecasts/future_underreporting/2026-08-18_full.csv`.  It asserts the required header, 36 rows (18 per country), fraction bounds, ordered intervals, central accounting identity, non-increasing still-missing medians, PMF sums, and the correct week-ending horizon dates.  The central +4 residual is specifically a reporting-delay residue and should not be read as the separately estimated permanent undercount.
