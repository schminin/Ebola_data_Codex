# 2026-09-15 turning-point forecast — offline, counts-only

## Scope and evidence

This is a population-level forecast of the probability that the **reported curve shape** at each endpoint has changed substantially from its anchor trajectory. It forecasts a regime classification, not case or death totals, spillover, reporting completeness, or intervention effects.

Forecast date: **2026-09-15**. Frozen issue time: `2026-09-15T00:49:06Z`; frozen source commit: `5f29e89228320ed3229b0a017fb1fe86389ee8e5`. I read only these repository files:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`;
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`;
- the immediately preceding same-setting offline counts-only companion, `reasoning/2026-09-08_turning-point-forecast.md`, and `prior_forecasts/turning_points/2026-09-08.csv`, for calibration only. Neither was copied into this forecast.

DRC and Uganda are included because the task frame identifies both as countries with active or ongoing transmission. Uganda's contained-but-not-formally-closed chain remains in scope: its latest snapshot records 5 local cases as well as 15 imported cases. No other country has a numerical series for an ongoing affected-country chain in this repository. A country represented only by a single imported-and-recovered case would be excluded; no such separate series is present.

The DRC series has a Saturday 2026-09-12 terminal observation and contains weekend observations; the requested reporting-week convention is Sunday. The first four Sundays on or after 2026-09-15 are 2026-09-20, 2026-09-27, 2026-10-04, and 2026-10-11. Each `+k` is an endpoint comparison with the anchor, not a cumulative probability that a change has occurred by then.

| country | joint reliable anchor | reported cases | reported deaths | +1 / +2 / +3 / +4 lead days |
|---|---:|---:|---:|---:|
| DRC | 2026-09-12 | 7,200 | 3,475 | 8 / 15 / 22 / 29 |
| Uganda | 2026-07-28 | 20 | 2 | 54 / 61 / 68 / 75 |

## Method and reported-dynamics arithmetic

For a positive cumulative-count interval of `n` days, the descriptive reported-growth calculations are `r = ln(C_end / C_start) / n`, doubling time `= ln(2) / r`, and 14-day Rt proxy `= exp(14r)`. They describe reported counts only. A constant cumulative series has `r = ln(1)/n = 0`; finite doubling/halving time and a finite Rt proxy are not applicable.

### DRC cases

Anchor: **7,200 reported cases on 2026-09-12**. Saturday-to-Saturday additions were `5,514 − 4,945 = 569` (2026-08-15 to 2026-08-22), `6,041 − 5,514 = 527` (to 2026-08-29), `6,604 − 6,041 = 563` (to 2026-09-05), and `7,200 − 6,604 = 596` (to 2026-09-12). Latest/prior weekly ratios are `563 / 527 = 1.07` and `596 / 563 = 1.06` (rounded): a second modest weekly rise after the 8/22–8/29 dip.

Over the latest 14 days, `7,200 / 6,041 = 1.1919`; `r = ln(1.1919) / 14 = 0.1755 / 14 = 0.0125/day`, doubling time `= 0.6931 / 0.0125 = 55.3 days`, and 14-day Rt proxy `= exp(14 × 0.0125) = exp(0.1755) = 1.19`. Over the preceding 14 days, `6,041 / 4,945 = 1.2216`; `r = ln(1.2216) / 14 = 0.2002 / 14 = 0.0143/day`, doubling time `= 0.6931 / 0.0143 = 48.5 days`, and proxy `= 1.22`.

Read: cases remain on a positive reported-growth path, but the fortnightly rate has decelerated from 1.22 to 1.19. The last two weekly increments moved upward, so continued slow growth is the most likely near-endpoint state; it also preserves an interior re-acceleration tail. A plateau or clear peak-and-decline becomes more plausible at longer lead times, but not dominant on the data alone.

### DRC deaths

Anchor: **3,475 reported deaths on 2026-09-12**. Saturday-to-Saturday additions were `2,642 − 2,325 = 317`, `2,911 − 2,642 = 269`, `3,175 − 2,911 = 264`, and `3,475 − 3,175 = 300` over the same successive weekly intervals. Latest/prior weekly ratios are `264 / 269 = 0.98` and `300 / 264 = 1.14` (rounded), an apparent latest rebound after two lower weekly additions.

Over the latest 14 days, `3,475 / 2,911 = 1.1937`; `r = ln(1.1937) / 14 = 0.1771 / 14 = 0.0126/day`, doubling time `= 0.6931 / 0.0126 = 54.8 days`, and 14-day Rt proxy `= exp(0.1771) = 1.19`. Over the preceding 14 days, `2,911 / 2,325 = 1.2520`; `r = ln(1.2520) / 14 = 0.2249 / 14 = 0.0161/day`, doubling time `= 0.6931 / 0.0161 = 43.2 days`, and proxy `= 1.25`.

