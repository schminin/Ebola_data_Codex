# 2026-08-11 turning-point forecast — offline, counts-only

## Scope and evidence

**Forecast date:** 2026-08-11 (the supplied run date). **Issue time:** 2026-08-11T12:54:48Z. **Task:** probability that the *reported curve shape* at each Sunday endpoint differs substantially from its anchor trajectory; this is not a forecast of case or death levels, transmission risk, spillover, or ascertainment.

I read the current processed numerical files only:

- `data/processed/DRC_numerical_data_daily.csv`, especially 2026-07-26 through 2026-08-09 (lines 69–81). Its metadata identifies the cumulative-case and cumulative-death component series as latest on 2026-08-09 at 4,381 and 2,011 respectively: `data/processed/DRC_numerical_data_daily_metadata.json` (`github.files`, case/death entries).
- `data/processed/uganda/numerical_data_uganda_cases.csv`, 2026-06-21 through 2026-07-28 (lines 30–67), and `data/processed/uganda/numerical_data_uganda_numerical_values.csv` (lines 2–5). The latter records 20 cumulative cases, 2 deaths, 0 active contacts, 0 current admissions, 15 imported cases and 5 local cases on 2026-07-28. The accompanying metadata says this is the case-series end date and the dashboard snapshot date: `data/processed/uganda/numerical_data_uganda_metadata.json`.
- `prior_forecasts/turning_points/2026-08-03.csv` was read only for calibration comparison. No prior companion `reasoning/*_turning-point-forecast.md` was present in `reasoning/`, so none was used.

The available DRC series' newest observation is Sunday 2026-08-09, verifying Sunday as the reporting-week endpoint. The next four Sundays on/after the forecast date are 2026-08-16, 2026-08-23, 2026-08-30 and 2026-09-06. The source lacks a newer Uganda observation; the same Sunday endpoints are used, with Uganda lead times measured from its 2026-07-28 anchor.

Countries included are **DRC** (active, rapidly growing reported series) and **Uganda** (the prompt identifies a contained-but-not-closed cross-border chain as currently affected). No other country has a current numerical series in the supplied repository. Uganda is not excluded as a single imported/recovered case: its snapshot records 15 imported and 5 local cases, even though the current chain is quiescent.

## Current trajectory calculations

All arithmetic below uses reported *cumulative* series as a growth proxy, because incident counts are not available daily for DRC. For each seven-day comparison, weekly reported additions are the difference in cumulative totals. The growth rate is `r = ln(C_end / C_start) / 7`; doubling time is `ln(2)/r`; and the 14-day generation-time Rt proxy is `exp(14r)`. These are descriptive proxies, not estimated biological parameters.

### DRC

**Cases — anchor: 4,381 on 2026-08-09.** From 2026-08-02 to 2026-08-09, additions were `4,381 − 3,802 = 579`. The prior seven-day additions were `3,802 − 3,262 = 540` (2026-07-26 to 2026-08-02), so the weekly addition ratio is `579 / 540 = 1.07`. Latest cumulative multiplier is `4,381 / 3,802 = 1.1523`; `r = ln(1.1523)/7 = 0.1418/7 = 0.0203/day`; doubling time `0.6931/0.0203 = 34.1 days`; Rt proxy `exp(14 × 0.0203) = exp(0.2842) = 1.33`. Prior-week `r = ln(3,802/3,262)/7 = ln(1.1655)/7 = 0.1531/7 = 0.0219/day`, corresponding to Rt proxy `exp(0.3062) = 1.36`. Read: strong continuing growth, with only slight deceleration—not a confirmed turn.

**Deaths — anchor: 2,011 on 2026-08-09.** Latest additions were `2,011 − 1,707 = 304`; prior additions were `1,707 − 1,437 = 270`, so the weekly addition ratio is `304/270 = 1.13`. Latest multiplier is `2,011/1,707 = 1.1781`; `r = ln(1.1781)/7 = 0.1639/7 = 0.0234/day`; doubling time `0.6931/0.0234 = 29.6 days`; Rt proxy `exp(14 × 0.0234) = exp(0.3278) = 1.39`. Prior-week `r = ln(1,707/1,437)/7 = ln(1.1879)/7 = 0.1722/7 = 0.0246/day`, and Rt proxy `exp(0.3444) = 1.41`. Read: reported deaths are still increasing quickly; their rate has also marginally decelerated. Given the expected 1–3 week case-to-death lag, apparent death turning should be less likely than the contemporaneous case turning.

