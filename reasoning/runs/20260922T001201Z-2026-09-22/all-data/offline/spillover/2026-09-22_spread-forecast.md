# BDBV cross-border spillover forecast — 2026-09-22

This is a non-actionable, population-level forecast of officially observed Bundibugyo virus (BDBV) events in the land-border neighbours of the two affected source countries. It is not a forecast for DRC or Uganda themselves. Probabilities are cumulative through each Sunday reporting week-ending and are transparent expert judgement calibrated to the repository evidence, not a fitted transmission model.

## Scope, anchor and horizons

Affected source countries: `DRC;Uganda`.

The requested union of land-border neighbours, after removing the affected source countries, is:

`Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya`.

DRC and Uganda are excluded from target rows because they are the spillover sources. France and Germany are excluded because the spread summary describes isolated international imported/medevac cases rather than land-border neighbours. No other country is added.

The anchor is **2026-09-19**, the latest reliable affected-country surveillance date available in the repository. The DRC numerical series records 7,672 cumulative confirmed cases, 3,699 cumulative confirmed deaths and 1,879 recoveries on that date; the DRC metadata identifies 2026-09-19 as the latest date and links it to the INSP report for that reporting day. Uganda's processed numerical snapshot ends on 2026-07-28 at 20 cumulative confirmed cases, including 15 imported and 5 local cases in the snapshot. Uganda remains a source country under the requested frame even though its numerical series is older and its episode is described as ended in the spread evidence.

The latest situation-report history in `data/context-summaries/context_summary.json` includes the report for 2026-09-19, recorded on 2026-09-20. Since the forecast date is 2026-09-22, the next Sunday reporting week-endings are:

| Horizon | Horizon date | Days from anchor |
|---|---|---:|
| +1 | 2026-09-27 | 8 |
| +2 | 2026-10-04 | 15 |
| +3 | 2026-10-11 | 22 |
| +4 | 2026-10-18 | 29 |

## Evidence used

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`: latest DRC surveillance date and cumulative surveillance values.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json`: Uganda's latest available numerical snapshot and endpoint.
- `data/spread-summaries/spread_summary.json`: current geographic spread and recency. The latest entries record recent confirmed cases in Mutwanga, North Kivu (2026-09-17), Dungu, Haut-Uélé (2026-09-18; the summary notes that Dungu borders South Sudan), and Pawa, Haut-Uélé (2026-09-19). It describes the Ariwara–Aru–Mahagi corridor as linking the affected area with Uganda's West Nile region and onward to South Sudan, and records Mahagi as ended after its earlier episode.
- `data/context-summaries/context_summary.json`: high-level evidence of cross-border movement and trade, displacement and insecurity, response-access constraints, continuing geographic extension, low entry of some point-of-entry alerts, incomplete ascertainment at Tchomia/Mahagi controls, and recent North Kivu and Tshopo preparedness or surveillance gaps. The latest report history includes the 2026-09-19 INSP report.
- `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv`, `data/raw/bdbv2026_mobility_data/data/cross-border-movements/README.md` and `data/processed/README_bdbv2026_mobility_data.md`: partial Uganda-entry exposure covariates. The mapped weekly means are Mahagi/Goli 4,150; Ariwara/Odramacaku 3,137; Aru/Vurra 3,964; Mutwanga/Mpondwe 7,326; Kamango/Busunga 9,158; Boga/Ntoroko Main 1,846; and Binza/Busanza 919. The README says these are Uganda-side static means over contributing situation reports, not a complete crossing inventory or current weekly forcing series.
- `data/web_research/flexible_summary.json`: the published WHO modelling summary gives 12-week importation probabilities of 69.3% for South Sudan, 8.6% for Rwanda and 2.0% for Burundi. It also records an integrated spatial ranking that includes South Sudan, Rwanda, Kenya, Tanzania, Zambia, Burundi, Angola and the Central African Republic, with the largest readiness gaps in South Sudan, Burundi and CAR. These are calibration/context anchors, not direct four-week conversions.
- `data/npi-summaries/npi_summary.json`, `data/web_research/effectiveness_summary.json` and `data/web_research/acceptance_summary.json`: high-level evidence of screening, preparedness and border measures alongside incomplete reporting, access constraints and community-acceptance constraints. No operational biological, laboratory, clinical-treatment or protocol-like material was used.
- `reasoning/2026-09-15_spread-forecast.md` and `prior_forecasts/spread/2026-09-15.csv`: prior forecast consulted for comparison and calibration only; current values were reassessed against the newer 2026-09-19 anchor and were not copied.

The pharma summary was inspected for relevance but not used for probability assignment because its detailed clinical-management material was outside this forecast's safety boundary.

