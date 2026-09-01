# BDBV cross-border spillover forecast — 2026-09-01

## Scope and interpretation

This is a population-level, non-actionable forecast for the probability that an officially confirmed Bundibugyo virus (BDBV) case is detected in a neighbouring country by the end of each Sunday reporting week. `imported_case` means at least one officially confirmed BDBV case detected in the target country by that horizon. `local_transmission` means sustained transmission with at least one onward generation established by that horizon. The probabilities are cumulative, rounded to two decimal places, and are judgemental scenario probabilities rather than estimates of a biological transmission parameter.

The affected/source countries are `DRC;Uganda`. They are not forecast targets. The target set is the union of their land-border neighbours, excluding the affected countries:

`Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya`.

Countries with isolated imported or medevac cases and no land-border adjacency, including France and Germany, were excluded. The set is a static geography prior; no risk is assigned from geography alone without an evidence or explicitly labelled structural-prior adjustment.

## Sources actually read and evidence used

The numerical inputs were read from:

* `data/processed/DRC_numerical_data_daily.csv` and its metadata file. The 2026-08-28 row is `5,945` cumulative confirmed cases, `2,862` cumulative confirmed deaths, `1,327` recoveries, and `896` suspected cases in isolation. Later rows are internally inconsistent resets (`2026-08-29` and `2026-08-30`), and the metadata identifies the 2026-08-30 values as a fallback artifact. I therefore did not use those reset values as the anchor.
* `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`. The latest row is 2026-07-28: `20` cumulative confirmed cases, `2` deaths, `15` imported cases, and `5` local cases; the case series has no new confirmed case on that date.

The qualitative inputs were read from `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`. The pharma summary did not provide a risk-relevant target-country spillover estimate and no operational or biological material was used. The prior solution `prior_forecasts/spread/2026-08-12.csv` was read only as a calibration comparator; its probabilities were not copied.

The main evidence used was:

* WHO/Africa CDC/INSP summaries classify DRC national risk as very high and cross-border risk as high. The latest risk summary (2026-08-16) says cross-border risk remains elevated and specifically identifies Uganda, South Sudan and the Central African Republic as particularly exposed because of proximity and established mobility corridors.
* The same summaries identify active, high-mobility routes linking the outbreak to neighbours: Ariwara–Aru–Mahagi toward Uganda and onward to South Sudan; Bunia–Tchomia around Lake Albert; and Beni–Kasindi. The Ituri summaries describe porous borders, informal crossings, trade, artisanal mining and displacement as continuing mobility drivers. Border-area transmission remained active in the spread summary: Aru last confirmed case 2026-08-28, Tchomia 2026-08-29, and Beni 2026-08-30. These dates are location-level surveillance dates, not inferred onset dates.
* The DRC spread summaries show continued geographic extension into Haut-Uele and Tshopo, while the context summaries report incomplete or intermittent surveillance and low point-of-entry reporting in those provinces. The latest cited point-of-entry/control reporting completeness was 64% in Haut-Uele on 2026-08-29 and 55% in Bas-Uele on 2026-08-30; these are reporting-quality indicators, not estimates of missed cases.
* Uganda’s outbreak was declared over on 2026-07-28, but WHO/Africa CDC continued to describe high re-introduction risk because of ongoing DRC transmission and sustained movement. Uganda’s 15 imported and 5 local cases provide realized regional importation and onward-transmission precedent. Countervailing evidence includes completed follow-up of identified contacts, active border screening, high-risk-district preparedness, and operational border laboratories described in the Uganda and NPI summaries.
* WHO’s regional framework places South Sudan, Kenya and Tanzania in the high-priority tier; Rwanda and Burundi are also high-priority border-preparedness countries, while Angola, the Central African Republic, the Republic of the Congo and Zambia are in the next priority tier. Repeat readiness assessments were reported to be improving in several high-priority countries by 2026-08-16. This preparedness evidence lowers `local_transmission` relative to `imported_case`, but does not remove importation risk.

## Anchor and horizons

