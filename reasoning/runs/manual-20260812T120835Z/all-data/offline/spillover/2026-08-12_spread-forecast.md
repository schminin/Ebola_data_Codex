# BDBV cross-border spillover forecast — 2026-08-12

## Scope and framing

This is a non-actionable, population-level forecast of reported BDBV events in countries neighbouring the currently affected source countries. It does not forecast DRC or Uganda themselves. The source countries are `DRC;Uganda`; they are excluded from the target rows.

Forecast date: **2026-08-12** (the run date supplied in the task contract).

Anchor: **2026-08-10**. This is the latest reliable DRC numerical date in `data/processed/DRC_numerical_data_daily.csv`, whose metadata records 4,449 cumulative confirmed cases and 2,061 cumulative confirmed deaths on that date. The Uganda numerical snapshot in `data/processed/uganda/numerical_data_uganda_numerical_values.csv` ends on 2026-07-28; the qualitative outbreak record in `data/spread-summaries/spread_summary.json` records Uganda's outbreak as declared over on 2026-07-28, while continued reintroduction risk remains because DRC transmission continues.

The four Sunday reporting week-endings are:

| Horizon | Horizon date | Days from anchor |
|---|---|---:|
| +1 | 2026-08-16 | 6 |
| +2 | 2026-08-23 | 13 |
| +3 | 2026-08-30 | 20 |
| +4 | 2026-09-06 | 27 |

The derived neighbour set is the required union of the land-border neighbours of DRC and Uganda, excluding the two affected countries: **Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya**. France and Germany are excluded because the repository describes medically evacuated/imported cases there without land-border adjacency. Uganda is not a target row because it is an affected source country, despite its role in the source-country set.

## Evidence read

The forecast uses only files read in this repository:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`: latest DRC national time series through 2026-08-10.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`: Uganda snapshot through 2026-07-28.
- `data/context-summaries/context_summary.json` and `data/spread-summaries/spread_summary.json`: WHO, INSP, Africa CDC and other screened high-level epidemiological summaries, including DRC geographic expansion, Uganda's imported-case precedent, cross-border corridors, preparedness, surveillance quality and regional risk.
- `data/npi-summaries/npi_summary.json`: high-level controls and risk communication, including continued point-of-entry activity and the temporary Niania–Wamba movement control after new DRC spread along that axis.
- `data/pharma-summaries/pharma_summary.json`: high-level response-capacity context only; no operational biological or clinical details were used.
- `data/web_research/flexible_summary.json`: (i) the published WHO modelling study's 12-week importation probabilities for Uganda, South Sudan, Rwanda and Burundi; (ii) a 27 July spatial-risk preprint ranking South Sudan, Rwanda, Kenya, Tanzania, Zambia, Angola, CAR and Burundi among higher-risk destinations and identifying readiness gaps; (iii) the IOM 27 July–2 August multi-country situation report; and (iv) high-level mobility context for the Goli–Mahagi–Bunia route.
- `data/processed/README_bdbv2026_mobility_data.md`, `data/raw/bdbv2026_mobility_data/data/cross-border-movements/README.md`, `data/raw/bdbv2026_mobility_data/data/cross-border-movements/raw/cross-border.csv`, and `.../processed/cross_border__poe_passengers__static.csv`: static Uganda-facing PoE exposure data. The seven listed PoEs sum to 4,357 mean daily passengers entering Uganda; this is a static, sparse observation and not a complete border denominator.
- `prior_forecasts/spread/2026-08-03.csv`: read as a previous forecast for comparison/calibration only; its values were not copied as current output.

Key evidence points were: DRC remained in sustained transmission with geographic extension through the latest qualitative summaries; new DRC health zones were still being reported in early August, including Gombari and Bafwasende on 2026-08-05; DRC surveillance and contact listing were incomplete; and Uganda's earlier outbreak included realized DRC-to-Uganda importations, including a truck-driver route event. WHO/Africa CDC summaries continued to identify high reintroduction risk along the Ariwara–Aru–Mahagi corridor toward Uganda's West Nile region and onward to South Sudan, while the broader regional assessments kept the risk of cross-border spread high. Countervailing evidence includes Uganda's completed outbreak response and point-of-entry screening, strengthened South Sudan and Kenya preparedness, the large regional screening footprint reported by IOM, and temporary controls on the newly implicated Niania–Wamba axis.

