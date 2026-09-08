# 2026-09-08 turning-point forecast — offline, counts-only

## Scope and evidence

This is a population-level forecast of the probability that the **reported curve shape** at a given endpoint has changed substantially from its current trajectory. It forecasts a regime classification, not case or death totals, spillover, reporting completeness, or intervention effects.

Forecast date: **2026-09-08**. Frozen issue time: `2026-09-08T00:39:10Z`; frozen source commit: `79d81d2ebb870673624d6aebb4733bad9988cfda`. I read only the following repository files:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`;
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`;
- the latest same-setting companion prior, `reasoning/2026-09-01_turning-point-forecast_v2.md`, and its paired prior output, `prior_forecasts/turning_points/2026-09-01.csv`, for calibration only. Neither was copied as the current forecast.

DRC and Uganda are included: the task frame identifies both as countries with active/ongoing transmission. Uganda's contained chain is included because its newest numerical snapshot still records 5 local cases alongside 15 imported cases, and the task does not state formal closure. No other country is included because no numerical series for another ongoing affected country is present in the repository. A single imported-and-recovered case would be excluded under the requested rule; no such separate country series was available here.

The DRC daily series contains weekend observations, including Saturday 2026-09-05; the requested horizon convention is Sunday reporting week-endings. The first four Sundays on or after 2026-09-08 are 2026-09-13, 2026-09-20, 2026-09-27, and 2026-10-04. Each is a point-in-time comparison of the net endpoint regime with the anchor, rather than a cumulative probability that a change has appeared by then.

| country | reliable joint anchor | reported cases | reported deaths | +1 / +2 / +3 / +4 lead days |
|---|---:|---:|---:|---:|
| DRC | 2026-09-05 | 6,604 | 3,175 | 8 / 15 / 22 / 29 |
| Uganda | 2026-07-28 | 20 | 2 | 47 / 54 / 61 / 68 |

## Method and reported-dynamics arithmetic

For a positive cumulative-count interval of `n` days, the descriptive reported-growth quantities are `r = ln(C_end / C_start) / n`, doubling time `= ln(2) / r`, and the 14-day Rt proxy `= exp(14r)`. They describe reported-count dynamics only. For a constant cumulative series, `r = ln(1)/n = 0`; a finite doubling/halving time and a finite Rt proxy are not applicable.

### DRC cases

Anchor: **6,604 reported cases on 2026-09-05**. Saturday-to-Saturday additions were `6,041 − 5,514 = 527` from 2026-08-22 to 2026-08-29 and `6,604 − 6,041 = 563` from 2026-08-29 to 2026-09-05. The latest/prior weekly-addition ratio is `563 / 527 = 1.07` (rounded): a modest one-week rise after the preceding slowdown.

Over the most recent 14 days, `6,604 / 5,514 = 1.1977`; therefore `r = ln(1.1977) / 14 = 0.1804 / 14 = 0.0129/day`, doubling time `= 0.6931 / 0.0129 = 53.8 days`, and 14-day Rt proxy `= exp(14 × 0.0129) = exp(0.1804) = 1.20`. In the preceding 14 days, `5,514 / 4,294 = 1.2841`; `r = ln(1.2841) / 14 = 0.2501 / 14 = 0.0179/day`, doubling time `= 38.8 days`, proxy `= 1.28`.

Read: reported cases are still growing but their two-week rate has decelerated appreciably. The small latest weekly rebound means the immediate trajectory remains continued slow growth; it keeps re-acceleration as an interior possibility and makes a confirmed peak or decline less likely at +1. With more time, plateau and peak/decline become more plausible, but endpoint probabilities are not constrained to increase because a temporary inflection may net back to the present growth regime.

### DRC deaths

Anchor: **3,175 reported deaths on 2026-09-05**. Saturday-to-Saturday additions were `2,911 − 2,642 = 269` from 2026-08-22 to 2026-08-29 and `3,175 − 2,911 = 264` from 2026-08-29 to 2026-09-05. The latest/prior ratio is `264 / 269 = 0.98` (rounded).

Over the latest 14 days, `3,175 / 2,642 = 1.2017`; hence `r = ln(1.2017) / 14 = 0.1838 / 14 = 0.0131/day`, doubling time `= 0.6931 / 0.0131 = 52.8 days`, and 14-day Rt proxy `= exp(14 × 0.0131) = exp(0.1838) = 1.20`. Over the preceding 14 days, `2,642 / 1,960 = 1.3480`; `r = ln(1.3480) / 14 = 0.2986 / 14 = 0.0213/day`, doubling time `= 32.5 days`, proxy `= 1.35`.

