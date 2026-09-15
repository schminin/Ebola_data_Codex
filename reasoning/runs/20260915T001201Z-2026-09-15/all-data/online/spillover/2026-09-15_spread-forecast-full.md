# BDBV cross-border spillover forecast — 2026-09-15

## Scope and interpretation

This is a four-week, population-level forecast for officially observed and confirmed BDBV events in countries neighbouring the two affected source countries. It is not a forecast for DRC or Uganda as target rows, and it is not an estimate of undetected prevalence.

`imported_case` is the probability that at least one officially confirmed BDBV case is detected in the neighbour by the stated horizon. `local_transmission` is the probability that sustained local transmission (at least one onward generation beyond an imported case) is established in the neighbour by that horizon. The second event is elicited below the first because an introduction may be detected and contained.

Forecast date: **2026-09-15 (UTC)**. Source countries: **DRC;Uganda**. Frozen pipeline issue time: **2026-09-15T00:49:06Z**; frozen source commit: **5f29e89228320ed3229b0a017fb1fe86389ee8e5**.

## Anchor and horizons

The anchor is **2026-09-12**, the latest reliable observation in the processed DRC numerical series. The row records **7,200 cumulative confirmed cases, 3,475 cumulative confirmed deaths, 1,712 cumulative recovered cases, and 923 suspected cases in isolation**. The series increased by **596 cumulative confirmed cases from 2026-09-05 to 2026-09-12**. These source-country figures are pressure indicators only; DRC and Uganda do not appear as forecast targets.

The DRC values and date come from [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv) and [`data/processed/DRC_numerical_data_daily_metadata.json`](../data/processed/DRC_numerical_data_daily_metadata.json). The metadata identifies the underlying INSP source post dated/reporting **2026-09-12**: https://insp.cd/sitrep-n121-mvebdb-12-09-2026/ and the associated PDF: https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_121_12_09_2026.pdf. The latest context and spread-summary report histories run through **2026-09-13**, covering the 2026-09-12 situation: [`data/context-summaries/context_summary.json`](../data/context-summaries/context_summary.json) and [`data/spread-summaries/spread_summary.json`](../data/spread-summaries/spread_summary.json).

Uganda's numerical files end on **2026-07-28**, with **20 cumulative confirmed cases, 2 deaths, 15 imported cases and 5 local cases**. Its country-level spread record gives the last confirmed case as **2026-06-21** and status as **ended**; the dashboard snapshot date is 2026-07-28. These values come from [`data/processed/uganda/numerical_data_uganda_numerical_values.csv`](../data/processed/uganda/numerical_data_uganda_numerical_values.csv), [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv), [`data/processed/uganda/numerical_data_uganda_metadata.json`](../data/processed/uganda/numerical_data_uganda_metadata.json), and the in-repository spread summary. I did not reconstruct newer Uganda counts from the internet.

The outbreak situation reports represented in the repository use Sunday reporting week-endings. The next four Sunday horizons on or after the forecast date are:

| horizon | horizon date | days from anchor |
|---|---:|---:|
| +1 | 2026-09-20 | 8 |
| +2 | 2026-09-27 | 15 |
| +3 | 2026-10-04 | 22 |
| +4 | 2026-10-11 | 29 |

Probabilities in the CSV are cumulative through the end of each listed Sunday.

## Derived neighbour set and exclusions

The target set is the union of DRC and Uganda land-border neighbours, excluding the affected source countries:

**Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya.**

DRC and Uganda are excluded as sources rather than forecast targets. France and Germany are excluded because the repository describes their cases as international travel or medical-evacuation detections without land-border adjacency to either source. No other countries were added.

## Evidence used

Current outbreak and surveillance evidence is repository-first:

