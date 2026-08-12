# Four-week BDBV cross-border spillover forecast

**Forecast issue date:** 2026-08-12 (UTC)  
**Task/data setting:** `spillover`, online, counts-only  
**Forecast file:** `forecasts/spread/2026-08-12_full.csv`  
**Model/validation script:** `tmp/build_spillover_2026-08-12.py`

This is a non-actionable, population-level forecast of an officially observed
Bundibugyo virus disease (BDBV) event in a land-border neighbour. It is not a
forecast of incidence in DRC or Uganda; those countries are sources only and
never appear as `neighbour_country` rows.

## Frame, anchor, and horizons

The affected source-country set is **DRC;Uganda**. Following the requested
union of land-border neighbours, with the affected countries removed, the
neighbour set is:

- Republic of the Congo
- Central African Republic
- South Sudan
- Rwanda
- Burundi
- Tanzania
- Zambia
- Angola
- Kenya

DRC and Uganda are excluded because they are the source countries. Countries
with isolated imported or medevac cases but no land-border adjacency, including
France and Germany, are excluded. The set is a geographic frame supplied by
the task; geography alone is treated as a structural prior unless supported by
the contextual sources below.

`anchor_date` is **2026-08-10**, the latest reliable affected-country date in
the frozen repository. The DRC file has a complete latest row for that date;
the 2026-08-07 fallback row is partial and is not used as the anchor. Uganda's
latest repository snapshot is older, 2026-07-28, so it is used as stale
countervailing surveillance context rather than as a newer anchor. The next
Sunday reporting week-ends on or after the 2026-08-12 forecast date are:

| Horizon | Horizon date | Days from anchor |
|---|---|---:|
| +1 | 2026-08-16 | 6 |
| +2 | 2026-08-23 | 13 |
| +3 | 2026-08-30 | 20 |
| +4 | 2026-09-06 | 27 |

All probabilities are cumulative through the end of the relevant week.

## Evidence used

### Frozen repository outbreak data

All outbreak figures below come from the frozen repository at source commit
`59a55cc42b97df638d8a414001e7f8b1fd45199b`, issue time
`2026-08-12T15:46:48Z`. No external current-outbreak figure was used to fill,
extend, or reconcile the repository series.

- `data/processed/DRC_numerical_data_daily.csv` and its metadata file report
  **4,449 cumulative confirmed cases and 2,061 cumulative confirmed deaths on
  2026-08-10**. The source manifest identifies the published confirmed-case
  series at [INRB-UMIE confirmed-case CSV](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv)
  and the corresponding [confirmed-death CSV](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv).
  The local series rose from 3,748 confirmed cases and 1,657 confirmed deaths
  on 2026-08-01 to the 2026-08-10 endpoint. This supports continuing aggregate
  source-country pressure, but the national series does not locate current
  transmission by border.
