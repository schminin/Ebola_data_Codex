Created and validated the [18-row CSV](/work/forecasts/future_underreporting/2026-09-29_full.csv), with [reasoning](/work/reasoning/2026-09-29_future-underreporting-full.md) and [reproducible code](/work/reasoning/code/2026-09-29_future_underreporting_full.py).

**Cohort:** 21–27 September 2026. **Anchor:** 26 September, with 8,067 cumulative confirmed cases and 3,901 confirmed deaths.

All values below are fractions of the eventual reported cohort:

| Metric | Unreported at week end: median (90% interval) | Late arrivals in weeks +1, +2, +3, +4 | Remaining after +4 |
|---|---|---|---|
| Cases | **0.696 (0.458–0.856)** | 0.334, 0.141, 0.068, 0.037 | 0.096 |
| Deaths | **0.776 (0.526–0.912)** | 0.297, 0.149, 0.090, 0.056 | 0.160 |

Persistent reporting gaps and access constraints support substantial early catch-up with a longer attribution tail for deaths. Linked occurrence/report dates and historical data vintages are unavailable, so these are broadly uncertain scenario estimates rather than empirically fitted delays. Accounting identities hold on every simulated path; marginal medians need not add exactly.

This estimates reporting delay among **eventually reported confirmed events**, excludes never-reported events, and is not a four-week count forecast.