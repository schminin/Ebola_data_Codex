# Reporting-delay / backfill nowcast — 22 September 2026

## Scope and frame

- **Forecast date:** 2026-09-22, supplied by the run context. Frozen issue time: 2026-09-22T00:29:23Z.
- **Current reporting-week cohort:** Monday 14 September–Sunday **20 September 2026**. This is the most recent reporting week at the forecast date.
- **Anchor dates:** DRC **2026-09-19**; Uganda **2026-07-28**. The DRC feed ends one report date before the cohort closes. Uganda's supplied dashboard is 54 days before the cohort end.
- **Countries:** DRC and Uganda, as stipulated in the task scope. The Uganda data are not merely an imported/medevac-only record: its final snapshot records five local cases. However, the supplied snapshot also shows zero new cases from 21 June through 28 July, zero active contacts at its endpoint, and the contextual record describes closure on 28 July. Thus the Uganda entries are conditional delay estimates for the required cross-border country, not evidence of a newly observed current-week Ugandan cohort.
- **Horizons:** +1 to +4 end on 27 September, 4 October, 11 October, and 18 October. `still_unreported_fraction` at +4 is the portion still absent after this four-week recovery window; it is **not** an estimate of permanent undercount.

## Repository evidence read

1. `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`. The metadata identifies national confirmed-case and confirmed-death series through 19 September 2026 (7,672 cases; 3,699 deaths). The daily table has no onset date, report-vintage, linked notification date, or retrospective revision field, so it cannot identify an empirical occurrence-week delay distribution.
2. `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`. They end at 28 July: 20 confirmed cases, two deaths, five local cases, and zero active contacts under follow-up. The case series is zero from 21 June to the endpoint.
3. `data/context-summaries/context_summary.json` and `data/spread-summaries/spread_summary.json`. They record earlier clearance of a laboratory-result backlog, data cleaning/harmonisation and retrospective reallocations, as well as recent incomplete alert entry in DHIS2 Tracker (still reported on 19 September), constrained alert/referral performance, and community-death reporting barriers. These are directional evidence for delay and residual uncertainty, not measurements of a current cohort PMF.
4. `data/npi-summaries/npi_summary.json` and `data/pharma-summaries/pharma_summary.json` were reviewed. They contain no occurrence/report linkage or report-vintage series and were not used to quantify the PMF.
5. `reasoning/2026-09-15_future-underreporting.md` and `prior_forecasts/future_underreporting/2026-09-15.csv` were read as prior calibration only. Their figures were not copied.

## Hand arithmetic: current truncation and report-date signal

### DRC

The current observed reporting dates are Monday 14 September through Saturday 19 September. From the daily cumulative series:

- Cases: 7,672 − 7,258 = **414** reports.
- Deaths: 3,699 − 3,510 = **189** reports.

For the matched six report dates in the previous week (Monday 7 through Saturday 12 September):

- Cases: 7,200 − 6,686 = **514** reports.
- Deaths: 3,475 − 3,226 = **249** reports.

Therefore the current matched-six-day report-date signal is 414 / 514 = **0.8054** for cases and 189 / 249 = **0.7590** for deaths. A mechanical seven-day scaling for the single missing Sunday is 414 × 7 / 6 = **483.0** cases and 189 × 7 / 6 = **220.5** deaths. Against the prior completed reporting week (572 cases = 7,258 − 6,686; 284 deaths = 3,510 − 3,226), those mechanical scales are 483.0 / 572 = **0.8444** and 220.5 / 284 = **0.7764**.

These are report-date totals, not occurrence-week incidence and not a completeness estimator. The explicit missing Sunday is current right truncation; the lower matched increment can also represent changing incidence or reporting practice. The reported daily case increments are 87, 59, 71, 66, 73, and 58 (sum 414); deaths include a missing 16 September cell but the cumulative change is 189. There is no large isolated national dump in this six-day window. The earlier backlog/harmonisation record and current surveillance-data completeness constraints therefore support a substantial missing-at-close fraction, without allowing a data-derived delay curve. Deaths have the longer tail because community-death and attribution barriers can cause later recording.

### Uganda

The final four supplied snapshots (17, 20, 21, and 28 July) remain at 20 cumulative cases and two deaths. The anchor-to-cohort gap is 20 September − 28 July = **54 days**. There is no observed current reporting-week count or usable report-date/onset-date linkage. The conditional medians therefore remain modest and front-loaded, but their intervals are very wide and slightly wider than the prior run because the source is a further week stale. No count translation is appropriate.

## Chosen delay PMFs and mapping

`Late` is the incremental fraction first arriving in each subsequent reporting week. `Still` is the cumulative fraction absent by that later week's end. All entries are fractions of the true current-week cohort.

| Country / metric | Missing at close | +1 late | +2 late | +3 late | +4 late | Still +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.570 | 0.255 | 0.140 | 0.075 | 0.040 | 0.060 |
| DRC deaths | 0.670 | 0.240 | 0.175 | 0.115 | 0.065 | 0.075 |
| Uganda cases | 0.185 | 0.080 | 0.048 | 0.024 | 0.011 | 0.022 |
| Uganda deaths | 0.240 | 0.098 | 0.066 | 0.035 | 0.015 | 0.026 |

Median coherence arithmetic:

- DRC cases: 0.255 + 0.140 + 0.075 + 0.040 + 0.060 = **0.570**; `Still` = 0.315, 0.175, 0.100, 0.060.
- DRC deaths: 0.240 + 0.175 + 0.115 + 0.065 + 0.075 = **0.670**; `Still` = 0.430, 0.255, 0.140, 0.075.
- Uganda cases: 0.080 + 0.048 + 0.024 + 0.011 + 0.022 = **0.185**; `Still` = 0.105, 0.057, 0.033, 0.022.
- Uganda deaths: 0.098 + 0.066 + 0.035 + 0.015 + 0.026 = **0.240**; `Still` = 0.142, 0.076, 0.041, 0.026.

The 50% and 90% intervals are elicited reporting-delay uncertainty scenarios, not sampled empirical quantiles. They widen for later tails and especially for Uganda because neither country has the occurrence/report linkage or historical frozen vintages needed to estimate a cohort PMF directly.

## Implied DRC scale for context only

Using the current observed six-day report-date totals solely as on-time proxies:

- Cases: 414 / (1 − 0.570) = **962.8**. The median +1 to +4 shares map to approximately **245.5, 134.8, 72.2, and 38.5** late reports; **57.8** remain absent at +4.
- Deaths: 189 / (1 − 0.670) = **572.7**. The median +1 to +4 shares map to approximately **137.4, 100.2, 65.9, and 37.2** late reports; **43.0** remain absent at +4.

These are fraction-to-scale translations only—not future counts, true-incidence forecasts, or estimates of permanent undercount. No analogous Uganda conversion is made.

## Self-check and uncertainty

- The CSV has 36 rows: 18 per country, with the requested header and 3-decimal fractions.
- Every value is in [0,1]; each row interval satisfies `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`.
- For every country/metric, the median missing-at-close equals four late shares plus the +4 residual to 0.001; `Still` equals missing-at-close minus cumulative late recovery and is non-increasing.
- The key limitation is structural: cumulative report-date data cannot separate delay from incidence change, and no report vintages or occurrence dates are supplied. DRC's missing Sunday and current completeness constraints support greater near-term recovery; deaths retain a slower tail. Uganda's 54-day stale zero-incidence endpoint makes its entries conditional and weakly identified.