Read: deaths retain positive reported growth but decelerated over matched fortnights. The one-week apparent rebound is insufficient to classify acceleration, particularly for a lagged metric. Deaths are treated as lagging cases by roughly 1–3 weeks, so their endpoint probability of a substantial change is no higher than the paired case probability at every horizon.

### Uganda cases

Anchor: **20 reported cases on 2026-07-28**. The case series reached 20 on 2026-06-21, and every dated row from 2026-06-22 through 2026-07-28 records zero new confirmed cases. Across 37 days, `20 / 20 = 1.00`; hence `r = ln(1.00) / 37 = 0/day`.

Read: reported cases are quiescent. Continued trend means continued near-zero reporting, while the principal substantial alternative is renewed sustained reported transmission (`reacceleration`). The terminal 2026-07-28 snapshot records zero active contacts under follow-up and zero current admissions. It also records 5 local cases, and the dashboard endpoint is 49 days before the forecast date; these facts retain a material, but minority, re-acceleration probability.

### Uganda deaths

Anchor: **2 reported deaths on 2026-07-28**. The numerical snapshots give 2 deaths on 2026-07-17, 2026-07-20, 2026-07-21, and 2026-07-28. Across the 11 days from 2026-07-17 to 2026-07-28, `2 / 2 = 1.00`; thus `r = ln(1.00) / 11 = 0/day`.

Read: deaths are also quiescent. Sparse snapshots and the case-to-death lag make a death-shape change less likely than a case-shape change at each corresponding endpoint. The small residual change probability is mainly re-acceleration rather than a new peak and decline in an already flat two-death series.

## Confounders, probability balance, and indicators

The DRC metadata identifies the 2026-09-12 terminal case and death values as an INSP fallback/report-derived observation, while the listed primary daily source ends 2026-09-10. I use the newer, directly populated terminal counts because they are the most recent joint series values, but do not interpret the single-week rise as proof of a transmission regime change. Daily reporting cadence, cumulative revisions, or a delayed/backfilled report could mimic either an inflection or acceleration. The DRC file has no contemporaneous, complete testing or reporting-delay series; no numerical correction was made. The Uganda metadata explicitly calls its dashboard current only through 2026-07-28, so the major uncertainty is right-truncation rather than evidence of a new pattern.

For DRC, slower matched-fortnight growth moves probability toward plateau and peak-decline at longer endpoints, while the latest weekly increases and positive growth preserve continued slow growth as the modal regime. The one-week death increase is balanced against its lag and the lower 14-day rate. For Uganda, the extended zero run and zero active contacts/admissions favour continued quiescence; staleness of the last update and the recorded local component support a non-negligible re-acceleration tail. `any_substantial_change` is the mutually exclusive sum of `plateau`, `peak_decline`, and `reacceleration`; no probability is forced to be monotone because an endpoint can net back to the anchor regime.

| country / metric | +1 | +2 | +3 | +4 | most likely endpoint regime |
|---|---:|---:|---:|---:|---|
| DRC cases | 0.34 | 0.43 | 0.47 | 0.47 | continued trend |
| DRC deaths | 0.28 | 0.35 | 0.41 | 0.42 | continued trend |
| Uganda cases | 0.15 | 0.16 | 0.17 | 0.18 | continued quiescence |
| Uganda deaths | 0.07 | 0.08 | 0.09 | 0.10 | continued quiescence |

The leading DRC indicators are two further internally consistent weekly cumulative updates, persistence or reversal of the lower matched-fortnight growth, and the absence of revisions around the 2026-09-12 report-derived point. For Uganda, a first post-2026-07-28 update and any non-zero local cases, active contacts, or admissions would be decisive. Key uncertainties are a DRC apparent turn caused by reporting artifacts and Uganda's prolonged right-truncation.

## Self-check

- The CSV has 80 data rows: 40 per country (`2 metrics × 5 events × 4 horizons`) and the requested header.
- At each country, metric, and horizon, `continued_trend + any_substantial_change = 1.00` and `any_substantial_change = plateau + peak_decline + reacceleration`, to two decimal places.
- Every probability is in `[0,1]`. Horizons are endpoint classifications and are not constrained to be monotonic.
- At each matched country/horizon, death `any_substantial_change` is no higher than the corresponding case probability.
