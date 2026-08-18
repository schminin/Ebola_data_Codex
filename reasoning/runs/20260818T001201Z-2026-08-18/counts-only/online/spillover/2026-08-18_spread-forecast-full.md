# Four-week BDBV cross-border spillover forecast

**Forecast issue date:** 2026-08-18 (UTC)  
**Task/data setting:** `spillover`, online, counts-only  
**Frozen issue time / source commit:** 2026-08-18T00:22:18Z / `f452e5bd3886c550a345dbefcae53b4c5e62c6cc`  
**Forecast file:** `forecasts/spread/2026-08-18_full.csv`  
**Model and validation script:** `tmp/build_spillover_2026-08-18.py`

This is a population-level forecast of an *officially observed* Bundibugyo virus disease (BDBV) importation or locally established onward transmission in an unaffected land-border neighbour. It does not forecast events in either source country.

## Frame, anchor, and horizons

Affected source countries are **DRC;Uganda**. The union of their land-border neighbours, after removing sources, is Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya. DRC and Uganda are excluded because they are sources, not forecast targets. France and Germany (isolated medevac/import locations without land-border adjacency) and all other non-adjacent countries are excluded. The neighbour set is supplied geographic reference; any risk implication from geography alone is labelled a structural prior below.

The anchor is **2026-08-11**. It is the newest internally consistent DRC endpoint: 4,566 cumulative confirmed cases and 2,128 cumulative confirmed deaths. Rows dated 12--15 August contain a value of `1` in the confirmed-case field with incompatible partial fields and are excluded from anchoring. Uganda's newest snapshot is 2026-07-28, so it is stale surveillance/containment context only. Sundays are the reporting-week ending convention:

| Horizon | Horizon date | Days from anchor |
|---|---|---:|
| +1 | 2026-08-23 | 12 |
| +2 | 2026-08-30 | 19 |
| +3 | 2026-09-06 | 26 |
| +4 | 2026-09-13 | 33 |

All probabilities are cumulative through the listed week ending.

## Evidence

### Frozen repository data

No online current-outbreak figure was used to replace, extend, or reconcile frozen source data.

