# Turning-point forecast — 25 August 2026

## Scope and frame

This offline, population-level forecast estimates the probability that the **reported** cases or deaths curve has a different regime at each weekly endpoint than at its anchor. It is a regime forecast, not a forecast of counts, burden, spillover, or ascertainment. Forecast date is **2026-08-25**; frozen issue time is `2026-08-25T00:24:36Z` and source commit is `ba6be5703853bc3ad61de0b043758df6e326a461`.

The included countries are **DRC** (active transmission) and **Uganda**, as explicitly scoped for this cross-border assessment. Uganda's Ministry of Health reporting records an end-of-outbreak declaration on 28 July, and the WHO material describes a 42-day monitoring window; it is consequently modelled as a quiescent cross-border surveillance chain, not as ongoing national growth. No other country is included. Single imported/recovered events without an ongoing national chain are excluded (including the prior imported South Kivu event described in the qualitative material).

The next Sunday week-ending snapshots after the forecast date are **30 August, 6 September, 13 September, and 20 September 2026**. Sunday is supported by the newest WHO/INSP situation-report history in `data/context-summaries/context_summary.json`, which includes Sunday report dates through 16 August. Each probability is for the net state at that endpoint: a path that changes and returns near the anchor is `plateau`, and the four endpoints are not cumulative event probabilities.

## Evidence read

