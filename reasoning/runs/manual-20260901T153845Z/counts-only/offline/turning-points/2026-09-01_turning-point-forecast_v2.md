# 2026-09-01 turning-point forecast — offline, counts-only

## Scope, sources, and endpoint frame

This is a population-level forecast of the probability that the **reported curve shape** at an endpoint differs substantially from the anchor trajectory. It forecasts a regime classification, not reported case or death totals, spillover, under-ascertainment, or intervention effects.

Forecast date: **2026-09-01**. Frozen issue time: `2026-09-01T16:01:42Z`; frozen source commit: `db1d6c81512cfb49f3f95bc5558c64430c33bd41`. I used repository data only:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`;
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`;
- the mounted same-setting prior `reasoning/2026-09-01_turning-point-forecast.md` and `prior_forecasts/turning_points/2026-09-01.csv`, consulted only as an earlier forecast for calibration and not copied.

DRC and Uganda are included because the task defines them as currently active/ongoing-transmission countries. Uganda remains included because its newest numerical snapshot records 5 local cases as well as 15 imported cases; its chain is contained but not formally closed in the task frame. No additional country is included: the repository supplies no numerical series for another ongoing affected country. A single imported-and-recovered case, if present, would be excluded under the requested rule.

The DRC newest date is Sunday 2026-08-30, confirming Sunday reporting week endings. The first four Sundays on or after the forecast date are 2026-09-06, 2026-09-13, 2026-09-20, and 2026-09-27. Each horizon is a point-in-time net regime comparison with the anchor, not a cumulative chance that a turning point has occurred.

| country | reliable joint anchor | reported cases | reported deaths | +1 / +2 / +3 / +4 lead days |
|---|---:|---:|---:|---:|
| DRC | 2026-08-30 | 6,100 | 2,950 | 7 / 14 / 21 / 28 |
| Uganda | 2026-07-28 | 20 | 2 | 40 / 47 / 54 / 61 |

## Method and reported-dynamics arithmetic

For a positive cumulative-count interval of `n` days, the descriptive reported-growth quantities are `r = ln(C_end / C_start) / n`, doubling time `= ln(2) / r`, and the 14-day Rt proxy `= exp(14r)`. They describe reported-count dynamics only. When reported cumulative count is unchanged, `r = ln(1)/n = 0`; a finite doubling/halving time and a finite proxy are not applicable.

### DRC cases

Anchor: **6,100 on 2026-08-30**. Weekly additions were `5,584 - 5,021 = 563` from 2026-08-16 to 2026-08-23 and `6,100 - 5,584 = 516` from 2026-08-23 to 2026-08-30. The latest/prior weekly-addition ratio is `516 / 563 = 0.92`.

Over 14 days, `6,100 / 5,021 = 1.2149`; therefore `r = ln(1.2149) / 14 = 0.1947 / 14 = 0.0139/day`, doubling time `= 0.6931 / 0.0139 = 49.9 days`, and 14-day Rt proxy `= exp(14 × 0.0139) = exp(0.1947) = 1.21`. In the preceding 14 days, `5,021 / 3,802 = 1.3206`; `r = ln(1.3206) / 14 = 0.2781 / 14 = 0.0199/day`, doubling time `= 34.9 days`, proxy `= 1.32`.

Read: reported cases continue to grow but are decelerating. A plateau or a clear peak followed by decline is increasingly plausible after +1, while positive growth and still-large weekly additions retain continued growth as a substantial possibility. Re-acceleration remains a small, interior tail.

### DRC deaths

Anchor: **2,950 on 2026-08-30**. Weekly additions were `2,680 - 2,378 = 302` from 2026-08-16 to 2026-08-23 and `2,950 - 2,680 = 270` from 2026-08-23 to 2026-08-30. The latest/prior weekly-addition ratio is `270 / 302 = 0.89`.

Over 14 days, `2,950 / 2,378 = 1.2405`; therefore `r = ln(1.2405) / 14 = 0.2155 / 14 = 0.0154/day`, doubling time `= 0.6931 / 0.0154 = 45.0 days`, and 14-day Rt proxy `= exp(14 × 0.0154) = exp(0.2155) = 1.24`. In the preceding 14 days, `2,378 / 1,707 = 1.3931`; `r = ln(1.3931) / 14 = 0.3315 / 14 = 0.0237/day`, doubling time `= 29.3 days`, proxy `= 1.39`.