Read: reported deaths also remain on a positive but clearly slower reported-growth path, with the newest weekly addition only slightly lower. Deaths are expected to lag cases by roughly 1–3 weeks; consequently every death endpoint assigns a no-higher substantial-change probability than its paired case endpoint. A single modest decrease cannot establish a sustained decline.

### Uganda cases

Anchor: **20 reported cases on 2026-07-28**. The case series reached 20 on 2026-06-21, and every dated value from 2026-06-22 through 2026-07-28 records zero new reported cases. Across 37 days, `20 / 20 = 1.00`; therefore `r = ln(1.00) / 37 = 0/day`.

Read: the reported case series is quiescent. Continued trend means continued near-zero reporting; the principal substantial alternative is renewed sustained reported transmission (`reacceleration`). The 2026-07-28 numerical snapshot gives zero active contacts under follow-up and zero current admissions, supporting persistence. It also records 5 local cases, while the terminal date is six weeks before the forecast date, so a non-zero re-acceleration probability remains appropriate.

### Uganda deaths

Anchor: **2 reported deaths on 2026-07-28**. The numerical snapshots list 2 deaths on 2026-07-17, 2026-07-20, 2026-07-21, and 2026-07-28. Across the 11-day interval from 2026-07-17 to 2026-07-28, `2 / 2 = 1.00`; thus `r = ln(1.00) / 11 = 0/day`.

Read: reported deaths are likewise quiescent. Sparse snapshots and the case-to-death lag make a death-shape change less likely than the paired case-shape change at each endpoint. The small residual probability is chiefly re-acceleration rather than a new peak and decline in an already flat two-death series.

## Confounders, probability balance, and indicators

The DRC metadata labels the combined file `fallback_changed_output: true`, although it records directly populated primary daily case and death series ending 2026-09-05. I use those two terminal measures, but do not interpret one weekly movement as a transmission turning point: reporting cadence, revisions, or a cumulative-count backfill could mimic an inflection. There is no consistent in-repository time series for testing trends, reporting completeness, reporting delays, or death backfill, so no numerical correction was applied.

For DRC, the drop in two-week growth from cases 1.28 to 1.20 and deaths 1.35 to 1.20 shifts mass toward plateau/peak-decline at the later endpoints. The latest case increment's 1.07 ratio and continuing positive cumulative growth preserve continued trend as the most likely individual early endpoint regime, while reporting uncertainty and real heterogeneity retain a small re-acceleration tail. For Uganda, the long run of zeros and zero active contacts/admissions favor continued quiescence; the stale dashboard endpoint and recorded local cases are the chief reasons not to make re-acceleration probability negligible.

`any_substantial_change` is the sum of the mutually exclusive endpoint states `plateau`, `peak_decline`, and `reacceleration`. The event probabilities are not forced to be monotone because a temporary departure can have no net shape change at a later endpoint.

| country / metric | +1 | +2 | +3 | +4 | most likely endpoint regime |
|---|---:|---:|---:|---:|---|
| DRC cases | 0.38 | 0.47 | 0.51 | 0.49 | continued at +1/+2/+4; plateau/peak-decline split is the largest change component later |
| DRC deaths | 0.29 | 0.38 | 0.44 | 0.45 | continued trend |
| Uganda cases | 0.12 | 0.13 | 0.14 | 0.15 | continued quiescence |
| Uganda deaths | 0.06 | 0.07 | 0.08 | 0.08 | continued quiescence |

Leading indicators are two more internally consistent DRC weekly cumulative updates, whether the lower two-week growth persists, and whether revisions settle. For Uganda, the first post-2026-07-28 update and any non-zero local cases, active contacts, or admissions would be informative. Principal uncertainties are an apparent DRC turn caused by reporting artifacts and Uganda's prolonged dashboard right-truncation.

## Self-check

- The CSV has 80 data rows: 40 per country (`2 metrics × 5 events × 4 horizons`) and the requested header.
- At each country, metric, and horizon, `continued_trend + any_substantial_change = 1.00` and `any_substantial_change = plateau + peak_decline + reacceleration`, to two decimals.
- All probabilities lie in `[0,1]`; horizons are endpoint classifications and are not forced monotone.
- At every matched country/horizon, death `any_substantial_change` is no higher than case `any_substantial_change`.