- Numerical series and metadata: `data/processed/DRC_numerical_data_daily.csv`, `data/processed/DRC_numerical_data_daily_metadata.json`, `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`.
- Current qualitative material: `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, `data/pharma-summaries/pharma_summary.json`, plus `data/web_research/{acceptance,effectiveness,flexible,other_findings}_summary.json`. Only high-level population-health findings were used.
- Mobility context: `data/processed/README_bdbv2026_mobility_data.md` and the local `data/raw/bdbv2026_mobility_data/` inventory. The border passenger data are static means with an unknown observation window, so they are a nonzero exposure-context qualifier only, not a time-aligned forcing series.
- Prior calibration reference only: `reasoning/2026-08-18_turning-point-forecast.md` and `prior_forecasts/turning_points/2026-08-18.csv`. Their probabilities were not copied.

## Anchors and recent dynamics

### DRC

The latest coherent authoritative values are **5,375 cumulative confirmed cases and 2,557 cumulative confirmed deaths on 20 August 2026**. The metadata identifies that date as the latest source-series value. I exclude the later 21–22 August rows from the anchor: cases fall to `1` on 21 August and `2,642` on 22 August, while deaths are missing/revised downward, which cannot be read as daily epidemic dynamics. Earlier revisions (including 7 August) reinforce that caution.

**Cases: increasing, with a recent acceleration signal but material reporting noise.**

- 1–8 August addition: `4,209 - 3,748 = 461`.
- 8–15 August addition: `4,945 - 4,209 = 736`.
- Week-over-week addition ratio: `736 / 461 = 1.60`.
- 14-day cumulative growth, 6–20 August: `5,375 / 4,120 = 1.3046`.
- Growth rate: `r = ln(1.3046) / 14 = 0.0190 per day`.
- Doubling-time proxy: `ln(2) / 0.0190 = 36.5 days`.
- 14-day generation-time Rt proxy: `exp(0.0190 × 14) = 1.30`.

The reported curve is growing and the two weekly additions accelerate, but a single 7-day comparison can be affected by backlog and reclassification. The spread summary independently records active new health-zone detections through 21 August, including Mutwanga, and newly affected/re-affected zones in multiple provinces; this supports genuine continued expansion, while not resolving the reporting component of the numerical acceleration.

**Deaths: increasing, lagged, and revision-sensitive.**

- 1–8 August addition: `1,916 - 1,657 = 259`.
- 8–15 August addition: `2,325 - 1,916 = 409`.
- Week-over-week addition ratio: `409 / 259 = 1.58`.
- 15-day cumulative growth, 5–20 August: `2,557 / 1,850 = 1.3822`.
- Growth rate: `r = ln(1.3822) / 15 = 0.0215 per day`.
- Doubling-time proxy: `ln(2) / 0.0215 = 32.2 days`.
- 14-day generation-time reported-growth proxy: `exp(0.0215 × 14) = 1.35`.

Deaths are also rising in the reported data. They are interpreted more conservatively because they lag cases by roughly 1–3 weeks and are vulnerable to missing values, backfill, and cumulative revisions; at every matched horizon their `any_substantial_change` probability is held below the cases probability.

### Uganda

The latest available national snapshot is **20 cumulative confirmed cases and 2 cumulative deaths on 28 July 2026**. The same snapshot records 0 active contacts under follow-up and 18 recoveries. The case series remains at 20 from 21 June through 28 July; the repeated dated snapshot rows are not new incidence.

**Cases: reported quiescence.**

- Latest 7-day addition: `20 - 20 = 0`.
- Previous 7-day addition: `20 - 20 = 0`.
- 21 June–28 July ratio: `20 / 20 = 1.00`.
- Growth rate: `r = ln(1.00) / 37 = 0 per day`.
- Doubling-time descriptor: infinite/undefined for a flat reported cumulative series.
- 14-day reported-growth proxy: `exp(0 × 14) = 1.00`.

**Deaths: flat and sparse.**

- Latest observed interval: `2 - 2 = 0` deaths from 17 to 28 July.
- Growth rate: `r = ln(2 / 2) / 11 = 0 per day`; 14-day reported-growth proxy `= 1.00`.

The stale anchor, sustained DRC transmission, and static cross-border context mean a zero reacceleration probability would be overconfident. But the country-level series, zero active contacts, and declared end point make continued quiescence the clear modal regime; the small change tail is overwhelmingly reacceleration, not a prediction of cases or deaths.

## Forces, confounders, and probability assignment

For DRC, the upward forces are the positive recent addition ratios, active geographical extension in the spread summary, and current access/coverage constraints. The newest effectiveness summaries report difficult contact tracing among mobile artisanal miners, facility disruption in Kandoyi after vandalism, and response-capacity losses from attacks on volunteers and equipment in Ituri, Haut-Uélé, and North Kivu. These support continued growth and retain a reacceleration tail. The same record also includes limited new community outreach in Butembo and previously documented response scale-up; those are counterforces, but their near-term transmission effect is not established. A plateau or peak becomes more plausible with time, but there is no revision-stable evidence of one at the anchor.

The most important DRC confounder is reporting. The daily series contains a downward revision on 7 August, missing deaths, and post-anchor malformed fallback values; short lulls or jumps should not be interpreted as transmission turns without a stable sequence of weekly additions. Deaths have the additional lag and backfill uncertainty. Thus DRC case `any_substantial_change` is 0.24, 0.30, 0.35, and 0.40 at +1 to +4; deaths are 0.19, 0.25, 0.30, and 0.35.

For Uganda, the dated surveillance evidence favours continued quiescence, while the increasingly stale national series and DRC's persistent expansion provide residual uncertainty. The mobility README documents seven Uganda-facing points of entry and static mean passenger figures, but its unknown observation window prevents interpreting it as a current movement trend. Uganda case `any_substantial_change` is 0.10, 0.14, 0.18, and 0.22; death values are 0.06, 0.09, 0.12, and 0.15. These are endpoint regime probabilities, not forced monotonic cumulative risks.

## Leading indicators and uncertainty

- Revision-stable DRC weekly additions and reconciliation of the malformed 21–22 August rows.
- Whether recently reached DRC health zones keep contributing cases after reporting delay, versus one-off backlog or reclassification effects.
- Contact-list completeness and access conditions in affected areas, especially following the reported facility and responder disruptions.
- A sustained decline in DRC weekly additions after a full reporting cycle, which would distinguish a true peak-decline from a reporting lull.
- Uganda's next dated national surveillance update, especially any new local case or active-contact signal; a delayed report alone would not establish sustained renewed transmission.

## Self-check

Output: `forecasts/turning_points/2026-08-25.csv`.

- 80 rows total, 40 for each country; the header exactly matches the requested schema.
- At every country/metric/horizon, `continued_trend + any_substantial_change = 1.00` and `any_substantial_change = plateau + peak_decline + reacceleration`, to two decimals.
- All values are interior or bounded probabilities in `[0,1]`; cases and deaths are separate; death change probability never exceeds the case change probability at a matched horizon.
- The CSV classifies the net endpoint regime rather than counts, spillover, or under-ascertainment.
