# Recoverable reporting-delay nowcast — 28 July 2026

## Scope and reporting frame

This is a nowcast of **recoverable reporting delay/backfill**, not an incidence forecast and not a permanent-undercount estimate.  It estimates the share of an occurrence-week cohort absent from that week's report, allocates recoverable arrivals over the next four reporting weeks, and leaves a residual after +4.  That residual includes reports expected after four weeks and potentially never-captured events; it is only a bridge to a separate permanent-ascertainment analysis.

* Forecast date and frozen issue time: **2026-07-28**, `2026-07-28T00:25:52Z`; frozen source commit `0fe099e30011f6ac1285ae08b2fdf51756523198`.
* The most recent Sunday-ending reporting cohort is **2026-07-26**.  Its horizon weeks end 2026-08-02, 2026-08-09, 2026-08-16, and 2026-08-23.
* Countries are DRC and Uganda, per the task's active-transmission scope.  A single imported/recovered medevac-only case would not qualify as ongoing transmission and is not added.
* Anchors differ by source: DRC is 2026-07-25 (six of seven cohort days observed) and Uganda is 2026-07-21 (two of seven cohort days observed).  They are recorded per row in the CSV rather than filled forward.

## Evidence and provenance

Outbreak figures below come only from the frozen repository.  The requested `data/{context,spread,npi,pharma}-summaries/` and `data/web_research/` directories are absent in this counts-only workspace.  I read the mounted 2026-07-27 reasoning file as a prior as required, but independently re-extracted the current frozen series and did not copy its parameter values.

| Country | Frozen data used | Latest value and reporting signal |
|---|---|---|
| DRC | `data/processed/DRC_numerical_data_daily.csv` and its metadata | 25 July cumulative: 3,200 confirmed cases and 1,405 confirmed deaths.  The metadata gives the official INSP [processed cases series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [INSP SitRep 72](https://insp.cd/sitrep-n072-mvb_25-07-2026/) (report date 2026-07-25; source provenance recorded in the frozen metadata). |
| Uganda | `data/processed/uganda/numerical_data_uganda_cases.csv`, `numerical_data_uganda_numerical_values.csv`, and metadata | Dashboard snapshot as-of 21 July: 20 cumulative cases, 2 deaths, zero active contacts and current admissions; its daily cases series has no confirmation after 21 June.  The frozen metadata has no external dashboard URL, so the repository path and 2026-07-21 dashboard date are the traceable source. |

In DRC, report-date cumulative differencing gives 777 case and 438 death reports from 20 through 25 July; the Sunday endpoint is absent.  On 22 July alone there were 369 case and 236 death reports, versus medians of 63 and 35 per observed day over 5–25 July: respectively 5.9 and 6.7 times the median.  This is evidence of batching/data consolidation and motivates a material but predominantly +1/+2 recoverable tail.  It is **not** evidence that all 22 July reports belong to the current occurrence week; this source lacks onset dates and retrospective vintages.

Uganda supplies the reverse signal: no current cohort reports and a stale extract (only Monday and Tuesday of the 20–26 July cohort), although zero active contacts/admissions lowers the evidence for high current incidence.  The probability fractions there are conditional on a true cohort event and do not forecast that events will occur.  Death PMFs retain a relatively longer tail than case PMFs because outcome confirmation/attribution can follow the case report.

## Method and parameterization

The framework follows a discrete reporting-delay nowcast: model a cohort's reports by delay, allow that distribution and the epidemic process to vary, and avoid treating the latest report as complete.  [McGough et al. (2020), *Nowcasting by Bayesian Smoothing*](https://pmc.ncbi.nlm.nih.gov/articles/PMC7162546/) (accessed 2026-07-28) describes this approach and the need for onset/report records to estimate a delay distribution.  [WHO's *Diagnostic testing for Ebola disease and Marburg virus disease: interim guidance*](https://www.who.int/publications/i/item/B09834) (published 2026-07-13; accessed 2026-07-28) covers the pathway from specimen collection through analysis and reporting, supporting an explicit confirmation/reporting lag.  No numerical delay distribution was taken from either external source.

Because the frozen sources have neither onset-to-report pairs nor successive report vintages, a fitted Bayesian delay triangle/NobBS model is not identifiable.  I used an evidence-elicited Bayesian-scenario analogue: five ordered PMF profiles (90% low, 50% low, median, 50% high, 90% high) over late +1, +2, +3, +4, and the residual after +4.  `tmp/build_late_reporting_forecast.py` writes the CSV from those profiles and asserts range, quantile order, row count, median accounting, and monotone cumulative missingness.

Median PMF mass, all as fractions of the true current-week cohort:

| Country / metric | Missing in week 0 | Late +1 | Late +2 | Late +3 | Late +4 | Still missing after +4 |
|---|---:|---:|---:|---:|---:|---:|
| DRC cases | 0.420 | 0.170 | 0.100 | 0.055 | 0.025 | 0.070 |
| DRC deaths | 0.490 | 0.180 | 0.115 | 0.070 | 0.040 | 0.085 |
| Uganda cases | 0.520 | 0.200 | 0.130 | 0.075 | 0.040 | 0.075 |
| Uganda deaths | 0.580 | 0.200 | 0.150 | 0.100 | 0.055 | 0.075 |

For each profile, `unreported_this_week = late(+1)+late(+2)+late(+3)+late(+4)+still(+4)`, and `still(+k) = unreported_this_week - sum(late(+1..+k))`.  For example, DRC cases have `0.420 - (0.170 + 0.100 + 0.055 + 0.025) = 0.070` remaining at +4.  Each output interval is formed from the corresponding ordered scenario component, so `lo90 <= lo50 <= median <= hi50 <= hi90`.

## Count arithmetic for context only

DRC's 20–25 July report-date totals cannot identify an occurrence-week cohort, but if they were used only as an illustrative on-time component, the median arithmetic is: 777 case reports / 0.580 = about 1,340 cohort cases, yielding about 228, 134, 74 and 33 recoverable late reports at +1…+4 and 94 still missing after +4.  For deaths, 438 / 0.510 = about 859, yielding 155, 99, 60 and 34 later reports and 73 at +4.  These are not forecasts of counts and must not be read as reassignment of the 22 July batch.

Uganda has zero reports through its anchor, so a report-total-based completion calculation is uninformative.  Conditional on ten true cohort cases, its median PMF would yield 2.0, 1.3, 0.75 and 0.40 late reports (0.75 after +4); for ten deaths, 2.0, 1.5, 1.0 and 0.55 (0.75 after +4).  Those are scale illustrations only, not predicted Uganda counts.

## Main uncertainties

The dominant uncertainty is structural: a single report-date cumulative series cannot tell a batch of confirmations from a batch of incident/onset events, and it cannot estimate whether a delay tail changes over time.  DRC's sharp 22 July jump supports a short catch-up component but could partly be genuine incidence; Uganda's stale and nearly inactive snapshot permits neither a low nor a high delay tail to be ruled out.  The +4 `still_unreported_fraction` is deliberately not called permanent undercount: it combines recoverable reports arriving after +4 with never-captured events, which require a separate ascertainment model.
