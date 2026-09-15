# BDBV cross-border spillover forecast — 2026-09-15

## Scope and definitions

This is a non-actionable, population-level forecast of observed cross-border spillover of Bundibugyo virus disease (BDBV) from the affected source countries. The source countries are `DRC;Uganda`; they are not forecast targets and do not appear in `neighbour_country` rows.

`imported_case` is the probability that at least one officially confirmed BDBV case is detected in the neighbour by the cumulative horizon. `local_transmission` is the probability that sustained local transmission, defined here as at least one onward generation beyond an imported case, is established by that horizon. The assigned values are evidence-adjusted structural priors, not fitted transmission parameters. No operational biological or clinical details were used.

## Repository evidence read

I read the newest available numerical files, qualitative summaries, screened-report indexes, and the prior companion forecast. The epidemiological inputs used here trace to these repository files:

* `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`: the latest row is 2026-09-12, with 7,200 cumulative confirmed cases, 3,475 confirmed deaths, 1,712 recoveries and 923 suspected patients in isolation. From 2026-09-05 through 2026-09-12, confirmed cases rose from 6,604 to 7,200; the hand-derived increases over those seven intervals are 82, 71, 86, 99, 80, 91 and 87. The metadata identifies the 2026-09-12 INSP report (report 121) as the fallback source for the latest row and records the latest reliable source date as 2026-09-10 for the cached GitHub series; the report-backed row is therefore used as the latest reliable affected-country observation.
* `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json`: the latest Uganda row is 2026-07-28, with 20 cumulative confirmed cases and two deaths. The numerical snapshot records 15 imported cases, five local cases, no active contacts under follow-up and 3,525 total persons tested. The context risk assessment says Uganda’s outbreak was declared over on 2026-07-28, but the task frame explicitly retains Uganda as a source country; the Uganda data are therefore regional precedent and source-context evidence, not a current target-country signal.
* `data/context-summaries/context_summary.json` and `data/context-summaries/screened_reports.json`: the summaries report very high national risk in DRC and high regional risk, including for land-border countries. WHO identifies South Sudan and Uganda as high-importation-risk settings because of sustained transmission and mobility corridors; the summaries also identify Kenya and Tanzania as high-priority preparedness settings and describe preparedness prioritisation for Rwanda, Burundi, CAR, Angola, Zambia and the Republic of the Congo. The latest indexed context material includes the 2026-09-12 INSP report, screened 2026-09-15.
* `data/spread-summaries/spread_summary.json` and `data/spread-summaries/screened_reports.json`: current DRC transmission remains active. Border-relevant recent activity includes Tchomia in Ituri with a last confirmed case on 2026-09-12, active North Kivu activity including Beni, Biena, Kalunguta and Vuhovi through 2026-09-12, and Haut-Uele/Bas-Uele activity including Pawa and Ganga through 2026-09-11. The summaries identify the Aru–Ariwara–Mahagi area near Uganda and South Sudan and broader mobility, trade, mining and displacement corridors as cross-border drivers. The latest indexed spread material includes the 2026-09-12 INSP report, screened 2026-09-15.
* `data/npi-summaries/npi_summary.json` and `data/npi-summaries/screened_reports.json`: high-level counterweights include continued border screening, traveller documentation, cross-border coordination and preparedness work in Uganda and other at-risk states, as well as ongoing screening/triage, community engagement and IPC support in DRC. Countervailing capacity is uneven: the latest material records low or incomplete point-of-entry reporting in Ituri, Haut-Uele, Bas-Uele and South Kivu, continuing insecurity or strikes affecting some control points, and gaps in response capacity in North Kivu, Haut-Uele, Bas-Uele and Tshopo. The latest indexed NPI material includes the 2026-09-12 INSP report, screened 2026-09-15.
* `data/pharma-summaries/pharma_summary.json` and `data/pharma-summaries/screened_reports.json`: read for completeness; no risk-relevant population-level input from this category was used.
* `reasoning/2026-09-08_spread-forecast.md` and `prior_forecasts/spread/2026-09-08.csv`: read as prior solutions for calibration only. They were not copied; this run uses the later 2026-09-12 anchor and current spread evidence.

The latest summary/report indexes contain no current confirmed target-country event series for the nine forecast neighbours. Country-specific values below are consequently structural priors informed by the regional evidence, connectivity, border proximity, preparedness and reporting completeness.

## Derived neighbour set

The union of DRC and Uganda land-border neighbours, excluding the affected source countries, is:

`Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya`.

