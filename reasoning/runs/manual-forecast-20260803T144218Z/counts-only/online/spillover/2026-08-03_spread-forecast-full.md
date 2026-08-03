# BDBV neighbouring-country spillover forecast — 2026-08-03

## Scope and frame

This counts-only, online-methods forecast was issued on **2026-08-03** using
the pipeline's frozen issue time `2026-08-03T14:42:20Z` and source commit
`81c55f87c85c782fa63c2a8875e43b2a1ddbf311`.  It estimates, for neighbouring
countries only, the cumulative probability of (1) detecting at least one
laboratory-confirmed BDBV importation and (2) establishing sustained local
transmission (at least one onward generation) by each weekly endpoint.  It is
not a forecast for either affected country.

The current source countries are `DRC;Uganda`.  Applying the supplied
land-border rule, their union of neighbours less the source countries is:

`Republic of the Congo`, `Central African Republic`, `South Sudan`, `Rwanda`,
`Burundi`, `Tanzania`, `Zambia`, `Angola`, and `Kenya`.

DRC and Uganda are excluded because they are sources, not targets.  France,
Germany, and other non-contiguous medevac/import destinations are excluded
because they fail the land-neighbour rule.  This geography is a supplied
structural frame, rather than an inference from outbreak data.

## Evidence and anchor

**Anchor: 2026-08-01.**  This is the latest reliable observation among the
affected-country series.  The DRC row for that date records 3,748 cumulative
confirmed cases, 1,657 cumulative confirmed deaths, 708 recoveries, 690
suspected cases in isolation, and 13,988 suspected cases under investigation.
Against 2026-07-25, this is +548 confirmed cases, +252 confirmed deaths,
+137 recoveries, -83 in isolation, and +1,978 under investigation over seven
calendar days.  Cumulative series do not provide case onset or a defensible
DRC days-since-last-case measure; their continued sharp increase is used as
the common source-pressure signal.

Uganda's latest case-series and numerical snapshot are dated 2026-07-28:
20 cumulative confirmed cases, zero active contacts under follow-up, zero
current admissions, 15 imported cases, and five local cases.  The last
non-zero new-confirmed entry is one case on 2026-06-21, **41 days before the
anchor**; all daily entries after it through 2026-07-28 are zero.  This
substantially moderates the incremental Uganda-source contribution, but does
not remove it because the country remains in the supplied affected-source set.

Repository data sources read in this run:

* `data/processed/DRC_numerical_data_daily.csv`, latest row 2026-08-01.  Its
  metadata identifies the primary processed series as
  <https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv>
  and identifies the matching INSP situation report,
  <https://insp.cd/sitrep-n079-mve-b_01-08-2026/>, dated 2026-08-01.  The
  latter is the in-repository fallback provenance for the latest combined row.
* `data/processed/uganda/numerical_data_uganda_cases.csv`, latest row
  2026-07-28; `data/processed/uganda/numerical_data_uganda_numerical_values.csv`,
  latest snapshot 2026-07-28; and
  `data/processed/uganda/numerical_data_uganda_metadata.json`.  The mounted
  metadata gives its dashboard date but retains no public upstream URL; none
  has been inferred or substituted.
* `reasoning/2026-07-28_spread-forecast-full.md` and
  `prior_forecasts/spread/2026-07-28_full.csv` were read as prior forecast
  material for qualitative calibration only.  No prior output has been copied.

Both latest source series contain recent Sunday observations (DRC 2026-07-26;
Uganda 2026-07-26), while their latest reports fall on Saturday and Tuesday.
This supports the requested Sunday reporting convention.  The next four
week-endings on or after forecast date are 2026-08-09, 2026-08-16,
2026-08-23, and 2026-08-30: 8, 15, 22, and 29 days after the anchor.

The repository lacks `data/context-summaries/`, `data/spread-summaries/`,
`data/npi-summaries/`, `data/pharma-summaries/`, and `data/web_research/`.
It therefore supplies no current subnational transmission location, named
cross-border movement/trade/mining/displacement corridor, border porosity,
point-of-entry performance, destination preparedness, or WHO regional risk
classification.  No current-outbreak web reporting was used to fill those
gaps.

## Method

The model script is `tmp/build_spillover_forecast.py`.  It elicits one
four-week cumulative endpoint for each country/event, then interpolates a
constant daily hazard:

`h_i = -ln(1 - p_i,+4) / 29;  P_i(d) = 1 - exp(-h_i d)`.

