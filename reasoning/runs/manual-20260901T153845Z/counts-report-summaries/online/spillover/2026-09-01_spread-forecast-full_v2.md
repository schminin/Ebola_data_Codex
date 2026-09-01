# Four-week BDBV cross-border spillover forecast — 1 September 2026

## Scope and frame

This is a population-level forecast of an officially confirmed and observed
Bundibugyo virus disease (BDBV) importation or an observed sustained local
transmission event in a land neighbour of the affected source countries. It
does not forecast case counts and it does not forecast either source country.

- Forecast date: **2026-09-01 UTC**.
- Source countries: **DRC;Uganda**. Uganda remains in the source set specified
  for this run even though its in-repository outbreak record is closed; its
  realized DRC-linked importations are relevant to regional connectivity and
  detection.
- Anchor: **2026-08-30**. The DRC processed case/death series ends on that
  date, and the qualitative spread summary records the DRC outbreak as active
  with a most recent confirmed case date of 2026-08-30. The latest numerical
  row is 6,100 cumulative confirmed cases, 2,950 confirmed deaths, 1,383
  recoveries and 814 suspected cases in isolation. The Uganda processed
  series ends on 2026-07-28 at 20 cumulative confirmed cases, with no new
  confirmations in its final tail; the qualitative summary records Uganda's
  outbreak as declared over on 2026-07-28.
- Horizon convention: the next four Sunday reporting week-endings on or after
  the forecast date are +1 **2026-09-06**, +2 **2026-09-13**, +3
  **2026-09-20**, and +4 **2026-09-27**. Because the anchor is Sunday 30
  August, `days_from_anchor` is 7, 14, 21 and 28.

The derived neighbour set is the union of DRC and Uganda land-border
neighbours, excluding the two affected sources:

**Republic of the Congo, Central African Republic, South Sudan, Rwanda,
Burundi, Tanzania, Zambia, Angola, Kenya.**

France and Germany are excluded because the repository describes those events
as travel/medical-evacuation importations without land-border adjacency.
DRC and Uganda never appear as `neighbour_country` rows.

## Evidence register

Current-outbreak figures below are taken from the frozen repository, not from
online updates.