- The DRC daily series and INSP metadata cited above establish the anchor and current national pressure.
- The spread summary records active confirmed transmission in border-relevant Ituri and North Kivu locations through 2026-09-12, as well as active Haut-Uele, Bas-Uele and Sud-Ubangi records. It records Ituri as sharing a long border with Uganda and South Sudan, North Kivu as a connected eastern transmission area, and documented movement-linked extension from Ituri into Haut-Uele and Tshopo. It also records Uganda's realized DRC-linked importation episode and its ended status.
- The context summary through 2026-09-13 reports sustained mobility and cross-border exchange around Ituri, mining-linked movement, weak or incomplete contact follow-up in several DRC provinces, security-related access constraints, and incomplete point-of-entry/control reporting. It also records a new confirmed case in Sud-Ubangi on 2026-09-10 and continued activity in northern DRC provinces. These are used as population-level risk and observation modifiers only.
- The mobility README and processed point-of-entry data document seven DRC-side health zones mapped to Uganda-side PoEs: Ariwara/Odramacaku, Aru/Vurra, Binza/Busanza, Boga/Ntoroko Main, Kamango/Busunga, Mahagi/Goli and Mutwanga/Mpondwe. The snapshot reports 4,357 mean daily and 30,500 mean weekly passengers entering Uganda, but it is static, sparse and not a complete crossing inventory. It is used for relative connectivity, not as an infection-flow denominator: [`data/processed/README_bdbv2026_mobility_data.md`](../data/processed/README_bdbv2026_mobility_data.md), [`cross_border__poe_passengers__static.csv`](../data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv), and its metadata [`metadata.yaml`](../data/raw/bdbv2026_mobility_data/data/cross-border-movements/metadata.yaml).
- The Flowminder short-trip files show high relative destination presence in Ituri and North Kivu during the April–June 2026 cohort windows, but the README warns that these are cohort-level proportions/presence days with incomplete destination coverage and no comparable country denominators. They support corridor ranking only: [`data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/README.md`](../data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/README.md) and [`metadata.yaml`](../data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/metadata.yaml).

Bounded public-health forecasting context, used only at a high level:

- WHO, **9 June 2026**, Rapid Risk Assessment v3: https://www.who.int/publications/m/item/who-rapid-risk-assessment-ebola-disease-caused-by-bundibugyo-virus--democratic-republic-of-the-congo--uganda-and-countries-with-land-borders-adjoining-countries-with-documented-bdbv-detection-v3. It supports the regional framing of geographical spread and readiness risk among DRC/Uganda and adjoining countries.
- Chamla et al., The Lancet Infectious Diseases, **25 June 2026**, stochastic cross-border scenario study: https://doi.org/10.1016/S1473-3099(26)00320-8. The repository's screened summary reports 12-week importation probabilities of Uganda 94.2%, South Sudan 69.3%, Rwanda 8.6% and Burundi 2.0% in that earlier calibration. I use these as a directional external benchmark, not as current four-week values; the later repository outbreak data show wider and more persistent DRC activity.
- Walekhwa et al., medRxiv, **25 June 2026**, directed mobility-network importation model: https://doi.org/10.64898/2026.06.22.26356210. The repository summary supports targeted attention to high-connectivity Uganda/DRC movement hubs; it is a preprint and is not used for fitted current probabilities.
- Continental importation-risk/readiness framework, medRxiv, **27 July 2026**: https://doi.org/10.64898/2026.07.21.26358330. The repository summary places South Sudan, Rwanda, Kenya, Tanzania, Zambia, Burundi, Angola and the Central African Republic in the higher-risk set, while identifying larger readiness gaps in South Sudan, Burundi and the Central African Republic. It is a preprint and is used only as a ranking cross-check.
- WHO Disease Outbreak News DON614, **1 August 2026**: https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON614. Its high-level regional assessment describes sustained DRC transmission, geographic expansion, mobility/cross-border complications and continued reintroduction risk for Uganda; it is not used for the current numerical anchor.

The prior solution [`prior_forecasts/spread/2026-09-08_full.csv`](../prior_forecasts/spread/2026-09-08_full.csv) and prior reasoning [`reasoning/2026-09-08_spread-forecast-full.md`](2026-09-08_spread-forecast-full.md) were used for comparison and calibration only. Their probabilities were not copied as current output.

## Forecast method

This is an elicited rare-event cumulative probability model, not a fitted country-level transmission model. The repository has no comparable current country-to-country infection-flow denominator for all nine targets. I assigned each neighbour a +4-week level using:

1. proximity to currently active DRC transmission and the days since the last confirmed case in border-facing areas;
2. documented cross-border movement/importation precedent and the sparse PoE/mobility evidence;
3. structural connectivity through trade, mining, displacement and transport corridors; and
4. countervailing preparedness, border surveillance and the fact that observed confirmation depends on detection and reporting.

