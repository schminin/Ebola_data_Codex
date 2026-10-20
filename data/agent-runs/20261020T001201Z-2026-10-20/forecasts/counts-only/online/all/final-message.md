Completed the coherent forecast set.

- [Numbers CSV](/work/forecasts/all/numbers/2026-10-20_full_v2.csv)
- [Turning points CSV](/work/forecasts/all/turning_points/2026-10-20_full_v2.csv)
- [Spillover CSV](/work/forecasts/all/spread/2026-10-20_full_v2.csv)
- [Underreporting CSV](/work/forecasts/all/underreporting/2026-10-20_full_v2.csv)
- [Late reporting CSV](/work/forecasts/all/future_underreporting/2026-10-20_full_v2.csv)
- [Reasoning](/work/reasoning/2026-10-20_all-forecast-full.md)
- [Reproducibility code](/work/reasoning/code/generate_forecasts.py)

Anchor: **2026-10-18** — 9,552 confirmed cases and 4,602 confirmed deaths. Neighbours: Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia.

The +1 medians are 620 reported cases and 259 reported deaths; +4 medians are 527 and 230. By +4, `ANY_NEIGHBOUR` spillover probabilities are 0.686 for imported cases and 0.287 for local transmission. Present-state median underreporting rates are 0.552 for cases and 0.299 for deaths, while late reporting is modelled separately. All five outputs share the same anchor, horizons, seeded trajectories, and reconciliation logic, and validation passed all requested row-count, schema, ordering, monotonicity, identity, and probability checks.

High-level context used WHO outbreak information, WHO spillover-risk analysis, and published reporting-delay methodology ([WHO](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON619), [risk analysis](https://who-collaboratory.github.io/ebola-resources/risk-of-spread/), [delay-method paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC9200328/)).