| Source | Date/use | URL or repository trace |
| --- | --- | --- |
| DRC processed numerical series and metadata | Case/death anchor through 2026-08-30; metadata identifies INSP SitRep 108 for the 2026-08-30 reporting day | [processed case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv), [processed death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), and local `data/processed/DRC_numerical_data_daily_metadata.json` |
| INSP DRC situation report N°108 | Reporting day 2026-08-30; published/represented in the frozen summaries on 2026-08-31 | [INSP report page](https://insp.cd/sitrep-n108-mvebdb-30-08-2026/), [PDF](https://insp.cd/wp-content/uploads/2026/08/SitRep_MVEBDB_108_30_08_2026.pdf) |
| Uganda processed case series and metadata | Dashboard/case-series end 2026-07-28; 20 cumulative confirmed cases and no new confirmations in the final tail | `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_metadata.json` |
| Frozen qualitative spread extract | INSP/Africa CDC/WHO-derived records, with relevant report histories through 2026-08-31; used for affected-zone recency, border proximity, importation precedent and regional risk | `data/spread-summaries/spread_summary.json` and `data/spread-summaries/screened_reports.json` |
| Frozen context and response extracts | Relevant records through 2026-08-31; used for mobility, displacement, surveillance gaps, point-of-entry controls and readiness | `data/context-summaries/context_summary.json` and `data/npi-summaries/npi_summary.json` |

The qualitative JSON extracts retain source organization, report date and
filename but do not retain a separate URL for every underlying WHO/Africa CDC
or INSP document. The report URL above is the exact latest INSP URL retained in
the numerical metadata; all qualitative claims are traceable to the named
frozen files and their `report_history` fields.

Key evidence used from those extracts:

- WHO's regional risk assessment is high for countries sharing land borders
  with the affected countries; DRC is assessed very high nationally. The
  readiness framework places South Sudan, Rwanda and Burundi in the higher
  priority group, with Kenya and Tanzania also high-priority, and places the
  Central African Republic, Republic of the Congo, Angola and Zambia in the
  next priority group.
- The spread extract identifies the Ituri epicentre as sharing borders with
  Uganda and South Sudan, names Aru/Ariwara/Mahagi as border-area zones needing
  sustained cross-border readiness, and records confirmed activity in Aru on
  2026-08-28. It also records ongoing late-August activity in Haut-Uélé and
  North Kivu, while Uganda's earlier cases included DRC-linked importations and
  secondary local transmission.
- The context extract describes mining-linked and commercial/transport
  mobility in Ituri, displacement and weak/incomplete surveillance in parts of
  Haut-Uélé, and the risk of movement along regional corridors. It also records
  that the DRC-Uganda cross-border response plan and border surveillance were
  active, while Uganda maintained preparedness and screening after its outbreak
  ended.
- The NPI extract records ongoing point-of-entry/control, surveillance,
  decontamination, training and cross-border coordination activities. These are
  counterweights to the transmission signal, but incomplete alert handling,
  insecurity and community resistance mean that detection and control are not
  treated as complete.

## Method and probability interpretation

The country probabilities are cumulative marginal probabilities assigned by
expert judgement across five dimensions: (1) proximity to recent active DRC
transmission, (2) documented or structurally plausible movement/connectivity,
(3) realized importation precedent, (4) countervailing border controls and
preparedness, and (5) observation/reporting uncertainty. They are **structural
prior judgements**, not estimates fitted to a historical statistical sample;
no country-specific mobility denominators or reporting-completeness estimates
are available in the frozen inputs.

The values are deliberately rare-event probabilities, non-zero and
differentiated. `local_transmission` is lower than `imported_case` because it
requires an onward generation after an importation. Values in the CSV are
cumulative by the end of each Sunday week-ending, not independent weekly
risks. The exact curves used are shown below as probability units (for
example, `0.04` means 4%).

## Per-neighbour assessment

| Neighbour | Imported case (+1,+2,+3,+4) | Local transmission (+1,+2,+3,+4) | Driver assessment and probability rationale |
| --- | --- | --- | --- |
| Republic of the Congo | 0.01, 0.02, 0.04, 0.06 | 0.01, 0.01, 0.02, 0.03 | Tshopo/Kisangani transport and river-mobility concerns support a non-zero regional tail. There is no recent direct border-proximate event in the frozen evidence, and the target is in the lower readiness-priority group, so the level stays low. The distance and readiness adjustments are structural priors. |
| Central African Republic | 0.02, 0.04, 0.06, 0.08 | 0.01, 0.02, 0.03, 0.04 | Active northern DRC expansion, including Bas-Uélé, makes this more connected than the far-tail targets; the readiness framework places CAR in a moderate/high-priority preparedness group. No CAR-bound recent seeding corridor is documented, so the border-connectivity increment is a structural prior. |
| South Sudan | 0.04, 0.07, 0.10, 0.14 | 0.01, 0.02, 0.04, 0.06 | Highest risk: Ituri shares a border with South Sudan, the source material explicitly links the Aru/Ariwara/Mahagi area to regional spread, and the context/risk extracts describe South Sudan as high risk with sustained transmission along major mobility corridors. Preparedness and surveillance deployments are counterweights; the residual connectivity and observation adjustments are structural priors. |
| Rwanda | 0.03, 0.06, 0.09, 0.12 | 0.01, 0.02, 0.04, 0.05 | High short-distance Great Lakes connectivity and active late-August North Kivu transmission raise the risk. Rwanda is in the higher-priority preparedness group and repeat readiness assessment is a counterweight. No Rwanda-specific late-August importation is recorded, so the border-seeding and detection increments are structural priors. |
| Burundi | 0.02, 0.04, 0.07, 0.10 | 0.01, 0.02, 0.03, 0.04 | Burundi is in the higher-priority regional group and is connected to eastern DRC movement networks, but the directly adjacent South Kivu episode is recorded as ended and no recent Burundi-directed pathway is identified. The connectivity/readiness balance is therefore below Rwanda but above the distant tail; the geography adjustment is a structural prior. |
| Tanzania | 0.02, 0.04, 0.06, 0.08 | 0.01, 0.02, 0.03, 0.04 | Great Lakes and eastern-DRC connectivity and high-priority preparedness status support a moderate tail. Current active foci are not described as immediately adjacent to Tanzania, and controls/readiness reduce observed-event probability. The residual cross-border movement increment is a structural prior. |
| Zambia | 0.01, 0.02, 0.03, 0.05 | 0.01, 0.01, 0.02, 0.03 | Zambia is in the wider regional preparedness frame but is distant from the named active northern/eastern foci. Broad regional movement warrants a small non-zero probability; nearly all of the distance/connectivity adjustment is a structural prior. |
| Angola | 0.01, 0.02, 0.03, 0.04 | 0.01, 0.01, 0.02, 0.02 | Angola is a land neighbour but far from the named active foci and is not associated with a recent cross-border pathway in the frozen summaries. A low non-zero regional tail remains for broad DRC connectivity; this is chiefly a structural prior. |
| Kenya | 0.01, 0.02, 0.03, 0.04 | 0.01, 0.01, 0.02, 0.03 | Kenya borders Uganda, where DRC-linked importations were realized, and is repeatedly included in regional preparedness activity. Uganda's episode is ended and no Kenyan event is reported, while screening/readiness are counterweights. The remaining route and detection adjustments are structural priors. |

## ANY_NEIGHBOUR calculation

For each event and horizon, the CSV uses the requested approximate-independence
calculation over the nine country marginals:

`P(ANY_NEIGHBOUR) = 1 - product_i (1 - p_i)`.

The aggregate was calculated from the published two-decimal country values and
then rounded to two decimals. The resulting aggregate curves are:

- `imported_case`: **0.16, 0.29, 0.41, 0.53** for +1 through +4.
- `local_transmission`: **0.09, 0.13, 0.22, 0.29** for +1 through +4.

These aggregates satisfy `max_i(p_i) <= ANY_NEIGHBOUR <= sum_i(p_i)` at every
horizon. The independence calculation is only an approximation: a regional
surge, shared corridors, or shared reporting disruption would correlate the
country risks and could make the aggregate miscalibrated.

## Leading indicators and uncertainties

Leading indicators to watch are newly confirmed DRC activity or newly affected
zones in Aru, Ariwara, Mahagi, Haut-Uélé/Bas-Uélé and North Kivu; explicit
epidemiological links across a border; changes in movement, displacement or
transport along the documented corridors; official imported-case notifications
in any target; and changes in point-of-entry coverage, alert investigation,
contact follow-up or preparedness reporting in South Sudan, Rwanda, Burundi,
CAR, Kenya and Tanzania.

The main uncertainties are the absence of comparable country-level mobility
volumes, incomplete quantification of reporting completeness and delays, the
stale end date of Uganda's processed numerical series, and known reporting
quality/security gaps in some DRC provinces. The current DRC case/death series
is used through 2026-08-30 because that is its latest processed row and is
corroborated by the latest qualitative active-outbreak record; non-case
indicator fields in the metadata include fallback gaps. Finally, most
country-specific geographic and readiness adjustments for countries without a
named recent corridor are explicitly structural priors, not observations.

## Reproducibility and checks

The model/data-generation script is
[`tmp/generate_spillover_forecast.py`](../tmp/generate_spillover_forecast.py).
It writes the first available dated output to
`forecasts/spread/2026-09-01_full.csv` and appends `_v2`, `_v3`, etc. on a
rerun. It asserts 80 rows, the required header, probabilities in [0,1],
non-decreasing cumulative curves, `local_transmission <= imported_case`, and
the aggregate bounds after publication rounding.
