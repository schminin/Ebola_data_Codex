# Four-week BDBV cross-border spillover forecast — 15 September 2026

## Scope and frame

This is a population-level forecast of the probability that a land neighbour
will **observe** an officially confirmed Bundibugyo virus disease (BDBV)
importation or sustained local transmission.  It forecasts neither case counts
nor either affected source country.

- Forecast date: **2026-09-15 UTC**.
- Source countries: **DRC;Uganda**. Uganda remains in the specified source set;
  its processed case series has ended, but its realized DRC-linked importations
  and shared-border corridors remain part of the source-country frame.
- Anchor: **2026-09-12**, the latest reliable affected-country numerical
  observation. DRC reported 7,200 cumulative confirmed cases, 3,475 confirmed
  deaths, 1,712 recoveries and 923 suspected cases in isolation. This is an
  increase of 596 confirmed cases from 6,604 on 2026-09-05. Uganda's processed
  case series ends at 20 cumulative confirmed cases on 2026-07-28.
- Week-endings: the newest WHO/INSP situation-report cadence is weekly Sunday
  reporting. The next four Sundays on or after the issue date are +1
  **2026-09-20**, +2 **2026-09-27**, +3 **2026-10-04**, and +4
  **2026-10-11**: 8, 15, 22 and 29 days from the anchor.

The derived land-neighbour union, excluding source countries, is: **Republic
of the Congo, Central African Republic, South Sudan, Rwanda, Burundi,
Tanzania, Zambia, Angola and Kenya.** France and Germany are excluded because
the repository records travel/medical-transfer events rather than a land-border
relationship. DRC and Uganda do not occur as forecast targets.

## Evidence register

Current-outbreak data and all numerical outbreak figures below are from the
frozen repository, not from web updates.

