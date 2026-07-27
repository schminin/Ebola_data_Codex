Wrote [CSV](/work/forecasts/future_underreporting/2026-07-27_full.csv) and [reasoning note](/work/reasoning/2026-07-27_future-underreporting-full.md).

Current reporting week: 19–25 July 2026. Anchors: DRC 25 July; Uganda 21 July (stale dashboard). Countries: DRC and Uganda.

| Country | Cases missing this week, median (90% interval) | Deaths missing this week, median (90% interval) | Backfill speed |
|---|---:|---:|---|
| DRC | 0.550 (0.320–0.760) | 0.660 (0.400–0.840) | Cases: 0.410 arrives in +1/+2; deaths: 0.430, with a slower +3/+4 tail |
| Uganda | 0.310 (0.130–0.610) | 0.450 (0.200–0.750) | Cases: 0.230 arrives in +1/+2; deaths: 0.300, with wide low-count uncertainty |

The DRC estimate reflects the large 22 July reporting surge (+369 cases, +236 deaths), retrospective case/death review, and irregular reporting cadence; expanding laboratory capacity supports substantial early catch-up. Uganda’s central delay is lower due to monitored local transmission, but its dashboard is four days stale and the observed cohort is zero-count, so intervals are deliberately broad. This is recoverable reporting-delay backfill, not permanent undercount; the `still_unreported_fraction` at +4 is the residual bridge to that separate issue.