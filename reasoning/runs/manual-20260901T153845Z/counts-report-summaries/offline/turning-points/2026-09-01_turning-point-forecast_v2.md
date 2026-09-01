# Turning-point forecast — 2026-09-01

## Scope and interpretation

This is an offline, population-level forecast of the probability that the *reported* cases or deaths curve changes shape at a weekly endpoint. It forecasts regime probabilities, not future count levels, spillover probabilities, or under-ascertainment. The four horizons are point-in-time comparisons with the current anchor trajectory; they are not cumulative probabilities that a change has emerged by that horizon, so they are not required to be monotone.

The countries assessed are **DRC** and **Uganda**. DRC has ongoing reported transmission. Uganda is retained as the explicitly in-scope cross-border affected country; its latest processed series is quiescent and the context summaries describe an end-of-outbreak process. A contained chain is retained for this task. No single imported, medically evacuated, or recovered case in another country is included; such cases do not meet the active/ongoing-country scope.

## Repository sources and weekly frame

Sources read from this repository:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json` for DRC national cumulative reported confirmed cases and deaths. The metadata identifies 2026-08-30 as the latest series date, with 6,100 cases and 2,950 deaths.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json` for Uganda's reported case series and dashboard snapshot. The metadata identifies 2026-07-28 as the latest snapshot, with 20 cases and 2 deaths.
- `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json` for high-level surveillance, geographic spread, prevention/response, and health-system context. Only population-health findings were used.
- `reasoning/2026-09-01_turning-point-forecast.md` and `prior_forecasts/turning_points/2026-09-01.csv` were read as prior calibration material. Their values were not copied; the DRC anchor was updated to the newer processed row.

The repository's situation-report history includes the latest DRC reporting day of 2026-08-30, with the corresponding INSP report dated 2026-08-31. The WHO weekly situation-report evidence in the context summaries is dated to a Sunday (2026-08-16), supporting Sunday week-ending endpoints. From the 2026-09-01 issue date, the four endpoints are 2026-09-06, 2026-09-13, 2026-09-20, and 2026-09-27.

## Anchors and arithmetic

### DRC

Anchor: **6,100 cumulative reported confirmed cases and 2,950 cumulative reported confirmed deaths on 2026-08-30**. The target case and death fields are monotone in the latest rows. The metadata notes fallback processing for other fields and the daily series has a late-July date gap; these are reasons to avoid interpreting any single daily increment as a transmission turn.

Cases are still growing but decelerating:

- 16–23 August: `5,584 / 5,021 = 1.112`; 7-day average increase `(5,584 − 5,021) / 7 = 80.4` reported cases/day.
- 23–30 August: `6,100 / 5,584 = 1.092`; 7-day average increase `(6,100 − 5,584) / 7 = 73.7` reported cases/day.
- Over the latest 10-day window present in the series, 20–30 August: `6,100 / 5,375 = 1.135`; `r = ln(1.135) / 10 = 0.0127/day`; doubling-time proxy `0.693 / 0.0127 = 54.6 days`.
- Over the latest 14-day window, 16–30 August: `6,100 / 5,021 = 1.215`; `r14 = ln(1.215) / 14 = 0.0139/day`; the 14-day generation-time reporting-growth proxy is `exp(14 × 0.0139) = 1.21`. This is a reporting-growth proxy, not a directly estimated transmission Rt.

Deaths are also rising but decelerating:

- 16–23 August: `2,680 / 2,378 = 1.127`; 7-day average increase `(2,680 − 2,378) / 7 = 43.1` reported deaths/day.
- 23–30 August: `2,950 / 2,680 = 1.101`; 7-day average increase `(2,950 − 2,680) / 7 = 38.6` reported deaths/day.
- Over 20–30 August: `2,950 / 2,557 = 1.154`; `r = ln(1.154) / 10 = 0.0143/day`; doubling-time proxy `0.693 / 0.0143 = 48.5 days`.
- Over 16–30 August: `2,950 / 2,378 = 1.241`; `r14 = ln(1.241) / 14 = 0.0154/day`; the 14-day generation-time reporting-growth proxy is `exp(14 × 0.0154) = 1.24`.

The case and death reads are therefore **decelerating growth**, not a confirmed plateau or decline. Deaths are interpreted with the requested approximately one-to-three-week lag relative to cases. Accordingly, the death probability of a regime change is no higher than the matched case probability at any endpoint.

### Uganda

Anchor: **20 cumulative reported confirmed cases and 2 cumulative reported deaths on 2026-07-28**. The Uganda case series reports zero new confirmed cases from 2026-06-22 through 2026-07-28. The latest numerical snapshot rows (17, 20, 21, and 28 July) retain 20 cases and 2 deaths; active contacts and current admissions are zero in the latest snapshot.

