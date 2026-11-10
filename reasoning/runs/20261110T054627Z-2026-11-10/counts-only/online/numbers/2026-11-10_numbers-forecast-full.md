# DRC reported confirmed-count forecast — 2026-11-10

Forecast date: **2026-11-10**. Frozen information cutoff: **2026-11-10T06:09:12Z**. Anchor: **2026-11-07: 10,920 confirmed cases and 5,323 confirmed deaths**. Both metrics are observed on that date.

CSV: [2026-11-10_full.csv](../forecasts/numbers/2026-11-10_full.csv). This forecasts population-level reported confirmed counts only. No unreported-infection multiplier, spillover outcome, or separate curve-shape outcome is produced.

## Evidence, provenance and cutoff

All current-outbreak numerical inputs are from [the frozen national series](../data/processed/DRC_numerical_data_daily.csv), columns `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. The latest supplied prior reasoning is [2026-11-03_numbers-forecast-full.md](2026-11-03_numbers-forecast-full.md); the mounted prior CSV is [2026-11-03_full.csv](../prior_forecasts/numbers/2026-11-03_full.csv). Its values are used for evaluation only. The previous executable is not mounted; this script independently implements and refits the documented statistical specification.

Rows after the cutoff date are excluded. The pipeline guarantees the supplied data vintage was frozen at the issue time; the series itself has no row-level publication timestamps, so an independent intraday publication audit is impossible. No data after November 7 are present. Repository metadata has an old `checked_at` value (2026-07-17), inconsistent with its later entries; it is not used as a publication timestamp or to override the runtime contract.

[Repository metadata](../data/processed/DRC_numerical_data_daily_metadata.json) identifies the November 7 anchor as an INSP fallback, report 177, dated November 7, 2026 (provenance URL: https://insp.cd/sitrep-n177-mve-bdbv-07-11-2026/; not fetched). It records October 30 deaths as 5,058 in the retained reference source versus a rejected parser value of 5,372; November 6 cases are 10,878 in the retained series versus parser value 10,879. This run uses 5,058 and 10,878, respectively. The prior reasoning described October 30 deaths as missing in its older vintage; the current reference now supplies them, so consecutive-day variability pairs can include that date. October 7–8 confirmed counts remain blank, and November 2 has no row. Missingness is never zero.

Web research was bounded to statistical methods and separable high-level public-health context. Only the following pre-cutoff material enters the reasoning; access date is November 10, 2026. No web case/death figure enters the calculations, and operational biological or clinical material is excluded.

| Source; publication date | Use |
| --- | --- |
| [Hyndman & Athanasopoulos, Forecasting: Principles and Practice, 3rd ed.; 2021](https://otexts.com/fpp3/exponential-smoothing.html) | Conceptual justification for damping extrapolated trends; no numerical parameter imported. |
| [Bracher et al.; 2021-02-12](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008618) | Weighted interval score (WIS) and coverage assessment. |
| [Africa CDC; 2026-09-17](https://africacdc.org/news-item/ebola-response-shows-progress-but-outbreak-remains-a-continental-emergency-african-scientists-say/) | High-level findings only: uneven geographic progress, no confirmed peak at that time, reporting completeness concerns, uncertain pharmaceutical protection. |

The September context is old and cannot establish November conditions. It supports retaining uncertainty, not a dated future turning point. Surveillance and broader response gains can already be reflected in the fitted reported-count trend. The evidence does not identify a separate national effect size or implementation date within these four horizons for either pharmaceutical or other interventions. `explicit_intervention_log_adjustment_per_week = 0` therefore means no additional identifiable adjustment, not proof of no intervention effect. No forecast reduction is attributed causally to an intervention.

## Forecast frame and recent arithmetic

| Horizon | Sunday | Days from anchor | New interval, inclusive |
| --- | --- | --- | --- |
| +1 | 2026-11-15 | 8 | 2026-11-08 to 2026-11-15 (8 days) |
| +2 | 2026-11-22 | 15 | 2026-11-16 to 2026-11-22 (7 days) |
| +3 | 2026-11-29 | 22 | 2026-11-23 to 2026-11-29 (7 days) |
| +4 | 2026-12-06 | 29 | 2026-11-30 to 2026-12-06 (7 days) |

| Date | Cumulative cases | Case weekly increase | Cumulative deaths | Death weekly increase |
| --- | --- | --- | --- | --- |
| 2026-10-17 | 9455 | — | 4561 | — |
| 2026-10-24 | 9964 | 509 | 4841 | 280 |
| 2026-10-31 | 10467 | 503 | 5103 | 262 |
| 2026-11-07 | 10920 | 453 | 5323 | 220 |

**Cases.** Weekly changes are 503/509−1 = -1.18% and 453/503−1 = -9.94%. Starting daily rate `r = 453/7 = 64.71428571`. Shrunken weekly log trend `g = 0.75 × log(453/509) / 2 = -0.04370846`, so `exp(g) = 0.957233`. Daily CV is 0.217085 over 26 exact daily pairs; weekly reporting log SD is 0.100000.

**Deaths.** Weekly changes are 262/280−1 = -6.43% and 220/262−1 = -16.03%. Starting daily rate `r = 220/7 = 31.42857143`. Shrunken weekly log trend `g = 0.75 × log(220/280) / 2 = -0.09043577`, so `exp(g) = 0.913533`. Daily CV is 0.206166 over 26 exact daily pairs; weekly reporting log SD is 0.100000.

The cumulative death/case ratio is 5323/10920 = 48.75%; the latest addition ratio is 220/453 = 48.57%. These are descriptive reporting ratios, not cohort fatality estimates. Deaths have their own fitted level and trend; no fixed fatality ratio or biological delay is imposed.

Two consecutive reductions support a mildly declining extrapolation, damped toward a stable rate. They do not establish sustained national control or justify imposing a future turning point. Weekly endpoint differencing reduces day-to-day reporting artifacts. Aggregate data cannot distinguish changing surveillance coverage, reporting backlogs, reporting delay, right-edge incompleteness, and changes in underlying incidence. No identifiable backlog or right-edge correction is added. Forecast nonnegative increments deliberately exclude downward cumulative revisions, as required by the output contract.

## Joint predictive distribution

For each metric, set `r` and `g` as above. For day `t` after the anchor and interval length `L[h]`:

```text
lambda = log(2) / trend_half_life_weeks
A(t) = 3/7 + (1-exp(-lambda*t/7))/lambda
M[h] = sum_{t in interval h} r * exp(g*A(t) + delta*t/7 + bias)
delta = explicit_intervention_log_adjustment_per_week = 0
bias = prior_error_log_adjustment = 0

