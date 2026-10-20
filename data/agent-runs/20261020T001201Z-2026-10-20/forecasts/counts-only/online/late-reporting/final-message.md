Created and validated [the 18-row CSV](/work/forecasts/future_underreporting/2026-10-20_full.csv), with [reasoning](/work/reasoning/2026-10-20_future-underreporting-full.md) and [reproducible code](/work/reasoning/code/build_future_underreporting_2026-10-20.py).

Cohort: **12–18 October 2026**. Anchor: **18 October**, at **9,552 confirmed cases and 4,602 confirmed deaths**.

| Metric | Unreported at week-end, median [90% interval] | Late +1 | Late +2 | Late +3 | Late +4 | Remaining after +4 |
|---|---|---|---|---|---|---|
| Cases | **0.285 [0.127, 0.522]** | 0.119 | 0.051 | 0.020 | 0.009 | 0.067 |
| Deaths | **0.375 [0.188, 0.609]** | 0.147 | 0.079 | 0.042 | 0.020 | 0.059 |

Recent reporting is relatively steady, but the series lacks occurrence-to-report links, preventing direct estimation of cohort completeness or validation of the prior’s backfill. The model therefore retains prior delay centers, modestly widens uncertainty, and allows substantial early catch-up plus a persistent tail. This estimates reporting delay among **eventually reported** events; it excludes never-reported cases and deaths and is not a four-week count forecast.