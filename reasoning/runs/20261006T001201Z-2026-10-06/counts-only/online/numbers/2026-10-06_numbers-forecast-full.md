# DRC reported-count forecast — 2026-10-06

This forecast was issued on **2026-10-06** using the frozen information cutoff **2026-10-06T14:39:38Z**. It covers population-level **reported confirmed cases** and **reported confirmed deaths** in DRC separately. It does not estimate infections, under-ascertainment, spillover, individual risk, or the probability of a curve-shape change.

The final output is [forecasts/numbers/2026-10-06_full.csv](../forecasts/numbers/2026-10-06_full.csv). The executable method is [reasoning/code/2026-10-06_numbers_forecast.py](code/2026-10-06_numbers_forecast.py), and the machine-readable inputs, parameters, calibration results, hashes, output rows, and validation result are in [reasoning/code/2026-10-06_numbers_forecast_audit.json](code/2026-10-06_numbers_forecast_audit.json). The code uses only Python's standard library and does not fetch web data.

## Evidence, cutoff, and anchor

The count reference is [data/processed/DRC_numerical_data_daily.csv](../data/processed/DRC_numerical_data_daily.csv), specifically `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. **Every current-outbreak count in this document and forecast comes from that repository file.** The latest date on or before the cutoff with either metric reported is **2026-10-02**; both metrics are present, so the shared anchor is:

- cases: **8,442**
- deaths: **4,080**

The in-repository [metadata](../data/processed/DRC_numerical_data_daily_metadata.json) gives the upstream national-series provenance and also records the same October 2 endpoint values. Its top-level `checked_at` is stale, so the frozen pipeline cutoff, not that field, governs availability. No external count replaces or revises the combined DRC series. On the date shared with the latest WHO epidemiological summary, that summary and the repository agree; there is no relevant source disagreement at the common endpoint.

Directory discovery found the newest prior reasoning at [reasoning/2026-09-29_numbers-forecast-full_v3.md](2026-09-29_numbers-forecast-full_v3.md) and the corresponding mounted forecast at [prior_forecasts/numbers/2026-09-29_full_v3.csv](../prior_forecasts/numbers/2026-09-29_full_v3.csv). The prior evaluation is below.

External sources were used only for safe, high-level public-health context and forecast methodology. They were accessed **2026-10-06**, and all were published before the issue cutoff. No operational biological, laboratory, diagnostic, clinical, or treatment detail was used.

| Source (publication date) | High-level finding used |
|---|---|
| [WHO Disease Outbreak News](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON618) (2026-09-25) | National reporting remained high; a recent national decline coexisted with substantial geographic heterogeneity, while insecurity, displacement, and access constraints could affect both control and surveillance. This argues against treating a short national decline as a certain turning point and supports broad uncertainty. |
| [WHO Regional Office for Africa, “Scaling up to stay ahead of the Ebola outbreak”](https://afro.who.int/countries/democratic-republic-of-congo/news/scaling-stay-ahead-ebola-outbreak) (2026-09-30) | Response capacity was being scaled up, but progress was described as fragile amid persistent transmission and new hotspots. This supports allowing response effects to be present in observed trends without assigning an extra numerical effect size. |
| [Hyndman and Athanasopoulos, *Forecasting: Principles and Practice*, section 8.2](https://otexts.com/fpp3/holt.html) (3rd edition, 2021) | Damping a recent trend avoids indefinite trend extrapolation. This motivates the model form; the custom damping constant below is a judgment, not a fitted Holt model. |
| [Bracher et al., “Evaluating epidemic forecasts in an interval format”](https://arxiv.org/abs/2005.12881) (preprint 2020; journal publication 2021) | Weighted interval score jointly rewards sharpness and penalizes misses outside predictive intervals. It is used to select retrospective uncertainty scales. |

## Forecast frame

The first four Sundays strictly after the forecast date and their increment definitions are:

| Horizon | Horizon date | Days from anchor | `new` interval, inclusive |
|---|---|---:|---|
| +1 | 2026-10-11 | 9 | October 3–11 |
| +2 | 2026-10-18 | 16 | October 12–18 |
| +3 | 2026-10-25 | 23 | October 19–25 |
| +4 | 2026-11-01 | 30 | October 26–November 1 |

Thus +1 is a nine-day bridge. The other increments are seven days each. A missing report after October 2 is unobserved, not an observed zero.

## Recent dynamics and judgment

All endpoint values and differences below come from the two reference columns in the processed DRC file.

| Week ending | Cumulative cases | New cases in 7 days | Cumulative deaths | New deaths in 7 days |
|---|---:|---:|---:|---:|
| 2026-09-11 | 7,113 | — | 3,437 | — |
| 2026-09-18 | 7,614 | 501 | 3,676 | 239 |
| 2026-09-25 | 7,989 | 375 | 3,852 | 176 |
| 2026-10-02 | 8,442 | 453 | 4,080 | 228 |

Cases first changed by `375/501 − 1 = −25.15%`, then by `453/375 − 1 = +20.80%`. Death additions changed by `176/239 − 1 = −26.36%`, then by `228/176 − 1 = +29.55%`. The latest week rebounded from a one-week dip, but remains slightly below the oldest of the three weeks for both metrics. The model therefore uses the latest rate while estimating a modest net three-week decline and damping that decline toward a stable rate. It does **not** impose a future turning point.

The cumulative reported death/case ratio is `4080/8442 = 48.33%`; the latest same-week addition ratio is `228/453 = 50.33%`. These are descriptions of reported aggregates, not cohort-fatality estimates. Deaths have their own rate, trend, variability, and calibration scale; no fixed CFR and no biological case-to-death lag are imposed because this aggregate series cannot identify either defensibly.

The daily series can reflect reporting changes as well as incidence changes. In particular, the file has a July 22 step of `2905−2536 = 369` cases and `1269−1033 = 236` deaths. That may be a reporting artifact but does not establish one. It is outside the final three-week fit and the three weekly trend windows at the first retrospective origin, but it remains inside that origin's 28-day daily-variation window and therefore conservatively widens its reporting-error estimate. No right-edge correction, backlog redistribution, or hidden-infection adjustment is applied.

The qualitative response evidence can already be reflected in the observed path, while persistent hotspots and surveillance constraints make a separate near-term effect size unidentifiable. Accordingly `explicit_intervention_log_adjustment = 0.0`: this means **no additional separately quantified adjustment**, not an assumption that response actions have no effect. Unidentified changes enter predictive uncertainty.

## Point-path calculation

For each metric, let `W = (W_old, W_middle, W_latest)` be the three disjoint seven-day additions above. Define

```text
r = W_latest / 7
g = trend_shrinkage × log(W_latest / W_old) / 2
trend_shrinkage = 0.75
lambda = log(2) / trend_half_life_weeks,  trend_half_life_weeks = 2
A(t) = 3/7 + (1 − exp(−lambda × t/7)) / lambda
```

The `3/7` term moves from the center of the last observed seven-day window to the anchor endpoint. `A(t)` then damps continued trend accumulation with a two-week half-life. For interval `h`, with inclusive day offsets `(a_h,b_h)`, the deterministic center is

```text
M[h] = sum over t=a_h..b_h of r × exp(g × A(t) + delta × t/7)
delta = explicit_intervention_log_adjustment = 0
```

Substitution gives:

| Metric | `W` | `r` per day | `g` | undamped weekly multiplier `exp(g)` | `M[1]` | `M[2]` | `M[3]` | `M[4]` |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| cases | (501, 375, 453) | 64.714286 | −0.0377677 | 0.962937 | 559.968 | 423.385 | 416.307 | 411.374 |
| deaths | (239, 176, 228) | 32.571429 | −0.0176692 | 0.982486 | 287.794 | 220.900 | 219.165 | 217.947 |

The nine-day bridge makes the first central count larger than the subsequent seven-day counts. The centers are not typed forecast medians: rounding and finite simulation make the reported medians close but not necessarily identical.

## Joint predictive distribution

The code simulates 120,000 joint paths. For each metric and interval, with interval midpoint `u_h = (5,13,20,27)` days after anchor and length `L_h = (9,7,7,7)`, it computes

```text
shock[h] = 0.10 Z_level
         + 0.10 A(u_h) Z_trend
         + 0.08 B[h]
         + s_report sqrt(7/L_h) E[h]

