# BDBV neighbouring-country spillover forecast — 2026-07-27

## Scope and issue time

This is a **counts-only**, online-methods forecast issued 2026-07-27 from the
frozen repository source commit `e75d169b634b586a52f02bfe843394b0b6bdab06`
(shared issue time 2026-07-27T21:22:44Z).  It estimates detection of an
imported laboratory-confirmed BDBV case, and establishment of at least one
onward generation, in **neighbouring countries only**.  It is not a forecast
for either source country.

Source countries are `DRC;Uganda`.  The land-neighbour union, after removing
the sources, is: Republic of the Congo, Central African Republic, South Sudan,
Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya.  France, Germany, and
other non-adjacent medevac/import destinations are excluded; so are DRC and
Uganda themselves.  This geographic set is the supplied static-border frame,
not an inference from case data.

## Evidence and anchor

The newest reliable source-country observation is the DRC record dated
**2026-07-25**: 3,200 cumulative confirmed cases, 1,405 cumulative confirmed
deaths, 773 suspected cases in isolation, and 12,010 suspected cases under
investigation.  The preceding seven calendar days in the frozen DRC series
(2026-07-18 to 2026-07-25) add 856 confirmed cases and 475 deaths.  This is
the `anchor_date` used in the CSV.  Uganda's latest available entry is
2026-07-21: 20 cumulative confirmed cases; its numerical snapshot records
zero active contacts under follow-up and zero current admissions, and 15
imported versus five local cases.  The last non-zero daily case entry is
2026-06-21.

These are repository data, not web-updated figures:

* `data/processed/DRC_numerical_data_daily.csv`, latest row 2026-07-25, and
  `data/processed/DRC_numerical_data_daily_metadata.json`.  The metadata links
  its primary INRB-UMIE processed series at
  https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv
  (latest value date 2026-07-25; metadata accessed in the frozen run).
