Completed and validated all five forecast artifacts.

- [Numbers CSV](/work/forecasts/all/numbers/2026-10-27_full.csv)
- [Turning-points CSV](/work/forecasts/all/turning_points/2026-10-27_full.csv)
- [Spillover CSV](/work/forecasts/all/spread/2026-10-27_full.csv)
- [Underreporting CSV](/work/forecasts/all/underreporting/2026-10-27_full.csv)
- [Late-reporting CSV](/work/forecasts/all/future_underreporting/2026-10-27_full.csv)
- [Reasoning and sources](/work/reasoning/2026-10-27_all-forecast-full.md)
- [Reproducible build and validation code](/work/reasoning/code/build_2026-10-27_forecasts.py)

The common anchor is 21 October 2026: 9,765 confirmed cases and 4,727 confirmed deaths, from the national INSP-series update published 24 October. The model reflects sustained, geographically broad DRC reporting documented by WHO, with uncertainty explicitly spanning decline, plateau, continued movement, and reacceleration scenarios. [WHO’s 23 October update](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON622) supports the high, widespread source state; [Uganda’s 25 October update](https://mediacentre.go.ug/press-room/health-minister-updates-public-on-progress-in-national-ebola-preparedness-and-response-efforts) informs the spillover precedent and preparedness adjustment. Spillover covers Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, Zambia, plus `ANY_NEIGHBOUR`. All row counts, interval ordering, reconciliation identities, shared-frame fields, and spillover constraints passed validation; the five outputs are mutually coherent.