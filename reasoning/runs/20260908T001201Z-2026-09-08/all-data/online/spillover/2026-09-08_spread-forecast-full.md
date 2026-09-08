# BDBV cross-border spillover forecast — 2026-09-08

## Scope and interpretation

This is a four-week, population-level forecast for countries neighbouring the two affected source countries. It estimates the probability that an event is observed and officially confirmed in the neighbour by each Sunday horizon. It is not an estimate of undetected infection prevalence and it is not a forecast for DRC or Uganda as target rows.

`imported_case` means at least one officially confirmed BDBV case detected in the neighbour by the horizon. `local_transmission` means sustained local transmission (at least one onward generation beyond an imported case) established by the horizon. The latter is separately elicited below the importation probability because an introduction may be isolated or detected before onward spread.

Forecast date: **2026-09-08 (UTC)**. Source countries: **DRC;Uganda**.

## Anchor and horizons

The anchor is **2026-09-05**, the newest reliable observation in the processed DRC numerical series and the date of INSP Situation Report No. 114's underlying report. The DRC series at that date records **6,604 cumulative confirmed cases, 3,175 cumulative confirmed deaths, 1,548 cumulative recovered cases, and 851 suspected cases in isolation**. The DRC series increased by **504 cumulative confirmed cases over 2026-08-30 through 2026-09-05**. These figures are used only as source-country pressure indicators; no DRC or Uganda row is a forecast target.

The Uganda numerical files end on **2026-07-28**, recording **20 cumulative confirmed cases, 2 deaths, 15 imported cases, and 5 local cases**. The repository's spread summary records Uganda's outbreak as ended on 2026-07-28, with no new case after 2026-06-22 in the cited Africa CDC history. I did not reconstruct newer Uganda numbers from the internet.

The next Sunday reporting week-endings on or after the forecast date are:

| horizon | horizon date | days from anchor |
|---|---:|---:|
| +1 | 2026-09-13 | 8 |
| +2 | 2026-09-20 | 15 |
| +3 | 2026-09-27 | 22 |
| +4 | 2026-10-04 | 29 |

The horizon probabilities in the CSV are cumulative through the end of the listed Sunday.

## Evidence and sources

All outbreak values and current source-country statuses used for this forecast trace to the frozen repository, not to online current-outbreak figures.

### In-repository outbreak and surveillance evidence

