# BDBV cross-border spillover forecast — 2026-09-15

This is a non-actionable, population-level forecast of officially observed Bundibugyo virus disease (BDBV) events in the land-border neighbours of the two affected source countries. It is not a forecast for DRC or Uganda themselves. Probabilities are cumulative through the Sunday reporting week-ending in the CSV and are transparent expert judgement calibrated to repository evidence, not a fitted transmission model.

## Scope, anchor and horizons

Affected source countries: `DRC;Uganda`.

The union of the land-border neighbours of DRC and Uganda, after removing the affected source countries, is:

`Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya`.

DRC and Uganda are excluded from target rows because they are the spillover sources under the requested frame. France and Germany are excluded because the repository describes isolated international imported/medevac cases rather than land-border neighbours. No other country is added.

The anchor is **2026-09-12**, the latest reliable affected-country surveillance date. `data/processed/DRC_numerical_data_daily.csv` records DRC at 7,200 cumulative confirmed cases, 3,475 cumulative confirmed deaths and 1,712 recoveries on that date; `data/processed/DRC_numerical_data_daily_metadata.json` identifies the corresponding INSP report and date. Uganda's processed numerical files end on 2026-07-28 at 20 cumulative confirmed cases, including 15 imported and 5 local cases in the numerical snapshot, and `data/spread-summaries/spread_summary.json` records the Uganda episode as ended on that date. Uganda remains a source country because the requested frame fixes DRC and Uganda as the affected-country sources; it is not a forecast target.

The latest affected-country situation-report history in `data/context-summaries/context_summary.json` includes the report for data on 2026-09-12, published/recorded with report date 2026-09-13. The next Sunday reporting week-endings on or after the forecast date 2026-09-15 are:

| Horizon | Horizon date | Days from anchor |
|---|---|---:|
| +1 | 2026-09-20 | 8 |
| +2 | 2026-09-27 | 15 |
| +3 | 2026-10-04 | 22 |
| +4 | 2026-10-11 | 29 |

## Evidence used

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`: latest DRC surveillance date and cumulative values.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json`: Uganda's latest available numerical snapshot and its 2026-07-28 endpoint.
- `data/spread-summaries/spread_summary.json`: current high-level geographic spread. It records active transmission in Tchomia and Mutwanga through 2026-09-12, Aru through 2026-08-28, and broader continuing activity in DRC; Mahagi is classified silent in the WHO 2026-09-06 update. The file describes Aru/Ariwara/Mahagi as the Uganda- and South-Sudan-facing corridor and Tchomia as part of the Bunia–Tchomia Lake Albert corridor.
- `data/context-summaries/context_summary.json`: INSP, WHO and Africa CDC summaries describing continued regional cross-border risk, population movement and trade, cross-border corridors, geographic extension, uneven point-of-entry operations, incomplete reporting and response constraints. The latest entries also record low entry of point-of-entry alerts in Ituri and incomplete ascertainment at Tchomia/Mahagi points of control.
- `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv`, `data/raw/bdbv2026_mobility_data/data/cross-border-movements/README.md` and `data/processed/README_bdbv2026_mobility_data.md`: partial static Uganda-entry exposure covariates. The mapped weekly means are Mahagi/Goli 4,150, Ariwara/Odramacaku 3,137, Aru/Vurra 3,964, Mutwanga/Mpondwe 7,326, Kamango/Busunga 9,158, Boga/Ntoroko Main 1,846 and Binza/Busanza 919. The README states these are Uganda-side passenger means with unknown averaging dates, not a complete crossing inventory or current weekly forcing series.
- `data/web_research/flexible_summary.json`: the published WHO stochastic-model summary gives 12-week importation probabilities of 69.3% for South Sudan, 8.6% for Rwanda and 2.0% for Burundi. The same file records an integrated spatial preprint ranking South Sudan, Rwanda, Kenya, Tanzania, Zambia, Burundi, Angola and CAR among higher-risk destinations, with the largest readiness gaps in South Sudan, Burundi and CAR. These are calibration/context anchors, not copied four-week probabilities; Uganda is excluded as a target.
- `data/npi-summaries/npi_summary.json`, `data/web_research/effectiveness_summary.json` and `data/web_research/acceptance_summary.json`: high-level evidence of screening, preparedness and border measures, alongside incomplete contact/point-of-entry reporting, community and access constraints, and response disruption. Only population-health findings were used.
- `reasoning/2026-09-08_spread-forecast.md` and `prior_forecasts/spread/2026-09-08.csv`: previous forecast consulted for calibration and comparison only; no prior value was copied as a current output.

