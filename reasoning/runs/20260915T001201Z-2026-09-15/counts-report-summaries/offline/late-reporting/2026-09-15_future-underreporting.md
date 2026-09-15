# Reporting-delay / backfill nowcast — 15 September 2026

## Scope and frame

- **Forecast date:** 2026-09-15 (the supplied run date); frozen issue time: 2026-09-15T00:49:06Z.
- **Current reporting-week cohort:** Monday 7 September–Sunday **13 September 2026**. This is the most recent reporting week under the run date.
- **Anchor dates:** DRC 2026-09-12; Uganda 2026-07-28. The DRC anchor is one reporting day before the cohort closes. Uganda's latest supplied dashboard snapshot is 47 days before the cohort end.
- **Countries:** DRC and Uganda, as required by the supplied affected-country scope. Uganda is retained because its processed series records five local cases, not only imported/medevac-only observations. However, the context summary says its outbreak was declared over on 28 July; its inclusion here therefore represents the supplied cross-border affected-country scope, not evidence of a newly observed Ugandan cohort.
- **Horizons:** +1 to +4 end on 20 and 27 September, and 4 and 11 October 2026. Values are fractions of the 7–13 September *occurrence-week* cohort, not counts or a forecast of future incidence.

`still_unreported_fraction` at +4 is the residual after the four-week recovery window. It is not an estimate of permanent undercount; it is only the bridge to that separate question.

## Repository evidence read

1. `data/processed/DRC_numerical_data_daily.csv` was read through its 12 September endpoint and `data/processed/DRC_numerical_data_daily_metadata.json` was read for provenance. The series rises from 6,686 confirmed cases and 3,226 confirmed deaths on 6 September to 7,200 and 3,475 on 12 September. Thus it captures six of the seven report dates in the current week.
2. The same DRC series supplies matched prior-week and current partial-week increments. It has no occurrence date, report-vintage, or linked notification-date fields, so it cannot empirically identify a cohort delay distribution or a retrospective revision series.
3. `data/context-summaries/context_summary.json` and `data/spread-summaries/spread_summary.json` were read for the qualitative reporting signal. They describe earlier result backlogs, data harmonisation/reclassification, uneven surveillance follow-up and delayed detection. The newest context also says that 75.0% of confirmed deaths in the week ending 6 September occurred in the community, supporting a relatively longer/less certain death-attribution tail. These are directional constraints, not measurements of the current cohort PMF.
4. `data/npi-summaries/npi_summary.json` and `data/pharma-summaries/pharma_summary.json` were reviewed. They contain no linked occurrence/report dates or report vintages and were not used to quantify the PMF.
5. `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json` were read. They end on 28 July at 20 cumulative cases, two deaths, five local cases, and zero contacts under follow-up; the case series is zero from 21 June to 28 July. The context summary additionally records closure of the Ugandan outbreak on 28 July. The stale, zero-incidence snapshot provides no current-week cohort observation.
6. `reasoning/2026-09-08_future-underreporting.md` and `prior_forecasts/future_underreporting/2026-09-08.csv` were read as prior calibration only. Their values were not copied.

## Hand arithmetic: truncation and recent report-date signal

### DRC

Current observed report dates are Monday 7 September through Saturday 12 September:

- Cases: 7,200 − 6,686 = **514** reports.
- Deaths: 3,475 − 3,226 = **249** reports.

For the matched six report dates in the preceding week (Monday 31 August through Saturday 5 September):

- Cases: 6,604 − 6,100 = **504** reports.
- Deaths: 3,175 − 2,950 = **225** reports.

So the current matched-six-day increment is 514 / 504 = **1.0198** of the prior case increment and 249 / 225 = **1.1067** of the prior death increment. The missing Sunday is an explicit one-day right truncation. A mechanical full-week report-date scale is 514 × 7 / 6 = **599.7** cases and 249 × 7 / 6 = **290.5** deaths. This only describes the missing report-date window; it is not an estimate of current occurrence-week incidence or completeness.

