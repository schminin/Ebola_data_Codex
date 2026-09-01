# Turning-point forecast — 2026-09-01

## Scope and interpretation

This is an offline, population-level forecast of the probability that the *reported* cases or deaths curve changes shape at a weekly endpoint. It forecasts regime probabilities, not future count levels, spillover probabilities, or under-ascertainment. Each horizon is a point-in-time comparison with the anchor trajectory; it is not a cumulative probability that a change has occurred by that time, so the four endpoint probabilities are not constrained to be monotonic.

The assessed countries are **DRC** and **Uganda**, as specified for the current outbreak scope. DRC has active, ongoing transmission. Uganda is retained as the specified cross-border country despite its 28 July Ministry of Health end-of-outbreak declaration in the summary evidence: its snapshot represents a quiescent baseline, so its pertinent substantial change is reacceleration. France and Germany are excluded: the prior summary evidence identifies only single imported/medically evacuated cases without reported local transmission, so they do not meet the country scope.

## Sources and weekly frame

Sources read, all from this repository:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json` — DRC national cumulative reported confirmed cases and deaths. The metadata identifies 28 August as the latest direct series date for both measures, with 5,945 cases and 2,862 deaths.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json` — Uganda reported case series and its 28 July snapshot (20 cases, 2 deaths).
- `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json` — high-level public-health context only. Recent entries document ongoing active health zones and new locations in DRC, surveillance/access limitations, and continuing prevention and response activities.
- `reasoning/2026-08-25_turning-point-forecast.md` and `prior_forecasts/turning_points/2026-08-25.csv` — prior forecast calibration only; no prior forecast values were copied.

The newest WHO weekly report referred to by the summary evidence is dated Sunday 16 August; the newer national report histories run through 30 August. Sunday is therefore the verified reporting week-ending. The four weekly endpoints on or after the 1 September issue date are 6, 13, 20, and 27 September 2026.

## Anchors and recent reported dynamics

### DRC

Anchor: **5,945 reported cumulative confirmed cases and 2,862 reported cumulative confirmed deaths on 2026-08-28**. The series metadata independently marks that date/value as the latest direct source for both fields. Later rows are not anchors: 29 August reports 2,911 cases/61 deaths and 30 August 39 cases/44 deaths, while the metadata flags them as fallback values. They reverse an established national cumulative series and are treated as malformed extraction artifacts.

Reported cases, using only clean cumulative observations:

- 4–11 August: `4,566 / 3,973 = 1.149`; `r = ln(1.149) / 7 = 0.0199/day`; doubling proxy `0.6931 / 0.0199 = 34.8 days`.
- 11–20 August: `5,375 / 4,566 = 1.177`; `r = ln(1.177) / 9 = 0.0181/day`; doubling proxy `0.6931 / 0.0181 = 38.3 days`.
- 20–28 August: `5,945 / 5,375 = 1.106`; `r = ln(1.106) / 8 = 0.0126/day`; doubling proxy `0.6931 / 0.0126 = 55.0 days`.
- Latest 14-day reporting-growth proxy: `exp(14 × 0.0126) = 1.19`. This is a reporting-growth proxy, not a directly estimated transmission Rt.

The latest daily-average increase is `(5,945 − 5,375) / 8 = 71.3` reported cases/day, compared with `(5,375 − 4,566) / 9 = 89.9` over the preceding clean span. The curve remains growing but is decelerating; it is not yet a confirmed plateau or decline.

Reported deaths:

- 4–11 August: `2,128 / 1,801 = 1.182`; `r = ln(1.182) / 7 = 0.0239/day`; doubling proxy `0.6931 / 0.0239 = 29.0 days`.
- 11–20 August: `2,557 / 2,128 = 1.202`; `r = ln(1.202) / 9 = 0.0205/day`; doubling proxy `0.6931 / 0.0205 = 33.8 days`.
- 20–28 August: `2,862 / 2,557 = 1.119`; `r = ln(1.119) / 8 = 0.0141/day`; doubling proxy `0.6931 / 0.0141 = 49.2 days`.
- Latest 14-day reporting-growth proxy: `exp(14 × 0.0141) = 1.22`, likewise not a directly estimated Rt.

The latest death increase is `(2,862 − 2,557) / 8 = 38.1` reported deaths/day, versus `(2,557 − 2,128) / 9 = 47.7` in the prior clean span. Death reporting is still rising and decelerating. Because deaths lag cases by about one to three weeks and recent death fields are intermittently missing, the probability of a death-regime change is kept below the corresponding case probability at every endpoint.

### Uganda

