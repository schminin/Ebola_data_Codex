# Recoverable late-report nowcast — 12 August 2026

## Scope and interpretation

This is a population-level reporting-delay/backfill nowcast for the most recent common reporting week, not a forecast of future incident cases or deaths. It estimates the fraction of the cohort for the week ending **2026-08-09** that was not in the report as of each country's latest repository data cut, then allocates that missing fraction to late reports arriving over the next four weekly horizons. The +4 `still_unreported_fraction` is the residual expected after the recoverable four-week window; it is a bridge to, and not an estimate of, permanent undercount.

* Forecast date: **2026-08-12**; frozen issue time: **2026-08-12T15:46:48Z**; frozen source commit: `59a55cc42b97df638d8a414001e7f8b1fd45199b`.
* Countries retained: **DRC** and **Uganda**, as specified for this task. Uganda's repository dashboard is post-declaration and stale; it is not treated as a single imported/recovered medevac-only event because its repository case series records local cases. No additional countries were included.
* Current reporting week: Monday **2026-08-03** through Sunday **2026-08-09**. Horizon weeks end 2026-08-16, 2026-08-23, 2026-08-30 and 2026-09-06.
* DRC anchor: **2026-08-10**, the latest row in `data/processed/DRC_numerical_data_daily.csv`.
* Uganda anchor: **2026-07-28**, the latest dashboard snapshot in `data/processed/uganda/numerical_data_uganda_{cases,numerical_values}.csv`. The dashboard metadata reports 20 cumulative confirmed cases and two cumulative deaths, but no newer weekly cohort is available. Uganda estimates are therefore conditional on a current cohort existing after the stale cut, with deliberately broad uncertainty.

## Source evidence

### Numerical surveillance inputs

The outbreak figures were taken only from the frozen repository.

1. DRC daily cumulative series: `data/processed/DRC_numerical_data_daily.csv`; metadata: `data/processed/DRC_numerical_data_daily_metadata.json`, checked 2026-08-12. The metadata identifies the INSP/INRB source series for confirmed cases and deaths, with raw source URLs [confirmed cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed deaths](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv); latest source date is 2026-08-10.
2. Uganda daily dashboard snapshot: `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_cases.csv`; metadata: `data/processed/uganda/numerical_data_uganda_metadata.json`, dashboard as of 2026-07-28. The repository metadata does not retain a source URL, so the local frozen files are the source of the Uganda figures. The case series has no cumulative-case increase after 2026-06-21, and the numerical snapshot remains at 20 confirmed cases and two deaths through 2026-07-28.

### Qualitative reporting-dynamics inputs

The newest repository summaries were used for signal, not for adding outbreak counts:

