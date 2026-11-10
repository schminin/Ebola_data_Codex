Saved [CSV](/work/forecasts/underreporting/2026-11-10_full.csv), [reasoning](/work/reasoning/2026-11-10_underreporting-full.md), and [reproducible code](/work/reasoning/code/underreporting_nowcast_2026-11-10.py).

**Anchor: 7 November 2026 — 10,920 confirmed cases and 5,323 confirmed deaths.**

| Metric | Median never-reported share | Median factor (90% interval) |
|---|---:|---:|
| Cases | 52.7% | **2.11× (1.22–5.80)** |
| Deaths | 36.2% | **1.57× (1.10–4.18)** |

The elevated confirmed CFR relative to assumed true symptomatic fatality drives lower estimated case completeness. Community deaths and contact-follow-up gaps support broad uncertainty, while absolute death completeness remains assumption-dependent. [WHO, 23 October](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON622); [ECDC, 9 November](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-09). This estimates permanent nonconfirmation through the anchor, separately from reporting delay and future counts.

All checks passed: six rows, exact header, valid ranges, ordered quantiles, and coherent transforms within rounding. The reasoning documents case/death differences, prior comparison, repository count provenance, and dated web citations; all 114 numeric values trace to the code.