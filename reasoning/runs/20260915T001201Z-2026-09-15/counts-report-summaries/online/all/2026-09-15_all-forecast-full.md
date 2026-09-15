# 2026-09-15 consolidated full forecast — Bundibugyo Ebola outbreak

This non-actionable population-level forecast set estimates reported confirmed counts, endpoint regime probabilities, cross-border seeding probabilities, present-state ascertainment, and recoverable reporting delay. It excludes operational biological and clinical details. The five artifacts were generated in one coherent pass using the shared frame below.

## Run and sources

- Forecast date: **2026-09-15**; shared issue time: **2026-09-15T00:49:06Z**; frozen source commit: **5f29e89228320ed3229b0a017fb1fe86389ee8e5**; task `all`; online; counts-report-summaries.
- Outbreak data: [DRC daily numerical series](../data/processed/DRC_numerical_data_daily.csv) and [metadata](../data/processed/DRC_numerical_data_daily_metadata.json); Uganda [case series](../data/processed/uganda/numerical_data_uganda_cases.csv), [numerical snapshot](../data/processed/uganda/numerical_data_uganda_numerical_values.csv), and [metadata](../data/processed/uganda/numerical_data_uganda_metadata.json).
- Qualitative evidence: [context](../data/context-summaries/context_summary.json), [spread](../data/spread-summaries/spread_summary.json), [NPI](../data/npi-summaries/npi_summary.json), and [pharma](../data/pharma-summaries/pharma_summary.json). The prior was used only for calibration: [2026-09-08 reasoning](2026-09-08_all-forecast-full.md) and `prior_forecasts/`.
- The latest DRC row is 2026-09-12: 7,200 confirmed cases and 3,475 confirmed deaths. Its metadata identifies INSP situation report [web page](https://insp.cd/sitrep-n121-mvebdb-12-09-2026/) and [PDF](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_121_12_09_2026.pdf), publication trail 2026-09-13.
- Uganda’s latest repository snapshot is 2026-07-28: 20 confirmed cases, 2 deaths, and 3,525 persons tested. No current Uganda number was reconstructed from the web; the 49-day observation gap is represented as uncertainty.
- Method context was bounded to safe, high-level epidemiology: reporting-delay adjustment was informed by [Soci et al. 2019, *Epidemics*](https://www.sciencedirect.com/science/article/pii/S175543651830166X), accessed 2026-09-15; population mobility/spatial seeding by [Gomes et al. 2014](https://pubmed.ncbi.nlm.nih.gov/25642360/) and [Gonzalez et al. 2023](https://pubmed.ncbi.nlm.nih.gov/38196653/), accessed 2026-09-15. These web sources supplied method choices only, not outbreak counts.

## Shared frame

Affected countries are **DRC and Uganda**. Anchors: DRC = **7,200 cases / 3,475 deaths on 2026-09-12**; Uganda = **20 cases / 2 deaths on 2026-07-28**. Reporting weeks end on Sunday. The current cohort ends **2026-09-13**. Forecast week endings are **2026-09-20, 2026-09-27, 2026-10-04, 2026-10-11**, with days from anchor respectively DRC **8, 15, 22, 29** and Uganda **54, 61, 68, 75**. Every shared-frame field is identical across the CSVs that carry it. Neighbours are **Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya**; spillover source countries are always `DRC;Uganda`.

## Numbers

Output: [`forecasts/all/numbers/2026-09-15_full.csv`](../forecasts/all/numbers/2026-09-15_full.csv). The DRC latest seven-day changes through 2026-09-12 are 596 cases (7,200−6,604) and 300 deaths (3,475−3,175); 7-day cumulative ratios are 1.090 and 1.095, crude doubling times about 55 and 52 days. These are reporting-stream proxies, not formal Rt estimates; the summaries warn that reporting delay and retrospective reconciliation affect the latest trend. The DRC central weekly-new path is **620, 610, 600, 590** cases and **300, 295, 290, 285** deaths. Cumulative medians are cases **7,820, 8,430, 9,030, 9,620** and deaths **3,775, 4,070, 4,360, 4,645**, calculated as anchor plus the running sum of weekly-new medians. The central death/case ratios are 0.484, 0.484, 0.483, 0.483, consistent with the anchor ratio 3,475/7,200 = 0.483. Intervals widen by horizon and remain non-negative; Uganda’s one-case-per-week baseline and wide upper bands reflect its stale snapshot rather than evidence of zero transmission.

## Turning points

Output: [`forecasts/all/turning_points/2026-09-15_full.csv`](../forecasts/all/turning_points/2026-09-15_full.csv). Regimes are endpoint classifications: continued trend, reacceleration, plateau, and peak decline; a rise followed by a fall is classified by its endpoint. DRC case any-change probabilities are **0.58, 0.61, 0.64, 0.67** over +1..+4, mostly plateau/peak-decline with low reacceleration. DRC death any-change probabilities are **0.49, 0.52, 0.54, 0.57**, no greater than cases because deaths lag and are smoother. Uganda case any-change is **0.56, 0.59, 0.62, 0.64** and death any-change **0.44, 0.47, 0.50, 0.53**; stale data keeps all regimes interior. Each four-regime sum is 1.00 and any-change is the sum of the three non-trend regimes.

## Spillover

Output: [`forecasts/all/spread/2026-09-15_full.csv`](../forecasts/all/spread/2026-09-15_full.csv). These are cumulative probabilities of at least one confirmed imported case or onward local generation by each horizon. The ranking is a structural prior weighted by active burden, the realized DRC-to-Uganda precedent in the repository, border proximity/movement corridors, and destination preparedness/control uncertainty. At +4, imported-case probabilities are Republic of the Congo **0.031**, Central African Republic **0.062**, South Sudan **0.104**, Rwanda **0.090**, Burundi **0.074**, Tanzania **0.082**, Zambia **0.025**, Angola **0.019**, and Kenya **0.110**; the product-complement aggregate is **0.464**. Local transmission ranges from 0.008 to 0.050 by neighbour and the aggregate is **0.230**. Aggregates satisfy max≤ANY≤sum at every horizon, and local≤imported.

## Underreporting

Output: [`forecasts/all/underreporting/2026-09-15_full.csv`](../forecasts/all/underreporting/2026-09-15_full.csv). One reporting-rate distribution is carried through reporting rate, complement, and reciprocal. DRC medians: cases reporting rate **0.500**, underreporting rate **0.500**, factor **2.00**; deaths **0.620**, **0.380**, **1.61**. Uganda medians: cases **0.780**, **0.220**, **1.28**; deaths **0.840**, **0.160**, **1.19**. The lower DRC completeness reflects delayed detection, reconciliation, incomplete follow-up and access/health-system constraints in the summaries. Uganda’s higher nominal completeness is qualified by the stale feed. Intervals are wide, coherent transforms, and no reporting rate is 1.000.

## Recent-week late reporting

Output: [`forecasts/all/future_underreporting/2026-09-15_full.csv`](../forecasts/all/future_underreporting/2026-09-15_full.csv). The current cohort is the week ending **2026-09-13**. DRC is observed through 2026-09-12, so at least the final calendar day and reporting/harmonisation delay are right-truncated. Uganda has no repository observations near the cohort, so its delay interval is wider. Median currently unreported fractions are DRC **0.680 cases / 0.700 deaths** and Uganda **0.650 / 0.600**. Median incremental backfill is DRC cases **0.080, 0.050, 0.030, 0.020**, deaths **0.100, 0.060, 0.040, 0.020**; Uganda cases and deaths **0.120, 0.080, 0.050, 0.030**. The +4 residuals are DRC **0.500 / 0.480** and Uganda **0.370 / 0.320**. In every displayed quantile, unreported = the four incremental backfills + the +4 residual, and residuals are non-increasing. This keeps recoverable delay distinct from permanent undercount.

## Cross-deliverable reconciliation

1. **Numbers ↔ turning points:** DRC weekly medians are high with gentle deceleration, so continued trend remains substantial while plateau/peak-decline rise; reacceleration stays low. Uganda’s flat median is paired with stale-feed uncertainty.
2. **Numbers ↔ underreporting:** wider DRC ascertainment uncertainty appears in wider count bands; deaths follow a lag-compatible central CFR path.
3. **Late reporting ↔ underreporting:** +4 residual delay is same-order or above permanent underreporting, avoiding double counting.
4. **Late reporting ↔ numbers:** large current unreported fractions widen near-term bands and make the latest apparent dip non-decisive.
5. **Spillover ↔ rest:** the same DRC/Uganda source set, anchors, hotspot read, and mobility-informed border ranking are used throughout. No pharmaceutical-driven decline is assumed in-window.

## Self-check

Generator: [`tmp/generate_all_forecast.py`](../tmp/generate_all_forecast.py). Row counts are numbers 32 (16/country), turning points 80 (40/country), spillover 80 (8/neighbour plus 8 aggregate), underreporting 12 (6/country), and late reporting 36 (18/country). A separate audit checked interval ordering, count non-negativity/integer formatting, cumulative anchor-plus-running-sum arithmetic, broad CFR coherence, regime sums and death≤case change, spillover monotonicity/local≤imported/aggregate bounds, underreporting transforms and Uganda≤DRC underreporting, and late-report identities/residual monotonicity. The five artifacts are mutually coherent.
