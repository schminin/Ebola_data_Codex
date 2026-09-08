# Turning-point forecast — 2026-09-08

## Scope and definition

This offline, population-level product estimates the probability that the *reported* cases or deaths curve has a different regime at each specified weekly endpoint than at its anchor. It forecasts a curve-shape classification, not future count levels, spillover, or under-ascertainment. `continued_trend`, `reacceleration`, `plateau`, and `peak_decline` are mutually exclusive endpoint states. Thus, `any_substantial_change` is their non-continuation sum; it is not a cumulative probability and is not required to increase by horizon.

The assessed countries are **DRC** and **Uganda**, as required for the current affected-country scope. DRC has ongoing reported transmission. Uganda is retained because the frozen country series and accompanying summaries describe a contained chain in an end-of-outbreak process, not an explicitly closed country record. Germany and France are excluded: the spread summary describes them as single imported/medically evacuated or recovered cases, not local ongoing chains.

## Sources and frame

Read repository sources were:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json` (the latest target-field row is 2026-09-05, 6,604 cases and 3,175 deaths);
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json` (latest processed snapshot 2026-07-28; 20 cases, while the paired snapshot gives 2 deaths);
- `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json` for high-level surveillance, geographic-spread, response, and data-quality context; and
- `reasoning/2026-09-01_turning-point-forecast_v2.md` and `prior_forecasts/turning_points/2026-09-01.csv` as prior calibration material only. Neither forecast values nor its anchor were copied.

The newest INSP situation-report entries are for reporting day 2026-09-05, published 2026-09-06. WHO weekly entries in the context history use Sunday dates. Therefore the next four Sunday week endings on or after the 2026-09-08 forecast date are 2026-09-13, 2026-09-20, 2026-09-27, and 2026-10-04.

## Anchors and recent reported dynamics

### DRC

Anchor: **6,604 cumulative reported confirmed cases and 3,175 cumulative reported confirmed deaths on 2026-09-05**. The directly sourced target fields are monotone at the end of the series. The metadata says fallbacks affected other fields, so they are not used to infer the target trend.

Cases remain in growth, with the prior broad deceleration no longer clearly continuing in the most recent daily increments:

- 23–30 August: `6,100 / 5,584 = 1.092`; mean reported increase `(6,100 − 5,584) / 7 = 73.7` cases/day.
- 30 August–5 September: `6,604 / 6,100 = 1.083`; mean reported increase `(6,604 − 6,100) / 6 = 84.0` cases/day. This is a six-day rather than seven-day interval, so it is compared as a daily rate, not a raw weekly total.
- Latest 10 days, 26 August–5 September: `6,604 / 5,794 = 1.140`; `r = ln(1.140) / 10 = 0.0131/day`; doubling-time proxy `0.693 / 0.0131 = 52.9 days`.
- Latest 14 days, 22 August–5 September: `6,604 / 5,514 = 1.198`; `r14 = ln(1.198) / 14 = 0.0129/day`; 14-day reporting-growth (Rt-style) proxy `exp(14 × 0.0129) = 1.20`.

The case curve is therefore **still growing, with a modest recent re-acceleration in reported daily additions after earlier deceleration**, rather than an established plateau or decline. The proxy is a reporting-growth proxy, not an estimated transmission Rt.

Deaths remain in growth but show a slightly softer latest rate:

- 23–30 August: `2,950 / 2,680 = 1.101`; mean reported increase `(2,950 − 2,680) / 7 = 38.6` deaths/day.
- 30 August–5 September: `3,175 / 2,950 = 1.076`; mean reported increase `(3,175 − 2,950) / 6 = 37.5` deaths/day.
- Latest 10 days, 26 August–5 September: `3,175 / 2,786 = 1.140`; `r = ln(1.140) / 10 = 0.0131/day`; doubling-time proxy `0.693 / 0.0131 = 52.9 days`.
- Latest 14 days, 22 August–5 September: `3,175 / 2,642 = 1.202`; `r14 = ln(1.202) / 14 = 0.0131/day`; 14-day reporting-growth proxy `exp(14 × 0.0131) = 1.20`.

The death curve is **growing but weakly decelerating over the most recent paired intervals**. Because reported deaths lag cases by roughly one to three weeks, each matched death `any_substantial_change` probability is below its case counterpart.

### Uganda