The six daily current increments are 71, 86, 99, 80, 91 and 87 cases (sum 514) and 41, 43, 39, 49, 39 and 38 deaths (sum 249). There is no isolated national dump comparable with a large single-day backlog clearance in this six-day window. Earlier documented backlog/harmonisation and uneven surveillance nevertheless preclude treating the smooth report-date counts as on-time occurrence-week counts. I therefore retain a large missing-at-close share, allocate most recoverable delay to +1/+2, and retain a longer death tail.

### Uganda

The latest four supplied dashboard snapshots (17, 20, 21 and 28 July) remain at 20 cumulative cases and two deaths, and the daily case series reports zero new cases from 21 June onward. The anchor-to-cohort gap is 13 September − 28 July = **47 days**. This does not justify a contemporary completeness claim or a count conversion. Conditional on a new week being in scope, the older response context supports a front-loaded recovery shape; the uncertainty interval is deliberately wide because there are no current observations.

## Chosen median delay PMFs and mapping

`Late` is the incremental share first reported in the stated later week; `Still` is the cumulative share absent by that week's end. All values are fractions of the true current-week cohort.

| Country / metric | Missing at week close | +1 late | +2 late | +3 late | +4 late | Still +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.540 | 0.240 | 0.130 | 0.070 | 0.035 | 0.065 |
| DRC deaths | 0.640 | 0.230 | 0.165 | 0.105 | 0.060 | 0.080 |
| Uganda cases | 0.170 | 0.075 | 0.045 | 0.022 | 0.010 | 0.018 |
| Uganda deaths | 0.220 | 0.090 | 0.060 | 0.032 | 0.013 | 0.025 |

Median coherence arithmetic:

- DRC cases: 0.240 + 0.130 + 0.070 + 0.035 + 0.065 = **0.540**; still = 0.300, 0.170, 0.100, 0.065.
- DRC deaths: 0.230 + 0.165 + 0.105 + 0.060 + 0.080 = **0.640**; still = 0.410, 0.245, 0.140, 0.080.
- Uganda cases: 0.075 + 0.045 + 0.022 + 0.010 + 0.018 = **0.170**; still = 0.095, 0.050, 0.028, 0.018.
- Uganda deaths: 0.090 + 0.060 + 0.032 + 0.013 + 0.025 = **0.220**; still = 0.130, 0.070, 0.038, 0.025.

The 50% and 90% intervals are elicited reporting-delay uncertainty scenarios, not empirical quantiles: occurrence/report linkage and frozen vintages are absent, and Uganda lacks a current anchor. They are intentionally broader for Uganda despite its lower conditional medians.

## Implied DRC scale for context only

Using the observed partial-week report-date totals solely as on-time proxies:

- Case denominator: 514 / (1 − 0.540) = **1,117.4**. The median +1 to +4 late shares imply about **268, 145, 78 and 39** reports; about **73** remain absent at +4.
- Death denominator: 249 / (1 − 0.640) = **691.7**. The median +1 to +4 late shares imply about **159, 114, 73 and 42** reports; about **55** remain absent at +4.

These are fraction-to-scale translations, not forecasts of counts, true incidence, or permanent undercount. No analogous Uganda conversion is made because the current reported increment is unavailable/zero in a stale snapshot.

## Checks and main uncertainties

- The CSV has 36 rows: 18 per country and nine per metric, with the requested header.
- Every value is in [0,1]; every interval is ordered `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`.
- For each country/metric, median missing-at-close equals four incremental late shares plus the +4 residual to three decimals. Cumulative still-unreported values are non-increasing and equal the starting median less late recovery to that horizon.
- The dominant uncertainty is structural: report-date cumulative series do not reveal an occurrence-week delay PMF, and no vintage revisions are supplied. The one-day DRC truncation, qualitative backlog history and uneven surveillance support substantial short-delay recovery; the death estimate is slower because recent community death reporting points to retrospective attribution. Uganda's 47-day stale, final snapshot makes its present-week estimates especially weakly identified.
