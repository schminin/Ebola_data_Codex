# BDBV cross-border spillover forecast — 2026-09-22

## Scope and interpretation

This is a four-week, population-level forecast for officially observed and confirmed Bundibugyo virus disease (BDBV) events in countries neighbouring the two affected source countries. It estimates cross-border spillover risk to neighbours only; DRC and Uganda are source countries and do not appear as `neighbour_country` rows.

`imported_case` is the probability that at least one officially confirmed BDBV case is detected in the neighbour by the stated cumulative horizon. `local_transmission` is the probability that sustained local transmission, defined here as at least one onward generation beyond an imported case, is established in the neighbour by that horizon. Both are probabilities of observed events, not estimates of all infections.

Forecast date: **2026-09-22 UTC**. Source countries: **DRC;Uganda**. Pipeline issue time: **2026-09-22T00:29:23Z**. Frozen source commit: **5d8c5f60beb980063a5fc21c652e4582461adfe0**. Task: **spillover**; mode: **online**; setting: **all-data**.

Current generated output: [`forecasts/spread/2026-09-22_full_v2.csv`](../forecasts/spread/2026-09-22_full_v2.csv). The unversioned file was produced on the first generation pass; `_v2` is the validated rerun under the requested versioning convention.

## Evidence and anchor

The anchor is **2026-09-19**, the latest reliable date in the processed DRC daily series. On that date the series records 7,672 cumulative confirmed cases, 3,699 cumulative confirmed deaths, 1,879 cumulative recoveries and 886 suspected cases in isolation. These figures are source-country pressure indicators only and are not target-country forecasts. The underlying INSP situation report is dated 19 September 2026: https://insp.cd/sitrep-n128-mvebdb-19-09-2026/ and https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_128_19_09_2026.pdf. The repository files used are [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv) and [`data/processed/DRC_numerical_data_daily_metadata.json`](../data/processed/DRC_numerical_data_daily_metadata.json).

The DRC spread summary records active transmission through the anchor in Ituri and North Kivu and active records in Haut-Uele, Tshopo and Bas-Uele. It records Sud-Ubangi as newly affected on 10 September and Dungu as newly affected on 18 September; the Dungu entry notes that the zone borders South Sudan and calls for strengthened cross-border surveillance. The summary also records continued activity in border-relevant Ituri, North Kivu and Haut-Uele zones through 19 September. These are repository-derived observations from [`data/spread-summaries/spread_summary.json`](../data/spread-summaries/spread_summary.json), with supporting high-level surveillance, mobility and reporting context in [`data/context-summaries/context_summary.json`](../data/context-summaries/context_summary.json).

Uganda's latest available numerical snapshot is older: **2026-07-28**, with 20 cumulative confirmed cases, 2 deaths, 15 imported cases and 5 local cases. The repository country-level spread record gives Uganda's latest confirmed case as 2026-06-21 and status as ended. I did not reconstruct newer Uganda counts from the internet. The files are [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv), [`data/processed/uganda/numerical_data_uganda_numerical_values.csv`](../data/processed/uganda/numerical_data_uganda_numerical_values.csv), [`data/processed/uganda/numerical_data_uganda_metadata.json`](../data/processed/uganda/numerical_data_uganda_metadata.json) and the repository spread summary.

The repository mobility extract provides relative connectivity evidence, not a country-to-country infection-flow denominator. Its Uganda-border snapshot covers seven points of entry and reports a combined mean of 4,357 passengers per day and 30,500 per week entering Uganda. The data are static and sparse. The applicable provenance is Imperial College London MRC GIDA, 18 May 2026: https://www.imperial.ac.uk/mrc-global-infectious-disease-analysis/research-themes/preparedness-and-response-to-emerging-threats/report-ebola-18-05-2026/. See [`data/processed/README_bdbv2026_mobility_data.md`](../data/processed/README_bdbv2026_mobility_data.md), [`cross_border__poe_passengers__static.csv`](../data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv) and [`metadata.yaml`](../data/raw/bdbv2026_mobility_data/data/cross-border-movements/metadata.yaml). Flowminder's cohort snapshots (30 April–8 June 2026) provide relative destination ranking around Ituri and North Kivu but no comparable country denominators; see [`data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/README.md`](../data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/README.md) and its [`metadata.yaml`](../data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/metadata.yaml).

