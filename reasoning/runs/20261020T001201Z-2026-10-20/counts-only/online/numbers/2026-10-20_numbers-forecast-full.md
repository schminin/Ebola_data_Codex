# DRC reported confirmed-count forecast — 2026-10-20

Forecast date: **2026-10-20**. Frozen information cutoff: **2026-10-20T00:35:36Z**.
CSV: [forecasts/numbers/2026-10-20_full.csv](../forecasts/numbers/2026-10-20_full.csv). Anchor: **2026-10-18: 9,552 confirmed cases and 4,602 confirmed deaths**. Both metrics are reported on that date.

This forecasts population-level reported counts only. The intervals are empirically calibrated on a small retrospective sample; their stated nominal coverage is not a guarantee. They do not estimate unreported infections, individual outcomes, spillover, or a future curve-shape change.

## Evidence and provenance

The sole source of current-outbreak case/death figures is [data/processed/DRC_numerical_data_daily.csv](../data/processed/DRC_numerical_data_daily.csv), specifically `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. No suspected counts enter the forecast. The latest prior reasoning discovered was [reasoning/2026-10-13_numbers-forecast-full.md](../reasoning/2026-10-13_numbers-forecast-full.md); the latest mounted prior CSV was [prior_forecasts/numbers/2026-10-13_full.csv](../prior_forecasts/numbers/2026-10-13_full.csv). The prior code and audit are not mounted. The method is independently implemented and refitted; no prior forecast values are copied into the output.

[run-context.json](../run-context.json) and [bundle-metadata.json](../bundle-metadata.json) establish the issue time and frozen availability. Rows after the cutoff are excluded. The input has observation dates but no row-level publication timestamps, so availability at cutoff relies on this frozen-bundle contract, not a claim that every record was available on its observation date. Historical backtests use the present data vintage; original release lags and revisions cannot be reconstructed.

[Repository metadata](../data/processed/DRC_numerical_data_daily_metadata.json) documents conflicts. On October 11 it retains 9,066 cases versus parser 9,065; the series value is used. October 1, 4, 5 and 6 have small parser counts of 4 cases / 2 deaths versus much larger retained cumulative series totals; these parser counts are not substituted. August 8 retains the parser-preferred values 4,294 cases / 1,960 deaths rather than 4,209 / 1,916; August 25 retains 2,744 deaths rather than 2,755. Every figure in this paragraph comes from that metadata. These disagreements reinforce measurement uncertainty; they do not justify inventing an adjustment to the reference series.

External research was limited to forecasting methods and safe, separable population-health excerpts, accessed **2026-10-20**. No web case or death figures were used, and no operational biological or clinical material was followed or retained. Sources used:

| Source | Publication date | Input used |
| --- | --- | --- |
| [Hyndman and Athanasopoulos, Forecasting: Principles and Practice, trend methods](https://otexts.com/fpp3/exponential-smoothing.html#damped-trend-methods) | Third edition, 2021 | General rationale for damping extrapolated trends; the forecast below is our own log-rate model, not a fitted Holt model. No numerical parameter imported. |
| [Bracher et al., Evaluating epidemic forecasts in an interval format](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008618) | 2021-02-12 | Weighted interval score and coverage diagnostics. |
| [Correction to Bracher et al.](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1010592) | 2022-10-04 | Checked the associated correction; no empirical or biological parameter imported. |
| [WHO AFRO, Scaling up to stay ahead of the Ebola outbreak](https://www.afro.who.int/countries/democratic-republic-of-congo/news/scaling-stay-ahead-ebola-outbreak) | 2026-09-30 | Safe introductory search excerpt: response intensification alongside persistent transmission and newly affected areas. |
| [WHO AFRO feature index](https://www.afro.who.int/news/feature_stories) | Dated 2026-09-30 entry | Cross-check of the preceding feature's publication date; search-engine relative dates were inconsistent. |

The undated live emergencies-index excerpt returned by search was not used because its publication time could not be established. Other returned sources and web numerical surveillance figures were not inputs. Only the dated response excerpt above informs qualitative interpretation; no new quantitative intervention evidence was obtained.

## Frame and recent dynamics


| Horizon | Sunday | Days from anchor | New interval |
| --- | --- | --- | --- |
| +1 | 2026-10-25 | 7 | October 19–25 (7 days) |
| +2 | 2026-11-01 | 14 | 7 days ending on this Sunday |
| +3 | 2026-11-08 | 21 | 7 days ending on this Sunday |
| +4 | 2026-11-15 | 28 | 7 days ending on this Sunday |

The first bridge includes October 19, before the forecast date, and October 20–25. Missing reports after the anchor are unobserved, not zero. The two missing count dates October 7–8 are also not zero-filled; exact weekly endpoints span the gap. No report-date spike is treated automatically as a transmission spike.

| Week endpoint | Cumulative cases | New cases | Cumulative deaths | New deaths |
| --- | --- | --- | --- | --- |
| 2026-09-27 | 8116 | — | 3924 | — |
| 2026-10-04 | 8603 | 487 | 4148 | 224 |
| 2026-10-11 | 9066 | 463 | 4381 | 233 |
| 2026-10-18 | 9552 | 486 | 4602 | 221 |

**Cases:** weekly changes are `463/487 − 1 = -4.93%` and `486/463 − 1 = 4.97%`. Baseline rate = `486/7 = 69.42857143` reports/day. Shrunken log growth = `0.75 × log(486/487) / 2 = -0.00077081` per week, a multiplier `0.999229` before further damping. Recent daily variability uses 25 exact consecutive-day pairs; CV = 0.247317, weekly reporting log SD = 0.100000.

**Deaths:** weekly changes are `233/224 − 1 = 4.02%` and `221/233 − 1 = -5.15%`. Baseline rate = `221/7 = 31.57142857` reports/day. Shrunken log growth = `0.75 × log(221/224) / 2 = -0.00505626` per week, a multiplier `0.994957` before further damping. Recent daily variability uses 25 exact consecutive-day pairs; CV = 0.256213, weekly reporting log SD = 0.100000.

The latest complete week is close to the level two weeks earlier for each metric. These fluctuations do not identify a new turning point. Cumulative reported death/case ratio is `4602/9552 = 48.18%`; latest weekly addition ratio is `221/486 = 45.47%`. Neither is a cohort CFR. Deaths receive a separate level, trend and calibrated scale; no fixed CFR or case-to-death lag is imposed.

The dated WHO excerpt supports ongoing response activity and geographic heterogeneity, not a quantified national effect over these four weeks. Nonpharmaceutical response changes can affect both transmission and reporting; aggregate data do not separate those effects. The admissible evidence supplies no separately identifiable magnitude, timing or population coverage for a pharmaceutical effect. `explicit_intervention_log_adjustment_per_week = 0` adds no independent adjustment for either category; it does not assert that interventions are absent or ineffective. Their effects can already be present in recent observed counts and can vary within predictive uncertainty.

Reporting delays, backlog release, surveillance expansion and right truncation can distort the curve, but this series does not identify their separate sizes. The model averages full weeks, omits missing daily pairs from variability estimation, and preserves reporting uncertainty. It makes no numerical backlog, right-edge or under-ascertainment correction. The conspicuous July 22 jump is outside both trend-fit and daily-variation windows for all calibration origins and the final fit; its cause is not inferred.

## Calculation and joint paths

For each metric, let `W` be the three disjoint seven-day increments ending at the anchor. The code computes:

```text
r = W_latest / 7
g = trend_shrinkage × log(W_latest / W_oldest) / 2
lambda = log(2) / trend_half_life_weeks
A(t) = last_week_center_offset_days/7 + (1 − exp(−lambda*t/7))/lambda
M[h] = sum over days t in interval h: r × exp(g*A(t) + delta*t/7 + bias)
delta = 0; bias = 0; under_ascertainment_multiplier = 1; backlog_adjustment = 0
```

The middle week helps describe variability; with three equally spaced log weekly totals the oldest/latest contrast is also their least-squares slope. The three-day offset moves from the center of the last observed week to its endpoint. Damping is a statistical regularizer, not an epidemiological generation time. The latest week's rate is used without smoothing away the most recent level.


| Metric | M1 | M2 | M3 | M4 | Selected scale |
| --- | --- | --- | --- | --- | --- |
| cases | 485.649737 | 485.389005 | 485.204725 | 485.074463 | 1.25 |
| deaths | 219.957429 | 219.183896 | 218.638584 | 218.253818 | 1.25 |

Interval lengths `L = [7, 7, 7, 7]` and midpoints `u = [4.0, 11.0, 18.0, 25.0]` are measured from the anchor. Simulate 120,000 joint case/death paths:

```text
s_report = max(0.10, sqrt(log(1 + sample_daily_CV^2/7)))
B[0] = 0; u[0] = 0
B[h] − B[h−1] ~ Normal(0, (u[h]−u[h−1])/7)
shock[h] = 0.10*Z_level + 0.10*A(u[h])*Z_trend + 0.08*B[h]
           + s_report*sqrt(7/L[h])*E[h]
