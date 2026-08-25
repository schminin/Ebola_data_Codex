# 2026-08-25 turning-point forecast — offline, counts-only

## Scope, sources, and endpoint frame

This is a population-level estimate of the probability that the **reported curve shape** at each endpoint changes substantially from the anchor trajectory. It is not a forecast of case or death totals, spillover, under-ascertainment, or intervention effects.

Forecast date: **2026-08-25** (frozen issue time: `2026-08-25T00:24:36Z`; source commit: `ba6be5703853bc3ad61de0b043758df6e326a461`). I read only these repository inputs:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`;
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`;
- the prior companion `reasoning/2026-08-18_turning-point-forecast.md` and prior forecast `prior_forecasts/turning_points/2026-08-18.csv`, used only to compare framing/calibration and not copied as current numerical input or probabilities.

DRC and Uganda are assessed. DRC has the active reported national series. Uganda is retained as a contained but not formally closed cross-border chain: its final numerical snapshot reports 5 local cases as well as 15 imported cases. There is no repository numerical series for another currently affected country. Thus no country meeting the single-imported/recovered-only exclusion criterion is represented or forecast.

The DRC file includes Sunday observations, including 2026-08-02 and 2026-08-09; these verify the Sunday reporting week-ending convention. The four endpoint snapshots on or after the forecast date are 2026-08-30, 2026-09-06, 2026-09-13, and 2026-09-20. They are point-in-time endpoint classifications, not cumulative probabilities that a turn has happened by a date; they are therefore deliberately not constrained to be monotone.

| country | reliable anchor date | reported cases | reported deaths | leads to +1 / +2 / +3 / +4 (days) |
|---|---:|---:|---:|---:|
| DRC | 2026-08-20 | 5,375 | 2,557 | 10 / 17 / 24 / 31 |
| Uganda | 2026-07-28 | 20 | 2 | 33 / 40 / 47 / 54 |

For DRC, the metadata identifies the primary confirmed-case series as ending on 2026-08-20 at 5,375 and the primary death series as ending on 2026-08-20 at 2,557. Those are the latest jointly reliable metric anchors. For Uganda, the metadata identifies 2026-07-28 as both the dashboard date and case-series end; the numerical snapshot on that date reports 20 cumulative cases and 2 cumulative deaths.

## Method and reported-dynamics arithmetic

For a positive cumulative-count interval of `n` days, descriptive reported-growth summaries are:

`r = ln(C_end / C_start) / n`; `doubling time = ln(2) / r`; and the 14-day `Rt` proxy `= exp(14r)`.

They summarize the reported count trajectory only; they are not estimates of biological transmission. For a zero-growth interval, `r = ln(1)/n = 0`; no finite doubling/halving time or finite 14-day proxy is reported.

### DRC cases

Anchor: **5,375 cumulative confirmed cases on 2026-08-20**. The Sunday-to-Sunday addition before the corrupted 2026-08-16 entry was `4,381 - 3,802 = 579` from 2026-08-02 to 2026-08-09. The subsequent usable additions are `4,945 - 4,381 = 564` over six days (2026-08-09 to 2026-08-15), or `564 / 6 × 7 = 658` per seven days, and `5,375 - 4,945 = 430` over five days (2026-08-15 to 2026-08-20), or `430 / 5 × 7 = 602` per seven days. The standardized most-recent/previous addition ratio is `602 / 658 = 0.92`.

Over 11 days, `5,375 / 4,381 = 1.2269` (2026-08-09 to 2026-08-20), so `r = ln(1.2269) / 11 = 0.2045 / 11 = 0.0186/day`; doubling time `= 0.6931 / 0.0186 = 37.3 days`; 14-day proxy `= exp(14 × 0.0186) = exp(0.2603) = 1.30`. The preceding comparable seven-day interval is `4,381 / 3,802 = 1.1523`, so `r = ln(1.1523) / 7 = 0.1418 / 7 = 0.0203/day`; doubling time `= 34.2 days`; proxy `= exp(0.2835) = 1.33`.

Read: reported cases are still growing, with modest deceleration in both the rate and the standardized latest addition. Continued growth is modal. The deceleration gives meaningful endpoint probability to plateau and then peak/decline at longer leads; the earlier rise from 579 to a standardized 658 retains an interior re-acceleration probability.

### DRC deaths

Anchor: **2,557 cumulative confirmed deaths on 2026-08-20**. Matching additions are `2,011 - 1,707 = 304` (2026-08-02 to 2026-08-09), `2,325 - 2,011 = 314` over six days, or `314 / 6 × 7 = 366` per seven days (to 2026-08-15), and `2,557 - 2,325 = 232` over five days, or `232 / 5 × 7 = 325` per seven days (to 2026-08-20). The standardized most-recent/previous ratio is `325 / 366 = 0.89`.

