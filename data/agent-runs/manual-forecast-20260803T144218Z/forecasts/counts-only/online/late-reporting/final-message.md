Completed the recoverable reporting-delay nowcast.

- CSV: [2026-08-03_full.csv](/work/forecasts/future_underreporting/2026-08-03_full.csv)
- Method/evidence note: [2026-08-03_future-underreporting-full.md](/work/reasoning/2026-08-03_future-underreporting-full.md)

Current cohort: week ending **2026-08-02**. Anchors: DRC **2026-08-01**; Uganda **2026-07-28**.

- DRC: cases unreported this week **0.450** (90% interval **0.278–0.800**); deaths **0.520** (**0.330–0.910**). Median late arrivals are front-loaded: cases 0.180/+1 and 0.110/+2; deaths 0.190/+1 and 0.130/+2.
- Uganda: cases **0.650** (**0.425–0.960**); deaths **0.710** (**0.495–0.970**). Its stale extract leaves five cohort days unobserved, so the conditional delay tail is broader and slower.

The DRC profiles reflect repeated report-date batching, including the 30 July consolidation; Uganda’s zero contacts/admissions lower evidence of current incidence but do not make an incomplete cohort report complete. The approach uses a discrete, time-varying delay-nowcast framework informed by [McGough et al.’s NobBS methodology](https://pmc.ncbi.nlm.nih.gov/articles/PMC7162546/) without importing a numerical delay distribution. These are fractions of a current-week cohort that backfill, not four-week count forecasts; `still_unreported_fraction` at +4 remains distinct from permanent undercount.