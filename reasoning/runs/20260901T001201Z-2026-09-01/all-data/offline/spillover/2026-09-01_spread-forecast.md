# BDBV cross-border spread forecast — 2026-09-01

## Scope and framing

This is a population-level forecast of reported BDBV events in neighbouring countries only. The affected source countries are `DRC;Uganda`; neither is included as a `neighbour_country` row. The neighbour set is the specified union of their land-border neighbours, after removing the two affected countries:

`Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya`.

France and Germany are excluded because the repository describes isolated imported/medevac events without land-border adjacency. No other country is added. Static border geography is used only to enumerate the set; risk differentiation is based on the repository evidence below.

The run date is 2026-09-01. The latest reliable affected-country reporting anchor is 2026-08-30 (`INSP` situation report 108, as recorded in `data/processed/DRC_numerical_data_daily_metadata.json` and reflected in the latest context/spread summaries). The DRC numerical series has a known fallback anomaly on 2026-08-30 (39 cases, 44 deaths, 1 recovery); those values are not used. The component series are reliable through 2026-08-28, with 5,945 cumulative confirmed cases, 2,862 confirmed deaths, 1,327 recoveries, and 896 suspected cases in isolation in the metadata. Uganda’s latest local numerical snapshot is 2026-07-28: 20 cumulative confirmed cases, 15 imported cases, 5 local cases, no active contacts under follow-up, and no new cases after 2026-06-22 in the contextual WHO/Africa CDC summaries. The four Sunday reporting horizons on or after the run date are 2026-09-06, 2026-09-13, 2026-09-20, and 2026-09-27, respectively 7, 14, 21, and 28 days from the anchor.

The forecast CSV is `forecasts/spread/2026-09-01.csv`. Probabilities are cumulative by each week-ending date and are rounded to two decimals in the CSV.

## Sources actually read and evidence used

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`: DRC date series, component-series cutoff, latest report metadata, and the documented fallback anomaly.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`: Uganda case series through 2026-07-28 and surveillance snapshot.
- `data/spread-summaries/spread_summary.json`: the newest structured spread records. Active DRC transmission was still recorded in the Uganda-facing Ituri corridor (Aru last case 2026-08-28, Tchomia 2026-08-29; Ariwara remained active after a case on 2026-08-17; Mahagi remained active after 2026-07-27), as well as in Beni, Nia-Nia, Wamba, Isiro, Ganga and other locations through 2026-08-30. The summary also records new North Kivu zones Biena and Manguredjipa on 2026-08-26 and continuing activity in the six-province outbreak.
- `data/context-summaries/context_summary.json`: WHO/INSP/Africa CDC assessments that the regional risk is high; that the Ariwara–Aru–Mahagi corridor links the outbreak to Uganda’s West Nile region and onward to Eastern Equatoria in South Sudan; that the Bunia–Nizi–Mahagi, Bunia–Tchomia and Beni–Kasindi routes are additional cross-border pathways; and that Uganda and South Sudan are high-risk importation settings, with the Central African Republic also named among particularly high-risk countries on 2026-08-16. The same file records Uganda’s outbreak declaration on 2026-07-28, its high reintroduction risk, sustained screening/referral/contact-follow-up recommendations, and readiness improvements in Angola, CAR, South Sudan, Tanzania, Kenya, Rwanda, Republic of the Congo and Zambia.
- `data/npi-summaries/npi_summary.json`, `data/web_research/effectiveness_summary.json`, `data/web_research/acceptance_summary.json`, and `data/web_research/other_findings_summary.json`: high-level response and countervailing-control evidence. These include continued border/PoE screening and sensitisation, but also incomplete control reporting, refusal of some screening/handwashing, disrupted burials, responder attacks, and reported response-worker strikes/payroll problems in DRC. These sources were used only for population-health response conditions.
- `data/processed/README_bdbv2026_mobility_data.md`, `data/raw/bdbv2026_mobility_data/data/cross-border-movements/README.md`, `data/raw/bdbv2026_mobility_data/data/cross-border-movements/raw/cross-border.csv`, and `.../processed/cross_border__poe_passengers__static.csv`: seven Uganda-side DRC crossings with a summed mean of 4,357 passengers/day and 30,500/week, noting that this is a static, partial seven-crossing extract and not an exhaustive flow. The largest listed weekly flows are Busunga–Kamango (9,158), Mpondwe–Mutwanga (7,326), Odramacaku–Ariwara (3,137), Vurra–Aru (3,964), and Goli–Mahagi (4,150); these are historical/static reference values, not current counts.
- `data/web_research/flexible_summary.json`: the published WHO modelling summary gives 12-week importation probabilities from the earlier 2026-06-08 calibration of Uganda 94.2%, South Sudan 69.3%, Rwanda 8.6%, and Burundi 2.0%; it explicitly says the projections shift when the confirmed-case count is revised. The same file records IOM support for more than 12.2 million screenings at 223 PoE/PoC sites across DRC and at-risk countries, including all nine target countries, and a REACH synthesis that mobility routes toward South Sudan, Uganda, Bas-Uele and the Congo River matter while mobility alone cannot explain transmission because of surveillance and contact-tracing gaps.
- `prior_forecasts/spread/2026-08-12.csv`: used only as a prior forecast for calibration. It assigned, for example, +4 imported-case probabilities of 0.36 to South Sudan, 0.14 to CAR, 0.07 to Rwanda, 0.06 to Burundi, 0.10 to Tanzania, 0.07 to Zambia, 0.06 to Angola, 0.11 to Kenya and 0.03 to Republic of the Congo at its 2026-09-06 horizon. The current forecast updates these values for continued late-August spread and uses the new four-Sunday horizon.

