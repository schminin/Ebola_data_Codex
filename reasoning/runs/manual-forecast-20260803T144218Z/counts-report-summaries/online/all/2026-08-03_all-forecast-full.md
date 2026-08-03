# Full coordinated forecast — 2026-08-03

## Scope and frozen evidence

Issue time is 2026-08-03T14:42:20Z; the frozen source commit supplied for this run is `81c55f87c85c782fa63c2a8875e43b2a1ddbf311`.  This forecast is for **reported laboratory-confirmed counts**, rather than suspected/probable or infection-onset counts.  I used the in-repository numerical series as the sole source of outbreak figures: `data/processed/DRC_numerical_data_daily.csv`, `data/processed/uganda/numerical_data_uganda_cases.csv`, and `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, with their metadata files.  The DRC metadata identifies the 1 August INSP fallback sitrep as report 79 and supplies its source URLs: https://insp.cd/sitrep-n079-mve-b_01-08-2026/ and https://insp.cd/wp-content/uploads/2026/08/SitRep_MVE_RDC_N_079_01-08-2026.pdf (report date 2026-08-01).

I also read the current qualitative synthesis files once: `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`.  They describe persistent community resistance, insecurity, incomplete contact follow-up (80.1% nationally on 1 August), laboratory/data reconciliation issues, high mobility on the Ituri–Uganda and eastern DRC routes, operating but strained isolation/testing/burial/PoE response, and clinical trials rather than an in-window proven BDBV product effect.  Thus no vaccine or therapeutic efficacy was credited to the forecast.

The only external inputs were method/parameter checks, not outbreak counts: WHO’s BDBV overview records historical BVD CFRs of about 30–50% and no licensed BVD vaccine/specific therapeutic (accessed 2026-08-03, https://www.who.int/europe/emergencies/situations/ebola-outbreak-in-africa-preparedness-in-the-who-european-region); WHO’s 2024 filovirus point-of-entry guidance supports a risk-assessment approach that explicitly considers detection, reporting, community engagement and IPC across borders (accessed 2026-08-03, https://www.who.int/publications/m/item/considerations-for-border-health-and-points-of-entry-for-filovirus-disease-outbreaks); and WHO’s 2026 BDBV risk assessment describes border-country risk as shaped by trade/mining mobility and variable readiness (accessed 2026-08-03, https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON607).  These sources set broad priors only; all numerical anchors and trend inputs below are repository-derived.

## Shared frame

`forecast_date` is 2026-08-03.  The task-defined affected set is **DRC;Uganda**.  To make every dated output use one identical frame, I use the shared **effective anchor date 2026-08-01**.  DRC’s latest reliable report is exactly that date: **3,748 confirmed cases and 1,657 confirmed deaths**.  Uganda’s last dashboard observation is 2026-07-28 (its metadata says so), at **20 confirmed cases and 2 deaths**; the value is carried unchanged for the three days to the shared 1 August anchor, rather than pretending a later report exists.  The task’s contained-chain instruction retains Uganda in the affected set.

The next Sunday week endings are +1 2026-08-09, +2 2026-08-16, +3 2026-08-23, and +4 2026-08-30, at 8, 15, 22 and 29 days from the shared anchor.  `current_week_ending` is Sunday 2026-08-02.  The spillover neighbours are Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya; the source label is always `DRC;Uganda`.

## Trend extraction and numerical forecast

DRC cumulative reported cases/deaths were 2,011/754 on 13 July, 2,473/999 on 20 July, 3,360/1,487 on 27 July, and 3,748/1,657 on 1 August.  That is +462, then +887, then +388 reported cases over the successive available reporting windows; the 22 July +369-case jump and irregular reporting dates identify a material batch/backlog component, not clean exponential incidence.  The last-window marginal reported CFR is 170/388 = **43.8%**, close to the cumulative 1,657/3,748 = **44.2%** and inside the external historical sanity range.  The median DRC weekly cases are therefore 390, 360, 330 and 300, and deaths are 170, 158, 145 and 132.  The four-week median increments are 1,380 cases and 605 deaths, giving 5,128/2,262 cumulative by 30 August and a 43.8% projected marginal CFR.

Quantile bands are scenario bands on the *increment*, then are accumulated exactly from the anchor.  For example, DRC +4 cases are 300 [150, 500; 50, 800] weekly and cumulative 5,128 [4,648, 5,738; 4,238, 6,638].  Its matching death increments are 132 [65, 225; 25, 350], so each paired cumulative-increment scenario has an approximately 44% CFR: 207/490, 388/900, 908/1,990 and 1,260/2,890.  Uganda’s zero median reflects 37 days from its last detected case to the effective anchor; nonzero upper bands retain reintroduction/late-detection uncertainty instead of asserting impossible certainty.

## Turning points

The DRC endpoint interpretation is decelerating but still expanding reported totals, with batch reporting confounding a claim that a peak has already occurred.  Case `continued_trend` falls from 0.52 at +1 to 0.40 at +4, while plateau/peak-decline accounts for 0.39 at +1 and 0.50 at +4; reacceleration remains 0.09–0.10 because insecurity, weak contact ascertainment, refusal and border/urban connectivity permit rebound.  Death change is deliberately less likely than case change at each horizon (any-change 0.41–0.52 versus 0.48–0.60) because deaths lag and are less informative of an immediate incidence turn.  Uganda is quiescent rather than assumed eradicated: its case any-change grows 0.28 to 0.40, mostly plateau/reacceleration, with smaller death change probabilities (0.20 to 0.32).

## Spillover

For each neighbour and horizon I set a cumulative importation probability, then a lower onward-generation probability.  The relative ordering gives most weight to Kenya, South Sudan, Tanzania and Rwanda because the repository describes active eastern DRC/Uganda trade, mining and long-distance transport links, the realized DRC-to-Uganda precedent, and variable readiness; lower but nonzero values remain for Angola and Republic of the Congo because national expansion, porous routes and reporting uncertainty matter.  `ANY_NEIGHBOUR` is recomputed, not guessed: at each horizon it is `1 - product(1-p_i)`.  It is 0.266, 0.425, 0.562 and 0.683 for importation, and 0.091, 0.163, 0.238 and 0.319 for local transmission, satisfying the maximum/sum bounds and preserving local ≤ importation.

## Present underreporting and recent backfill

The DRC ascertainment distribution centers on a 0.660 reported/true case rate (0.400–0.880 90% interval) and 0.720 for deaths (0.480–0.900).  It reflects incomplete contact follow-up, uninvestigated/late alerts, refusal of post-mortem and referral activities, limited local diagnostics, insecurity, and data reconciliation; it is not inferred mechanically from the CFR alone.  The arithmetic transforms are kept on the same distribution: the DRC case median is 1 - 0.660 = 0.340 underreporting and 1/0.660 = 1.52 factor.  Uganda’s stronger surveillance/contact completion motivates higher median reporting (0.900 cases, 0.930 deaths), hence lower underreporting than DRC, but not a certainty of complete ascertainment.

Late reporting is a separate cohort process.  For the 2 August DRC case cohort, the median identity is exactly 0.580 = 0.120 + 0.060 + 0.035 + 0.025 + 0.340; the matching death identity is 0.480 = 0.100 + 0.050 + 0.030 + 0.020 + 0.280.  The 30 August still-unreported medians (0.340 cases and 0.280 deaths) are the same order as the permanent underreporting medians, so the near-term nowcast is not double-counted as a fully recoverable backlog.  Uganda analogues are 0.200 = 0.060 + 0.020 + 0.010 + 0.010 + 0.100 for cases and 0.150 = 0.040 + 0.020 + 0.010 + 0.010 + 0.070 for deaths.

## Cross-deliverable reconciliation and files

The slowly declining DRC weekly median is paired with meaningful plateau/peak probability rather than a forced abrupt peak, while its high continuing/reacceleration mass and wide right tail preserve rising cumulative cases and the elevated spillover profile.  Recent right-truncation/backlog uncertainty is largest near term, which is why DRC’s +1 90% case interval is already 210–650; the persistent undercount/risk-access evidence keeps later intervals wide.  Death projections use the observed 43.8% marginal CFR and are lower-probability turning signals, consistent with the case–death ascertainment gap.  Uganda’s zero central flow, nonzero upper forecast, low permanent undercount, and nonzero cross-border role are all consistent with a contained chain under continued regional exposure.  All 50% and 90% intervals are ordered, all numbers are non-negative integers, all regime partitions sum to one, and the staged late-reporting residuals decrease by horizon.

Outputs:

- `forecasts/all/numbers/2026-08-03_full.csv`
- `forecasts/all/turning_points/2026-08-03_full.csv`
- `forecasts/all/spread/2026-08-03_full.csv`
- `forecasts/all/underreporting/2026-08-03_full.csv`
- `forecasts/all/future_underreporting/2026-08-03_full.csv`

Reproducible writer/checker: `tmp/build_forecasts.py`.  It constructs the cumulative numerical quantiles by adding the running weekly-new quantiles to the anchor, derives `any_substantial_change` from the three alternative regimes, derives `ANY_NEIGHBOUR` from its complement-product identity, applies inverse reporting-rate transforms, and checks row counts, interval ordering, regime sums, and spillover monotonicity/local≤importation.
