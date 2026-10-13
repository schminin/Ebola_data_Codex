Completed the final v2 forecast set. Anchor: **2026-10-10** — 8,978 confirmed cases and 4,336 confirmed deaths. Horizons: 2026-10-18, 10-25, 11-01, 11-08.

- [Numbers CSV](/work/forecasts/all/numbers/2026-10-13_full_v2.csv)
- [Turning points CSV](/work/forecasts/all/turning_points/2026-10-13_full_v2.csv)
- [Spillover CSV](/work/forecasts/all/spread/2026-10-13_full_v2.csv)
- [Underreporting CSV](/work/forecasts/all/underreporting/2026-10-13_full_v2.csv)
- [Late reporting CSV](/work/forecasts/all/future_underreporting/2026-10-13_full_v2.csv)

Median +1 increments are 555 cases and 267 deaths; +4 cumulative medians are 10,960 cases and 5,299 deaths. By +4, substantial-dynamics-change probabilities are 0.91 for cases and 0.92 for deaths. `ANY_NEIGHBOUR` +4 risk is 0.414 for imported cases and 0.141 for local transmission. Median reporting rates are 0.328 for cases and 0.265 for deaths, with current-week delayed-report fractions of 0.201 and 0.224. All five outputs are mutually coherent and passed validation (16/40/80/6/18 rows).

Neighbour set: Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, Zambia.

Reasoning and reproducibility: [forecast reasoning](/work/reasoning/2026-10-13_all-forecast-full_v2.md), [generator](/work/reasoning/code/generate_all_forecasts.py), [validator](/work/reasoning/code/validate_all_forecasts.py). High-level context used WHO outbreak summaries and CDC nowcasting guidance ([WHO](https://www.who.int/emergencies/situations/ebola-outbreak---drc-2026), [CDC](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html)).