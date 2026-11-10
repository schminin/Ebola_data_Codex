Completed:

- CSV: [2026-11-10_full.csv](/work/forecasts/underreporting/2026-11-10_full.csv)
- Reasoning: [2026-11-10_underreporting-full.md](/work/reasoning/2026-11-10_underreporting-full.md)
- Reproducible code: [underreporting_nowcast_2026-11-10.py](/work/reasoning/code/underreporting_nowcast_2026-11-10.py)

Anchor: **7 November 2026 — 10,920 confirmed cases and 5,323 confirmed deaths**.

- Cases: median underreporting factor **2.43** (90% interval **1.50–4.39**).
- Deaths: median underreporting factor **2.18** (90% interval **1.45–4.03**).

The dominant drivers are model-based estimates of persistent case under-detection, below-target contact follow-up, incomplete contact listing, and disrupted access and surveillance ([WHO outbreak-size synthesis](https://who-collaboratory.github.io/ebola-resources/outbreak-size/), [WHO 6 November update](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON625)). Deaths are estimated as somewhat better reported than cases, but the high community-death share and missed death ascertainment keep death underreporting substantial. This is a permanent-underreporting nowcast, distinct from reporting delay and from any future-count forecast.

All self-checks passed: exact header, six rows, ordered bounds, valid ranges, and complementary/reciprocal transforms at every quantile.