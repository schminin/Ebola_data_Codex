# 2026-09-01 turning-point forecast — offline, counts-only

## Scope, sources, and endpoint frame

This is a population-level forecast of the probability that the **reported curve shape** at an endpoint differs substantially from its anchor trajectory. It forecasts a regime classification, not case or death totals, spillover, under-ascertainment, or intervention effects.

Forecast date: **2026-09-01**. Frozen issue time: `2026-09-01T00:41:05Z`; frozen source commit: `fea3e23421d22c399e9c3d8f8cdb382975fb66c0`. I read only repository files:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`;
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`;
- the companion prior `reasoning/2026-08-25_turning-point-forecast.md` and `prior_forecasts/turning_points/2026-08-25.csv`, used only for prior framing and calibration, not copied as the current forecast.

DRC and Uganda are assessed: the task identifies them as the active/ongoing-transmission countries, and Uganda is retained because the repository’s final snapshot includes 5 local cases alongside 15 imported cases. No other country is included; the repository contains no numerical series for another ongoing affected country, and a single imported-and-recovered case would be excluded under the requested rule.

The newest DRC file date is Sunday 2026-08-30, which verifies Sunday week-ending snapshots (although its values are unusable fallback values). The next four Sundays on or after the 2026-09-01 forecast date are 2026-09-06, 2026-09-13, 2026-09-20, and 2026-09-27. Each is an endpoint comparison with the anchor trajectory, rather than a cumulative probability that a turn has occurred.

| country | reliable joint anchor | cases | deaths | +1 / +2 / +3 / +4 lead days |
|---|---:|---:|---:|---:|
| DRC | 2026-08-28 | 5,945 | 2,862 | 9 / 16 / 23 / 30 |
| Uganda | 2026-07-28 | 20 | 2 | 40 / 47 / 54 / 61 |

The DRC metadata identifies the primary case and death series as both ending on 2026-08-28, with 5,945 and 2,862 respectively. Uganda metadata identifies 2026-07-28 as the dashboard and case-series end; the numerical snapshot for that date gives 20 cases and 2 deaths.

## Method and reported-dynamics arithmetic

For a positive cumulative-count interval of `n` days, the descriptive reported-growth quantities are `r = ln(C_end / C_start) / n`, doubling time `= ln(2) / r`, and a 14-day Rt proxy `= exp(14r)`. They characterize reported counts only, not biological transmission. For zero growth, `r = ln(1)/n = 0`, with no finite doubling/halving time or finite proxy.

### DRC cases

Anchor: **5,945 on 2026-08-28**. Comparable seven-day additions were `5,458 - 4,945 = 513` from 2026-08-14 to 2026-08-21 and `5,945 - 5,458 = 487` from 2026-08-21 to 2026-08-28. The latest/prior weekly-addition ratio is `487 / 513 = 0.95`.

Over 14 days, `5,945 / 4,945 = 1.2022`; therefore `r = ln(1.2022) / 14 = 0.1841 / 14 = 0.0132/day`, doubling time `= 0.6931 / 0.0132 = 52.7 days`, and 14-day proxy `= exp(14 × 0.0132) = exp(0.1841) = 1.20`. In the preceding 14 days, `4,945 / 3,674 = 1.3454`; `r = ln(1.3454) / 14 = 0.2965 / 14 = 0.0212/day`, doubling time `= 32.7 days`, proxy `= 1.35`.

Read: cases are still growing, but clearly decelerating from the preceding two-week pace. That makes plateau and peak-then-decline more plausible than in the prior forecast, especially at +2 and +3. Growth remains positive and the weekly addition remains large, so continued growth is still material and the upward-change tail remains interior.

### DRC deaths

Anchor: **2,862 on 2026-08-28**. The last fully comparable weekly addition is `2,642 - 2,325 = 317` from 2026-08-15 to 2026-08-22. The subsequent complete interval is six days: `2,862 - 2,642 = 220`; standardized to seven days this is `220 / 6 × 7 = 257`. The standardized latest/prior ratio is `257 / 317 = 0.81`.

Across 13 days, `2,862 / 2,325 = 1.2310`; `r = ln(1.2310) / 13 = 0.2079 / 13 = 0.0160/day`, doubling time `= 0.6931 / 0.0160 = 43.3 days`, and proxy `= exp(14 × 0.0160) = exp(0.2239) = 1.25`. The preceding 15-day comparison is `2,325 / 1,621 = 1.4343`; `r = ln(1.4343) / 15 = 0.3606 / 15 = 0.0240/day`, doubling time `= 28.8 days`, proxy `= 1.40`.

