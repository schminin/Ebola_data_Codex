# BDBV cross-border spillover forecast — 2026-09-08

## Scope and definitions

This is a non-actionable, population-level forecast of the probability of observing an officially confirmed Bundibugyo virus (BDBV) event in a land-border neighbour of the affected source countries. Per the task frame, the source countries are `DRC;Uganda`; neither is a forecast target. `imported_case` means at least one officially confirmed BDBV case detected in the target country by the cumulative horizon. `local_transmission` means sustained local transmission, with at least one onward generation beyond an imported case, established by that horizon. The values are judgemental, evidence-adjusted structural priors rather than biological transmission parameters.

## Repository evidence read

I read the following repository files. Only high-level surveillance, spread, preparedness and reporting information was used; operational biological or clinical material was excluded.

* `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`: the latest row is 2026-09-05, with 6,604 cumulative confirmed cases, 3,175 confirmed deaths, 1,548 recoveries and 851 suspected patients in isolation. Confirmed cases rose from 6,100 on 2026-08-30 to 6,604 on 2026-09-05; the hand-derived daily increases over those six intervals are 86, 64, 92, 94, 86 and 82. Only the reliable current confirmed-case, death, recovery and available isolation fields were considered; unavailable/fallback fields were not used.
* `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json`: the latest Uganda observation is 2026-07-28, with 20 cumulative confirmed cases and two deaths; the numerical snapshot records 15 imported and five local cases, no active contacts under follow-up, and no later Uganda row. This is used as regional importation and onward-transmission precedent, not as a current target-country row. The task frame retains Uganda as a source country.
* `data/context-summaries/context_summary.json` and `data/context-summaries/screened_reports.json`: WHO's repository summary assesses further spread within DRC as very high and cross-border spread as elevated/high for neighbouring land-border countries. It identifies Uganda, South Sudan and the Central African Republic as particularly high importation-risk settings because of proximity and established mobility corridors. The summary also records sustained movement and trade, displacement, insecurity, mining-linked mobility and incomplete surveillance/contact follow-up. Its latest screened INSP report is the 2026-09-05 report screened on 2026-09-07.
* `data/spread-summaries/spread_summary.json` and `data/spread-summaries/screened_reports.json`: the current DRC spread remains active, with recent confirmations in North Kivu (including Kalunguta on 2026-09-03 and Biena, Manguredjipa and Kayna in the 2026-09-04/05 material), Haut-Uele (Rungu on 2026-09-02), and earlier Bas-Uele activity including Ganga. The summary records active border-area transmission near Uganda and the Ariwara–Aru–Mahagi corridor toward Uganda and South Sudan, as well as internal movement corridors through the affected provinces. A repository search found no current target-country entry for any of the nine forecast neighbours.
* `data/npi-summaries/npi_summary.json` and `data/npi-summaries/screened_reports.json`: countervailing measures include reinforced screening and surveillance at high-risk crossings and internal transit routes, Uganda's continued traveller documentation and surveillance measures in the latest Uganda material, DRC–Uganda cross-border coordination, and preparedness work in Haut-Uele, Bas-Uele and Tshopo. The same summary records important unevenness: treatment and surveillance capacity was strained in North Kivu, Bas-Uele lacked a standard treatment/transit centre and ambulance as of 2026-09-05, some points of control were non-functional or on strike, and point-of-entry reporting completeness was poor or unavailable in parts of DRC.
* `data/pharma-summaries/pharma_summary.json`: read for completeness; no target-country spillover signal was used.
* `reasoning/2026-09-01_spread-forecast_v2.md` and `prior_forecasts/spread/2026-09-01_v2.csv`: read as prior solutions for calibration only. They were not copied; this forecast uses the later 2026-09-05 anchor, new DRC activity and recomputed aggregates.

All epidemiological figures in this note trace to the repository files named above. Where a country-specific current event series is absent, the probability is explicitly a structural prior informed by the regional evidence.

## Neighbour set

The union of DRC and Uganda land-border neighbours, excluding the affected source countries, is:

`Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya`.

France and Germany are excluded: the spread summary records isolated imported or medically evacuated cases there, but neither country is a land-border neighbour of the source-country set. DRC and Uganda are also excluded from `neighbour_country` rows because they are the source countries. The geography is a static enumeration; geography alone is not treated as evidence of equal risk.

