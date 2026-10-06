Created:

- [CSV forecast](/work/forecasts/spread/2026-10-06_full.csv)
- [Reasoning](/work/reasoning/2026-10-06_spread-forecast-full.md)
- [Generation/validation code](/work/reasoning/code/generate_2026-10-06_spillover.py)

Neighbour set: Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, Zambia, plus `ANY_NEIGHBOUR`.

Anchor: **2026-10-02** — 8,442 confirmed cases and 4,080 confirmed deaths.

Highest +4 `imported_case` probabilities:

- South Sudan: **0.398**
- Uganda: **0.367**
- Rwanda: **0.250** (tied with Central African Republic)

The model weights active northern/eastern DRC transmission, border proximity, movement corridors, Uganda’s realized importation precedent, and countervailing preparedness. WHO’s latest public assessment describes land-border risk as high, with Dungu’s expansion increasing cross-border concern. All 80 rows passed bounds, monotonicity, local-transmission ordering, and aggregate checks.