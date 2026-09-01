# Reporting-delay / backfill nowcast — 1 September 2026

## Scope and frame

- **Forecast date:** 2026-09-01, supplied by the pipeline run context.
- **Issue time / frozen source commit:** 2026-09-01T16:01:42Z / `db1d6c81512cfb49f3f95bc5558c64430c33bd41`.
- **Current reporting-week cohort:** Monday 24–Sunday **30 August 2026**. The late-report horizons end on 6, 13, 20, and 27 September 2026.
- **Anchors:** DRC 2026-08-30 (the newest national numerical date); Uganda 2026-07-28 (the final dashboard snapshot available in the repository).
- **Countries:** DRC and Uganda. Uganda is retained because its snapshot records five local cases, not solely imported or medevac cases. No other country in the frozen data qualifies as having ongoing reported transmission.

This is a cohort-completion nowcast: it estimates the fraction of the 24–30 August occurrence-week cohort missing from the report available at week close and its recoverable subsequent reporting. It is not an incidence forecast or a forecast of all reports filed in the next four weeks. The residual at +4 is the portion still missing after this reporting-delay window; it is only a bridge to a separate permanent-undercount assessment and is not itself a permanent-undercount estimate.

## Evidence read

1. `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`: the cumulative national series reaches 6,100 cases and 2,950 deaths on 30 August. The latest week is present daily. The metadata identifies the national INSP daily series and confirms 30 August as the latest date.
2. `data/context-summaries/context_summary.json`: the national surveillance-quality summary records contact-follow-up results of 80.9%, 84.6%, 82.3%, 87.3%, 84.4%, 82.4%, and 86.3% from 24–30 August; it also records missing Ituri submissions and low performance in several provinces. It reports that timely results, laboratory reporting, and data integration remained incomplete despite expanded capacity. Its historical summaries document reconciliation/reclassification and that a sharp early national increase contained cleared laboratory backlog.
3. `data/spread-summaries/spread_summary.json`: confirms continuing DRC transmission through 30 August and explicitly attributes much of the sharp 24–30 May increase to clearance of a laboratory-result backlog. It also records prior data harmonisation/reallocation. This establishes that report-date increments are not safely interpretable as occurrence-date counts.
4. `data/npi-summaries/npi_summary.json`: read as qualitative response context; it supplies no linked occurrence/report dates or report vintages, so it cannot identify a completion curve. `data/pharma-summaries/pharma_summary.json` and its screened-report index were read only to check recency and were not used: they contain no needed population-level reporting-delay evidence.
5. `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`: the last snapshot is 28 July, with 20 cumulative cases, two deaths, five local cases, no active contacts, and a flat case series after 21 June. Thus it provides no August backfill observation.
6. The mounted 1 September companion reasoning note and its prior forecast CSV were read as calibration priors only. The present estimate uses the current numerical endpoint and does not copy their values.

There are no linked occurrence-to-report dates or frozen report vintages for either country. A direct empirical delay PMF is therefore not identifiable; the uncertainty intervals reflect that limitation.

## Hand arithmetic: current-week signal

### DRC

The latest reporting-week increment is:

- Cases: 6,100 (30 Aug) − 5,584 (23 Aug) = **516** reported cases.
- Deaths: 2,950 − 2,680 = **270** reported deaths.

For the matching prior Sunday-to-Sunday interval:

- Cases: 5,584 (23 Aug) − 5,021 (16 Aug) = **563**.
- Deaths: 2,680 − 2,378 = **302**.

Thus the latest weekly reporting increment is 516/563 = **0.916** of the prior case increment and 270/302 = **0.894** of the prior death increment. Unlike a missing final weekly point, these figures do not show an end-of-file truncation artifact. They cannot measure on-time occurrence-week completeness because the historical backlog/revision evidence means a weekly report-date increment combines current and older cohorts. The persistent late-August surveillance gaps support material missingness nevertheless, especially for deaths, but the complete numeric endpoint supports lower median missingness than a model that treats the final days as absent.

