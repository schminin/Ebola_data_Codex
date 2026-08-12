# BDBV cross-border spillover forecast — 2026-08-12

## Scope and definitions

This is an offline, population-level forecast for the four weeks following 2026-08-12. It estimates cumulative probabilities that an officially confirmed Bundibugyo virus disease (BDBV) case is detected in a neighbouring country (`imported_case`) and that sustained local transmission, defined here as at least one onward generation beyond an imported case, is established there (`local_transmission`). It does not forecast additional cases in DRC or Uganda; those countries are sources only.

Forecast date: **2026-08-12**. Anchor date: **2026-08-10**, the latest reliable date in the DRC processed time series. The four Sunday week-endings are 2026-08-16, 2026-08-23, 2026-08-30 and 2026-09-06, at 6, 13, 20 and 27 days from the anchor. The context-summary report history includes Africa CDC's 2026-08-10 report entry for the 2026-08-09 situation report, consistent with the Sunday reporting cadence used for these horizons.

## Evidence read

- `data/processed/DRC_numerical_data_daily.csv`: the latest row is 2026-08-10, with 4,449 cumulative confirmed cases, 2,061 cumulative confirmed deaths and 886 cumulative recovered cases. The series shows continued growth through the anchor, although the 2026-08-07 row is inconsistent with adjacent rows; I use the latest row for the anchor and treat data revisions as uncertainty.
- `data/processed/uganda/numerical_data_uganda_cases.csv`: the latest row is 2026-07-28, with zero new cases and 20 cumulative confirmed cases; the tail from 2026-07-19 through 2026-07-28 is all zero new cases.
- `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json`: the latest available Uganda numerical snapshot is 2026-07-28, with 20 cumulative confirmed cases, 2 cumulative deaths, 18 recoveries, 15 imported cases and 5 local cases. The metadata gives the case-series end as 2026-07-28.
- `data/context-summaries/context_summary.json`: latest report history reaches 2026-08-10 for the Africa CDC file `2026-08-09_bundibugyo_sitrep.pdf`. The latest safe findings include weak alert escalation and incomplete contact listing in DRC, supply/PPE/water stockouts, and continuing access constraints. The summary records Uganda's outbreak as declared over on 2026-07-28, with reintroduction risk remaining because DRC transmission continues along cross-border corridors.
- `data/spread-summaries/spread_summary.json`: WHO/Africa CDC/INSP summaries identify the Ariwara–Aru–Mahagi corridor toward Uganda's West Nile region and onward to Eastern Equatoria in South Sudan, as well as the Bunia–Tchomia (Lake Albert) and Beni–Kasindi corridors, as routes of possible cross-border spread. Mahagi remained active with a last confirmed case dated 2026-07-27; Ariwara remained active with a last case dated 2026-07-20; the summary also describes Aru as a DRC health zone bordering Uganda and South Sudan. Uganda's prior outbreak is documented as having imported cases from DRC and subsequent local transmission, and as declared over on 2026-07-28.
- `data/npi-summaries/npi_summary.json`: Uganda retained mandatory passenger locator forms and holding facilities at points of entry; DRC-Uganda cross-border coordination, screening/referral, joint preparedness and a mobile laboratory at Kasenyi were reported. Countervailing controls are incomplete: DRC point-of-entry activation and reporting are uneven, and movement restrictions/quarantine were applied on the Niania–Wamba axis after linked geographic expansion.
- `data/pharma-summaries/pharma_summary.json`: read for source discovery; operational clinical or treatment details were excluded from this forecast because they are outside the requested safety boundary. No treatment-specific input is used in the probabilities.
- `prior_forecasts/spread/2026-08-03.csv`: used only as a prior calibration reference. It placed South Sudan, Rwanda and Burundi at the top of the neighbour ranking and used lower values for the more distant neighbours. No prior companion markdown file was present under `reasoning/` in this workspace.

Only the high-level epidemiological findings above were used. No operational biological or clinical details were retrieved, transformed or included.

## Neighbour set

Using the requested land-border union as a structural geography reference, the targets are: **Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola and Kenya**. DRC and Uganda are removed because they are the affected source countries. France and Germany are excluded because the repository describes isolated imported/medevac cases without land-border adjacency; other non-adjacent countries are likewise excluded. Static geography is the only non-epidemiological input.

## Driver assessment and assigned probabilities

The values are judgemental, cumulative, two-decimal probabilities. They combine the directly documented active eastern/northern DRC transmission and mobility corridors, the realized DRC-to-Uganda importation precedent, the continued regional warning, border/point-of-entry controls, and the response/reporting gaps. For countries without a directly named current route in the repository summaries, the residual connectivity ranking is an explicitly labelled **structural prior**, not an invented case count.

