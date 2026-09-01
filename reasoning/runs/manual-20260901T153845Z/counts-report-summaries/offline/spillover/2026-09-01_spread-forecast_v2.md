# BDBV cross-border spillover forecast — 2026-09-01

## Scope and definitions

This is a non-actionable, population-level forecast for the probability of observing an officially confirmed Bundibugyo virus (BDBV) event in a land-border neighbour of the currently affected countries. `imported_case` is at least one officially confirmed BDBV case detected in the target country by the cumulative horizon. `local_transmission` is sustained local transmission with at least one onward generation established by that horizon. These are judgemental scenario probabilities, not biological transmission parameters.

The source countries are `DRC;Uganda`; neither is a forecast target. The derived neighbour set is the union of their land-border neighbours, excluding DRC and Uganda:

`Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya`.

France and Germany were excluded because the spread summary records isolated imported or medically evacuated cases without land-border adjacency. The set is a static geography prior; the probability levels below are evidence-adjusted structural priors, not risks assigned from geography alone.

## Repository evidence read

I read the following frozen repository files:

* `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`. The latest row is 2026-08-30, with 6,100 cumulative confirmed cases, 2,950 cumulative confirmed deaths, 1,383 recoveries and 814 suspected cases in isolation. The metadata confirms 2026-08-30 as the latest date for the confirmed-case, confirmed-death and recovery series. Several other columns are unavailable or fallback-populated; they were not used for the forecast.
* `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json`. The latest Uganda observation is 2026-07-28: 20 cumulative confirmed cases, 2 deaths, 15 imported cases and 5 local cases. No later Uganda numerical row is present. The Uganda series and the context summaries describe a previous Uganda episode with no new case at the end of that series; it remains relevant as realized regional importation and onward-transmission precedent, not as a current target row.
* `data/context-summaries/context_summary.json`. WHO's 2026-08-16 assessment in this file says DRC risk remains very high and cross-border risk elevated, with Uganda, South Sudan and the Central African Republic particularly exposed because of proximity and established mobility corridors. The same summary describes movement by traders, miners, displaced people, humanitarian workers and other travellers, and identifies the Ariwara–Aru–Mahagi route toward Uganda and Eastern Equatoria, the Bunia–Tchomia Lake Albert route and Beni–Kasindi as cross-border pathways. It also records incomplete surveillance, weak or uneven contact follow-up and response-access constraints in parts of the affected area.
* `data/spread-summaries/spread_summary.json`. The latest records describe active DRC transmission through 2026-08-30, including recent confirmations in Wamba, Bas-Uélé and Ganga, with nearby active locations also recorded in North Kivu, Ituri and Tshopo. The summary records the historical extension from Ituri along the Niania axis into Haut-Uélé and Tshopo and the explicitly described warning of urban, riverine and cross-border diffusion. No confirmed event in any of the nine forecast neighbours is recorded in the read material.
* `data/npi-summaries/npi_summary.json`. This file records countervailing border and surveillance measures, including continued point-of-entry screening and enhanced surveillance in Uganda, strengthened border security and cross-border coordination, and preparedness activities in affected and high-risk areas. It also records that point-of-control functionality and response coverage were uneven in parts of DRC.
* `data/pharma-summaries/pharma_summary.json`. This file was read for completeness. It provided no country-specific spillover probability or target-country surveillance signal used here. Operational biological and clinical details were not used.
* `reasoning/2026-09-01_spread-forecast.md` and `prior_forecasts/spread/2026-09-01.csv` were read only as prior solutions for calibration and consistency checking. They were not copied as current outputs; the current file uses the newer 2026-08-30 anchor and recomputes the aggregate rows from the displayed country probabilities.

All epidemiological figures stated above are from the named repository files. The assigned probabilities are forecasts and are explicitly labelled as evidence-adjusted structural priors where no target-country event series exists.

## Anchor and horizons

