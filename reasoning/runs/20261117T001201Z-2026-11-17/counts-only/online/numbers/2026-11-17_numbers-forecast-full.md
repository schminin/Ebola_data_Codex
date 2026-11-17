# DRC reported confirmed-count forecast — 2026-11-17

Forecast date: **2026-11-17**. Information cutoff: **2026-11-17T00:37:04Z**. Anchor: **2026-11-14: 11,376 confirmed cases and 5,568 confirmed deaths**. Both metrics are reported on the anchor date.

CSV: [2026-11-17_full.csv](../forecasts/numbers/2026-11-17_full.csv). This artifact forecasts population-level reported confirmed counts only.

## Evidence and cutoff

The sole current-outbreak count source is [the frozen national CSV](../data/processed/DRC_numerical_data_daily.csv), columns `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. The runtime and bundle metadata establish the frozen issue time. Rows after its UTC date are excluded. There are no row-level publication timestamps, so intraday publication cannot be independently audited. The supplied vintage is accepted under the pipeline contract. Metadata has an obsolete July `checked_at` timestamp despite November entries; it is not a publication cutoff.

The newest mounted prior is [November 10 reasoning](2026-11-10_numbers-forecast-full.md) and [November 10 CSV](../prior_forecasts/numbers/2026-11-10_full.csv). No prior executable is mounted. The code independently implements the prior statistical specification, refits it, and recalibrates uncertainty; no prior forecast quantiles are used as predictions.

Anchor provenance in [repository metadata](../data/processed/DRC_numerical_data_daily_metadata.json): [INSP report 184, dated November 14, 2026](https://insp.cd/sitrep-n184-mve-bdbv-14-11-2026/). That URL is recorded provenance only and was not fetched. All disagreements below come from the in-repository metadata; the national series always wins.

| Date | Metric | GitHub value | Parser value | Retained series |
| --- | --- | --- | --- | --- |
| 2026-08-08 | cases | 4209 | 4294 | 4294 |
| 2026-08-08 | deaths | 1916 | 1960 | 1960 |
| 2026-08-25 | deaths | 2755 | 2744 | 2744 |
| 2026-10-01 | cases | 8376 | 4 | 8376 |
| 2026-10-01 | deaths | 4042 | 2 | 4042 |
| 2026-10-04 | cases | 8603 | 4 | 8603 |
| 2026-10-04 | deaths | 4148 | 2 | 4148 |
| 2026-10-05 | cases | 8665 | 4 | 8665 |
| 2026-10-05 | deaths | 4178 | 2 | 4178 |
| 2026-10-06 | cases | 8728 | 4 | 8728 |
| 2026-10-06 | deaths | 4205 | 2 | 4205 |
| 2026-10-11 | cases | 9066 | 9065 | 9066 |
| 2026-10-30 | deaths | 5058 | 5372 | 5058 |
| 2026-11-06 | cases | 10878 | 10879 | 10878 |

Web research was restricted to statistical forecasting methods. Access date: 2026-11-17; only pre-cutoff methodological findings are used. No web current-outbreak counts, operational biological material, or clinical implementation details enter this work.

- [Hyndman & Athanasopoulos, Forecasting: Principles and Practice, 3rd edition (2021)](https://otexts.com/fpp3/exponential-smoothing.html): supports damping extrapolated trends. The specific damping and uncertainty parameters are judgments documented below, not estimates from the book.
- [Bracher et al., Evaluating epidemic forecasts in an interval format (2021-02-12)](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008618): supports weighted interval scoring and empirical coverage assessment.

The prior reasoning records September qualitative response context, but it is old and was not independently refreshed here; it is not treated as evidence of November intervention effects. The available national counts do not identify a separate pharmaceutical or other intervention effect size or implementation date within this window. Any realized aggregate response effects can already be reflected in the reported trend. Setting `explicit_intervention_log_adjustment_per_week=0` means no identifiable extra adjustment, not exclusion of possible effects or a claim that interventions do not work. No causal turning point is imposed.

## Frame and recent dynamics

| Horizon | Sunday | Days from anchor | New interval, inclusive |
| --- | --- | --- | --- |
| +1 | 2026-11-22 | 8 | 2026-11-15 to 2026-11-22 (8 days) |
| +2 | 2026-11-29 | 15 | 2026-11-23 to 2026-11-29 (7 days) |
| +3 | 2026-12-06 | 22 | 2026-11-30 to 2026-12-06 (7 days) |
| +4 | 2026-12-13 | 29 | 2026-12-07 to 2026-12-13 (7 days) |

| Date | Cumulative cases | Weekly case addition | Cumulative deaths | Weekly death addition |
| --- | --- | --- | --- | --- |
| 2026-10-24 | 9964 | — | 4841 | — |
| 2026-10-31 | 10467 | 503 | 5103 | 262 |
| 2026-11-07 | 10920 | 453 | 5323 | 220 |
| 2026-11-14 | 11376 | 456 | 5568 | 245 |

**Cases.** Weekly changes are 453/503−1 = -9.94% and 456/453−1 = 0.66%. Starting daily rate r = 456/7 = 65.14285714. Weekly log trend g = 0.75 × log(456/503)/2 = -0.03678651; exp(g) = 0.963882. Daily CV = 0.209016 from 26 consecutive-day pairs; reporting log SD = 0.100000.

**Deaths.** Weekly changes are 220/262−1 = -16.03% and 245/220−1 = 11.36%. Starting daily rate r = 245/7 = 35.00000000. Weekly log trend g = 0.75 × log(245/262)/2 = -0.02515736; exp(g) = 0.975156. Daily CV = 0.189659 from 26 consecutive-day pairs; reporting log SD = 0.100000.

Cumulative death/case reporting ratio = 5568/11376 = 48.95%; latest weekly addition ratio = 245/456 = 53.73%. These are reporting ratios, not cohort fatality estimates. Deaths use their own fitted rate and trend; no fixed fatality multiplier or biological delay is imposed.

The latest week shows essentially flat cases and a rebound in reported deaths. The three-week contrast remains mildly negative for both metrics, so the central extrapolation declines gently and damps toward a stable rate. This does not assert an uninterrupted observed decline or a future national turning point. The death starting rate is raised to reflect the rebound rather than carrying forward the prior lower death projection.

Missing dates and blank confirmed-count cells are not zeros. Weekly endpoint differences retain multi-day reported totals without inventing daily reports. November 2 is absent; October 7–8 confirmed values are blank. No large confirmed-count jump is evident in the current fitting window. Earlier reporting jumps motivate fitting recent weeks and retaining uncertainty. Aggregate counts cannot separate backlogs, changing surveillance coverage, right-edge incompleteness, reporting delays, and incidence changes. No numerical backlog correction is identifiable. The eight-day first interval includes unobserved time after the anchor. Forecast nonnegative increments exclude downward revisions, as required by the output contract.

## Joint predictive distribution

For each metric independently fit r, g, and s_report above, then use coupled Gaussian draws across metrics. For days t after the anchor:

```text
lambda = log(2) / trend_half_life_weeks
A(t) = 3/7 + (1-exp(-lambda*t/7))/lambda
M[h] = sum over days t in interval h of r*exp(g*A(t) + delta*t/7 + bias)
delta = explicit_intervention_log_adjustment_per_week = 0
bias = prior_error_log_adjustment = 0
s_report = max(0.10, sqrt(log(1 + daily_CV^2/7)))
B[0] = 0 at time 0
B[h]-B[h-1] ~ Normal(0, (u[h]-u[h-1])/7)
shock[h] = 0.10*Z_level + 0.10*A(u[h])*Z_trend + 0.08*B[h]
           + s_report*sqrt(7/L[h])*E[h]
