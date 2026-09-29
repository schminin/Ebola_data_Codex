Completed: [CSV](/work/forecasts/underreporting/2026-09-29_full_v2.csv) and [reasoning](/work/reasoning/2026-09-29_underreporting-full.md) (with [reproducible code](/work/reasoning/code/underreporting_nowcast_2026-09-29.py)).

Anchor: 2026-09-26 — 8,067 confirmed cases and 3,901 confirmed deaths.

Median underreporting factors (90% interval):

- Cases: 3.85× (2.27–8.70); median underreporting share 74.0%.
- Deaths: 2.44× (1.47–5.88); median underreporting share 59.0%.

The main case driver is the WHO’s 3–4× surveillance-adjusted epidemic-size assessment, reinforced by incomplete contact reach, access constraints, and weak community reporting. Death capture is estimated higher because deaths are relatively more visible, but documented community-death assessment gaps preserve a wide uncertainty tail. [WHO IHR Committee report](https://www.who.int/news/item/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo---meeting-report) and [CDC historical CFR benchmark](https://www.cdc.gov/mmwr/volumes/75/wr/mm7522e2.htm) are cited in the reasoning.

All requested checks passed: exact header, six rows, ordered intervals, valid domains, and exact unrounded complement/inverse transforms.