Read: deaths are still growing but have decelerated more sharply in reported additions. They lag cases by approximately 1–3 weeks, so the probability of a death-shape change is held below the paired case probability at each same-date endpoint despite the visible slowing. A sustained death decline cannot be established from one shortened interval.

### Uganda cases

Anchor: **20 on 2026-07-28**. The series reached 20 on 2026-06-21 and each dated record from 2026-06-22 through 2026-07-28 has zero new cases. Over the 37 days from 2026-06-21 to 2026-07-28, `20 / 20 = 1.00`; `r = ln(1.00) / 37 = 0/day`.

Read: the reported chain is quiescent/plateaued. Continued trend therefore means continuing near-zero reporting; the material alternative is renewed sustained reporting (`reacceleration`). The 2026-07-28 numerical snapshot has zero active contacts under follow-up and zero current admissions, favouring continuation. Its 5 local cases and the long right-truncated period since the final dashboard date retain a small re-acceleration probability.

### Uganda deaths

Anchor: **2 on 2026-07-28**. The numerical snapshots report 2 deaths on 2026-07-17, 2026-07-20, 2026-07-21, and 2026-07-28. Over 11 days, `2 / 2 = 1.00`; `r = ln(1.00) / 11 = 0/day`.

Read: deaths are likewise quiescent. Sparse values and the same case-to-death lag warrant a lower endpoint change probability than for cases. Most residual change probability is re-acceleration, rather than an implausible newly visible peak-and-decline within a flat two-death series.

## Reporting artifacts, probability balance, and uncertainty

The DRC combined file has explicit `fallback_changed_output: true` metadata and several internally incompatible observations: case values of `1` on 2026-08-12 to 2026-08-14 and 2026-08-16, a reversed-looking 2026-08-23 entry (`2,680` cases and `4,655` deaths), and a 2026-08-30 fallback entry of `39` cases and `44` deaths. These entries are not used in anchors or trend arithmetic; the primary-series metadata makes 2026-08-28 the latest reliable joint point. Consequently, a one-update apparent DRC decline is likely a reporting/revision artifact unless corroborated by comparable subsequent weekly observations.

For DRC, the slowing in both weekly additions and two-week growth shifts probability toward plateau and peak-decline. Persisting positive growth, substantial weekly additions, and revision noise retain continued growth as the main +1 outcome and an interior re-acceleration tail. For Uganda, long zero sequences, zero active contacts, and zero admissions favour continued quiescence; the stale end date and recorded local cases preclude assigning zero change probability. The numerical repository sources contain no consistent series on reporting completeness, testing trend, or delay correction, so no numerical adjustment is made for them.

`any_substantial_change` is the sum of mutually exclusive `plateau`, `peak_decline`, and `reacceleration`, all understood as the net curve state at the stated endpoint. The endpoint probabilities intentionally need not be monotone.

| country / metric | +1 | +2 | +3 | +4 | most likely endpoint regime |
|---|---:|---:|---:|---:|---|
| DRC cases | 0.45 | 0.53 | 0.57 | 0.54 | continued at +1; peak/decline is the largest change component thereafter |
| DRC deaths | 0.32 | 0.42 | 0.49 | 0.49 | continued trend |
| Uganda cases | 0.12 | 0.11 | 0.12 | 0.13 | continued quiescence |
| Uganda deaths | 0.06 | 0.06 | 0.07 | 0.07 | continued quiescence |

Leading indicators are an internally consistent DRC weekly series after 2026-08-28, whether the lower weekly additions persist across two comparable windows, and whether revisions settle. For Uganda, the first post-2026-07-28 dashboard update and any non-zero local cases, contacts, or admissions would be informative. The key uncertainties are DRC reporting/backfill instability and Uganda’s prolonged right truncation.

## Self-check

- The CSV has 80 data rows: 40 per country (`2 metrics × 5 events × 4 horizons`) and the requested header.
- At each country, metric, and horizon, `continued_trend + any_substantial_change = 1.00`, and `any_substantial_change = plateau + peak_decline + reacceleration`, to two decimals.
- All values are interior probabilities in `[0,1]`; all four horizons are net endpoint classifications and are not forced monotonic.
- At every matched country/horizon, death `any_substantial_change` is lower than case `any_substantial_change`.
