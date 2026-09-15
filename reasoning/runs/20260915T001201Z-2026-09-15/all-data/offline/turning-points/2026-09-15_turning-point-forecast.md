# Turning-point forecast — 15 September 2026

## Scope and interpretation

This offline, population-level forecast estimates the probability that the **reported** cases or deaths curve is in a different regime at each weekly endpoint than at its country-specific anchor. It is a curve-shape classification, not a forecast of case or death counts, spillover, reporting completeness, or under-ascertainment. The forecast date is `2026-09-15`; the frozen issue time is `2026-09-15T00:49:06Z`, the source commit is `5f29e89228320ed3229b0a017fb1fe86389ee8e5`, and the task is offline.

The countries assessed are **DRC** and **Uganda**. DRC has ongoing reported transmission. Uganda remains in scope as a contained-but-not-formally-closed cross-border chain; its old flat snapshot is treated as a quiescent surveillance baseline, not as evidence that risk is zero. No additional country is included: isolated imported or recovered cases are excluded under the task scope.

The latest situation-report index contains an INSP report for the 12 September reporting day, and the weekly reporting convention is Sunday. Thus the four point-in-time endpoints on or after the forecast date are 20 September, 27 September, 4 October, and 11 October 2026. They are endpoint comparisons with the current anchor; probabilities are not cumulative probabilities of a turn having appeared by that week, and no monotonicity constraint was imposed.

## Sources and safe-use filter

I read the following repository sources:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`;
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`;
- the latest entries in `data/context-summaries/`, `data/spread-summaries/`, `data/npi-summaries/`, and `data/pharma-summaries/`, including INSP and WHO/Africa CDC high-level surveillance, spread, response, and reporting-quality findings through 12–13 September;
- `data/web_research/acceptance_summary.json`, `data/web_research/effectiveness_summary.json`, `data/web_research/other_findings_summary.json`, and `data/web_research/flexible_summary.json` for high-level population-health context;
- `data/processed/README_bdbv2026_mobility_data.md` and the cross-border movement README/data under `data/raw/bdbv2026_mobility_data/`;
- the prior `reasoning/2026-09-08_turning-point-forecast.md` and `prior_forecasts/turning_points/2026-09-08.csv` only as calibration comparators.

Only surveillance counts, curve shape, response continuity, community acceptance, reporting quality, and static population-mobility context were used. Operational biological, clinical, diagnostic, laboratory, and protocol-like material was not retrieved, transformed, or used.

## Anchors and hand-derived dynamics

### DRC

The anchor is **12 September 2026: 7,200 cumulative reported confirmed cases and 3,475 cumulative reported confirmed deaths**. These values are the last row of `DRC_numerical_data_daily.csv` and are also recorded in the metadata fallback block for INSP report `2026-09-12_INSP_report.pdf`. The metadata notes that non-target columns were unavailable on this edge; the target case and death values are present, so the anchor is usable with extra right-edge caution.

Case additions from the daily cumulative series, using matching seven-day dates, are:

- 15–22 August: `5,514 − 4,945 = 569`;
- 22–29 August: `6,041 − 5,514 = 527`, with addition ratio `527/569 = 0.93`;
- 29 August–5 September: `6,604 − 6,041 = 563`, with addition ratio `563/527 = 1.07`;
- 5–12 September: `7,200 − 6,604 = 596`, with addition ratio `596/563 = 1.06`.

The latest cumulative weekly ratios are `6,604/6,041 = 1.093` and `7,200/6,604 = 1.090`; relative growth is therefore slightly slower, even though absolute weekly additions have risen for the last two comparable windows. Over 14 days, `7,200/6,041 = 1.191`; using `r = ln(1.191)/14`, `r ≈ 0.0125/day`, the doubling-time proxy is `ln(2)/0.0125 ≈ 55 days`, and the task-specified 14-day generation-time proxy is `exp(0.0125 × 14) ≈ 1.19`. The reported case curve is best read as **steady positive growth with a modest absolute-addition rebound**, not as a confirmed peak or marked reacceleration.

Death additions over matching seven-day dates are:

- 15–22 August: `2,642 − 2,325 = 317`;
- 22–29 August: `2,911 − 2,642 = 269`, with addition ratio `269/317 = 0.85`;
- 29 August–5 September: `3,175 − 2,911 = 264`, with addition ratio `264/269 = 0.98`;
- 5–12 September: `3,475 − 3,175 = 300`, with addition ratio `300/264 = 1.14`.

The 14-day death ratio is `3,475/2,911 = 1.194`; `r = ln(1.194)/14 ≈ 0.0127/day`, the doubling-time proxy is approximately `55 days`, and the corresponding 14-day proxy is approximately `1.19`. Deaths remain reported as increasing, but their latest rebound is less interpretable as a contemporaneous transmission change because deaths lag cases and are exposed to backfill and harmonisation. The death read is therefore **increasing but revision-prone, with no confirmed peak**.

The DRC leads from the 12 September anchor are `+1=8`, `+2=15`, `+3=22`, and `+4=29` days.

### Uganda

The latest Uganda numerical snapshot is **28 July 2026: 20 cumulative reported confirmed cases and 2 cumulative reported deaths**. The metadata confirms that the case series ends on 28 July; the numerical-values file has the same case and death values on 28 July.

For cases, the case series has `20 − 20 = 0` additions from 14 July to 28 July; the ratio is `20/20 = 1.00`, `r = ln(1.00)/14 = 0/day`, the doubling/halving time is undefined for a flat series, and the 14-day proxy is `1.00`. For deaths, the available dated snapshots give `2 − 2 = 0` from 17 July to 28 July over 11 days, ratio `2/2 = 1.00`, and `r = 0/day`.

