Saved the validated [CSV](/work/forecasts/future_underreporting/2026-11-10_full.csv), [reasoning](/work/reasoning/2026-11-10_future-underreporting-full.md), and [reproducible code](/work/reasoning/code/2026-11-10_reporting_delay.py).

**Cohort:** November 2–8, 2026. **Anchor:** November 7, with 10,920 confirmed cases and 5,323 confirmed deaths.

All values below are fractions of eventual confirmed reports:

| Metric | Unreported at week end: median (90% interval) | Late +1 | +2 | +3 | +4 | Remaining after +4 |
|---|---|---|---|---|---|---|---|
| Cases | **0.716 (0.386–0.912)** | 0.313 | 0.130 | 0.071 | 0.043 | 0.124 |
| Deaths | **0.824 (0.519–0.954)** | 0.252 | 0.136 | 0.086 | 0.060 | 0.249 |

Worsening surveillance coverage and new interruptions support a modest slowdown relative to the prior forecast. Death-alert reporting gaps support a longer retrospective attribution tail. Aggregate totals cannot identify cohort-specific delays, so these are broad scenario intervals.

All 18 rows and 342 fraction cells passed validation, including scenario accounting and quantile monotonicity. This estimates reporting backfill among eventually reported events; it excludes never-reported events and is not a four-week count forecast.