## Definitions and assignment method

`imported_case` is the cumulative probability that at least one officially confirmed BDBV case is detected in the named neighbour by the end of the stated week. `local_transmission` is the cumulative probability that sustained local transmission, defined here as at least one onward generation beyond an imported case, is established in the named neighbour by that horizon. Both are probabilities of observed/reportable events, so detection and reporting completeness matter; local-transmission probabilities also include the chance that an onward chain is detected and established in surveillance.

The assignments weigh: recent activity in DRC border-facing areas; the named Uganda/West Nile/South Sudan corridor; static crossing exposure; movement, trade and displacement context; realized Uganda importation precedent; published regional risk/readiness rankings; and countervailing screening, preparedness and reporting controls. The freshest evidence is strongest for South Sudan, Rwanda and the East African corridor. Where the repository does not quantify a current country-specific route, the level is explicitly a **structural prior** moderated by adjacency, regional connectivity and preparedness evidence.

| Neighbour | Imported case (+1,+2,+3,+4) | Local transmission (+1,+2,+3,+4) | Driver assessment and probability rationale |
|---|---:|---:|---|
| South Sudan | 0.16, 0.27, 0.38, 0.47 | 0.05, 0.09, 0.14, 0.20 | Highest target risk. The spread summary explicitly links the Ariwara–Aru–Mahagi corridor through Uganda's West Nile region toward South Sudan; Dungu is a recent active DRC zone on the South Sudan border, and the WHO 12-week calibration is the highest named non-Uganda value at 69.3%. Recent DRC activity and the documented readiness gap support the upper tier; incomplete point-of-entry reporting and preparedness activity are counterweights. The four-week values are calibrated judgement, not a mechanical conversion of 69.3%. |
| Central African Republic | 0.08, 0.13, 0.19, 0.25 | 0.02, 0.03, 0.05, 0.09 | Direct adjacency to northern DRC, continuing northward/westward geographic extension and the integrated ranking support elevated risk. The readiness gap supports a higher local-transmission component. No current CAR-specific flow or realized importation series is present, so this level is partly a structural prior, moderated by distance from the most active named corridors and preparedness activity. |
| Rwanda | 0.07, 0.12, 0.18, 0.23 | 0.02, 0.03, 0.05, 0.08 | Direct adjacency to North Kivu, the integrated high-risk ranking and the WHO 12-week anchor of 8.6% support a moderate-high estimate. Active North Kivu transmission and regional movement increase exposure, while screening and preparedness reduce observed-importation risk. No current Rwanda-specific flow series is quantified, so the country level remains partly structural. |
| Kenya | 0.05, 0.09, 0.14, 0.18 | 0.01, 0.03, 0.05, 0.07 | Kenya is in the integrated regional high-risk set and is connected through Uganda and the wider East African movement network. The Goli–Mahagi–Bunia road is described in the repository as linking Ituri with Uganda and Kenya. The repository does not quantify a current Kenya-specific source-zone flow, so the estimate is a structural prior moderated by preparedness evidence. |
| Tanzania | 0.03, 0.06, 0.10, 0.14 | 0.01, 0.02, 0.04, 0.06 | Tanzania is in the integrated regional high-risk set and connected to the wider East African network, but no current Tanzania-facing source corridor is quantified. This is a structural prior, kept below the eastern corridor estimates because of greater distance from the most active DRC border-facing zones and moderated by preparedness/screening. |
| Zambia | 0.02, 0.05, 0.08, 0.12 | 0.01, 0.02, 0.03, 0.05 | DRC adjacency and the integrated ranking provide a plausible route, but the repository has no current Zambia-facing source-zone flow or realized importation precedent. This is a lower structural prior than the eastern and northeastern corridors, with regional preparedness as a counterweight. |
| Burundi | 0.02, 0.04, 0.07, 0.10 | 0.01, 0.02, 0.03, 0.05 | Direct regional adjacency, displacement and cross-border movement context, the integrated ranking and the WHO 12-week anchor of 2.0% support non-zero risk. The documented readiness gap keeps it above the lowest tier, while border controls and the absence of a current quantified Burundi-facing source corridor limit the estimate. The country level is partly structural. |
| Angola | 0.01, 0.03, 0.05, 0.07 | 0.01, 0.01, 0.02, 0.03 | DRC adjacency and the integrated regional ranking support a small risk. The repository does not identify a current western DRC-to-Angola corridor or realized importation precedent; values are therefore a low structural prior, retained above zero because the regional outbreak is active and movement is incompletely observed. |
| Republic of the Congo | 0.01, 0.02, 0.03, 0.05 | 0.01, 0.01, 0.02, 0.03 | Lowest estimate. Current activity and named movement corridors are concentrated in eastern and northeastern DRC, far from this western neighbour. Direct adjacency and incomplete observation keep the probability non-zero; the country-specific level is primarily a structural prior. |

