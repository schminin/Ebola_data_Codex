# Four-week BDBV cross-border spillover forecast

**Forecast issue date:** 2026-08-11 (UTC)  
**Task/data setting:** `spillover`, online, counts-only  
**Forecast file:** `forecasts/spread/2026-08-11_full.csv`  
**Model/validation script:** `tmp/build_spillover_2026-08-11.py`

## Scope and frame

This is a population-level forecast of an *officially observed* Bundibugyo virus
disease (BDBV) event in a land-border neighbour, not a forecast of incidence in
DRC or Uganda.  The source-country set is fixed by the task as **DRC;Uganda**.
The forecast target set is the union of their land neighbours after removing the
two source countries:

- Republic of the Congo
- Central African Republic
- South Sudan
- Rwanda
- Burundi
- Tanzania
- Zambia
- Angola
- Kenya

This excludes DRC and Uganda (sources, not targets), and non-land-border
countries with isolated international importations, including France and
Germany.  It also excludes all other non-contiguous countries.  The set matches
the nine DRC neighbours identified in WHO's regional-preparedness material;
Kenya is additionally included because it is a land neighbour of Uganda.

`anchor_date` is **2026-08-09**, the latest reliable affected-country value in
the frozen repository.  The four Sunday reporting week-ends on or after the
issue date are 2026-08-16, 2026-08-23, 2026-08-30, and 2026-09-06, respectively
7, 14, 21, and 28 days from that anchor.

## Evidence used

### Frozen outbreak data (used for all outbreak figures)

- `data/processed/DRC_numerical_data_daily.csv`, accessed from frozen commit
  `06f36b347e4fdac7aeeee9dac65ae9a605d30113` at issue time
  2026-08-11T20:16:00Z.  The latest row reports **4,381 cumulative confirmed
  cases and 2,011 cumulative confirmed deaths on 2026-08-09**.  The corresponding
  source manifest, `data/processed/DRC_numerical_data_daily_metadata.json`,
  records the primary-series URL as
  https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv
  (latest source date 2026-08-09) and the analogous death series in the same
  published collection.  Between the 2026-08-01 and 2026-08-09 rows, confirmed
  cases rose by 633 (3,748 to 4,381) and confirmed deaths by 354 (1,657 to
  2,011).  These figures are the evidence for continuing aggregate outbreak
  pressure; they do not locate current transmission within DRC.