new[h] = floor(M[h]*exp(selected_scale*shock[h]) + 0.5)
cumulative[h] = anchor + sum(new[1:h])
```

Normal(0,v) denotes variance v. Interval lengths L = [8,7,7,7] and midpoints u = [4.5,12,19,26] days. This is a rounded continuous lognormal model for large aggregate reported counts; no separate Poisson term is added. Level and trend draws persist across all four horizons; the Gaussian process walk accumulates; reporting draws are independent across intervals. Matching case/death components have correlation 0.60, using Z_death = 0.60 Z_case + sqrt(1−0.60²) Z_independent. Thus both metrics have distinct marginals but share reporting/path conditions. This correlation is an explicit judgment, not an estimated fatality relationship.

| Metric | M1 | M2 | M3 | M4 | Selected uncertainty scale |
| --- | --- | --- | --- | --- | --- |
| cases | 502.529230 | 428.154581 | 420.830109 | 415.727407 | 1.25 |
| deaths | 273.118746 | 234.666328 | 231.913890 | 229.987319 | 1.25 |

120,000 joint paths are simulated. A cumulative deaths ≤ cases guard activated 0 times out of 480,000 path-intervals. Each path is checked for nonnegative increments and exact cumulative arithmetic. Each marginal quantile is the integer order statistic ceil(k*N/20)−1 for k=1,…,19, corresponding to the 5th,…,95th percentiles. Cumulative samples are summed before quantiling. Only +1 cumulative quantiles equal anchor plus the matching new quantiles.

## Retrospective uncertainty calibration

Saturday origins start 2026-08-22; all fits use only observations dated at or before their origin. Each hindcast has the same 8/7/7/7-day pattern. Exact training endpoints run through 2026-11-01; 2026-11-08 is held out from scale selection. New and cumulative outcomes both enter. Missing endpoints are skipped. This uses the current data vintage, not reconstructed historical publication vintages; overlapping windows, correlated metrics/types, and later revisions limit any calibration claim.

```text
alpha = 1 - central_interval/100
IS = hi-lo + (2/alpha)*max(lo-y,0) + (2/alpha)*max(y-hi,0)
WIS = [0.5*abs(y-median) + sum((alpha/2)*IS for central=10,...,90)] / 9.5
normalized_WIS = WIS / latest weekly reported addition at that origin
```

For each metric, select minimum mean normalized WIS among grid scales meeting pooled 50%, 80%, and 90% coverage floors. If none meets the floors, use the widest scale and disclose the failure. Other substantive parameters are retained from the prior method. Coverage for all nine levels is reported below; the small dependent sample cannot establish nominal coverage at every horizon.

| Metric | Scale | Targets | 50% coverage | 80% coverage | 90% coverage | Normalized WIS | Pass |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cases | 1 | 68 | 60.3% | 79.4% | 83.8% | 0.219841 | False |
| cases | 1.25 | 68 | 72.1% | 83.8% | 98.5% | 0.225449 | True |
| cases | 1.5 | 68 | 75.0% | 94.1% | 100.0% | 0.236015 | True |
| cases | 1.75 | 68 | 77.9% | 100.0% | 100.0% | 0.250183 | True |
| cases | 2 | 68 | 79.4% | 100.0% | 100.0% | 0.267246 | True |
| cases | 2.5 | 68 | 82.4% | 100.0% | 100.0% | 0.308530 | True |
| cases | 3 | 68 | 97.1% | 100.0% | 100.0% | 0.357997 | True |
| cases | 4 | 68 | 100.0% | 100.0% | 100.0% | 0.480195 | True |
| deaths | 1 | 68 | 44.1% | 80.9% | 88.2% | 0.228826 | False |
| deaths | 1.25 | 68 | 55.9% | 88.2% | 95.6% | 0.230851 | True |
| deaths | 1.5 | 68 | 63.2% | 94.1% | 100.0% | 0.238673 | True |
| deaths | 1.75 | 68 | 76.5% | 100.0% | 100.0% | 0.250403 | True |
| deaths | 2 | 68 | 82.4% | 100.0% | 100.0% | 0.265724 | True |
| deaths | 2.5 | 68 | 88.2% | 100.0% | 100.0% | 0.303714 | True |
| deaths | 3 | 68 | 94.1% | 100.0% | 100.0% | 0.350441 | True |
| deaths | 4 | 68 | 100.0% | 100.0% | 100.0% | 0.465586 | True |

Selected-scale cases coverage for central 10%,20%,…,90%: 16.2%, 29.4%, 45.6%, 58.8%, 72.1%, 75.0%, 79.4%, 83.8%, 98.5%.

Selected-scale deaths coverage for central 10%,20%,…,90%: 13.2%, 20.6%, 33.8%, 44.1%, 55.9%, 67.6%, 82.4%, 88.2%, 95.6%.

| Metric | Horizon | Targets | 50% coverage | 80% coverage | 90% coverage |
| --- | --- | --- | --- | --- | --- |
| cases | +1 | 20 | 80.0% | 90.0% | 100.0% |
| cases | +2 | 18 | 66.7% | 77.8% | 94.4% |
| cases | +3 | 16 | 68.8% | 81.2% | 100.0% |
| cases | +4 | 14 | 71.4% | 85.7% | 100.0% |
| deaths | +1 | 20 | 40.0% | 90.0% | 100.0% |
| deaths | +2 | 18 | 61.1% | 88.9% | 88.9% |
| deaths | +3 | 16 | 68.8% | 93.8% | 100.0% |
| deaths | +4 | 14 | 57.1% | 78.6% | 92.9% |

Held-out endpoint outcomes (all available origins and horizons; neither independent of each other nor a large validation sample):

| Metric | Origin | Horizon | Type | Observed | Median | Central 90% | WIS |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cases | 2026-10-10 | +4 | new | 458 | 473 | 241–923 | 48.947 |
| cases | 2026-10-10 | +4 | cumulative | 10990 | 10907 | 10180–12155 | 145.247 |
| cases | 2026-10-17 | +3 | new | 458 | 480 | 262–870 | 44.132 |
| cases | 2026-10-17 | +3 | cumulative | 10990 | 10962 | 10430–11820 | 101.005 |
| cases | 2026-10-24 | +2 | new | 458 | 561 | 339–922 | 69.026 |
| cases | 2026-10-24 | +2 | cumulative | 10990 | 11145 | 10755–11726 | 106.253 |
| cases | 2026-10-31 | +1 | new | 523 | 586 | 405–849 | 45.295 |
| cases | 2026-10-31 | +1 | cumulative | 10990 | 11053 | 10872–11316 | 45.295 |
| deaths | 2026-10-10 | +4 | new | 228 | 242 | 123–472 | 25.753 |
| deaths | 2026-10-10 | +4 | cumulative | 5354 | 5321 | 4949–5950 | 74.221 |
| deaths | 2026-10-17 | +3 | new | 228 | 238 | 128–432 | 22.047 |
| deaths | 2026-10-17 | +3 | cumulative | 5354 | 5301 | 5038–5719 | 54.337 |
| deaths | 2026-10-24 | +2 | new | 228 | 323 | 194–534 | 63.379 |
| deaths | 2026-10-24 | +2 | cumulative | 5354 | 5514 | 5291–5841 | 105.753 |
| deaths | 2026-10-31 | +1 | new | 251 | 315 | 218–459 | 42.279 |
| deaths | 2026-10-31 | +1 | cumulative | 5354 | 5418 | 5321–5562 | 42.279 |

## Mounted prior comparison and changes

The prior November 10 forecast first targets November 15. That target has elapsed, but the frozen series ends November 14. The table gives partial progress only, with one day missing; no WIS or endpoint coverage is claimed for these unresolved targets.

| Metric | Type | Prior target | Observation date | Resolved | Observed so far | Prior median | Partial difference | Prior 50% | Prior 90% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cases | new | 2026-11-15 | 2026-11-14 | False | 456 | 497 | -41 | 413–597 | 317–777 |
| cases | cumulative | 2026-11-15 | 2026-11-14 | False | 11376 | 11417 | -41 | 11333–11517 | 11237–11697 |
| deaths | new | 2026-11-15 | 2026-11-14 | False | 245 | 230 | 15 | 198–268 | 158–334 |
| deaths | cumulative | 2026-11-15 | 2026-11-14 | False | 5568 | 5553 | 15 | 5521–5591 | 5481–5657 |

Cases so far remain below the prior median, while deaths already exceed it before the missing final day. This is consistent with updating the death rate upward, but cannot identify a systematic endpoint bias. Compared with the prior fit, weekly cases move from 453 to 456 and deaths from 220 to 245, all rederived from the national CSV. The three-week death decline is now much milder. The anchor advances by seven days; calibration includes newly resolved endpoints, and the holdout moves from November 1 to November 8. No ad hoc prior-error adjustment is applied. Reselected scales are 1.25 for cases and 1.25 for deaths (prior: 1.5 and 1.25 respectively). Seed and simulation implementation are new; substantive model structure is retained.

## Forecast results

| Sunday | Metric | New median | New central 90% | Cumulative median | Cumulative central 90% |
| --- | --- | --- | --- | --- | --- |
| 2026-11-22 | cases | 502 | 346–730 | 11878 | 11722–12106 |
| 2026-11-29 | cases | 429 | 257–710 | 12312 | 12003–12776 |
| 2026-12-06 | cases | 421 | 230–769 | 12738 | 12253–13508 |
| 2026-12-13 | cases | 415 | 211–817 | 13159 | 12483–14287 |
| 2026-11-22 | deaths | 273 | 188–396 | 5841 | 5756–5964 |
| 2026-11-29 | deaths | 235 | 141–389 | 6079 | 5910–6332 |
| 2026-12-06 | deaths | 231 | 127–423 | 6313 | 6047–6734 |
| 2026-12-13 | deaths | 229 | 117–453 | 6546 | 6175–7165 |

Cases central 90% widths: new [384, 453, 539, 606]; cumulative [384, 773, 1255, 1804]. New medians sum to 1767, whereas +4 cumulative median minus anchor is 1783; marginal medians need not add.

Deaths central 90% widths: new [208, 248, 296, 336]; cumulative [208, 422, 687, 990]. New medians sum to 968, whereas +4 cumulative median minus anchor is 978; marginal medians need not add.

The first interval covers eight days, so its total is not directly comparable with later seven-day additions. Interval-specific reporting noise scales with sqrt(7/L); persistent level/trend uncertainty and the accumulating process walk broaden later new-count distributions. Cumulative intervals retain all earlier uncertainty and expand across horizons.

## Named judgments and reproduction

| Parameter | Value | Basis |
| --- | --- | --- |
| weekly_window_days | `7` | Weekly aggregation reduces reporting-day noise. |
| trend_lookback_weeks | `3` | Three recent disjoint weeks, retained from prior specification. |
| trend_shrinkage | `0.75` | Regularize the short trend toward zero; retained, not estimated biologically. |
| trend_half_life_weeks | `2.0` | Statistical damping retained from prior; does not impose a future reversal. |
| last_week_center_offset_days | `3.0` | Center of the seven discrete days ending at the anchor. |
| daily_variation_lookback_days | `28` | Four reporting cycles, using only exact consecutive-day pairs. |
| weekly_report_log_sd_floor | `0.1` | Retained floor for aggregate reporting instability; calibrated with overall scale. |
| level_log_sd | `0.1` | Retained persistent level uncertainty; overall scale is recalibrated. |
| weekly_growth_log_sd | `0.1` | Retained persistent trend uncertainty; overall scale is recalibrated. |
| process_log_sd_per_sqrt_week | `0.08` | Retained accumulating forecast deviations; overall scale is recalibrated. |
| case_death_gaussian_correlation | `0.6` | Judgment about shared national reporting conditions, not a fatality ratio; not identifiable from these data. |
| explicit_intervention_log_adjustment_per_week | `0.0` | No separately identifiable additional national intervention effect size or timing. |
| prior_error_log_adjustment | `0.0` | No resolved mounted-prior Sunday endpoint; no bias fit from a partial observation. |
| under_ascertainment_multiplier | `1.0` | Reported confirmed counts only. |
| backlog_or_right_edge_adjustment | `0.0` | No identifiable size or timing of a separate reporting correction. |
| calibration_first_origin | `"2026-08-22"` | Retained recent-era start; fitting window begins after the July discontinuity. |
| calibration_origin_stride_days | `7` | Saturday origins match the current anchor weekday. |
| holdout_endpoint_weeks | `1` | Reserve the latest observed Sunday from scale selection. |
| calibration_scale_grid | `[1, 1.25, 1.5, 1.75, 2, 2.5, 3, 4]` | Retained range of multiplicative uncertainty scales. |
| coverage_floors | `{"50": 0.5, "80": 0.8, "90": 0.9}` | Coverage guard before choosing minimum normalized WIS; not a guarantee of future calibration. |
| calibration_paths | `8000` | Common random draws across scales reduce simulation noise in selection. |
| final_paths | `120000` | Monte Carlo size for all four intervals jointly. |
| seed | `20261117` | Fixed reproducibility seed based on forecast date. |
| missing_count_policy | `"exact_endpoints_only"` | No zero substitution, interpolation, or imputed Sunday outcomes. |
| rounding | `"floor(x+0.5)"` | Nearest integer for a continuous aggregate-count predictive model. |
| quantile_method | `"inverse_empirical_CDF"` | Order statistic ceil(p*N)-1; preserves exact anchor translation. |
| death_case_guard | `"cumulative_deaths_le_cumulative_cases"` | Logical cumulative constraint, applied to each simulated path. |

The aggregates are too thin to estimate intervention efficacy, changes in ascertainment, reporting-delay distributions, or death lag. No mechanistic quantities are filled in from biological or clinical materials. Historical coverage is limited evidence; these intervals are model-based and cannot guarantee nominal coverage under a structural reporting change.

Code: [reasoning/code/2026-11-17_numbers_forecast.py](code/2026-11-17_numbers_forecast.py). Audit: [2026-11-17_numbers_forecast_audit.json](code/2026-11-17_numbers_forecast_audit.json); includes all parameters, input/code hashes, fits, scale candidates, selected-scale evaluation quantiles, prior comparison, and every CSV row. Python standard library only; no downloads are needed to reproduce.

```bash
python reasoning/code/2026-11-17_numbers_forecast.py --check forecasts/numbers/2026-11-17_full.csv
```

**Self-check: PASS.** Exact header; 16 unique rows; four correct future Sundays; nonnegative integer ordered quantiles; 8-day bridge then three 7-day intervals; cumulative quantiles at least the anchor and nondecreasing across horizons; exact +1 quantile translation. Pathwise cumulative arithmetic and cumulative deaths ≤ cases are checked during simulation. A normal rerun chooses the next free shared `_vN` suffix for CSV, reasoning, and audit rather than overwriting.
