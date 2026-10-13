# DRC reported confirmed-count forecast — 2026-10-13

Issued using the frozen cutoff **2026-10-13T00:38:29Z**, from `run-context.json` and `bundle-metadata.json`. The targets are population-level reported confirmed cases and confirmed deaths in DRC. These are nominal central predictive intervals, retrospectively calibrated on a small, overlapping sample; exact future coverage is not established.

CSV: [forecasts/numbers/2026-10-13_full.csv](../forecasts/numbers/2026-10-13_full.csv). Reproducible code: [reasoning/code/2026-10-13_numbers_forecast.py](code/2026-10-13_numbers_forecast.py). Full parameters, source hashes, calibration scores, and all output rows: [reasoning/code/2026-10-13_numbers_forecast_audit.json](code/2026-10-13_numbers_forecast_audit.json).

## Evidence and source discipline

The only current-outbreak count input is [the processed DRC series](../data/processed/DRC_numerical_data_daily.csv), using `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. The latest date with either count is **2026-10-10**. Both are present: **8,978 cases and 4,336 deaths**. Dates through the cutoff were eligible; the frozen bundle establishes availability because individual publication timestamps are not supplied. No later web report or external case/death number updates this anchor.

Directory discovery found the latest prior reasoning at `reasoning/2026-10-06_numbers-forecast-full.md` and the mounted prior forecast at `prior_forecasts/numbers/2026-10-06_full.csv`. Its referenced code/audit files are not mounted. The model has been independently implemented and refitted; prior forecast values are used only for comparison.

The [repository metadata](../data/processed/DRC_numerical_data_daily_metadata.json) records parser/source disagreements. For example, its October 6 conflict has parser values 4 cases / 2 deaths versus retained national-series values 8,728 / 4,205. October 1, 4, and 5 have similar small parser totals; these are not substituted for the designated national cumulative series. The metadata also records an August 25 death discrepancy (2,755 versus the retained 2,744). Its top-level `checked_at` is stale; the pipeline issue time governs the frozen data. The WHO September 23 national endpoint agrees with the repository at that common date, but web counts are not inputs. No additional numerical reconciliation is inferred.

Web research was restricted to population-level qualitative excerpts and statistical forecasting methods, accessed **2026-10-13**. Only dated information published before the issue cutoff is used. Operational material and linked guidance were excluded. The response feature date is checked against WHO’s dated index because search-engine relative dates are inconsistent.

| Source / publication date | Safe use |
|---|---|
| [WHO Disease Outbreak News DON618](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON618) — 2026-09-25 | Only qualitative geographic heterogeneity and conflict, displacement, access, and surveillance constraints. No web counts used. |
| [WHO AFRO: Scaling up to stay ahead of the Ebola outbreak](https://afro.who.int/countries/democratic-republic-of-congo/news/scaling-stay-ahead-ebola-outbreak) — 2026-09-30 | Only qualitative response scale-up and fragile progress amid persistent transmission and new hotspots. |
| [WHO AFRO emergencies index (date cross-check for the preceding feature)](https://afro.who.int/health-topics/emergencies) — 2026-09-30 entry | Only the dated September 30 feature listing; later or undated material not used. |
| [Hyndman and Athanasopoulos, Forecasting: Principles and Practice, section 8.2](https://otexts.com/fpp3/holt.html) — 2021, third edition | General motivation for damped trend extrapolation; no numerical parameter imported. |
| [Bracher et al., Evaluating epidemic forecasts in an interval format](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008618) — 2021-02-12 | Weighted interval score (WIS) and empirical interval coverage for retrospective evaluation. |

## Forecast frame and recent dynamics

| Horizon | Sunday | Days from anchor | New interval, inclusive |
|---|---|---:|---|
| +1 | 2026-10-18 | 8 | 2026-10-11 to 2026-10-18 (8 days) |
| +2 | 2026-10-25 | 15 | 2026-10-19 to 2026-10-25 (7 days) |
| +3 | 2026-11-01 | 22 | 2026-10-26 to 2026-11-01 (7 days) |
| +4 | 2026-11-08 | 29 | 2026-11-02 to 2026-11-08 (7 days) |

The first horizon bridges October 11–18. Missing reports after the anchor are unobserved, not zero. October 7 and 8 also have blank confirmed-count fields. The October 6–9 increase is 186 cases and 110 deaths across three days; it is not assigned to October 9 as a one-day incidence spike. Weekly endpoints include the entire increase without inventing missing daily observations.

| Week ending | Cumulative cases | Weekly cases | Cumulative deaths | Weekly deaths |
|---|---:|---:|---:|---:|
| 2026-09-19 | 7672 | — | 3699 | — |
| 2026-09-26 | 8067 | 395 | 3901 | 202 |
| 2026-10-03 | 8544 | 477 | 4114 | 213 |
| 2026-10-10 | 8978 | 434 | 4336 | 222 |

Cases: weekly changes are `477/395 - 1 = 20.76%` and `434/477 - 1 = -9.01%`. The baseline daily rate is `434/7 = 62.000000`. The shrunken weekly log trend is `0.75 × log(434/395)/2 = 0.03530954`, a multiplier of `1.035940` before further horizon damping.

Deaths: weekly changes are `213/202 - 1 = 5.45%` and `222/213 - 1 = 4.23%`. The baseline daily rate is `222/7 = 31.714286`. The shrunken weekly log trend is `0.75 × log(222/202)/2 = 0.03540363`, a multiplier of `1.036038` before further horizon damping.

The latest case week is below the preceding week but above the week before it; death additions rise modestly. Neither provides sufficient evidence to impose a new turning point. Cumulative death/case ratio is `4336/8978 = 48.30%`; the latest weekly addition ratio is `222/434 = 51.15%`. These are reported aggregate ratios, not cohort CFR estimates. Deaths have a separate baseline, growth, and uncertainty scale; no fixed CFR or biological case-to-death lag is inferred.

The historical July 22 jump is 369 cases and 236 deaths in the repository. It may reflect reporting artifacts, but that cannot be established here. It is outside the final fit and all calibration trend windows; it remains within the first calibration origin’s 28-day daily-variation window. Missing observations are omitted from daily variability estimation, never filled with zeros. The final 28-day window has 25 valid consecutive-day differences per metric.

Response scale-up can contribute to the observed trend, while geographic heterogeneity and access constraints can obscure it. The admissible evidence does not identify a separate quantitative pharmaceutical or nonpharmaceutical effect, its timing, or its coverage within these four weeks. `explicit_intervention_log_adjustment_per_week = 0` therefore adds no separately quantified effect; it does not assume interventions are ineffective or exclude their effects from reported data. Potential changes are represented by uncertain levels, growth, and persistent deviations. No inferred testing scale-up, backlog redistribution, right-edge correction, or under-ascertainment multiplier is applied: the data cannot identify one.

## Calculation and joint predictive distribution

For each metric and anchor, `W` contains three disjoint seven-day differences. Define:

```text
r = W_latest / 7
g = 0.75 × log(W_latest / W_oldest) / 2
lambda = log(2) / 2
A(t) = 3/7 + (1 - exp(-lambda × t/7)) / lambda
M[h] = sum(t=a[h]..b[h]) r × exp(g × A(t) + delta × t/7)
delta = 0
```

The 3/7 offset moves from the center of the last observed week to its endpoint. Damping weakens extrapolated log growth with a two-week half-life; this is statistical, not a biological parameter. The oldest/latest log contrast uses all three weeks’ endpoint span and is equivalent to the slope through equally spaced log weekly totals; the middle week informs interpretation and checking.

| Metric | Rate/day | Log growth/week | M1 | M2 | M3 | M4 |
|---|---:|---:|---:|---:|---:|---:|
| cases | 62.000000 | 0.03530954 | 513.667 | 461.072 | 468.765 | 474.283 |
| deaths | 31.714286 | 0.03540363 | 262.776 | 235.886 | 239.832 | 242.663 |

For interval midpoints `u = (4.5, 12, 19, 26)` and lengths `L = (8, 7, 7, 7)`, simulate:

```text
s_report = max(0.10, sqrt(log(1 + daily_CV^2/7)))
B[0] = 0; B[h] - B[h-1] ~ Normal(0, (u[h]-u[h-1])/7), u[0] = 0
shock[h] = 0.10 Z_level + 0.10 A(u[h]) Z_trend + 0.08 B[h]
           + s_report sqrt(7/L[h]) E[h]
