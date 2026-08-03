# BDBV cross-border spillover forecast — 2026-08-03

## Scope and frame

This is a probability forecast of a *new observation in a neighbouring country*, not a forecast for the source countries. The task fixes the source-country set as `DRC;Uganda`. The neighbouring land-border union, excluding those sources, is: Republic of the Congo, Central African Republic (CAR), South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola and Kenya. France and Germany are excluded: the spread summary records medical/air importations there, but neither is land-adjacent to a source. The country list itself is a **structural geographic prior**, not an epidemiological input.

There is an important classification nuance: `data/spread-summaries/spread_summary.json` records that Uganda's prior imported outbreak was declared over on 2026-07-28. It remains a source only because the requested source set explicitly includes it; its contribution is residual exposure/mobility, not current Ugandan domestic transmission. No source country appears as a forecast target.

Forecast date is 2026-08-03. The weekly WHO situation-report dates in the evidence are Sundays (most recently 2026-07-26); the next four Sunday week endings are 2026-08-09, 2026-08-16, 2026-08-23 and 2026-08-30. With the 2026-08-01 anchor, these are 8, 15, 22 and 29 days from anchor.

## Evidence actually read

* `data/processed/DRC_numerical_data_daily.csv` (newest row, 2026-08-01) reports 3,748 cumulative confirmed cases, 1,657 confirmed deaths, 708 recoveries, 690 suspected cases in isolation and 13,988 suspected cases under investigation. It also reports 3,262 confirmed cases on 2026-07-26: an observed increase of 486 in six days. This national series is the anchor because it is later than Uganda's 2026-07-28 series.
* `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json` (as of 2026-07-28) report 20 cumulative confirmed cases, 2 deaths, 15 imported cases, 5 local cases, zero active contacts, 18 recoveries, and 2,482 people tested. The case series has no new case after the 2026-06-21 confirmed case.
* `data/spread-summaries/spread_summary.json` reports continued transmission through 2026-07-31 in Ituri (49 new confirmed cases in 11 already affected zones), North Kivu (22 in Katwa, Butembo, Beni and Musienene), and Haut-Uélé (three in Pawa and Wamba); it reports an active Tshopo case on 2026-07-29. The same source documents Uganda's DRC importation and linked driver/health-worker infections, and the 28 July declaration of its outbreak end. South Kivu's three-case episode ended (last case 2026-06-10), so it was not treated as an active border focus.
* `data/context-summaries/context_summary.json` documents high mobility from mining and trade corridors (including Mongbwalu–Bunia–Nizi–Fataki toward Uganda), the Bunia transport hub, Ariwara's trade and movement near South Sudan and Uganda, and routes linking Ituri, North Kivu and Haut-Uélé to Uganda and South Sudan. It reports WHO's 26 July assessment: DRC national risk Very High, Uganda's reintroduction risk High, and land-border-country risk High due to movement, porous borders, insecurity and expansion. It also reports incomplete DRC follow-up (80.1% nationally on 1 August), poor data completeness in several provinces, and repeat-readiness improvement in Angola, South Sudan and Tanzania.
* `data/npi-summaries/npi_summary.json` reports DRC traveller screening (98.1% of 266,159 travellers at reporting sites on 1 August), but also refusal/porosity constraints. It documents Uganda's high-risk official and unofficial crossing screening, contact follow-up, border patrols, and temporary DRC transport restrictions. `data/pharma-summaries/pharma_summary.json` reports 1,050 DRC treatment/transit/isolation beds and 690 occupants on 1 August, with 128.4% North Kivu occupancy.

The figures above are descriptive evidence, not a fitted transmission model. No unrecorded epidemiological count, prior probability, or external risk assessment was used.

## Probability assessment

All probabilities are cumulative to each week ending. `imported_case` is detection of at least one laboratory-confirmed BDBV importation/onset; `local_transmission` is at least one onward generation established by then. The latter is deliberately below the former in every cell, reflecting an additional detection, isolation and response opportunity.

The probability scale is an expert judgement calibrated to the documented sharply growing, multi-province DRC epidemic, actual DRC-to-Uganda importation, WHO's High regional assessment, and the short (8–29 day) horizon. Country-level connection and distance rankings not explicitly quantified by a source are labelled **structural priors**.