This ensures cumulative, non-decreasing probabilities while retaining a
separate, lower endpoint for sustained transmission.  The historical-method
rationale is that epidemic intensity plus connectivity/geography are the
relevant inputs for arrival risk: [*Spatial spread of the West Africa Ebola
epidemic* (2016)](https://pubmed.ncbi.nlm.nih.gov/27853607/), accessed
2026-08-03, found transmission probability related to distance,
population density and international border closures; and [Poletto et al.,
2015, *Assessing the international spreading risk associated with the 2014
West African Ebola outbreak*](https://pubmed.ncbi.nlm.nih.gov/25642360/),
accessed 2026-08-03, generated importation probabilities using epidemic and
mobility models.  [WHO's *Ebola event management at points of entry*](https://www.who.int/publications-detail-redirect/WHO-EVD-Guidance-PoE-14.1),
published 2014 and accessed 2026-08-03, explains the relevance of early
detection and border procedures to preventing international spread.  These
sources motivate the model structure only; they contribute **no
current-outbreak values or country-specific parameter**.

Because neither current focal locations nor measured mobility/connectivity
are available, every between-neighbour ordering below is a **structural
prior**, not a fitted flow model or a claim of observed traffic, trade,
displacement, border porosity, controls, or readiness.  The source-data update
preserves a material DRC pressure term but moderates Uganda-specific and
dual-source assignments due to the 41-day interval since Uganda's last
reported new case and its zero contacts/admissions.  The prior forecast was a
calibration check, not an input copied to the current CSV.

## Per-neighbour assessment and selected 4-week endpoints

The direct-adjacency/paired-interface rankings are structural priors.  The
same DRC source-pressure evidence applies to all rows.  “No observed modifier”
means that the repository contains no evidence permitting a positive or
negative adjustment for focal proximity, corridor use, PoE controls, or
preparedness.

| Neighbour | Driver assessment | Imported +4 | Local transmission +4 |
|---|---|---:|---:|
| Rwanda | **Structural prior:** borders both sources; highest paired-interface connectivity rank. Uganda's stale/inactive snapshot tempers, while DRC growth supports, its endpoint. No observed modifier. | 0.16 | 0.07 |
| Tanzania | **Structural prior:** borders both sources; second paired-interface rank. Same countervailing DRC and Uganda signals; no observed modifier. | 0.14 | 0.06 |
| Burundi | **Structural prior:** DRC interface assigned the highest single-source Great Lakes rank. National data cannot locate DRC transmission relative to this border. | 0.13 | 0.06 |
| South Sudan | **Structural prior:** borders both sources and has a moderately high paired-interface rank. No evidence on northern DRC focus, flows, or controls. | 0.11 | 0.05 |
| Central African Republic | **Structural prior:** DRC-only, moderate interface rank. No focal-distance, corridor, or response modifier available. | 0.08 | 0.04 |
| Zambia | **Structural prior:** DRC-only, lower-moderate interface rank. No current source location or PoE evidence. | 0.07 | 0.03 |
| Kenya | **Structural prior:** Uganda-only, lower interface rank; specifically moderated by Uganda's zero post-2026-06-21 new-case entries and inactive snapshot. No observed modifier. | 0.05 | 0.03 |
| Republic of the Congo | **Structural prior:** DRC-only, low interface rank. National DRC totals cannot establish west-border proximity or response capacity. | 0.05 | 0.03 |
| Angola | **Structural prior:** DRC-only, lowest interface rank. No current location, flow, or control evidence. | 0.04 | 0.02 |

The endpoint distinction is deliberate: local transmission requires an
imported infection plus missed or delayed detection and at least one onward
generation, so every local-transmission probability is constrained below its
imported-case probability.

## Aggregate and validation

For every event/horizon, `ANY_NEIGHBOUR` is calculated from the published,
two-decimal country probabilities using:

`P(any) = 1 - product_i(1 - p_i)`.

This is an approximate-independence aggregation.  A common increase in DRC
transmission, shared corridors, or regional changes in surveillance would
correlate risks; the result should not be read as a fully independent joint
distribution.  The resulting +4 values are 0.59 for any imported case and
0.33 for any sustained local transmission.

The script validated: the exact requested header; 80 rows (eight for each of
nine neighbours plus eight aggregate rows); probability range; non-decreasing
probabilities by country/event; `local_transmission <= imported_case`; and
`max_i p_i <= ANY_NEIGHBOUR <= sum_i p_i` at every event/horizon.

## Leading indicators and uncertainty

The leading indicators are a source report locating active DRC transmission
near a named boundary; changed DRC confirmation, isolation, or investigation
counts; any new Ugandan case, admission, or active contact; destination
alerts/testing/confirmed cases; and repository-provided measures of movement,
PoE operations, or preparedness.  The main uncertainty is spatial: national
aggregates cannot identify proximity of infectious people to a border or
quantify movement.  Other important uncertainties are surveillance and
laboratory-detection delay, the Uganda-source attribution of recorded imported
cases, absent destination outcome data, and correlation between neighbour
risks.  These are short-horizon probabilities conditional on the frozen
counts and stated structural priors, not calibrated empirical frequencies.
