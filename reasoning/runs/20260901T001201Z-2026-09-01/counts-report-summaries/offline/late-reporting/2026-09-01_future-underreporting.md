# Reporting-delay/backfill nowcast — 1 September 2026

## Scope and frame

- **Forecast date:** 2026-09-01 (the supplied run context).
- **Current reporting-week cohort:** Monday 24–Sunday **30 August 2026**, the most recent completed reporting week. Late-report horizons end on 6, 13, 20 and 27 September.
- **Anchors:** DRC **2026-08-30**, the newest national numerical/surveillance date in the repository; Uganda **2026-07-28**, the last available dashboard snapshot.
- **Countries:** DRC and Uganda. Uganda is retained because `data/processed/uganda/numerical_data_uganda_numerical_values.csv` records five local cases (as well as 15 imported cases); it is not a medevac-only setting. No other country in the supplied data meets the active-transmission criterion.

This is a nowcast of recoverable report delay for the 24–30 August occurrence-week cohort, not a prediction of incidence or of future four-week report counts. `still_unreported_fraction` at +4 is the residual after the recoverable four-week window and only the bridge to a separately estimated permanent-undercount tail.

## Evidence read

1. `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`. The final metadata record identifies 30 August as the fallback date, but its values (39 cases, 44 deaths, one recovery) are not coherent with adjacent national cumulative totals, so they are not used as counts. The latest internally coherent points in the target week are 5,656 cases / 2,715 deaths on 24 August, 5,713 / 2,755 on 25 August, 5,794 / 2,786 on 26 August and 5,945 / 2,862 on 28 August. The 27 August and 29–30 August numerical rows are likewise malformed or non-cumulative. This makes the end-of-week series materially right-truncated.
2. `data/context-summaries/context_summary.json`. The national surveillance-quality entry records contact follow-up of 80.9% on 24 August, 84.6% on 25 August, 82.3% on 26 August, 87.3% on 27 August, 84.4% on 28 August, 82.4% on 29 August and 86.3% on 30 August, with persistent provincial weakness and missing submissions. It specifically records 11 Ituri health zones not submitting follow-up data on 24 August; performance on 29 August was 44.0% in Tshopo, 57.4% in Haut-Uele and 62.6% in Bas-Uele. The laboratory-quality entry records that expanded capacity had not removed gaps in specimen transport, timely return of results, laboratory reporting and data integration (WHO, 16 August). It also documents earlier backlog-clearing releases, so the numerical increments must not be treated as occurrence dates.
3. `data/spread-summaries/spread_summary.json` and `data/npi-summaries/npi_summary.json` were read for current-outbreak status. They do not provide linked occurrence/report dates or reporting vintages, so they do not supply a completion curve. `data/pharma-summaries/` was not used because its material is not needed for a population-level reporting-delay estimate.
4. `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json`. These end on 28 July with 20 cumulative confirmed cases, two deaths, five local cases, zero active contacts and a flat case series from 21 June onward. They provide no August revision or backlog observation.
5. The mounted companion prior, `reasoning/2026-08-25_future-underreporting.md`, and `prior_forecasts/future_underreporting/2026-08-25.csv`, were read as priors for calibration only; no prior values were copied.

There is no individual-level onset/report linkage and no frozen sequence of report vintages. Consequently, a data-estimated occurrence-week completion distribution is not identifiable. The values below are evidence-constrained judgements, with broad intervals reflecting that limitation.

## Hand arithmetic: truncation and delay shape

### DRC

For the latest usable target-week span, the coherent 24-to-28 August cumulative changes are **5,945 − 5,656 = 289 cases** and **2,862 − 2,715 = 147 deaths**, over four report-date intervals. The implied usable daily flow is **289/4 = 72.25 cases/day** and **147/4 = 36.75 deaths/day**. A seven-day scale-only on-time proxy is therefore **72.25 × 7 = 505.75 cases** and **36.75 × 7 = 257.25 deaths**.

