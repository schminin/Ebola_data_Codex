# 2026-08-12 turning-point forecast — offline, counts-only

## Scope and interpretation

This artifact estimates the probability that the *reported curve shape at a specified endpoint* differs substantially from the current reported trajectory over the next four Sunday reporting week-endings. It is a regime forecast, not a forecast of case or death levels, transmission risk, spillover, reporting completeness, or under-ascertainment.

The forecast date is 2026-08-12, using the run context's frozen issue time and source commit. I read the newest available numerical series in:

- `data/processed/DRC_numerical_data_daily.csv`, with local metadata in `data/processed/DRC_numerical_data_daily_metadata.json`;
- `data/processed/uganda/numerical_data_uganda_cases.csv`, with the snapshot in `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and local metadata in `data/processed/uganda/numerical_data_uganda_metadata.json`.

The prior companion `reasoning/2026-08-11_turning-point-forecast_v2.md` and prior CSV `prior_forecasts/turning_points/2026-08-11.csv` were read as prior context/calibration only. They were not copied as current evidence or output.

The DRC series has a latest dated row of 2026-08-10, and the Uganda case and snapshot series end on 2026-07-28. The newest DRC date is a Monday, but the supplied prior DRC series established Sunday reporting week-endings; the next four Sunday endpoints after the forecast date are therefore 2026-08-16, 2026-08-23, 2026-08-30, and 2026-09-06. Leads from the anchors are:

| country | anchor date | cases anchor | deaths anchor | +1 / +2 / +3 / +4 days from anchor |
|---|---:|---:|---:|---:|
| DRC | 2026-08-10 | 4,449 | 2,061 | 6 / 13 / 20 / 27 |
| Uganda | 2026-07-28 | 20 | 2 | 19 / 26 / 33 / 40 |

Included countries are DRC and Uganda. DRC is the active outbreak country in the supplied scope. Uganda is retained as a contained but not formally closed cross-border chain: its final snapshot has 5 local cases as well as 15 imported cases, so it is not treated as only a single imported/recovered case. No additional country was included; no other currently affected-country numerical series is present in the supplied repository. Isolated imported/recovered cases without active or ongoing transmission would be excluded under the task frame.

Each horizon is a point-in-time endpoint comparison with the current anchor trajectory, not a cumulative “change has emerged by +k” probability. Therefore probabilities are allowed to rise and fall across horizons. `continued_trend`, `reacceleration`, `plateau`, and `peak_decline` are exhaustive endpoint regimes; `any_substantial_change` is the sum of the latter three.

## Evidence and calculations

For a cumulative reported series over an interval of `n` days, I used the descriptive proxy:

`r = ln(C_end / C_start) / n`;

for positive `r`, doubling time is `ln(2)/r`; for negative `r`, halving time is `ln(2)/|r|`; and the requested 14-day Rt proxy is `exp(14r)`. These are reported-growth summaries, not biological estimates.

### DRC cases

Anchor: **4,449 cumulative confirmed cases on 2026-08-10**.

The latest comparable seven-day increment is `4,449 - 3,874 = 575` (2026-08-03 to 2026-08-10). The preceding seven-day increment is `3,874 - 3,360 = 514` (2026-07-27 to 2026-08-03). The week-over-week addition ratio is `575 / 514 = 1.12`.

The latest seven-day multiplier is `4,449 / 3,874 = 1.1484`, so `r = ln(1.1484) / 7 = 0.1386 / 7 = 0.0198/day`. The corresponding doubling time is `0.6931 / 0.0198 = 35.0 days`, and the 14-day proxy is `exp(14 x 0.0198) = exp(0.2772) = 1.32`. The preceding rate is `ln(3,874 / 3,360) / 7 = ln(1.1530) / 7 = 0.1422 / 7 = 0.0203/day`, with proxy `exp(14 x 0.0203) = 1.33`.

Read: reported cases are still growing strongly, with a small rate deceleration but a higher absolute weekly addition. This makes `continued_trend` the modal endpoint regime. The modest rate slowdown and a four-week window support a material plateau or peak-decline tail; the positive trajectory and noisy revisions retain a smaller re-acceleration tail.

### DRC deaths

Anchor: **2,061 cumulative confirmed deaths on 2026-08-10**.

The latest seven-day increment is `2,061 - 1,751 = 310` (2026-08-03 to 2026-08-10). The preceding seven-day increment is `1,751 - 1,487 = 264` (2026-07-27 to 2026-08-03). The week-over-week addition ratio is `310 / 264 = 1.17`.

The latest seven-day multiplier is `2,061 / 1,751 = 1.1770`, so `r = ln(1.1770) / 7 = 0.1630 / 7 = 0.0233/day`. The doubling time is `0.6931 / 0.0233 = 29.8 days`, and the 14-day proxy is `exp(14 x 0.0233) = exp(0.3262) = 1.39`. The preceding rate is `ln(1,751 / 1,487) / 7 = ln(1.1775) / 7 = 0.1634 / 7 = 0.0233/day`, with proxy approximately `1.39`.

Read: deaths are continuing to rise with little evidence of deceleration in these seven-day proxies. Death regimes are assigned lower change probabilities than cases at each matching endpoint because deaths lag cases by the task-specified roughly 1–3 weeks and the death series is less regular. The upward force is the higher latest weekly addition; the downward force is the possibility that case slowing and reporting revisions will propagate into later death reports.

### Uganda cases

Anchor: **20 cumulative confirmed cases on 2026-07-28**.

The case series reaches 20 on 2026-06-21 and records `new_confirmed_cases = 0` on every dated row from 2026-06-22 through 2026-07-28. Over the 36-day interval, `20 - 20 = 0`, the multiplier is `20 / 20 = 1.00`, and `r = ln(1.00) / 36 = 0/day`. A doubling/halving time and a 14-day Rt proxy are not estimable for this zero-growth reported series.

Read: the reported chain is quiescent/plateaued, so `continued_trend` means continued near-zero reporting. The snapshot also records 0 active contacts under follow-up and 0 current admissions on 2026-07-28, supporting continuation. The counterforce is information staleness (the snapshot ends 15 days before the forecast date) and the recorded 5 local cases, which justify a low, interior re-acceleration probability. Plateau and peak-decline endpoint regimes are retained only as small residual alternatives because the current state is already near zero.

### Uganda deaths

Anchor: **2 cumulative deaths on 2026-07-28**.

The numerical snapshot reports 2 deaths on 2026-07-17, 2026-07-20, 2026-07-21, and 2026-07-28. Over the 11-day interval from 2026-07-17 to 2026-07-28, `2 - 2 = 0`, the multiplier is `2 / 2 = 1.00`, and `r = ln(1.00) / 11 = 0/day`. A doubling/halving time and a 14-day Rt proxy are not estimable.

Read: deaths are also quiescent in the reported snapshot. The change probabilities remain below the matched case probabilities, reflecting the case-to-death lag and the sparse death series. Any residual change probability is concentrated in re-acceleration because the relevant alternate for a contained, near-zero chain is renewed sustained reporting rather than a new peak-decline pattern.

## Reporting artifacts and uncertainty

The DRC daily file contains discontinuities that should not be interpreted literally as transmission turns: cases are 4,053 on 2026-08-05, 4,120 on 2026-08-06, then 3,636 on 2026-08-07 and 4,209 on 2026-08-08. Deaths are absent on 2026-08-06, fall from 1,850 on 2026-08-05 to 1,551 on 2026-08-07, then rise to 1,916 on 2026-08-08. The compensating movement is treated as revision/backfill or reporting irregularity; the weekly windows use matching dated cumulative values and the latest 2026-08-10 anchor. The irregular death updates and their lag increase uncertainty around death timing.

Uganda's main uncertainty is right-truncation/staleness: the final numerical data are dated 2026-07-28. Zero new cases, 0 active contacts, and 0 admissions favor continuation, while the 5 local cases and elapsed time preserve a low re-acceleration tail. No evidence in the supplied files supports a testing-scale-up adjustment or another quantitative correction, so none is invented.

## Probability balance and leading indicators

The resulting `any_substantial_change` probabilities in the CSV are:

| country / metric | +1 | +2 | +3 | +4 | modal regime |
|---|---:|---:|---:|---:|---|
| DRC cases | 0.38 | 0.44 | 0.48 | 0.45 | continued trend |
| DRC deaths | 0.28 | 0.34 | 0.39 | 0.40 | continued trend |
| Uganda cases | 0.07 | 0.09 | 0.11 | 0.10 | continued trend (quiescence) |
| Uganda deaths | 0.03 | 0.04 | 0.05 | 0.05 | continued trend (quiescence) |

For DRC, leading indicators are the next comparable weekly additions and seven-day rates, whether the 2026-08-06–08 discontinuities settle or recur, and whether death updates remain delayed or show a sustained directional change. For Uganda, the first post-2026-07-28 case update, any new local-case report, and departures from zero active contacts or admissions are the key indicators. A one-day cumulative decrease or compensating surge in DRC should not be classified as a peak without persistence.

## Self-check

- The output CSV has 80 data rows: 40 per country (`2 metrics x 5 events x 4 horizons`) and the required header.
- Every probability is between 0 and 1 and is formatted to two decimals.
- At every country/metric/horizon, `continued_trend + any_substantial_change = 1.00` and `any_substantial_change = plateau + peak_decline + reacceleration`.
- Death `any_substantial_change` is no higher than case `any_substantial_change` at every same-country, same-horizon endpoint.
- Regimes are endpoint net-change classifications; no monotonicity across horizons was imposed.
- Every numerical input used above is from the repository files listed in the evidence section; the prior artifacts were used only for comparison/calibration.