**DRC data-quality assessment and probability balance.** The cumulative case total falls from 4,120 on 2026-08-06 to 3,636 on 2026-08-07, then rises to 4,209 on 2026-08-08; deaths are absent on 2026-08-06 and are 1,551 on 2026-08-07, below 1,850 on 2026-08-05. Those non-monotonic and missing observations (source lines 77–80) are revisions/backfill artifacts, not a plausible epidemiological one-day collapse and rebound. I therefore anchor at the metadata-confirmed 9 August total and give the small slowing in seven-day `r` some, but not decisive, weight. Persistent positive growth and rising weekly additions support `continued_trend` and a small re-acceleration tail; the modest decline in `r`, regression/backfill uncertainty, and four-week opportunity for response effects support plateau/peak-decline probability. Death change probabilities are constrained below case change probabilities at each horizon.

### Uganda

**Cases — anchor: 20 on 2026-07-28.** The daily case series reports one case on 2026-06-21 to reach 20, then zero new confirmed cases and an unchanged cumulative total of 20 on every dated row from 2026-06-22 through 2026-07-28: `20 − 20 = 0` additions over the latest 36 days, and `20/20 = 1.00`, hence `r = ln(1.00)/36 = 0/day`. A doubling/halving time and Rt proxy are not estimable from a zero-growth cumulative series. Read: quiescent/plateaued reported chain. For this state, a meaningful shape change is principally `reacceleration`, not a second plateau.

**Deaths — anchor: 2 on 2026-07-28.** The Uganda snapshot has 2 cumulative deaths on each of 2026-07-17, 20, 21 and 28: `2 − 2 = 0` additions in the latest 11 observed days and `2/2 = 1.00`, so `r = 0/day`; no doubling/halving time or Rt proxy is estimable. Read: quiescent reported deaths. Death re-acceleration/change is kept below the corresponding case probability because deaths lag cases.

**Uganda data-quality assessment and probability balance.** The metadata says the dashboard/case-series end is 2026-07-28 while this forecast is dated 2026-08-11, creating a 14-day observation gap before forecasting and lead times of 19–40 days from the anchor. The 0 active contacts and 0 current admissions in the final snapshot favor continued quiescence, while the stale snapshot and a short local-case history prevent assigning near-certainty. Small `plateau` and `peak_decline` probabilities represent transient deviations that have returned to the current near-zero endpoint state; re-acceleration is the substantive alternative.

## Endpoint regime probabilities

Each horizon is a point-in-time net classification against the anchor trajectory. Thus the probabilities are not cumulative "has changed by" probabilities and are not forced to be monotone. In the CSV, for every country, metric and horizon, `any_substantial_change = plateau + peak_decline + reacceleration`, and `continued_trend = 1 − any_substantial_change`.

| Country / metric | +1 | +2 | +3 | +4 |
| --- | ---: | ---: | ---: | ---: |
| DRC cases: any substantial change | 0.41 | 0.47 | 0.50 | 0.49 |
| DRC deaths: any substantial change | 0.30 | 0.37 | 0.44 | 0.46 |
| Uganda cases: any substantial change | 0.06 | 0.08 | 0.10 | 0.09 |
| Uganda deaths: any substantial change | 0.03 | 0.04 | 0.05 | 0.05 |

## Leading indicators and uncertainty

- DRC: future weekly additions and the seven-day cumulative growth rate, especially whether the current small `r` decrease persists after revisions settle; the completeness/timing of death updates; and whether the 6–8 August discontinuities are revised again. A single anomalous daily cumulative decrease or compensating surge should not be interpreted as a peak.
- Uganda: a dated update after 28 July, new local cases, active-contact/admission counts, and any change from zero weekly cases/deaths. The chief uncertainty is right-truncation/staleness rather than evidence of a current rise.

## Manual self-check

- CSV has 80 forecast rows: 40 for each of DRC and Uganda (2 metrics × 5 events × 4 horizons), plus the exact required header.
- All values are two-decimal probabilities strictly between 0 and 1. For every country/metric/horizon, continued plus any-change equals 1.00; any-change equals the three component regimes. Example checks: DRC cases +3: `0.50 = 0.25 + 0.17 + 0.08` and `0.50 + 0.50 = 1.00`; Uganda deaths +4: `0.05 = 0.01 + 0.01 + 0.03` and `0.95 + 0.05 = 1.00`.
- DRC death any-change probabilities (0.30, 0.37, 0.44, 0.46) do not exceed DRC case values (0.41, 0.47, 0.50, 0.49); Uganda death values (0.03, 0.04, 0.05, 0.05) do not exceed Uganda case values (0.06, 0.08, 0.10, 0.09).
- Horizon dates are Sundays and leads are calculated directly from each anchor: DRC 7/14/21/28 days from 2026-08-09; Uganda 19/26/33/40 days from 2026-07-28.