- `data/processed/DRC_numerical_data_daily.csv` rises from 3,748 confirmed cases and 1,657 confirmed deaths on 2026-08-01 to 4,566 and 2,128 on 2026-08-11 (+818 confirmed cases in ten days). This is the common source-pressure signal, but it does not locate current transmission by border.
- DRC metadata identifies the [INRB-UMIE confirmed-case CSV](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed-death CSV](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv); the repository metadata were checked on 2026-08-18.
- `data/processed/uganda/numerical_data_uganda_cases.csv` and `data/processed/uganda/numerical_data_uganda_numerical_values.csv` end on 2026-07-28 with 20 cumulative confirmed cases (15 imported, 5 local) and zero active contacts under follow-up. Metadata identifies [Uganda EVD Daily](https://evd-daily.health.go.ug/). At 21 days old at frozen issue time, it is a weak downward signal, not evidence of no risk.

### High-level public-health context

Only population-level corridor, mobility, and preparedness context was used; no operational biological or clinical material was used.

- [WHO Disease Outbreak News, DRC and Uganda](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON602), 16 May 2026 (citable reference 17 May; revised 26 May): initial Ituri focus, commercial/migratory connectivity, proximity to Uganda and South Sudan, and a realized DRC-to-Uganda importation.
- [WHO Rapid Risk Assessment v3](https://www.who.int/publications/m/item/who-rapid-risk-assessment-ebola-disease-caused-by-bundibugyo-virus--democratic-republic-of-the-congo--uganda-and-countries-with-land-borders-adjoining-countries-with-documented-bdbv-detection-v3), 9 June 2026: a regional frame explicitly considering geographical spread and control capacity in source and adjoining countries.
- [WHO partner and corridor update](https://www.afro.who.int/fr/node/23245), 17 May 2026: insecurity and population mobility linked to mining/trade, including the DRC--Uganda--South Sudan corridor.
- [WHO Republic of the Congo update](https://www.afro.who.int/countries/congo/news/republic-congo-strengthens-ebola-preparedness-points-entry), 1 July 2026: intense Kinshasa--Brazzaville movement, high importation risk in that corridor, and strengthened preparedness.
- [WHO Tanzania update](https://www.afro.who.int/countries/united-republic-of-tanzania/news/tanzania-strengthens-cross-border-preparedness-against-ebola-through-regional-collaboration), 29 May 2026: trade/movement and shared borders involving Tanzania, Uganda, and Burundi, with regional preparedness work.
- [WHO CAR cross-border consultation](https://www.afro.who.int/countries/central-african-republic/news/central-african-republic-hosts-cross-border-consultation-risk-bundibugyo-virus-disease), 14 August 2026: active CAR--DRC--Republic of the Congo--South Sudan--Uganda preparedness frame. The consultation is not evidence of an event in CAR.

The 2026-08-12 prior reasoning and forecast files were used only for calibration and comparison; no row was copied. The newer internally consistent DRC endpoint and the added elapsed time support a modest increase in cumulative risk while retaining the broad ordering.

## Method and probability assessment

This is transparent structured probability elicitation, not a target-country case-count model. Continued DRC national growth establishes a common pressure; country schedules then weigh proximity to the documented eastern corridor, evidence of connectivity, realized DRC-to-Uganda importation, high-level preparedness, and the absence of current subnational DRC geography. `imported_case` is at least one officially confirmed/detected case; `local_transmission` requires at least one onward generation and is constrained below it. Readiness can reduce establishment while increasing detection, so it is not treated as a simple reduction in observed importations.

| Neighbour | Imported case (+1 / +2 / +3 / +4) | Local transmission (+1 / +2 / +3 / +4) | Assessment |
|---|---|---|---|
| Republic of the Congo | 0.10 / 0.17 / 0.24 / 0.30 | 0.04 / 0.07 / 0.11 / 0.14 | Documented high-volume Kinshasa--Brazzaville movement is the clearest western-corridor signal; preparedness limits establishment. Northeastern-source-to-Kinshasa linkage is a structural prior. |
| Central African Republic | 0.04 / 0.07 / 0.11 / 0.15 | 0.01 / 0.02 / 0.04 / 0.05 | DRC border and recent regional consultation support nonzero exposure/readiness; no current northern-border source signal. Location implication is a structural prior. |
| South Sudan | 0.09 / 0.15 / 0.22 / 0.27 | 0.03 / 0.05 / 0.08 / 0.12 | Ituri proximity and documented DRC--Uganda--South Sudan movement give the highest eastern tier; readiness and absent border-level data counterweight it. |
| Rwanda | 0.08 / 0.15 / 0.21 / 0.25 | 0.03 / 0.05 / 0.08 / 0.11 | Shared borders with both sources give strong connectivity. No current Ituri--Rwanda corridor signal: ranking is partly a structural prior. |
| Burundi | 0.06 / 0.11 / 0.16 / 0.20 | 0.02 / 0.04 / 0.06 / 0.08 | DRC border plus Tanzania--Uganda--Burundi movement context support a middle tier; regional preparedness is a counterweight. |
| Tanzania | 0.07 / 0.13 / 0.19 / 0.23 | 0.02 / 0.05 / 0.07 / 0.10 | WHO documents Uganda/Burundi connectivity and readiness. No current Tanzania-adjacent DRC source signal is available. |
| Zambia | 0.04 / 0.08 / 0.12 / 0.16 | 0.01 / 0.03 / 0.04 / 0.05 | Mining/trade context supports nonzero southern exposure; national counts do not locate transmission near Zambia. Distance/connectivity is a structural prior. |
| Angola | 0.02 / 0.05 / 0.07 / 0.10 | 0.01 / 0.02 / 0.02 / 0.03 | DRC adjacency prevents a near-zero estimate, but no Angola-adjacent signal is present. This is a structural geography/mobility prior. |
| Kenya | 0.03 / 0.06 / 0.09 / 0.12 | 0.01 / 0.02 / 0.03 / 0.04 | Uganda adjacency gives regional onward connectivity; the stale Uganda snapshot is a modest downward signal. Remaining differentiation is a structural connectivity prior. |

## ANY_NEIGHBOUR aggregate

For every event and horizon, `ANY_NEIGHBOUR` is computed before two-decimal formatting as `1 - product(1 - p_i)` over the nine neighbours. This is approximate independence for summary only; regional acceleration would correlate risks.

| Event | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|
| imported_case | 0.42 | 0.65 | 0.79 | 0.87 |
| local_transmission | 0.17 | 0.30 | 0.42 | 0.53 |

## Leading indicators and uncertainty

Watch authoritative DRC releases for acceleration/deceleration and geography of newly affected areas, officially reported cross-border alerts or neighbour events, and a refreshed Uganda dashboard. Key uncertainties are reporting delay/revision in the DRC national series, detection completeness, absent current subnational source geography, stale Uganda data, unobserved origin--destination flows, and structural priors where specific corridor data are unavailable. These are probabilities of *observed* events and can differ from the chance of an importation not detected by the horizon.

## Self-check

`tmp/build_spillover_2026-08-18.py` generated 80 rows: 9 neighbours × 2 events × 4 horizons, plus 8 `ANY_NEIGHBOUR` rows. It checks the exact header, [0,1] bounds, cumulative monotonicity, `local_transmission <= imported_case`, Sunday horizon dates, and `max(p_i) <= ANY_NEIGHBOUR <= sum(p_i)` using output probabilities.
