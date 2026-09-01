# Bundibugyo Ebola forecast — 2026-09-01

## Scope and frame

This is a population-level forecast of **reported confirmed counts**, reporting completeness and reporting delay. It contains no operational biological, clinical, laboratory, or response instructions. Forecast date is 2026-09-01. The common anchor is the most recent reliable weekly external situation-report date, Sunday 2026-08-23; forecast week endings are Sundays 2026-09-06, 13, 20 and 27 (14, 21, 28 and 35 days after anchor). For the delay nowcast, the latest completed reporting week ends 2026-08-30.

Affected countries are Democratic Republic of the Congo (DRC) and Uganda. The spillover set is the specified Step-2 land-border set excluding those affected countries. Medically evacuated cases are excluded from country incidence.

## Evidence and anchors

* WHO AFRO, [Weekly External Situation Report 15, data as of 23 August 2026](https://www.afro.who.int/countries/democratic-republic-congo/publication/ebola-bundibugyo-virus-disease-outbreak-democratic?form=FUNKUKTZPCK), reports DRC 5,584 confirmed cases and 2,680 deaths, with 563 cases and 302 deaths since the preceding report; it describes sustained transmission, high mortality, heterogeneous hotspot dynamics, and expansion to 57 health zones in six provinces. These are the DRC anchors.
* WHO, [Disease Outbreak News, 17 July 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON613), reports Uganda's 20 confirmed cases and two deaths, with no new cases since 21 June, and describes the chain as epidemiologically linked to DRC importation. No later accessible weekly report documented a change, so the Uganda anchor remains 20/2 and uncertainty grows rather than treating a missing update as zero incidence.
* WHO's [rapid risk assessment (6 June 2026)](https://cdn.who.int/media/docs/default-source/_sage-2026/who-rapid-risk-assessment-ebola-bundibugyo-virus-disease--democratic-republic-of-the-congo--uganda--and-countries-with-land-borders-adjoining-countries-with-documented-bdbv-detection-v3.pdf) rates DRC very high, Uganda and land-border countries high, cites cross-border mobility/trade/mining and variable readiness, and notes strengthened neighbour surveillance and points-of-entry measures. It supports the structural spillover prior and its wide uncertainty; it does not supply country-specific four-week probabilities.

## Methods

Numbers: DRC weekly reported cases continue near the latest 563-per-week level with modest median acceleration (570 to 610), but with broad asymmetric bands for heterogeneous transmission and surveillance/backlog effects. Death medians lag cases and use a recent reported death-to-case relationship of about 0.5–0.55, with broader late-horizon uncertainty. Cumulative quantiles equal the anchor plus independently accumulated weekly-increment quantiles, so all cumulative lower bounds remain at or above the anchor. Uganda medians remain zero for weekly incidence but retain increasing non-zero upper bounds because the chain is contained, not closed.

Turning points: regimes classify the **net endpoint** change, not any transient extrema. DRC's expansion gives reacceleration material probability, while heterogeneity and reporting artifacts support plateau/decline mass. Uganda has more continued contained-chain and plateau probability, but a growing reacceleration tail. At every country/horizon, death `any_substantial_change` is no greater than the corresponding case probability; `any_substantial_change` is exactly the sum of the three non-continuation regimes.

Spillover: country probabilities are structural priors conditioned on active DRC transmission, the realised DRC-to-Uganda importation precedent, corridor proximity to the eastern/northern transmission footprint, and reported cross-border preparedness. `local_transmission` is below `imported_case`; both are cumulative and strictly increase. `ANY_NEIGHBOUR` is computed as `1 - product(1 - p_i)` separately for each event/horizon.

Underreporting: DRC case reporting-rate intervals allow for the surveillance/backlog signals noted by WHO and heterogeneity/access constraints; deaths are assigned somewhat higher reporting completeness. Uganda reporting completeness is higher (and underreporting lower) given the compact, linked chain and enhanced surveillance, but remains below certainty. Underreporting rates and factors are exact monotone transforms of the same reporting-rate quantiles.

Late reporting: this is recoverable delay for the 2026-08-30 reporting-week cohort, deliberately distinct from permanent undercount. For each quantile, `unreported_this_week` equals the four incremental `late_report_fraction` values plus the +4 residual; residuals decline by horizon. DRC delay is wider than Uganda's, and cases are more right-truncated than deaths.

## Consistency checks

* Expected row counts: numbers 32, turning points 80, spread 80, underreporting 12, late-reporting 36.
* All shared anchor/date fields use 2026-08-23 and the same four Sunday horizons; all numeric intervals obey `lo90 <= lo50 <= median <= hi50 <= hi90`.
* Counts are non-negative integers. Spread probabilities are interior, local is below importation, and ANY_NEIGHBOUR was product-aggregated. Fractions/rates are bounded and all stated identities were constructed quantile-by-quantile.
