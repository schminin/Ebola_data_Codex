# Four-week BDBV cross-border spillover forecast — 22 September 2026

## Scope and frame

This is a population-level forecast of the probability that a land neighbour
will observe an officially confirmed Bundibugyo virus disease (BDBV)
importation or sustained local transmission. It forecasts neither case counts
nor either affected source country.

- Forecast date: **2026-09-22 UTC**.
- Source countries: **DRC;Uganda**. Uganda remains in the source-country frame
  even though its processed case series ends earlier; its realized importation
  history and shared-border corridors remain relevant context.
- Anchor date: **2026-09-19**, the latest reliable affected-country numerical
  observation. The DRC processed series reports 7,672 cumulative confirmed
  cases, 3,699 confirmed deaths, 1,879 recoveries and 886 suspected cases in
  isolation on that date. The preceding 2026-09-12 row reports 7,200, 3,475,
  1,712 and 923 respectively. Uganda's processed case series ends at 20
  cumulative confirmed cases on 2026-07-28.
- Week-endings: the repository's situation-report history reaches a report
  published on 2026-09-20 for reporting date 2026-09-19 and shows the Sunday
  weekly cadence in the WHO series. The next four Sundays on or after the
  forecast date are +1 **2026-09-27**, +2 **2026-10-04**, +3 **2026-10-11** and
  +4 **2026-10-18**, which are 8, 15, 22 and 29 days from the anchor.

The derived land-neighbour union, excluding the affected source countries, is:
**Republic of the Congo, Central African Republic, South Sudan, Rwanda,
Burundi, Tanzania, Zambia, Angola and Kenya.** DRC and Uganda are excluded as
forecast targets because they are source countries. France and Germany are
excluded because isolated travel or medical-transfer events do not create land
border adjacency. No country with only an isolated imported event is added to
the neighbour set.

## Evidence register

Outbreak observations and all numerical figures are from the frozen repository;
no current-outbreak figures were obtained from the web.

