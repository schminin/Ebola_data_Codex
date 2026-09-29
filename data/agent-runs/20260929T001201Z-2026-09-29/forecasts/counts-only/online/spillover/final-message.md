Created and validated:

- CSV: [forecasts/spread/2026-09-29_full.csv](/work/forecasts/spread/2026-09-29_full.csv)
- Reasoning: [2026-09-29_spread-forecast-full.md](/work/reasoning/2026-09-29_spread-forecast-full.md)

Neighbour set: Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, Zambia.

Anchor: **2026-09-26 — 8,067 confirmed cases; 3,901 deaths.**

Highest +4 `imported_case` probabilities:

- Uganda: **0.420**
- South Sudan: **0.405**
- Central African Republic: **0.347**

The forecast uses a reproducible rare-event hazard model driven by the latest DRC reporting trend, explicit country risk weights, Uganda’s realized importation precedent, and WHO regional-risk context. The CSV contains 80 rows and passes bounds, monotonicity, local≤imported, aggregate, and exact-header checks.