new[h] = round_nonnegative(M[h] × exp(scale[metric] × shock[h]))
cumulative[h] = anchor[metric] + sum(new[1:h])
```

`Z_level` and `Z_trend` are shared across all four horizons. `B[h]` is a Gaussian random walk evaluated at interval midpoints, with independent increment variance `(u_h−u_(h−1))/7` and `u_0=0`. `E[h]` is a fresh interval reporting error. Corresponding Gaussian components for cases and deaths have correlation **0.60**, representing shared reporting conditions without forcing their marginal paths to match.

`s_report = max(0.10, sqrt(log(1 + daily_CV²/7)))`. The daily CV is calculated from available nonnegative consecutive-day additions in the 28 days through the anchor; there are 28 pairs for each metric. Cases have `daily_CV = 0.224961`, deaths `0.261945`, and both therefore use the floor `s_report = 0.10`. Scaling by `sqrt(7/L)` recognizes that the nine-day bridge averages more transient interval noise, while elapsed-time process and trend uncertainty still increase.

The model is a rounded lognormal model of aggregate **reported additions**, not a transmission model. Zero-centered log errors set medians on the multiplicative scale; no mean correction is intended. Each path obeys cumulative arithmetic. A guard also preserves cumulative deaths no greater than cumulative cases; it activated in only 2 of 480,000 simulated path-interval combinations and therefore has no material effect on reported marginal quantiles.

Quantiles use `sorted_draws[ceil(p × 120000) − 1]` for `p = 0.05, 0.10, …, 0.95`. Thus `lo90`/`hi90` are the 5th/95th percentiles and `lo10`/`hi10` are the 45th/55th percentiles.

## Retrospective uncertainty calibration

The uncertainty multiplier is selected separately for cases and deaths. Calibration origins are Fridays **August 14, 21, 28 and September 4, 11, 18**, spaced seven days apart. Each origin fits only observations available through that origin, then uses the same 9/7/7/7-day interval structure. Resolved target counts are 6 at +1, 5 at +2, 4 at +3, and 3 at +4: 18 horizon outcomes, each scored as both `new` and `cumulative`, for 36 scores per metric. These overlapping targets and two representations are not independent observations.

For central coverage `c`, `alpha=1−c`, bounds `(l,u)`, and outcome `y`, the interval score is

```text
IS = u − l + (2/alpha) max(l − y, 0) + (2/alpha) max(y − u, 0)
WIS = [0.5 abs(y − median) + sum over 9 intervals of (alpha/2) IS] / 9.5
```

Each WIS is divided by the origin's latest weekly addition. Among scale candidates meeting pooled 50%, 80%, and 90% coverage floors, the lowest mean normalized WIS is selected. Candidate results are:

| Metric | Scale | 50% coverage | 80% coverage | 90% coverage | Mean normalized WIS | Passes floors |
|---|---:|---:|---:|---:|---:|---|
| cases | 1.00 | 36.1% | 72.2% | 94.4% | 0.2544 | no |
| cases | 1.25 | 47.2% | 94.4% | 97.2% | 0.2589 | no |
| cases | **1.50** | **52.8%** | **94.4%** | **100.0%** | **0.2702** | **yes; selected** |
| cases | 1.75 | 66.7% | 100.0% | 100.0% | 0.2868 | yes |
| deaths | 1.00 | 16.7% | 63.9% | 88.9% | 0.3291 | no |
| deaths | 1.25 | 30.6% | 86.1% | 94.4% | 0.3272 | no |
| deaths | 1.50 | 38.9% | 94.4% | 100.0% | 0.3349 | no |
| deaths | 1.75 | 47.2% | 97.2% | 100.0% | 0.3495 | no |
| deaths | **2.00** | **66.7%** | **100.0%** | **100.0%** | **0.3699** | **yes; selected** |

Larger passing candidates are in the audit JSON. At the selected scales, empirical coverages for central 10% through 90% intervals are respectively `8.3, 13.9, 25.0, 38.9, 52.8, 72.2, 94.4, 94.4, 100.0%` for cases and `5.6, 13.9, 25.0, 41.7, 66.7, 83.3, 94.4, 100.0, 100.0%` for deaths. The sample is small, serially overlapping, and reconstructed from one final-vintage series; narrow-level coverage is noisy and cannot defensibly be calibrated level by level. The outer intervals are conservative in this sample. These limitations are retained rather than overfitting nine separate interval widths.

## Prior-forecast comparison

The September 29 prior forecast's +1 target was Sunday October 4, which is absent from the current repository series, so it cannot be scored exactly. From its September 26 anchor through October 2, the observed partial increases are `8442−8067 = 375` cases and `4080−3901 = 179` deaths over six days. Its full eight-day +1 medians were 388 and 200, with central 90% cumulative intervals 8,355–8,590 cases and 4,028–4,215 deaths.

The October 2 cumulative values remain inside those prior +1 outer intervals, but only 13 cases and 21 deaths below its October 4 medians with two reporting days still unresolved. This is a partial diagnostic, not a forecast score; it suggests the old medians were low while their outer intervals remained adequate. In response, the current forecast updates the baseline to the latest higher weekly additions and uses the newly resolved retrospective origins, which select wider scales than the prior run (cases 1.5 rather than 1.0; deaths 2.0 rather than 1.5).

## Results and interval behavior

The CSV contains all 19 required quantiles for every row. Selected summaries are:

| Sunday | Metric | New median | New central 90% | Cumulative median | Cumulative central 90% |
|---|---|---:|---|---:|---|
| 2026-10-11 | cases | 561 | 356–879 | 9,003 | 8,798–9,321 |
| 2026-10-18 | cases | 424 | 226–791 | 9,433 | 9,051–10,062 |
| 2026-10-25 | cases | 417 | 199–871 | 9,858 | 9,271–10,889 |
| 2026-11-01 | cases | 412 | 181–935 | 10,278 | 9,473–11,774 |
| 2026-10-11 | deaths | 288 | 157–525 | 4,368 | 4,237–4,605 |
| 2026-10-18 | deaths | 221 | 96–507 | 4,595 | 4,350–5,074 |
| 2026-10-25 | deaths | 219 | 83–579 | 4,822 | 4,446–5,613 |
| 2026-11-01 | deaths | 218 | 73–642 | 5,047 | 4,531–6,221 |

New-count central 90% widths grow from 523 to 754 cases and from 368 to 569 deaths. Cumulative widths grow from 523 to 2,301 cases and from 368 to 1,690 deaths. This reflects shared uncertainty in the rate and trend, accumulating process deviations, and the inability to identify a definite national turning point. The first bridge is longer, but later relative uncertainty is greater because more future evolution is unresolved.

Quantiles do not add across horizons. For example, case new medians sum to `561+424+417+412 = 1814`, while the +4 cumulative median increase is `10278−8442 = 1836`; death new medians sum to 946, while the +4 cumulative median increase is `5047−4080 = 967`. Only +1 has exact matching-quantile translation because on every path it is anchor plus one increment.

## Named assumptions and validation

Every judgment call is named in the script's `PARAMS` and serialized in the audit JSON:

| Parameter | Value | Basis |
|---|---:|---|
| `weekly_window_days`, `trend_lookback_weeks` | 7, 3 | Weekly differencing reduces daily report noise; three weeks retain the latest dip and rebound. |
| `trend_shrinkage` | 0.75 | Partial shrinkage toward stable reporting avoids literal extrapolation of a short trend. |
| `trend_half_life_weeks` | 2 | Damps trend extrapolation inside the four-week window. Statistical, not biological. |
| `last_week_center_offset_days` | 3 | The center of the final seven observed days is three days before its endpoint. |
| `daily_variation_lookback_days` | 28 | Recent window long enough to estimate reporting variation. |
| `weekly_report_log_sd_floor` | 0.10 | Retains interval noise even when recent daily reports are smooth. |
| `level_log_sd`, `weekly_growth_log_sd` | 0.10, 0.10 | Baseline and extrapolated-trend uncertainty before retrospective scaling. |
| `process_log_sd_per_sqrt_week` | 0.08 | Allows persistent future rate deviations. |
| `case_death_gaussian_correlation` | 0.60 | Judgmental moderate shared reporting dependence; does not fix either marginal. |
| `explicit_intervention_log_adjustment` | 0.0 | No defensible separate numerical effect beyond the observed trend. |
| `calibration_first_origin`, stride, bridge | 2026-08-14, 7, 9 days | Mimics Friday anchors and the current nine-day bridge; keeps the July step out of the three-week trend windows, while the 28-day variance window can still reflect it. |
| `calibration_scale_grid` | 1, 1.25, 1.5, 1.75, 2, 2.5, 3 | Broadening-only candidates; no shrinkage below base uncertainty. |
| coverage floors | 50%, 80%, 90% | Screens scales for material undercoverage before WIS selection. |
| calibration/final paths; seed | 8,000 / 120,000; 20261006 | Stable, reproducible Monte Carlo approximation. |
| rounding | nearest nonnegative integer | Forecast target is a reported count. |

Run from the repository root with:

```text
python reasoning/code/2026-10-06_numbers_forecast.py --validate forecasts/numbers/2026-10-06_full.csv
```

Validation passed: exact required header; 16 unique rows; only DRC and the two requested metrics/types; horizons are the first four future Sundays; day offsets are 9/16/23/30; all 19 forecast values per row are ordered nonnegative integers; cumulative quantiles are at least the corresponding anchor and non-decreasing across horizons; +1 cumulative equals anchor plus +1 new at every quantile; and the simulation itself constructs cumulative values from the same joint increments on every path.
