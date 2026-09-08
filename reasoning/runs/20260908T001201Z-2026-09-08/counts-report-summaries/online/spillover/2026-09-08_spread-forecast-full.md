# Four-week BDBV cross-border spillover forecast — 8 September 2026

## Scope and frame

This is a population-level forecast of an officially confirmed and observed
Bundibugyo virus disease (BDBV) importation or an observed sustained local
transmission event in a land neighbour of the affected source countries. It
does not forecast case counts and it does not forecast either source country.

- Forecast date: **2026-09-08 UTC**.
- Source countries: **DRC;Uganda**. Uganda is retained in the source set
  specified for this run even though its in-repository outbreak record is
  ended; its realized importations and shared border corridors remain
  relevant to regional connectivity.
- Anchor: **2026-09-05**. This is the latest reliable date in the DRC
  processed daily case/death series. The latest row is 6,604 cumulative
  confirmed cases, 3,175 confirmed deaths, 1,548 recoveries and 851 suspected
  cases in isolation. The Uganda processed case series ends on 2026-07-28 at
  20 cumulative confirmed cases, and the qualitative spread extract records
  Uganda's outbreak as ended on 2026-07-28.
- Horizon convention: the next four Sunday reporting week-endings on or after
  the forecast date are +1 **2026-09-13**, +2 **2026-09-20**, +3
  **2026-09-27**, and +4 **2026-10-04**. From the anchor these are 8, 15, 22
  and 29 days, respectively.

The derived neighbour set is the union of the DRC and Uganda land-border
neighbours, excluding the two affected sources:

**Republic of the Congo, Central African Republic, South Sudan, Rwanda,
Burundi, Tanzania, Zambia, Angola, Kenya.**

France and Germany are excluded because the repository describes their events
as travel or medical-evacuation importations without land-border adjacency.
DRC and Uganda never appear as `neighbour_country` rows. The aggregate row is
`ANY_NEIGHBOUR`, not a country.

## Evidence register

Current-outbreak figures in this forecast are taken from the frozen repository,
not from online updates.

