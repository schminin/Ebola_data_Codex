Wrote and validated [CSV output](/work/forecasts/future_underreporting/2026-08-11_full.csv) and [reasoning](/work/reasoning/2026-08-11_future-underreporting-full.md).

Current week: ending 2026-08-09; anchor: 2026-08-09. DRC and Uganda are included; Germany was excluded as a medevac-only case.

- DRC: cases unreported this week 0.430 (90%: 0.280–0.670), chiefly backfilling +1 week (0.230), then +2 (0.085); deaths 0.570 (0.380–0.780), with a slower +1/+2 catch-up of 0.270/0.130.
- Uganda: cases 0.260 (0.100–0.600), mostly +1 week (0.120); deaths 0.370 (0.170–0.700), with +1/+2 shares 0.160/0.085. Its stale but zero-incidence dashboard makes these intervals deliberately wide.

The CSV has 36 rows (18 per country) and passes fraction bounds, interval ordering, monotone remaining-missing, and median closure checks. This is recoverable reporting-delay/backfill nowcasting—not a four-week count forecast; the +4 remaining fraction is only the bridge to possible permanent undercount.