- [DRC numerical series](../data/processed/DRC_numerical_data_daily.csv) and [its provenance metadata](../data/processed/DRC_numerical_data_daily_metadata.json), latest observation 2026-09-05. The metadata records the latest INSP source post [SitRep No. 114](https://insp.cd/sitrep-n114-mvebdb-06-09-2026/) and PDF [SitRep_MVEBDB_114_05_09_2026.pdf](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_114_05_09_2026.pdf).
- [Uganda case series](../data/processed/uganda/numerical_data_uganda_cases.csv), [Uganda numerical values](../data/processed/uganda/numerical_data_uganda_numerical_values.csv), and [Uganda metadata](../data/processed/uganda/numerical_data_uganda_metadata.json), latest numerical observation 2026-07-28.
- [Spread summary](../data/spread-summaries/spread_summary.json) and [context summary](../data/context-summaries/context_summary.json), screened through 2026-09-08. They record active DRC transmission through 2026-09-05 in Ituri, North Kivu and Haut-Uele, active Tshopo transmission through 2026-09-02, Uganda's ended outbreak, the realized DRC-to-Uganda importation episode, and continuing gaps in cross-border surveillance.
- [Cross-border passenger data](../data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv) and [source metadata](../data/raw/bdbv2026_mobility_data/data/cross-border-movements/metadata.yaml), dated/retrieved 2026-05-18. The file reports passenger observations entering Uganda through seven DRC-linked points of entry; it is treated as a directional connectivity signal, not a complete regional denominator. The seven displayed weekly means sum to 30,500, and the source table is not used as a calibrated infection-flow rate.
- [Flowminder short-trip metadata](../data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/metadata.yaml), dated/retrieved 2026-06-08; [Flowminder inter-zone metadata](../data/raw/bdbv2026_mobility_data/data/flowminder/metadata.yaml), dated/retrieved 2026-07-14; and [mobility README](../data/processed/README_bdbv2026_mobility_data.md). These support the qualitative assessment of Ituri/North Kivu movement, mining, displacement and transport corridors. They are partial, use different temporal windows and do not supply comparable country-to-country denominators for all nine targets.
- [Prior forecast solution](../prior_forecasts/spread/2026-09-01_full.csv) and [prior reasoning](2026-09-01_spread-forecast-full.md) were used only for comparison and calibration. Their probabilities were not copied as current output.

The source-table observation is deliberately not used in the model beyond connectivity ranking: the seven weekly means are 4,150 + 1,846 + 3,137 + 3,964 + 919 + 9,158 + 7,326 = **30,500** passengers, and the corresponding mean daily values sum to 4,357. The source is a DRC-to-Uganda point-of-entry snapshot, not a risk multiplier.

### Bounded external method/context references

Only high-level public-health and forecasting context was used; operational biological and clinical material was excluded.

- [WHO Rapid Risk Assessment v3](https://www.who.int/publications/m/item/who-rapid-risk-assessment-ebola-disease-caused-by-bundibugyo-virus--democratic-republic-of-the-congo--uganda-and-countries-with-land-borders-adjoining-countries-with-documented-bdbv-detection-v3), dated **2026-06-09**, supports the regional framing that countries sharing borders with documented BDBV faced elevated risk in the setting of mobility, trade/mining links and variable readiness.
- [WHO Disease Outbreak News DON614](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON614), dated **2026-08-01**, supports the high-level interpretation that DRC transmission was sustained and geographically expanding, mobility and cross-border movement complicated control, and Uganda remained at risk of reintroduction. It is not used for the CSV's current numerical values.
- [ECDC threat assessment](https://www.ecdc.europa.eu/en/publications-data/threat-assessment-brief-ebola-disease-outbreak-caused-bundibugyo-virus-democratic), dated **2026-05-21**, is used as a public-health precedent for separating importation risk from the probability of sustained onward spread after detection and response.
- [BVDOutbreakSize](https://github.com/epiforecasts/BVDOutbreakSize), accessed **2026-09-01** in the prior run, is a high-level modelling reference for renewal-process thinking, ascertainment/reporting delays and observed exports. No fitted values or operational details were reused.

## Derived neighbour set and exclusions

The target set is the union of the land-border neighbours of DRC and Uganda, excluding the affected source countries themselves:

**Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya.**

DRC and Uganda never appear as `neighbour_country` rows because they are the sources of spillover. France and Germany are excluded because the repository describes their cases as travel/medical-evacuation detections without land-border adjacency to either source. No other countries were added.

## Forecast method

This is an elicited rare-event cumulative probability model, not a fitted country-level transmission model. The repository does not contain a comparable current country-to-country infection-flow denominator for all nine targets. I assigned each neighbour a four-week importation level from four dimensions:

1. proximity to currently active DRC border-facing transmission;
2. documented movement/importation precedent and the partial point-of-entry/mobility evidence;
3. structural connectivity through cross-border trade, mining, displacement and transport corridors; and
4. countervailing border surveillance, preparedness and the possibility that incomplete reporting changes observed-event probabilities.

Where no country-specific movement observation exists, the relative ordering is explicitly a **structural prior**, based on border geography and regional connectivity rather than a measured flow. Cumulative values were elicited at +4 and interpolated to +1…+3 while preserving monotonicity. Values are rounded to two decimals only in the CSV. `local_transmission` is separately elicited, always no greater than `imported_case`, and reflects the chance that an introduction has an onward generation established and observed by the horizon.

The deterministic model script is [tmp/spillover_model.py](../tmp/spillover_model.py). It writes the versioned CSV and computes the aggregate rows.

## Per-neighbour driver assessment

The sequences below are cumulative probabilities at +1, +2, +3, +4. `I` is `imported_case`; `L` is `local_transmission`.

| neighbour | I (+1,+2,+3,+4) | L (+1,+2,+3,+4) | driver assessment |
|---|---|---|---|
| South Sudan | 0.15, 0.29, 0.41, **0.51** | 0.04, 0.09, 0.15, 0.21 | Highest risk. Repository summaries explicitly identify the Ituri interface with South Sudan and Uganda as a movement/export concern; Ituri remains the epicentre with confirmed cases through 2026-09-05, while Haut-Uele and Bas-Uele add active northern transmission and weak follow-up/PoE reporting. This combination supports the top importation level. Local establishment remains below importation because country-specific readiness and observed onward transmission in South Sudan are not quantified. |
| Rwanda | 0.10, 0.19, 0.28, **0.36** | 0.03, 0.07, 0.12, 0.17 | High eastern-border risk. North Kivu remained active through 2026-09-05, with late-August/early-September spread and a new Kayna health zone recorded on 2026-09-04; the DRC–Rwanda corridor is a strong structural connectivity prior. No current Rwanda import is documented in the repository, and the target-specific flow denominator is absent, so the estimate remains below South Sudan. |
| Tanzania | 0.08, 0.15, 0.22, **0.30** | 0.02, 0.05, 0.08, 0.12 | Elevated structural risk from the DRC/Tanzania and Uganda/Tanzania interfaces and the wider eastern transport network. South Kivu's episode is ended in the repository, and there is no realized BDBV import into Tanzania, so this is below the two highest-risk eastern/northern interfaces. |
| Burundi | 0.06, 0.12, 0.18, **0.24** | 0.02, 0.04, 0.06, 0.10 | DRC eastern-border connectivity creates importation opportunity, but South Kivu has no recent sustained activity and no Burundi importation is documented. Moderate importation and lower onward-spread levels reflect those counterweights. |
| Kenya | 0.04, 0.08, 0.12, **0.16** | 0.01, 0.02, 0.04, 0.07 | Mainly a Uganda-linked corridor prior rather than direct DRC adjacency. The realized Uganda episode demonstrates cross-border introduction, but Uganda is ended in the repository and WHO's readiness assessment for Kenya is a countervailing preparedness signal. |
| Central African Republic | 0.04, 0.08, 0.12, **0.16** | 0.01, 0.03, 0.05, 0.07 | Direct northern adjacency and active Haut-Uele/Bas-Uele transmission make this more than background risk. However, no CAR importation or complete DRC–CAR flow series is documented; the probability is an explicitly structural, moderate-low prior with wide uncertainty. |
| Zambia | 0.02, 0.04, 0.06, **0.09** | 0.01, 0.02, 0.03, 0.05 | DRC adjacency exists, but current activity and documented movement pressure are concentrated in the east and northeast rather than the Zambia interface. This is a low structural adjacency prior. |
| Republic of the Congo | 0.01, 0.02, 0.03, **0.05** | 0.01, 0.01, 0.02, 0.03 | Direct adjacency is acknowledged, but current transmission is concentrated far to the east/northeast and the repository has no current western DRC-to-Congo import signal. Low, nonzero structural prior. |
| Angola | 0.01, 0.02, 0.03, **0.05** | 0.01, 0.01, 0.02, 0.03 | Direct adjacency exists, but neither current DRC outbreak geography nor the documented mobility evidence points toward the Angola interface. Low, nonzero structural prior with high relative uncertainty. |

The close +4 values for Kenya and the Central African Republic reflect different mechanisms: Kenya is a Uganda-linked corridor with stronger readiness evidence, whereas CAR is directly adjacent to active northern DRC but lacks a measured flow denominator. The equal low values for Republic of the Congo and Angola are a rounding-level expression of limited current interface evidence, not a claim that the risks are identical.

## ANY_NEIGHBOUR aggregate

For each event and horizon:

`P(ANY_NEIGHBOUR) = 1 - product_i(1 - p_i)`

where `i` runs over the nine country rows. The aggregate is calculated from the entered country probabilities before CSV formatting and then rounded to two decimals:

| event | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|
| imported_case | 0.41 | 0.66 | 0.81 | 0.90 |
| local_transmission | 0.15 | 0.30 | 0.45 | 0.60 |

The independence assumption is only approximate: a regional surge, shared transport disruption, common reporting failure or coordinated response improvement can correlate risks across countries. The self-check verifies the requested bounds `max_i(p_i) <= ANY_NEIGHBOUR <= sum_i(p_i)` at each event/horizon.

## Leading indicators to watch

- New confirmed cases or newly affected health zones in DRC border-facing areas, especially the Ituri–Uganda/South Sudan interface, Haut-Uele/Bas-Uele and North Kivu.
- Any confirmed case in a neighbour linked to travel, care-seeking, trucking, mining, displacement or movement through a named point of entry; a new import into Uganda or another neighbour would be a major calibration update.
- Point-of-entry/control activation and reporting completeness in Ituri, North Kivu, Haut-Uele and Bas-Uele, including current non-reporting, strikes and security-related closures.
- Weekly DRC incidence and days since the last confirmed case in border-facing health zones.
- Contact follow-up and alert-investigation performance in affected border areas, plus evidence of access disruption, health-facility capacity strain or improved readiness.

## Key uncertainties and limitations

- Uganda's numerical files are current only through 2026-07-28. The Uganda component uses the repository's ended-outbreak status and documented importation episode rather than a newer numeric series.
- DRC cumulative totals contain reporting and reconciliation effects; the recent increase is treated as source-pressure evidence, not as a clean incidence process.
- Mobility files are partial, use different methods and temporal windows, and do not provide a comparable country-to-country denominator for all targets. Differentiation outside documented corridors is therefore a structural prior.
- Official confirmation depends on surveillance access, reporting delay, preparedness and health-seeking. Lower observed detection can coexist with higher unobserved transmission; the CSV estimates the requested observed-event probability.
- The aggregate independence formula can understate or overstate the true regional probability when risks are correlated.
- These are subjective rare-event probabilities without a calibrated prediction interval and should be updated after the next affected-country situation report, any named importation, or a material change in border surveillance.

## Self-check

The generated CSV has **80 data rows**: 9 neighbours × 2 events × 4 horizons, plus 8 `ANY_NEIGHBOUR` rows. Validation checks required: exact header; all probabilities in [0,1]; two-decimal formatting; non-decreasing cumulative series for every neighbour/event; `local_transmission <= imported_case`; four horizons with 8, 15, 22 and 29 days from the anchor; and aggregate bounds at every event/horizon.
