# BDBV neighbouring-country spillover forecast — 2026-08-03

## Scope and date frame

This is a forecast of *observed* cross-border spillover to land neighbours only,
not a forecast for either source country.  Per the run contract, source countries
are `DRC;Uganda`, even though the frozen source evidence says Uganda declared its
imported outbreak over on 28 July.  This keeps the requested affected-country
definition while heavily down-weighting Uganda-origin exposure.

The newest reliable affected-country numerical datum is DRC **2026-08-01**:
3,748 cumulative confirmed cases, 1,657 confirmed deaths and 690 suspected cases
in isolation (`data/processed/DRC_numerical_data_daily.csv`; source SitRep 79).
Uganda's dashboard is current through **2026-07-28** and records 20 confirmed
cases, 15 imported, five local, zero active contacts and zero admissions
(`data/processed/uganda/numerical_data_uganda_{cases,numerical_values}.csv`).
I therefore use **2026-08-01** as the common anchor.  The weekly report cadence
in the latest context sources is Sunday (the WHO report of 2026-07-26 and the
INSP report screened on Sunday 2026-08-02, reporting through 1 August); the
forecast week ends are Sunday 9, 16, 23 and 30 August, 8, 15, 22 and 29 days
from the anchor.

There was no matching prior reasoning file or prior forecast mounted in this
workspace.

## Sources and provenance

All outbreak numbers and the country/corridor judgments below were drawn from
the frozen repository, not refreshed from the web.

