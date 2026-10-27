Saved [CSV](/work/forecasts/underreporting/2026-10-27.csv) and [reasoning](/work/reasoning/2026-10-27_underreporting.md).

**Anchor: 2026-10-24 — 9,964 confirmed cases and 4,841 confirmed deaths.**

| Metric | Median never reported | Median factor (90% interval) |
|---|---:|---:|
| Cases | 57% | **2.33 (1.20–6.25)** |
| Deaths | 42% | **1.72 (1.06–3.70)** |

The estimates remain prior-driven because the repository lacks direct ascertainment measurements. Potentially missed milder illness supports lower case completeness, while unknown community mortality keeps death uncertainty broad. The modest CFR change does not distinguish permanent omission from outcome timing or reporting delay, so the prior distributions were retained.

Manual checks passed: six rows, exact header, ordered quantiles, reporting rates in (0,1], underreporting rates in [0,1), factors ≥1, and consistent transforms at every bound within rounding. All values, sources, and the case/death distinction are documented.

This is a present-state nowcast of permanent underreporting, separate from late reporting and without future forecast horizons.