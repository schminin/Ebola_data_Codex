# Reporting-delay / late-report nowcast — 27 July 2026

## Scope and frame

- **Forecast date / frozen issue time:** 2026-07-27; 2026-07-27T21:22:44Z.
- **Current reporting week:** week ending **2026-07-26**. This is the last Sunday-ended reporting cohort at the issue date. The DRC source reaches Saturday 25 July, so the last day is right-truncated; Uganda's last dashboard observation is Tuesday 21 July, leaving five days of that weekly cohort unobserved.
- **Countries:** DRC and Uganda. DRC has active transmission through 25 July. Uganda is silent rather than ended: its last confirmed case was 21 June and it was in the 42-day countdown, but it remains in scope as the currently affected cross-border country. France and Germany are excluded: the available summaries describe a single imported/recovered case and a medevac, respectively, rather than an ongoing in-country transmission cohort.
- **Anchors:** DRC 2026-07-25; Uganda 2026-07-21. Each horizon is one Sunday-ended week after 26 July: 2, 9, 16, and 23 August.

This is a nowcast of **recoverable reporting delay** conditional on a true case/death occurring in the current-week cohort. It is not an incidence forecast. still_unreported_fraction at +4 is the residual that has not arrived after four weeks; it is only the bridge to a separate permanent-undercount assessment, not an estimate that all of that residual is never captured.

## Evidence read

1. data/processed/DRC_numerical_data_daily.csv and data/processed/DRC_numerical_data_daily_metadata.json. The metadata identifies the final 25 July values (3,200 confirmed cases; 1,405 confirmed deaths) as INSP-derived. The daily series is report-date cumulative data, not an onset-date series.
2. data/processed/uganda/numerical_data_uganda_cases.csv, data/processed/uganda/numerical_data_uganda_numerical_values.csv, and data/processed/uganda/numerical_data_uganda_metadata.json. The dashboard is as of 21 July (updated six days before the run), with 20 cases, 2 deaths, zero active contacts/admissions, and no new reported case since 21 June.
3. data/context-summaries/context_summary.json. WHO's 19 July summary says the latest epidemiological week was incomplete because of reporting delays; it also documents provisional/revised data, delayed results, weak data integration and logistics, below-target follow-up (25 July: Ituri 75.6%, North Kivu 83.7%, Haut-Uélé 64.8%, Tshopo 90.9%), and 65.4% of deaths during 13–19 July occurring outside designated treatment centres.
4. data/npi-summaries/npi_summary.json. DRC had 16 diagnostic laboratories and testing units in Ituri/North Kivu by 19 July, while retrospective review of cases and community deaths continued. Uganda used digital tracing, completed 21-day follow-up for contacts, and enhanced non-trauma-death swabbing/reporting.
5. data/spread-summaries/spread_summary.json and data/web_research/effectiveness_summary.json. These establish DRC's active spread and Uganda's silent-but-not-ended status; the latter reports that Uganda discharged its last patient on 16 July after a rapid, pre-established response. No eligible earlier offline reasoning note was present in reasoning/.

## Hand calculations from the numerical series

### DRC: latest reported-week signal

From the 19 July to 25 July report-date totals:

| Date | Confirmed cases | Change from prior report | Confirmed deaths | Change from prior report |
|---|---:|---:|---:|---:|
| 19 Jul | 2,423 | — | 967 | — |
| 20 Jul | 2,473 | 50 | 999 | 32 |
| 21 Jul | 2,536 | 63 | 1,033 | 34 |
| 22 Jul | 2,905 | 369 | 1,269 | 236 |
| 23 Jul | 2,973 | 68 | 1,309 | 40 |
| 24 Jul | 3,075 | 102 | 1,354 | 45 |
| 25 Jul | 3,200 | 125 | 1,405 | 51 |

Therefore the partial 20–25 July report-date increase is:

- Cases: **3,200 − 2,423 = 777**.
- Deaths: **1,405 − 967 = 438**.

The 22 July increment alone is **369 / 777 = 0.475** of the partial-week case increase and **236 / 438 = 0.539** of the death increase. This is a large report-date dump/revision signal, not proof that the 369 or 236 occurred on 22 July. For scale, the preceding complete-looking 13–19 July increase was **2,423 − 1,963 = 460** cases and **967 − 719 = 248** deaths; 6–12 July was **1,963 − 1,624 = 339** cases and **719 − 521 = 198** deaths.

