Wrote [CSV](/work/forecasts/future_underreporting/2026-08-11_full.csv) and [reasoning note](/work/reasoning/2026-08-11_future-underreporting-full_v2.md). Validation passed: 36 rows, 18 per country, interval ordering and all median backfill identities coherent.

Week ending **2026-08-09**: DRC anchor **2026-08-09**; Uganda anchor **2026-07-28**.

- DRC — cases: **0.360** unreported (90%: 0.220–0.620); deaths: **0.460** (0.290–0.720). Most recoverable backfill is expected in +1/+2 weeks (cases 0.170/0.090; deaths 0.190/0.120).
- Uganda — cases: **0.840** (0.550–0.980); deaths: **0.890** (0.610–0.985). The stale dashboard supports a slower, wider recovery tail through +4 (cases 0.270/0.220/0.140/0.080; deaths 0.260/0.230/0.160/0.100).

The DRC signal is driven by missing report days, a large 22 July increment, and the 7 August revision/rebound; these support substantial short-lag catch-up but wide uncertainty. Uganda’s last snapshot predates the cohort, so its zero observed increment is treated as right-truncation rather than zero occurrence. The method treats reporting-delay distributions explicitly, consistent with standard infectious-disease nowcasting practice ([McGough et al., 2020](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735)); this is recoverable backfill, not a four-week incidence forecast or permanent-undercount estimate.