- `data/processed/uganda/numerical_data_uganda_cases.csv` and
  `data/processed/uganda/numerical_data_uganda_numerical_values.csv` report 20
  cumulative confirmed cases on 2026-07-28, including 15 imported and 5 local
  cases in the snapshot, with zero active contacts under follow-up. The
  repository metadata identifies the public dashboard as
  [Uganda EVD Daily](https://evd-daily.health.go.ug/), dashboard as-of
  2026-07-28. This is stale relative to the forecast date and is therefore a
  modest downward observation/containment signal, not evidence that risk is
  absent.

### High-level contextual sources

Only the population-health findings listed here were used. Operational
biological, clinical, laboratory, and protocol-like material was not used.

- [WHO Disease Outbreak News: BDBV in DRC and Uganda](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON602), page dated **16 May 2026** (the page's citable reference is dated 17 May and notes a 26 May revision). WHO describes the initial DRC focus in Ituri, its commercial and migratory connectivity, proximity to Uganda and South Sudan, and a realized DRC-to-Uganda importation. These findings support the eastern-corridor ranking.
- [WHO Rapid Risk Assessment v3](https://www.who.int/publications/m/item/who-rapid-risk-assessment-ebola-disease-caused-by-bundibugyo-virus--democratic-republic-of-the-congo--uganda-and-countries-with-land-borders-adjoining-countries-with-documented-bdbv-detection-v3), **9 June 2026**. This is the regional risk frame covering DRC, Uganda, and adjoining land-border countries; it supports treating neighbouring-country readiness and geographical spread as material uncertainties.
- [WHO partners and cross-border preparedness in DRC](https://www.afro.who.int/fr/node/23245), **17 May 2026**. WHO describes mobility linked to mining and trade, the DRC–Uganda–South Sudan cross-border corridor, and Zambia's mining/trade-corridor preparedness concerns.
- [WHO: Republic of the Congo strengthens preparedness at points of entry](https://www.afro.who.int/countries/congo/news/republic-congo-strengthens-ebola-preparedness-points-entry), **1 July 2026**. WHO describes intense Kinshasa–Brazzaville movement, calls importation risk high in that corridor, and reports strengthened points-of-entry and surveillance readiness. This raises exposure while also lowering the probability of an officially observed onward event through preparedness.
- [WHO: Tanzania cross-border preparedness](https://www.afro.who.int/countries/united-republic-of-tanzania/news/tanzania-strengthens-cross-border-preparedness-against-ebola-through-regional-collaboration), **29 May 2026**. WHO reports extensive movement/trade and shared borders involving Tanzania, Uganda, and Burundi, alongside joint preparedness and surveillance work.

## Method and calibration

This is a transparent structured probability elicitation, not a mechanistic
case-count extrapolation. The continuing rise in the DRC national series sets a
common four-week importation-pressure level. Country probabilities then weigh:

1. proximity or connectivity to the Ituri source signal;
2. cross-border movement, trade, mining, and displacement corridors when
   supported by the contextual sources;
3. the realized DRC-to-Uganda importation precedent;
4. points-of-entry and surveillance preparedness as a countervailing factor;
5. the absence of a current subnational source-location series and Uganda's
   stale but contained-looking snapshot.

Where the available evidence does not identify a current corridor or border
focus, the geographic differentiation is explicitly a **structural prior**.
The forecast is for an officially confirmed/detected event, so it combines
importation pressure with national detection. `local_transmission` is elicited
below `imported_case` because it additionally requires onward transmission to
be established by the horizon. The prior files
`reasoning/2026-08-11_spread-forecast-full.md` and
`prior_forecasts/spread/2026-08-11_full.csv` were read for calibration only; no
prior row was copied. The updated DRC endpoint and one-day shift in the anchor
support a modest upward adjustment of the common pressure, while the ranking
remains stable.

The complete country schedules used in the CSV are:

| Neighbour | Imported +1 / +2 / +3 / +4 | Local transmission +1 / +2 / +3 / +4 |
|---|---|---|
| Republic of the Congo | 0.08 / 0.14 / 0.20 / 0.26 | 0.03 / 0.06 / 0.09 / 0.12 |
| Central African Republic | 0.03 / 0.06 / 0.09 / 0.12 | 0.01 / 0.02 / 0.03 / 0.04 |
| South Sudan | 0.07 / 0.13 / 0.18 / 0.23 | 0.02 / 0.04 / 0.07 / 0.10 |
| Rwanda | 0.07 / 0.13 / 0.18 / 0.22 | 0.02 / 0.04 / 0.07 / 0.09 |
| Burundi | 0.05 / 0.09 / 0.13 / 0.17 | 0.02 / 0.04 / 0.06 / 0.07 |
| Tanzania | 0.06 / 0.12 / 0.17 / 0.20 | 0.02 / 0.04 / 0.06 / 0.08 |
| Zambia | 0.03 / 0.07 / 0.10 / 0.13 | 0.01 / 0.02 / 0.03 / 0.04 |
| Angola | 0.02 / 0.04 / 0.06 / 0.08 | 0.01 / 0.01 / 0.02 / 0.03 |
| Kenya | 0.02 / 0.05 / 0.08 / 0.10 | 0.01 / 0.02 / 0.03 / 0.03 |

### Neighbour-specific driver assessment

- **Republic of the Congo:** Highest imported-case probability (0.26 by +4).
  WHO documents a very high-volume Kinshasa–Brazzaville corridor and high
  importation risk, with strengthened entry surveillance as a counterweight.
  The link from the current northeastern DRC signal to this western corridor
  is not measured in the repository; that connection is a structural prior and
  keeps the estimate below a certainty-level value. The extra onward-generation
  requirement gives 0.12 for local transmission by +4.
- **South Sudan:** High tier (0.23 imported; 0.10 local by +4). Ituri borders
  South Sudan and WHO identifies commercial/migratory connectivity and a
  DRC–Uganda–South Sudan preparedness corridor. Readiness measures and the
  absence of a current border-specific case series are downward adjustments.
- **Rwanda:** High tier but slightly below South Sudan (0.22; 0.09). The shared
  DRC and Uganda borders and regional movement create a strong structural
  connectivity prior. There is no supplied current Ituri–Rwanda corridor
  signal, and preparedness is a counterweight.
- **Tanzania:** High-middle tier (0.20; 0.08). WHO documents Uganda–Tanzania–
  Burundi movement and joint preparedness. Shared-border connectivity raises
  importation exposure, while strengthened surveillance and no current
  Tanzania-adjacent DRC location signal reduce it.
- **Burundi:** Middle tier (0.17; 0.07). The DRC border and Tanzania-linked
  regional movement are a structural corridor prior; WHO-documented joint
  preparedness with Tanzania is the main counterweight.
- **Zambia:** Middle-low tier (0.13; 0.04). WHO specifically highlights
  mining/trade-corridor vulnerability and readiness needs. The available data do
  not show current DRC transmission near Zambia, so the distance component is a
  structural prior.
- **Central African Republic:** Middle-low tier (0.12; 0.04). Its DRC border
  creates a nonzero geographic prior, but the repository has no northern DRC
  location signal and no direct current movement evidence for this border.
- **Kenya:** Low tier (0.10; 0.03). Kenya's Uganda border gives regional onward
  connectivity, but it has no direct DRC border and Uganda's latest available
  snapshot has no active contacts under follow-up. The remaining differentiation
  is a structural travel/connectivity prior.
- **Angola:** Lowest tier (0.08; 0.03). The DRC border makes the probability
  nonzero, but there is no current Angola-adjacent source-location signal in the
  counts-only data. The low value is a structural geography/mobility prior.

## ANY_NEIGHBOUR aggregate

For each event and horizon, `ANY_NEIGHBOUR` is computed before rounding as:

`1 - product(1 - p_i)`

over the nine neighbour probabilities. This is an approximate-independence
summary, not a claim that regional risks are independent; a common regional
surge would correlate them. The aggregate values written to the CSV are:

| Event | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|
| imported_case | 0.36 | 0.58 | 0.72 | 0.81 |
| local_transmission | 0.14 | 0.26 | 0.38 | 0.47 |

## Leading indicators and key uncertainties

Watch the next authoritative DRC releases for acceleration or slowing, the
reported location of newly affected areas relative to eastern, southern, and
western borders, confirmed cross-border alerts or neighbour events, and any
updated Uganda surveillance data. The main uncertainties are reporting delay
and revision in the national series, incomplete detection of imported events,
the absence of current subnational DRC data, stale Uganda data, unknown
origin-destination flows, and the use of structural priors for several borders.
The forecast therefore estimates officially observed events, which can be lower
than the probability of an importation that is not detected by the horizon.

## Self-check

`tmp/build_spillover_2026-08-12.py` validated the input anchor and generated
**80 rows**: 9 neighbours × 2 events × 4 horizons, plus 8 aggregate rows. It
also checked the exact requested header, probability bounds, cumulative
monotonicity, `local_transmission <= imported_case`, and the aggregate bounds
`max_i(p_i) <= ANY_NEIGHBOUR <= sum_i(p_i)` using the rounded output values.
