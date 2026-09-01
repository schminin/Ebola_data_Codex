Wrote and validated [CSV](/work/forecasts/future_underreporting/2026-09-01_full.csv) and [evidence note](/work/reasoning/2026-09-01_future-underreporting-full_v2.md). The `_v2` note was necessary because the original reasoning filename was mounted read-only.

Current week ending: **2026-08-30**. Anchors: **DRC 2026-08-30**, **Uganda 2026-07-28**.

- DRC: cases **0.240** unreported same week (90% interval **0.140–0.420**); deaths **0.310** (**0.190–0.510**). Most recoverable backfill arrives at +1 week (0.110 cases; 0.135 deaths), with small tails by +4.
- Uganda: cases **0.988** (**0.945–0.998**); deaths **0.992** (**0.955–0.999**). Backfill is much slower and uncertain, concentrated across +2 to +4 with sizeable residuals after four weeks.

DRC’s complete daily target-week feed supports a relatively modest delay estimate, despite unavailable occurrence-to-report linkage. Uganda’s 35-day stale publication endpoint drives near-total same-week missingness; this reflects reporting delay uncertainty, not an incidence forecast. The approach explicitly models reporting-delay probabilities as standard nowcasting practice ([McGough et al.](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735)); the +4 residual is not a permanent-undercount estimate.