# BDBV cross-border spillover forecast — 2026-09-01

This is a non-actionable, population-level forecast of officially observed BDBV events in the land-border neighbours of the two affected source countries. It is not a forecast for DRC or Uganda themselves. Values are cumulative probabilities through each Sunday week-ending and are expert judgement calibrated to the repository evidence, not a fitted transmission model.

## Scope, anchor and horizons

Affected source countries: `DRC;Uganda`. The derived target set is the union of their land-border neighbours, excluding the affected countries: Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola and Kenya. France and Germany are excluded because the repository records isolated international cases/medical evacuations without land-border adjacency; DRC and Uganda are excluded because they are the sources, not targets.

The anchor is 2026-08-30. `data/processed/DRC_numerical_data_daily.csv` ends on that date at 6,100 cumulative confirmed cases and 2,950 confirmed deaths, and its metadata identifies the 2026-08-30 INSP report as the latest DRC update. Uganda's latest repository snapshot, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, is 2026-07-28 with 20 cumulative confirmed cases and 2 deaths; its metadata records the 2026-07-28 dashboard date, and `data/context-summaries/context_summary.json` records Uganda's outbreak declaration on that date. The DRC date is therefore the latest reliable affected-country anchor; Uganda remains a source country because reintroduction exposure is part of the regional spillover setting.

The next Sunday reporting week-endings on or after the 2026-09-01 run date are:

| Horizon | Week-ending | Days from anchor |
|---|---|---:|
| +1 | 2026-09-06 | 7 |
| +2 | 2026-09-13 | 14 |
| +3 | 2026-09-20 | 21 |
| +4 | 2026-09-27 | 28 |

## Repository evidence used

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`: latest DRC numerical date and cumulative surveillance values.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json`: Uganda's latest numerical snapshot and outbreak status context.
- `data/spread-summaries/spread_summary.json`: DRC remained active through 2026-08-30. It records recent confirmed cases in the Uganda-facing Aru zone on 2026-08-28 and Tchomia on 2026-08-29, active Bas-Uélé zones including Ganga and Bas-Uélé through 2026-08-30, and active North Kivu zones including Mutwanga on 2026-08-21 and Biena/Manguredjipa on 2026-08-26. The same file records Uganda as ended and records the prior DRC-to-Uganda importation pathway.
- `data/context-summaries/context_summary.json`: WHO/Africa CDC/INSP summaries classify the regional risk as high; describe the Ariwara–Aru–Mahagi corridor as linking DRC to Uganda's West Nile region and onward to Eastern Equatoria in South Sudan; identify the Bunia–Nizi–Mahagi and Beni–Kasindi pathways; describe sustained mobility and geographic extension; and document Uganda's high reintroduction risk. The repository also records South Sudan, Kenya and Tanzania as higher-priority preparedness settings, with Rwanda, Burundi and CAR in the next regional readiness tier.
- `data/processed/README_bdbv2026_mobility_data.md`, `data/raw/bdbv2026_mobility_data/data/cross-border-movements/README.md`, `data/raw/bdbv2026_mobility_data/data/cross-border-movements/raw/cross-border.csv` and `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv`: a partial static extract of seven Uganda-side crossings, totalling 4,357 mean daily and 30,500 mean weekly passengers. Mapped weekly volumes include Busunga–Kamango 9,158, Mpondwe–Mutwanga 7,326, Goli–Mahagi 4,150, Vurra–Aru 3,964 and Odramacaku–Ariwara 3,137. These are historical/static reference values, not current forcing data.
- `data/web_research/flexible_summary.json`: the published high-level WHO modelling summary gives earlier 12-week importation probabilities of Uganda 94.2%, South Sudan 69.3%, Rwanda 8.6% and Burundi 2.0%, and cautions that projections move when confirmed-case totals are revised. It also records IOM support for more than 12.2 million screenings at 223 points of entry/control across affected and at-risk countries; this is response-footprint evidence, not a current flow estimate.
- `data/npi-summaries/npi_summary.json`, `data/web_research/effectiveness_summary.json`, `data/web_research/acceptance_summary.json` and `data/web_research/other_findings_summary.json`: high-level countervailing evidence of PoE screening, preparedness and response activity, alongside incomplete reporting, community resistance, insecurity and response disruptions. Only population-health findings were used.
- `prior_forecasts/spread/2026-09-01.csv` and the prior reasoning file were consulted only for calibration and comparison. Their values were not copied as the current output.

## Probability method

For each country, imported-case values are cumulative judgemental probabilities for at least one officially confirmed BDBV case detected by the horizon. Local-transmission values are cumulative judgemental probabilities that at least one onward generation beyond an imported case is established by the horizon; they are lower than or equal to the corresponding imported-case value. The four weekly values are constrained to be non-decreasing. The assignments combine the latest active-zone dates, named corridors, static crossing connectivity, realized DRC-to-Uganda importation precedent, the earlier published model as a calibration anchor, regional risk, and countervailing screening/readiness. Where the repository does not provide a country-specific active corridor or current flow, the relative ranking is explicitly a structural prior rather than a measured country-specific rate.