| Source | Date/use | URL or repository trace |
| --- | --- | --- |
| DRC processed numerical series and metadata | Anchor through 2026-09-05; latest row and source-report metadata | [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv), [`data/processed/DRC_numerical_data_daily_metadata.json`](../data/processed/DRC_numerical_data_daily_metadata.json); source report [INSP N°114 page](https://insp.cd/sitrep-n114-mvebdb-06-09-2026/) and [PDF](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_114_05_09_2026.pdf), reporting day 2026-09-05, published 2026-09-06 |
| Uganda processed case series and metadata | Dashboard/case-series end 2026-07-28; outbreak-end status and historical total | [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv), [`data/processed/uganda/numerical_data_uganda_metadata.json`](../data/processed/uganda/numerical_data_uganda_metadata.json); official dashboard URL [Uganda Ebola updates](https://evd-daily.health.go.ug/), as-of date 2026-07-28 |
| Frozen qualitative spread extract | Latest affected-zone status, last-confirmed-case dates, border proximity and realized DRC-to-Uganda-linked spread pathways | [`data/spread-summaries/spread_summary.json`](../data/spread-summaries/spread_summary.json) and [`data/spread-summaries/screened_reports.json`](../data/spread-summaries/screened_reports.json), records through 2026-09-06 |
| Frozen context and surveillance extracts | Mobility, displacement, cross-border corridors, reporting completeness, point-of-entry/control coverage and preparedness actions | [`data/context-summaries/context_summary.json`](../data/context-summaries/context_summary.json), [`data/npi-summaries/npi_summary.json`](../data/npi-summaries/npi_summary.json), records through 2026-09-06 |
| WHO Weekly External Situation Report 16 | High-level regional context: sustained transmission, continued geographic expansion, and intensifying transmission in parts of North Kivu and Haut-Uélé; data as of 2026-08-30 | [WHO Regional Office for Africa report 16](https://afro.who.int/countries/uganda/publication/ebola-bundibugyo-virus-disease-outbreak-democratic-republic-congo-uganda-weekly-external-situation), published August 2026 |
| WHO Disease Outbreak News DON616 | High-level risk assessment: Uganda, Central African Republic and South Sudan of particular concern for importation because of proximity, mobility and connectivity; published 2026-08-28 | [WHO DON616](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON616), published 2026-08-28 |
| WHO temporary recommendations | Regional risk assessed as high as of 2026-08-14 for land-border States Parties, including all nine target neighbours; published 2026-08-24 | [WHO IHR Emergency Committee temporary recommendations](https://www.who.int/news/item/24-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo-temporary-recommendations), published 2026-08-24 |
| WHO/Africa CDC prioritisation framework | High-level preparedness grouping: South Sudan, Rwanda and Burundi as immediate neighbours with high cross-border risk; remaining target countries in the direct-border/high-traffic preparedness group | [WHO member-state information session, 2026-06-09](https://apps.who.int/gb/MSPI/pdf_files/2026/06/Item1_09-06.pdf) |

## Current risk picture from the repository

The DRC outbreak remains active through the anchor. The latest spread extract
records current confirmed activity in North Kivu, Ituri and Haut-Uélé, with
recent cases in border-relevant or connected areas including Aru (2026-08-28),
the North Kivu cluster around Beni/Butembo/Katwa/Oicha, and Haut-Uélé locations
including Isiro and Pawa. It also records Tshopo and Bas-Uélé activity linked
to the Nia-Nia axis and transport movement. The repository's DRC series rose
from 6,100 cumulative confirmed cases on 2026-08-30 to 6,604 on 2026-09-05,
which is treated as evidence of continuing source pressure, not as a forecast
of future counts.

The strongest direct cross-border signal is the DRC Ituri
Ariwara–Aru–Mahagi corridor, which the frozen spread extract describes as
linking the affected area to Uganda's West Nile region and onward to Eastern
Equatoria in South Sudan. The extract also records the confirmed first case in
Gombari as imported along the Nia-Nia axis and continued movement-related
geographic extension through Haut-Uélé and Tshopo. WHO's high-level assessment
likewise identifies Uganda, CAR and South Sudan as of particular concern, while
WHO's regional-risk recommendation remains high for the full land-border set.

Countervailing factors are real but incomplete. The repository records Uganda's
outbreak as ended on 2026-07-28, completed follow-up of identified contacts and
continued preparedness/screening. It also records readiness work in Kenya and
regional preparedness deployments, but late repository indicators show uneven
surveillance: on 2026-09-05 DRC contact follow-up was 83.5% in North Kivu,
70.1% in Haut-Uélé and 69.6% in Tshopo; point-of-entry/control reporting was
55.0% in Haut-Uélé, absent for Bas-Uélé, and only 18 of 30 planned Tshopo
points were active. These gaps increase uncertainty in the observation process
and support retaining a non-zero residual risk in all neighbours.

## Method and probability interpretation

The country probabilities are cumulative marginal probabilities assigned by
expert judgement across five dimensions: (1) proximity to recent active DRC
transmission, (2) documented or structurally plausible movement/connectivity,
(3) realized importation precedent, (4) countervailing border controls and
preparedness, and (5) observation/reporting uncertainty. They are **structural
prior judgements**, not estimates fitted to a historical statistical sample;
the repository does not provide comparable country-specific mobility
denominators or reporting-completeness parameters.

The curves are deliberately rare-event, non-zero and differentiated. They are
cumulative by the end of each Sunday week-ending. `local_transmission` is
lower than `imported_case` because it requires an onward generation after an
importation. Values in the CSV are rounded to two decimal places; the
aggregate is computed from the two-decimal country inputs.

## Per-neighbour assessment and assigned probabilities

| Neighbour | Imported case (+1,+2,+3,+4) | Local transmission (+1,+2,+3,+4) | Driver assessment and probability rationale |
| --- | --- | --- | --- |
| South Sudan | 0.05, 0.09, 0.13, 0.18 | 0.02, 0.04, 0.06, 0.08 | Highest risk. It shares the direct northern corridor with DRC and is explicitly connected to the Ariwara–Aru–Mahagi route toward Eastern Equatoria. WHO identifies it as a particular importation concern; displacement, insecurity and health-system constraints are counterweights only partly offset by preparedness activity. The numerical level is a structural prior calibrated upward for direct connectivity and current DRC activity. |
| Rwanda | 0.04, 0.08, 0.12, 0.15 | 0.01, 0.03, 0.05, 0.06 | Recent active transmission in North Kivu and dense Great Lakes mobility make Rwanda a high-connectivity target. WHO places Rwanda among immediate neighbours with high cross-border risk and records readiness improvements; those controls lower the probability of observed spillover relative to an uncontrolled corridor. The residual country-level increments are structural priors. |
| Burundi | 0.03, 0.06, 0.09, 0.12 | 0.01, 0.02, 0.04, 0.05 | Burundi remains in WHO's immediate-neighbour/high-cross-border-risk group and is connected to eastern DRC movement networks. South Kivu's earlier episode had ended in the repository, so this is below Rwanda, but ongoing DRC transmission and regional mobility keep the tail material. The geographic/connectivity adjustment is a structural prior. |
| Central African Republic | 0.03, 0.05, 0.08, 0.11 | 0.01, 0.02, 0.04, 0.05 | CAR borders the northern DRC area where Haut-Uélé/Bas-Uélé activity and incomplete surveillance are recorded. WHO specifically flags CAR as a particular importation concern and cites humanitarian, displacement, insecurity and health-system constraints. It is below South Sudan because the direct corridor signal is weaker; the country-specific scaling is a structural prior. |
| Tanzania | 0.03, 0.05, 0.08, 0.10 | 0.01, 0.02, 0.03, 0.04 | Great Lakes connectivity and DRC/Uganda regional movement support a moderate risk. The repository and WHO framework place Tanzania in the high-priority border/high-traffic preparedness group, while no current source focus is described as immediately adjacent to Tanzania. The balance of connectivity, distance and readiness is a structural prior. |
| Republic of the Congo | 0.02, 0.03, 0.05, 0.07 | 0.01, 0.02, 0.03, 0.04 | DRC's Tshopo/Kisangani transport and river networks create a longer-distance pathway toward the western border, and the repository records continuing cross-provincial movement. No direct current border-proximate source focus is documented for this target, so distance and readiness keep the level low. The route adjustment is a structural prior. |
| Zambia | 0.02, 0.03, 0.05, 0.06 | 0.01, 0.01, 0.02, 0.03 | Zambia is included in the WHO land-border preparedness group, but it is distant from the current eastern/northern DRC foci and has no realized importation precedent in the frozen evidence. Broad regional mobility supports a small non-zero tail; nearly all target-specific scaling is a structural prior. |
| Kenya | 0.02, 0.03, 0.05, 0.06 | 0.01, 0.02, 0.03, 0.04 | Kenya is connected through Uganda, where DRC-linked importations were realized, and WHO records active preparedness support for a potential importation. Uganda's outbreak is ended and border surveillance/readiness are counterweights; no Kenyan event is recorded. The remaining route and observation adjustments are structural priors. |
| Angola | 0.02, 0.03, 0.04, 0.05 | 0.01, 0.01, 0.02, 0.02 | Angola is a land neighbour and remains in the WHO land-border preparedness set, but it is far from the named active eastern/northern foci and no Angola-directed pathway is documented. This is a low regional-tail probability dominated by structural geography and distance priors. |

The ordering is not a claim that a particular country will experience an event;
it is a transparent ranking of relative four-week risk under the stated
evidence and priors.

## ANY_NEIGHBOUR calculation

For each event and horizon, the CSV uses the requested approximate-independence
calculation over the nine country marginals:

`P(ANY_NEIGHBOUR) = 1 - product_i (1 - p_i)`.

The resulting aggregate curves are:

- `imported_case`: **0.23, 0.37, 0.51, 0.62** for +1 through +4.
- `local_transmission`: **0.10, 0.18, 0.28, 0.34** for +1 through +4.

These rounded aggregates satisfy `max_i(p_i) <= ANY_NEIGHBOUR <= sum_i p_i`
at each horizon. The independence assumption is only approximate: a regional
surge, shared movement corridors or a shared reporting disruption could
correlate the country risks, so the aggregate should not be interpreted as a
fully calibrated joint probability.

## Leading indicators and key uncertainties

Leading indicators to watch are newly confirmed DRC activity or newly affected
zones along the Aru–Ariwara–Mahagi, Beni–North Kivu, Haut-Uélé/Bas-Uélé and
Nia-Nia/Tshopo axes; explicit epidemiological links across an international
border; changes in displacement, mining or transport movement; official
imported-case notifications in any target; and changes in point-of-entry
coverage, alert investigation, contact follow-up or preparedness reporting in
South Sudan, Rwanda, Burundi, CAR, Tanzania, Kenya, Zambia, Angola and the
Republic of the Congo.

Key uncertainties are the absence of comparable country-level mobility
volumes, incomplete quantification of reporting completeness and reporting
delays, Uganda's older processed numerical endpoint, DRC reporting
reconciliation, and missing or intermittent surveillance from some affected
provinces. In particular, an observed confirmed case combines an underlying
importation process with detection and reporting; lower surveillance can lower
observed counts while increasing uncertainty. Country-specific distance,
connectivity and preparedness adjustments without a direct repository measure
are explicitly labelled structural priors above.

## Reproducibility and checks

The model/data-generation script is
[`tmp/generate_spillover_forecast.py`](../tmp/generate_spillover_forecast.py).
It reads the DRC and Uganda processed series to verify the anchor, writes the
first available dated output to
`forecasts/spread/2026-09-08_full.csv` and appends `_v2`, `_v3`, etc. on a
rerun. It asserts 80 rows, the required header, probabilities in [0,1],
non-decreasing cumulative curves, `local_transmission <= imported_case`, and
the aggregate bounds after publication rounding.