`forecast_date` is 2026-09-01 from the run context. The anchor is `anchor_date = 2026-08-28`, the latest internally coherent DRC numerical row available in the repository and the latest reliable affected-country numerical data used here. Uganda’s series is older and outbreak-ended, but it remains relevant as a recent importation precedent and re-introduction source. The newest situation-report summaries are dated 2026-08-31 and describe reports for the 2026-08-30 reporting day; those summaries confirm ongoing DRC activity and were used qualitatively, not to replace the inconsistent numerical row.

The next Sunday week-endings on or after the forecast date are:

| Horizon | Horizon date | Days from anchor |
|---|---|---:|
| +1 | 2026-09-06 | 9 |
| +2 | 2026-09-13 | 16 |
| +3 | 2026-09-20 | 23 |
| +4 | 2026-09-27 | 30 |

## Per-neighbour assessment and assigned probabilities

The values below are the cumulative probabilities written to the CSV. The four entries in each cell are horizons +1 through +4. All target-country levels are structural priors adjusted by the evidence above; they are not claimed to be observed frequencies.

| Neighbour | Imported case (+1,+2,+3,+4) | Local transmission (+1,+2,+3,+4) | Driver assessment |
|---|---:|---:|---|
| South Sudan | 0.10, 0.17, 0.24, 0.31 | 0.03, 0.06, 0.10, 0.14 | Highest structural risk: the Ariwara–Aru–Mahagi corridor reaches Uganda’s West Nile region and onward to Eastern Equatoria, and WHO explicitly names South Sudan as high risk of importation. Its tabletop exercise, repeat readiness assessment and regional support are countervailing factors, so local transmission stays below importation. |
| Rwanda | 0.07, 0.13, 0.19, 0.25 | 0.02, 0.04, 0.07, 0.10 | Elevated structural risk from direct adjacency to active North Kivu and regional mobility. The evidence base does not provide a current Rwanda case signal, so the level is below the direct Uganda/South Sudan corridor prior; improved readiness lowers onward spread. |
| Burundi | 0.06, 0.11, 0.16, 0.21 | 0.02, 0.04, 0.06, 0.08 | Direct DRC border and regional mobility support an elevated prior, but the repository describes South Kivu as having no recent confirmed case and an ended episode, which is a counterweight relative to active North Kivu and the Uganda-facing corridor. |
| Central African Republic | 0.04, 0.07, 0.10, 0.14 | 0.01, 0.02, 0.04, 0.06 | WHO’s latest regional assessment specifically names CAR as particularly exposed because of proximity and established mobility corridors; the level is moderated because no target-country event or named current CAR-facing corridor is reported. |
| Tanzania | 0.05, 0.09, 0.13, 0.17 | 0.01, 0.03, 0.05, 0.07 | High-priority preparedness country with a repeat assessment showing improvement. No current target-country event or directly named active corridor to Tanzania appears in the read evidence, so its prior is below the main eastern DRC corridors. |
| Kenya | 0.04, 0.08, 0.12, 0.16 | 0.01, 0.03, 0.05, 0.07 | High-priority country with regional preparedness deployments and a mobility connection through Uganda. Screening and preparedness lower local-transmission risk, while the indirect corridor keeps importation probability above the most distant targets. |
| Zambia | 0.03, 0.06, 0.09, 0.12 | 0.01, 0.02, 0.03, 0.04 | Land-border structural prior with no current named DRC–Zambia corridor or target-country signal in the repository. Repeat readiness improvement is a countervailing factor. |
| Angola | 0.02, 0.04, 0.07, 0.09 | 0.01, 0.02, 0.03, 0.04 | Lower structural prior because no active Angola-facing corridor or target-country signal is reported. Preparedness improvement and high-level border readiness reduce local-transmission probability. |
| Republic of the Congo | 0.02, 0.04, 0.06, 0.08 | 0.01, 0.02, 0.03, 0.04 | Lowest assigned prior among the listed neighbours because the read summaries provide no active DRC-facing corridor or target-country signal for this four-week window; it remains interior rather than zero because DRC regional transmission and reporting uncertainty persist. |