| Neighbour | Imported case (+1,+2,+3,+4) | Local transmission (+1,+2,+3,+4) | Driver assessment |
|---|---:|---:|---|
| South Sudan | 0.11, 0.19, 0.28, 0.35 | 0.03, 0.06, 0.10, 0.15 | Highest risk: the repository explicitly connects the active Aru–Ariwara–Mahagi corridor to Eastern Equatoria, and both South Sudan and Uganda are identified as high-risk importation settings. Recent DRC activity and surveillance gaps raise risk; preparedness deployments and border measures reduce it. |
| Central African Republic | 0.04, 0.07, 0.11, 0.15 | 0.01, 0.02, 0.04, 0.06 | Elevated structural risk from direct adjacency and current activity in Bas-Uélé/Haut-Uélé, with CAR named in the regional high-risk discussion. The repository provides less direct quantified flow evidence than for Uganda-facing crossings, while preparedness is a counterweight. |
| Rwanda | 0.04, 0.07, 0.10, 0.14 | 0.01, 0.02, 0.03, 0.05 | Direct adjacency to active North Kivu and an earlier published 12-week estimate of 8.6% support a moderate risk. Continued North Kivu activity raises it; preparedness and the absence of a current Rwanda-specific flow series moderate it. |
| Kenya | 0.04, 0.06, 0.09, 0.12 | 0.01, 0.02, 0.03, 0.05 | Uganda-linked regional connectivity and inclusion in the preparedness/screening footprint support a low-to-moderate risk. Kenya readiness work is documented, but no direct current DRC-facing corridor or current flow is quantified. This ordering is partly a structural prior. |
| Tanzania | 0.03, 0.05, 0.07, 0.09 | 0.01, 0.02, 0.03, 0.04 | Direct regional adjacency and preparedness/screening activity give a non-zero risk, but the repository does not identify a current Tanzania-facing source corridor. Values are a structural prior moderated by controls. |
| Zambia | 0.02, 0.04, 0.06, 0.08 | 0.01, 0.01, 0.02, 0.03 | DRC adjacency and regional preparedness provide a route, but no active Zambia-facing source corridor or realized importation is documented. Structural prior, lower than eastern/northeastern corridors. |
| Burundi | 0.02, 0.03, 0.04, 0.06 | 0.01, 0.01, 0.02, 0.03 | Direct regional adjacency and preparedness footprint support non-zero risk; the earlier published country estimate was only 2.0% over 12 weeks and no current Burundi-facing corridor is quantified. Structural prior. |
| Angola | 0.01, 0.02, 0.03, 0.05 | 0.01, 0.01, 0.02, 0.03 | DRC adjacency and preparedness work support a small structural risk. No current western source corridor or realized importation precedent is documented in the repository. |
| Republic of the Congo | 0.01, 0.02, 0.03, 0.04 | 0.01, 0.01, 0.02, 0.02 | Lowest structural estimate: the repository's active transmission and named corridors are concentrated in eastern/northeastern DRC, far from this western neighbour. Regional screening and possible onward movement keep the estimate non-zero. |

These are probabilities of observed/reportable events, not probabilities of all infections. The local-transmission values are also affected by detection and response capacity; they are not biological parameters.

## ANY_NEIGHBOUR calculation

I used the requested approximate-independence calculation over the nine neighbours, using the displayed two-decimal country probabilities:

`P(ANY) = 1 - product_i(1 - p_i)`.

This is a simplifying assumption. A regional surge would positively correlate risks, so the aggregate should not be read as a precise joint probability. The hand arithmetic is:

### Imported case

- +1: `1 - (.99*.96*.89*.96*.98*.97*.98*.99*.96) = 1 - 0.718949 = 0.281051 -> 0.28`.
- +2: `1 - (.98*.93*.81*.93*.97*.95*.96*.98*.94) = 1 - 0.559496 = 0.440504 -> 0.44`.
- +3: `1 - (.97*.89*.72*.90*.96*.93*.94*.97*.91) = 1 - 0.414412 = 0.585588 -> 0.59`.
- +4: `1 - (.96*.85*.65*.86*.94*.91*.92*.95*.88) = 1 - 0.300100 = 0.699900 -> 0.70`.

The order of factors is Republic of the Congo, CAR, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola and Kenya. Each aggregate is between the largest country probability and the sum of country probabilities: +1 `0.11 <= 0.281051 <= 0.32`; +2 `0.19 <= 0.440504 <= 0.50`; +3 `0.28 <= 0.585588 <= 0.81`; +4 `0.35 <= 0.699900 <= 1.08`.

### Local transmission

- +1: `1 - (.99*.99*.97*.99*.99*.99*.99*.99*.99) = 1 - 0.895062 = 0.104938 -> 0.10`.
- +2: `1 - (.99*.98*.94*.98*.98*.98*.99*.99*.98) = 1 - 0.832862 = 0.167138 -> 0.17`.
- +3: `1 - (.98*.96*.90*.97*.98*.97*.98*.98*.97) = 1 - 0.727333 = 0.272667 -> 0.27`.
- +4: `1 - (.98*.94*.85*.95*.97*.96*.97*.97*.95) = 1 - 0.619165 = 0.380835 -> 0.38`.

The local-transmission aggregates satisfy the same bounds: +1 `0.03 <= 0.104938 <= 0.11`; +2 `0.06 <= 0.167138 <= 0.18`; +3 `0.10 <= 0.272667 <= 0.31`; +4 `0.15 <= 0.380835 <= 0.46`.

## Leading indicators and uncertainties

Watch new confirmed cases and the days since last case in Aru, Ariwara, Mahagi, Tchomia, Mutwanga and other border-facing zones; alerts or confirmed cases among travellers; weekly movement at Uganda-facing crossings; and any confirmed reintroduction in Uganda or importation into South Sudan, CAR or Rwanda. Also monitor completeness and timeliness of point-of-entry screening, alert verification, contact follow-up and safe-burial reporting, plus security access, community acceptance, response financing and readiness changes.

Key uncertainties are the DRC numerical fallback/missing components at the latest date, Uganda's older numerical snapshot, delayed detection and incomplete contact denominators, static and partial mobility data, unresolved differences in reporting completeness, and the absence of a current fitted country-level spillover model. The independence assumption understates or overstates the joint event probability depending on the regional correlation structure. No operational biological or clinical material was used.