## Method and assumptions

`imported_case` means at least one officially confirmed BDBV case detected in the target country by the end of the stated week. `local_transmission` means sustained local transmission, defined here as at least one onward generation beyond an imported case being established by that time. All values are cumulative and therefore non-decreasing across horizons.

These are expert-elicited rare-event probabilities anchored to the repository evidence, not a fitted mechanistic model. The published WHO model in `data/web_research/flexible_summary.json` gave 12-week importation probabilities of 69.3% for South Sudan, 8.6% for Rwanda and 2.0% for Burundi (Uganda was 94.2%, but Uganda is an affected source country and is not forecast here). As a hand calibration, a constant-hazard three-block conversion gives approximately 1−(1−0.693)^(1/3)=0.33 for South Sudan, 1−(1−0.086)^(1/3)=0.03 for Rwanda and 1−(1−0.020)^(1/3)=0.007 for Burundi over four weeks. The current DRC trajectory is later and more extensive than that model's 8 June calibration, so the assigned values are modestly updated upward where the later corridor and readiness evidence supports it. The 27 July spatial preprint is used directionally only because it is a single non-peer-reviewed source.

For `local_transmission`, there is no observed confirmed BDBV target-country outbreak in the repository beyond DRC and Uganda. Values are therefore explicitly **structural priors**, conditional on an imported case, adjusted downward where preparedness and rapid detection are documented and upward where readiness gaps or weak surveillance are documented. They are not clinical or operational estimates.

## Per-neighbour driver assessment and assigned probabilities

The table gives the complete cumulative sequences used in the CSV: imported case first, then local transmission.

| Neighbour | Driver assessment | Imported case (+1,+2,+3,+4) | Local transmission (+1,+2,+3,+4) |
|---|---|---:|---:|
| Republic of the Congo | **Structural prior, low.** It is separated from the eastern/northern DRC hotspots; the mobility summary flags Congo River and Republic-of-the-Congo-border settlements as surveillance priorities only if Kisangani spread grows. No realized BDBV importation precedent was found for this country. | 0.01, 0.01, 0.02, 0.03 | 0.01, 0.01, 0.01, 0.02 |
| Central African Republic | Direct DRC adjacency and included among higher-risk destinations in the spatial preprint, with readiness gaps identified there. Current active transmission is concentrated farther east, so the value is below the main eastern corridors. | 0.02, 0.04, 0.06, 0.08 | 0.01, 0.01, 0.02, 0.03 |
| South Sudan | **Highest risk.** WHO identifies sustained mobility along the Ariwara–Aru–Mahagi corridor toward Uganda's West Nile region and onward to Eastern Equatoria; the published 12-week model gives 69.3% importation risk. A readiness exercise and later strengthening are counterweights, so local-transmission risk is materially below importation risk. | 0.10, 0.18, 0.27, 0.36 | 0.03, 0.05, 0.09, 0.14 |
| Rwanda | Direct eastern-DRC adjacency, informal trade and displacement connectivity, and a high-risk ranking in the spatial preprint. The published 12-week model gives 8.6%; border/travel controls are a counterweight and no realized BDBV importation was found in the repository. | 0.03, 0.04, 0.05, 0.07 | 0.01, 0.01, 0.02, 0.03 |
| Burundi | Direct DRC adjacency and refugee/displacement connectivity; the spatial preprint identifies both elevated risk and readiness gaps. The published 12-week model gives 2.0%, while regional preparedness financing is a countervailing factor. | 0.02, 0.03, 0.04, 0.06 | 0.01, 0.01, 0.02, 0.03 |
| Tanzania | **Structural prior informed by evidence.** It is a DRC/Uganda regional neighbour and is in the spatial preprint's higher-risk set; the direct eastern outbreak focus and the lack of a country-specific realized importation signal keep it below South Sudan. | 0.03, 0.05, 0.07, 0.10 | 0.01, 0.02, 0.03, 0.05 |
| Zambia | **Structural prior informed by evidence.** It is in the spatial preprint's higher-risk set but is farther from the current eastern/northern DRC hotspots and has no realized BDBV importation precedent in the repository. | 0.02, 0.03, 0.05, 0.07 | 0.01, 0.01, 0.02, 0.03 |
| Angola | **Structural prior informed by evidence.** It is a DRC land-border neighbour and appears in the spatial preprint's higher-risk set, but current transmission and documented mobility corridors are more eastern/northern; this keeps the four-week probability low. | 0.01, 0.02, 0.04, 0.06 | 0.01, 0.01, 0.02, 0.03 |
| Kenya | High connectivity through the Goli–Mahagi–Bunia trade/mobility route and onward Uganda links; Kenya is in the spatial preprint's higher-risk set. WHO reports that Kenya's preparedness facilities and guidance were assessed and strengthened, reducing the local-transmission probability relative to importation. | 0.03, 0.05, 0.08, 0.11 | 0.01, 0.02, 0.03, 0.05 |