The +1 to +3 values are cumulative schedules consistent with the +4 elicitation and the observed short-horizon uncertainty. `local_transmission` is separately elicited below `imported_case`; it includes the chance that an introduction is not contained before onward transmission is established and observed. All country values are explicitly probabilistic judgments, not direct outputs of the external studies. The deterministic generation and validation script is [`tmp/spillover_model.py`](../tmp/spillover_model.py).

## Per-neighbour driver assessment

Each sequence is cumulative at **+1, +2, +3, +4**. `I` is `imported_case`; `L` is `local_transmission`.

| neighbour | I sequence | L sequence | driver assessment and probability rationale |
|---|---|---|---|
| South Sudan | 0.16, 0.31, 0.44, **0.55** | 0.04, 0.09, 0.16, **0.23** | Highest risk. Ituri directly interfaces with South Sudan and Uganda, and the repository records active Ituri transmission plus active northern DRC spread in Haut-Uele/Bas-Uele. Cross-border movement, mining/displacement corridors, incomplete surveillance and the earlier 12-week benchmark of 69.3% support the top importation level. Local establishment is lower because the repository does not document a confirmed South Sudan import or a calibrated country-specific onward-transmission rate; readiness improvements are a counterweight but not a guarantee of rapid containment. |
| Rwanda | 0.11, 0.21, 0.30, **0.39** | 0.03, 0.07, 0.12, **0.18** | High eastern-border risk. North Kivu remains active through the anchor in connected eastern DRC zones, while Goma's earlier episode is ended; the DRC–Rwanda interface and the wider eastern transport network are a strong structural connectivity prior. The earlier 12-week benchmark was lower (8.6%), but it predates the later DRC geographic expansion, so the current four-week level is raised while remaining below South Sudan. Local transmission is moderated by stronger regional readiness evidence and the absence of a documented Rwanda import in the repository. |
| Tanzania | 0.08, 0.15, 0.22, **0.30** | 0.02, 0.05, 0.08, **0.12** | Elevated regional and structural risk through the DRC/Tanzania and Uganda/Tanzania interfaces and eastern transport links. The South Kivu episode is ended in the repository and no Tanzanian import is documented, weakening the immediate source signal relative to South Sudan/Rwanda. The +4 level remains substantial because the continental framework ranks Tanzania among higher-risk destinations, but local establishment is held lower by the lack of a current Tanzania-linked chain. |
| Burundi | 0.06, 0.12, 0.18, **0.24** | 0.02, 0.04, 0.07, **0.10** | DRC eastern-border connectivity and movement through the Great Lakes region create a meaningful importation opportunity. There is no current South Kivu transmission in the repository and no realized Burundi import; the earlier 12-week benchmark of 2.0% is an older lower baseline, while the later DRC expansion and readiness-gap evidence justify a higher but still moderate current level. The local-transmission schedule stays below importation because readiness and surveillance may contain a detected introduction. |
| Central African Republic | 0.05, 0.11, 0.17, **0.23** | 0.01, 0.04, 0.07, **0.10** | The new active Sud-Ubangi record and active Bas-Uele/Haut-Uele records bring transmission closer to the DRC–CAR interface than in the prior run. This raises the structural importation prior, but there is no documented CAR import and no complete DRC–CAR flow denominator. The continental framework identifies CAR as higher risk with a readiness gap, so its local-establishment probability is set relatively high conditional on an observed introduction. |
| Kenya | 0.05, 0.09, 0.14, **0.18** | 0.01, 0.03, 0.05, **0.08** | Kenya is primarily a Uganda-linked and regional transport-corridor risk rather than a direct immediate spillover from the current DRC hotspots. The realized DRC-to-Uganda importation episode demonstrates corridor connectivity, but Uganda's outbreak is ended and there is no Kenyan import in the repository. Kenya's documented preparedness work is a counterweight, while the continental framework keeps Kenya in the higher-risk set, producing moderate-low importation and lower local establishment. |
| Zambia | 0.02, 0.05, 0.08, **0.10** | 0.01, 0.02, 0.04, **0.06** | Zambia has direct DRC adjacency and is included in the continental higher-risk set, but current DRC activity and the repository's movement evidence are concentrated in the east and north rather than the Zambia interface. No Zambian import or current southern-border transmission signal is documented, so this is a low structural prior with nonzero probability and a still lower onward-spread schedule. |
| Republic of the Congo | 0.01, 0.02, 0.04, **0.06** | 0.01, 0.02, 0.03, **0.04** | Direct adjacency supplies a nonzero structural prior, but the active source geography and repository mobility evidence are far to the east/northeast, with no current western DRC-to-Republic-of-the-Congo import signal. The low values reflect weak immediate connectivity evidence rather than a claim of zero risk. |
| Angola | 0.01, 0.02, 0.04, **0.06** | 0.01, 0.02, 0.03, **0.04** | Direct DRC adjacency and inclusion in the continental higher-risk set prevent a zero estimate, but neither current DRC transmission geography nor the repository mobility evidence identifies the Angola interface as an immediate pressure route. The +4 values therefore remain low and highly uncertain; onward transmission is lower still because no Angolan importation precedent is documented here. |