Cases are flat over the latest 14-day case-series interval: `20 / 20 = 1.000` for 14–28 July; `r = ln(1.000) / 14 = 0/day`; no doubling or halving time applies; the 14-day reporting-growth proxy is `exp(14 × 0) = 1.00`.

Deaths are flat over the latest paired snapshot interval: `2 / 2 = 1.000` for 17–28 July (11 days); `r = ln(1.000) / 11 = 0/day`; no doubling or halving time applies. The constant snapshot is treated as a zero-growth reporting proxy at the approximately 14-day generation-time scale, while noting that a complete 14-day death series is not present in the processed snapshot.

The Uganda baseline is therefore **quiescent/flat**. For this baseline, `continued_trend` means continued zero-incidence reporting. Any substantial change is assigned mainly to `reacceleration`; the small plateau and peak-decline components preserve interior uncertainty around sparse reporting and endpoint classification rather than indicating current incidence.

## Confounders and balance of evidence

For DRC, the latest processed cumulative series supports a real deceleration in the reported curve, but reporting artifacts remain material. The late-July date gap, fallback processing, cumulative revisions elsewhere in the series, right truncation, and delayed or backfilled death reporting can all create an apparent turn. The two latest target-field increments are therefore used only in the paired weekly comparison, not as evidence of a sudden daily regime shift.

The upward forces are ongoing active transmission and geographic extension in the spread summary, including affected DRC health zones with confirmed cases reported as recently as 2026-08-30. The context summaries also document incomplete point-of-control reporting in Bas-Uele, an untested body after security intervention, constrained access, treatment-capacity strain, and limited referral capacity. These uncertainties support a non-trivial reacceleration tail and reduce confidence that apparent flattening is fully observed. The downward forces are the falling week-over-week growth ratios and continued prevention, safe-burial, decontamination, surveillance, and response activity documented in the high-level NPI and pharma summaries. Net balance: plateau and peak-decline mass increase with lead time, while continued growth remains the largest single regime at each DRC endpoint.

For Uganda, the flat case series, unchanged 20/2 snapshot, zero active contacts/admissions, and context evidence of an end-of-outbreak process strongly support continued quiescence. Cross-border surveillance uncertainty leaves a small interior reacceleration probability, but there is no numerical evidence in the frozen Uganda series of renewed reported transmission.

## Regime probabilities

The accompanying CSV is `forecasts/turning_points/2026-09-01.csv`. `any_substantial_change` equals `plateau + peak_decline + reacceleration` at every endpoint.

| Country / metric | +1 (6 Sep) | +2 (13 Sep) | +3 (20 Sep) | +4 (27 Sep) |
| --- | ---: | ---: | ---: | ---: |
| DRC cases | 0.44 | 0.52 | 0.57 | 0.60 |
| DRC deaths | 0.33 | 0.40 | 0.46 | 0.52 |
| Uganda cases | 0.09 | 0.11 | 0.13 | 0.16 |
| Uganda deaths | 0.05 | 0.06 | 0.08 | 0.10 |

For DRC cases, `continued_trend` is the most likely individual regime at all four endpoints, but the aggregate probability of a substantial shape change rises to 0.60 by +4, split mainly between plateau and peak-decline with a persistent reacceleration tail. DRC deaths have lower change probabilities because of lag and reporting delay; continued trend is most likely individually, with peak-decline becoming the largest change component at +4. For Uganda, continued quiescence is the most likely regime throughout, and the small change probability is dominated by reacceleration.

## Leading indicators and key uncertainties

Leading indicators are: successive reconciled DRC weekly case and death increments; persistence or reversal of the declining week-over-week ratios; whether recently affected DRC zones continue to report; point-of-control reporting completeness; interruptions or new geographic extension; and evidence of death backfill. For Uganda, the principal indicators are any new confirmed case after the flat 28 July series, any change in the latest dashboard snapshot, and any later status update.

Key uncertainties are reporting completeness, cumulative revisions, missing or delayed fields, the late-July date gap, right truncation, incomplete surveillance in insecure areas, delayed death reporting, and the lag from cases to deaths. These forecasts classify the probability of a *reported curve's shape change* at each endpoint; they do not estimate future count levels, spillover, or under-ascertainment.

## Self-check

- The CSV contains 80 data rows: 40 for DRC and 40 for Uganda (two metrics × five events × four horizons), with the requested header.
- At every country/metric/horizon, `continued_trend + any_substantial_change = 1.00` and `any_substantial_change = plateau + peak_decline + reacceleration` to two decimals.
- All probabilities are in `[0, 1]` and use two decimal places. Each horizon is an endpoint comparison; no cumulative-event monotonicity constraint was imposed.
- Death `any_substantial_change` is no higher than cases at matched horizons: DRC `0.33/0.44`, `0.40/0.52`, `0.46/0.57`, `0.52/0.60`; Uganda `0.05/0.09`, `0.06/0.11`, `0.08/0.13`, `0.10/0.16`.