new[h] = floor(M[h] × exp(scale[metric] × shock[h]) + 0.5)
cumulative[h] = anchor[metric] + sum(new[1:h])
```

Here interval labels in the random-walk equation start at one. `Z_level`, `Z_trend`, and independent standard-normal report errors `E[h]` are independent component families. Level and trend shocks persist across all four intervals; the random walk creates further positive dependence. Corresponding case/death Gaussian components have correlation 0.60. This is a judgmental shared reporting dependence, not an estimated mechanistic relationship. No mean correction is made to lognormal shocks: M is a marginal median center before rounding and the rare guard. The standard deviation uses sample daily CV (ddof=1).

- cases: daily CV `0.216492`, `s_report = 0.100000`, selected scale `1.25`.
- deaths: daily CV `0.235286`, `s_report = 0.100000`, selected scale `1.50`.

The code generates 120,000 joint paths. The death increment is capped only when needed to keep cumulative deaths no greater than cumulative cases; this activated 0 times across 480,000 path-interval combinations. It does not constrain deaths to be below cases within an individual interval. Calibration uses the unguarded separate marginals; the audit gives the guard frequency so that this approximation is visible.

Each marginal quantile is `sorted_draws[ceil(p × N) - 1]`, with `p = .05, .10, ..., .95`. Central X% uses percentiles 50−X/2 and 50+X/2. All reported values are integers. Cumulative values are calculated on paths before quantiles are taken. Their quantiles therefore need not equal sums of marginal new quantiles; only +1 is an exact anchor translation.

## Retrospective calibration and its limits

Calibration origins are Saturdays August 15, 22, 29, September 5, 12, 19, and 26. Each fit uses only observations through its origin and the same 8/7/7/7-day structure, giving Sunday targets. Origins precede simulated issue dates by the same three days as the current anchor. Only exact observed endpoints are scored. The latest resolved target is October 4. There are 7, 6, 5, and 4 resolved targets at +1 through +4 respectively: 22 horizon outcomes, scored as both new and cumulative (44 dependent scores per metric). Retrospective inputs are the current data vintage; no archived release vintages exist to reproduce historical publication delays or revisions.

For central coverage c and alpha=1−c, `IS = upper−lower + 2/alpha × max(lower−y,0) + 2/alpha × max(y−upper,0)`. `WIS = [0.5 × abs(y−median) + sum((alpha/2) × IS)] / 9.5` across the nine intervals. Each WIS is normalized by the origin’s latest weekly addition, then averaged over new/cumulative targets. Using 8,000 draws and common random numbers across candidates, choose the lowest mean normalized WIS among scales meeting pooled 50%, 80%, and 90% coverage floors. Failure of every candidate stops the run rather than silently weakening the floors.

| Metric | Scale | 50% coverage | 80% coverage | 90% coverage | Normalized WIS | Passes |
|---|---:|---:|---:|---:|---:|---|
| cases | 1.00 | 47.7% | 81.8% | 88.6% | 0.21559 | False |
| cases | **1.25** | 65.9% | 88.6% | 97.7% | 0.22444 | True |
| cases | 1.50 | 70.5% | 95.5% | 100.0% | 0.23906 | True |
| cases | 1.75 | 75.0% | 100.0% | 100.0% | 0.25787 | True |
| cases | 2.00 | 79.5% | 100.0% | 100.0% | 0.27967 | True |
| cases | 2.50 | 88.6% | 100.0% | 100.0% | 0.33219 | True |
| cases | 3.00 | 95.5% | 100.0% | 100.0% | 0.39423 | True |
| cases | 4.00 | 100.0% | 100.0% | 100.0% | 0.55043 | True |
| deaths | 1.00 | 31.8% | 72.7% | 84.1% | 0.27747 | False |
| deaths | 1.25 | 43.2% | 84.1% | 95.5% | 0.28025 | False |
| deaths | **1.50** | 63.6% | 90.9% | 100.0% | 0.29058 | True |
| deaths | 1.75 | 70.5% | 100.0% | 100.0% | 0.30667 | True |
| deaths | 2.00 | 75.0% | 100.0% | 100.0% | 0.32728 | True |
| deaths | 2.50 | 81.8% | 100.0% | 100.0% | 0.37965 | True |
| deaths | 3.00 | 88.6% | 100.0% | 100.0% | 0.44539 | True |
| deaths | 4.00 | 95.5% | 100.0% | 100.0% | 0.61861 | True |

Selected cases coverage for nominal central 10%, 20%, …, 90%: 11.4%, 18.2%, 29.5%, 40.9%, 65.9%, 72.7%, 84.1%, 88.6%, 97.7%.

Selected deaths coverage for nominal central 10%, 20%, …, 90%: 11.4%, 22.7%, 29.5%, 40.9%, 63.6%, 72.7%, 81.8%, 90.9%, 100.0%.

These are in-sample uncertainty calibration diagnostics, not an independent validation claim. Overlapping horizons, new/cumulative dependence, few origins, and possible data revisions make the effective sample much smaller than 44. All nine levels cannot be defensibly calibrated separately; one scale per metric avoids nine-level fitting. No unsupported claim of exact nominal coverage is made. Shape and dependence remain judgmental.

## Mounted prior forecast comparison

- cases, prior Sunday 2026-10-11: exact endpoint observed = **False**. Through 2026-10-10, the increase from its October 2 anchor is `8978 − 8442 = 536`. The prior cumulative median was 9003, with central 90% interval 8798–9321; 25 additional reports would reach that median.
- deaths, prior Sunday 2026-10-11: exact endpoint observed = **False**. Through 2026-10-10, the increase from its October 2 anchor is `4336 − 4080 = 256`. The prior cumulative median was 4368, with central 90% interval 4237–4605; 32 additional reports would reach that median.

October 11 has passed, but neither confirmed-count endpoint is in the frozen repository; +2 onward have not passed. Thus zero mounted prior horizons can be scored exactly. October 10 totals are inside the prior October 11 outer intervals, but comparing partial totals with a later interval is not a coverage score. The remaining one-day additions required to reach the prior medians are plausible relative to recent reports, so this comparison supplies no defensible directional bias correction. Accordingly no prior-error adjustment is fitted. Relative to the prior method, the current run refreshes the anchor, updates three-week rates/trends, changes the bridge from nine to eight days, recalibrates with Saturday origins and newly resolved outcomes, and excludes missing-day pairs from daily variability. The prior selected scales were 1.50 for cases and 2.00 for deaths; the new selections are 1.25 and 1.50.

## Results and interval behavior

| Sunday | Metric | New median | New central 90% | Cumulative median | Cumulative central 90% |
|---|---|---:|---|---:|---|
| 2026-10-18 | cases | 514 | 354–746 | 9492 | 9332–9724 |
| 2026-10-25 | cases | 460 | 278–763 | 9958 | 9635–10446 |
| 2026-11-01 | cases | 469 | 256–854 | 10432 | 9915–11259 |
| 2026-11-08 | cases | 474 | 242–929 | 10911 | 10177–12146 |
| 2026-10-18 | deaths | 263 | 168–411 | 4599 | 4504–4747 |
| 2026-10-25 | deaths | 236 | 128–433 | 4839 | 4647–5154 |
| 2026-11-01 | deaths | 240 | 117–493 | 5083 | 4775–5618 |
| 2026-11-08 | deaths | 243 | 108–544 | 5329 | 4895–6139 |

Cases central 90% widths: new `[392, 485, 598, 687]`; cumulative `[392, 811, 1344, 1969]`. Summing new medians gives `1917`, while the +4 cumulative median increase is `10911 − 8978 = 1933`.

Deaths central 90% widths: new `[243, 305, 376, 436]`; cumulative `[243, 507, 843, 1244]`. Summing new medians gives `982`, while the +4 cumulative median increase is `5329 − 4336 = 993`.

The eight-day bridge includes October 11–12 before the forecast date and October 13–18 from the forecast date through Sunday. Its greater exposure increases counts; `sqrt(7/L)` averages transient interval noise over the longer interval. Later horizons accumulate shared growth and process uncertainty, widening relative new-count intervals and absolute cumulative intervals. Uncertainty is about future reported totals, including variable reporting; it is not an estimate of unreported infections.

## Named judgments and reproducibility

| Parameter | Value | Basis |
|---|---|---|
| `weekly_window_days`, `trend_lookback_weeks` | 7, 3 | Smooth report-day noise while retaining the recent reversal in case additions. |
| `trend_shrinkage` | 0.75 | Retain most short-term signal but shrink noisy three-week growth toward zero. |
| `trend_half_life_weeks`, `last_week_center_offset_days` | 2, 3 | Damped extrapolation; offset is the last-week midpoint. |
| `daily_variation_lookback_days` | 28 | Recent variability over several reporting cycles. |
| `weekly_report_log_sd_floor` | 0.10 | Preserve report noise when the observed series is smooth or missing some days. |
| `level_log_sd`, `weekly_growth_log_sd`, `process_log_sd_per_sqrt_week` | 0.10, 0.10, 0.08 | Base level, trend, and persistent uncertainty; empirically scaled, not biological constants. |
| `case_death_gaussian_correlation` | 0.60 | Moderate shared reporting dependence; no identifiable joint estimate. |
| `explicit_intervention_log_adjustment_per_week` | 0 | No separately identifiable quantitative intervention effect. |
| `calibration_first_origin`, `calibration_origin_stride_days` | 2026-08-15, 7 | Saturday anchors, recent historical behavior, July step outside trend windows. |
| `calibration_scale_grid` | 1, 1.25, 1.5, 1.75, 2, 2.5, 3, 4 | Broadening-only candidates; ample range to satisfy screening floors. |
| `coverage_floors`, `scale_selection` | 50/80/90% floors, then minimum normalized WIS | Balance missed intervals and width, with small-sample caveats. |
| `calibration_paths`, `final_paths` | 8,000; 120,000 | Monte Carlo approximation, deterministic seeds. |
| `seed`, stream offsets | 20261013; calibration +1000+100×metric_index+origin_index; final +10000 | Reproducibility and separate random streams. |
| `rounding`, `quantile_method` | floor(x+0.5); inverse empirical CDF | Integer counts and exact +1 translation. |
| `missing_counts`, `death_case_guard` | Exact endpoints; pathwise cumulative death bound | Preserve missingness and logical count coherence. |

No model selection or uncertainty parameter is changed after inspecting final forecast quantiles. The script stops for unavailable fit endpoints, nonpositive weekly increments, or failure of calibration floors. No executable permission is required and no external packages are needed.

```bash
python reasoning/code/2026-10-13_numbers_forecast.py --check forecasts/numbers/2026-10-13_full.csv
```

Default execution (without `--check`) writes the next free CSV/reasoning/audit version; existing artifacts are preserved. `--check` recomputes the calibration, joint simulation, and every CSV field without writing output. The audit stores input and script SHA-256 hashes plus every calibration target and selected-scale quantile.

**Self-check:** PASS: schema, 16 unique rows, dates, interval lengths, integer nonnegativity, quantile ordering, cumulative monotonicity, and +1 translation; path arithmetic checked during simulation.

This artifact forecasts reported counts only. It does not forecast curve-shape change, spillover, under-ascertainment, or individual outcomes.
