# Recoverable late-report nowcast — 1 September 2026

## Scope and frame

This is a population-level reporting-delay nowcast for the occurrence cohort in
the most recent reporting week, **Monday 24 August to Sunday 30 August 2026**.
It estimates the share of that cohort absent from its own week-ending report,
then apportions recoverable late reporting across the next four weekly steps. It
is neither an incidence forecast nor an estimate of total ascertainment.

* Forecast date / frozen issue time: **2026-09-01** /
  **2026-09-01T00:41:05Z**; frozen source commit:
  `fea3e23421d22c399e9c3d8f8cdb382975fb66c0`.
* Countries: **DRC** and **Uganda**, as defined by the task. Uganda is retained:
  the frozen dashboard records five local cases as well as imported cases, so it
  is not a single imported/recovered medevac-only inclusion. Its estimates are
  conditional on a true current-week cohort; they do not assert one existed.
* Current-week ending: **2026-08-30**. Horizons +1 to +4 end on 2026-09-06,
  2026-09-13, 2026-09-20 and 2026-09-27. The DRC reporting/data-quality anchor
  is **2026-08-30**; the last interpretable DRC cumulative values are dated
  2026-08-28. Uganda's dashboard anchor is **2026-07-28**.

`still_unreported_fraction(+4)` is the reporting-delay remainder after four
weeks. It can include reports that arrive still later and is only a bridge to,
not an estimate of, permanent undercount.

## Evidence used

Outbreak figures come only from the frozen repository; no web case or death
count was used.

