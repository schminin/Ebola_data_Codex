# BDBV cross-border spillover forecast — 2026-09-08

This is a non-actionable, population-level forecast of officially observed Bundibugyo virus disease (BDBV) events in the land-border neighbours of the two affected source countries. It is not a forecast for DRC or Uganda themselves. Probabilities are cumulative through the Sunday reporting week-ending shown in the CSV and are expert judgement calibrated to repository evidence, not a fitted transmission model.

## Scope, anchor and horizons

Affected source countries: `DRC;Uganda`.

The derived neighbour set is the union of the land-border neighbours of DRC and Uganda, with the affected source countries removed:

`Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya`.

DRC and Uganda are excluded from `neighbour_country` rows because they are the sources of spillover under the requested frame. France and Germany are excluded because the repository records isolated international cases/medical evacuation, not land-border neighbours. No other country is added.

The anchor is `2026-09-05`, the latest reliable affected-country surveillance date. `data/processed/DRC_numerical_data_daily.csv` records DRC at 6,604 cumulative confirmed cases and 3,175 cumulative confirmed deaths on that date; the accompanying metadata identifies the latest DRC source as the INSP report for the 2026-09-05 reporting day and notes that the latest row uses the available grid indicators with some suspected-case fields missing. Uganda remains a source country despite its older numerical snapshot: `data/processed/uganda/numerical_data_uganda_cases.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json` end on 2026-07-28 at 20 cumulative confirmed cases, and `data/spread-summaries/spread_summary.json` records the Uganda outbreak as ended on 2026-07-28. A later event in Uganda would therefore be a re-introduction, which is relevant to regional exposure but does not make Uganda a forecast target.

The latest affected-country situation-report history in `data/context-summaries/context_summary.json` includes the 2026-09-05 INSP report. The next Sunday week-endings on or after the 2026-09-08 forecast date are:

| Horizon | Week-ending | Days from anchor |
|---|---|---:|
| +1 | 2026-09-13 | 8 |
| +2 | 2026-09-20 | 15 |
| +3 | 2026-09-27 | 22 |
| +4 | 2026-10-04 | 29 |

