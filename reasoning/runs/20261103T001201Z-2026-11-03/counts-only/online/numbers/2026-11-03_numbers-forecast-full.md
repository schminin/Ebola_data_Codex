# DRC reported confirmed-count forecast — 2026-11-03

Forecast date: **2026-11-03**. Information cutoff: **2026-11-03T00:50:55Z**. Anchor: **2026-10-31, 10,467 confirmed cases and 5,103 confirmed deaths**; both metrics are reported on the anchor date.

CSV: [2026-11-03_full.csv](../forecasts/numbers/2026-11-03_full.csv). This is a forecast of population-level reported confirmed counts only. It does not estimate unreported infections, future curve-shape changes as separate outcomes, or spillover.

## Evidence and cutoff

All current-outbreak numerical inputs come from [the frozen national series](../data/processed/DRC_numerical_data_daily.csv), specifically `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. The cutoff is the pipeline issue time above; no row after its UTC date is used. Suspected counts, recoveries, and other countries do not enter. The national series is the reference whenever another source disagrees.

The newest prior reasoning is [2026-10-27_numbers-forecast-full.md](2026-10-27_numbers-forecast-full.md). The mounted prior forecast is [2026-10-27_full.csv](../prior_forecasts/numbers/2026-10-27_full.csv). It is used only for a forecast-performance diagnostic, never copied into this forecast.

[Repository metadata](../data/processed/DRC_numerical_data_daily_metadata.json) says the October 31 row is an INSP fallback. It also lists an October 30 fallback death total of 5,372, while the reference national series deliberately leaves October 30 deaths blank and reports 5,103 on October 31. This is a material disagreement and apparent revision or extraction artifact. The model does not insert the conflicting value: October 30 deaths remain unobserved, exact daily pairs crossing it are excluded, and the October 24-to-31 weekly change uses the reference endpoints. Earlier metadata conflicts include August 8 and 25 preferred parser values and several October parser failures; none replaces the reference series. These conflicts justify a reporting-noise floor.

External research was restricted to statistical methods and separable, high-level public-health context. Access date: **2026-11-03**. No web case/death total or operational biological, diagnostic, clinical, or protocol material was used, summarized, stored, or encoded.

| Source and publication date | Safe use in this forecast |
| --- | --- |
| [Hyndman and Athanasopoulos, *Forecasting: Principles and Practice*, 3rd ed., 2021](https://otexts.com/fpp3/exponential-smoothing.html) | General rationale for damping an extrapolated trend. No parameter was imported; the fitted log-rate model is specified below. |
| [Bracher et al., 2021-02-12](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008618) | Weighted interval score and interval-coverage evaluation. |
| [Africa CDC, 2026-09-17](https://africacdc.org/news-item/ebola-response-shows-progress-but-outbreak-remains-a-continental-emergency-african-scientists-say/) | High-level finding only: the trajectory was geographically heterogeneous and a peak was not then confirmed. Web outbreak totals and all other details were excluded. |
| [WHO AFRO, 2026-09-30](https://www.afro.who.int/countries/democratic-republic-of-congo/news/surveillance-strengthens-ebola-response-democratic-republic-congo) | High-level finding only: surveillance had expanded while access and community-trust challenges could still affect notification. Web outbreak totals and operational details were excluded. |

The qualitative sources predate the current anchor and do not prove that conditions persisted unchanged. Their role is limited to discouraging an unsupported national turning point and acknowledging that reporting can change with surveillance.

## Forecast frame and recent dynamics

| Horizon | Sunday | Days from anchor | New-count interval |
| --- | --- | ---: | --- |
| +1 | 2026-11-08 | 8 | November 1–8 inclusive (8 days) |
| +2 | 2026-11-15 | 15 | November 9–15 inclusive (7 days) |
| +3 | 2026-11-22 | 22 | November 16–22 inclusive (7 days) |
| +4 | 2026-11-29 | 29 | November 23–29 inclusive (7 days) |

The latest three disjoint Saturday-to-Saturday increments are:

| Week ending | Cumulative cases | New cases | Cumulative deaths | New deaths |
| --- | ---: | ---: | ---: | ---: |
| 2026-10-10 | 8,978 | — | 4,336 | — |
| 2026-10-17 | 9,455 | 477 | 4,561 | 225 |
| 2026-10-24 | 9,964 | 509 | 4,841 | 280 |
| 2026-10-31 | 10,467 | 503 | 5,103 | 262 |

**Cases.** The last two weekly changes are `509/477−1 = 6.71%` and `503/509−1 = −1.18%`. The fitted starting daily rate is `503/7 = 71.85714286`. The three-week, shrunken weekly log trend is

```text
g_cases = 0.75 × log(503/477) / 2 = 0.01990263
exp(g_cases) = 1.020102
```

so the model begins with only weak positive growth and then damps it. Daily reporting CV is `0.208739` from 25 exact consecutive-day pairs in the preceding 28-day window. The implied weekly log-noise estimate is below the `0.10` floor, so `s_report = 0.10`.

**Deaths.** The last two weekly changes are `280/225−1 = 24.44%` and `262/280−1 = −6.43%`. The starting daily rate is `262/7 = 37.42857143`. The corresponding trend is

```text
g_deaths = 0.75 × log(262/225) / 2 = 0.05709154
exp(g_deaths) = 1.058753
```

Daily reporting CV is `0.206495` from 23 exact consecutive-day pairs; pairs involving the missing October 30 death value are absent. The reporting log SD again takes the `0.10` floor.

The cumulative reported death/case ratio is `5103/10467 = 48.75%`; the latest weekly addition ratio is `262/503 = 52.09%`. Neither is interpreted as a cohort fatality estimate. Deaths have a separately fitted rate, trend, and uncertainty; no fixed case-to-death ratio or delay is imposed.

Recent reported additions are high and roughly level, with opposite-signed changes across the most recent two weeks. That is not enough evidence for a turning point. The national aggregates do not identify backlog size, reporting delay, ascertainment, health-zone mixture, or a right-edge correction. Missing values are not zeros. No such correction is made.

The safe qualitative evidence supports ongoing response and surveillance changes, but supplies no defensible national magnitude or start date for an additional effect during these four weeks. Therefore `explicit_intervention_log_adjustment_per_week = 0`. This does not assume that interventions have no effect: effects already reflected in reported rates enter the fitted level and trend, while future uncertainty is represented in the path distribution. The data are too thin for a defensible separate pharmaceutical effect, mechanistic intervention model, or intervention-driven turning date.

## Joint predictive calculation

For each metric, `W` is the three weekly increments above, `r` is the latest weekly increment divided by seven, and `g` is the shrunken log trend. For day `t` after the anchor:

```text
lambda = log(2) / trend_half_life_weeks
A(t) = 3/7 + (1 − exp(−lambda × t/7)) / lambda
M[h] = sum over t in interval h of r × exp(g × A(t) + delta × t/7 + bias)
delta = 0; bias = 0; under_ascertainment_multiplier = 1
backlog_or_right_edge_adjustment = 0
```

The half-life is a forecast regularizer, not a biological duration. The resulting unrounded median centers before stochastic shocks are:

| Metric | M1 (8 days) | M2 | M3 | M4 | Calibrated scale |
| --- | ---: | ---: | ---: | ---: | ---: |
| cases | 586.303848 | 520.450013 | 525.327726 | 528.804629 | 1.25 |
| deaths | 316.874984 | 288.934190 | 296.766234 | 302.433403 | 1.25 |

Interval lengths are `L = [8, 7, 7, 7]`; midpoints after the anchor are `u = [4.5, 12, 19, 26]` days. The final simulation has 120,000 joint case/death paths:

```text
s_report = max(0.10, sqrt(log(1 + sample_daily_CV²/7)))
B[0] = 0
B[h] − B[h−1] ~ Normal(0, (u[h] − u[h−1])/7)

