Written: [forecasts/underreporting/2026-10-20_full.csv](/work/forecasts/underreporting/2026-10-20_full.csv), with [reasoning and reproducible method](/work/reasoning/2026-10-20_underreporting-full.md).

Anchor: **18 October 2026 — 9,552 confirmed cases and 4,602 confirmed deaths**.

| Metric | Median never-reported share | Median factor (90% interval) |
|---|---:|---:|
| Cases | 52.5% | **2.10 (1.22–5.78)** |
| Deaths | 36.3% | **1.57 (1.10–4.18)** |

Higher central case underreporting follows the observed CFR relative to the historical benchmark, allowing for fatal outcomes not yet occurring. Community deaths, access barriers and contact-follow-up gaps support broad uncertainty about both metrics ([WHO](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON618)). Absolute completeness remains assumption-dependent; this estimates permanent omissions through the anchor, separately from reporting delay and future counts.

**Validation passed:** six rows, exact header, ordered quantiles, coherent transforms within rounding, reporting rates in `(0,1]`, underreporting rates in `[0,1)`, and factors `≥1`. Every value reproduces from code, with sources and case/death differences documented.