new[h] = floor(M[h]*exp(selected_scale*shock[h]) + 0.5)
cumulative[h] = anchor + sum(new[1:h])
```

Interval indexing in these equations is one-based. Independent normal component families generate shared level and growth uncertainty, a persistent random walk, and independent interval reporting errors. Corresponding case/death Gaussian components have correlation 0.60; this is a declared judgment, not an estimated mechanistic relationship. The same shared level and trend draw acts across all four horizons. Each lognormal center is a median before integer rounding; no lognormal mean correction is used. This models positive reported increments at current high counts, not a full infection process.

Pathwise deaths are capped only if needed to keep cumulative confirmed deaths at or below cumulative confirmed cases. Interval deaths can exceed interval cases. This guard activated **0** times out of 480,000 final path-intervals. Marginal calibration does not apply the cross-metric guard; the recorded final activation count shows the extent of this approximation.

For each marginal sample, sort integer draws and select index `ceil(p*N)−1` at p = .05, .10, …, .95. The CSV's `loX` and `hiX` use p = (50−X/2)/100 and (50+X/2)/100. Cumulative quantiles are computed after summing along paths. They need not equal sums of marginal quantiles; +1 is exactly an anchor translation. The integer empirical inverse CDF preserves ordering and pathwise monotonicity at the marginal-quantile level.

## Calibration and held-out diagnostic

Origins are Sundays from 2026-08-23 through 2026-10-04, seven days apart. Each fit uses only earlier-or-current observations at its origin and predicts four 7-day intervals. Scale selection uses exact endpoints no later than 2026-10-11. The final observed Sunday, 2026-10-18, is excluded from scale fitting. This matches the present 7/7/7/7 structure; previous-run 8-day bridging calibration is not reused.

For each candidate scale and each available new/cumulative target, calculate interval score `IS = hi−lo + 2/alpha*max(lo−y,0) + 2/alpha*max(y−hi,0)`, with alpha = 1−central coverage. `WIS = [0.5*abs(y−median) + sum(alpha/2*IS)] / 9.5` over the nine central intervals. Divide each WIS by that origin's latest weekly increment, then average across targets. Select the lowest normalized WIS among candidates meeting empirical pooled 50%, 80%, and 90% coverage floors. The run stops if none pass. Common normal draws across candidates reduce Monte Carlo ranking noise.


| Metric | Scale | Scores | 50% coverage | 80% coverage | 90% coverage | Normalized WIS | Pass |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cases | 1.0 | 44 | 43.2% | 79.5% | 86.4% | 0.207936 | False |
| cases | **1.25** | 44 | 54.5% | 86.4% | 93.2% | 0.211922 | True |
| cases | 1.5 | 44 | 63.6% | 90.9% | 100.0% | 0.221153 | True |
| cases | 1.75 | 44 | 75.0% | 100.0% | 100.0% | 0.233929 | True |
| cases | 2.0 | 44 | 79.5% | 100.0% | 100.0% | 0.249832 | True |
| cases | 2.5 | 44 | 86.4% | 100.0% | 100.0% | 0.288359 | True |
| cases | 3.0 | 44 | 95.5% | 100.0% | 100.0% | 0.334558 | True |
| cases | 4.0 | 44 | 100.0% | 100.0% | 100.0% | 0.448651 | True |
| deaths | 1.0 | 44 | 54.5% | 77.3% | 90.9% | 0.182015 | False |
| deaths | **1.25** | 44 | 65.9% | 86.4% | 100.0% | 0.188133 | True |
| deaths | 1.5 | 44 | 77.3% | 100.0% | 100.0% | 0.198440 | True |
| deaths | 1.75 | 44 | 77.3% | 100.0% | 100.0% | 0.212266 | True |
| deaths | 2.0 | 44 | 77.3% | 100.0% | 100.0% | 0.228803 | True |
| deaths | 2.5 | 44 | 90.9% | 100.0% | 100.0% | 0.267406 | True |
| deaths | 3.0 | 44 | 100.0% | 100.0% | 100.0% | 0.313051 | True |
| deaths | 4.0 | 44 | 100.0% | 100.0% | 100.0% | 0.424374 | True |

Cases: resolved horizon counts +1..+4 = `[7, 6, 5, 4]`; selected-scale central 10%, 20%, …, 90% pooled empirical coverage = 11.4%, 25.0%, 38.6%, 43.2%, 54.5%, 65.9%, 79.5%, 86.4%, 93.2%.

Deaths: resolved horizon counts +1..+4 = `[7, 6, 5, 4]`; selected-scale central 10%, 20%, …, 90% pooled empirical coverage = 2.3%, 15.9%, 36.4%, 54.5%, 65.9%, 77.3%, 77.3%, 86.4%, 100.0%.

These are in-sample calibration diagnostics with overlapping horizons and dependent new/cumulative targets, not independent coverage estimates. The effective sample is much smaller than the row count. A single scale per metric avoids fitting nine coverage levels to sparse data, but does not establish exact calibration at every level or horizon. The joint dependence structure remains judgmental. The model also assumes future cumulative revisions do not create negative increments; it does not forecast downward corrections.

| Metric | Held-out interval | Observed new | Median | Central 50% | Central 90% | WIS |
| --- | --- | --- | --- | --- | --- | --- |
| cases | 2026-10-11 → 2026-10-18 | 486 | 494 | 425–579 | 343–721 | 28.016 |
| deaths | 2026-10-11 → 2026-10-18 | 221 | 250 | 214–290 | 173–361 | 19.884 |

This separate latest-endpoint diagnostic is one weekly outcome per metric, with no retuning afterward. It is not an independent assessment of all model judgments: the method family was informed by the earlier forecast. The actual mounted forecast comparison below is the available prospective check.

## Mounted prior forecast comparison

| Metric | Type | Target | Observed | Prior median | Observed − median | Prior central 50% | Prior central 90% | WIS |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cases | new | 2026-10-18 | 574 | 514 | 60 | 441–599 | 354–746 | 40.932 |
| cases | cumulative | 2026-10-18 | 9552 | 9492 | 60 | 9419–9577 | 9332–9724 | 40.932 |
| deaths | new | 2026-10-18 | 266 | 263 | 3 | 218–315 | 168–411 | 17.679 |
| deaths | cumulative | 2026-10-18 | 4602 | 4599 | 3 | 4554–4651 | 4504–4747 | 17.679 |

Cases: exact observed addition = `9552 − 8978 = 574` across the prior eight-day bridge. The observed addition was `11.67%` above the prior median and inside the central 50% interval.

Deaths: exact observed addition = `4602 − 4336 = 266` across the prior eight-day bridge. The observed addition was `1.14%` above the prior median and inside the central 50% interval.

Only the October 18 horizon has passed; prior +2..+4 remain unresolved. The cases underprediction merits retaining uncertainty, but one outcome inside the central interval does not support a persistent multiplicative bias adjustment. `prior_error_log_adjustment = 0` therefore remains explicit. This run updates the anchor and recent weekly rates, changes the first bridge from eight days to seven, moves calibration to matching Sunday origins, excludes the earliest variability window containing the July jump, and reserves the latest observed endpoint from scale selection. The final scale is re-estimated per metric; there is no ad hoc interval narrowing in response to the one successful coverage check.

## Results and uncertainty across horizons

| Sunday | Metric | New median | New central 90% | Cumulative median | Cumulative central 90% |
| --- | --- | --- | --- | --- | --- |
| 2026-10-25 | cases | 486 | 335–704 | 10038 | 9887–10256 |
| 2026-11-01 | cases | 485 | 297–793 | 10528 | 10210–11004 |
| 2026-11-08 | cases | 485 | 270–875 | 11018 | 10504–11836 |
| 2026-11-15 | cases | 485 | 250–941 | 11509 | 10775–12738 |
| 2026-10-25 | deaths | 220 | 152–319 | 4822 | 4754–4921 |
| 2026-11-01 | deaths | 219 | 134–359 | 5044 | 4900–5260 |
| 2026-11-08 | deaths | 219 | 122–394 | 5265 | 5033–5635 |
| 2026-11-15 | deaths | 218 | 112–425 | 5486 | 5155–6039 |

Cases: central 90% widths are `[369, 496, 605, 691]` for new and `[369, 794, 1332, 1963]` for cumulative. Sum of new medians = `1941`; +4 cumulative median minus anchor = `1957`. Their difference is expected under joint-path marginal quantiles.

Deaths: central 90% widths are `[167, 225, 272, 313]` for new and `[167, 360, 602, 884]` for cumulative. Sum of new medians = `876`; +4 cumulative median minus anchor = `884`. Their difference is expected under joint-path marginal quantiles.

All four intervals now have equal seven-day exposure. Width increases with horizon as shared growth uncertainty and persistent deviations accumulate. Cumulative uncertainty also carries previous increments forward. The longer first bridge in the previous run cannot be compared directly with this run’s weekly addition without accounting for exposure. Sparse reporting provenance and uncertain future response effects limit precision beyond the empirical historical coverage checks.

## Named judgments and reproduction

| Parameter | Value | Basis |
| --- | --- | --- |
| `weekly_window_days` | `7` | Full weeks reduce day-of-week and reporting noise. |
| `trend_lookback_weeks` | `3` | Recent signal; oldest/latest log contrast spans two weekly steps. |
| `trend_shrinkage` | `0.75` | Retain prior method; shrink noisy short-term growth toward zero. |
| `trend_half_life_weeks` | `2.0` | Statistical damping limits extrapolation; not a biological duration. |
| `last_week_center_offset_days` | `3.0` | Center of seven discrete days ending at anchor is three days earlier. |
| `daily_variation_lookback_days` | `28` | Several reporting cycles; omit pairs without both exact dates. |
| `weekly_report_log_sd_floor` | `0.1` | Avoid false certainty from smooth/missing reports. |
| `level_log_sd` | `0.1` | Persistent uncertainty about starting reported rate, scaled by backtesting. |
| `weekly_growth_log_sd` | `0.1` | Persistent uncertain growth, scaled by backtesting. |
| `process_log_sd_per_sqrt_week` | `0.08` | Accumulating shared process deviations, scaled by backtesting. |
| `case_death_gaussian_correlation` | `0.6` | Judgmental shared reporting dependence, not a fitted biological link. |
| `explicit_intervention_log_adjustment_per_week` | `0.0` | No separately identified effect size/timing; effects may already enter recent data. |
| `prior_error_log_adjustment` | `0.0` | One resolved prior horizon cannot identify systematic bias. |
| `under_ascertainment_multiplier` | `1.0` | Target is reported counts only. |
| `backlog_or_right_edge_adjustment` | `0.0` | No identifiable redistribution or correction from aggregate series. |
| `calibration_first_origin` | `"2026-08-23"` | Sunday origins; all 28-day variability windows exclude the July 22 reporting jump. |
| `calibration_origin_stride_days` | `7` | Match current Sunday anchor and Sunday horizons. |
| `holdout_endpoint_weeks` | `1` | Reserve latest observed Sunday endpoint from scale selection. |
| `calibration_scale_grid` | `[1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0, 4.0]` | Broadening-only grid inherited from prior method. |
| `coverage_floors` | `{"50": 0.5, "80": 0.8, "90": 0.9}` | Pooled historical coverage screening; not a future guarantee. |
| `scale_selection` | `"minimum_normalized_WIS_among_passing"` | Penalize excess width after coverage screening. |
| `calibration_paths` | `8000` | Common random numbers across scale candidates. |
| `final_paths` | `120000` | Monte Carlo marginal quantiles of coherent integer paths. |
| `seed` | `20261020` | Deterministic run-specific seed. |
| `calibration_seed_offset` | `1000` | Separate stream family from final and holdout. |
| `calibration_metric_seed_stride` | `100` | Independent calibration marginal streams. |
| `holdout_seed_offset` | `20000` | Diagnostic stream; no retuning from holdout. |
| `final_seed_offset` | `10000` | Joint simulation stream. |
| `rounding` | `"floor(x+0.5)"` | Nonnegative integer counts. |
| `quantile_method` | `"inverse_empirical_CDF"` | Order statistic ceil(p*N)-1; exact anchor translation. |
| `missing_count_policy` | `"exact_endpoints_only"` | Missing reports are unobserved, never zero-filled. |
| `death_case_guard` | `"cumulative_deaths_le_cumulative_cases"` | Logical path bound, not a fixed death/case ratio. |

All forecast values, calibration targets, fitted quantities, input hashes and parameters are in [reasoning/code/2026-10-20_numbers_forecast_audit.json](../reasoning/code/2026-10-20_numbers_forecast_audit.json). The complete calculation is [reasoning/code/2026-10-20_numbers_forecast.py](code/2026-10-20_numbers_forecast.py); this document is generated by [reasoning/code/numbers_reasoning_20261020.py](code/numbers_reasoning_20261020.py). Both use only the Python standard library. Calibration seeds are `seed + calibration_seed_offset + calibration_metric_seed_stride*metric_index + origin_index`; final and holdout streams add their named offsets. The exact script and renderer hashes are recorded in the audit.

```bash
python reasoning/code/2026-10-20_numbers_forecast.py --check forecasts/numbers/2026-10-20_full.csv
```

Without `--check`, the script writes CSV, reasoning and audit files using the next free shared `_vN` suffix, preserving existing outputs. `--check` recomputes calibration and simulation and compares all CSV fields exactly; it writes no forecast artifact. Code is stored with ordinary non-executable permissions.

**Self-check: PASS.** Exactly 16 unique metric × type × horizon rows; exact requested header; DRC only; four Sundays strictly after the runtime forecast date; correct seven-day bridge and subsequent intervals; nonnegative integers and ordered quantiles; cumulative quantiles at or above anchor and non-decreasing across horizons; every +1 cumulative quantile equals anchor plus its matching new quantile. Path arithmetic and the cumulative death bound are checked during simulation. Every forecast CSV number is generated from code and frozen repository counts, with no manual forecast-value entry.

