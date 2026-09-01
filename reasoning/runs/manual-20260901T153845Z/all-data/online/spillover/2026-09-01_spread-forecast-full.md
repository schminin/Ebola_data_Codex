# BDBV cross-border spillover forecast — 2026-09-01

## Scope and interpretation

This is a four-week, population-level forecast for countries neighbouring the two affected source countries. It estimates the probability that an event is **observed and officially confirmed** in the neighbour by each Sunday horizon; it is not an estimate of undetected infection prevalence and is not a forecast for DRC or Uganda as target rows. `imported_case` means at least one confirmed BDBV case detected in the neighbour by the horizon. `local_transmission` means sustained local transmission (at least one onward generation beyond an imported case) established by the horizon.

Forecast date: **2026-09-01** (UTC run context).

## Anchor and horizons

The anchor is **2026-08-30**. This is the newest dated observation in the repository's DRC numerical series, and it is also a Sunday reporting date. The DRC row at the anchor is 6,100 cumulative confirmed cases, 2,950 cumulative confirmed deaths, 1,383 cumulative recovered cases and 814 suspected cases in isolation. The Uganda numerical files end earlier, on 2026-07-28; they record 20 cumulative confirmed cases, 2 deaths, 15 imported cases and 5 local cases, with the outbreak declared over in the repository's spread/context summaries. I did not reconstruct newer Uganda numbers from the internet.

The four Sunday reporting week-endings on or after the forecast date are:

| horizon | horizon date | days from anchor |
|---|---:|---:|
| +1 | 2026-09-06 | 7 |
| +2 | 2026-09-13 | 14 |
| +3 | 2026-09-20 | 21 |
| +4 | 2026-09-27 | 28 |

## Evidence used

### Repository data (primary outbreak and movement evidence)

- [DRC numerical series](../data/processed/DRC_numerical_data_daily.csv), with provenance and parser metadata in [its metadata file](../data/processed/DRC_numerical_data_daily_metadata.json). The latest observation is dated 2026-08-30.
- [Uganda case series](../data/processed/uganda/numerical_data_uganda_cases.csv) and [Uganda numerical values](../data/processed/uganda/numerical_data_uganda_numerical_values.csv), with the endpoint and dashboard provenance in [the Uganda metadata](../data/processed/uganda/numerical_data_uganda_metadata.json). The latest observation is dated 2026-07-28.
- [Spread summary](../data/spread-summaries/spread_summary.json) and [context summary](../data/context-summaries/context_summary.json), including the realized Uganda importation episode, the DRC expansion into Haut-Uele and Tshopo through the Nia-Nia axis, and the active health-zone status through 2026-08-30.
- [NPI summary](../data/npi-summaries/npi_summary.json), used only for high-level response/readiness signals.
- [Cross-border passenger data](../data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv) and its [source metadata](../data/raw/bdbv2026_mobility_data/data/cross-border-movements/metadata.yaml). These are reported passenger volumes entering Uganda through seven DRC-linked points of entry, not a complete regional mobility denominator.
- [Flowminder short-trip mobility metadata](../data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/metadata.yaml), [Flowminder inter-zone metadata](../data/raw/bdbv2026_mobility_data/data/flowminder/metadata.yaml), and the [mobility data README](../data/processed/README_bdbv2026_mobility_data.md). These support the qualitative assessment of DRC internal movement, mining/displacement corridors and data limitations; they do not provide a complete country-to-country flow matrix.
- [Prior forecast solution](../prior_forecasts/spread/2026-08-11_full.csv), used only as a calibration reference. Its probabilities were not copied as current output.

Key current repository findings used in the assessment are: DRC cumulative confirmed cases continued to rise through 2026-08-30; active transmission remained distributed across Ituri and North Kivu with additional activity in Haut-Uele, Bas-Uele and Tshopo; the spread summary explicitly documents cross-border movement pressure on the Ituri–Uganda/South Sudan interface; and the country-level spread history records realized imports into Uganda through care-seeking and a DRC–Uganda trucking route. The summaries also record poor or incomplete surveillance/control signals in several northern DRC areas at the anchor, including 2026-08-30 contact follow-up of 68.5% in Haut-Uele, 63.3% in Bas-Uele and 84.8% in North Kivu, and Bas-Uele point-of-entry/control reporting completeness of 55%.

### Bounded external context/method references

Only high-level public-health material was used; operational biological or clinical material was excluded.