No operational biological, laboratory, clinical-treatment or protocol-like material was used.

## Probability definitions and assignment method

`imported_case` is the cumulative probability that at least one officially confirmed BDBV case is detected in the named neighbour by the end of the stated week. `local_transmission` is the cumulative probability that sustained local transmission, defined here as at least one onward generation beyond an imported case, is established in the named neighbour by that horizon. These are probabilities of observed/reportable events, not all infections; local-transmission probabilities also include the chance that a chain is detected and established in surveillance.

The assignments weigh: (1) active DRC transmission and the recency of border-facing locations; (2) named movement/trade corridors and realized DRC-to-Uganda importation precedent in the repository; (3) the partial static crossing exposure data; (4) published regional risk/readiness calibration; and (5) countervailing screening, preparedness and reporting controls. Each sequence is cumulative; later values add time for importation and detection. Where the repository does not provide a current country-specific corridor or flow, the level is explicitly a structural prior moderated by the regional evidence.

| Neighbour | Imported case (+1,+2,+3,+4) | Local transmission (+1,+2,+3,+4) | Driver assessment and probability rationale |
|---|---:|---:|---|
| South Sudan | 0.15, 0.25, 0.35, 0.44 | 0.04, 0.08, 0.13, 0.18 | Highest target risk. The repository explicitly links the Aru–Ariwara–Mahagi corridor through Uganda's West Nile region toward Eastern Equatoria, and the WHO model anchor is the highest non-Uganda country value at 69.3% over 12 weeks. Active DRC transmission and regional readiness gaps support the upper tier; incomplete point-of-entry reporting and preparedness activity are counterweights. The four-week values are a calibrated judgement, not a conversion of the 12-week figure. |
| Central African Republic | 0.07, 0.12, 0.18, 0.24 | 0.01, 0.03, 0.05, 0.08 | Direct adjacency to active northern DRC provinces, continued geographic extension toward Haut-Uele/Bas-Uele, the regional risk ranking and a large readiness gap support elevated risk. No current CAR-specific flow or realized importation series is present, so the country-specific level is partly a structural prior; preparedness activity and distance from the most active eastern corridors moderate it. |
| Rwanda | 0.06, 0.11, 0.16, 0.21 | 0.01, 0.03, 0.05, 0.07 | Direct adjacency to North Kivu and the earlier WHO 12-week anchor of 8.6% support a moderate-high risk. Active North Kivu transmission, including the Mutwanga/Beni-facing area, and wider regional mobility increase exposure; screening and preparedness reduce the probability of an observed importation. No current Rwanda-specific flow series is quantified, so the level remains partly structural. |
| Kenya | 0.04, 0.08, 0.13, 0.17 | 0.01, 0.02, 0.04, 0.06 | Kenya is in the integrated regional high-risk set and is connected through Uganda and the broader eastern movement network. The repository does not quantify a current Kenya-specific land corridor from the active DRC zones, so this is a structural prior informed by regional connectivity and preparedness, with local transmission kept below importation because onward establishment requires an observed chain. |
| Tanzania | 0.03, 0.06, 0.09, 0.13 | 0.01, 0.02, 0.03, 0.05 | Tanzania is in the integrated regional high-risk set and connected to the wider East African network, but no current Tanzania-facing source corridor is quantified. The country-specific level is a structural prior, moderated downward by distance from the most active DRC border corridors and by preparedness/screening. |
| Zambia | 0.02, 0.04, 0.07, 0.11 | 0.01, 0.02, 0.03, 0.04 | DRC adjacency and the integrated regional ranking provide a plausible route, but the repository has no current Zambia-facing source-zone flow or realized importation precedent. This is a lower structural prior than the eastern and northeastern corridors, with regional preparedness as a counterweight. |
| Burundi | 0.02, 0.04, 0.06, 0.09 | 0.01, 0.02, 0.03, 0.04 | Direct regional adjacency, displacement context, the integrated ranking and the WHO 12-week anchor of 2.0% support non-zero risk. Readiness gaps and regional mobility keep it above the lowest tier, while screening and the absence of a current quantified Burundi-facing source corridor limit the estimate. The four-week country level is partly structural. |
| Angola | 0.01, 0.02, 0.04, 0.06 | 0.01, 0.01, 0.02, 0.03 | DRC adjacency and the integrated regional ranking support a small risk. The repository does not identify a current western DRC-to-Angola corridor or realized importation precedent; values are therefore a low structural prior, retained above zero because the regional outbreak remains active and movement is incompletely observed. |
| Republic of the Congo | 0.01, 0.02, 0.03, 0.04 | 0.01, 0.01, 0.02, 0.02 | Lowest estimate. Named active corridors and current transmission are concentrated in eastern and northeastern DRC, far from this western neighbour. Direct adjacency and incomplete observation keep the probability non-zero; the country-specific level is primarily a structural prior. |