The probability sequences are cumulative, so additional time increases the chance of observation. They are deliberately differentiated and interior rather than treated as precise mechanistic estimates.

## ANY_NEIGHBOUR calculation

I used the requested approximate-independence calculation over the nine neighbours, using the displayed two-decimal country probabilities:

`P(ANY_NEIGHBOUR) = 1 - product_i(1 - p_i)`.

A regional surge would positively correlate risks, so this is a transparent approximation rather than a calibrated joint model. The factor order is Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola and Kenya.

### Imported case

- +1: `1 - (.99*.92*.84*.93*.98*.97*.98*.99*.95) = 1 - 0.623402 = 0.376598 -> 0.38`.
- +2: `1 - (.98*.87*.73*.88*.96*.94*.95*.97*.91) = 1 - 0.414464 = 0.585536 -> 0.59`.
- +3: `1 - (.97*.81*.62*.82*.93*.90*.92*.95*.86) = 1 - 0.251303 = 0.748697 -> 0.75`.
- +4: `1 - (.95*.75*.53*.77*.90*.86*.88*.93*.82) = 1 - 0.151033 = 0.848967 -> 0.85`.

### Local transmission

- +1: `1 - (.99*.98*.95*.98*.99*.99*.99*.99*.99) = 1 - 0.858988 = 0.141012 -> 0.14`.
- +2: `1 - (.99*.97*.91*.97*.98*.98*.98*.99*.97) = 1 - 0.766135 = 0.233865 -> 0.23`.
- +3: `1 - (.98*.95*.86*.95*.97*.96*.97*.98*.95) = 1 - 0.639988 = 0.360012 -> 0.36`.
- +4: `1 - (.97*.91*.80*.92*.95*.94*.95*.97*.93) = 1 - 0.497188 = 0.502812 -> 0.50`.

The unrounded aggregate bounds checks are:

- Imported: +1 `0.16 <= 0.376598 <= 0.45`; +2 `0.27 <= 0.585536 <= 0.81`; +3 `0.38 <= 0.748697 <= 1.22`; +4 `0.47 <= 0.848967 <= 1.61`.
- Local: +1 `0.05 <= 0.141012 <= 0.15`; +2 `0.09 <= 0.233865 <= 0.26`; +3 `0.14 <= 0.360012 <= 0.43`; +4 `0.20 <= 0.502812 <= 0.66`.

All aggregate values in the CSV are rounded to two decimals after calculation. Country probabilities are non-decreasing by horizon, and every local-transmission probability is no greater than its corresponding imported-case probability.

## Leading indicators to watch

Watch new confirmed cases and days since the last case in Mutwanga, the Ariwara–Aru–Mahagi corridor, Dungu, Pawa and other DRC border-facing zones; alerts or confirmed cases among travellers; any re-introduction signal in Uganda; and importation or linked contacts in South Sudan, CAR or Rwanda. Track movement through Uganda-facing crossings, while treating the static passenger extract as an exposure covariate only. Also watch point-of-entry reporting completeness, alert investigation and contact follow-up, response access, preparedness or border-control changes, and any new cases in the nine target countries.

## Key uncertainties and self-check

DRC and Uganda are not equally current: DRC reaches 2026-09-19, while Uganda's numerical snapshot ends 2026-07-28. The spread summaries contain reconciliations, reporting delays and silent-versus-ended classifications; the point-of-entry evidence is partial, static, Uganda-entry oriented and has unknown averaging dates. Country-specific evidence is strongest for South Sudan, Rwanda and the Uganda-facing corridor; estimates for CAR, Kenya, Tanzania, Zambia, Burundi, Angola and Republic of the Congo rely more heavily on structural priors. Detection delay, reporting completeness, access constraints and preparedness affect the probability of an officially observed event. The approximate-independence aggregate does not represent the likely positive correlation of a regional surge.

Manual checks against `forecasts/spread/2026-09-22.csv`: 80 data rows are present (9 neighbours × 2 events × 4 horizons plus 8 aggregate rows); every probability is in [0,1] and printed to two decimals; sequences are non-decreasing; local transmission never exceeds imported case; and each aggregate is between the largest displayed country probability and the sum of displayed country probabilities for its event and horizon. This forecast estimates spillover risk to neighbours only; DRC and Uganda do not appear as `neighbour_country` rows.