The close low values for Republic of the Congo and Angola are a rounding-level expression of limited current interface evidence, not evidence that the countries have identical movement patterns. The Central African Republic is higher than in the prior run because the active DRC footprint has moved northward; that adjustment is partly a **structural prior** because country-specific flow data are absent.

## ANY_NEIGHBOUR aggregate

For every event and horizon, the aggregate is computed from the nine country probabilities before CSV rounding as:

`P(ANY_NEIGHBOUR) = 1 - product_i(1 - p_i)`

This uses an approximate independence assumption across countries. A regional surge, common reporting disruption, border-policy change or coordinated response improvement can correlate the risks, so the aggregate is not a calibrated regional posterior.

The resulting aggregate values are:

| event | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|
| imported_case | 0.44 | 0.70 | 0.85 | 0.93 |
| local_transmission | 0.15 | 0.32 | 0.50 | 0.64 |

The CSV self-check verifies at each event/horizon that `max_i(p_i) <= ANY_NEIGHBOUR <= sum_i(p_i)`, allowing for two-decimal output rounding.

## Leading indicators to watch

- New confirmed cases or newly affected health zones in DRC areas facing Uganda, South Sudan, Rwanda or CAR, especially Ituri, North Kivu, Haut-Uele, Bas-Uele and Sud-Ubangi.
- Any officially confirmed neighbour case with a documented link to cross-border travel, care-seeking, trucking, mining, displacement, funeral travel or a named point of entry.
- Weekly DRC incidence and days since the last confirmed case in border-facing health zones, with attention to reporting delay and later harmonisation.
- Point-of-entry/control activation and reporting completeness in Ituri, North Kivu, Haut-Uele and Bas-Uele, including the repository's reported security, staffing and non-reporting constraints.
- Contact follow-up and alert-investigation completeness around border areas, plus evidence that response access or community acceptance is improving or deteriorating.

## Key uncertainties and limitations

- Uganda's numerical snapshot is six-to-eight weeks older than the forecast date; the Uganda component relies on the repository's ended status and documented 2026-06-21 importation-linked case rather than reconstructed current counts.
- DRC cumulative counts are subject to reporting delay, DHIS2 cleaning, reclassification and harmonisation. The 596-case seven-day increase is therefore a source-pressure indicator, not a clean incidence estimate.
- The mobility data are sparse, static or cohort-based, cover different windows, and do not provide comparable country-to-country denominators. Differentiation outside documented eastern and northern corridors is therefore a structural prior.
- These are probabilities of observed official confirmation or establishment, not probabilities of all infections. Lower surveillance can reduce observed detection while increasing unobserved spread.
- The approximate-independence aggregate can understate or overstate the true regional risk because country risks share the same DRC source process and regional response conditions.
- The estimates are subjective rare-event probabilities without calibrated prediction intervals. They should be updated after the next DRC situation report, any named neighbour importation, or a material change in border surveillance or response access.

## Self-check

The generated CSV contains **80 data rows**: 9 neighbours × 2 events × 4 horizons plus 8 `ANY_NEIGHBOUR` rows. The generation script checks the exact header, two-decimal probabilities in [0,1], cumulative non-decreasing sequences, `local_transmission <= imported_case`, the four horizon dates and day offsets, row cardinality, and the aggregate bounds.