For comparison, the latest coherent prior reference span is 17–22 August: **5,514 − 5,105 = 409 cases** and **2,642 − 2,420 = 222 deaths**, or **409/5 = 81.8 cases/day** and **222/5 = 44.4 deaths/day**. The target-week usable flow is therefore **72.25/81.8 = 0.883** of the case reference and **36.75/44.4 = 0.828** of the death reference. These are not occurrence-week counts: the target interval omits two weekly closing days and has malformed intermediate/end rows, while the context file documents delayed reporting and incomplete provincial submission.

Accordingly, the median missing-at-week-close fraction is set to 0.550 for cases and 0.650 for deaths. The recoverable mass is front-loaded into +1 and +2 because the source documents past backlog clearing and expanded diagnostic capacity, but substantial +3/+4 mass remains because current provincial reporting, integration and timeliness are incomplete. Deaths have the larger, slower allocation because the last coherent death data stop on 28 August and retrospective attribution can lag case confirmation.

### Uganda

The final dashboard values on 17, 20, 21 and 28 July remain 20 cases and two deaths; the daily case series is flat through 28 July. This supports a relatively low conditional recoverable-delay median. But the country anchor is **33 days before** the 30 August week end and cannot establish present-week completeness. The case and death medians are therefore 0.180 and 0.230, respectively, with very wide upper intervals. Most assumed recoverable backfill is in +1/+2; this is a cautious distributional assumption rather than evidence of observed August catch-up.

## Chosen median delay PMFs and mapping

All figures are fractions of the true occurrence-week cohort. `late` is the incremental fraction first arriving in a subsequent reporting week; `still` is the cumulative fraction not yet reported at the end of the indicated horizon.

| Country / metric | Initial missing | +1 late | +2 late | +3 late | +4 late | Still +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.550 | 0.220 | 0.140 | 0.080 | 0.045 | 0.065 |
| DRC deaths | 0.650 | 0.220 | 0.160 | 0.110 | 0.070 | 0.090 |
| Uganda cases | 0.180 | 0.090 | 0.045 | 0.020 | 0.010 | 0.015 |
| Uganda deaths | 0.230 | 0.105 | 0.065 | 0.030 | 0.012 | 0.018 |

Median coherence arithmetic:

- DRC cases: 0.220 + 0.140 + 0.080 + 0.045 + 0.065 = **0.550**; still = 0.330, 0.190, 0.110, 0.065.
- DRC deaths: 0.220 + 0.160 + 0.110 + 0.070 + 0.090 = **0.650**; still = 0.430, 0.270, 0.160, 0.090.
- Uganda cases: 0.090 + 0.045 + 0.020 + 0.010 + 0.015 = **0.180**; still = 0.090, 0.045, 0.025, 0.015.
- Uganda deaths: 0.105 + 0.065 + 0.030 + 0.012 + 0.018 = **0.230**; still = 0.125, 0.060, 0.030, 0.018.

## Implied DRC late-report counts for scale only

These calculations are context only, not a count forecast. Applying the DRC target-week on-time proxies above to the median on-time shares gives approximate cohort denominators of **505.75/(1 − 0.550) = 1,123.9 cases** and **257.25/(1 − 0.650) = 735.0 deaths**.

- Cases: the late fractions correspond to roughly **247, 157, 90 and 51** reports in +1 through +4, with **73** still missing at +4.
- Deaths: the late fractions correspond to roughly **162, 118, 81 and 51** reports, with **66** still missing at +4.

Uganda's stale, zero-incidence dashboard does not support a defensible contemporary count denominator, so no comparable counts are presented.

## Uncertainty and self-check

- The missing linked occurrence/report dates and reporting vintages are the central limitation. For DRC, malformed latest numerical rows and persistent reporting/timeliness gaps enlarge uncertainty; both prompt catch-up and a longer provincial drag are plausible.
- Uganda's principal uncertainty is the dated anchor: apparent quiet may represent either no current cases or an unobserved current reporting period.
- The CSV has 36 data rows (18 for each country), the exact requested header and three-decimal fractions. Every fraction is in [0,1], all interval endpoints are ordered, median `still` values are non-increasing, and each stated median identity balances exactly to three decimals.
