Wrote [forecast CSV](/work/forecasts/future_underreporting/2026-07-27_full.csv) and [reasoning note](/work/reasoning/2026-07-27_future-underreporting-full.md).

Current cohort: week ending 2026-07-26. Anchors: DRC 2026-07-25; Uganda 2026-07-21.

- DRC: cases 0.420 unreported this week (90% interval 0.250–0.610); deaths 0.490 (0.290–0.690). Median late backfill is front-loaded: cases 0.170, 0.100, 0.055, 0.025 over +1…+4; deaths 0.180, 0.115, 0.070, 0.040.
- Uganda: cases 0.520 (0.250–0.780); deaths 0.580 (0.300–0.830). Late fractions are 0.200, 0.130, 0.075, 0.040 for cases and 0.200, 0.150, 0.100, 0.055 for deaths.

The DRC 22 July reporting jump supports a material short-lag catch-up component, while Uganda’s five-day source truncation drives wider uncertainty. The frozen data lack onset/report-date pairs and revision vintages, so the method uses an evidence-elicited discrete delay PMF rather than claiming a fitted delay triangle; its rationale follows reporting-delay nowcasting principles from [McGough et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7162546/). This is recoverable reporting-delay/backfill, not a four-week count forecast or permanent-undercount estimate; the +4 `still_unreported_fraction` is only the bridge to that separate question.