These assignments are cumulative and intentionally differentiated. `local_transmission` is lower than `imported_case` because establishment requires both an importation and an onward generation, while detection and preparedness can interrupt a first imported event.

## ANY_NEIGHBOUR calculation

I used the requested approximate-independence calculation, conditional on the common regional situation: `ANY = 1 − product(1 − p_i)`. This is a simplifying assumption; a regional surge, shared movement corridors or shared reporting changes would positively correlate countries and can make the calculation understate joint risk.

Using the displayed country probabilities, the hand calculations are:

| Event/horizon | Product of no-event probabilities | 1 − product | CSV value | Max p_i / sum p_i check |
|---|---:|---:|---:|---:|
| imported +1 | 0.98×0.96×0.90×0.93×0.94×0.95×0.97×0.98×0.96 = 0.6417 | 0.3583 | 0.36 | 0.10 / 0.43 |
| imported +2 | 0.96×0.93×0.83×0.87×0.89×0.91×0.94×0.96×0.92 = 0.4335 | 0.5665 | 0.57 | 0.17 / 0.79 |
| imported +3 | 0.94×0.90×0.76×0.81×0.84×0.87×0.91×0.93×0.88 = 0.2834 | 0.7166 | 0.72 | 0.24 / 1.06 |
| imported +4 | 0.92×0.86×0.69×0.75×0.79×0.83×0.88×0.91×0.84 = 0.1571 | 0.8429 | 0.84 | 0.31 / 1.53 |
| local +1 | 0.99×0.99×0.97×0.98×0.98×0.99×0.99×0.99×0.99 = 0.8771 | 0.1229 | 0.12 | 0.03 / 0.13 |
| local +2 | 0.98×0.98×0.94×0.96×0.96×0.97×0.98×0.98×0.97 = 0.7518 | 0.2482 | 0.25 | 0.06 / 0.28 |
| local +3 | 0.97×0.96×0.90×0.93×0.94×0.95×0.97×0.97×0.95 = 0.6221 | 0.3779 | 0.38 | 0.10 / 0.46 |
| local +4 | 0.96×0.94×0.86×0.90×0.93×0.92×0.96×0.96×0.93 = 0.4763 | 0.5237 | 0.52 | 0.14 / 0.60 |

The rounded aggregate values satisfy the requested bounds against the displayed country values: `max_i p_i ≤ ANY ≤ sum_i p_i` in every event/horizon. The CSV has 9 named neighbours plus `ANY_NEIGHBOUR`, 8 rows per country, 80 data rows total, and no DRC or Uganda target-country rows.

## Leading indicators to watch

The most informative updates are new confirmed cases and last-case dates in the Uganda-facing DRC zones Aru, Ariwara, Mahagi and Tchomia, and in Beni/North Kivu; new spread into Haut-Uele or Tshopo; any officially confirmed imported case in a target country; point-of-entry reporting completeness; contact-follow-up completeness; and whether border screening, referral coordination and national preparedness remain functional. A first confirmed case in South Sudan, Rwanda, Burundi, CAR or Tanzania would move the relevant target immediately from a forward-risk estimate to an observed importation state.

## Key uncertainties

The DRC numerical feed contains parser/fallback resets after 2026-08-28, so the forecast uses the latest coherent row and treats the 2026-08-30 fallback values as unusable. The qualitative summaries report delayed, incomplete or intermittent surveillance in several affected DRC provinces, especially Haut-Uele, Bas-Uele and Tshopo; apparent silence can therefore reflect reporting limitations. Uganda’s target-country outbreak has ended, but ongoing DRC transmission and movement maintain re-introduction risk. There is no country-specific current event series for most target countries in the repository, so their levels are structural priors and are uncertain. Finally, approximate independence is only a calculation convention: shared corridors and a regional surge would correlate risks, while preparedness and early detection could reduce local establishment after importation.