The source has no onset-date line list and no retained historical vintages for the same occurrence week. Consequently, it cannot identify an empirical occurrence-week delay distribution. I use the observed dump magnitude and the documented right truncation to set total missingness, then use the documented laboratory expansion (which supports relatively rapid early catch-up) and persistent access/data problems (which support a 3–4-week tail). Death attribution is given the longer tail because deaths are commonly outside treatment centres and retrospective death reviews continue.

### Uganda: current-cohort signal

The Uganda cases file has zero new reported cases on every listed day from 22 June through 21 July; the numerical snapshot has 20 cases, 2 deaths, zero active contacts and zero admissions on 17, 20 and 21 July. Thus the observed current-week counts are zero rather than a denominator from which a delay fraction can be measured. The values below are conditional occurrence-cohort completeness estimates: lower median delay than DRC because of completed contact follow-up and established facilities, but deliberately wide because the dashboard is five days short of the week and continued cross-border exposure means a missed import cannot be ruled out. The mortality fraction is higher and more persistent than the case fraction because post-mortem attribution can lag, notwithstanding enhanced death surveillance.

## Chosen reporting-delay PMFs and translation

All entries are fractions of the **true current-week cohort**. The four late_report_fraction values are incremental arrivals, while still_unreported_fraction is their complement within unreported_this_week.

| Country | Metric | Missing in week 0 | +1 | +2 | +3 | +4 | Residual after +4 |
|---|---|---:|---:|---:|---:|---:|---:|
| DRC | cases | 0.620 | 0.250 | 0.160 | 0.090 | 0.050 | 0.070 |
| DRC | deaths | 0.720 | 0.210 | 0.170 | 0.120 | 0.080 | 0.140 |
| Uganda | cases | 0.260 | 0.130 | 0.060 | 0.030 | 0.010 | 0.030 |
| Uganda | deaths | 0.350 | 0.140 | 0.090 | 0.050 | 0.030 | 0.040 |

Hand coherence checks (all medians):

- DRC cases: 0.250 + 0.160 + 0.090 + 0.050 + 0.070 = **0.620**; still missing = 0.370, 0.210, 0.120, 0.070.
- DRC deaths: 0.210 + 0.170 + 0.120 + 0.080 + 0.140 = **0.720**; still missing = 0.510, 0.340, 0.220, 0.140.
- Uganda cases: 0.130 + 0.060 + 0.030 + 0.010 + 0.030 = **0.260**; still missing = 0.130, 0.070, 0.040, 0.030.
- Uganda deaths: 0.140 + 0.090 + 0.050 + 0.030 + 0.040 = **0.350**; still missing = 0.210, 0.120, 0.070, 0.040.

For rough context only, if the DRC partial-week report-date increments were used as the on-time numerator (an intentionally strong assumption), the median implied cohort sizes would be **777 / (1 − 0.620) = 2,045** cases and **438 / (1 − 0.720) = 1,564** deaths. Multiplying those by the chosen PMFs gives about 511, 327, 184 and 102 late case reports in weeks +1…+4 (143 still missing after +4), and 328, 266, 188 and 125 late death reports (219 still missing). These are explanatory scales only: they are not forecasts of future counts because the observed increments include a large report-date dump and may contain older occurrence cohorts. Uganda's zero observed current-week counts make analogous implied counts undefined, so none are invented.

## Uncertainty and validation

Uncertainty is widest for DRC because the large 22 July dump cannot be allocated to onset weeks, laboratory/data constraints remain, geographic spread is expanding, and workforce disruption/security can prolong the tail. The first one to two weeks nevertheless receive most recoverable case backfill because diagnostic capacity has expanded; death attribution is slower. Uganda's uncertainty reflects a stale weekly endpoint and possible reintroduction, despite the strong response indicators.

The CSV has 36 rows: 18 per country (nine for each metric). Every reported fraction lies strictly between 0 and 1, interval endpoints are ordered lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90, the median residuals are non-increasing, and each median identity is shown above. No permanent-undercount estimate is merged into these recoverable-delay PMFs.