The low values for several distant neighbours should not be read as evidence of no risk: they reflect limited repository evidence for a direct current route and the requested requirement to retain differentiated interior probabilities.

## ANY_NEIGHBOUR calculation

I used the requested approximate-independence calculation over the nine neighbours, using the displayed two-decimal country probabilities:

`P(ANY_NEIGHBOUR) = 1 - product_i(1 - p_i)`.

The order of factors is Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola and Kenya. A regional surge would positively correlate risks, so this is a transparent approximation rather than a calibrated joint model.

### Imported case

- +1: `1 - (.99*.93*.85*.94*.98*.97*.98*.99*.96) = 1 - 0.651321 = 0.348679 -> 0.35`.
- +2: `1 - (.98*.88*.75*.89*.96*.94*.96*.98*.92) = 1 - 0.449619 = 0.550381 -> 0.55`.
- +3: `1 - (.97*.82*.65*.84*.94*.91*.93*.96*.87) = 1 - 0.288550 = 0.711450 -> 0.71`.
- +4: `1 - (.96*.76*.56*.79*.91*.87*.89*.94*.83) = 1 - 0.177442 = 0.822558 -> 0.82`.

The unrounded bounds checks are: +1 `0.15 <= 0.348679 <= 0.41`; +2 `0.25 <= 0.550381 <= 0.74`; +3 `0.35 <= 0.711450 <= 1.11`; +4 `0.44 <= 0.822558 <= 1.49`.

### Local transmission

- +1: `1 - (.99*.99*.96*.99*.99*.99*.99*.99*.99) = 1 - 0.885835 = 0.114165 -> 0.11`.
- +2: `1 - (.99*.97*.92*.97*.98*.98*.98*.99*.98) = 1 - 0.782539 = 0.217461 -> 0.22`.
- +3: `1 - (.98*.95*.87*.95*.97*.97*.97*.98*.96) = 1 - 0.661614 = 0.338386 -> 0.34`.
- +4: `1 - (.98*.92*.82*.93*.96*.95*.96*.97*.94) = 1 - 0.548879 = 0.451121 -> 0.45`.

The unrounded bounds checks are: +1 `0.04 <= 0.114165 <= 0.12`; +2 `0.08 <= 0.217461 <= 0.24`; +3 `0.13 <= 0.338386 <= 0.40`; +4 `0.18 <= 0.451121 <= 0.57`.

All aggregate values in the CSV are rounded to two decimal places after calculation. Country probabilities are non-decreasing by horizon, and every local-transmission probability is no greater than its corresponding imported-case probability.

## Leading indicators to watch

Watch new confirmed cases and days since the last case in Tchomia, Mutwanga, Aru, Ariwara, Mahagi and other DRC border-facing zones; alerts or confirmed cases among travellers; any re-introduction signal in Uganda; and importation or linked contacts in South Sudan, CAR or Rwanda. Track movement through Uganda-facing crossings, while treating the static partial passenger extract as an exposure covariate only. Also watch point-of-entry reporting completeness, alert investigation and contact follow-up, response access, and preparedness or border-control changes in each neighbour.

## Key uncertainties

DRC and Uganda are not equally current: the DRC series reaches 2026-09-12, while Uganda's numerical snapshot ends 2026-07-28. The spread summaries contain reconciliations, reporting delays and silent-versus-ended classifications; the point-of-entry evidence is partial, static, Uganda-entry oriented and has unknown averaging dates. Country-specific evidence is strongest for South Sudan, Rwanda and the Uganda-facing corridor; estimates for CAR, Kenya, Tanzania, Zambia, Burundi, Angola and Republic of the Congo are more dependent on structural priors. Finally, these are probabilities of officially confirmed observed events, so detection delay, reporting completeness and preparedness affect the outcome, and the approximate-independence aggregate does not represent the likely correlation structure of a regional outbreak.