## Anchor and horizons

`forecast_date` is 2026-09-08 from the run context. The anchor is `anchor_date = 2026-09-05`, the latest reliable DRC numerical observation. The latest INSP report in the screened context/spread material is dated 2026-09-06 for the 2026-09-05 reporting day, confirming the outbreak's Sunday reporting cadence.

| Horizon | Horizon date | Days from anchor |
|---|---|---:|
| +1 | 2026-09-13 | 8 |
| +2 | 2026-09-20 | 15 |
| +3 | 2026-09-27 | 22 |
| +4 | 2026-10-04 | 29 |

Probabilities are cumulative: the chance that the event is observed by the end of the stated Sunday.

## Neighbour assessments and assigned probabilities

The sequences below are in horizon order `+1, +2, +3, +4` and are the values written to the CSV. These are evidence-adjusted structural priors because the repository has no current confirmed target-country event series.

| Neighbour | Imported case | Local transmission | Driver assessment and probability rationale |
|---|---|---|---|
| South Sudan | 0.12, 0.20, 0.28, 0.35 | 0.03, 0.07, 0.12, 0.17 | Highest assigned risk. WHO specifically identifies South Sudan as particularly exposed; the summaries describe northward expansion toward South Sudan and Uganda, sustained mobility/trade and the Ariwara–Aru–Mahagi corridor. Active DRC transmission and surveillance gaps support the upper importation prior. Local establishment is lower because an onward generation is additionally required and preparedness is a countervailing prior. |
| Rwanda | 0.10, 0.17, 0.24, 0.30 | 0.03, 0.05, 0.08, 0.12 | High direct-adjacency prior. Recent North Kivu confirmations, including activity in the current 2026-09-03 to 2026-09-05 material, keep the eastern DRC interface active; regional movement supports importation. The repository has no current Rwandan event entry, and border surveillance/preparedness are treated as reducing onward establishment. |
| Central African Republic | 0.06, 0.11, 0.17, 0.22 | 0.02, 0.03, 0.05, 0.08 | WHO names CAR as particularly exposed because of proximity and established mobility corridors. Recent DRC activity in Haut-Uele/Bas-Uele keeps this above a low prior, but the reviewed material gives less direct evidence of a currently active DRC–CAR corridor than for Uganda/South Sudan. Local transmission is discounted for the extra onward-generation requirement and preparedness uncertainty. |
| Burundi | 0.07, 0.12, 0.17, 0.21 | 0.02, 0.04, 0.06, 0.08 | Direct adjacency and regional movement create a meaningful importation prior. The current evidence is more concentrated in North Kivu and the northern/eastern expansion areas than in South Kivu, and no current Burundi event is recorded; those points keep Burundi below Rwanda. Local establishment is lower than importation because it requires a second generation and effective detection can interrupt it. |
| Tanzania | 0.05, 0.09, 0.14, 0.18 | 0.01, 0.03, 0.05, 0.07 | Land-border and regional movement support a moderate structural prior, including connectivity through Uganda and the Kivu region. No Tanzania event or directly named current route appears in the reviewed spread material. Preparedness and the lack of a target-country signal reduce local-transmission probability. |
| Kenya | 0.05, 0.09, 0.13, 0.17 | 0.01, 0.03, 0.05, 0.07 | Connectivity through Uganda and eastern DRC transport/mobility corridors supports a moderate importation prior. Uganda's surveillance and point-of-entry measures are countervailing evidence, while the repository records no Kenyan event. Local transmission is therefore kept substantially below importation. |
| Zambia | 0.03, 0.06, 0.09, 0.12 | 0.01, 0.02, 0.03, 0.04 | Lower structural prior: land adjacency is present, but the reviewed evidence names no current DRC–Zambia corridor or target-country signal. The values remain interior because regional movement and incomplete surveillance leave residual risk. |
| Angola | 0.02, 0.04, 0.07, 0.09 | 0.01, 0.02, 0.03, 0.04 | Lower prior because the current outbreak focus and named mobility corridors are in eastern/northern DRC, with no Angola event or current Angola-facing route in the reviewed material. Local establishment is further reduced by the absence of a target-country importation signal. |
| Republic of the Congo | 0.02, 0.04, 0.06, 0.08 | 0.01, 0.02, 0.03, 0.04 | Lowest assigned prior among the neighbours: the country is geographically farther from the active eastern/northern focus and no current DRC-facing corridor or target-country signal appears in the reviewed material. It remains above zero as a structural regional-risk allowance under incomplete surveillance. |