| Source | Date and use | Trace |
| --- | --- | --- |
| DRC numerical series and metadata | Anchor 2026-09-19; numerical observations and report provenance | [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv), [`data/processed/DRC_numerical_data_daily_metadata.json`](../data/processed/DRC_numerical_data_daily_metadata.json); [INSP SitRep 128](https://insp.cd/sitrep-n128-mvebdb-19-09-2026/), reporting date 2026-09-19 and published 2026-09-20 |
| Uganda numerical series and metadata | Historical source-country endpoint and realized importation context | [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv), [`data/processed/uganda/numerical_data_uganda_numerical_values.csv`](../data/processed/uganda/numerical_data_uganda_numerical_values.csv), [`data/processed/uganda/numerical_data_uganda_metadata.json`](../data/processed/uganda/numerical_data_uganda_metadata.json) |
| Frozen spread summaries | Active provinces/zones, recent case dates, geographic extension, and the Dungu–South Sudan border signal through 2026-09-20 | [`data/spread-summaries/spread_summary.json`](../data/spread-summaries/spread_summary.json) |
| Frozen context summaries | Surveillance quality, response access, cross-border context, and report history through 2026-09-20 | [`data/context-summaries/context_summary.json`](../data/context-summaries/context_summary.json) |
| Frozen NPI summaries | Point-of-entry/control, surveillance, IPC and preparedness signals through 2026-09-19 | [`data/npi-summaries/npi_summary.json`](../data/npi-summaries/npi_summary.json) |
| WHO External Situation Report 17 | High-level regional trend and Sunday reporting context; data as of 2026-09-06 | [WHO AFRO report 17](https://afro.who.int/countries/democratic-republic-of-congo/publication/ebola-bundibugyo-virus-disease-outbreak-0), September 2026 |
| WHO Disease Outbreak News DON617 | High-level assessment of sustained DRC transmission, geographic expansion and regional risk | [WHO DON617](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON617), 2026-09-10 |
| WHO Disease Outbreak News DON612 and DON614 | High-level regional border-risk context, cross-border trade/mobility and variable preparedness | [WHO DON612](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON612), 2026-07-06; [WHO DON614](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON614), 2026-08-01 |

Only population-health surveillance and preparedness context was used. No
operational biological or clinical material was used.

## Current risk picture

The DRC numerical series remains strongly active at the anchor: the confirmed
case total increased by 472 between 12 and 19 September 2026. The frozen spread
summary records active transmission in North Kivu, Ituri, Haut-Uélé, Tshopo,
Bas-Uélé and Sud-Ubangi. Most important for spillover differentiation, INSP
SitRep 127 reported a first confirmed case in Dungu health zone, Haut-Uélé,
on 18 September; the repository summary explicitly notes that Dungu borders
South Sudan and calls for stronger cross-border surveillance. The same evidence
records recent confirmed cases in Ganga, Bas-Uélé (11 September), active
Haut-Uélé and North Kivu through 19 September, and the Sud-Ubangi episode
remaining active after its 10 September first case.

The summaries also show incomplete or uneven surveillance and response capacity
in some DRC areas, alongside active point-of-control, community-surveillance,
and IPC measures. WHO's high-level regional assessment supports an elevated
land-border risk, while the repository does not provide comparable passenger,
trade, displacement, point-of-entry or reporting-completeness denominators for
each target country.

## Method and probability interpretation

For each country I assigned a cumulative rare-event curve by weighing:

1. proximity to the newest active or expanding DRC foci, especially Dungu,
   Haut-Uélé, Bas-Uélé and Sud-Ubangi;
2. documented shared-border or regional movement context, including the
   realized eastern DRC–western Uganda importation precedent;
3. high-level cross-border trade, mining, displacement and mobility context;
4. source-side surveillance, access and response gaps; and
5. countervailing target-country preparedness and border/surveillance controls.

Country-specific mobility intensity, route intensity, preparedness and
reporting-completeness adjustments are **structural priors**. They are not
country-specific fitted estimates because the repository lacks comparable
denominators. The probabilities therefore represent observed/detected events,
not latent infections.

`imported_case` is the probability of at least one officially confirmed BDBV
case detected in the target country by the stated Sunday. `local_transmission`
is the probability that sustained local transmission, defined here as at least
one onward generation beyond an imported case, is established by that date.
The latter is constrained below the former at every horizon.

## Per-neighbour assessment and assigned probabilities

The four values in each probability column are cumulative probabilities for
weeks +1 through +4. Values are rounded to two decimals in the CSV.

| Neighbour | Imported case (+1,+2,+3,+4) | Local transmission (+1,+2,+3,+4) | Driver assessment |
| --- | --- | --- | --- |
| South Sudan | 0.10, 0.18, 0.25, 0.32 | 0.03, 0.06, 0.10, 0.15 | Highest. Dungu is an active Haut-Uélé zone with a first confirmed case immediately before the anchor and an explicit South Sudan border signal. Continuing Haut-Uélé activity and the wider northern/eastern movement network add pressure; the mobility and detection scaling is a **structural prior**. |
| Rwanda | 0.05, 0.09, 0.14, 0.18 | 0.02, 0.04, 0.07, 0.09 | High. North Kivu remains active through the anchor and the Great Lakes corridor is a documented regional-risk context. Preparedness and border surveillance are countervailing factors; the country-specific scaling is a **structural prior**. |
| Central African Republic | 0.05, 0.09, 0.14, 0.18 | 0.02, 0.04, 0.07, 0.09 | High. Active Bas-Uélé and Sud-Ubangi broaden the northern DRC spillover tail toward CAR. The exact route intensity and preparedness adjustment is a **structural prior**, not a measured mobility estimate. |
| Burundi | 0.04, 0.08, 0.12, 0.15 | 0.01, 0.03, 0.05, 0.07 | High-moderate. Burundi is connected to the eastern DRC Great Lakes system, with North Kivu still active. Country-level movement and readiness scaling is a **structural prior**. |
| Tanzania | 0.03, 0.06, 0.09, 0.12 | 0.01, 0.02, 0.04, 0.05 | Moderate. Tanzania is connected to the DRC/Uganda Great Lakes system, but the repository does not document a newly active focus directly adjacent to this border. Route and preparedness adjustment is a **structural prior**. |
| Republic of the Congo | 0.04, 0.07, 0.10, 0.13 | 0.01, 0.02, 0.04, 0.05 | Moderate-low. Sud-Ubangi and the broader northern DRC expansion create a western/northern tail, but no target-specific export is documented. The river/trade connectivity adjustment is a **structural prior**. |
| Kenya | 0.02, 0.04, 0.06, 0.08 | 0.01, 0.02, 0.03, 0.04 | Low-moderate. Kenya is connected indirectly through Uganda and the Great Lakes network; Uganda's source-country endpoint is older and no new Kenyan event is recorded. The indirect-network scaling is a **structural prior**. |
| Zambia | 0.02, 0.04, 0.06, 0.08 | 0.01, 0.01, 0.02, 0.03 | Low. Zambia is a land neighbour within the regional-risk frame but is distant from the newest documented northern and eastern foci, with no target-specific pathway in the repository. This is mostly a **structural prior**. |
| Angola | 0.01, 0.02, 0.04, 0.05 | 0.01, 0.01, 0.02, 0.02 | Lowest. Angola remains a structural land-border tail, but is distant from the active northern/eastern foci and has no documented target-specific pathway in the frozen evidence. Country scaling is a **structural prior**. |

## ANY_NEIGHBOUR aggregate

For each event and week I used the requested approximate-independence formula:

`P(ANY_NEIGHBOUR) = 1 - product_i(1 - p_i)`

using the displayed two-decimal country probabilities. The resulting aggregate
curves are:

- imported case: **0.31, 0.51, 0.66, 0.76** for +1 through +4;
- local transmission: **0.12, 0.22, 0.37, 0.46** for +1 through +4.

The calculation assumes approximate independence only for aggregation. A
regional surge, shared corridors or simultaneous reporting disruption could
positively correlate countries, so these are not calibrated joint probabilities.
The output satisfies the requested `max_i p_i <= ANY_NEIGHBOUR <= sum_i p_i`
bounds at every event/horizon.

## Leading indicators and uncertainties

Leading indicators to watch are new confirmed cases or newly affected zones near
international borders; official reports of an imported case or cross-border
epidemiological link; changes in displacement, mining/trade or transport
corridors; target-country alert and point-of-entry surveillance completeness;
and changes in source-side contact follow-up, reporting timeliness or access.

Key uncertainties are the absence of comparable country-level mobility and
preparedness denominators, variable reporting completeness and delays, possible
positive correlation across neighbouring countries, the older Uganda numerical
endpoint, and ongoing reconciliation of DRC surveillance data. Weak surveillance
can lower the probability of an *observed* event while increasing uncertainty
about the underlying importation risk.

## Reproducibility and checks

[`reasoning/code/generate_2026-09-22_spillover.py`](code/generate_2026-09-22_spillover.py)
created the dated CSV and checked the required header, 80 rows, probability
bounds, cumulative monotonicity, local-transmission ordering, aggregate bounds,
and the exact rounded aggregate calculation.
