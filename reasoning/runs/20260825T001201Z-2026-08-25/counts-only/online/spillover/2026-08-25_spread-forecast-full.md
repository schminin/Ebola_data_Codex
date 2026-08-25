# Four-week BDBV cross-border spillover forecast

**Forecast issue date:** 2026-08-25 (UTC)  
**Task/data setting:** `spillover`, online, counts-only  
**Frozen issue time / source commit:** 2026-08-25T00:24:36Z / `ba6be5703853bc3ad61de0b043758df6e326a461`  
**Forecast file:** `forecasts/spread/2026-08-25_full.csv`  
**Model and validation script:** `tmp/build_spillover_2026-08-25.py`

This is a population-level forecast of an **officially observed** Bundibugyo virus disease (BDBV) importation or of locally established onward transmission in an unaffected land-border neighbour. It does not forecast events in either source country.

## Frame, anchor, and horizons

Affected source countries are **DRC;Uganda**. The union of their land-border neighbours, removing those sources, is **Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya**. DRC and Uganda are excluded because they are sources, not targets. France and Germany (isolated medevac/import locations without land-border adjacency), and every other non-adjacent country, are excluded. This is a geographic reference set; geographic implications without current corridor evidence are explicitly labelled structural priors below.

The anchor is **2026-08-20**. The repository DRC metadata identifies 20 August as the newest shared primary-series endpoint: **5,375 cumulative confirmed cases, 2,557 cumulative confirmed deaths, and 1,167 recoveries**. The combined file's 21 August row is incomplete, and the 22 August fallback row contradicts the monotonically increasing confirmed-case series; neither is used for the anchor. Uganda's newest file endpoint is 28 July (20 cumulative confirmed cases), and is used only as stale containment/surveillance context. Sundays are the reporting-week ending convention:

| Horizon | Horizon date | Days from anchor |
|---|---|---:|
| +1 | 2026-08-30 | 10 |
| +2 | 2026-09-06 | 17 |
| +3 | 2026-09-13 | 24 |
| +4 | 2026-09-20 | 31 |

All probabilities are cumulative through the listed week ending.

## Evidence

### Frozen repository data

