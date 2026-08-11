# 2026-08-11 turning-point forecast — offline, counts-only

## Scope, timing, and evidence

Forecast date is 2026-08-11 and frozen issue time is 2026-08-11T20:16:00Z. This is a forecast of the probability that the *reported curve shape at the specified endpoint* differs substantially from the anchor trajectory; it is not a count, transmission-risk, spillover, or ascertainment forecast.

I read only the repository's processed numerical series and their local metadata:

- `data/processed/DRC_numerical_data_daily.csv` (latest dated row: 2026-08-09) and `data/processed/DRC_numerical_data_daily_metadata.json` (latest confirmed values: 4,381 cases and 2,011 deaths on 2026-08-09).
- `data/processed/uganda/numerical_data_uganda_cases.csv` (latest row: 2026-07-28) and `data/processed/uganda/numerical_data_uganda_numerical_values.csv` (20 cumulative cases, 2 deaths, 0 active contacts, 0 current admissions, 15 imported and 5 local cases on 2026-07-28). The Uganda metadata identifies 2026-07-28 as the dashboard and case-series end.
- The mounted companion reasoning file `reasoning/2026-08-11_turning-point-forecast.md` and prior solution `prior_forecasts/turning_points/2026-08-11.csv`, used only as prior context/calibration, not copied as this forecast.

The DRC latest date is a Sunday, establishing Sunday week-endings for these series. The four endpoints are 2026-08-16, 2026-08-23, 2026-08-30, and 2026-09-06. The DRC leads are 7, 14, 21, and 28 days from its 2026-08-09 anchor; Uganda leads are 19, 26, 33, and 40 days from its 2026-07-28 anchor.

Included countries are DRC and Uganda, as specified by the task's currently affected-country scope. Uganda is included as a contained but not formally closed cross-border chain, not excluded as a single recovered imported case: the final numerical snapshot records both imported and local cases. No additional currently affected country numerical series is present in the supplied repository.

## Current reported dynamics and arithmetic

The calculations use cumulative totals only as descriptive reported-growth proxies because a complete incident death series is unavailable. For an interval of `n` days, `r = ln(C_end / C_start) / n`, doubling time is `ln(2) / r`, and the 14-day Rt proxy is `exp(14r)`. These are not biological estimates.

### DRC

**Cases anchor: 4,381 on 2026-08-09.** The latest seven-day addition is `4,381 - 3,802 = 579` (02–09 August); the preceding seven-day addition is `3,802 - 3,262 = 540` (26 July–02 August). The weekly-addition ratio is `579 / 540 = 1.07`. Latest cumulative multiplier is `4,381 / 3,802 = 1.1523`; therefore `r = ln(1.1523) / 7 = 0.1418 / 7 = 0.0203/day`, doubling time `0.6931 / 0.0203 = 34.1 days`, and Rt proxy `exp(14 x 0.0203) = exp(0.2842) = 1.33`. The prior-week rate is `ln(3,802 / 3,262) / 7 = ln(1.1655) / 7 = 0.1531 / 7 = 0.0219/day`, or proxy `exp(14 x 0.0219) = 1.36`. Read: continued strong reported growth with slight deceleration, not a demonstrated endpoint turn.

**Deaths anchor: 2,011 on 2026-08-09.** Latest additions are `2,011 - 1,707 = 304`; prior additions are `1,707 - 1,437 = 270`; their ratio is `304 / 270 = 1.13`. Latest multiplier is `2,011 / 1,707 = 1.1781`, so `r = ln(1.1781) / 7 = 0.1639 / 7 = 0.0234/day`, doubling time `0.6931 / 0.0234 = 29.6 days`, and proxy `exp(14 x 0.0234) = exp(0.3278) = 1.39`. Prior-week `r = ln(1,707 / 1,437) / 7 = ln(1.1879) / 7 = 0.1722 / 7 = 0.0246/day`, with proxy `exp(14 x 0.0246) = 1.41`. Read: growth continues and is marginally slower by this proxy. As deaths lag cases by about 1–3 weeks, their regime-change probabilities are below the corresponding case probabilities at every endpoint.

The DRC series contains reporting artifacts: cases move from 4,120 on 2026-08-06 down to 3,636 on 2026-08-07 and then up to 4,209 on 2026-08-08; deaths are missing on 06 August and are 1,551 on 07 August after 1,850 on 05 August. These are incompatible with a literal one-day population decline/rebound and are treated as revisions/backfill, not evidence of a peak. Rising weekly additions and positive growth favor continued trend; modest deceleration and four-week opportunity for a persistent reported slowing support plateau/peak tails; reporting uncertainty retains a re-acceleration tail.

### Uganda

**Cases anchor: 20 on 2026-07-28.** The case series records one new case to reach 20 on 2026-06-21, then 0 new reported cases and 20 cumulative cases on each dated row through 2026-07-28. Thus the final 36 observed days have `20 - 20 = 0` additions and `20 / 20 = 1.00`; `r = ln(1.00) / 36 = 0/day`. A doubling/halving time and Rt proxy are not estimable for this zero-growth reported series. Read: quiescent/plateaued reported chain; the material alternate endpoint regime is re-acceleration.

**Deaths anchor: 2 on 2026-07-28.** The numerical snapshot has 2 deaths on 17, 20, 21, and 28 July. Hence the final 11 observed days have `2 - 2 = 0` additions and `2 / 2 = 1.00`, so `r = 0/day`; a doubling/halving time and Rt proxy are not estimable. Read: quiescent reported deaths. Death re-acceleration/change remains below the case probability at every horizon to respect the lag.

Uganda's final snapshot has 0 active contacts and 0 admissions, favoring continued quiescence. However, it is 14 days old on the forecast date and the history includes 5 local cases, so a low but interior re-acceleration probability is retained. This is right-truncation/staleness uncertainty, not evidence of a current increase.

## Endpoint interpretation, balances, and leading indicators

Each CSV horizon is a point-in-time net classification versus the current trajectory; it is not a cumulative “changed by then” probability. `Plateau` includes a temporary deviation that has returned to the anchor trajectory by the endpoint, so probabilities are not forced to rise across horizons. For DRC, continued growth remains the modal outcome; the largest alternate endpoint is plateau, followed by peak-decline and a smaller re-acceleration tail. For Uganda, continued near-zero reporting is the modal outcome and re-acceleration is the main non-continuation alternative.

Leading indicators are DRC's next weekly additions and revised seven-day growth rates, whether the 6–8 August discontinuities settle or recur, and the timing/completeness of death updates. For Uganda they are the first dated update after 28 July, any local-case update, and changes from zero active contacts/admissions. A one-day cumulative decrease or compensating surge in DRC should not be read as a peak without persistence.

## Self-check

- The CSV has 80 rows: 40 per country (`2 metrics x 5 events x 4 horizons`), with the required header and all probabilities in [0,1] at two decimals.
- At every country/metric/horizon, `continued_trend + any_substantial_change = 1.00` and `any_substantial_change = plateau + peak_decline + reacceleration`. Examples: DRC cases +3: `0.49 = 0.23 + 0.18 + 0.08`, and `0.51 + 0.49 = 1.00`; Uganda deaths +4: `0.05 = 0.01 + 0.01 + 0.03`, and `0.95 + 0.05 = 1.00`.
- Death any-change values do not exceed same-horizon case values: DRC `0.26/0.32/0.40/0.42` versus `0.38/0.45/0.49/0.47`; Uganda `0.03/0.04/0.05/0.05` versus `0.06/0.08/0.10/0.09`.
- The companion filename without `_v2` is a mounted prior and was preserved; this run's reasoning is consequently recorded in this `_v2` file.