## ANY_NEIGHBOUR arithmetic

I used the requested approximate-independence calculation, acknowledging that a regional surge would make risks positively correlated and therefore make this aggregate optimistic as a literal independence calculation:

`ANY = 1 − product(1 − p_i)` across the nine neighbours, using the displayed two-decimal neighbour probabilities.

Hand calculation from the nine complement products:

| Event | +1 complement product → ANY | +2 complement product → ANY | +3 complement product → ANY | +4 complement product → ANY |
|---|---:|---:|---:|---:|
| imported_case | 0.7577 → **0.24** | 0.6226 → **0.38** | 0.4786 → **0.52** | 0.3496 → **0.65** |
| local_transmission | 0.8951 → **0.10** | 0.8590 → **0.14** | 0.7670 → **0.23** | 0.6532 → **0.35** |

For example, imported-case +4 is `1 − (0.97×0.92×0.64×0.93×0.94×0.90×0.93×0.94×0.89) = 1 − 0.3496 = 0.6504`, rounded to 0.65. The aggregate is bounded by the largest neighbour probability and the sum of neighbour probabilities at each horizon, subject to final two-decimal rounding.

## Leading indicators to watch

- New confirmed cases or deaths in DRC border-adjacent zones, especially the Mahagi–Aru–Ariwara corridor, Nia-Nia-linked axes, North Kivu border routes, and newly affected Haut-Uele/Tshopo zones.
- Any confirmed case in Uganda after its 2026-07-28 end declaration, or a new case in South Sudan, Rwanda, Burundi, Tanzania or Kenya with an epidemiological link to DRC/Uganda.
- Weekly point-of-entry screening volumes, traveller alerts, referral signals, and contact-follow-up completeness; distinguish true decline from missing provincial reporting.
- Whether the Niania–Wamba movement control and other point-of-entry measures persist, expand, or are bypassed, and whether reporting completeness improves in Tshopo and Haut-Uele.
- New WHO/Africa CDC regional risk assessments around the 2026-08-18 IHR Emergency Committee decision point.

## Key uncertainties

The DRC series has reporting gaps, revisions and suspected-case backlogs; the DRC anchor is therefore the latest reliable national numerical date, not a claim that transmission stopped on that date. Uganda's numerical snapshot is older than the DRC anchor, although the qualitative series records the outbreak end declaration and continued reintroduction risk. Mobility products are static or historical, sparse, and not exhaustive border denominators; the Uganda PoE product measures passengers entering Uganda and cannot be directly converted into country-specific importation hazards. Country-specific data for most neighbours are sparse, so geography-based rankings and the local-transmission component are explicitly structural priors. Finally, approximate independence understates correlation during a synchronized regional surge; the aggregate is provided to satisfy the requested comparison and should not be read as a fully calibrated joint probability.

Output: `forecasts/spread/2026-08-12.csv`.