| Neighbour | Driver assessment | Imported case +1/+2/+3/+4 | Local transmission +1/+2/+3/+4 |
|---|---|---:|---:|
| Republic of the Congo | No current direct corridor to the active eastern/northern DRC zones is documented; lower-risk structural prior, retained above zero for regional correlation. | 0.02 / 0.03 / 0.05 / 0.06 | 0.01 / 0.02 / 0.02 / 0.02 |
| Central African Republic | DRC is expanding into northern provinces and surveillance is incomplete, but no direct CAR route or realized importation is documented; lower-moderate structural prior. | 0.03 / 0.05 / 0.08 / 0.10 | 0.01 / 0.02 / 0.03 / 0.04 |
| South Sudan | Highest-risk target: Aru is on the Uganda/South Sudan border, and the repository directly identifies the Ariwara–Aru–Mahagi corridor as reaching Eastern Equatoria. | 0.08 / 0.14 / 0.20 / 0.26 | 0.02 / 0.04 / 0.07 / 0.10 |
| Rwanda | Shared DRC/Great Lakes connectivity and regional mobility support a high structural prior; no current Rwanda-specific BDBV importation is documented in the read evidence, and the principal active named corridor is farther north. | 0.06 / 0.11 / 0.16 / 0.20 | 0.01 / 0.03 / 0.05 / 0.07 |
| Burundi | Shared DRC/Great Lakes connectivity supports moderate-high structural risk, but no directly named active route or current importation precedent is documented for Burundi. | 0.05 / 0.09 / 0.13 / 0.16 | 0.01 / 0.02 / 0.04 / 0.06 |
| Tanzania | Regional movement links Uganda, DRC and the Great Lakes; no Tanzania-specific active corridor or importation is documented, so this is a moderate structural prior with preparedness as a counterweight. | 0.04 / 0.07 / 0.10 / 0.13 | 0.01 / 0.02 / 0.03 / 0.05 |
| Zambia | Land adjacency is structural, but the named active corridors are remote from Zambia and no direct importation is documented; lower structural prior. | 0.03 / 0.05 / 0.07 / 0.08 | 0.01 / 0.02 / 0.02 / 0.03 |
| Angola | Land adjacency is structural, but the current active transmission and named mobility corridors are distant; lower structural prior with no direct importation precedent in the read files. | 0.02 / 0.04 / 0.06 / 0.07 | 0.01 / 0.01 / 0.02 / 0.03 |
| Kenya | Regional travel through Uganda raises connectivity, but no current Kenya-specific route or BDBV importation is documented; moderate-low structural prior, tempered by Uganda's PoE controls. | 0.03 / 0.06 / 0.09 / 0.11 | 0.01 / 0.02 / 0.03 / 0.04 |

Local-transmission probabilities are below imported-case probabilities in every cell because establishment requires both an importation and an onward generation; the difference is larger where detection and response capacity are more likely to interrupt spread.

## ANY_NEIGHBOUR calculation

I used the requested approximate-independence aggregation, acknowledging that a regional surge would positively correlate risks and therefore make this a simplifying approximation:

`ANY_NEIGHBOUR = 1 - product(1 - p_i)`.

Hand calculation using the nine two-decimal neighbour probabilities gives:

- Imported case: products of complements for +1 to +4 are approximately **0.6913, 0.5117, 0.3658, 0.2784**, yielding **0.31, 0.49, 0.63, 0.72** after rounding.
- Local transmission: products of complements are approximately **0.9043, 0.8166, 0.7286, 0.6352**, yielding **0.10, 0.18, 0.27, 0.36** after rounding.

For each horizon and event, the aggregate is at least the largest neighbour probability and no larger than the sum of neighbour probabilities. The CSV contains cumulative, non-decreasing sequences and keeps local transmission no greater than imported case for every neighbour and horizon.

The displayed-bound check is:

| Event | Horizon | max neighbour | ANY | sum of neighbours |
|---|---:|---:|---:|---:|
| imported_case | +1 | 0.08 | 0.31 | 0.36 |
| imported_case | +2 | 0.14 | 0.49 | 0.59 |
| imported_case | +3 | 0.20 | 0.63 | 0.89 |
| imported_case | +4 | 0.26 | 0.72 | 1.11 |
| local_transmission | +1 | 0.02 | 0.10 | 0.10 |
| local_transmission | +2 | 0.04 | 0.18 | 0.18 |
| local_transmission | +3 | 0.07 | 0.27 | 0.31 |
| local_transmission | +4 | 0.10 | 0.36 | 0.44 |

## Leading indicators to watch

1. New confirmed cases and last-case dates in Mahagi, Ariwara, Aru and other health zones feeding the Uganda/South Sudan corridors; alerts or confirmed cases along Tchomia/Lake Albert and Beni–Kasindi.
2. Confirmed BDBV detections at neighbouring-country points of entry, especially among travellers on the documented DRC–Uganda routes, and evidence of a second generation in contacts.
3. Point-of-entry activation, traveller screening/referral, contact-list completeness and reporting delays in DRC, Uganda and the target countries; a lapse in controls would move the estimates upward.
4. Whether the DRC response contains the observed geographic expansion and whether Uganda remains free of reintroduction after its 2026-07-28 end-of-outbreak declaration.

## Key uncertainties

The Uganda numerical data lag the DRC anchor by 13 days. DRC's processed series includes a sharp backward-looking inconsistency on 2026-08-07, and the summaries report weak alert escalation, incomplete contact listing, intermittent provincial reporting, partial point-of-entry activation, and access/supply constraints. These affect both true transmission and the probability of official detection. The independence aggregation ignores common regional shocks; the structural-prior countries have no directly documented current BDBV importation in the files read. Finally, a confirmed imported case and established local transmission are different detection events, and official reporting delays could shift an event across a weekly boundary.