The aggregate target `ANY_NEIGHBOUR` is added only as a summary row. DRC and Uganda are excluded from target rows because they are the source countries. France and Germany are excluded because the repository summaries describe isolated imported or medically evacuated cases there, but neither is a land-border neighbour of the source-country set. Geography is used only to enumerate the set; relative risk is driven by the evidence below.

## Anchor and horizons

The run context fixes `forecast_date = 2026-09-15`. The anchor is `anchor_date = 2026-09-12`, the latest reliable DRC observation and the latest affected-country date available in the numerical series. The latest INSP report is dated 2026-09-13 for the 2026-09-12 reporting day; the report history and the prior forecast establish the Sunday reporting cadence.

| Horizon | Horizon date | Days from anchor |
|---|---|---:|
| +1 | 2026-09-20 | 8 |
| +2 | 2026-09-27 | 15 |
| +3 | 2026-10-04 | 22 |
| +4 | 2026-10-11 | 29 |

Probabilities are cumulative: each is the chance that the event is observed by the end of the stated Sunday.

## Driver assessment and assigned probabilities

Values in each cell are ordered `+1, +2, +3, +4` and are the values written to the CSV. All are evidence-adjusted structural priors because the repository contains no current confirmed event series for the target countries.

| Neighbour | Imported case | Local transmission | Driver assessment and probability rationale |
|---|---|---|---|
| South Sudan | 0.13, 0.21, 0.29, 0.36 | 0.03, 0.07, 0.12, 0.18 | Highest assigned risk. WHO specifically identifies South Sudan as high risk for importation, and the summaries describe sustained transmission and mobility corridors linking eastern DRC toward South Sudan and Uganda. Active Ituri transmission at Tchomia and recent Haut-Uele/Bas-Uele activity keep the source pressure high; incomplete point-of-entry reporting and control-point disruption increase uncertainty. Local establishment is lower because a second onward generation is additionally required and South Sudan preparedness is a countervailing factor. |
| Rwanda | 0.11, 0.18, 0.26, 0.32 | 0.03, 0.06, 0.10, 0.14 | High direct-adjacency prior. North Kivu, including Beni, Biena, Kalunguta and Vuhovi, reported recent confirmations through 2026-09-12, keeping the eastern DRC interface active, while regional movement connects the border to Rwanda. Preparedness and surveillance measures reduce the chance that an importation becomes established, and no current Rwandan event is recorded. |
| Central African Republic | 0.07, 0.12, 0.18, 0.23 | 0.02, 0.04, 0.06, 0.09 | WHO identifies CAR as a high-exposure preparedness setting because of proximity and established mobility corridors. Ongoing Haut-Uele/Bas-Uele activity supports a higher prior than the more distant western neighbours, but the reviewed material provides less direct current DRC–CAR corridor evidence than for Uganda/South Sudan. Local transmission is discounted for the additional onward-generation condition and preparedness counterweight. |
| Burundi | 0.08, 0.13, 0.18, 0.22 | 0.02, 0.04, 0.06, 0.09 | Direct adjacency and regional movement support a meaningful importation prior. Current confirmations are concentrated in North Kivu and the northern/eastern extension areas rather than a documented South Kivu focus, and no Burundi event is recorded; this keeps Burundi below Rwanda. Local transmission remains below importation because early detection and response could interrupt a short chain. |
| Tanzania | 0.05, 0.10, 0.15, 0.19 | 0.01, 0.03, 0.05, 0.08 | Land-border connectivity and regional movement support a moderate structural prior. Tanzania is repeatedly treated as a high-priority preparedness setting, but the spread summaries provide no current Tanzanian event or direct active DRC–Tanzania route. Preparedness and the absence of a target-country signal reduce local-establishment probability. |
| Kenya | 0.05, 0.10, 0.14, 0.18 | 0.01, 0.03, 0.05, 0.08 | Connectivity through Uganda and eastern DRC transport corridors supports a moderate importation prior. The repository documents Kenya preparedness assessments and the Uganda border-surveillance experience as counterweights, while no Kenyan event is recorded. Local transmission is therefore kept substantially below importation. |
| Zambia | 0.03, 0.06, 0.10, 0.13 | 0.01, 0.02, 0.04, 0.05 | Lower structural prior: land adjacency is present, but the reviewed evidence names no current DRC–Zambia corridor or Zambian event. Regional movement and incomplete surveillance leave residual risk, while preparedness reduces the chance of sustained local transmission. |
| Angola | 0.02, 0.04, 0.07, 0.10 | 0.01, 0.02, 0.03, 0.04 | Lower prior because current source activity and named mobility corridors are concentrated in eastern and northern DRC, with no Angola event or current Angola-facing route in the reviewed material. Preparedness is a counterweight; local establishment is further reduced by no observed importation signal. |
| Republic of the Congo | 0.02, 0.04, 0.06, 0.08 | 0.01, 0.02, 0.03, 0.04 | Lowest assigned prior among the neighbours: the country is relatively distant from the active eastern/northern source focus and no current DRC-facing corridor or target-country event appears in the reviewed material. It remains above zero as a structural regional-risk allowance under incomplete surveillance. |