The historical backlog scale is visible in the same source record cited in `spread_summary.json`: the national cumulative total rose from 125 on 27 May to 282 on 30 May, a three-day change of **282 − 125 = 157 cases**, described there as substantially involving clearance of laboratory backlog. This is delay-shape evidence, not an attribution of those 157 reports to a single occurrence date.

### Uganda

Uganda's final four snapshots (17, 20, 21, and 28 July) all show 20 cumulative cases and two deaths; the daily case series remains at zero new cases from 21 June through 28 July. The anchor is 33 days before the 30 August week end: 30 August − 28 July = **33 days**. The observed flat series supports a smaller conditional delay allocation than DRC, but does not establish contemporary reporting completeness. Its intervals are consequently much wider relative to its medians.

## Chosen median delay PMFs and mapping

All quantities are fractions of the true 24–30 August occurrence-week cohort. `Late` is the incremental fraction first reported in each later reporting week; `still` is the cumulative fraction not yet reported at the end of the listed horizon.

| Country / metric | Missing at week close | +1 late | +2 late | +3 late | +4 late | Still +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.480 | 0.210 | 0.115 | 0.060 | 0.030 | 0.065 |
| DRC deaths | 0.570 | 0.210 | 0.145 | 0.090 | 0.055 | 0.070 |
| Uganda cases | 0.200 | 0.090 | 0.050 | 0.025 | 0.012 | 0.023 |
| Uganda deaths | 0.250 | 0.105 | 0.070 | 0.035 | 0.015 | 0.025 |

Median coherence arithmetic:

- DRC cases: 0.210 + 0.115 + 0.060 + 0.030 + 0.065 = **0.480**; still = 0.270, 0.155, 0.095, 0.065.
- DRC deaths: 0.210 + 0.145 + 0.090 + 0.055 + 0.070 = **0.570**; still = 0.360, 0.215, 0.125, 0.070.
- Uganda cases: 0.090 + 0.050 + 0.025 + 0.012 + 0.023 = **0.200**; still = 0.110, 0.060, 0.035, 0.023.
- Uganda deaths: 0.105 + 0.070 + 0.035 + 0.015 + 0.025 = **0.250**; still = 0.145, 0.075, 0.040, 0.025.

The DRC allocation is front-loaded at +1/+2 because historical backlog clearing and reported capacity expansion make near-term catch-up plausible. Its +3/+4 mass stays appreciable because current surveillance submission and integration gaps persist. Death allocation is slower and larger than case allocation because retrospective death attribution can lag confirmation, consistent with the historical revisions in the supplied high-level summaries. Uganda's split is deliberately weakly informative: its dated flat dashboard supports a small, front-loaded recoverable component but cannot rule out delayed current reporting.

## Implied DRC scale only

These are contextual arithmetic, not forecasts of future counts. If the report-date increment is used only as an on-time proxy, the median cohort denominators are 516/(1 − 0.480) = **992.3 cases** and 270/(1 − 0.570) = **627.9 deaths**.

- Cases: the late fractions imply about **208, 114, 60, and 30** late reports in +1 through +4, with about **64** still missing at +4.
- Deaths: the late fractions imply about **132, 91, 57, and 35** late reports, with about **44** still missing at +4.

No analogous Uganda count conversion is presented because the most recent national observation predates the cohort by 33 days and has zero observed weekly incidence.

## Uncertainty and validation

- The lack of report vintages and occurrence/report linkage is the principal limitation; neither weekly increments nor surveillance-performance percentages identify the delay PMF.
- DRC's complete weekly endpoint reduces the specific risk of final-row truncation, whereas ongoing gaps, historical backlog releases, and reconciliation make the contemporary completion fraction uncertain. Uganda's stale anchor dominates its uncertainty.
- The CSV has 36 data rows: 18 per country. All fractions are in [0,1]; each interval is ordered `lo90 <= lo50 <= median <= hi50 <= hi90`; median still-missing fractions are non-increasing; and each median initial-missing fraction equals four late increments plus still missing at +4 to three decimals.