Bounded external public-health forecasting context, used only as high-level calibration or ranking context:

- WHO Rapid Risk Assessment v3, **9 June 2026**: https://www.who.int/publications/m/item/who-rapid-risk-assessment-ebola-disease-caused-by-bundibugyo-virus--democratic-republic-of-the-congo--uganda-and-countries-with-land-borders-adjoining-countries-with-documented-bdbv-detection-v3. Used for the regional framing that adjoining countries require heightened readiness.
- Chamla et al., *The Lancet Infectious Diseases*, **25 June 2026**: https://doi.org/10.1016/S1473-3099(26)00320-8. The repository's screened summary reports an earlier 12-week scenario benchmark of Uganda 94.2%, South Sudan 69.3%, Rwanda 8.6% and Burundi 2.0%; it is used directionally only, not as the current four-week output.
- Walekhwa et al., medRxiv, **25 June 2026**: https://doi.org/10.64898/2026.06.22.26356210. Used only for the high-level finding that directed mobility networks can prioritize connected Uganda/DRC movement hubs; not used to fit the current probabilities.
- Continental importation-risk/readiness framework, medRxiv v2, **4 September 2026**: https://www.medrxiv.org/content/10.64898/2026.07.21.26358330v2. Used as a qualitative ranking cross-check for the listed neighbouring countries and readiness differences.
- WHO Disease Outbreak News DON614, **1 August 2026**: https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON614. Used for high-level regional-risk and mobility context, not for the numerical anchor.

## Horizons

The repository situation-report cadence uses Sunday reporting week-endings. The next four Sunday horizons on or after 2026-09-22 are:

| horizon | horizon date | days from anchor |
|---|---:|---:|
| +1 | 2026-09-27 | 8 |
| +2 | 2026-10-04 | 15 |
| +3 | 2026-10-11 | 22 |
| +4 | 2026-10-18 | 29 |

Probabilities in the CSV are cumulative through the end of each listed Sunday.

## Derived neighbour set and exclusions

The union of DRC and Uganda land-border neighbours, excluding the two affected source countries, is:

**Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola and Kenya.**

DRC and Uganda are excluded because they are the sources of spillover, not forecast targets. France and Germany are excluded because the repository describes their detections as international travel or medical-evacuation events without land-border adjacency to either source. No other countries were added. Land-border enumeration is a static geographic prior; the risk differentiation below is evidence-weighted.

## Forecast method

This is an elicited rare-event cumulative probability model, not a fitted country-level transmission model. The repository does not contain comparable current country-to-country infection-flow denominators for all nine targets. The +4-week level for each country weighs:

1. proximity of active DRC transmission to the relevant border and recency of confirmed cases in border-facing areas;
2. documented cross-border movement, realized importation precedent and sparse point-of-entry/mobility evidence;
3. structural connectivity through regional transport, trade, mining and displacement corridors, labelled as a **structural prior** where the repository has no country-specific measurement; and
4. countervailing border surveillance, reporting completeness and preparedness, while recognizing that observed confirmation depends on detection and reporting.

The +1 to +3 values are cumulative schedules consistent with the +4 elicitation. `local_transmission` is set below `imported_case` because an introduction can be detected and contained before onward transmission is established. All country probabilities are explicit probabilistic judgments; the external studies are not treated as fitted current model outputs. The reproducibility and validation script is [`reasoning/code/generate_spillover_forecast_2026-09-22.py`](code/generate_spillover_forecast_2026-09-22.py).