Read: reported deaths also continue to grow and have decelerated more strongly in weekly additions. Because deaths lag cases by about 1–3 weeks, their probability of a regime change is held below the paired case probability at every endpoint. One lower weekly addition is not enough to identify a sustained death decline.

### Uganda cases

Anchor: **20 on 2026-07-28**. The case series reached 20 on 2026-06-21 and every dated value from 2026-06-22 through 2026-07-28 records zero new reported cases. Across 37 days, `20 / 20 = 1.00`; hence `r = ln(1.00) / 37 = 0/day`.

Read: the reported case chain is quiescent. Continued trend means continued near-zero reporting; the principal substantial alternative is renewed sustained reporting (`reacceleration`). The 2026-07-28 numerical snapshot records zero active contacts under follow-up and zero current admissions, favouring persistence, but 5 recorded local cases and a stale terminal date retain an interior re-acceleration probability.

### Uganda deaths

Anchor: **2 on 2026-07-28**. The numerical snapshots give 2 deaths on 2026-07-17, 2026-07-20, 2026-07-21, and 2026-07-28. Across the 11 days from 2026-07-17 to 2026-07-28, `2 / 2 = 1.00`; hence `r = ln(1.00) / 11 = 0/day`.

Read: reported deaths are likewise quiescent. Sparse snapshots and the expected case-to-death lag make an endpoint death-shape change less likely than the paired case-shape change. The small residual probability is chiefly re-acceleration, not a newly observable peak and decline in an already flat two-death series.

## Reporting artifacts, probability balance, and uncertainty

The DRC metadata flags `fallback_changed_output: true`, but the terminal case and death values are present in their separately listed primary daily feeds and both end on 2026-08-30. The anchor therefore retains those directly reported series. The flag and missing values in ancillary columns nevertheless mean that a one-week apparent turn in cumulative reporting could reflect reporting cadence, revision, or backfill rather than a transmission-regime change; a peak/decline should be corroborated by comparable subsequent weekly observations.

For DRC, the declining weekly additions and lower two-week growth shift probability toward plateau and peak-decline. Continued positive growth and the relatively short observation of slowing support continued trend as the largest single +1 outcome, while reporting noise and real heterogeneity retain small re-acceleration probability. For Uganda, the long zero run, zero active contacts, and zero admissions favour continued quiescence; dashboard right-truncation and the recorded local cases prevent a zero probability of a new reported acceleration. The available numerical inputs do not contain a consistent reporting-completeness, testing-trend, reporting-delay, or death-backfill time series, so no numerical correction is applied.

`any_substantial_change` is the sum of the mutually exclusive endpoint states `plateau`, `peak_decline`, and `reacceleration`. The probabilities are not forced to be monotone because a temporary departure can net to the anchor regime by a later endpoint.

| country / metric | +1 | +2 | +3 | +4 | most likely endpoint regime |
|---|---:|---:|---:|---:|---|
| DRC cases | 0.43 | 0.51 | 0.56 | 0.53 | continued at +1; peak/decline is the largest change component at +3/+4 |
| DRC deaths | 0.31 | 0.40 | 0.47 | 0.48 | continued trend |
| Uganda cases | 0.12 | 0.11 | 0.12 | 0.13 | continued quiescence |
| Uganda deaths | 0.06 | 0.06 | 0.07 | 0.07 | continued quiescence |

Leading indicators are two more internally consistent DRC weekly cumulative updates, persistence of lower weekly additions, and whether revisions settle. For Uganda, the first post-2026-07-28 dashboard update and any non-zero local cases, active contacts, or admissions would be informative. Main uncertainties are whether DRC softening is a reporting artifact and Uganda's prolonged dashboard right truncation.

## Self-check

- The CSV has 80 data rows: 40 per country (`2 metrics × 5 events × 4 horizons`) and the requested header.
- At every country, metric, and horizon, `continued_trend + any_substantial_change = 1.00` and `any_substantial_change = plateau + peak_decline + reacceleration`, to two decimals.
- All values lie in `[0,1]`; horizons are endpoint classifications and are not forced monotone.
- At every matched country/horizon, death `any_substantial_change` is no higher than case `any_substantial_change`.
