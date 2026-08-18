# 2026-08-18 turning-point forecast — offline, counts-only

## Scope, sources, and endpoint frame

This is a population-level forecast of the probability that the *reported curve shape* at each specified endpoint differs substantially from its anchor trajectory. It forecasts neither case or death levels nor under-ascertainment, spillover, or intervention effects.

The forecast date is 2026-08-18, using the supplied frozen issue time (2026-08-18T00:22:18Z) and source commit. The numerical evidence read was:

- `data/processed/DRC_numerical_data_daily.csv` and its metadata, `data/processed/DRC_numerical_data_daily_metadata.json`;
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`.

I also read `reasoning/2026-08-12_turning-point-forecast.md` and `prior_forecasts/turning_points/2026-08-12.csv` only as prior forecast context and calibration; no current numerical input or probability was copied from them.

DRC and Uganda are included. DRC is the active outbreak country in the supplied data. Uganda is retained as a contained but not formally closed cross-border chain: its final snapshot has 5 local cases as well as 15 imported cases. There is no numerical series for another currently affected country. A country represented only by a single imported/recovered case without ongoing transmission would be excluded; none meeting that description was forecast.

The supplied DRC series contains Sunday observations (including 2026-08-02 and 2026-08-09), which supports Sunday as the reporting week-ending convention. The next four Sundays on or after 2026-08-18 are 2026-08-23, 2026-08-30, 2026-09-06, and 2026-09-13. They are point-in-time comparisons at the endpoint, not probabilities that a change has occurred at any earlier point; consequently the probabilities are not constrained to be monotone.

| country | reliable anchor date | reported cases anchor | reported deaths anchor | endpoint leads in days (+1/+2/+3/+4) |
|---|---:|---:|---:|---:|
| DRC | 2026-08-11 | 4,566 | 2,128 | 12 / 19 / 26 / 33 |
| Uganda | 2026-07-28 | 20 | 2 | 26 / 33 / 40 / 47 |

For DRC, the metadata identifies 2026-08-11 as the latest date/value for both the primary processed confirmed-case series (4,566) and death series (2,128). Although the combined CSV has later dated rows, the values are internally impossible for cumulative counts (for example, a case value of 1 on 2026-08-12 through 2026-08-15); the metadata labels the 2026-08-15 entries as fallback output and records the primary series as ending on 2026-08-11. Those malformed later values are excluded rather than interpreted as an outbreak decline or a new anchor.

## Method and evidence arithmetic

For a positive cumulative-count interval of `n` days, I used only the descriptive reported-growth summaries:

`r = ln(C_end / C_start) / n`; `doubling time = ln(2) / r`; and 14-day `Rt` proxy `= exp(14r)`.

For a zero-growth interval, `r = ln(1)/n = 0`; a doubling/halving time and a finite 14-day proxy are not estimable. These are summaries of the reported series, not transmission or biological estimates.

### DRC cases

Anchor: **4,566 cumulative confirmed cases on 2026-08-11**. The successive Sunday-ending weekly additions are `3,802 - 3,262 = 540` (2026-07-26 to 2026-08-02) and `4,381 - 3,802 = 579` (2026-08-02 to 2026-08-09), for a week-over-week addition ratio of `579 / 540 = 1.07`.

The seven-day anchor window is `4,566 / 3,973 = 1.1493` (2026-08-04 to 2026-08-11), hence `r = ln(1.1493)/7 = 0.1391/7 = 0.0199/day`; doubling time `= 0.6931/0.0199 = 34.9 days`; 14-day proxy `= exp(14 x 0.0199) = exp(0.2786) = 1.32`. For context, the preceding eight-day interval is `3,973 / 3,360 = 1.1824` (2026-07-27 to 2026-08-04), so `r = ln(1.1824)/8 = 0.1676/8 = 0.0209/day` and proxy `= exp(0.2933) = 1.34`.

Read: reported cases remain in a strong growing regime, with a small rate deceleration between the two cumulative windows and a modestly higher latest Sunday weekly addition. Continued growth is therefore modal; the small deceleration and four-week lead support plateau and peak-decline alternatives, while sustained higher weekly additions retain an interior re-acceleration tail.

### DRC deaths

Anchor: **2,128 cumulative confirmed deaths on 2026-08-11**. The matching Sunday-ending additions are `1,707 - 1,437 = 270` (2026-07-26 to 2026-08-02) and `2,011 - 1,707 = 304` (2026-08-02 to 2026-08-09), ratio `304 / 270 = 1.13`.

The anchor window multiplier is `2,128 / 1,801 = 1.1816` (2026-08-04 to 2026-08-11), so `r = ln(1.1816)/7 = 0.1668/7 = 0.0238/day`; doubling time `= 0.6931/0.0238 = 29.1 days`; 14-day proxy `= exp(14 x 0.0238) = exp(0.3332) = 1.40`. The preceding eight-day context interval gives `1,801 / 1,487 = 1.2118`, `r = ln(1.2118)/8 = 0.1921/8 = 0.0240/day`, and proxy `= exp(0.3362) = 1.40`.

Read: reported deaths are also growing, with a broadly steady cumulative rate. Their regime-change probability is below that for cases at every matched endpoint because reported deaths lag cases by roughly 1–3 weeks and because the death series has irregular updates. The slightly lower preceding-to-latest rate gives some room for later plateau/decline, while the higher weekly addition prevents calling a turn now.

### Uganda cases

Anchor: **20 cumulative confirmed cases on 2026-07-28**. Cases reached 20 on 2026-06-21; every dated observation from 2026-06-22 through 2026-07-28 has `new_confirmed_cases = 0`. Over the 36 days from 2026-06-22 to 2026-07-28, the multiplier is `20/20 = 1.00` and `r = ln(1.00)/36 = 0/day`; doubling/halving time and a finite 14-day proxy are not estimable.

Read: the reported chain is quiescent/plateaued. Here `continued_trend` means persistence of near-zero reporting; the salient alternate is re-acceleration. The final 2026-07-28 snapshot records 0 active contacts under follow-up and 0 current admissions, which favors continuation. Its 5 local cases and the long data lag justify a low but non-zero re-acceleration probability.

### Uganda deaths

Anchor: **2 cumulative deaths on 2026-07-28**. The numerical snapshot has 2 deaths on 2026-07-17, 2026-07-20, 2026-07-21, and 2026-07-28. Over 11 days, `2/2 = 1.00` and `r = ln(1.00)/11 = 0/day`; doubling/halving time and a finite 14-day proxy are not estimable.

Read: deaths are likewise quiescent. Any change probability is below the matched case probability, consistent with the case-to-death lag and sparse reporting; most of that residual probability is re-acceleration rather than an endpoint peak-decline pattern.

## Reporting artifacts, probability balance, and uncertainties

The DRC numerical file has non-monotone/revision-like observations immediately before the anchor: cases go from 4,053 (2026-08-05) to 4,120 (2026-08-06), then 3,636 (2026-08-07) and 4,209 (2026-08-08); deaths are absent on 2026-08-06, then shown as 1,551 on 2026-08-07 and 1,916 on 2026-08-08. The still more obvious post-anchor cumulative resets described above reinforce that these should be treated as reporting/revision artifacts. I use matching-week evidence and the metadata-confirmed anchor, not one-day falls or compensating rises, to assess the trend. An apparent short-term DRC turn is therefore particularly likely to be a reporting artifact until it persists across comparable weekly windows.

Uganda's main uncertainty is right-truncation: its latest data are 21 days before forecast date, and its endpoints are much further from the anchor than DRC's. The zero-case sequence and final zero contacts/admissions support continued quiescence, while staleness and the recorded local cases preserve calibrated interior re-acceleration probabilities. The available numerical files do not support a quantified adjustment for testing or ascertainment, so none is made.

The table summarizes `any_substantial_change`; within each cell the CSV allocates it across mutually exclusive endpoint `plateau`, `peak_decline`, and `reacceleration` regimes. The countervailing forces above, rather than an assumed monotone time pattern, set the balance.

| country / metric | +1 | +2 | +3 | +4 | modal endpoint regime |
|---|---:|---:|---:|---:|---|
| DRC cases | 0.36 | 0.42 | 0.47 | 0.45 | continued trend |
| DRC deaths | 0.25 | 0.32 | 0.38 | 0.41 | continued trend |
| Uganda cases | 0.08 | 0.10 | 0.12 | 0.11 | continued trend (quiescence) |
| Uganda deaths | 0.04 | 0.05 | 0.06 | 0.06 | continued trend (quiescence) |

Leading indicators are the next comparable Sunday DRC additions and seven-day growth summaries, and whether the DRC revisions settle into a sustained direction. For Uganda, the first update after 2026-07-28, any new local case, and a change from zero active contacts/admissions are most informative. Key uncertainties are reporting revisions and death timing in DRC, and data staleness in Uganda.

## Self-check

- The CSV has 80 data rows: 40 for each country (`2 metrics x 5 events x 4 horizons`), with the requested header and two-decimal probabilities.
- At each country/metric/horizon, `continued_trend + any_substantial_change = 1.00` and `any_substantial_change = plateau + peak_decline + reacceleration`.
- All probabilities are within `[0,1]`; every endpoint is classified by net shape relative to its anchor, without imposing monotonicity across horizons.
- At every matched country/horizon, death `any_substantial_change` is no higher than case `any_substantial_change`.
