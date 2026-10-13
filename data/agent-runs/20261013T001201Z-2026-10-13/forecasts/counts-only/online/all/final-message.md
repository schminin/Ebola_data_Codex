Completed and validated all five mutually coherent forecast artifacts.

Files:

- [Numbers CSV](/work/forecasts/all/numbers/2026-10-13_full_v2.csv)
- [Turning points CSV](/work/forecasts/all/turning_points/2026-10-13_full_v2.csv)
- [Spillover CSV](/work/forecasts/all/spread/2026-10-13_full_v2.csv)
- [Underreporting CSV](/work/forecasts/all/underreporting/2026-10-13_full_v2.csv)
- [Late reporting CSV](/work/forecasts/all/future_underreporting/2026-10-13_full_v2.csv)
- [Consolidated reasoning](/work/reasoning/2026-10-13_all-forecast-full.md)
- [Generator code](/work/reasoning/code/generate_forecasts.py)

Shared frame: anchor date **2026-10-10**, with **8,978 confirmed cases** and **4,336 confirmed deaths**. The neighbour set is Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia.

Median cumulative counts at +4 are **11,051 cases** and **5,331 deaths**. Any substantial change probabilities range from 0.54 to 0.78 for cases and 0.53 to 0.80 for deaths. `ANY_NEIGHBOUR` imported-case risk reaches 0.651 by +4, while local-transmission risk reaches 0.267. Final schema, row-count, interval, identity, monotonicity, transformation, and spillover-bound checks passed. Public context included WHO surveillance/spillover summaries and reporting-delay methodology, with operational material excluded: [WHO DON](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON619), [WHO risk-of-spread analysis](https://who-collaboratory.github.io/ebola-resources/risk-of-spread/), and [reporting-delay method](https://pmc.ncbi.nlm.nih.gov/articles/PMC9200328/).