No online current-outbreak figure was used to replace, extend, or reconcile frozen source data.

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`: confirmed cases rose from 4,566 on 11 August to 5,375 on 20 August (+809 in nine days); the same validated endpoint has 2,557 deaths and 1,167 recoveries. The metadata identifies the underlying INRB-UMIE confirmed-case and confirmed-death CSVs, both ending 20 August: https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv and https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv (repository metadata checked in this frozen run, 25 August 2026).
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and metadata end on 28 July, with 20 cumulative confirmed cases, 15 imported and 5 local, and zero active contacts under follow-up. The metadata identifies https://evd-daily.health.go.ug/ (frozen dashboard snapshot, 28 July 2026). At 28 days old at issue, this is a weak downward signal about Uganda rather than evidence of no current risk.

### High-level public-health context

Only high-level population-health information was used. No operational biological, laboratory, or clinical material was used.

- WHO Disease Outbreak News, 16 May 2026 (revised 26 May), reports the initial Ituri focus, Ituri's commercial and migratory role, proximity to Uganda and South Sudan, and a realized DRC-to-Uganda importation: https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON602.
- WHO Rapid Risk Assessment v3, 9 June 2026, is the regional risk frame for geographical spread and adequacy of control capacity in DRC, Uganda, and adjoining countries: https://www.who.int/publications/m/item/who-rapid-risk-assessment-ebola-disease-caused-by-bundibugyo-virus--democratic-republic-of-the-congo--uganda-and-countries-with-land-borders-adjoining-countries-with-documented-bdbv-detection-v3.
- WHO Republic of the Congo update, 1 July 2026, describes high Kinshasa--Brazzaville movement and strengthened points-of-entry preparedness: https://www.afro.who.int/countries/congo/news/republic-congo-strengthens-ebola-preparedness-points-entry.
- WHO Tanzania update, 29 May 2026, identifies population movement, trade, and shared borders involving Tanzania, Uganda, and Burundi, alongside joint preparedness activities: https://www.afro.who.int/countries/united-republic-of-tanzania/news/tanzania-strengthens-cross-border-preparedness-against-ebola-through-regional-collaboration.
- WHO CAR cross-border consultation, 14 August 2026, documents a CAR--DRC--Republic of the Congo--South Sudan--Uganda preparedness and coordination frame: https://www.afro.who.int/countries/central-african-republic/news/central-african-republic-hosts-cross-border-consultation-risk-bundibugyo-virus-disease.

The 18 August reasoning and output under `reasoning/` and `prior_forecasts/` were reviewed solely to compare the forecast trajectory; no probability row was copied.

## Method and probability assessment

This is transparent structured probability elicitation, not a target-country case-count model. Continued DRC national growth supplies a shared exportation-pressure signal. The country schedules then weigh documented corridor evidence, closeness to the original eastern focus, realized DRC-to-Uganda importation, and preparedness/points-of-entry measures. Because the frozen series has no contemporaneous subnational origin-destination data, statements that use distance, border adjacency, or broad connectivity alone are **structural priors**. Readiness may reduce establishment while increasing observed detection, so it is not treated as a uniform reduction in `imported_case` probability.

`imported_case` means at least one officially confirmed BDBV case detected by each horizon. `local_transmission` means locally established sustained onward transmission (at least one onward generation) observed by that horizon; it is constrained at or below `imported_case`.

| Neighbour | Imported case (+1 / +2 / +3 / +4) | Local transmission (+1 / +2 / +3 / +4) | Driver assessment |
|---|---|---|---|
| Republic of the Congo | 0.11 / 0.18 / 0.25 / 0.31 | 0.04 / 0.08 / 0.11 / 0.15 | WHO identifies very high Kinshasa--Brazzaville movement and active preparedness, the strongest documented western corridor. Linkage from the northeastern origin to Kinshasa is a structural prior; preparedness moderates establishment. |
| Central African Republic | 0.04 / 0.08 / 0.12 / 0.16 | 0.01 / 0.03 / 0.04 / 0.06 | The August regional consultation supports exposure awareness and preparedness along shared borders. No current northern-border source geography is available; proximity and lower connectivity are structural priors. |
| South Sudan | 0.10 / 0.17 / 0.24 / 0.29 | 0.03 / 0.06 / 0.10 / 0.13 | Ituri's documented proximity and commercial/migratory connection to South Sudan give the strongest eastern exposure tier. Preparedness and absent current border-specific data are counterweights. |
| Rwanda | 0.09 / 0.16 / 0.22 / 0.27 | 0.03 / 0.06 / 0.09 / 0.12 | Shared borders with both sources and a realized Uganda importation support a high connectivity tier. The lack of a current Ituri--Rwanda corridor signal makes this ranking partly a structural prior. |
| Burundi | 0.07 / 0.12 / 0.18 / 0.22 | 0.02 / 0.04 / 0.07 / 0.09 | DRC adjacency plus the documented Tanzania--Uganda--Burundi movement/preparedness context support a middle tier. Exact exposure is a structural connectivity prior; joint preparedness constrains establishment. |
| Tanzania | 0.08 / 0.14 / 0.20 / 0.25 | 0.03 / 0.05 / 0.08 / 0.11 | WHO documents movement/trade and shared-border connections with Uganda and Burundi, alongside joint readiness. There is no current Tanzania-adjacent DRC source signal, so part of the ranking is a structural prior. |
| Zambia | 0.05 / 0.09 / 0.13 / 0.17 | 0.01 / 0.03 / 0.05 / 0.06 | Direct DRC adjacency prevents a near-zero risk, but the frozen data do not locate active transmission near Zambia. Distance and broad mobility are structural priors. |
| Angola | 0.03 / 0.05 / 0.08 / 0.11 | 0.01 / 0.02 / 0.03 / 0.04 | DRC adjacency warrants a nonzero estimate, but no Angola-specific corridor evidence is available. This is principally a structural geography/mobility prior. |
| Kenya | 0.04 / 0.07 / 0.10 / 0.14 | 0.01 / 0.02 / 0.03 / 0.04 | Uganda adjacency and regional transit connectivity support a low, nonzero risk. The 28 July Uganda endpoint is a weak downward signal; remaining differentiation is a structural prior. |

## ANY_NEIGHBOUR aggregate

For each event and horizon, `ANY_NEIGHBOUR` is computed before two-decimal formatting as `1 - product(1 - p_i)` across the nine neighbours. This is an approximate-independence summary only; a regional acceleration or shared reporting change would positively correlate risks.

| Event | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|
| imported_case | 0.47 | 0.68 | 0.82 | 0.89 |
| local_transmission | 0.18 | 0.33 | 0.46 | 0.57 |

## Leading indicators and uncertainty

Watch authoritative DRC releases for whether new cases continue to rise and for any newly reported geography; official cross-border alerts or neighbour detections; an updated Uganda dashboard; and public reporting on major mobility/displacement or points-of-entry conditions. Key uncertainties are reporting delay and revision in the DRC series, official-detection completeness, absence of current subnational source geography, stale Uganda data, unobserved origin-destination flows, and the structural priors used where country-specific corridor evidence is unavailable. These are probabilities of **observed** events and can differ from the probability of an importation that is not detected by the horizon.

## Self-check

`tmp/build_spillover_2026-08-25.py` generated 80 rows: 9 neighbours x 2 events x 4 horizons, plus 8 `ANY_NEIGHBOUR` rows. It checks the exact header, [0,1] bounds, cumulative monotonicity, Sunday horizon dates, `local_transmission <= imported_case`, and `max(p_i) <= ANY_NEIGHBOUR <= sum(p_i)` at each event/horizon using the emitted rounded aggregate probabilities.