1. `data/processed/DRC_numerical_data_daily.csv` and
   `data/processed/DRC_numerical_data_daily_metadata.json` are the primary DRC
   series and provenance. The metadata records INRB/INSP machine-readable
   cumulative-confirmed sources, including the [case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv)
   and [death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv),
   each with latest valid machine-readable value dated 2026-08-28. It also
   records [INSP SitRep 108](https://insp.cd/sitrep-n108-mvebdb-30-08-2026/),
   dated 2026-08-30, as a fallback extraction.
2. `data/processed/uganda/numerical_data_uganda_cases.csv`,
   `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and
   `data/processed/uganda/numerical_data_uganda_metadata.json` are the frozen
   Uganda dashboard snapshot. They end on 2026-07-28 with 20 cumulative cases,
   two deaths, zero active contacts under follow-up, and a flat case series after
   2026-06-21. The metadata marks the snapshot as updated 35 days earlier; no
   newer Uganda numerator is available in this repository.
3. I reviewed `data/{context,spread,npi,pharma}-summaries/`,
   `data/web_research/{acceptance,effectiveness,other_findings,flexible}_summary.json`,
   and their recent screened-source registers. Relevant late-August signals are
   constrained access and interrupted local operations in Ituri, Haut-Uele,
   North Kivu and Bas-Uele; point-of-entry/control reporting completeness of
   45% on 29 August and 55% on 30 August in Bas-Uele; and an intercepted
   potential community death left unascertained on 26 August. These support a
   long and uncertain reporting tail, especially for deaths; they do not supply
   case counts or a numerical delay distribution. The summaries also indicate
   response activity continued, so a large late batch could mix catch-up with
   newly surfaced older events.
4. `data/processed/README_bdbv2026_mobility_data.md` and the mobility files
   under `data/raw/bdbv2026_mobility_data/` were reviewed. They are static or
   historical movement/access covariates, rather than report-date-to-occurrence-
   date linked surveillance records, so no mobility value was converted into a
   reporting-delay parameter.
5. For method framing only, `data/web_research/flexible_summary.json` records
   the [Epiforecasts BVDOutbreakSize](https://epiforecasts.io/BVDOutbreakSize/stable/)
   aggregate-data Bayesian nowcast (source record dated 2026-07-28, accessed
   2026-08-04) and the [ECDC modelling evidence synthesis](https://www.ecdc.europa.eu/sites/default/files/documents/modelling-evidence-bundibugyo-virus.pdf)
   (published 2026-06-17, accessed 2026-08-12). They motivate an explicit
   uncertainty treatment for revised aggregate surveillance series; neither
   provided a delay PMF, multiplier, or current outbreak count used here.

The read-only 2026-08-25 full reasoning file and prior forecast were consulted
only as a calibration comparator. No earlier forecast value was copied; the
week frame, right truncation and PMFs below are newly elicited.

## Right truncation and reporting-delay shape

### DRC

The DRC series is a report/reconciliation series, not a stable occurrence-date
line list. Its cumulative case/death values show earlier non-monotonic
reconciliations (for example, cases 4,120 on 6 August, 3,636 on 7 August, and
4,209 on 8 August). In the present week, the interpretable case and death
totals rise from 5,514 and 2,642 on 22 August to 5,945 and 2,862 on 28 August:
**+431 cases and +220 deaths** over that six-day bridge. The 29 August fallback
has 2,911 cases and 61 deaths, and the 30 August fallback has 39 cases and 44
deaths, which are incompatible with the preceding cumulative levels. They are
therefore evidence that the final two days require reconciliation, not evidence
of an incidence decline or a usable on-time total.

Thus the current cohort has no interpretable national counts at its final two
days, on top of the access, contact-follow-up and local reporting-completeness
constraints above. I lower central on-time reporting to 0.180 for cases and
0.110 for deaths. Deaths have both lower on-time completeness and a slower tail:
the late-August surveillance notes explicitly include unascertained potential
community deaths, and death attribution can be revised after the occurrence
week. Intervals allow for later releases being mixed reconciliation batches that
cannot be cleanly assigned to one occurrence week.

### Uganda

The source has no observation at all for the 24--30 August report week: the most
recent snapshot is 33 days before the week ending (and 35 days before forecast
issue). The earlier flat series and zero active contacts support a more capable,
normally faster reporting profile than DRC, but cannot establish current-week
completeness. Conditional on a true current-week case or death, the central
on-time shares are consequently reduced to 0.320 and 0.230, with wide intervals
and a sizeable +3/+4 remainder. This expresses stale-report uncertainty, not a
claim that Uganda had new transmission.

## Elicited delay PMFs and arithmetic

Each central PMF is `[on time, +1, +2, +3, +4, later than +4]`, as a fraction
of the true occurrence-week cohort. The final component is the residual after
the four-week late-report window, not a permanent-undercount probability.

| Country / metric | Central PMF | Unreported in week 0 |
|---|---:|---:|
| DRC cases | [0.180, 0.320, 0.210, 0.130, 0.080, 0.080] | 0.820 |
| DRC deaths | [0.110, 0.260, 0.240, 0.170, 0.110, 0.110] | 0.890 |
| Uganda cases | [0.320, 0.250, 0.160, 0.100, 0.060, 0.110] | 0.680 |
| Uganda deaths | [0.230, 0.220, 0.180, 0.130, 0.080, 0.160] | 0.770 |

For each country/metric, `unreported_this_week = 1 - on_time`;
`late_report_fraction(+k)` is the incremental PMF mass; and
`still_unreported_fraction(+k) = unreported_this_week - sum(late +1...+k)`.
For example, DRC cases have `0.820 - 0.320 = 0.500` still missing after +1 and
`0.820 - (0.320 + 0.210 + 0.130 + 0.080) = 0.080` after +4. DRC deaths similarly
give 0.630, 0.390, 0.220 and 0.110 remaining after +1 through +4. The reported
50% and 90% bounds are marginal uncertainty summaries; their medians, rather
than each bound column, are the coherent accounting PMFs.

## Diagnostic count translation only

The observed DRC +431 case and +220 death changes are report-date additions,
not occurrence-week numerators, so they must not be treated as a forecast of
the 24--30 August cohort. Solely to show scale, division by the central on-time
shares gives about 2,394 case-equivalents and 2,000 death-equivalents. Applying
the central late masses gives respectively about 766, 503, 311 and 192 late
case-equivalents at +1...+4 (192 still after +4), and about 520, 480, 340 and
220 late death-equivalents (220 still after +4). These are arithmetic
translations of an imperfect report-date bridge, not predicted future counts.
There is no Uganda current-week numerator from which to make this translation.

## Output and checks

`tmp/build_late_reporting_forecast.py` generated
`forecasts/future_underreporting/2026-09-01_full.csv`. It verifies the exact
header, 36 rows (18 per country), valid and ordered fraction intervals, the
median accounting identity, non-increasing median still-missing trajectories,
and Sunday horizon week endings. The CSV's +4 residual remains explicitly
separate from any permanent-undercount estimate.