* `data/processed/uganda/numerical_data_uganda_cases.csv`,
  `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and
  `data/processed/uganda/numerical_data_uganda_metadata.json` (dashboard
  as-of date 2026-07-21; frozen-run source).  A public upstream URL is not
  retained in this mounted metadata, so none is inferred or substituted.

The requested `data/context-summaries/`, `data/spread-summaries/`,
`data/npi-summaries/`, `data/pharma-summaries/`, `data/web_research/`, and a
matching earlier `reasoning/*_spread-forecast-full.md` were absent in this
workspace.  Consequently there is no repository evidence for current
subnational foci, border traffic, mining/trade/displacement corridors, PoE
performance, country preparedness, or a current WHO regional risk label.  I
do **not** fill those gaps with web outbreak facts.  The weekly reporting
week-end convention requested in the task is Sunday; because the context
situation reports are absent, that convention could not be independently
verified.  The four dates on/after the Monday issue date are therefore
2026-08-02, 2026-08-09, 2026-08-16, and 2026-08-23 (8, 15, 22, and 29 days from
the anchor).

## Method

I used a transparent, discrete cumulative-hazard importation model.  This
follows the standard principle that importation risk is driven by source
epidemic intensity and connectivity, while intervention and detection affect
observed introduction risk.  A historical EVD hazard/effective-distance model
is described by [Otsuki & Nishiura, 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC5033593/)
(accessed 2026-07-27); its discussion also cautions that travel restrictions
reduce absolute risk only modestly.  [Poletto et al., 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4415609/)
(accessed 2026-07-27) likewise models short-term EVD dissemination with travel
and epidemic evolution.  WHO's general [PoE preparedness guidance](https://www.emro.who.int/surveillance-forecasting-response/emerging-diseases/public-health-measures.html)
(accessed 2026-07-27) explains why screening, isolation, and contact follow-up
can reduce detection delay and onward spread.  These method sources are not
used as current-outbreak data or to claim that any listed country presently
has particular controls.

For country *i*, the four-week import probability was selected from the
evidence-constrained structural ranking below.  It is converted to a constant
daily hazard, `h_i = -ln(1-p_i,+4)/29`, and each CSV probability is
`P_i(d) = 1 - exp(-h_i d)` at d = 8, 15, 22, or 29 days, rounded to two
decimals.  The local-transmission endpoint is separately, conservatively
elicited below the import endpoint, then transformed the same way.  This makes
each series cumulative and ensures local transmission never exceeds importation.

The numerical DRC trend supplies the high current source-pressure signal; the
inactive recent Ugandan series lowers its incremental short-horizon signal,
while its 15 recorded imported cases establishes that the combined source set
has already produced realized importations (their origins are not specified in
the repository).  There are no mobility denominators or subnational locations,
so the endpoint mapping is necessarily a **structural prior**, not a fitted
mobility model.  It uses only: direct adjacency to one or both sources; a
higher, unquantified connectivity prior for dual-source and regional corridor
interfaces; and progressively lower effective connectivity for other DRC-only
or Uganda-only borders.  No unobserved traffic volume, border porosity, or
preparedness score is asserted as fact.

Model script: `tmp/build_spillover_forecast.py`.

## Country drivers and assigned +4-week endpoints

The first two driver columns are structural priors, required because current
location/mobility/control evidence is missing.  “No current control evidence”
means neither a protective nor adverse PoE/preparedness adjustment was made.

| Neighbour | Structural connectivity/proximity prior | Current evidence modifier | Imported case | Local transmission |
|---|---|---|---:|---:|
| Rwanda | dual-source border and highest regional-interface prior | high DRC national source pressure; no focal-distance data | 0.16 | 0.07 |
| Tanzania | dual-source border and high regional-interface prior | same; no current PoE evidence | 0.14 | 0.06 |
| Burundi | DRC border plus high Great-Lakes interface prior | same; no current PoE evidence | 0.13 | 0.05 |
| South Sudan | borders both sources; moderately high interface prior | same; no current PoE evidence | 0.11 | 0.04 |
| Central African Republic | DRC-only border; moderate-low effective-connectivity prior | DRC national counts lack a northern focal location | 0.08 | 0.03 |
| Kenya | Uganda-only border; moderate-low effective-connectivity prior | Uganda has no active contacts/admissions in latest snapshot | 0.07 | 0.03 |
| Zambia | DRC-only border; low-to-moderate effective-connectivity prior | no local DRC focus or traffic series | 0.06 | 0.03 |
| Republic of the Congo | DRC-only border; low effective-connectivity prior | no local DRC focus or traffic series | 0.05 | 0.02 |
| Angola | DRC-only border; lowest effective-connectivity prior | no local DRC focus or traffic series | 0.04 | 0.02 |

The endpoint ordering should not be interpreted as measured border traffic or
country preparedness.  It is deliberately modest at the individual-country
level, despite the acute DRC trend, because national counts cannot locate
infectious people relative to a particular crossing.  Detection risk can be
lower than biological importation risk where surveillance is incomplete; the
CSV forecasts the former event.

## Aggregate and checks

For each event and horizon, `ANY_NEIGHBOUR` is calculated from the published,
two-decimal individual probabilities as `1 - product_i(1-p_i)`.  This makes an
approximate independence assumption; in reality a regional surge, shared
routes, and common source expansion positively correlate country risks, so
the aggregate should not be treated as a fully independent-probability result.
The +4 aggregates are 0.59 for any imported case and 0.30 for any sustained
local transmission.

`tmp/build_spillover_forecast.py` validates: exact header; 80 rows; eight rows
for each of nine neighbours and eight for `ANY_NEIGHBOUR`; range; monotonicity;
local transmission no greater than importation; and `max(p_i) <= ANY <= sum(p_i)`
at every event/horizon.  It also recomputes each aggregate from the published
probabilities before writing `forecasts/spread/2026-07-27_full.csv`.

## Leading indicators and uncertainties

Watch for: (1) a new DRC situation report locating active cases near a named
border or transport corridor; (2) a change in the DRC daily confirmed-case,
isolation, or investigation series; (3) any new Ugandan case, active contact,
or admission; (4) destination-country suspect alerts, tests, and confirmed
cases; and (5) documented PoE throughput/screening, cross-border movement,
displacement, and readiness updates.  Each could materially re-rank the
structural priors.

Key uncertainty is dominant: the source series are national aggregates, while
spillover is governed by subnational location and movement.  There is also a
four-day freshness mismatch between the DRC and Uganda series, possible
surveillance delay, unknown origin of Uganda's recorded imported cases, and
dependence across neighbours.  The estimates therefore describe a transparent
short-horizon scenario conditional on the frozen counts, not calibrated
frequencies or a claim about unobserved border control performance.
