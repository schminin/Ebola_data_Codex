# DRC reported confirmed-count forecast — 2026-10-27

Forecast date: **2026-10-27**. Information cutoff: **2026-10-27T00:39:54Z**. Anchor: **2026-10-24, 9,964 confirmed cases and 4,841 confirmed deaths**; both observed on that date.

CSV: [2026-10-27_full.csv](../forecasts/numbers/2026-10-27_full.csv). This forecasts population-level reported confirmed counts only. Central intervals have empirical calibration on a small, overlapping retrospective sample; nominal coverage is not established for each individual horizon.

## Evidence and cutoff

All current-outbreak numerical inputs come from [the frozen national series](../data/processed/DRC_numerical_data_daily.csv), using only `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. Suspected counts and other countries do not enter. [run-context.json](../run-context.json) and [bundle-metadata.json](../bundle-metadata.json) establish the frozen issue time. Rows after its UTC date are excluded. No row-level publication timestamps are supplied: availability relies on the frozen-bundle contract. Backtests use this current data vintage, not reconstructed historical releases, so cannot capture all publication lags or revisions.

The newest prior reasoning is [2026-10-20_numbers-forecast-full.md](2026-10-20_numbers-forecast-full.md); the mounted prior CSV is [2026-10-20_full.csv](../prior_forecasts/numbers/2026-10-20_full.csv). Prior scripts are not mounted. The method family is retained and independently implemented, refitted and recalibrated; prior forecast numbers are used only for comparison.

The [repository metadata](../data/processed/DRC_numerical_data_daily_metadata.json) identifies the October 24 anchor as the INSP fallback. Its top-level `checked_at` predates later records and is not a publication-time filter. Metadata conflicts include: October 11 cases 9,066 retained versus parser 9,065; October 1/4/5/6 parser 4 cases and 2 deaths versus much larger retained national cumulative totals; August 8 preferred 4,294 cases/1,960 deaths versus 4,209/1,916; August 25 preferred 2,744 deaths versus 2,755. The reference series is authoritative throughout; no conflict is silently replaced. These discrepancies support retaining a reporting-noise floor.

External research was restricted to statistical forecasting methods and separable qualitative public-health excerpts. Access date: **2026-10-27**. Only dated information preceding the cutoff is used; no external current-outbreak case/death numbers, operational biological material, or clinical instructions enter code or reasoning.

| Source and publication date | Use |
| --- | --- |
| [Hyndman and Athanasopoulos, Forecasting: Principles and Practice, 3rd ed., 2021](https://otexts.com/fpp3/holt.html) | Rationale for damping extrapolated trends; no fitted parameters imported; this is our own log-rate model. |
| [Bracher et al., 2021-02-12](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008618) | Weighted interval score (WIS) and coverage evaluation. |
| [Correction, 2022-10-05](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1010592) | Checked correction to illustrative scores/figures; does not change the scoring formula used here. |
| [WHO AFRO, Surveillance strengthens the Ebola response, 2026-09-30](https://afro.who.int/countries/democratic-republic-of-congo/news/surveillance-strengthens-ebola-response-democratic-republic-congo) | Safe search excerpt only: surveillance expansion and the importance of community trust. All web numerical outbreak figures excluded. |
| [Africa CDC, Ebola Response Shows Progress, 2026-09-17](https://africacdc.org/news-item/ebola-response-shows-progress-but-outbreak-remains-a-continental-emergency-african-scientists-say/) | Safe introductory search excerpt only: geographic heterogeneity, fragile progress and no confirmed peak at that publication date. |

Undated live outbreak-index material and other incidental search results were not used as evidence. The qualitative sources do not establish conditions changed after their publication dates. No web numerical parameter is imported.

## Forecast frame and recent dynamics

| Horizon | Sunday | Days from anchor | New interval length |
| --- | --- | --- | --- |
| +1 | 2026-11-01 | 8 | 8 |
| +2 | 2026-11-08 | 15 | 7 |
| +3 | 2026-11-15 | 22 | 7 |
| +4 | 2026-11-22 | 29 | 7 |

The first bridge is October 25–November 1 inclusive (eight days); it includes unobserved days before the issue date. Later intervals are seven days. Missing reports on October 7–8 and after October 24 are not zero. Exact seven-day endpoints span gaps; daily variability excludes pairs lacking either endpoint.

| Week ending | Cumulative cases | New cases | Cumulative deaths | New deaths |
| --- | --- | --- | --- | --- |
| 2026-10-03 | 8544 | — | 4114 | — |
| 2026-10-10 | 8978 | 434 | 4336 | 222 |
| 2026-10-17 | 9455 | 477 | 4561 | 225 |
| 2026-10-24 | 9964 | 509 | 4841 | 280 |

**Cases:** weekly changes `477/434−1 = 9.91%` and `509/477−1 = 6.71%`. Starting daily rate `509/7 = 72.71428571`. Shrunken weekly log growth `0.75 × log(509/434)/2 = 0.05977631`, multiplier `1.061599` before further damping. Daily CV `0.219822` uses `25` consecutive-day pairs; weekly reporting log SD is `0.100000`.

**Deaths:** weekly changes `225/222−1 = 1.35%` and `280/225−1 = 24.44%`. Starting daily rate `280/7 = 40.00000000`. Shrunken weekly log growth `0.75 × log(280/222)/2 = 0.08704208`, multiplier `1.090943` before further damping. Daily CV `0.215980` uses `25` consecutive-day pairs; weekly reporting log SD is `0.100000`.

Cumulative reported death/case ratio is `4841/9964 = 48.58%`; latest-week addition ratio is `280/509 = 55.01%`. These are not cohort CFR estimates. Deaths have their own level, growth and calibrated uncertainty; no fixed CFR or case-to-death lag is imposed. The recent death increase raises the death forecast independently of cases.

The recent data support positive reported-count growth, not a new turning point. Trend damping is a statistical regularizer and never reverses its sign. Reporting expansion, backlog release and right truncation can change the observed curve; their sizes cannot be separated here. Weekly aggregation reduces daily noise, but no numerical backlog, delay or right-edge correction is identifiable. The July 22 jump lies outside all final and calibration fitting windows; its cause is not inferred.

Public qualitative evidence supports ongoing nonpharmaceutical response and surveillance changes, with heterogeneous effects. The admissible evidence supplies no defensible separate magnitude, population coverage or timing for a pharmaceutical effect in these four weeks. `explicit_intervention_log_adjustment_per_week = 0` therefore adds no independent intervention shift; this neither excludes benefits nor assumes no response. Existing effects can already enter observed rates, and uncertain future effects are represented by the predictive spread. A mechanistic intervention or mortality model is not identifiable from these aggregate counts.

## Joint predictive calculation

For each metric, W is the three disjoint weekly increments ending at the anchor; r is the latest weekly rate and g the shrunken log trend. The middle week contributes to the descriptive evidence; for three equally spaced log totals the oldest/latest contrast is also the fitted linear slope. For day t after the anchor:

```text
r = W_latest/7
g = 0.75 * log(W_latest/W_oldest)/2
lambda = log(2)/trend_half_life_weeks
A(t) = 3/7 + (1-exp(-lambda*t/7))/lambda
M[h] = sum over t in interval h of r*exp(g*A(t) + delta*t/7 + bias)
delta = 0; bias = 0; under_ascertainment_multiplier = 1; backlog_adjustment = 0
```

| Metric | M1 | M2 | M3 | M4 | Selected scale |
| --- | --- | --- | --- | --- | --- |
| cases | 617.253328 | 563.916470 | 579.930730 | 591.530991 | 1.5 |
| deaths | 348.888286 | 325.060618 | 338.583979 | 348.488064 | 1.25 |

Lengths `L = [8, 7, 7, 7]` and interval midpoints `u = [4.5, 12.0, 19.0, 26.0]` are measured in days after the anchor. Generate 120,000 joint case/death paths:

```text
s_report = max(0.10, sqrt(log(1+sample_daily_CV^2/7)))
B[0] = 0; u[0] = 0
B[h]-B[h-1] ~ Normal(0, (u[h]-u[h-1])/7)
shock[h] = 0.10*Z_level + 0.10*A(u[h])*Z_trend + 0.08*B[h]
           + s_report*sqrt(7/L[h])*E[h]
