# Reporting-delay/backfill nowcast — 25 August 2026

## Scope and frame

- **Forecast date:** 2026-08-25 (supplied run context).
- **Current reporting-week cohort:** the Sunday-ending week **17–23 August 2026**.  The late-report horizons end on 30 August, 6 September, 13 September and 20 September.
- **Anchors:** DRC **2026-08-22**, the latest dated qualitative surveillance evidence used; the latest coherent national case-and-death numerical pair is **20 August**. Uganda **2026-07-28**, the dashboard as-of date.
- **Countries:** DRC and Uganda.  `data/processed/uganda/numerical_data_uganda_numerical_values.csv` records five local cases as well as 15 imported cases, so Uganda is included.  No medevac-only countries are included.

This is a nowcast of recoverable reporting delay for the 17–23 August occurrence-week cohort, not a forecast of future incidence or of four-week counts.  `still_unreported_fraction` at +4 is only the remaining bridge to a separately estimated permanent-undercount tail.

## Repository evidence read

1. `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`.  The internally coherent national paired totals are 4,945 cases / 2,325 deaths on 15 August, 5,105 / 2,420 on 17 August, 5,290 / 2,516 on 19 August, and 5,375 / 2,557 on 20 August.  The 21 August row has cases only (5,458), and the 22 August fallback (2,642 cases / 2,065 deaths) contradicts the adjacent cumulative series.  The fallback is not used as a count.
2. `data/context-summaries/context_summary.json`.  The 22 August national record says follow-up was 83.4%, with low performance in Haut-Uele and Bas-Uélé and eight Ituri health zones not submitting follow-up data.  Its Tshopo record documents 57% and 51% reporting completeness on 11 and 12 August, no alert reporting for the period ending 14 August, non-reporting on 15 August, and only 77.3% point-of-entry/control reporting completeness on 22 August.  The national laboratory-quality record says that, despite expanded diagnostic capacity, gaps in specimen transport, timely return of results, laboratory reporting and data integration persisted on 16 August.  Those are population-level reporting-timeliness signals only.
3. `data/spread-summaries/spread_summary.json` (new active DRC health zones through 21 August) and `data/npi-summaries/npi_summary.json` (new reports through 23 August) were reviewed for current-outbreak status.  They do not provide an occurrence-to-report-date completion curve, so no operational details from them enter the estimate.  `data/pharma-summaries/` was not used: it contains mixed operational content outside this delay-nowcast's evidence need.
4. `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`.  The series is unchanged at 20 cumulative cases, two deaths, five local cases and zero active contacts through the 28 July snapshot.  It has no current-week revision or backlog observation.
5. `reasoning/2026-08-18_future-underreporting.md` and `prior_forecasts/future_underreporting/2026-08-18.csv` were used only to calibrate the direction of change.  Their estimates were not copied: the new cohort has additional coherent DRC reporting days and later surveillance-quality evidence.

There is no line list joining occurrence/onset date to report date and no set of frozen reporting vintages.  A data-derived cohort completion distribution is therefore not identifiable; the allocations below are evidence-constrained judgments with deliberately broad intervals.

## Hand arithmetic: right truncation and shape

### DRC

The preceding near-week increment, from 9 to 15 August, is **4,945 − 4,381 = 564 cases** and **2,325 − 2,011 = 314 deaths**.  Five sevenths of those reference flows are **564 × 5/7 = 402.9 cases** and **314 × 5/7 = 224.3 deaths**.

For the five coherent count days from 15 to 20 August, the observed increases are **5,375 − 4,945 = 430 cases** and **2,557 − 2,325 = 232 deaths**.  Relative to the five-day reference, these are **430/402.9 = 1.067** and **232/224.3 = 1.034**.  Thus the available weekday report flow is near the prior rate, materially less truncated than the 10–16 August cohort, but it leaves two reporting-week days unobserved and it cannot date reports to the occurrence week.

The median initial missing fraction is consequently set below the 18 August prior, at 0.480 for cases and 0.580 for deaths.  The prompt catch-up mass is concentrated in +1 and +2, but continuing incomplete provincial reporting, late results and record integration support a four-week tail.  Death attribution receives a larger, slower tail than cases because its numerical coverage is thinner in the newest rows and the summary documents persistent reporting/integration gaps.

### Uganda

The final four dashboard snapshots (17, 20, 21 and 28 July) remain **20 cases and two deaths**; the daily case series is also flat through 28 July.  This supports a low conditional recoverable-delay median.  But the anchor is **26 days before** the current-week end (23 August), so it cannot establish current-week completeness; its upper intervals are kept broad and the median initial missing shares are slightly above the prior (0.150 cases, 0.200 deaths).  Most recoverable mass is placed in +1 and +2.

## Chosen median delay PMFs and mapping

All entries are fractions of the true occurrence-week cohort.  `late` is the incremental fraction first arriving in that later week; `still` is the cumulative residual after that horizon.

| Country / metric | Initial missing | +1 late | +2 late | +3 late | +4 late | Still +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.480 | 0.200 | 0.120 | 0.070 | 0.040 | 0.050 |
| DRC deaths | 0.580 | 0.200 | 0.150 | 0.090 | 0.060 | 0.080 |
| Uganda cases | 0.150 | 0.080 | 0.035 | 0.015 | 0.007 | 0.013 |
| Uganda deaths | 0.200 | 0.095 | 0.055 | 0.025 | 0.010 | 0.015 |

Median checks, by hand:

- DRC cases: 0.200 + 0.120 + 0.070 + 0.040 + 0.050 = **0.480**; still = 0.280, 0.160, 0.090, 0.050.
- DRC deaths: 0.200 + 0.150 + 0.090 + 0.060 + 0.080 = **0.580**; still = 0.380, 0.230, 0.140, 0.080.
- Uganda cases: 0.080 + 0.035 + 0.015 + 0.007 + 0.013 = **0.150**; still = 0.070, 0.035, 0.020, 0.013.
- Uganda deaths: 0.095 + 0.055 + 0.025 + 0.010 + 0.015 = **0.200**; still = 0.105, 0.050, 0.025, 0.015.

## Implied late-report counts for scale only

These are not a count forecast.  For DRC only, extrapolating the five coherent report days to seven gives on-time report proxies of **430 × 7/5 = 602 cases** and **232 × 7/5 = 325 deaths**.  Dividing by the median on-time shares gives cohort proxies of **602/(1 − 0.480) = 1,158 cases** and **325/(1 − 0.580) = 774 deaths** (rounded).

- The DRC case allocation corresponds to approximately **232, 139, 81 and 46** late reports in +1 through +4, with **58** still missing at +4.
- The DRC death allocation corresponds to approximately **155, 116, 70 and 46** late reports, with **62** still missing at +4.

The Uganda denominator is a stale, flat cumulative dashboard and is not converted to implied contemporary counts.

## Uncertainty and self-check

- The core limitation is the lack of linked occurrence/report dates and frozen vintages.  DRC intervals also reflect the invalid 22 August numerical fallback, incomplete provincial reporting and the possibility of delayed consolidated revisions; a timely catch-up remains plausible because the usable five-day flow is near the prior rate.
- Uganda uncertainty is dominated by the old dashboard anchor: a quiet outbreak and a current reporting blind spot cannot be distinguished with this repository.
- The CSV has 36 data rows (18 per country), the required header and three-decimal fractions.  Every value is in [0,1], all intervals are ordered, all median `still` sequences are non-increasing, and each median identity above balances exactly to three decimals.
