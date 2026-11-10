Written and validated: [CSV](/work/forecasts/future_underreporting/2026-11-10_full.csv), [reasoning](/work/reasoning/2026-11-10_future-underreporting-full.md), and [reproducible code](/work/reasoning/code/build_future_underreporting_2026-11-10.py).

Target week: **2–8 November 2026**. Anchor: **7 November**, with **10,920 cumulative confirmed cases and 5,323 deaths**.

All values below are cohort fractions:

| Metric | Unreported at week-end, median [90% interval] | Incremental late reports, weeks +1 / +2 / +3 / +4 | Still missing after +4 |
|---|---|---|---|
| Cases | **0.285 [0.122, 0.535]** | 0.118 / 0.050 / 0.020 / 0.009 | 0.066 |
| Deaths | **0.375 [0.178, 0.624]** | 0.146 / 0.078 / 0.042 / 0.020 | 0.058 |

About **64% of initially missing case reports and 65% of death reports** arrive within two additional weeks under the model.

Recent reporting increments show no dominant surge, but the missing Sunday endpoint and absence of occurrence/report linkage prevent direct delay estimation. Estimates therefore retain the prior’s uncertain delay assumptions, with separate death-attribution dynamics and faster/slower sensitivity analyses. This is a reporting-delay/backfill nowcast among **eventually reported events**, excluding never-reported cases and deaths; it is not a four-week count forecast.

All 18 rows passed regeneration, interval-ordering, bounds, monotonicity, and pathwise accounting checks.