`forecast_date` is 2026-09-01 from the run context. I use `anchor_date = 2026-08-30`, the latest reliable DRC confirmed case/death data row. The latest INSP report history in the context and spread summaries is published 2026-08-31 for the 2026-08-30 reporting day, which confirms the Sunday cadence used for the horizon endpoints. Uganda's numerical data are older, so the active DRC series supplies the current anchor while Uganda supplies recent importation precedent and current regional connectivity context.

| Horizon | Horizon date | Days from anchor |
|---|---|---:|
| +1 | 2026-09-06 | 7 |
| +2 | 2026-09-13 | 14 |
| +3 | 2026-09-20 | 21 |
| +4 | 2026-09-27 | 28 |

Probabilities are cumulative chances of observation by the end of the stated Sunday.

## Neighbour assessments and assigned probabilities

The probability sequences below are in horizon order `+1, +2, +3, +4` and are the values written to the CSV. Every row is an evidence-adjusted structural prior; the repository does not provide a current confirmed target-country event series for these nine countries.

| Neighbour | Imported case | Local transmission | Driver assessment and probability rationale |
|---|---:|---:|---|
| South Sudan | 0.11, 0.18, 0.25, 0.32 | 0.03, 0.06, 0.10, 0.14 | Highest risk. WHO specifically identifies South Sudan as particularly exposed; the Ariwara–Aru–Mahagi mobility corridor connects the DRC outbreak toward Uganda and Eastern Equatoria. Active DRC transmission and imperfect surveillance support a higher importation prior. Local establishment remains lower because it requires an onward generation and regional preparedness can interrupt spread. |
| Rwanda | 0.08, 0.14, 0.20, 0.26 | 0.02, 0.04, 0.07, 0.10 | Elevated direct-adjacency prior from active North Kivu and movement through the eastern DRC corridor. The summaries do not record a current Rwandan event, so this remains below the strongest Uganda/South Sudan corridor estimate. Border surveillance and preparedness lower local-transmission probability. |
| Burundi | 0.06, 0.11, 0.16, 0.21 | 0.02, 0.04, 0.06, 0.08 | Direct DRC adjacency and regional movement increase importation risk, but the evidence records South Kivu as comparatively quiet after its earlier episode, making the active North Kivu/Rwanda interface a stronger near-term signal. Preparedness and early detection keep local transmission below importation. |
| Central African Republic | 0.05, 0.09, 0.13, 0.17 | 0.01, 0.02, 0.04, 0.06 | WHO specifically names CAR as particularly exposed because of proximity and established mobility corridors. The level is moderated because no current CAR event or clearly named active DRC–CAR route is recorded in the read evidence; recent activity in northern/eastern DRC keeps the prior interior rather than negligible. |
| Tanzania | 0.05, 0.09, 0.13, 0.17 | 0.01, 0.03, 0.05, 0.07 | Land-border and regional movement create a meaningful structural prior, with indirect connectivity through Uganda and the Kivu corridor. No current Tanzania event or directly named active route appears in the summaries. Preparedness reduces local establishment relative to importation. |
| Kenya | 0.04, 0.08, 0.12, 0.16 | 0.01, 0.03, 0.05, 0.07 | Indirect connectivity through Uganda and eastern DRC transport routes supports a moderate importation prior. The repository records ongoing Ugandan screening and surveillance measures and no Kenyan event, so local transmission is assigned lower. |
| Zambia | 0.03, 0.06, 0.09, 0.12 | 0.01, 0.02, 0.03, 0.04 | Lower structural prior: land adjacency exists, but no current named DRC–Zambia corridor or target-country signal is reported. The four-week accumulation is retained above zero because regional movement and surveillance uncertainty persist. |
| Angola | 0.02, 0.04, 0.07, 0.09 | 0.01, 0.02, 0.03, 0.04 | Lower structural prior because the read summaries provide no current Angola-facing corridor or target-country signal. Local transmission is further reduced by the absence of an observed importation precedent in the current evidence. |
| Republic of the Congo | 0.02, 0.04, 0.06, 0.08 | 0.01, 0.02, 0.03, 0.04 | Lowest assigned prior among the neighbours: no current named DRC-facing corridor or target-country signal is present in the evidence, and the country is more distant from the active eastern transmission focus. It remains interior rather than zero because DRC transmission and reporting uncertainty are regional. |