* DRC numerical series and metadata: `data/processed/DRC_numerical_data_daily.csv`
  and `data/processed/DRC_numerical_data_daily_metadata.json`, source date
  **2026-08-01**, [INSP SitRep 79 PDF](https://insp.cd/wp-content/uploads/2026/08/SitRep_MVE_RDC_N_079_01-08-2026.pdf)
  and [processed INSP series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv).
* Uganda numerical series and metadata: `data/processed/uganda/numerical_data_uganda_cases.csv`,
  `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and
  `numerical_data_uganda_metadata.json`, dashboard as-of date **2026-07-28**.
  The frozen spread summary records the Africa CDC report date **2026-07-28**
  declaring the outbreak over; the corresponding government announcement is
  [Uganda Media Centre, 28 July 2026](https://mediacentre.go.ug/press-room/uganda-declares-the-end-of-the-2026-ebola-disease-outbreak-s9m4).
* Qualitative evidence: `data/context-summaries/context_summary.json`,
  `data/spread-summaries/spread_summary.json`,
  `data/npi-summaries/npi_summary.json`, and
  `data/pharma-summaries/pharma_summary.json`.  The key repository report dates
  are **2026-07-26** (WHO regional risk/corridor assessment), **2026-07-28**
  (INSP corridor assessment), and **2026-08-02** (INSP reporting through
  31 July).  These files retain source and report-date provenance but not all
  original report URLs.
* Method only (no contemporary outbreak figures imported): [ECDC, *Estimation
  of the importation risk of Bundibugyo virus into the EU/EEA*, 12 June
  2026](https://www.ecdc.europa.eu/sites/default/files/documents/ebola-estimation-importation-risk-bundibugyo-virus_2.pdf).
  It models probability of at least one importation as one minus the probability
  that no exposed/infectious traveller travels, and compounds across days.  Its
  travel volumes and EU estimates were **not** transferred to these land borders.

## Neighbour set

Static land-border geography gives the union of DRC and Uganda neighbours, less
the two source countries: **Republic of the Congo, Central African Republic,
South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola and Kenya**.  France and
Germany are excluded: the repository records medically managed imported cases,
but neither has land-border adjacency.  DRC and Uganda never appear as forecast
targets.

## Evidence synthesis and structural-prior allocation

The DRC source pressure is high: 74 new confirmed cases through 31 July across
Ituri, North Kivu and Haut-Uélé; active health zones include Bunia, Nizi,
Rwampara, Beni, Butembo, Katwa, Isiro and Pawa.  The summaries identify low
contact-follow-up coverage (80.1% nationally on 1 August), ongoing resistance,
insecurity, displacement, uncontrolled crossings and movement of ill people and
bodies as reasons reported counts can understate export opportunity.  Conversely,
Uganda has had no confirmed case since 21 June, completed contact follow-up and
declared the outbreak over, so it contributes only a residual/reintroduction
pathway rather than active source pressure.

The following are the country allocations behind the +4-week cumulative priors
(`imported_case`; `local_transmission`).  Wherever the data do not document a
country-specific corridor, the allocation is explicitly a **structural prior**
from border adjacency and relative distance from the active eastern/northeastern
DRC focus; it is not an estimate of measured traffic.

| Neighbour | +4 imported; local | Driver assessment |
|---|---:|---|
| South Sudan | 0.16; 0.07 | Highest: WHO explicitly assessed high importation risk on 26 July; active Ariwara is near South Sudan/Uganda and the documented Ituri–Haut-Uélé–South Sudan trade, displacement and porous-border corridors are direct. Improved readiness is a counterweight. |
| Rwanda | 0.12; 0.04 | High structural proximity to active North Kivu, whose connected centres and border-adjacent mobility remain active. Rwanda's documented travel restrictions are a counterweight. The precise current border flow is unavailable, so its rank after South Sudan is a structural allocation. |
| Central African Republic | 0.08; 0.03 | Moderate: expanding, active Haut-Uélé creates the closest new source-side geography. Relative connectivity across this northern border is a structural prior; no CAR-specific flow or preparedness measure is in the frozen evidence. |
| Tanzania | 0.05; 0.03 | Lower-moderate: South Kivu's prior episode is beyond 42 days without a case, and Uganda is inactive, but Tanzania remains adjacent to both source geography and high regional movement. Its repeat readiness assessment improved, a counterweight. |
| Republic of the Congo | 0.04; 0.02 | Low: it shares the DRC border, but active transmission is far to the east/northeast; lower allocation is a structural distance/corridor prior. |
| Burundi | 0.04; 0.015 | Low: adjacent DRC geography includes South Kivu, where the only episode was beyond 42 days without a new case; residual risk is a structural cross-border prior. |
| Zambia | 0.03; 0.012 | Very low: shared DRC border but distant from the active focus; no source-specific corridor evidence, so this is a structural prior. |
| Angola | 0.025; 0.010 | Very low: shared DRC border, geographically remote from active eastern/northeastern transmission. Angola's readiness reassessment improved; remaining probability is structural. |
| Kenya | 0.025; 0.010 | Very low: it borders Uganda only and Uganda's outbreak is over. A residual regional/trucking-reintroduction path is a structural prior, not a documented active corridor. |

The local-transmission priors are deliberately below importation priors.  They
represent the joint event of an importation and at least one onward generation
being established and observed within the horizon.  Inadequate detection/capacity
could delay *observation*; it should not be read as a protective factor.

## Calculation

`tmp/build_spillover_forecast.py` contains the reproducible calculation.  For
each event and country I elicited the displayed +4 cumulative probability after
the above evidence/structural-prior allocation.  With no current ground-flow
denominator, using the ECDC per-traveller estimate would be invalid.  Instead,
the script converts each +4 prior to a constant weekly discrete hazard:

`P(event by week k) = 1 - (1 - P4)^(k/4)`.

This produces cumulative, non-decreasing probabilities while retaining relative
country differentiation. `ANY_NEIGHBOUR` is then calculated before rounding as
`1 - product_i(1 - p_i)`.  It assumes approximately independent country events;
that is an approximation only, because a DRC regional surge, reporting change or
mobility shock would correlate them.  The aggregate is 0.45 for importation and
0.21 for local transmission at +4 weeks.

## Leading indicators and uncertainty

Watch: (1) new confirmed cases/days-since-last-case in Ariwara, Aru, Mahagi,
Haut-Uélé and North Kivu border-adjacent zones; (2) border alerts, testing,
traveller screening and cross-border contact links in South Sudan, Rwanda and
CAR; (3) DRC contact-follow-up completeness, treatment occupancy, security and
community resistance; and (4) whether Uganda detects a reintroduction after its
declaration.  Key uncertainty is large: the inputs provide no contemporaneous
country-pair ground-mobility volumes, line-list travel destinations or validated
target-country detection probabilities.  Provisional DRC geography/reporting,
uncontrolled crossings and correlated regional shocks further widen the
uncertainty; the values are scenario probabilities, not calibrated frequencies.