## Per-neighbour driver assessment

Sequences are cumulative at **+1, +2, +3, +4**. `I` means `imported_case`; `L` means `local_transmission`.

| neighbour | I sequence | L sequence | driver assessment and probability rationale |
|---|---|---|---|
| South Sudan | 0.17, 0.33, 0.47, **0.58** | 0.05, 0.10, 0.17, **0.24** | Highest risk. The repository identifies Ituri as bordering South Sudan and records active Haut-Uele/Bas-Uele transmission plus a newly affected Dungu zone on 18 September that borders South Sudan. Earlier repository context identifies the Ariwara–Aru–Mahagi corridor toward Uganda and onward to South Sudan, while mining, displacement and incomplete surveillance provide population-level connectivity pressure. The four-week level is raised modestly from the prior calibration because the northern DRC footprint remains active. Local establishment stays well below importation because no confirmed South Sudan import or country-specific onward-transmission estimate is documented; readiness work is a counterweight. |
| Rwanda | 0.12, 0.23, 0.33, **0.42** | 0.03, 0.08, 0.13, **0.19** | High eastern-border risk. Active North Kivu transmission persists through the anchor and the repository documents substantial eastern DRC mobility and cross-border connectivity; the direct DRC–Rwanda interface is therefore a strong **structural prior**. Goma's earlier episode is ended, but other North Kivu zones remain active. No Rwanda import is documented in the repository, and preparedness is a counterweight, so local establishment remains lower than importation. |
| Tanzania | 0.08, 0.16, 0.23, **0.31** | 0.02, 0.05, 0.09, **0.13** | Elevated regional and structural risk through the Uganda/Tanzania and DRC/Tanzania interfaces and eastern transport networks. The South Kivu episode is ended in the repository and there is no Tanzania import precedent in the evidence set, weakening the immediate source signal relative to South Sudan and Rwanda. The higher-risk ranking in the external readiness framework supports a moderate four-week prior, while local establishment remains lower without a current Tanzania-linked chain. |
| Central African Republic | 0.07, 0.14, 0.21, **0.28** | 0.02, 0.05, 0.09, **0.12** | Northern DRC pressure is closer to the CAR interface than in earlier runs: Sud-Ubangi was newly affected on 10 September, and Bas-Uele/Haut-Uele remain active in the repository. This raises the **structural prior**, but there is no documented CAR import and no complete DRC–CAR movement denominator. The external readiness framework identifies CAR as a higher-priority setting with readiness gaps, supporting a local-transmission schedule that is comparatively high conditional on importation but still below importation itself. |
| Burundi | 0.06, 0.13, 0.19, **0.25** | 0.02, 0.04, 0.07, **0.11** | The Great Lakes interface and eastern DRC connectivity create a meaningful importation opportunity. No current South Kivu transmission or Burundi import is documented, so the level remains below Rwanda and Tanzania. The older scenario benchmark was lower, but the later DRC persistence supports a moderate nonzero update; preparedness and the absence of a documented chain keep local establishment lower. |
| Kenya | 0.05, 0.10, 0.15, **0.19** | 0.01, 0.03, 0.05, **0.08** | Primarily a Uganda-linked and regional transport-corridor risk rather than the closest direct spillover from current DRC hotspots. The repository records a realized DRC-to-Uganda importation episode and Kenya preparedness work, but no Kenyan import and no current Ugandan transmission. The external ranking keeps Kenya above the lowest structural-prior group; local establishment is lower because the source signal is indirect and Uganda is recorded as ended. |
| Zambia | 0.02, 0.05, 0.08, **0.11** | 0.01, 0.02, 0.04, **0.06** | Direct DRC adjacency and the external higher-risk ranking prevent a zero estimate, but current source activity and repository mobility evidence are concentrated in eastern and northern DRC rather than the Zambia interface. No Zambian import or current southern-border transmission signal is documented, so these are low **structural-prior** values with a still lower local-establishment schedule. |
| Republic of the Congo | 0.01, 0.02, 0.04, **0.06** | 0.01, 0.02, 0.03, **0.04** | Direct adjacency supplies a nonzero **structural prior**, but the active source geography and repository mobility evidence are far to the east and northeast, with no current western DRC-to-Republic-of-the-Congo import signal. The low values reflect weak immediate connectivity evidence, not zero risk. |
| Angola | 0.01, 0.02, 0.04, **0.06** | 0.01, 0.02, 0.03, **0.04** | Direct DRC adjacency and the external higher-risk ranking prevent a zero estimate, but neither current DRC transmission geography nor the repository mobility evidence identifies the Angola interface as an immediate pressure route. These are low and uncertain **structural-prior** values; no Angolan importation precedent is documented in the repository. |