The sequences are cumulative and non-decreasing. Local transmission is below imported case probability in every country/horizon cell.

## ANY_NEIGHBOUR calculation

For each event and horizon, I used the requested approximate-independence calculation over the nine country probabilities:

`ANY_NEIGHBOUR = 1 − product(1 − p_i)`.

This is a calculation convention, not a claim that country risks are independent. A shared regional surge or common mobility shock would correlate the risks and could make this aggregate understate joint risk.

Hand calculations using the displayed country probabilities are:

| Event/horizon | No-event product | 1 − product | Aggregate written | Max p / sum p |
|---|---:|---:|---:|---:|
| imported +1 | 0.98×0.93×0.87×0.89×0.92×0.95×0.97×0.98×0.95 = 0.5570 | 0.4430 | 0.44 | 0.13 / 0.56 |
| imported +2 | 0.96×0.88×0.79×0.82×0.87×0.90×0.94×0.96×0.90 = 0.3480 | 0.6520 | 0.65 | 0.21 / 0.98 |
| imported +3 | 0.94×0.82×0.71×0.74×0.82×0.85×0.90×0.93×0.86 = 0.2032 | 0.7968 | 0.80 | 0.29 / 1.43 |
| imported +4 | 0.92×0.77×0.64×0.68×0.78×0.81×0.87×0.90×0.82 = 0.1251 | 0.8749 | 0.87 | 0.36 / 1.81 |
| local +1 | 0.99×0.98×0.97×0.97×0.98×0.99×0.99×0.99×0.99 = 0.8508 | 0.1492 | 0.15 | 0.03 / 0.15 |
| local +2 | 0.98×0.96×0.93×0.94×0.96×0.97×0.98×0.98×0.97 = 0.7135 | 0.2865 | 0.29 | 0.07 / 0.33 |
| local +3 | 0.97×0.94×0.88×0.90×0.94×0.95×0.96×0.97×0.95 = 0.5705 | 0.4295 | 0.43 | 0.12 / 0.54 |
| local +4 | 0.96×0.91×0.82×0.86×0.91×0.92×0.95×0.96×0.92 = 0.4327 | 0.5673 | 0.57 | 0.18 / 0.69 |

The products are shown to four decimal places for auditability; aggregate CSV values are rounded to two decimal places. The aggregate values satisfy `max_i p_i ≤ ANY_NEIGHBOUR ≤ sum_i p_i` at every event/horizon, including after rounding.

## Leading indicators to watch

The most informative updates are new confirmed cases and last-confirmed-case dates in DRC border-facing areas: Tchomia, Mahagi, Aru and Ariwara for the Uganda/South Sudan interface; North Kivu areas relevant to Rwanda/Uganda; and Haut-Uele/Bas-Uele areas relevant to South Sudan/CAR. Also watch for any officially confirmed imported case in a forecast neighbour, movement or displacement along documented corridors, point-of-entry alert/reporting completeness, contact-follow-up completeness, and whether border screening, information sharing and preparedness remain functional. A confirmed target-country case would be an observed importation, not merely a revised prior.

## Key uncertainties

The DRC series is national rather than border-specific, and recent reporting can be revised or delayed; the latest row itself is documented as an INSP fallback. The Uganda numerical series is older and its outbreak was declared over on 2026-07-28, although the task requires Uganda to remain a source country. The target countries have no current event series in the reviewed summaries, so their probabilities are structural priors rather than country-fitted rates. Incomplete or disrupted point-of-entry reporting in several DRC provinces can hide source-side transmission and importations, while improved screening and preparedness can reduce observed risk. Finally, the approximate-independence aggregate does not model correlation from a common regional surge, and “observed” risk combines spillover occurrence with the chance of official detection.

## Self-check

The CSV has the requested header, nine neighbours plus `ANY_NEIGHBOUR`, and 8 rows per country: 80 data rows total. Every probability is written to two decimal places within [0,1]. Each country/event sequence is non-decreasing across +1 to +4, local transmission never exceeds imported case probability, and each aggregate is between the maximum country probability and the sum of country probabilities for that event/horizon. DRC and Uganda occur only in `source_countries`, never as `neighbour_country` rows.
