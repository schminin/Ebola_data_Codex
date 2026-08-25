# BDBV cross-border spillover forecast — 25 August 2026

## Scope and definitions

This is an offline, counts-only population-level forecast of the probability that a **neighbouring country** officially detects at least one confirmed BDBV case (`imported_case`), or establishes sustained local transmission with at least one onward generation (`local_transmission`), by each weekly Sunday endpoint. It does not forecast either source country.

Source countries are **DRC** and **Uganda**, as specified in the task. The land-neighbour union, excluding those two source countries, is: Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya. France and Germany are excluded because they are not land neighbours; the two sources are excluded because they are origins, not forecast targets.

## Evidence read

| File read | Latest usable observation | Population-level finding used |
|---|---:|---|
| `data/processed/DRC_numerical_data_daily.csv` | 2026-08-21 | 5,458 cumulative confirmed cases and 1,182 cumulative recoveries. The previous complete multi-metric entry (2026-08-20) recorded 5,375 confirmed cases, 2,557 deaths, 1,167 recoveries, and 737 suspected cases in isolation. |
| `data/processed/DRC_numerical_data_daily_metadata.json` | 2026-08-21 | Identifies report 99 as the provenance of the 21 August fallback fields. The 22 August fallback records 2,642 confirmed cases and 2,065 deaths, which is internally incoherent (deaths cannot exceed confirmed cases), so it was not used. |
| `data/processed/uganda/numerical_data_uganda_cases.csv` | 2026-07-28 | 20 cumulative confirmed cases; zero new confirmed cases on every dated row from 22 June through 28 July. |
| `data/processed/uganda/numerical_data_uganda_numerical_values.csv` | 2026-07-28 | Snapshot also records 15 imported and 5 local cases, and 0 active contacts under follow-up. |
| `data/processed/uganda/numerical_data_uganda_metadata.json` | 2026-07-28 | Confirms that the Uganda dashboard/case series is only current through 28 July; this reporting delay is explicitly retained as uncertainty. |
| `prior_forecasts/spread/2026-08-12.csv` | 2026-08-12 forecast | Used only as an earlier model-solution calibration comparator. It is not treated as epidemiological evidence and no probabilities were copied. |

No `reasoning/<date>_spread-forecast.md` prior companion file was present. No repository file supplied active-transmission geography, cross-border movement/trade/mining/displacement corridors, point-of-entry controls, preparedness, reporting completeness, or WHO regional-risk assessment. I did not infer any such facts from outside the repository.

## Anchor and horizons

**Anchor date: 2026-08-21.** Anchor value: DRC cumulative confirmed cases = **5,458**. This is the latest reliable affected-country observation: it is consistent with the preceding DRC series and provenance metadata. Uganda remains a source country by task definition, but its last available evidence is 24 days before the anchor (28 days before the forecast date), so its current contribution is uncertain and weaker than DRC's documented continuing increase.

Forecast date is 2026-08-25. The requested Sunday reporting-week endpoints are 2026-08-30, 2026-09-06, 2026-09-13, and 2026-09-20: respectively 9, 16, 23, and 30 days after the anchor. Probabilities are cumulative through each endpoint.

## Assessment and probability assignment

The DRC confirmed total increased from 4,945 (15 August) to 5,458 (21 August), a rise of 513 over six days. That documented persistence raises the baseline chance of cross-border detection. Conversely, Uganda's available case series has no new confirmation after 21 June, although the 28 July endpoint is stale; this moderates but does not eliminate its source contribution. Local-transmission probabilities are set below importation probabilities because an onward generation requires a detected/undetected importation plus subsequent establishment.

Country differentiation is an explicit **structural/calibration prior**, not an observed mobility or control finding: the earlier 12 August model solution informed a differentiated starting ranking, but all current probabilities were re-estimated against the newer DRC growth and stale Uganda signal. Higher ranks (Rwanda, Tanzania, South Sudan) represent a deliberately cautious prior for dual-source-border exposure; Burundi is a middle rank; Kenya, Republic of the Congo, Zambia, Central African Republic, and Angola receive progressively lower structural exposure/detection priors. The repository does not support a claim about any country's actual corridor volume, border porosity, controls, preparedness, or reporting sensitivity.

| Neighbour | Structural-prior assessment | +4 imported | +4 local |
|---|---|---:|---:|
| Rwanda | Highest dual-source-border calibration tier | 0.34 | 0.17 |
| Tanzania | Second dual-source-border calibration tier | 0.31 | 0.15 |
| South Sudan | Third dual-source-border calibration tier | 0.29 | 0.14 |
| Burundi | Middle structural exposure tier | 0.26 | 0.12 |
| Kenya | Uganda-linked, lower tier given stale inactive Uganda series | 0.21 | 0.08 |
| Republic of the Congo | Lower DRC-linked structural tier | 0.19 | 0.08 |
| Zambia | Lower DRC-linked structural tier | 0.14 | 0.06 |
| Central African Republic | Lower DRC-linked structural tier | 0.13 | 0.05 |
| Angola | Lowest DRC-linked structural tier | 0.10 | 0.04 |

## Aggregate calculation

For each event and horizon, `ANY_NEIGHBOUR` uses the requested approximate-independence calculation, \(1-\prod_i(1-p_i)\). A regional surge may correlate country risks, so this is a transparent aggregation convention rather than a claim of true independence.

Manual arithmetic (products rounded only for display):

| Event | +1 product / aggregate | +2 product / aggregate | +3 product / aggregate | +4 product / aggregate |
|---|---|---|---|---|
| imported_case | 0.5297 → 0.4703 → **0.47** | 0.3196 → 0.6804 → **0.68** | 0.1798 → 0.8202 → **0.82** | 0.1031 → 0.8969 → **0.90** |
| local_transmission | 0.7914 → 0.2086 → **0.21** | 0.6284 → 0.3716 → **0.37** | 0.5009 → 0.4991 → **0.50** | 0.3874 → 0.6126 → **0.61** |

For example, +4 imported is calculated from the nine published probabilities as: \(1-(0.66×0.69×0.71×0.74×0.79×0.81×0.86×0.87×0.90)=1-0.1031=0.8969\), reported as 0.90. The other products use the same per-country values in the CSV.

## Leading indicators and uncertainties

Watch: (1) a fresh Uganda case-series update, particularly whether the long run of zeros persists; (2) DRC confirmed-case growth and the return of complete mortality/isolation fields; and (3) any repository-provided, population-level update on geographic spread or officially reported neighbour detections. The principal uncertainty is that the available data are counts-only and Uganda is 28 days stale at its own last observation; country-specific connectivity, controls, preparedness, detection completeness, and WHO regional risk are absent. The forecast should therefore be read as a calibrated structural-risk scenario conditioned on observed continuing DRC growth, not as evidence that any named corridor or border-control condition exists.

## Self-check

- CSV has the exact requested header and 80 data rows: 8 rows for each of nine neighbours plus 8 aggregate rows.
- All probabilities are in [0,1], shown to two decimal places, and non-decreasing across +1 to +4.
- Every local-transmission probability is less than or equal to its matching imported-case probability.
- At each event/horizon the aggregate is at least the largest individual probability and no greater than their sum (including before two-decimal reporting).