## Repository evidence used

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`: latest DRC surveillance date and cumulative confirmed-case/death values.
- `data/processed/uganda/numerical_data_uganda_cases.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json`: Uganda's latest numerical snapshot and 2026-07-28 dashboard date.
- `data/spread-summaries/spread_summary.json`: latest high-level spread records. DRC remains active; the latest entries include Aru through 2026-08-28, Tchomia through 2026-09-03, Mutwanga through 2026-08-31, and active cases in multiple North Kivu, Ituri, Haut-Uélé, Bas-Uélé and Tshopo locations through 2026-09-05. It also records the prior DRC-to-Uganda importation pathway and the end of the Uganda episode.
- `data/context-summaries/context_summary.json`: WHO, Africa CDC and INSP summaries describing continued regional cross-border risk, the Ariwara–Aru–Mahagi corridor toward Uganda's West Nile region and Eastern Equatoria in South Sudan, the Bunia–Nizi–Mahagi and Bunia–Tchomia pathways, the Beni–Kasindi pathway, active geographic extension and weak/incomplete response reporting. The same file records late reporting of point-of-entry refusals and response constraints in several DRC provinces.
- `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv`, its raw source, and `data/processed/README_bdbv2026_mobility_data.md`: static passenger means entering Uganda through seven mapped Uganda-side crossings. Weekly volumes are Goli–Mahagi 4,150, Ntoroko Main 1,846, Odramacaku–Ariwara 3,137, Vurra–Aru 3,964, Busanza 919, Busunga 9,158 and Mpondwe–Mutwanga 7,326. The README states that these are partial, static means with unknown averaging dates and are an exposure covariate, not current forcing data.
- `data/web_research/flexible_summary.json` and `data/web_research/other_findings_summary.json`: an earlier published WHO stochastic-model summary gives 12-week importation probabilities of Uganda 94.2%, South Sudan 69.3%, Rwanda 8.6% and Burundi 2.0%, and a later integrated spatial preprint ranks South Sudan, Rwanda, Kenya, Tanzania, Zambia, Burundi, Angola and CAR among higher-risk destinations while identifying larger readiness gaps in South Sudan, Burundi and CAR. These are calibration/context anchors, not direct four-week probabilities; Uganda's earlier value is not copied because Uganda is excluded from the target set and its outbreak has since ended.
- `data/npi-summaries/npi_summary.json`, `data/web_research/effectiveness_summary.json` and `data/web_research/acceptance_summary.json`: high-level evidence of point-of-entry screening, preparedness activity and countervailing border measures, alongside refusals, incomplete reporting, community resistance and response disruption. Only population-health findings were used.
- The prior `reasoning/2026-09-01_spread-forecast_v2.md` and `prior_forecasts/spread/2026-09-01_v2.csv` were consulted for calibration and comparison only. Their values were not copied as current output.

No operational biological, laboratory, clinical-treatment or protocol-like material was used.

## Probability definitions and assignment method

`imported_case` is the cumulative probability that at least one officially confirmed BDBV case is detected in the named neighbour by the end of the stated week. `local_transmission` is the cumulative probability that sustained local transmission, defined here as at least one onward generation beyond an imported case, is established in the named neighbour by that horizon. These are probabilities of observed/reportable events, not probabilities of all infections; local-transmission probabilities also reflect the chance that a chain is detected and established in surveillance.

The assignments combine: (1) the latest active DRC border-facing locations and recency of their cases; (2) the explicitly documented movement corridors and the prior Uganda importation precedent; (3) the static crossing connectivity above; (4) regional risk and preparedness rankings; and (5) screening, readiness and response constraints. A regional surge would correlate countries' risks, so the aggregate below is only an approximate-independence calculation. Where the repository does not provide a direct current corridor or quantified flow for a country, the country ranking is explicitly a structural prior moderated by the regional evidence.

| Neighbour | Imported case (+1,+2,+3,+4) | Local transmission (+1,+2,+3,+4) | Driver assessment and probability rationale |
|---|---:|---:|---|
| South Sudan | 0.13, 0.22, 0.31, 0.40 | 0.03, 0.06, 0.10, 0.14 | Highest target risk. The repository explicitly links the Aru–Ariwara–Mahagi corridor to Uganda's West Nile region and onward to Eastern Equatoria, and the earlier 12-week WHO model gave South Sudan 69.3%. Current DRC activity on the Uganda-facing axis, sustained mobility and regional readiness gaps raise the four-week estimate; screening, preparedness and the fact that the route is not a direct quantified South Sudan flow measure counterbalance it. |
| Central African Republic | 0.06, 0.11, 0.16, 0.22 | 0.01, 0.02, 0.04, 0.08 | Direct adjacency to active northern DRC provinces and the integrated regional ranking support elevated risk. Bas-Uélé and Haut-Uélé activity, incomplete point-of-entry reporting and response constraints increase uncertainty and possible under-detection. No current CAR-specific flow series is in the repository, so the country-specific level is partly a structural prior; preparedness activity is a counterweight. |
| Rwanda | 0.05, 0.09, 0.14, 0.18 | 0.01, 0.02, 0.04, 0.06 | Direct adjacency to North Kivu and the earlier WHO 12-week estimate of 8.6% support a moderate-to-high neighbouring risk. North Kivu remains active, including recent activity in the broader Beni/Mutwanga corridor, while border screening and preparedness moderate the estimate. The current data do not quantify a Rwanda-specific four-week flow, so the final level is partly a structural prior. |
| Kenya | 0.04, 0.08, 0.12, 0.16 | 0.01, 0.02, 0.03, 0.05 | Regional connectivity through Uganda and the documented Kenya preparedness assessment support a non-trivial risk. The country is in the integrated high-risk destination set, but no current Kenya-specific land-flow series or active DRC–Kenya corridor is quantified in the repository. The level is therefore a structural prior informed by regional connectivity and readiness. |
| Tanzania | 0.03, 0.06, 0.09, 0.12 | 0.01, 0.01, 0.02, 0.04 | The integrated regional ranking places Tanzania among higher-risk destinations, and it is connected to the wider East African movement network. No current Tanzania-facing source corridor is quantified; regional preparedness and screening are counterweights. Country-specific values are a structural prior. |
| Zambia | 0.02, 0.04, 0.07, 0.10 | 0.01, 0.01, 0.02, 0.03 | DRC adjacency and the integrated regional ranking provide a plausible route, but the repository has no active Zambia-facing source zone, realized importation precedent or current quantified flow. This is a lower structural prior than the eastern/northeastern corridors, with regional preparedness moderating it. |
| Burundi | 0.02, 0.03, 0.05, 0.08 | 0.01, 0.01, 0.02, 0.03 | Direct regional adjacency, refugee-movement context and the integrated ranking support non-zero risk; the earlier WHO 12-week estimate was only 2.0%. Preparedness financing and screening reduce the observed-event probability, while readiness gaps and regional mobility keep it above the lowest tier. The four-week country level remains partly structural. |
| Angola | 0.01, 0.02, 0.04, 0.06 | 0.01, 0.01, 0.01, 0.02 | DRC adjacency and the integrated regional ranking support a small risk. The repository does not identify a current western DRC-to-Angola corridor or a realized importation precedent. Values are a low structural prior, retained above zero because the regional outbreak is active and movement is not fully observed. |
| Republic of the Congo | 0.01, 0.02, 0.03, 0.04 | 0.01, 0.01, 0.01, 0.02 | Lowest estimate. The repository's active transmission and named mobility corridors are concentrated in eastern and northeastern DRC, far from this western neighbour. Direct adjacency and incomplete observation keep the risk non-zero; the country-specific level is primarily a structural prior. |

The one- to four-week sequences are cumulative and non-decreasing. Local-transmission values are below or equal to imported-case values at every horizon.

## ANY_NEIGHBOUR calculation

For each event and horizon I used the requested approximate-independence calculation over the nine neighbours, using the displayed two-decimal country probabilities:

`P(ANY_NEIGHBOUR) = 1 - product_i(1 - p_i)`.

The order of factors is Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola and Kenya.

### Imported case

- +1: `1 - (.99*.94*.87*.95*.98*.97*.98*.99*.96) = 1 - 0.680983 = 0.319017 -> 0.32`.
- +2: `1 - (.98*.89*.78*.91*.97*.94*.96*.98*.92) = 1 - 0.488581 = 0.511419 -> 0.51`.
- +3: `1 - (.97*.84*.69*.86*.95*.91*.93*.96*.88) = 1 - 0.328398 = 0.671602 -> 0.67`.
- +4: `1 - (.96*.78*.60*.82*.92*.88*.90*.94*.84) = 1 - 0.211959 = 0.788041 -> 0.79`.

Bounds check before rounding: +1 `0.13 <= 0.319017 <= 0.37`; +2 `0.22 <= 0.511419 <= 0.67`; +3 `0.31 <= 0.671602 <= 1.01`; +4 `0.40 <= 0.788041 <= 1.36`.

### Local transmission

- +1: `1 - (.99*.99*.97*.99*.99*.99*.99*.99*.99) = 1 - 0.895062 = 0.104938 -> 0.10`.
- +2: `1 - (.99*.98*.94*.98*.99*.99*.99*.99*.98) = 1 - 0.841360 = 0.158640 -> 0.16`.
- +3: `1 - (.99*.96*.90*.96*.98*.98*.98*.99*.97) = 1 - 0.742173 = 0.257827 -> 0.26`.
- +4: `1 - (.98*.92*.86*.94*.97*.96*.97*.98*.95) = 1 - 0.612921 = 0.387079 -> 0.39`.

Bounds check before rounding: +1 `0.03 <= 0.104938 <= 0.11`; +2 `0.06 <= 0.158640 <= 0.16`; +3 `0.10 <= 0.257827 <= 0.27`; +4 `0.14 <= 0.387079 <= 0.47`.

The independence assumption is a simplifying approximation. A common regional surge would positively correlate country risks, while border controls and shared response measures could also correlate them in the opposite direction. The aggregate should therefore be used as a transparent calculation from the country judgements, not as a calibrated joint model.

## Leading indicators to watch

Watch new confirmed cases and days since last case in Aru, Ariwara, Mahagi, Tchomia, Mutwanga and other border-facing DRC zones; confirmed cases or alerts among travellers; any re-introduction signal in Uganda; and importation or linked contacts in South Sudan, CAR or Rwanda. Track movement through Uganda-facing crossings, noting that the repository mobility extract is static and partial. Also watch point-of-entry screening/refusal reporting, alert and contact-follow-up completeness, response access and treatment/isolation capacity in newly affected DRC provinces, and changes in preparedness or border measures in neighbouring countries.

## Key uncertainties

The DRC latest row has missing suspected-case fields, Uganda's numerical snapshot is older than the DRC anchor, and the spread summaries contain reporting delays, reconciliation issues and incomplete point-of-entry/contact denominators. Mobility measures are static, partial and in the cross-border extract measure passengers entering Uganda rather than all departures from DRC; they should not be treated as current weekly forcing. Several neighbour-specific rankings lack direct current flow or active-zone evidence and are labelled structural priors above. Finally, these are probabilities of officially confirmed observed events, so delayed detection, reporting completeness and preparedness affect the outcome; the approximate-independence aggregate does not represent the likely correlation structure of a regional outbreak.