| Neighbour | Evidence/structural-prior judgement | Imported +1/+2/+3/+4 | Local +1/+2/+3/+4 |
|---|---|---|---|
| South Sudan | Highest: WHO specifically calls it High importation risk along DRC–Eastern Equatoria mobility corridors; Ariwara is near South Sudan and active Haut-Uélé is a recent expanding focus. Readiness improvement is a counterweight. | 0.07/0.12/0.18/0.24 | 0.02/0.04/0.06/0.08 |
| Rwanda | High connectivity **structural prior** from its shared DRC/Uganda borders; active North Kivu is the nearest documented active DRC focus. No current country-specific readiness evidence was present, so controls were not assumed beyond the regional readiness background. | 0.05/0.09/0.14/0.19 | 0.01/0.02/0.04/0.06 |
| Burundi | Direct DRC border and regional movement are **structural priors**, but the documented South Kivu episode ended and active foci are farther north; hence below Rwanda. | 0.04/0.07/0.11/0.15 | 0.01/0.02/0.03/0.05 |
| Tanzania | Direct DRC/Uganda borders and trade connectivity are **structural priors**; no documented active focus immediately opposite it. Improved readiness is a counterweight. | 0.03/0.05/0.08/0.12 | 0.01/0.02/0.03/0.04 |
| CAR | DRC border adjacency is a **structural prior**. Active expansion in Haut-Uélé raises risk, but the repository supplies no named CAR corridor; thus it is below countries with explicit cross-border evidence. | 0.03/0.06/0.09/0.13 | 0.01/0.02/0.03/0.04 |
| Kenya | Uganda border adjacency and onward trucking links are **structural priors**. Uganda's observed international trucking importation establishes corridor relevance, but its outbreak is ended and no Kenyan exposure is documented. | 0.02/0.04/0.06/0.09 | 0.01/0.01/0.02/0.03 |
| Zambia | DRC border adjacency is a **structural prior**, with no documented active focus/corridor in the repository; a small interior tail accounts for the WHO-wide High land-border assessment. | 0.02/0.03/0.05/0.07 | 0.01/0.01/0.02/0.02 |
| Angola | DRC border adjacency is a **structural prior**, distant from all documented active eastern/northeastern foci. WHO-reported readiness improvement lowers the small residual risk. | 0.01/0.02/0.03/0.05 | 0.01/0.01/0.01/0.02 |
| Republic of the Congo | DRC border adjacency is a **structural prior**, geographically distant from all documented active foci, with no country-specific corridor signal in the evidence. | 0.01/0.02/0.03/0.04 | 0.01/0.01/0.01/0.01 |

## Aggregate arithmetic (by hand)

For each event and horizon, `ANY_NEIGHBOUR = 1 − product(1 − p_i)` over the nine neighbours. This uses approximate independence only for aggregation; it is a simplification because a regional surge and linked corridors would positively correlate risks. Individual input probabilities are the table values above, before the displayed two-decimal rounding (they are already expressed to two decimals).

Imported-case complements, ordered as Republic of the Congo, CAR, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya:

* +1: `1 − (.99×.97×.93×.95×.96×.97×.98×.99×.98) = 1 − .75118 = .24882 -> 0.25`.
* +2: `1 − (.98×.94×.88×.91×.93×.95×.97×.98×.96) = 1 − .59478 = .40522 -> 0.41`.
* +3: `1 − (.97×.91×.82×.86×.89×.92×.95×.97×.94) = 1 − .44150 = .55850 -> 0.56`.
* +4: `1 − (.96×.87×.76×.81×.85×.88×.93×.95×.91) = 1 − .30920 = .69080 -> 0.69`.

Local-transmission complements in the same order:

* +1: `1 − (.99×.99×.98×.99×.99×.99×.99×.99×.99) = 1 − .90429 = .09571 -> 0.10`.
* +2: `1 − (.99×.98×.96×.98×.98×.98×.99×.99×.99) = 1 − .85058 = .14942 -> 0.15`.
* +3: `1 − (.99×.97×.94×.96×.97×.97×.98×.99×.98) = 1 − .77524 = .22476 -> 0.22`.
* +4: `1 − (.99×.96×.92×.94×.95×.96×.98×.98×.97) = 1 − .69830 = .30170 -> 0.30`.

Each aggregate lies between the largest individual probability and the sum of individual probabilities at the same horizon/event.

## Leading indicators and uncertainty

Watch: (1) new confirmed cases or last-case dates in Aru/Ariwara, Haut-Uélé and North Kivu; (2) cross-border alerts, traveller-screening refusal, and follow-up completeness at points of entry/control; and (3) evidence that South Sudan, Rwanda, Burundi or Tanzania has detected, isolated and traced a traveller from the active DRC corridors.

The principal uncertainty is under-ascertainment: DRC follow-up was below target, reporting and laboratory indicators were incomplete, and insecurity, mobility and refusal can delay detection. Conversely, the forecast can overstate risk if the documented screening, treatment capacity and Ugandan controls interrupt exposed travellers before they cross or transmit. The calendar assumes the Sunday WHO reporting cadence observed in the available summaries; reporting delay means the event may occur before it is observed.

## Self-check

The CSV has the specified header and 80 rows: eight rows for each of nine neighbours plus eight `ANY_NEIGHBOUR` rows. All values are interior probabilities in [0,1] and have two decimals; every sequence is non-decreasing; every local-transmission value is no greater than imported-case value; and the displayed aggregates meet the max-to-sum bounds shown above.