new[h] = floor(M[h]*exp(selected_scale*shock[h])+0.5)
cumulative[h] = anchor + sum(new[1:h])
```

Here Normal uses mean and variance. Independent standard-normal component families supply level, trend, random-walk innovations and interval reporting noise. Level and trend draws persist across horizons; the random walk accumulates. Corresponding case/death Gaussian components have correlation 0.60, a judgmental reporting dependence. The final implementation creates death normals as `0.60*case_normal + sqrt(1−0.60²)*independent_normal`. This does not impose a biological fatality fraction or a lag. Centers are medians before rounding, with no lognormal mean correction.

Pathwise cumulative deaths are capped at cumulative cases only when necessary; interval deaths can exceed interval cases. This guard activated **0** times out of 480,000 final path-intervals. Marginal calibration omits the cross-metric guard; the activation count measures its relevance in this run.

Marginal quantiles are order statistics `ceil(p*N)−1`, at p = .05, .10, …, .95, of the integer new or cumulative samples. `loX`/`hiX` use p = (50−X/2)/100 and (50+X/2)/100. Cumulative samples are formed by summing each path before quantiling. Quantiles therefore need not add across horizons; +1 is exactly the anchor translation. Positive increments make cumulative quantiles non-decreasing.

## Retrospective calibration and withheld endpoint

Calibration origins are Saturdays `2026-08-22` through `2026-10-03`, seven days apart. They use the current matching eight-day bridge and three seven-day intervals. Each origin fit reads only observations dated on or before that origin; exact observed target endpoints no later than **2026-10-11** enter scale selection. **2026-10-18**, the latest observed Sunday, is withheld. October 25 cannot serve as a holdout because no observation is supplied.

For each candidate scale use identical Gaussian draws within each metric/origin. Calculate `IS = hi−lo + 2/alpha*max(lo−y,0) + 2/alpha*max(y−hi,0)`, alpha = 1−coverage; `WIS = [0.5*abs(y−median) + sum(alpha/2*IS)]/9.5` over nine intervals. Normalize each score by that origin’s latest weekly addition, average across available new/cumulative targets, and select the lowest score among scales passing pooled 50%, 80%, 90% coverage floors. Stop rather than issue if none pass.

| Metric | Scale | Targets | 50% coverage | 80% coverage | 90% coverage | Normalized WIS | Pass |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cases | 1.0 | 44 | 54.5% | 75.0% | 84.1% | 0.211132 | False |
| cases | 1.25 | 44 | 65.9% | 77.3% | 95.5% | 0.216746 | False |
| cases | **1.5** | 44 | 70.5% | 95.5% | 100.0% | 0.227531 | True |
| cases | 1.75 | 44 | 75.0% | 100.0% | 100.0% | 0.241625 | True |
| cases | 2.0 | 44 | 77.3% | 100.0% | 100.0% | 0.258912 | True |
| cases | 2.5 | 44 | 84.1% | 100.0% | 100.0% | 0.300467 | True |
| cases | 3.0 | 44 | 95.5% | 100.0% | 100.0% | 0.349822 | True |
| cases | 4.0 | 44 | 100.0% | 100.0% | 100.0% | 0.470852 | True |
| deaths | 1.0 | 44 | 40.9% | 79.5% | 86.4% | 0.215651 | False |
| deaths | **1.25** | 44 | 52.3% | 84.1% | 95.5% | 0.219007 | True |
| deaths | 1.5 | 44 | 65.9% | 95.5% | 100.0% | 0.227816 | True |
| deaths | 1.75 | 44 | 72.7% | 100.0% | 100.0% | 0.240570 | True |
| deaths | 2.0 | 44 | 81.8% | 100.0% | 100.0% | 0.256337 | True |
| deaths | 2.5 | 44 | 86.4% | 100.0% | 100.0% | 0.295079 | True |
| deaths | 3.0 | 44 | 93.2% | 100.0% | 100.0% | 0.341790 | True |
| deaths | 4.0 | 44 | 100.0% | 100.0% | 100.0% | 0.456942 | True |

Cases: selected-scale pooled coverage for central 10%, 20%, …, 90% is 13.6%, 31.8%, 40.9%, 61.4%, 70.5%, 75.0%, 77.3%, 95.5%, 100.0%. By-horizon diagnostics (new and cumulative pooled) follow.

| Horizon | Targets | 50% coverage | 80% coverage | 90% coverage |
| --- | --- | --- | --- | --- |
| 1 | 14 | 71.4% | 100.0% | 100.0% |
| 2 | 12 | 66.7% | 83.3% | 100.0% |
| 3 | 10 | 70.0% | 100.0% | 100.0% |
| 4 | 8 | 75.0% | 100.0% | 100.0% |

Deaths: selected-scale pooled coverage for central 10%, 20%, …, 90% is 11.4%, 18.2%, 29.5%, 40.9%, 52.3%, 70.5%, 81.8%, 84.1%, 95.5%. By-horizon diagnostics (new and cumulative pooled) follow.

| Horizon | Targets | 50% coverage | 80% coverage | 90% coverage |
| --- | --- | --- | --- | --- |
| 1 | 14 | 42.9% | 85.7% | 100.0% |
| 2 | 12 | 41.7% | 75.0% | 83.3% |
| 3 | 10 | 80.0% | 90.0% | 100.0% |
| 4 | 8 | 50.0% | 87.5% | 100.0% |

These are in-sample calibration checks, with dependent overlapping forecasts and paired new/cumulative targets. Effective sample size is much smaller than the target count. One scale per metric avoids fitting nine separate coverage levels, but cannot guarantee calibration at each horizon or central interval. Method-family selection was informed by prior work, so the following held-out diagnostic is independent of scale fitting, not of every modeling judgment.

| Metric | Held-out bridge | Observed new | Median | Central 50% | Central 90% | WIS |
| --- | --- | --- | --- | --- | --- | --- |
| cases | 2026-10-10 → 2026-10-18 | 574 | 513 | 428–615 | 328–802 | 44.953 |
| deaths | 2026-10-10 → 2026-10-18 | 266 | 263 | 225–306 | 180–382 | 14.742 |

## Mounted prior comparison

The October 20 forecast targeted October 25, November 1, November 8 and November 15. Only October 25 has passed, but it has no observed endpoint in the frozen series. Exact forecast error, WIS and coverage are therefore **not scoreable**; October 24 is not substituted for October 25. The following partial counts are from the repository series and are lower bounds on October 25 under the no-downward-revision assumption:

| Metric | Type | Prior target | Partial date | Partial count | Prior median | Partial minus median | Prior central 50% | Prior central 90% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cases | new | 2026-10-25 | 2026-10-24 | 412 | 486 | -74 | 417–565 | 335–704 |
| cases | cumulative | 2026-10-25 | 2026-10-24 | 9964 | 10038 | -74 | 9969–10117 | 9887–10256 |
| deaths | new | 2026-10-25 | 2026-10-24 | 239 | 220 | 19 | 189–256 | 152–319 |
| deaths | cumulative | 2026-10-25 | 2026-10-24 | 4841 | 4822 | 19 | 4791–4858 | 4754–4921 |

Partial additions from October 18 to October 24 are `9964−9552 = 412` cases and `4841−4602 = 239` deaths. Deaths already exceed the prior full-interval median of 220 by 19; cases are still below the prior 486 median with one reporting day unobserved. This suggests upward pressure for deaths, but does not establish calibrated error or interval coverage at the target. This run responds through the updated death rate and positive trend, not an extra bias multiplier. Changes from the prior are the new anchor, updated case/death trends, eight-day bridge, matching Saturday calibration origins, and refitted scales. No exact resolved prior target is available to justify narrowing uncertainty or estimating systematic bias.

## Forecast results

| Sunday | Metric | New median | New central 90% | Cumulative median | Cumulative central 90% |
| --- | --- | --- | --- | --- | --- |
| 2026-11-01 | cases | 618 | 396–965 | 10582 | 10360–10929 |
| 2026-11-08 | cases | 565 | 308–1036 | 11155 | 10701–11903 |
| 2026-11-15 | cases | 580 | 284–1193 | 11746 | 11016–13032 |
| 2026-11-22 | cases | 593 | 265–1330 | 12348 | 11310–14299 |
| 2026-11-01 | deaths | 349 | 241–508 | 5190 | 5082–5349 |
| 2026-11-08 | deaths | 325 | 197–541 | 5519 | 5296–5860 |
| 2026-11-15 | deaths | 339 | 187–618 | 5862 | 5499–6453 |
| 2026-11-22 | deaths | 349 | 179–683 | 6215 | 5693–7108 |

Cases: central 90% widths are `[569, 728, 909, 1065]` for new and `[569, 1202, 2016, 2989]` for cumulative. Sum of new medians is `2356`; +4 cumulative median minus anchor is `2384`. The difference follows from quantiling after pathwise sums.

Deaths: central 90% widths are `[267, 344, 431, 504]` for new and `[267, 564, 954, 1415]` for cumulative. Sum of new medians is `1362`; +4 cumulative median minus anchor is `1374`. The difference follows from quantiling after pathwise sums.

The eight-day bridge has greater exposure than the later weekly increments, so a lower +2 new median than +1 would not indicate falling daily rates. Its reporting-noise component scales with the interval length. Uncertainty then grows with shared growth error and persistent future deviations, and cumulative uncertainty retains all prior increments. The spread is about reported counts: no under-ascertainment correction or forecast of unreported infections is made. Downward cumulative revisions are outside the nonnegative-increment model.

## Named judgments and reproduction

| Parameter | Value | Basis |
| --- | --- | --- |
| weekly_window_days | `7` | Full weeks reduce report-day noise. |
| trend_lookback_weeks | `3` | Three recent weeks balance recency and noise; inherited method family. |
| trend_shrinkage | `0.75` | Judgmental shrinkage toward zero, retained from prior method. |
| trend_half_life_weeks | `2.0` | Statistical regularization of extrapolated growth, not a biological duration. |
| last_week_center_offset_days | `3.0` | Center of seven discrete days ending at the anchor is three days earlier. |
| daily_variation_lookback_days | `28` | Four reporting cycles; exact consecutive-day pairs only. |
| weekly_report_log_sd_floor | `0.1` | Avoid false certainty from unusually smooth reports; then calibrated. |
| level_log_sd | `0.1` | Shared uncertainty in starting rate; then calibrated. |
| weekly_growth_log_sd | `0.1` | Shared uncertainty in growth; then calibrated. |
| process_log_sd_per_sqrt_week | `0.08` | Persistent future deviations; then calibrated. |
| case_death_gaussian_correlation | `0.6` | Judgmental positive shared reporting dependence, not a fitted biological link. |
| explicit_intervention_log_adjustment_per_week | `0.0` | No separately identified effect magnitude, coverage or timing. |
| prior_error_log_adjustment | `0.0` | No resolved exact prior horizon in this frozen vintage. |
| under_ascertainment_multiplier | `1.0` | Target is reported counts only. |
| backlog_or_right_edge_adjustment | `0.0` | Aggregate series does not identify a defensible correction. |
| calibration_first_origin | `"2026-08-22"` | Saturday origins match current anchor; all variability windows exclude July 22 jump. |
| calibration_origin_stride_days | `7` | One origin per week, with matching 8/7/7/7-day intervals. |
| holdout_endpoint_weeks | `1` | Reserve latest available Sunday from scale selection. |
| calibration_scale_grid | `[1.0, 1.25, 1.5, 1.75, 2.0, 2.5, 3.0, 4.0]` | Broadening-only grid retained from prior method. |
| coverage_floors | `{"50": 0.5, "80": 0.8, "90": 0.9}` | Pooled 50/80/90 percent coverage screen; not a guarantee of future coverage. |
| scale_selection | `"minimum_normalized_WIS_among_passing"` | Penalize unnecessary width after coverage screening. |
| calibration_paths | `8000` | Common random numbers across scales reduce ranking noise. |
| final_paths | `120000` | Large coherent Monte Carlo sample for integer quantiles. |
| seed | `20261027` | Run-specific reproducibility. |
| calibration_seed_offset | `1000` | Separate random stream family. |
| calibration_metric_seed_stride | `100` | Separate marginal streams. |
| final_seed_offset | `10000` | Separate final joint simulation stream. |
| holdout_seed_offset | `20000` | Separate diagnostic stream; no retuning. |
| rounding | `"floor(x+0.5)"` | Nonnegative integer reports. |
| quantile_method | `"inverse_empirical_CDF"` | Order statistic preserves exact anchor translation. |
| missing_count_policy | `"exact_endpoints_only"` | Missing reports are unobserved, not zero; no interpolated endpoints. |
| death_case_guard | `"cumulative_deaths_le_cumulative_cases"` | Logical cumulative bound, without a fixed fatality ratio. |

The complete calculation, reasoning renderer and structural validator are in [reasoning/code/2026-10-27_numbers_forecast.py](code/2026-10-27_numbers_forecast.py), using only Python’s standard library. The [audit JSON](code/2026-10-27_numbers_forecast_audit.json) records parameters, input and code SHA-256 hashes, fitted centers, all selected-scale calibration targets/quantiles, coverage diagnostics, holdout results, prior comparison and every output row. All CSV values are generated; none are typed as forecasts.

Seeds are `seed + calibration_seed_offset + metric_index*calibration_metric_seed_stride + origin_index` for calibration, `seed + holdout_seed_offset + metric_index` for holdout, and `seed + final_seed_offset` for the paired final simulation. Quantiles use exact integer order-statistic indices. Code files have ordinary non-executable permissions.

```bash
python reasoning/code/2026-10-27_numbers_forecast.py --check forecasts/numbers/2026-10-27_full.csv
```

Without `--check`, the script writes CSV, Markdown and audit using the next free common `_vN` suffix. `--check` recomputes all values and compares every CSV field without writing forecast artifacts.

**Self-check: PASS.** Exactly 16 unique DRC metric × type × horizon rows; exact requested header; Sundays strictly after the runtime date; eight-day +1 bridge and seven-day later increments; nonnegative integer and ordered quantiles; cumulative quantiles at least the anchor and non-decreasing; +1 quantiles exactly anchor plus new quantiles. Path arithmetic and cumulative deaths ≤ cases are checked during simulation. Source and cutoff limitations are documented above.