`local_transmission` is below `imported_case` at every cell. The gap represents the additional requirement for an onward generation after an imported event, together with the countervailing effect of border surveillance, contact follow-up and preparedness.

## ANY_NEIGHBOUR calculation

For each event and horizon I used the requested approximate-independence calculation on the displayed neighbour probabilities:

`ANY_NEIGHBOUR = 1 - product(1 - p_i)`.

This is a calculation convention, not a claim that country risks are independent. A shared regional surge or common movement corridor would correlate them and may make this approximation understate joint risk.

Hand calculations using the CSV probabilities are:

| Event/horizon | No-event product | 1 − product | Aggregate written | Max p / sum p |
|---|---:|---:|---:|---:|
| imported +1 | 0.98×0.95×0.89×0.92×0.94×0.95×0.97×0.98×0.96 = 0.6212 | 0.3788 | 0.38 | 0.11 / 0.46 |
| imported +2 | 0.96×0.91×0.82×0.86×0.89×0.91×0.94×0.96×0.92 = 0.4140 | 0.5860 | 0.59 | 0.18 / 0.83 |
| imported +3 | 0.94×0.87×0.75×0.80×0.84×0.87×0.91×0.93×0.88 = 0.2671 | 0.7329 | 0.73 | 0.25 / 1.21 |
| imported +4 | 0.92×0.83×0.68×0.74×0.79×0.83×0.88×0.91×0.84 = 0.1695 | 0.8305 | 0.83 | 0.32 / 1.58 |
| local +1 | 0.99×0.99×0.97×0.98×0.98×0.99×0.99×0.99×0.99 = 0.8771 | 0.1229 | 0.12 | 0.03 / 0.13 |
| local +2 | 0.98×0.98×0.94×0.96×0.96×0.97×0.98×0.98×0.97 = 0.7518 | 0.2482 | 0.25 | 0.06 / 0.28 |
| local +3 | 0.97×0.96×0.90×0.93×0.94×0.95×0.97×0.97×0.95 = 0.6221 | 0.3779 | 0.38 | 0.10 / 0.46 |
| local +4 | 0.96×0.94×0.86×0.90×0.92×0.93×0.96×0.96×0.93 = 0.5122 | 0.4878 | 0.49 | 0.14 / 0.60 |

The aggregate values satisfy `max_i p_i ≤ ANY_NEIGHBOUR ≤ sum_i p_i` for every event and horizon, including after rounding to two decimals.

## Leading indicators

The most informative updates are confirmed cases and last-confirmed-case dates in Aru, Ariwara, Mahagi and Tchomia, plus Beni/North Kivu and the expanding Haut-Uélé, Bas-Uélé and Tshopo areas; any confirmed imported case in a forecast neighbour; movement or displacement along named corridors; point-of-entry reporting completeness; contact-follow-up completeness; and whether border screening, referral coordination and preparedness remain functional. A first confirmed case in a neighbour would replace the corresponding forward-risk estimate with an observed importation state.

## Key uncertainties

The DRC feed has missing/fallback fields after the latest report, so only the reliable confirmed-case, death and recovery fields were used for the 2026-08-30 anchor. Daily counts and location-level dates are affected by reporting delays, harmonisation and incomplete surveillance; silence in a neighbour is therefore not evidence of no infection. Uganda's numerical series is older and its episode has ended, while current DRC transmission preserves re-introduction risk. Most target-country values are structural priors because the repository contains no current target-country event series, and the approximate-independence aggregate does not model shared regional shocks.

## Self-check

The CSV at `forecasts/spread/2026-09-01_v2.csv` has the requested header and 9 forecast neighbours plus `ANY_NEIGHBOUR`, with 8 rows per country (80 data rows). All probabilities are between 0 and 1, cumulative sequences are non-decreasing, and local-transmission values do not exceed imported-case values. The aggregate products and bound checks are shown above. DRC and Uganda appear only in `source_countries`, never as `neighbour_country` rows.