The local-transmission sequence is below the imported-case sequence in every cell. All sequences are cumulative and non-decreasing.

## ANY_NEIGHBOUR calculation

For each event and horizon I used the requested approximate-independence calculation on the nine displayed country probabilities:

`ANY_NEIGHBOUR = 1 − product(1 − p_i)`.

This independence assumption is only a calculation convention. A shared regional surge or common movement corridor would correlate country risks and could make this aggregate understate joint risk.

Hand calculations using the CSV probabilities are:

| Event/horizon | No-event product | 1 − product | Aggregate written | Max p / sum p |
|---|---:|---:|---:|---:|
| imported +1 | 0.88×0.90×0.94×0.93×0.95×0.95×0.97×0.98×0.98 = 0.5811 | 0.4189 | 0.42 | 0.12 / 0.42 |
| imported +2 | 0.80×0.83×0.89×0.88×0.91×0.91×0.94×0.96×0.96 = 0.3731 | 0.6269 | 0.63 | 0.20 / 0.83 |
| imported +3 | 0.72×0.76×0.83×0.83×0.86×0.87×0.91×0.93×0.94 = 0.2244 | 0.7756 | 0.78 | 0.28 / 1.26 |
| imported +4 | 0.65×0.70×0.78×0.79×0.82×0.83×0.88×0.91×0.92 = 0.1406 | 0.8594 | 0.86 | 0.35 / 1.62 |
| local +1 | 0.97×0.97×0.98×0.98×0.99×0.99×0.99×0.99×0.99 = 0.8594 | 0.1406 | 0.14 | 0.03 / 0.14 |
| local +2 | 0.93×0.95×0.97×0.96×0.97×0.97×0.98×0.98×0.98 = 0.7286 | 0.2714 | 0.27 | 0.07 / 0.28 |
| local +3 | 0.88×0.92×0.95×0.94×0.95×0.95×0.97×0.97×0.97 = 0.5955 | 0.4045 | 0.40 | 0.12 / 0.45 |
| local +4 | 0.83×0.88×0.92×0.92×0.93×0.93×0.96×0.96×0.96 = 0.4731 | 0.5269 | 0.53 | 0.17 / 0.71 |

The aggregate values satisfy `max_i p_i ≤ ANY_NEIGHBOUR ≤ sum_i p_i` at every event/horizon. The bounds remain true after rounding to two decimal places.

## Leading indicators

The most informative updates are confirmed cases and last-confirmed-case dates in DRC areas facing Uganda/Rwanda (including the Mahagi–Aru–Ariwara area and active North Kivu locations), and in Haut-Uele/Bas-Uele areas relevant to South Sudan/CAR. Also watch for any officially confirmed imported case in a forecast neighbour, movement or displacement along the named corridors, completeness of point-of-entry and contact-follow-up reporting, and whether border screening, referral coordination and preparedness remain functional. A confirmed target-country case would be an observed importation, not merely a revised prior.

## Key uncertainties

The DRC national series is current but national rather than border-specific, and reporting delays, retrospective harmonisation and incomplete surveillance may distort the apparent recent trajectory. The Uganda numerical series is older and its episode ended in the repository data, though its 15 imported and five local cases provide realized regional precedent. The nine target countries have no current event series in the reviewed spread summary, so their values are structural priors rather than fitted country-specific rates. Preparedness and reporting completeness are uneven across DRC border-facing areas, and the approximate-independence aggregate does not model correlation from a common regional shock. The task's source-country framing is retained even though Uganda's historical episode is reported as over in the repository summaries.

## Self-check

The CSV has the requested header, nine neighbours plus `ANY_NEIGHBOUR`, and 8 rows per country: 80 data rows in total. All probabilities are written to two decimal places within [0,1]; each country/event sequence is cumulative and non-decreasing; local transmission never exceeds imported case probability. The hand-calculated aggregate products and bound checks are shown above. DRC and Uganda occur only in `source_countries`, never as `neighbour_country` rows.
