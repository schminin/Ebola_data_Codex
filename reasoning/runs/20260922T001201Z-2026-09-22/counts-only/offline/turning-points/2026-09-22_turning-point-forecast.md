# 2026-09-22 turning-point forecast — offline, counts-only

## Scope and evidence

This is a population-level forecast of the probability that the **reported curve shape** at each horizon endpoint has changed substantially from its anchor trajectory. It forecasts a regime classification, not case or death totals, spillover, reporting completeness, or intervention effects.

Forecast date: **2026-09-22**. Frozen issue time: `2026-09-22T00:29:23Z`; frozen source commit: `5d8c5f60beb980063a5fc21c652e4582461adfe0`. I read only repository material:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`;
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`;
- the prior same-setting offline counts-only companion, `reasoning/2026-09-15_turning-point-forecast.md`, and `prior_forecasts/turning_points/2026-09-15.csv`, for comparison and calibration only. Their probability estimates were not copied.

DRC and Uganda are included because the task frame identifies both as currently affected countries with active or ongoing transmission. Uganda's contained-but-not-formally-closed chain remains in scope: the latest numerical snapshot records 5 local cases as well as 15 imported cases. No other country has a numerical series for an ongoing affected-country chain in this repository. A country represented only by a single imported-and-recovered case would be excluded; no separate such country series is present.

The latest joint DRC observation is Saturday 2026-09-19 and the Uganda endpoint is Tuesday 2026-07-28. The DRC series demonstrates the requested Sunday reporting-week convention through its weekend observations. The first four Sundays on or after 2026-09-22 are 2026-09-27, 2026-10-04, 2026-10-11, and 2026-10-18. Each `+k` is an endpoint comparison with the anchor, not a cumulative probability that change has occurred by then.

| country | reliable anchor | reported cases | reported deaths | +1 / +2 / +3 / +4 lead days |
|---|---:|---:|---:|---:|
| DRC | 2026-09-19 | 7,672 | 3,699 | 8 / 15 / 22 / 29 |
| Uganda | 2026-07-28 | 20 | 2 | 61 / 68 / 75 / 82 |

## Method and reported-dynamics arithmetic

For a positive cumulative-count interval of `n` days, the descriptive reported-growth calculations are `r = ln(C_end / C_start) / n`, doubling time `= ln(2) / r`, and the 14-day Rt proxy `= exp(14r)`. They describe reported counts only. A constant cumulative series has `r = ln(1)/n = 0`; finite doubling/halving time and a finite Rt proxy are not applicable.

### DRC cases

Anchor: **7,672 reported cases on 2026-09-19**. Saturday-to-Saturday additions were `5,514 − 4,945 = 569` (2026-08-15 to 2026-08-22), `6,041 − 5,514 = 527`, `6,604 − 6,041 = 563`, `7,200 − 6,604 = 596`, and `7,672 − 7,200 = 472` (to 2026-09-19). The last three weekly-increment ratios are `563 / 527 = 1.07`, `596 / 563 = 1.06`, and `472 / 596 = 0.79` (rounded): after two modest rises, the most recent increment is lower.

Over the latest 14 days, `7,672 / 6,604 = 1.1617`; `r = ln(1.1617) / 14 = 0.1499 / 14 = 0.0107/day`, doubling time `= 0.6931 / 0.0107 = 64.8 days`, and 14-day Rt proxy `= exp(14 × 0.0107) = exp(0.1499) = 1.16`. Over the preceding matched 14 days, `6,604 / 5,514 = 1.1977`; `r = ln(1.1977) / 14 = 0.1804 / 14 = 0.0129/day`, doubling time `= 0.6931 / 0.0129 = 53.8 days`, and proxy `= 1.20`.

Read: cases remain on positive reported growth but have decelerated over matched fortnights; the most recent weekly increment also declines. Continued slow growth remains the modal near-term endpoint, while plateau and peak-decline become more plausible at longer lead times. The positive current growth retains a small re-acceleration tail.

### DRC deaths

Anchor: **3,699 reported deaths on 2026-09-19**. Saturday-to-Saturday additions were `2,642 − 2,325 = 317`, `2,911 − 2,642 = 269`, `3,175 − 2,911 = 264`, `3,475 − 3,175 = 300`, and `3,699 − 3,475 = 224`. The last three ratios are `264 / 269 = 0.98`, `300 / 264 = 1.14`, and `224 / 300 = 0.75` (rounded): the final weekly increment is lower after a one-week rebound.