shock[h] = 0.10 × Z_level
           + 0.10 × A(u[h]) × Z_trend
           + 0.08 × B[h]
           + s_report × sqrt(7/L[h]) × E[h]

new[h] = floor(M[h] × exp(selected_scale × shock[h]) + 0.5)
cumulative[h] = anchor + sum(new[1:h])
```

Here `Normal(0,v)` denotes mean zero and variance `v`. Level and trend draws persist across all horizons; the random walk accumulates; interval reporting draws are transient. This makes adjacent intervals dependent and cumulative uncertainty grow coherently. Corresponding case and death Gaussian components have judgmental correlation `0.60`, representing shared reporting and national-path uncertainty rather than a biological fatality relationship. Death normals are constructed as `0.60 × case_normal + sqrt(1−0.60²) × independent_normal`.

Each simulated cumulative death total is capped at that path's cumulative cases if needed. The guard activated **0 times in 480,000 path-interval opportunities**, so it does not affect the reported quantiles.

The reported quantiles are inverse empirical-CDF order statistics `ceil(pN)−1` of integer samples at `p = .05, .10, …, .95`. `loX` and `hiX` use `(50−X/2)`th and `(50+X/2)`th percentiles. Cumulative samples are summed pathwise before quantiling. Thus cumulative and new marginal quantiles generally do not add; at +1, cumulative is exactly the anchor translation of new at every quantile.

## Retrospective calibration and holdout

Calibration origins are Saturdays 2026-08-22 through 2026-10-10. Each origin uses only values dated on or before that origin for fitting. Its targets use the same 8/7/7/7-day interval pattern, and only exact endpoints through 2026-10-18 enter scale selection. The latest observable Sunday, 2026-10-25, is reserved as a true holdout. Backtests use the current data vintage, not archived vintages, so they cannot reproduce all historical publication delays or revisions.

For each scale and target, central intervals and medians come from 8,000 simulated paths. The interval score is

```text
IS = hi − lo + 2/alpha × max(lo − y, 0) + 2/alpha × max(y − hi, 0)
WIS = [0.5 × abs(y − median) + sum(alpha/2 × IS)] / 9.5
```

Each WIS is normalized by the origin's latest weekly addition. The selected scale has the lowest mean normalized WIS among candidates meeting pooled central 50%, 80%, and 90% coverage floors of 50%, 80%, and 90%. New and cumulative targets are both included; they are dependent, so the effective sample size is below 52.

| Metric | Scale | Targets | 50% coverage | 80% coverage | 90% coverage | Normalized WIS | Pass |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| cases | 1.00 | 52 | 57.7% | 76.9% | 82.7% | 0.218474 | No |
| cases | **1.25** | 52 | 67.3% | 82.7% | 98.1% | 0.223030 | **Yes** |
| cases | 1.50 | 52 | 71.2% | 94.2% | 100.0% | 0.232743 | Yes |
| cases | 1.75 | 52 | 75.0% | 100.0% | 100.0% | 0.246346 | Yes |
| cases | 2.00 | 52 | 76.9% | 100.0% | 100.0% | 0.262941 | Yes |
| cases | 2.50 | 52 | 82.7% | 100.0% | 100.0% | 0.303318 | Yes |
| cases | 3.00 | 52 | 96.2% | 100.0% | 100.0% | 0.351765 | Yes |
| cases | 4.00 | 52 | 100.0% | 100.0% | 100.0% | 0.471431 | Yes |
| deaths | 1.00 | 52 | 48.1% | 78.8% | 88.5% | 0.213471 | No |
| deaths | **1.25** | 52 | 55.8% | 86.5% | 96.2% | 0.217428 | **Yes** |
| deaths | 1.50 | 52 | 69.2% | 96.2% | 100.0% | 0.226763 | Yes |
| deaths | 1.75 | 52 | 73.1% | 100.0% | 100.0% | 0.239947 | Yes |
| deaths | 2.00 | 52 | 80.8% | 100.0% | 100.0% | 0.256456 | Yes |
| deaths | 2.50 | 52 | 88.5% | 100.0% | 100.0% | 0.295964 | Yes |
| deaths | 3.00 | 52 | 94.2% | 100.0% | 100.0% | 0.343453 | Yes |
| deaths | 4.00 | 52 | 100.0% | 100.0% | 100.0% | 0.460069 | Yes |

Selected-scale pooled coverage for central 10%, 20%, …, 90% is, for cases: `15.4%, 25.0%, 38.5%, 51.9%, 67.3%, 73.1%, 76.9%, 82.7%, 98.1%`; for deaths: `11.5%, 21.2%, 38.5%, 46.2%, 55.8%, 71.2%, 80.8%, 86.5%, 96.2%`. This small, overlapping retrospective sample does not establish nominal calibration for each interval or horizon.

| Metric | Held-out bridge | Observed new | Median | Central 50% | Central 90% | WIS |
| --- | --- | ---: | ---: | --- | --- | ---: |
| cases | 2026-10-17 → 2026-10-25 | 605 | 546 | 468–637 | 375–796 | 41.642 |
| deaths | 2026-10-17 → 2026-10-25 | 326 | 262 | 225–305 | 180–383 | 39.474 |

Both held-out observations fall within the selected central 90% intervals. Deaths miss the central 50% interval, which argues against narrowing uncertainty. One holdout is insufficient to estimate a stable bias, so `prior_error_log_adjustment = 0`.

## Mounted prior comparison

The October 27 forecast's first target is 2026-11-01. That Sunday has passed, but this frozen series stops on October 31; therefore the prior forecast is **not exactly scoreable**. October 31 is retained only as a partial diagnostic and is not substituted for the target.

| Metric | Type | Prior target | Partial date | Partial observed | Prior median | Partial minus median | Prior central 50% | Prior central 90% |
| --- | --- | --- | --- | ---: | ---: | ---: | --- | --- |
| cases | new | 2026-11-01 | 2026-10-31 | 503 | 618 | −115 | 515–742 | 396–965 |
| cases | cumulative | 2026-11-01 | 2026-10-31 | 10,467 | 10,582 | −115 | 10,479–10,706 | 10,360–10,929 |
| deaths | new | 2026-11-01 | 2026-10-31 | 262 | 349 | −87 | 300–407 | 241–508 |
| deaths | cumulative | 2026-11-01 | 2026-10-31 | 5,103 | 5,190 | −87 | 5,141–5,248 | 5,082–5,349 |

Both partial observations are below the prior median but inside its central 90% interval, with one unobserved day remaining. This cannot establish overprediction. The current run changes the anchor and fitted weekly rates, adds one calibration origin and resolved targets, lowers the selected case scale from 1.50 to 1.25 under the prespecified coverage/WIS rule, and retains the death scale at 1.25. It adds no bias correction from an unresolved prior target.

## Forecast results

| Sunday | Metric | New median | New central 90% | Cumulative median | Cumulative central 90% |
| --- | --- | ---: | --- | ---: | --- |
| 2026-11-08 | cases | 587 | 404–851 | 11,054 | 10,871–11,318 |
| 2026-11-15 | cases | 521 | 313–863 | 11,580 | 11,214–12,133 |
| 2026-11-22 | cases | 526 | 289–960 | 12,112 | 11,528–13,046 |
| 2026-11-29 | cases | 529 | 271–1,040 | 12,647 | 11,822–14,037 |
| 2026-11-08 | deaths | 317 | 218–461 | 5,420 | 5,321–5,564 |
| 2026-11-15 | deaths | 289 | 174–479 | 5,712 | 5,511–6,016 |
| 2026-11-22 | deaths | 297 | 163–541 | 6,013 | 5,688–6,531 |
| 2026-11-29 | deaths | 302 | 155–594 | 6,319 | 5,856–7,100 |

The +1 medians exceed +2 largely because +1 spans eight days. Case central 90% widths are `[447, 550, 671, 769]` for new and `[447, 919, 1518, 2215]` for cumulative. Death widths are `[243, 305, 378, 439]` for new and `[243, 505, 843, 1244]` for cumulative. New-interval uncertainty grows as trend and persistent process uncertainty accumulate; cumulative uncertainty grows faster because it retains all preceding increments.

For cases, the four new medians sum to 2,163 while the +4 cumulative median exceeds the anchor by 2,180. For deaths those values are 1,205 and 1,216. These differences are expected because medians of dependent sums need not equal sums of marginal medians.

## Named judgments and reproduction

| Parameter | Value | Basis |
| --- | --- | --- |
| weekly_window_days | `7` | Weekly totals reduce report-day variation. |
| trend_lookback_weeks | `3` | Short recent window balances recency and noise. |
| trend_shrinkage | `0.75` | Judgmental shrinkage toward zero, retained from the prior method. |
| trend_half_life_weeks | `2.0` | Regularizes extrapolated growth; not a biological duration. |
| last_week_center_offset_days | `3.0` | Center of the seven discrete days ending at the anchor. |
| daily_variation_lookback_days | `28` | Four reporting cycles; exact consecutive pairs only. |
| weekly_report_log_sd_floor | `0.10` | Prevents false precision in smooth or incomplete reporting. |
| level_log_sd | `0.10` | Persistent uncertainty in starting rate, then calibrated. |
| weekly_growth_log_sd | `0.10` | Persistent uncertainty in trend, then calibrated. |
| process_log_sd_per_sqrt_week | `0.08` | Accumulating future deviations, then calibrated. |
| case_death_gaussian_correlation | `0.60` | Positive shared reporting/path dependence; not a fixed fatality link. |
| explicit_intervention_log_adjustment_per_week | `0.0` | No separately identifiable magnitude or timing. |
| prior_error_log_adjustment | `0.0` | Mounted prior target is not exactly resolved; one holdout is insufficient. |
| under_ascertainment_multiplier | `1.0` | Target is reported confirmed counts only. |
| backlog_or_right_edge_adjustment | `0.0` | No defensible correction is identifiable from aggregate data. |
| calibration_first_origin | `2026-08-22` | Keeps fitting and variability windows beyond the earlier large discontinuity. |
| calibration_origin_stride_days | `7` | Saturday origins match the present anchor weekday. |
| holdout_endpoint_weeks | `1` | Reserves the latest observed Sunday from scale selection. |
| calibration_scale_grid | `[1, 1.25, 1.5, 1.75, 2, 2.5, 3, 4]` | Prespecified broadening grid retained from the prior method. |
| coverage_floors | `50%≥0.50, 80%≥0.80, 90%≥0.90` | Screens against undercoverage before choosing by WIS. |
| calibration_paths | `8,000` | Common random numbers across scales reduce ranking noise. |
| final_paths | `120,000` | Stable coherent integer quantiles. |
| seed | `20261103` | Run-specific reproducibility. |
| rounding | `floor(x+0.5)` | Produces nonnegative integer reported counts. |
| quantile_method | `inverse_empirical_CDF` | Preserves exact anchor translation at +1. |
| missing_count_policy | `exact_endpoints_only` | Missing reports are unobserved, never zero or interpolated. |
| death_case_guard | `cumulative_deaths_le_cumulative_cases` | Logical cumulative constraint; inactive in this run. |

The complete calculation and structural validator are in [reasoning/code/2026-11-03_numbers_forecast.py](code/2026-11-03_numbers_forecast.py), using Python's standard library. [The audit JSON](code/2026-11-03_numbers_forecast_audit.json) records parameters, input and code SHA-256 hashes, fitted centers, every selected-scale calibration target and quantile, coverage diagnostics, the holdout, prior comparison, guard activations, and every output row. All forecast values are generated from simulated paths; none is typed into the script.

Recompute and compare every CSV field with:

```bash
python reasoning/code/2026-11-03_numbers_forecast.py --check forecasts/numbers/2026-11-03_full.csv
```

**Self-check: PASS.** The CSV has the exact requested header and 16 unique DRC metric × type × horizon rows. All quantiles are nonnegative integers and correctly ordered. The first interval is the eight-day anchor-to-Sunday bridge; later intervals are seven days. Cumulative quantiles are at least the relevant anchor and nondecreasing across horizons. At +1, every cumulative quantile equals the matching new quantile plus the anchor. Path arithmetic and the cumulative death/case constraint are checked in simulation.