s_report = max(0.10, sqrt(log(1+daily_CV^2/7)))
B[0] = 0
B[h]-B[h-1] ~ Normal(0, (u[h]-u[h-1])/7)
shock[h] = 0.10*Z_level + 0.10*A(u[h])*Z_trend
           + 0.08*B[h] + s_report*sqrt(7/L[h])*E[h]
new[h] = floor(M[h]*exp(selected_scale*shock[h]) + 0.5)
cumulative[h] = anchor + sum_{j=1}^h new[j]
```

`Normal(0,v)` denotes variance `v`. Interval midpoints `u = [4.5, 12, 19, 26]` days and lengths `L = [8, 7, 7, 7]`. This is a rounded continuous lognormal predictive model for large reported counts, not a person-level mechanistic model; there is no separate Poisson draw. Its variation is assessed against observed aggregate counts.

| Metric | M1 (8 days) | M2 | M3 | M4 | Selected scale |
| --- | --- | --- | --- | --- | --- |
| cases | 495.823476 | 420.326332 | 411.795797 | 405.869506 | 1.5 |
| deaths | 229.962099 | 188.441686 | 180.609698 | 175.270781 | 1.25 |

There are 120,000 joint paths. Level and trend normals persist across horizons, the process walk accumulates, and interval reporting normals are independent across intervals. Corresponding case/death Gaussian components have correlation 0.60: `Z_death = 0.60*Z_case + sqrt(1-0.60^2)*Z_independent`. This models shared national reporting conditions while retaining separate case and death marginal dynamics. A pathwise cumulative death/case guard activated 0 times out of 480,000 path-intervals.

Every quantile uses an inverse empirical CDF order statistic `ceil(k*N/20)-1`, for `k=1,...,19`, of integer samples. These correspond to 5th, 10th, ..., 95th percentiles. Each cumulative distribution is formed from pathwise sums before quantiling. Only at +1 must every cumulative quantile equal anchor plus its matching new quantile.

## Retrospective calibration and independent endpoint holdout

Saturday origins begin 2026-08-22; fitting uses only dated values at or before each origin. All four horizons use the current 8/7/7/7-day pattern. Scale selection uses exact endpoints through 2026-10-25; the latest observed Sunday, 2026-11-01, is reserved. New and cumulative outcomes both enter; overlapping targets are dependent. This is a current-vintage retrospective check, not a reconstruction of information available at historical issue times. Publication delays and later revisions limit its calibration claims.

```text
IS_alpha = hi-lo + (2/alpha)*max(lo-y,0) + (2/alpha)*max(y-hi,0)
WIS = [0.5*abs(y-median) + sum_{central=10,...,90}(alpha/2)*IS_alpha] / 9.5
alpha = 1-central/100
normalized WIS = WIS / latest observed weekly addition at that origin
```

Select the smallest mean normalized WIS among grid candidates satisfying pooled 50%, 80%, and 90% coverage floors. If no candidate qualifies, use the widest candidate and disclose that failure. Common normal draws are reused across scales. Only the scale is calibrated; all other judgments remain documented below.

| Metric | Scale | Targets | 50% coverage | 80% coverage | 90% coverage | Normalized WIS | Pass |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cases | 1 | 60 | 58.3% | 75.0% | 81.7% | 0.231591 | False |
| cases | 1.25 | 60 | 68.3% | 78.3% | 98.3% | 0.234238 | False |
| cases | **1.5** | 60 | 71.7% | 91.7% | 100.0% | 0.242298 | True |
| cases | 1.75 | 60 | 75.0% | 100.0% | 100.0% | 0.254206 | True |
| cases | 2 | 60 | 76.7% | 100.0% | 100.0% | 0.269107 | True |
| cases | 2.5 | 60 | 80.0% | 100.0% | 100.0% | 0.307110 | True |
| cases | 3 | 60 | 96.7% | 100.0% | 100.0% | 0.353428 | True |
| cases | 4 | 60 | 100.0% | 100.0% | 100.0% | 0.470092 | True |
| deaths | 1 | 60 | 41.7% | 78.3% | 86.7% | 0.236864 | False |
| deaths | **1.25** | 60 | 53.3% | 85.0% | 95.0% | 0.237429 | True |
| deaths | 1.5 | 60 | 66.7% | 93.3% | 100.0% | 0.243844 | True |
| deaths | 1.75 | 60 | 76.7% | 100.0% | 100.0% | 0.254602 | True |
| deaths | 2 | 60 | 80.0% | 100.0% | 100.0% | 0.269187 | True |
| deaths | 2.5 | 60 | 86.7% | 100.0% | 100.0% | 0.305665 | True |
| deaths | 3 | 60 | 93.3% | 100.0% | 100.0% | 0.351202 | True |
| deaths | 4 | 60 | 100.0% | 100.0% | 100.0% | 0.465767 | True |

Selected-scale cases coverage for central 10%, 20%, …, 90%: 16.7%, 31.7%, 40.0%, 68.3%, 71.7%, 75.0%, 76.7%, 91.7%, 100.0%. These small, overlapping samples cannot establish nominal calibration at every interval and horizon.

Selected-scale deaths coverage for central 10%, 20%, …, 90%: 11.7%, 18.3%, 33.3%, 41.7%, 53.3%, 66.7%, 78.3%, 85.0%, 95.0%. These small, overlapping samples cannot establish nominal calibration at every interval and horizon.

| Metric | Horizon | Targets | 50% coverage | 80% coverage | 90% coverage |
| --- | --- | --- | --- | --- | --- |
| cases | +1 | 18 | 77.8% | 100.0% | 100.0% |
| cases | +2 | 16 | 75.0% | 87.5% | 100.0% |
| cases | +3 | 14 | 64.3% | 92.9% | 100.0% |
| cases | +4 | 12 | 66.7% | 83.3% | 100.0% |
| deaths | +1 | 18 | 44.4% | 88.9% | 100.0% |
| deaths | +2 | 16 | 56.2% | 81.2% | 87.5% |
| deaths | +3 | 14 | 64.3% | 92.9% | 100.0% |
| deaths | +4 | 12 | 50.0% | 75.0% | 91.7% |

| Metric | Held-out bridge | Observed new | Median | Central 50% | Central 90% | WIS |
| --- | --- | --- | --- | --- | --- | --- |
| cases | 2026-10-24 → 2026-11-01 | 568 | 619 | 509–744 | 392–966 | 48.416 |
| deaths | 2026-10-24 → 2026-11-01 | 285 | 347 | 298–407 | 240–505 | 40.500 |

## Mounted prior comparison

The prior November 3 forecast targets November 8 first. That Sunday has elapsed, but the frozen series ends November 7. No exact prior horizon can yet be scored. The following are partial observations only, not realized Sunday outcomes; no WIS or coverage success is claimed for them.

| Metric | Type | Prior target | Partial date | Partial observed | Prior median | Difference | Prior 50% | Prior 90% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cases | new | 2026-11-08 | 2026-11-07 | 453 | 587 | -134 | 503–683 | 404–851 |
| cases | cumulative | 2026-11-08 | 2026-11-07 | 10920 | 11054 | -134 | 10970–11150 | 10871–11318 |
| deaths | new | 2026-11-08 | 2026-11-07 | 220 | 317 | -97 | 272–369 | 218–461 |
| deaths | cumulative | 2026-11-08 | 2026-11-07 | 5323 | 5420 | -97 | 5375–5472 | 5321–5564 |

Partial observations are below the prior medians, with one unobserved day remaining. This supports checking the latest lower fitted rates, but is not a resolved error from which to estimate bias. The new anchor and latest week lower both fitted rates and switch their estimated trends from positive to negative. The reporting-variation calculation now includes the restored October 30 death value. Calibration adds newly resolved targets, moves the holdout from October 25 to November 1, and reselects uncertainty scales. Prior selected scales were 1.25 for both; current scales are 1.5 for cases and 1.25 for deaths. No prior-error correction is added. Model structure and substantive regularization parameters are retained for continuity; previous forecast values are not copied.

## Forecast results

| Sunday | Metric | New median | New central 90% | Cumulative median | Cumulative central 90% |
| --- | --- | --- | --- | --- | --- |
| 2026-11-15 | cases | 497 | 317–777 | 11417 | 11237–11697 |
| 2026-11-22 | cases | 420 | 229–770 | 11844 | 11492–12417 |
| 2026-11-29 | cases | 411 | 201–842 | 12263 | 11716–13212 |
| 2026-12-06 | cases | 407 | 182–907 | 12677 | 11916–14070 |
| 2026-11-15 | deaths | 230 | 158–334 | 5553 | 5481–5657 |
| 2026-11-22 | deaths | 189 | 114–313 | 5744 | 5606–5951 |
| 2026-11-29 | deaths | 181 | 99–329 | 5927 | 5714–6263 |
| 2026-12-06 | deaths | 175 | 90–343 | 6104 | 5812–6592 |

Cases central 90% widths: new [460, 541, 641, 725]; cumulative [460, 925, 1496, 2154]. New medians sum to 1735; the +4 cumulative median minus anchor is 1757. Their difference follows from quantiling dependent sums.

Deaths central 90% widths: new [176, 199, 230, 253]; cumulative [176, 345, 549, 780]. New medians sum to 775; the +4 cumulative median minus anchor is 781. Their difference follows from quantiling dependent sums.

The first new interval spans eight days, including the unobserved days between the anchor and issue date, so it is not directly comparable with a seven-day increment. Reporting noise averages over interval length; persistent trend uncertainty and the process walk widen future new intervals, while cumulative intervals retain all earlier uncertainties.

## Named judgments and reproduction

| Parameter | Value | Basis |
| --- | --- | --- |
| weekly_window_days | `7` | Weekly aggregation reduces report-day noise. |
| trend_lookback_weeks | `3` | Recent three disjoint weeks; retained from prior method. |
| trend_shrinkage | `0.75` | Regularization toward zero; retained from prior method. |
| trend_half_life_weeks | `2.0` | Statistical damping, not a biological duration. |
| last_week_center_offset_days | `3.0` | Center of seven discrete days ending at anchor. |
| daily_variation_lookback_days | `28` | Four reporting cycles; exact consecutive pairs only. |
| weekly_report_log_sd_floor | `0.1` | Protects against smooth but incomplete or revised reporting. |
| level_log_sd | `0.1` | Persistent level uncertainty, subsequently calibrated. |
| weekly_growth_log_sd | `0.1` | Persistent trend uncertainty, subsequently calibrated. |
| process_log_sd_per_sqrt_week | `0.08` | Accumulating future deviations, subsequently calibrated. |
| case_death_gaussian_correlation | `0.6` | Shared aggregate reporting/path conditions; not a fatality relationship. |
| explicit_intervention_log_adjustment_per_week | `0.0` | No identified additional national magnitude/timing within window. |
| prior_error_log_adjustment | `0.0` | Mounted prior target unresolved; no fitted correction from partial outcome. |
| under_ascertainment_multiplier | `1.0` | Forecast reported confirmed counts only. |
| backlog_or_right_edge_adjustment | `0.0` | Aggregate series cannot identify size or timing of correction. |
| calibration_first_origin | `"2026-08-22"` | Keeps three-week fit and four-week variability window beyond July discontinuity. |
| calibration_origin_stride_days | `7` | Saturday origins match present anchor weekday. |
| holdout_endpoint_weeks | `1` | Latest observed Sunday reserved from scale selection. |
| calibration_scale_grid | `[1, 1.25, 1.5, 1.75, 2, 2.5, 3, 4]` | Broadening grid retained from prior method. |
| coverage_floors | `{"50": 0.5, "80": 0.8, "90": 0.9}` | Guard against undercoverage before minimum normalized WIS selection. |
| calibration_paths | `8000` | Common random numbers across scales reduce selection noise. |
| final_paths | `120000` | Monte Carlo size; empirical quantiles of coherent integer paths. |
| seed | `20261110` | Fixed seed for this run. |
| missing_count_policy | `"exact_endpoints_only"` | No interpolation or treating gaps as zeros. |
| rounding | `"floor(x+0.5)"` | Integerization of continuous predictive count distribution. |
| quantile_method | `"inverse_empirical_CDF"` | Order statistic ceil(p*N)-1; exact translation at +1. |
| death_case_guard | `"cumulative_deaths_le_cumulative_cases"` | Logical cumulative constraint on each path. |

A defensible national estimate of intervention efficacy, future surveillance expansion, reporting-delay distribution, under-ascertainment, or death lag cannot be extracted from these aggregates. None is filled in from laboratory or clinical material. The intervals quantify uncertainty in reported totals under this statistical model; they do not guarantee nominal coverage under a major structural reporting change.

The full calculation and structural validator are [reasoning/code/2026-11-10_numbers_forecast.py](code/2026-11-10_numbers_forecast.py). The [audit JSON](code/2026-11-10_numbers_forecast_audit.json) contains parameters, fitted centers, calibration candidates and every selected-scale evaluation quantile, holdout results, prior comparison, input and code SHA-256 hashes, guard activations, and all CSV rows. The Python standard library is sufficient. Every forecast value is computed from the sample paths.

```bash
python reasoning/code/2026-11-10_numbers_forecast.py --check forecasts/numbers/2026-11-10_full.csv
```

**Self-check: PASS.** Exact requested header, 16 unique DRC rows, nonnegative integer and ordered quantiles, correct four Sundays, 8-day bridge followed by three 7-day intervals, cumulative quantiles at least the anchor and nondecreasing across horizons, and exact +1 anchor translation at every quantile. Simulation checks pathwise cumulative arithmetic and cumulative deaths ≤ cases. A rerun without `--check` writes the next free `_vN` suffix and preserves existing outputs.