Over the latest 14 days, `3,699 / 3,175 = 1.1650`; `r = ln(1.1650) / 14 = 0.1528 / 14 = 0.0109/day`, doubling time `= 0.6931 / 0.0109 = 63.5 days`, and 14-day Rt proxy `= exp(0.1528) = 1.17`. Over the preceding matched 14 days, `3,175 / 2,642 = 1.2017`; `r = ln(1.2017) / 14 = 0.1837 / 14 = 0.0131/day`, doubling time `= 0.6931 / 0.0131 = 52.9 days`, and proxy `= 1.20`.

Read: deaths retain positive reported growth but decelerated across matched fortnights and in the final weekly increment. Deaths are treated as lagging cases by roughly 1–3 weeks, so their endpoint probability of a substantial change is no higher than paired cases at every horizon; the death change allocation consequently leans a little less toward an immediate peak/decline.

### Uganda cases

Anchor: **20 reported cases on 2026-07-28**. The case series reached 20 on 2026-06-21; every dated row from 2026-06-22 through 2026-07-28 records zero new confirmed cases. Across 37 days, `20 / 20 = 1.00`; hence `r = ln(1.00) / 37 = 0/day`.

Read: reported cases are quiescent. Continued trend means continued near-zero reporting; the principal substantial alternative is renewed sustained reported transmission (`reacceleration`). The terminal snapshot records zero active contacts under follow-up and zero current admissions, but also 5 local cases. The snapshot is 56 days before forecast date, so staleness supports a material but minority re-acceleration tail.

### Uganda deaths

Anchor: **2 reported deaths on 2026-07-28**. The numerical snapshots record 2 deaths on 2026-07-17, 2026-07-20, 2026-07-21, and 2026-07-28. Across 11 days, `2 / 2 = 1.00`; hence `r = ln(1.00) / 11 = 0/day`.

Read: deaths are also quiescent. Sparse snapshots and the case-to-death lag make a death-shape change less likely than a case-shape change at each matched endpoint. The small residual change probability is chiefly re-acceleration, not a new peak-and-decline in an already flat two-death series.

## Confounders, probability balance, and indicators

The DRC metadata identifies the latest values as available at 2026-09-19; the DRC series contains a missing death field on 2026-09-16, although the subsequent cumulative values resume. Daily cumulative reporting, the missing intermediate death point, later revisions, or a delayed/backfilled report could make the last low weekly increment look like a transmission inflection when it is not. There is no contemporaneous complete testing or reporting-delay series in the processed data, so no numerical correction was made. Thus the deceleration moves probability toward plateau/peak-decline, while continuing positive 14-day growth and the possibility of reporting artifact keep continued growth modal and retain an interior re-acceleration allocation.

The Uganda metadata expressly limits the dashboard/current series to 2026-07-28. Its major uncertainty is right-truncation, not evidence of a recent new pattern. The long observed zero run plus zero active contacts/admissions favour continued quiescence; the stale endpoint and five recorded local cases keep a minority re-acceleration probability. `any_substantial_change` is the mutually exclusive sum of `plateau`, `peak_decline`, and `reacceleration`; endpoint classification is not constrained to be monotone across horizons.

| country / metric | +1 | +2 | +3 | +4 | most likely endpoint regime |
|---|---:|---:|---:|---:|---|
| DRC cases | 0.36 | 0.43 | 0.46 | 0.45 | continued trend |
| DRC deaths | 0.29 | 0.35 | 0.40 | 0.41 | continued trend |
| Uganda cases | 0.17 | 0.18 | 0.19 | 0.19 | continued quiescence |
| Uganda deaths | 0.08 | 0.09 | 0.10 | 0.10 | continued quiescence |

Leading DRC indicators are two further internally consistent weekly cumulative updates, persistence or reversal of the lower matched-fortnight growth, and any revisions that explain the observed 2026-09-16 death gap or the 2026-09-19 lower increment. For Uganda, the first post-2026-07-28 update and any non-zero local cases, active contacts, or admissions would be decisive. Key uncertainties are a DRC apparent turn caused by reporting artifacts and Uganda's prolonged right-truncation.

## Self-check

- The CSV has 80 data rows: 40 per country (`2 metrics × 5 events × 4 horizons`) and the requested header.
- At every country, metric, and horizon, `continued_trend + any_substantial_change = 1.00` and `any_substantial_change = plateau + peak_decline + reacceleration`, to two decimal places.
- Every probability is in `[0,1]`. Horizons are endpoint classifications, not accumulated probabilities, and therefore are not forced to be monotone.
- At every matched country/horizon, death `any_substantial_change` is no higher than the paired case probability.