Anchor: **20 reported cumulative confirmed cases and 2 reported cumulative deaths on 2026-07-28**, the latest date in both Uganda processed outputs and their metadata. The case series reports zero new confirmed cases from 22 June through 28 July. The four latest snapshot rows (17, 20, 21, and 28 July) retain 20 cases and 2 deaths; active contacts and admissions are both zero on 28 July.

For 21–28 July:

- Cases: `20 / 20 = 1.000`; `r = ln(1.000) / 7 = 0/day`; no doubling or halving time applies.
- Deaths: `2 / 2 = 1.000`; `r = ln(1.000) / 7 = 0/day`; no doubling or halving time applies.

The reported trajectory is quiescent/flat. Thus `continued_trend` means sustained zero-incidence reporting, and the small change mass is concentrated in reacceleration rather than interpreting a near-zero chain as having a meaningful new plateau.

## Confounders and balance of evidence

For DRC, reporting artifacts are material. In addition to the malformed 29–30 August fallback values, case fields are `1` on 12–14 August and 16 August, the 7 August cumulative revision falls below 6 August, and deaths are missing on several recent dates (including 18 and 21 August). These inconsistencies, right truncation, and delayed death reporting can all mimic a rapid plateau, decline, or reacceleration. The apparent late-August collapse in the malformed rows is therefore a reporting artifact, not evidence of a true peak.

The decelerating clean growth and ongoing high-level prevention/response activity support growing plateau and peak-decline mass with lead time. Countervailing evidence is strong: the spread summary records active/new DRC health zones through 30 August, including recent locations in Bas-Uélé and North Kivu; the context summary records incomplete point-of-control reporting in Bas-Uélé, access constraints in Ituri, and limitations in response capacity; and the NPI summary documents activity still being intensified in newly affected locations. These conditions keep a non-trivial case reacceleration tail, especially at the first two endpoints. The death components shift toward a lagged plateau/decline, not early reacceleration.

For Uganda, the unchanged reported series, zero active contacts/admissions, and end-of-outbreak declaration strongly support continued quiescence. The retained interior reacceleration probability reflects the uncertainty of a cross-border surveillance context rather than a prediction of a particular importation event. There is no numerical evidence in the frozen Uganda series of renewed reported transmission.

## Regime probabilities

`any_substantial_change` is the sum of the three mutually exclusive endpoint regimes (`plateau`, `peak_decline`, and `reacceleration`) in the accompanying CSV.

| Country / metric | +1 (6 Sep) | +2 (13 Sep) | +3 (20 Sep) | +4 (27 Sep) |
| --- | ---: | ---: | ---: | ---: |
| DRC cases | 0.47 | 0.55 | 0.59 | 0.59 |
| DRC deaths | 0.36 | 0.44 | 0.49 | 0.53 |
| Uganda cases | 0.09 | 0.11 | 0.12 | 0.14 |
| Uganda deaths | 0.05 | 0.06 | 0.07 | 0.08 |

For DRC cases, plateau is the largest individual change regime at +1 through +3; by +4, plateau (0.25) and peak-decline (0.24) are nearly tied. This reflects deceleration but not a verified peak. DRC deaths remain more likely to continue their current increasing trajectory at +1 to +3; peak-decline becomes the largest death-change component at +4, consistent with lag. Uganda’s most likely regime at every horizon is continued quiescence, with the small change mass dominated by reacceleration.

## Leading indicators and uncertainty

Leading indicators are reconciled DRC weekly incidence after correction of the fallback defects; consecutive paired case/death updates; whether recent active health zones continue to report; the completeness of point-of-control surveillance; and persistence versus interruption of new geographic extension. For Uganda, the principal indicators are any first reported confirmed case after the 28 July flat series and any change to the declared status in a later surveillance snapshot.

Key uncertainties are source extraction failures, cumulative revisions, missing death fields, right truncation and delayed/backfilled reporting, incomplete surveillance in constrained areas, the lag from cases to deaths, and the difference between ongoing transmission and delayed detection. These forecasts classify the probability of the *reported curve’s shape* at each endpoint; they do not estimate future count levels, spillover, or under-ascertainment.

## Self-check

- The CSV has 80 data rows: 40 each for DRC and Uganda (two metrics × five events × four horizons), and its header matches the requested schema.
- At each country/metric/horizon, `continued_trend + any_substantial_change = 1.00`; and `any_substantial_change = plateau + peak_decline + reacceleration` exactly to two decimals.
- All probabilities are interior values in `[0, 1]`; horizons are endpoint classifications, with no cumulative-event interpretation.
- At every matched horizon, the death `any_substantial_change` probability is no higher than the case probability: DRC `0.36/0.47`, `0.44/0.55`, `0.49/0.59`, `0.53/0.59`; Uganda `0.05/0.09`, `0.06/0.11`, `0.07/0.12`, `0.08/0.14`.