- [WHO Rapid Risk Assessment v3](https://www.who.int/publications/m/item/who-rapid-risk-assessment-ebola-disease-caused-by-bundibugyo-virus--democratic-republic-of-the-congo--uganda-and-countries-with-land-borders-adjoining-countries-with-documented-bdbv-detection-v3), dated **2026-06-09**, provides the regional framing that border-sharing countries faced high risk in the setting of mobility, trade/mining connections and variable readiness.
- [WHO Disease Outbreak News DON614](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON614), dated **2026-08-01**, provides high-level confirmation that DRC transmission was sustained and geographically expanding, that mobility and cross-border movements complicated control, and that Uganda remained at risk of reintroduction. Current numerical values in this forecast still come from the repository files above.
- [ECDC threat assessment](https://www.ecdc.europa.eu/en/publications-data/threat-assessment-brief-ebola-disease-outbreak-caused-bundibugyo-virus-democratic), dated **2026-05-21**, was used only as a public-health precedent for explicitly carrying uncertainty and distinguishing importation risk from the probability of sustained onward spread after prompt detection.
- [BVDOutbreakSize](https://github.com/epiforecasts/BVDOutbreakSize), accessed **2026-09-01**, was used as a high-level modelling reference: its public description uses a daily renewal-process framework, reporting delays/ascertainment, and observed exports. I did not reuse its fitted values or operational details.

## Neighbour set

The target set is the union of land-border neighbours of DRC and Uganda, excluding the affected source countries themselves:

**Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya.**

DRC and Uganda are excluded from `neighbour_country` because they are the source countries. France and Germany are excluded because the repository describes their cases as travel/medical-evacuation detections without land-border adjacency to either source country. No other countries were added.

## Forecast method

This is an elicited, rare-event, cumulative probability model rather than a fitted country-level transmission model: the repository does not contain comparable, current country-to-country infection-flow denominators for all nine targets. I first set a country-specific four-week importation level from four evidence dimensions: (1) adjacency to currently active DRC border-facing transmission, (2) documented movement/importation precedent, (3) structural connectivity through cross-border trade, mining, displacement or transport corridors, and (4) countervailing border surveillance, preparedness and reporting quality. I then interpolated cumulative values across the four horizons while preserving monotonicity. Where no country-specific movement observation existed, the relative ordering is explicitly a **structural prior** based on border geography and connectivity, not a measured flow.

The local-transmission probability is a separately elicited lower probability conditional on the same regional pressure, reflecting that an observed introduction may be isolated or detected before onward spread. It is never greater than the corresponding imported-case probability. Values are rounded to two decimals only after the coherent series were set, and the output intentionally retains small, differentiated interior values rather than using 0.00/1.00 for low/high-risk cells.

The deterministic output script is [tmp/spillover_model.py](../tmp/spillover_model.py). It writes the versioned CSV and computes the aggregate rows from the country-level values.

## Per-neighbour driver assessment

The table gives the cumulative series written to the CSV. `I` is `imported_case`; `L` is `local_transmission`.

| neighbour | I (+1,+2,+3,+4) | L (+1,+2,+3,+4) | assessment |
|---|---|---|---|
| South Sudan | 0.12, 0.23, 0.33, **0.43** | 0.03, 0.07, 0.11, 0.16 | Highest structural risk: the repository explicitly identifies the Ituri border interface with South Sudan and Uganda as a movement/export concern, while current DRC activity extends into northern provinces connected to that interface. Weak Haut-Uele/Bas-Uele surveillance and point-of-entry reporting increase uncertainty; local establishment is kept below importation because detection and readiness in South Sudan are not directly quantified here. |
| Rwanda | 0.08, 0.15, 0.22, **0.29** | 0.02, 0.05, 0.08, 0.12 | High eastern-border prior, supported by continuing North Kivu transmission and the region's dense cross-border connectivity. The absence of a current, named Rwanda import in the repository and the early cessation of activity at Goma are counterweights, so this is below South Sudan. |
| Tanzania | 0.07, 0.13, 0.19, **0.25** | 0.02, 0.04, 0.07, 0.10 | Elevated structural risk from the DRC/Tanzania and Uganda/Tanzania interfaces and the wider eastern transport network. South Kivu's earlier quiescence is a counterweight; the value remains below Rwanda and South Sudan because current country-specific Tanzania flow evidence is absent. |
| Burundi | 0.05, 0.10, 0.15, **0.20** | 0.02, 0.03, 0.05, 0.08 | DRC eastern-border connectivity raises importation opportunity, but the repository records South Kivu as having no recent sustained activity and provides no realized BDBV import into Burundi. Moderate importation and lower onward-spread probabilities reflect those countervailing signals. |
| Kenya | 0.04, 0.08, 0.11, **0.14** | 0.01, 0.02, 0.04, 0.06 | Risk is mainly a structural corridor prior via Uganda and the DRC–Uganda route, not direct DRC land-border adjacency. Uganda's ended outbreak and lack of a current Kenya import in the repository reduce the estimate. |
| Central African Republic | 0.03, 0.06, 0.09, **0.12** | 0.01, 0.02, 0.03, 0.05 | Northern DRC expansion into Haut-Uele/Bas-Uele makes this more than a distant-background risk, but no realized CAR importation or complete cross-border flow series is documented. The level is therefore an explicitly structural, moderate-low prior with substantial uncertainty. |
| Zambia | 0.02, 0.04, 0.06, **0.08** | 0.01, 0.02, 0.03, 0.04 | DRC adjacency exists, but current activity and documented movement evidence are concentrated much farther east/north. The estimate is a low structural adjacency prior, with local spread kept lower. |
| Republic of the Congo | 0.01, 0.02, 0.03, **0.04** | 0.01, 0.01, 0.02, 0.02 | Direct adjacency is acknowledged, but the repository contains no current western DRC-to-Congo importation signal and current transmission is concentrated in the east/northeast. This is a low structural prior, not evidence of no risk. |
| Angola | 0.01, 0.02, 0.03, **0.04** | 0.01, 0.01, 0.02, 0.02 | Direct adjacency exists but the current DRC outbreak geography and documented movement evidence do not point toward the Angola interface. This is a low structural prior with wide uncertainty. |

## ANY_NEIGHBOUR aggregate

For each event and horizon I used the requested approximate-independence calculation over the nine country rows:

`P(ANY_NEIGHBOUR) = 1 - product_i(1 - p_i)`.

This is only an approximation because a regional surge, common transport disruption or shared response deterioration can correlate countries' risks. Using the rounded country probabilities, the aggregate rows are:

| event | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|
| imported_case | 0.36 | 0.59 | 0.74 | 0.84 |
| local_transmission | 0.13 | 0.24 | 0.37 | 0.50 |

The aggregate is at least the largest country probability and no greater than the sum of country probabilities at every horizon; the self-check below verifies this directly.

## Leading indicators to watch

- New confirmed cases or newly affected health zones in DRC border-facing areas, especially the Ituri–Uganda/South Sudan interface, Haut-Uele/Bas-Uele, and North Kivu.
- Confirmed cases linked to travel, health-care seeking, trucking, mining, displacement or movement through a named point of entry; any new importation into Uganda or another neighbour would be a major calibration update.
- Point-of-entry/control activation and reporting completeness in Haut-Uele, Bas-Uele, Ituri and North Kivu, including whether current gaps are repaired or widen.
- Weekly DRC incidence and the number of days since the last confirmed case in border-facing health zones.
- Contact follow-up and alert investigation performance in affected border areas, plus evidence of response capacity or access disruption.

## Key uncertainties and limitations

- Uganda's numerical files are current only through 2026-07-28, so the Uganda component is informed by the repository's end-of-outbreak status and spread summaries, not a newer numeric series.
- DRC cumulative totals include reporting/reconciliation effects; daily counts are not treated as a clean incidence process. The forecast therefore uses direction and geographic status more than a mechanical extrapolation of daily increments.
- The mobility files are partial, use different methods and temporal windows, and do not provide a comparable, current country-to-country denominator for all targets. Country differentiation outside the documented corridors is consequently a structural prior.
- Official confirmation is affected by surveillance access, reporting delay and preparedness. Lower observed detection can coexist with higher unobserved transmission; the CSV estimates the requested observed-event probability, not total infection risk.
- The independence formula for `ANY_NEIGHBOUR` understates or overstates the true aggregate if risks are positively or negatively correlated. It is included because it is the requested transparent approximation.
- These are subjective rare-event probabilities with no calibrated prediction interval. They should be updated when the next affected-country situation report, a named importation, or a material change in border surveillance becomes available.

## Self-check

The generated CSV has 80 data rows: 9 neighbours × 2 events × 4 horizons, plus 8 `ANY_NEIGHBOUR` rows. A validation run confirmed: header matches the requested schema; all probabilities are in [0,1] and printed to two decimals; every country/event series is non-decreasing; local transmission is no greater than importation; and each aggregate satisfies `max(p_i) <= ANY_NEIGHBOUR <= sum(p_i)` at every horizon.