- `data/processed/uganda/numerical_data_uganda_cases.csv` and
  `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, accessed
  at the same frozen issue time.  The manifest
  `data/processed/uganda/numerical_data_uganda_metadata.json` identifies
  2026-07-28 as the dashboard-as-of date, with 20 cumulative confirmed cases.
  The contemporaneous snapshot records zero active contacts under follow-up.
  Its public dashboard source is https://evd-daily.health.go.ug/ (dashboard
  as-of 2026-07-28).  These repository values establish the comparatively stale,
  contained-looking Ugandan series; the task nevertheless defines Uganda as a
  source country, so it remains in `source_countries`.

The 2026-08-07 DRC fallback row is not used as the anchor because it is a
partial-report fallback and is lower than the later primary 2026-08-09 series.
No external current-case count was used to fill, extend, or reconcile either
repository series.

### High-level contextual sources (used only for risk structure, not counts)

- WHO, [Disease Outbreak News: Ebola disease caused by Bundibugyo virus,
  DRC & Uganda](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON602),
  17 May 2026.  It identifies the initial DRC affected areas in Ituri, describes
  the commercial/mining and population-movement context, notes proximity to
  Uganda and South Sudan, and documents a realized DRC-to-Uganda importation.
- WHO, [Rapid risk assessment: BDBV in DRC, Uganda and adjoining land-border
  countries, v3](https://www.who.int/publications/m/item/who-rapid-risk-assessment-ebola-disease-caused-by-bundibugyo-virus--democratic-republic-of-the-congo--uganda-and-countries-with-land-borders-adjoining-countries-with-documented-bdbv-detection-v3),
  9 June 2026.  This is the overall regional-risk framing.
- WHO, [WHO convenes partners to strengthen Ebola response in DRC](https://www.afro.who.int/countries/democratic-republic-of-congo/news/who-convenes-partners-strengthen-ebola-response-democratic-republic-congo?country=Democratic+Republic+of+Congo),
  17 May 2026.  It supports the DRC--Uganda--South Sudan corridor, mining/trade
  mobility, and Zambia mining/trade preparedness considerations.
- WHO, [Republic of the Congo strengthens Ebola preparedness at points of
  entry](https://www.afro.who.int/countries/congo/news/republic-congo-strengthens-ebola-preparedness-points-entry),
  1 July 2026.  It identifies intense Kinshasa--Brazzaville/river movement and
  contemporaneous strengthened points-of-entry measures.
- WHO, [Tanzania strengthens cross-border preparedness](https://www.afro.who.int/countries/united-republic-of-tanzania/news/tanzania-strengthens-cross-border-preparedness-against-ebola-through-regional-collaboration),
  29 May 2026.  It supports Tanzania's Uganda/Burundi-linked movement and
  preparedness measures.

Only the high-level population-movement, preparedness, and regional-risk
findings from these pages were used.  No operational biological, diagnostic, or
clinical material was used.

## Method and calibration

The forecast is a transparent, structured probability elicitation rather than a
case-count extrapolation.  The DRC's sustained aggregate growth increases the
common four-week importation pressure.  Within that pressure, country rankings
use: (1) evidence on corridors/proximity or a labelled structural geographic
prior where no current corridor evidence is available, (2) realized DRC-to-
Uganda importation, (3) public evidence of border preparedness, and (4) the
WHO regional high-risk framing.

The counts-only dataset has no up-to-date subnational location of active DRC
transmission, origin-destination flows, or neighbour detection sensitivity.
Accordingly, every cross-country distinction not directly supported by the
context sources is a **structural prior**, not a measured mobility estimate.
The weekly cumulative values in the CSV are deliberately rounded to two decimal
places and rise monotonically.  `local_transmission` is elicited below
`imported_case` to represent the additional requirement that an importation
generates at least one onward generation and is officially observed.

The prior mounted forecast (`prior_forecasts/spread/2026-08-03_full.csv`) was
used only as a calibration comparison; none of its rows were copied.  There was
no matching prior full reasoning file mounted under `reasoning/`.

## Neighbour-specific assessment

- **Republic of the Congo — +4 imported 0.25; local transmission 0.11.** Highest
  importation probability.  WHO identifies very high Kinshasa--Brazzaville and
  river-corridor movement and explicitly labels importation risk high.  PoE and
  river-corridor measures are a counterweight.  The link from the currently
  described Ituri setting to this western corridor is not resolved by the
  counts-only data, so that connection is a structural prior and prevents a
  higher value.
- **South Sudan — 0.22; 0.09.** High tier because WHO identifies Ituri's
  proximity and commercial/migratory links to South Sudan, and describes an
  active DRC--Uganda--South Sudan preparedness corridor.  Border preparedness is
  a counterweight; the current share of transmission near this border is unknown.
- **Rwanda — 0.21; 0.09.** High tier on a structural prior of its shared DRC and
  Uganda borders plus regional movement connectivity.  It is just below South
  Sudan because the supplied contextual evidence is not a direct current
  Ituri--Rwanda corridor; preparedness is an additional downward adjustment.
- **Tanzania — 0.19; 0.08.** High-middle tier: it borders both source countries
  and WHO documents Uganda/Tanzania/Burundi cross-border movement and joint
  preparedness.  The positive connectivity prior is offset by those enhanced
  cross-border measures and lack of a current DRC location signal.
- **Burundi — 0.16; 0.07.** Middle tier based on its direct DRC border and
  Tanzania-linked regional movement (**structural geographic/corridor prior**).
  WHO-documented joint preparedness with Tanzania is the countervailing factor.
- **Zambia — 0.12; 0.04.** Middle-low tier: WHO specifically highlights mining
  and trade-corridor vulnerabilities, but the available context does not put
  current DRC transmission adjacent to Zambia.  That distance ranking is a
  structural prior.
- **Central African Republic — 0.11; 0.04.** Middle-low tier from its long DRC
  land border and porous-border potential (**structural prior**).  There is no
  current evidence in the counts-only file of a northern DRC focus, so it ranks
  below the eastern corridor countries.
- **Kenya — 0.09; 0.03.** Low tier: it has a Uganda land border and possible
  onward travel connectivity (**structural prior**), but no direct DRC border and
  Uganda's frozen series shows no active contacts under follow-up.
- **Angola — 0.07; 0.02.** Lowest tier: it has a DRC border but no current
  evidence of an Angola-adjacent source location; the low nonzero value is a
  structural geographic/mobility prior.  It is not set to zero because the
  forecast concerns observed importation over four weeks, not just adjacent
  land-based travel.

These values are cumulative at each horizon.  The ordering reflects exposure
and observability jointly, so it should not be read as a ranking of intrinsic
national response quality.

## Aggregate, checks, and interpretation

For each event and horizon, `ANY_NEIGHBOUR` is calculated before rounding as
`1 - product(1 - p_i)` across the nine countries, then rounded to two decimals.
This is the requested approximate-independence calculation.  A regional surge,
shared travel routes, and shared surveillance constraints will correlate risks,
so the aggregate should be treated as a useful summary rather than a fully
independent stochastic-system estimate.

The script verifies: the exact header; 80 data rows (9 neighbours × 2 events ×
4 horizons, plus 8 aggregate rows); probability bounds; monotonic cumulative
probabilities; `local_transmission <= imported_case`; and, before rounding, the
aggregate bounds `max(p_i) <= ANY_NEIGHBOUR <= sum(p_i)`.  The computed aggregate
series is 0.32, 0.53, 0.68, 0.79 for imported cases and 0.14, 0.23, 0.34, 0.45
for local transmission.

## Leading indicators and uncertainty

Watch the next authoritative DRC count releases for a slowdown or acceleration,
the location of newly affected areas relative to eastern and western borders,
officially reported cross-border alerts or confirmed neighbour events, and any
change in the Uganda surveillance series.  Important uncertainties are reporting
delay/revision in the national series, incomplete detection of imported events,
the absent current subnational DRC distribution, and the use of unmeasured
structural priors for several corridors.  The forecast therefore estimates the
probability of an *officially detected* event, which can differ from the
probability that an importation occurs but is not detected by the horizon.