| Source | Date and use | URL or repository trace |
| --- | --- | --- |
| DRC numerical series and metadata | Anchor 2026-09-12; 7-day change and source-report trace | [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv), [`data/processed/DRC_numerical_data_daily_metadata.json`](../data/processed/DRC_numerical_data_daily_metadata.json); [INSP SitRep 121](https://insp.cd/sitrep-n121-mvebdb-12-09-2026/), reporting date 2026-09-12, published 2026-09-13 |
| Uganda numerical series and metadata | Endpoint 2026-07-28 and historical DRC-linked importation context | [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv), [`data/processed/uganda/numerical_data_uganda_metadata.json`](../data/processed/uganda/numerical_data_uganda_metadata.json) |
| Frozen qualitative summaries | Current zone activity, cross-provincial extension, surveillance and response indicators through 2026-09-13 | [`data/spread-summaries/spread_summary.json`](../data/spread-summaries/spread_summary.json), [`data/context-summaries/context_summary.json`](../data/context-summaries/context_summary.json), [`data/npi-summaries/npi_summary.json`](../data/npi-summaries/npi_summary.json), [`data/pharma-summaries/pharma_summary.json`](../data/pharma-summaries/pharma_summary.json) |
| WHO External Situation Report 17 | High-level regional trend and weekly Sunday situation-report context; data as of 2026-09-06 | [WHO AFRO report 17](https://afro.who.int/countries/democratic-republic-of-congo/publication/ebola-bundibugyo-virus-disease-outbreak-0), September 2026 |
| WHO Disease Outbreak News DON617 | High-level assessment of sustained DRC transmission, geographic expansion and cross-border risk | [WHO DON617](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON617), 2026-09-10 |
| WHO Disease Outbreak News DON612/DON614 | Published high-level risk assessment: land-border risk high owing to cross-border trade/mining mobility and variable readiness; Uganda's realized imported cases and eastern DRC–western Uganda corridor | [WHO DON612](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON612), 2026-07-06; [WHO DON614](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON614), 2026-08-01 |

The only web-derived inputs are the cited high-level risk context and
methodological calibration; outbreak and risk figures are repository-traceable.
No operational biological or clinical material was used.

## Current risk picture

The DRC time series remains sharply increasing at the anchor. The frozen spread
summary also records active, recently expanding transmission across six DRC
provinces: North Kivu, Haut-Uélé, Bas-Uélé, Tshopo, Ituri and newly Sud Ubangi.
Border-relevant recent signals include a new confirmed case in Ganga (Bas-Uélé)
on 2026-09-11 and the first Sud Ubangi case on 2026-09-10. The same extracts
continue to show North Kivu and Haut-Uélé activity, while the NPI summary
records continuing response measures but uneven implementation and new contact
listing in Sud Ubangi.

These observations raise source pressure and geographic reach; they do not
identify an exported case in any target. WHO's current high-level assessment
supports maintaining elevated regional land-border concern, especially where
trade, mining, displacement and porous-border movement could couple locations.

## Method and probability interpretation

For each country, I assigned a rare-event cumulative marginal curve using:

1. proximity to recently active or expanding DRC transmission;
2. documented shared-corridor evidence where available, including the realized
   eastern DRC–western Uganda importation precedent;
3. high-level regional cross-border trade/mining/mobility risk from WHO;
4. source-side surveillance/response gaps and evidence of geographic spread;
5. countervailing preparedness and border/surveillance measures.

The country-specific weights for mobility intensity, route length and target
country preparedness are **structural priors**: the repository has no
comparable target-country mobility denominators, point-of-entry coverage or
reporting-completeness parameters. Thus the numbers are transparent expert
judgements, not a fitted statistical model. `imported_case` means at least one
officially confirmed, detected BDBV case by the stated Sunday; `local_transmission`
requires at least one onward generation after importation, so it is constrained
below the importation probability. Both refer to observed events, therefore
combining transmission/importation with detection and reporting.

## Per-neighbour assessment and probabilities

| Neighbour | Imported case (+1,+2,+3,+4) | Local transmission (+1,+2,+3,+4) | Assessment |
| --- | --- | --- | --- |
| South Sudan | 0.06, 0.11, 0.16, 0.21 | 0.02, 0.04, 0.07, 0.10 | Highest. Recent Haut-Uélé/Ituri activity and the documented eastern DRC–western Uganda corridor make the northern/eastern movement network material; displacement/porosity scaling is a **structural prior**. |
| Rwanda | 0.05, 0.09, 0.13, 0.17 | 0.02, 0.04, 0.06, 0.08 | High. Continuing North Kivu activity is nearest among current DRC foci and Great Lakes connectivity is a **structural prior**. Preparedness lowers, but does not remove, observed-risk tail. |
| Burundi | 0.04, 0.07, 0.10, 0.14 | 0.01, 0.03, 0.05, 0.07 | High-moderate. Eastern DRC and regional Great Lakes movement justify a material tail; its country route intensity/readiness adjustment is a **structural prior**. |
| Central African Republic | 0.04, 0.07, 0.10, 0.13 | 0.01, 0.02, 0.04, 0.05 | High-moderate. Northern DRC expansion (Haut-Uélé, Bas-Uélé and Sud Ubangi) increases relevance. The specific border-connectivity and preparedness scale is a **structural prior**. |
| Tanzania | 0.03, 0.06, 0.09, 0.11 | 0.01, 0.02, 0.04, 0.05 | Moderate. It is exposed through the DRC/Uganda Great Lakes system, but no newly active focus is documented directly adjacent; the route and readiness scale is a **structural prior**. |
| Republic of the Congo | 0.03, 0.05, 0.07, 0.09 | 0.01, 0.02, 0.03, 0.04 | Moderate-low. The new Sud Ubangi signal broadens the western/northern geographic tail, but no direct export pathway is documented. The route adjustment is a **structural prior**. |
| Kenya | 0.02, 0.04, 0.06, 0.08 | 0.01, 0.02, 0.03, 0.04 | Low-moderate. Uganda's realized importations show the connected system, but Uganda is no longer reporting new cases; Kenya's indirect-network scaling is a **structural prior**. |
| Zambia | 0.02, 0.04, 0.05, 0.07 | 0.01, 0.01, 0.02, 0.03 | Low. It is a land neighbour in WHO's high regional category, but distant from named current foci and lacks a documented target-specific pathway; this is mostly a **structural prior**. |
| Angola | 0.01, 0.02, 0.04, 0.05 | 0.01, 0.01, 0.02, 0.02 | Lowest. It remains a land-neighbour tail under WHO's regional assessment, but is distant from the documented active eastern/northern foci; country scaling is a **structural prior**. |

## Aggregate, indicators and uncertainty

For each event/week, `ANY_NEIGHBOUR = 1 - product_i(1-p_i)` over the nine
two-decimal country marginals. This yields imported-case probabilities of
**0.26, 0.44, 0.57, 0.68** and local-transmission probabilities of **0.10,
0.19, 0.31, 0.39** for +1 to +4. It assumes approximate independence; shared
regional surges, corridors and reporting disruptions can positively correlate
risks, so it is not a calibrated joint model. The values satisfy the required
maximum-to-sum bounds.

Leading indicators are: new cases or newly affected DRC zones near international
borders; official reports of cross-border epidemiological links or an imported
case; changes in displacement, mining/trade or transport corridors; target
country alert and point-of-entry coverage; and changes in DRC contact follow-up
or response coverage. Principal uncertainties are unmeasured country-level
mobility, variable reporting completeness/delays, absence of comparable target
readiness metrics, Uganda's older numerical endpoint, and ongoing DRC data
reconciliation. Weak surveillance can reduce *observed* events while increasing
the uncertainty around underlying importation.

## Reproducibility and checks

[`tmp/generate_spillover_forecast.py`](../tmp/generate_spillover_forecast.py)
creates the dated CSV and verifies: required header, 80 rows, all values in
[0,1], non-decreasing cumulative curves, `local_transmission <= imported_case`,
and rounded aggregate bounds. The current-output file name follows the required
version-on-rerun convention.
