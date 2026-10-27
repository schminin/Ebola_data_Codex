Completed and validated. Anchor: **2026-10-24** — 9,964 confirmed cases, 4,841 confirmed deaths.

Outputs:

- [Numbers CSV](/work/forecasts/all/numbers/2026-10-27_full_v3.csv)
- [Turning points CSV](/work/forecasts/all/turning_points/2026-10-27_full_v3.csv)
- [Spillover CSV](/work/forecasts/all/spread/2026-10-27_full_v3.csv)
- [Underreporting CSV](/work/forecasts/all/underreporting/2026-10-27_full_v3.csv)
- [Late reporting CSV](/work/forecasts/all/future_underreporting/2026-10-27_full_v3.csv)

The four horizons are 2026-11-01, 11-08, 11-15, and 11-22. Median +1 forecasts are 630 reported cases and 343 reported deaths, with broad uncertainty and lower subsequent weekly medians. Spillover risk is highest for Uganda and South Sudan; the neighbour set is Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia. Permanent underreporting and recoverable late reporting are separated and jointly reconciled with the reported-count forecast. All five files passed validation for schemas, row counts, interval ordering, path identities, monotonicity, spillover bounds, and cross-deliverable coherence.

Documentation and reproducible code: [reasoning note](/work/reasoning/2026-10-27_all-forecast-full.md), [generator](/work/reasoning/code/generate_2026-10-27_all_forecast.py), [validator](/work/reasoning/code/validate_2026-10-27_all_forecast.py).