## Assessment and probability assignment

The probabilities are expert judgment calibrated to the evidence and to the prior forecast, not a fitted model. Imported-case risk rises with (i) an active outbreak in DRC, including late-August activity in the Uganda-facing corridor and continued expansion to additional provinces, (ii) the documented Uganda–West Nile–South Sudan movement corridor, (iii) the quantified Uganda-side crossing flows, and (iv) the published earlier 12-week model. It is moderated by Uganda’s declared outbreak end, continued PoE measures, and the repository’s readiness improvements in several at-risk countries. Local-transmission probabilities are lower because they require both an observed importation and establishment of at least one onward generation; their relative size also reflects the availability of early detection and response, not pathogen-specific assumptions.

| Neighbour | Driver assessment | Cumulative imported_case (+1,+2,+3,+4) | Cumulative local_transmission (+1,+2,+3,+4) |
|---|---|---:|---:|
| South Sudan | Highest target-country risk. WHO/INSP/Africa CDC explicitly link the Ariwara–Aru–Mahagi corridor to Eastern Equatoria and repeatedly identify South Sudan as high risk. Ongoing DRC expansion and incomplete surveillance raise the upper tail; readiness deployments are a counterweight. | 0.10, 0.17, 0.25, 0.32 | 0.03, 0.06, 0.10, 0.15 |
| Central African Republic | High regional-risk designation and IOM screening footprint, with direct DRC adjacency. The repository gives less evidence of a currently active border-adjacent source corridor than for South Sudan, so the probability is below South Sudan. Readiness deployment/reassessment is a countervailing factor. | 0.03, 0.06, 0.10, 0.14 | 0.01, 0.02, 0.03, 0.05 |
| Rwanda | Directly connected to active North Kivu and included in the earlier published model (8.6% over 12 weeks). The repository records continued North Kivu transmission and high regional risk, but does not provide a current Rwanda-specific event or a quantified current flow; improved readiness moderates the estimate. | 0.04, 0.07, 0.10, 0.13 | 0.01, 0.02, 0.03, 0.05 |
| Kenya | Uganda-linked regional connectivity and inclusion in the IOM at-risk-country footprint support a low-to-moderate probability. Kenya preparedness assessments and designated facilities are documented as improving; no direct current source-country border corridor is quantified in the repository. | 0.04, 0.06, 0.08, 0.11 | 0.01, 0.02, 0.03, 0.05 |
| Tanzania | Included in the IOM regional footprint and in the readiness-improvement set, with adjacency to the affected-country union. The repository does not identify a current active Tanzania-facing DRC corridor, so this remains below the eastern high-risk corridor estimates. | 0.03, 0.05, 0.07, 0.09 | 0.01, 0.02, 0.03, 0.04 |
| Zambia | DRC adjacency and IOM regional coverage provide a structural route, while the evidence records readiness improvement and no active Zambia-facing source corridor. This is a low probability with gradual accumulation. | 0.02, 0.03, 0.05, 0.07 | 0.01, 0.01, 0.02, 0.03 |
| Burundi | Direct regional adjacency and IOM/UNHCR regional coverage support a non-zero risk, but the published earlier country estimate was only 2.0% over 12 weeks and the repository does not identify a current active Burundi-facing source corridor. | 0.02, 0.03, 0.04, 0.05 | 0.01, 0.01, 0.02, 0.03 |
| Angola | DRC adjacency and IOM coverage support a small structural risk; readiness reassessment improved, while no current western source corridor or realized importation precedent is documented in the repository. | 0.01, 0.02, 0.03, 0.05 | 0.01, 0.01, 0.02, 0.03 |
| Republic of the Congo | Lowest estimate. The IOM footprint and possible onward movement from a geographically expanding DRC support a non-zero structural prior, but the repository’s active transmission and named high-risk corridors are concentrated in eastern/northeastern DRC rather than this western neighbour. | 0.01, 0.02, 0.03, 0.04 | 0.01, 0.01, 0.02, 0.02 |