For 2026-08-09 to 2026-08-20, `2,557 / 2,011 = 1.2715`; thus `r = ln(1.2715) / 11 = 0.2403 / 11 = 0.0218/day`; doubling time `= 0.6931 / 0.0218 = 31.7 days`; proxy `= exp(0.3058) = 1.36`. The 2026-08-02 to 2026-08-09 comparison is `2,011 / 1,707 = 1.1781`; `r = ln(1.1781) / 7 = 0.1639 / 7 = 0.0234/day`; doubling time `= 29.6 days`; proxy `= exp(0.3278) = 1.39`.

Read: reported deaths remain in a growing but modestly decelerating regime. Death endpoints receive lower change probabilities than the paired case endpoints at every horizon, because reported deaths lag cases by about 1–3 weeks and this series has irregular reporting. The slowing additions support plateau/decline tails but do not show a durable turn.

### Uganda cases

Anchor: **20 cumulative confirmed cases on 2026-07-28**. Cases reached 20 on 2026-06-21, and every dated observation from 2026-06-22 through 2026-07-28 records zero new confirmed cases. Across the 36 days between those dates, `20 / 20 = 1.00`; `r = ln(1.00) / 36 = 0/day`.

Read: the reported chain is quiescent/plateaued. Here continued trend means persistence of near-zero reporting, and the relevant substantive alternative is renewed sustained reporting (re-acceleration). The final snapshot records zero active contacts under follow-up and zero current admissions, favouring continuation; the 5 recorded local cases and stale anchor retain a small interior re-acceleration tail.

### Uganda deaths

Anchor: **2 cumulative deaths on 2026-07-28**. The numerical snapshot reports 2 deaths on 2026-07-17, 2026-07-20, 2026-07-21, and 2026-07-28. Over 11 days, `2 / 2 = 1.00`; `r = ln(1.00) / 11 = 0/day`.

Read: reported deaths are likewise quiescent. Any endpoint change probability is kept below that for cases at the same horizon, consistent with the stated case-to-death lag and sparse reporting. Nearly all residual change probability is allocated to re-acceleration rather than a new endpoint peak/decline pattern.

## Reporting artifacts, probability balance, and uncertainty

The DRC combined file has material revision/fallback artifacts. Cases change from 4,120 on 2026-08-06 to 3,636 on 2026-08-07 before rising to 4,209 on 2026-08-08; deaths are absent on 2026-08-06, then are 1,551 and 1,916. The case field is `1` on 2026-08-12 through 2026-08-14 and again on 2026-08-16, while 2026-08-22 reports 2,642 cases and 2,065 deaths. The metadata explicitly records `fallback_changed_output` and names 2026-08-20 as the latest primary-series endpoint for both metrics. I therefore excluded these incompatible values from the anchor and trend calculations. A short apparent DRC decline should be regarded as likely reporting/revision artifact unless it persists across comparable weekly windows.

For DRC, recent slowing supports the upward allocation to plateau and peak/decline through +3, while positive growth, standardized additions still above the 2026-08-02-to-09 weekly count, and revision noise keep continued growth modal and retain a re-acceleration tail. For Uganda, long zero sequences and the zero contacts/admissions snapshot favour continuation, whereas a 28-day-old dashboard anchor and documented local cases prevent a zero probability of renewed reporting. The numerical sources support no quantified correction for testing, reporting completeness, or death delays, so none is made.

`any_substantial_change` is the sum of the three mutually exclusive endpoint alternatives in the CSV. Probabilities are endpoint-specific rather than monotone-by-design.

| country / metric | +1 | +2 | +3 | +4 | modal endpoint regime |
|---|---:|---:|---:|---:|---|
| DRC cases | 0.32 | 0.40 | 0.45 | 0.43 | continued trend |
| DRC deaths | 0.22 | 0.30 | 0.36 | 0.40 | continued trend |
| Uganda cases | 0.10 | 0.12 | 0.11 | 0.12 | continued trend (quiescence) |
| Uganda deaths | 0.05 | 0.06 | 0.06 | 0.07 | continued trend (quiescence) |

Leading indicators are the next internally consistent DRC Sunday or comparable weekly totals, the settlement of DRC revisions, and a persistent direction in additions rather than a one-day reset. For Uganda, the first post-2026-07-28 update, any new local case, and a non-zero contacts/admissions count are most informative. Key uncertainty is DRC reporting/backfill instability and Uganda right-truncation.

## Self-check

- The CSV has 80 data rows: 40 per country (`2 metrics × 5 events × 4 horizons`), with the requested header and two-decimal probabilities.
- At every country/metric/horizon, `continued_trend + any_substantial_change = 1.00`, and `any_substantial_change = plateau + peak_decline + reacceleration`.
- All probabilities are within `[0,1]`; classifications are net endpoint changes versus the current anchor trajectory, without a monotonicity requirement.
- At every matched country/horizon, death `any_substantial_change` is no higher than case `any_substantial_change`.
