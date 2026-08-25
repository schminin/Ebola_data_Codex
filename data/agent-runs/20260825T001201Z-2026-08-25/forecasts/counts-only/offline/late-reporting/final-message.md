Wrote [CSV](/work/forecasts/future_underreporting/2026-08-25.csv) and [reasoning](/work/reasoning/2026-08-25_future-underreporting.md). It covers DRC and Uganda for week ending 2026-08-23; anchors are 2026-08-20 (DRC) and 2026-07-28 (Uganda).

- DRC: cases 0.600 (90% interval 0.400–0.800); deaths 0.680 (0.435–0.875). Most expected backfill is in +1 week (0.280 cases; 0.270 deaths).
- Uganda: cases 0.880 (0.520–0.985); deaths 0.910 (0.550–0.990). Its stale dashboard supports a broader +1–+4 catch-up profile.

DRC’s malformed fallback rows and absent final-week endpoint drive substantial right truncation despite a newer usable anchor. Uganda has no target-week reporting data, hence wider uncertainty and higher missing fractions. The CSV passed the stated 36-row, ordering, bounds, conservation, and non-increasing cumulative-residual checks; this is recoverable reporting-delay nowcasting, not a four-week count forecast or permanent-undercount estimate.