The relative ordering for countries without a direct country-specific quantified estimate is a structural prior informed by the named corridors, source-country activity, the IOM/REACH regional mobility evidence, and readiness evidence. It should not be read as a measured country-specific attack rate.

## ANY_NEIGHBOUR calculation

For each event and horizon I used the requested approximate-independence formula over the nine target countries:

`P(ANY) = 1 - product_i(1 - p_i)`.

The arithmetic below uses the displayed two-decimal country probabilities in the CSV. It is only an approximation because a regional surge would positively correlate country risks.

### Imported case

- +1: `1 - (.99*.97*.90*.96*.98*.97*.98*.99*.96) = 1 - 0.734600 = 0.265400 -> 0.27`.
- +2: `1 - (.98*.94*.83*.93*.97*.95*.97*.98*.94) = 1 - 0.585788 = 0.414212 -> 0.41`.
- +3: `1 - (.97*.90*.75*.90*.96*.93*.95*.97*.92) = 1 - 0.446021 = 0.553979 -> 0.55`.
- +4: `1 - (.96*.86*.68*.87*.95*.91*.93*.95*.89) = 1 - 0.332016 = 0.667984 -> 0.67`.

The unrounded aggregate lies between the largest country probability and the sum of country probabilities at each horizon: +1 `0.10 <= 0.265400 <= 0.30`; +2 `0.17 <= 0.414212 <= 0.44`; +3 `0.25 <= 0.553979 <= 0.70`; +4 `0.32 <= 0.667984 <= 0.90`.

### Local transmission

- +1: `1 - (.99*.99*.97*.99*.99*.99*.99*.99*.99) = 1 - 0.895062 = 0.104938 -> 0.10`.
- +2: `1 - (.99*.98*.94*.98*.99*.98*.99*.99*.98) = 1 - 0.832862 = 0.167138 -> 0.17`.
- +3: `1 - (.98*.97*.90*.97*.98*.97*.98*.98*.97) = 1 - 0.734909 = 0.265091 -> 0.27`.
- +4: `1 - (.98*.95*.85*.95*.97*.96*.97*.97*.95) = 1 - 0.625752 = 0.374248 -> 0.37`.

These aggregates also satisfy the bounds: +1 `0.03 <= 0.104938 <= 0.11 -> displayed 0.10`, +2 `0.06 <= 0.167138 <= 0.18`, +3 `0.10 <= 0.265091 <= 0.27`, and +4 `0.15 <= 0.374248 <= 0.40`. The +1 local aggregate is rounded to 0.10 in the CSV; its unrounded value is 0.104938 and remains below the country-probability sum of 0.11.

## Leading indicators to watch

- New confirmed cases or newly affected zones in Aru, Ariwara, Mahagi, Tchomia, North Kivu, or other locations that connect to Uganda, South Sudan, CAR, or Rwanda; days since the last case in the named border-facing zones.
- Cross-border alerts, detected symptomatic travellers, body repatriations, and weekly passenger volumes at the Uganda-facing PoEs, especially the crossings assigned to Ariwara, Aru, Mahagi, Kamango and Mutwanga in the static extract.
- Any confirmed reintroduction in Uganda after its 2026-07-28 declaration, or a confirmed importation in South Sudan, CAR, Rwanda or Burundi; these would materially change the conditional local-transmission probabilities.
- Completeness and timeliness of PoE screening, alert verification, contact follow-up, safe-burial response and case reporting, including whether the late-August DRC numerical fallback is repaired and whether the qualitative 30-August report is followed by reliable numerical updates.
- Changes in country readiness, border measures, community acceptance, security access and response financing.

## Key uncertainties and limitations

The DRC numeric file mixes reliable component-series values through 28 August with missing-column fallbacks through 30 August and contains non-monotone final values; this makes the anchor qualitative/report-date based and reduces confidence in fine-grained trend extrapolation. The repository documents delayed initial detection, many community deaths, incomplete or inconsistent contact denominators, untested bodies, and gaps in point-of-entry reporting, so an officially confirmed case is not the same as an infection event. The only direct published country-level spillover model is a June 8 calibration with a 12-week horizon; it is useful as a high-level calibration, but it is not a current four-week estimate and explicitly shifts when case counts are revised. Mobility data are static, partial, and drawn from different historical windows; they indicate connectivity rather than current infectious movement. The aggregate assumes approximate independence even though correlated regional surges violate that assumption; it is provided to meet the requested comparison and should be interpreted as a model-based summary, not a precise regional probability.

All probability values in the CSV are interior, cumulative/non-decreasing, and local-transmission values do not exceed imported-case values for the same country and horizon. No operational biological or clinical material was used.