Uganda is therefore **quiescent/flat in the observed reported series**, but the observation gap is the dominant uncertainty. The leads from 28 July to the four endpoints are `+1=54`, `+2=61`, `+3=68`, and `+4=75` days. Because this is a near-zero chain, renewed sustained transmission is the salient substantial-change regime; a flat endpoint is classified as `continued_trend`, not as a new plateau.

## Evidence balance and confounders

For DRC, upward or continued-growth forces are the still-positive cumulative growth proxy, confirmed cases continuing to appear in active health zones through 12 September, a newly affected Sud Ubangi province on 10 September, persistent community resistance/refusal signals, and uneven contact follow-up and point-of-entry reporting. The latest context summary reports national contact follow-up below the operational threshold on 9 September and suboptimal performance in several provinces on 11–12 September. It also reports response strain in North Kivu and incomplete ascertainment of some alerts and community deaths. These findings support mass on `continued_trend` and a non-trivial `reacceleration` tail.

Downward or stabilising forces are ongoing surveillance, contact listing around the new Sud Ubangi case, recent screening/triage and IPC/community-support activities reported in the NPI summaries, and the slight slowing in the cumulative weekly growth ratio. These support `plateau` above `peak_decline`, because a near-term levelling is more plausible than a clearly established sustained decline while the reported case curve is still growing.

The main confounders are the INSP right-edge fallback for missing non-target fields, continuous DHIS2 cleaning and harmonisation, uneven contact and point-of-entry reporting, possible delayed confirmation, and death backfill. The reported case addition rebound may partly reflect reporting cadence rather than a transmission change; the death rebound is especially vulnerable to lag/backfill. The earlier apparent slowing should therefore not be treated as proof of a biological peak, and no strong peak-decline assignment is made.

For Uganda, the flat case and death series and completed follow-up in the last numerical snapshot support `continued_trend` (continued quiescence). The long gap since 28 July prevents a high-confidence claim that the chain is still flat. The static cross-border extract reports seven mapped points of entry, 4,357 mean daily passengers, and 30,500 mean weekly passengers; because these are unevenly observed static means rather than a current time series, they justify only a small non-zero `reacceleration` tail. They do not establish new Ugandan transmission and are not used as a time-varying forcing variable. The apparent Ugandan plateau is therefore a stale-reporting limitation, not a demonstrated endpoint state.

## Probability assignment

Each vector below is `(continued_trend, any_substantial_change, plateau, peak_decline, reacceleration)`. The values are endpoint probabilities, rounded to two decimals. Death `any_substantial_change` is no greater than the matched case probability at every horizon, as required by the case-to-death lag and reporting uncertainty.

| country | metric | +1 | +2 | +3 | +4 |
|---|---|---|---|---|---|
| DRC | cases | (0.74, 0.26, 0.12, 0.04, 0.10) | (0.68, 0.32, 0.16, 0.05, 0.11) | (0.64, 0.36, 0.17, 0.07, 0.12) | (0.60, 0.40, 0.18, 0.09, 0.13) |
| DRC | deaths | (0.80, 0.20, 0.09, 0.04, 0.07) | (0.75, 0.25, 0.11, 0.06, 0.08) | (0.70, 0.30, 0.13, 0.08, 0.09) | (0.65, 0.35, 0.15, 0.09, 0.11) |
| Uganda | cases | (0.83, 0.17, 0.02, 0.01, 0.14) | (0.80, 0.20, 0.02, 0.01, 0.17) | (0.77, 0.23, 0.03, 0.01, 0.19) | (0.74, 0.26, 0.03, 0.02, 0.21) |
| Uganda | deaths | (0.91, 0.09, 0.01, 0.01, 0.07) | (0.88, 0.12, 0.01, 0.01, 0.10) | (0.85, 0.15, 0.02, 0.01, 0.12) | (0.82, 0.18, 0.02, 0.02, 0.14) |

For DRC, the most likely state at every endpoint is `continued_trend`, with the reported upward trajectory making `plateau` the leading substantial-change subtype and `peak_decline` lower. For Uganda, `continued_trend` means continued quiescence; if a substantial change occurs, it is overwhelmingly assigned to `reacceleration`, with only small interior mass on the other shape classes. These are not cumulative turn probabilities, so their values should be read separately at each endpoint.

## Leading indicators and uncertainties

The most useful leading indicators are a revision-stable DRC weekly addition series; whether recent cases in newly affected and already active zones continue after reporting delay; a sustained fall across multiple matched windows that separates true peak-decline from a reporting lull; contact follow-up and alert completeness by province; response continuity and community acceptance; and any newly dated Uganda surveillance update. The largest uncertainties are the DRC right-edge reconciliation and death backfill, the gap between listed-contact follow-up and true contact coverage, uneven reporting from affected provinces and points of entry, and the stale Uganda anchor.

## Output and self-check

The output is `forecasts/turning_points/2026-09-15.csv`, with 80 data rows: 40 per country, covering two metrics, five events, and four endpoints. At every country/metric/horizon, `continued_trend + any_substantial_change = 1.00` and `any_substantial_change = plateau + peak_decline + reacceleration`; all values are within `[0,1]` and have two decimal places. The output is a reported-curve regime forecast, not a count-level, spillover, reporting-completeness, or under-ascertainment forecast.