Anchor: **20 cumulative reported confirmed cases and 2 cumulative reported deaths on 2026-07-28**. The case series records zero new confirmed cases from 22 June through 28 July. The latest snapshot (28 July) retains 20 cases, 2 deaths, zero active contacts, and zero current admissions. Some qualitative WHO/Africa CDC history records 21 cumulative Uganda cases; this conflicts with the frozen processed numerical series. The numerical series is the specified country anchor, so the forecast uses 20 and does not combine the two totals.

- Cases, 14–28 July: `20 / 20 = 1.000`; `r = ln(1.000) / 14 = 0/day`; the 14-day reporting-growth proxy is `exp(14 × 0) = 1.00`; no doubling/halving time applies.
- Deaths, paired 17–28 July snapshot: `2 / 2 = 1.000`; `r = ln(1.000) / 11 = 0/day`; no doubling/halving time applies. A complete 14-day death series is unavailable, so the unchanged paired snapshot is used only as a zero-growth reporting read.

Uganda is **quiescent/flat**. Its qualitative summaries say all identified contacts had completed follow-up, no contacts remained under active monitoring, and the country had entered the 42-day countdown after the last patient left care. On this baseline, a substantial change is chiefly renewed sustained reported transmission (`reacceleration`); the small plateau/decline components preserve endpoint and reporting uncertainty.

## Forces, artifacts, and probability balance

For DRC, the upward side is substantial: the spread summary records continued active health-zone transmission through 4–5 September, including Kayna newly affected on 4 September and new recent cases in multiple North Kivu and Tshopo locations. The context summary reports constrained treatment, referral, infection-prevention and surveillance capacity, including only 18 of 60 expected IPC rings opened in Ituri on 5 September, and low reporting completeness in some provinces. These support the early reacceleration tail and make a true plateau less certain.

Downward forces are also present. The NPI summary records continuing safe and dignified burials, contact/ring activities, decontamination, triage and community prevention activities, although coverage is incomplete. This balance keeps `continued_trend` as the largest individual DRC endpoint regime while giving plateau and peak-decline progressively more weight with lead time. The apparent short-interval case acceleration could partly be a reporting pattern: cumulative revisions, delayed/backfilled confirmations or deaths, right truncation, variable alert reporting and incomplete surveillance can imitate a change in curve shape. It is therefore not treated as proof of a biological/transmission shift.

For Uganda, the long flat processed series and zero current admissions/contacts favor continuation. Cross-border proximity and the stale Uganda numerical anchor justify an interior reacceleration tail, but the frozen data contain no new reported Uganda case or death signal. The low Uganda probabilities do not represent a spillover forecast.

## Endpoint probabilities

`any_substantial_change` by country/metric is:

| Country / metric | +1 (13 Sep) | +2 (20 Sep) | +3 (27 Sep) | +4 (4 Oct) |
| --- | ---: | ---: | ---: | ---: |
| DRC cases | 0.38 | 0.43 | 0.46 | 0.49 |
| DRC deaths | 0.27 | 0.32 | 0.38 | 0.43 |
| Uganda cases | 0.08 | 0.10 | 0.12 | 0.14 |
| Uganda deaths | 0.04 | 0.05 | 0.07 | 0.09 |

The full probabilities are in `forecasts/turning_points/2026-09-08.csv`. For DRC cases, the largest change component at +1 is reacceleration (0.20), reflecting current expansion and the elevated latest daily reporting rate; farther out, plateau and peak-decline receive more mass. For deaths, continued growth is most likely at every horizon, with slower movement to plateau/decline because of the lag. For Uganda, continued quiescence is most likely throughout.

## Leading indicators and uncertainties

Leading indicators are reconciled DRC weekly increments, whether new health zones continue to be reported, changed coverage of alert investigation and IPC rings, and whether later death additions are backfilled. For Uganda, they are any new reported confirmed case, change in the numerical dashboard snapshot, or an explicit country-status update. Main uncertainties are reporting delay and revision, right truncation, uneven surveillance/access, incomplete response coverage, the stale Uganda feed, and the case-to-death lag.

## Self-check

- The CSV has 80 data rows: 40 for each country (2 metrics × 5 events × 4 horizons), with the required header.
- At every country/metric/horizon, `continued_trend + any_substantial_change = 1.00`, and `any_substantial_change = plateau + peak_decline + reacceleration`, to two decimals.
- All probabilities are in `[0,1]`. They are endpoint regime probabilities, not cumulative-event probabilities.
- Death change probabilities do not exceed the matched case probabilities: DRC `0.27≤0.38`, `0.32≤0.43`, `0.38≤0.46`, `0.43≤0.49`; Uganda `0.04≤0.08`, `0.05≤0.10`, `0.07≤0.12`, `0.09≤0.14`.