## ANY_NEIGHBOUR aggregate

For each event and horizon, the aggregate is computed from the nine country probabilities as:

`P(ANY_NEIGHBOUR) = 1 − product_i(1 − p_i)`

This is an approximate-independence assumption. A common regional surge, shared reporting disruption, border-policy change or coordinated preparedness improvement can correlate country risks, so the aggregate is not a calibrated regional posterior.

| event | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|
| imported_case | 0.46 | 0.73 | 0.87 | 0.94 |
| local_transmission | 0.17 | 0.35 | 0.52 | 0.67 |

The script computes the aggregate from the two-decimal country values written to the CSV and validates `max_i(p_i) ≤ ANY_NEIGHBOUR ≤ Σ_i p_i` at every event/horizon, in addition to checking the cumulative and event-order constraints.

## Leading indicators to watch

- New confirmed cases or newly affected zones in DRC areas facing South Sudan, Uganda, Rwanda or CAR, especially Ituri, North Kivu, Haut-Uele, Bas-Uele, Sud-Ubangi and Dungu.
- Any officially confirmed neighbour case with a documented cross-border travel, care-seeking, trucking, mining, displacement, funeral-travel or named-point-of-entry link.
- Weekly DRC confirmed-case increments and days since the last case in border-facing zones, interpreted with reporting delay, harmonisation and reclassification in mind.
- Point-of-entry/control activation and reporting completeness in Ituri, North Kivu, Haut-Uele and Bas-Uele, including the repository's recent staffing, security, connectivity and non-reporting constraints.
- Contact follow-up and alert-investigation completeness around border areas, plus evidence that response access or community acceptance is improving or deteriorating.

## Key uncertainties and limitations

- Uganda's numerical snapshot is approximately eight weeks old at the forecast date; its ended status is used, but no current Ugandan count is reconstructed.
- DRC cumulative counts are subject to reporting delay, DHIS2 cleaning, reclassification and harmonisation. The current national series is a source-pressure indicator, not a clean incidence estimate.
- Mobility data are sparse, static or cohort-based, cover different windows and do not provide comparable country-to-country denominators. Differentiation outside documented eastern and northern corridors is therefore partly a **structural prior**.
- These are probabilities of official observation or establishment, not probabilities of all infections. Lower surveillance can reduce observed detection while increasing unobserved spread.
- The approximate-independence aggregate can understate or overstate regional risk because all country risks share the same DRC source process and regional response conditions.
- The estimates are subjective rare-event probabilities without calibrated prediction intervals. They should be updated after the next DRC situation report, any named neighbour importation, or a material change in border surveillance or response access.

## Self-check

The generated CSV contains **80 data rows**: 9 neighbours × 2 events × 4 horizons plus 8 `ANY_NEIGHBOUR` rows. The generation script checks the exact header, two-decimal probabilities in [0,1], cumulative non-decreasing sequences, `local_transmission ≤ imported_case`, the four horizon dates and day offsets, source/target fields, row cardinality and aggregate bounds.