* `data/context-summaries/context_summary.json` and its screened report list, incorporating INSP reports through the 2026-08-07 report and Africa CDC's 2026-08-09 report (screened 2026-08-12). Relevant high-level findings are that totals remain provisional and subject to harmonisation/reclassification/retrospective allocation, operationalisation and reporting completeness are uneven, alert escalation and contact listing are incomplete, and access/community constraints persist. The INSP 2026-08-07 report page retained in the DRC metadata is [SITREP N°85](https://insp.cd/sitrep-n085-mvebdb-07-08-2026/).
* `data/web_research/other_findings_summary.json`, screened 2026-08-12, records a public report that a late-July weekly jump was attributed by Africa CDC to a backlog of cases and deaths not yet confirmed or recorded. Because this is a secondary single-outlet summary, it is used only as corroboration of the repository's revision signal, not as a numerical input.
* `data/web_research/flexible_summary.json`, screened 2026-08-12, records the [Epiforecasts BVDOutbreakSize nowcast](https://epiforecasts.io/BVDOutbreakSize/stable/index), accessed 2026-08-04, and the [ECDC modelling-evidence synthesis](https://www.ecdc.europa.eu/sites/default/files/documents/modelling-evidence-bundibugyo-virus.pdf), published 2026-06-17 and accessed 2026-08-12. These were used only as bounded method/context references; no external estimated counts or delay distribution was imported.
* The [WHO Disease Outbreak News update DON614](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON614), published 2026-08-01 and accessed in the repository research on 2026-08-04, is used only to contextualise Uganda's post-declaration monitoring window. It does not replace the repository dashboard for Uganda figures.

Mobility inputs in `data/raw/bdbv2026_mobility_data` and `data/processed/README_bdbv2026_mobility_data.md` were reviewed. They describe static movement/connectivity and do not carry report-date versus occurrence-date delay information, so they were not used numerically in the PMF.

## Truncation and delay-shape evidence

For DRC, the cumulative series moves from **3,802 cases / 1,707 deaths on 2026-08-02** to **4,381 cases / 2,011 deaths on 2026-08-09**, a report-date net change of **+579 cases / +304 deaths** for the completed week. The daily case changes include +72 (Aug 3), +99 (Aug 4), +80 (Aug 5), +67 (Aug 6), **−484 (Aug 7)**, +573 (Aug 8), and +172 (Aug 9). Death changes include +44 (Aug 3), +50 (Aug 4), +49 (Aug 5), missing on Aug 6, **−299 (Aug 7)**, +365 (Aug 8), and +95 (Aug 9). The negative revision followed by a large rebound, plus the large within-week movements relative to the weekly net total, is direct evidence of reconciliation/batch reporting and severe right truncation; the +68 cases / +50 deaths on Aug 10 are a small post-cohort continuation rather than a basis for changing the cohort boundary.

The newest qualitative summaries support a fast initial catch-up followed by a material tail: provisional harmonisation and retrospective allocation imply substantial +1/+2 movement; incomplete alert escalation, uneven health-zone reporting and access constraints imply +3/+4 persistence. Death attribution is given a slower tail than case confirmation because community deaths and burial-related ascertainment can be retrospectively reconciled after confirmation. These are reporting-delay judgments, not biological or clinical parameters.

Uganda's series is flat after the last recorded case increase and the dashboard is already 15 days old at the 2026-08-12 forecast date. That supports a shorter delay shape if a current report exists after the stale cut, but it cannot identify the size or even existence of a 2026-08-03–09 cohort. Uganda intervals are therefore wider, and the Uganda PMFs should be read as a conditional surveillance-delay distribution rather than an assertion that new cases occurred.

## Delay PMF and mapping

The elicited central reporting-delay PMF is expressed as `[on time, +1, +2, +3, +4, residual after +4]`, all as fractions of the true cohort:

| Country / metric | Central PMF | Unreported in current report |
|---|---:|---:|
| DRC cases | [0.360, 0.300, 0.170, 0.090, 0.045, 0.035] | 0.640 |
| DRC deaths | [0.260, 0.265, 0.215, 0.135, 0.075, 0.050] | 0.740 |
| Uganda cases | [0.670, 0.190, 0.075, 0.035, 0.015, 0.015] | 0.330 |
| Uganda deaths | [0.600, 0.180, 0.100, 0.055, 0.030, 0.035] | 0.400 |

For each country and metric:

* `unreported_this_week = 1 − on_time`.
* `late_report_fraction(+k) = PMF(+k)`.
* `still_unreported_fraction(+k) = unreported_this_week − Σ late_report_fraction(+1 … +k)`.

Examples: DRC cases have `0.640 − 0.300 = 0.340` still missing at +1 and `0.640 − (0.300 + 0.170 + 0.090 + 0.045) = 0.035` at +4. DRC deaths have 0.475, 0.260, 0.125 and 0.050 still missing at +1…+4. Each central PMF sums to one, including its residual. The CSV intervals are marginal uncertainty intervals, not components intended to sum; they are ordered `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90` and broaden substantially for the stale Uganda cut.

## Implied late counts for context only

Using the DRC report-date weekly net changes only as a diagnostic scale, the central on-time shares imply approximately **579 / 0.360 = 1,608 cases** and **304 / 0.260 = 1,169 deaths** in the cohort. This translates to roughly:

* DRC cases: **482, 273, 145, 72** late reports at +1…+4, with about **56** still outside the four-week window.
* DRC deaths: **310, 251, 158, 88** late reports at +1…+4, with about **58** still outside the four-week window.

These counts are illustrative translations, not a count forecast: the cumulative changes contain revisions and batch reporting from older cohorts, so the numerator cannot be cleanly assigned to the 2026-08-03–09 occurrence cohort. Uganda's stale dashboard does not provide a current-week report-date numerator, so no implied Uganda late count is identifiable. The requested output remains fractions only.

## Reproducibility, checks and uncertainties

The output was generated by `tmp/build_late_reporting_forecast.py`, which writes `forecasts/future_underreporting/2026-08-12_full.csv`. It asserts 36 rows (18 per country), valid fraction bounds, interval ordering, the central PMF accounting identity, and non-increasing central still-missing fractions. A final independent check additionally confirms the CSV header, 18 rows per country, horizon dates, and the rounded central identities.

The principal uncertainty is cohort allocation: daily cumulative totals mix current reports with revisions, reclassification and retrospective allocation. DRC's severe right truncation and geographic/access gaps make the +1/+2 catch-up and +3/+4 tail uncertain, especially for deaths. Uganda's stale post-declaration dashboard makes current-cohort existence and magnitude uncertain. The +4 residual is recoverable delay not yet captured inside four weeks; it must not be read as the separately estimated permanent undercount, which would require an additional ascertainment model and evidence outside this task.
