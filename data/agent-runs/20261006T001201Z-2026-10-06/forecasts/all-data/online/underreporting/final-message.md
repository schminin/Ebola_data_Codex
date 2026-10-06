Completed: [forecast CSV](/work/forecasts/underreporting/2026-10-06_full.csv), with [reasoning](/work/reasoning/2026-10-06_underreporting-full.md) and [reproducibility code](/work/reasoning/code/underreporting_nowcast_2026-10-06.py).

- Anchor: 2026-10-02 — 8,442 confirmed cases and 4,080 confirmed deaths.
- Cases: median underreporting factor 4.00 (90% interval 2.33–9.52), corresponding to 75.0% never reported.
- Deaths: median factor 2.56 (1.50–6.67), corresponding to 61.0% never reported.

The dominant case drivers are WHO’s 3–4-fold under-ascertainment assessment and newly worsened contact follow-up, community reporting, access, and resistance indicators. Death capture is estimated to be higher because fatal outcomes are relatively more visible, but community deaths and burial-coverage gaps keep death underreporting substantial ([WHO](https://www.who.int/news/item/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo---meeting-report), [CDC](https://www.cdc.gov/mmwr/volumes/75/wr/mm7535e1.htm)). This is permanent under-ascertainment through the anchor, excluding reports that merely arrive late.

All self-checks passed: exact header, six rows, valid domains, ordered quantiles, and consistent complement/inverse transforms within required rounding.