Forecast issued **2026-09-29**, using the frozen information cutoff **2026-09-29T08:48:40Z**. Final output: [forecasts/numbers/2026-09-29_full_v3.csv](../forecasts/numbers/2026-09-29_full_v3.csv). This forecasts population-level **reported confirmed cases and reported confirmed deaths in DRC**, separately. It does not estimate infections, under-ascertainment, spillover, individual risk, or a probability of a curve-shape change.

The reference is [data/processed/DRC_numerical_data_daily.csv](../data/processed/DRC_numerical_data_daily.csv), specifically `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. All current-outbreak counts in this document and the forecast come from that repository file. The latest observation of either metric on or before the cutoff is **2026-09-26**; both metrics are observed that day: **8,067 cases and 3,901 deaths**. The anchor is not extrapolated to the issue date. The frozen run context is [run-context.json](../run-context.json), source commit `116c22208607e19150d5e65a1d33b405b55ca498`; the bundle availability time equals the cutoff. There are no row-level publication timestamps, so pre-cutoff availability relies on the frozen-bundle contract, not a claim to have independently reconstructed publication vintages.

Directory discovery found the latest prior reasoning, [2026-09-22_numbers-forecast-full.md](2026-09-22_numbers-forecast-full.md), and the mounted [2026-09-22 forecast CSV](../prior_forecasts/numbers/2026-09-22_full.csv). There were no newer prior-date artifacts. Only DRC rows are used here. The same-day unsuffixed and `_v2` outputs are retained calibration drafts; `_v3` is the final forecast, preserving the required rerun suffix convention.

The [in-repository metadata](../data/processed/DRC_numerical_data_daily_metadata.json) identifies [INSP SitRep 135, dated September 26](https://insp.cd/sitrep-n135-mve-bdbv-26-09-2026/) and the upstream [case](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [death](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv) series. These are provenance links copied from local metadata, not remotely fetched count inputs. The metadata's top-level `checked_at` is stale (July 17 despite September entries); the supplied runtime contract governs availability. Known local source disagreements are August 8, when the metadata records upstream cases/deaths of 4,209/1,916 versus the selected series values 4,294/1,960, and August 25, when upstream deaths 2,755 differ from the selected series value 2,744. The combined DRC series takes precedence throughout. No web count replaces or revises it.

Only the following external findings inform the forecast. All were accessed September 29, 2026, and their stated publication dates precede the issue cutoff. Search-result excerpts and the safe population-level portions were used; no operational material was retained or used.

| Source and publication date | High-level finding used and consequence |
|---|---|
| [WHO Disease Outbreak News, September 25, 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON618) | National recent reporting declines coexist with regional heterogeneity. Conflict, displacement and access constraints impede response and surveillance. This supports damping the recent national trend and retaining substantial uncertainty. Its comparable September 23 national totals agree with the repository; the model still reads only the repository. |
| [WHO Africa response-plan announcement, September 4, 2026](https://afro.who.int/fr/countries/democratic-republic-of-congo/news/la-rdc-et-ses-partenaires-lancent-un-plan-revise-de-180-jours-pour-intensifier-la-reponsea?form=FUNKUKTZPCK) | A revised coordinated public-health response was announced. An announcement is not a measured effect size or a basis for assigning a new national turning date. |
| [Hyndman and Athanasopoulos, Forecasting: Principles and Practice, third edition (2021), section 8.2](https://otexts.com/fpp3/holt.html) | Damping a recent trend avoids indefinite extrapolation. This motivates the statistical design, not a claim that this custom model is fitted Holt exponential smoothing or that the chosen damping parameter is externally estimated. |
| [Bracher et al., Evaluating epidemic forecasts in an interval format, preprint May 26, 2020; journal publication February 12, 2021](https://arxiv.org/abs/2005.12881) | Central prediction intervals can be evaluated with weighted interval score, balancing sharpness and errors outside intervals. The code uses that score in retrospective calibration. |

The first four Sundays strictly after the forecast date are below. `+1 new` includes every report after September 26 through October 4, including the unobserved days before issuance; no missing day is filled with an observed zero. Subsequent new counts cover seven days each.

| Horizon | Sunday | Days from anchor | New-count interval, inclusive |
|---|---|---:|---|
| +1 | 2026-10-04 | 8 | September 27–October 4 |
| +2 | 2026-10-11 | 15 | October 5–11 |
| +3 | 2026-10-18 | 22 | October 12–18 |
| +4 | 2026-10-25 | 29 | October 19–25 |

The recent endpoint arithmetic is as follows; all values are differences of the two named columns in the DRC file. Missing intermediate reports do not invalidate a complete endpoint difference.

| Week ending | Cumulative cases | New cases over preceding seven days | Cumulative deaths | New deaths over preceding seven days |
|---|---:|---:|---:|---:|
| August 29 | 6,041 | 527 | 2,911 | 269 |
| September 5 | 6,604 | 563 | 3,175 | 264 |
| September 12 | 7,200 | 596 | 3,475 | 300 |
| September 19 | 7,672 | 472 | 3,699 | 224 |
| September 26 | 8,067 | 395 | 3,901 | 202 |

Cases decreased by `472/596 − 1 = −20.8%` and then `395/472 − 1 = −16.3%` across the last two weekly comparisons. Death additions decreased by `224/300 − 1 = −25.3%` and then `202/224 − 1 = −9.8%`. Thus a modest continuation of the observed decline is supported; no future turning point is imposed. The daily series alone cannot distinguish a change in incidence from altered reporting intensity, delayed confirmation or backlog release. A July 22 step adds 369 cases and 236 deaths; this is consistent with a possible reporting artifact but is not proof of a backlog. It is outside the final fitting window and outside the three-week fitting windows of calibration origins. September 16 has a missing death entry; daily noise estimation excludes pairs touching it, while weekly endpoint totals remain usable. No upward correction for right-edge incompleteness, report expansion, or hidden infections is applied.

The cumulative reported death/case ratio is `3901/8067 = 48.36%`; the latest weekly addition ratio is `202/395 = 51.14%`. These are descriptions of reports, not cohort fatality estimates. Deaths have their own recent rate, trend and dispersion. Neither a fixed CFR nor a one-week biological lag is imposed: these aggregate data cannot identify a defensible cohort delay distribution. This also avoids interpreting the earlier forecast's one-week lag as established evidence.

Response effects may already contribute to the observed reporting trend. WHO describes both ongoing public-health efforts and obstacles to their effectiveness. Its September 25 summary does not establish a quantified near-term national benefit from an approved Bundibugyo-specific pharmaceutical intervention. The code therefore sets `explicit_intervention_log_adjustment = 0.0`: this means no additional separately quantified effect, not that public-health or pharmaceutical actions are assumed unable to help. No onset date, efficacy, coverage, or effect on death risk is inferred from an announcement. Changes that are not identified in the observed series are represented by predictive uncertainty, rather than a separately imposed intervention scenario.

The complete executable method is [reasoning/code/2026-09-29_numbers_forecast_v3.py](code/2026-09-29_numbers_forecast_v3.py). It uses only Python's standard library; the run used Python 3.12.14. The [audit JSON](code/2026-09-29_numbers_forecast_audit_v3.json) stores the input and script SHA-256 hashes, runtime contract, all parameters, fitted values, every calibration candidate, all scored observations and quantiles, and validation results. Reproduce from the repository root with:

```text
python reasoning/code/2026-09-29_numbers_forecast_v3.py
```

A fresh run preserves existing outputs and takes the next free suffix; numerical values reproduce using the same Python random-number implementation. The code does not fetch any web data. Every one of the CSV's 304 count entries is an empirical quantile of the generated joint paths, not a manually entered forecast value.

For each metric, let `W = (Wold, Wmiddle, Wlatest)` be the three most recent disjoint seven-day endpoint additions, oldest first. Set the daily rate `r = Wlatest/7`, and the weekly log trend `g = 0.75 × log(Wlatest/Wold)/2`. This equals shrinking the mean of the two successive weekly log ratios by 25%; the middle week enters those two ratios and cancels algebraically. Here:

```text
cases:  W = (596, 472, 395); r = 56.428571; g = −0.154258089
deaths: W = (300, 224, 202); r = 28.857143; g = −0.148318041
```

These correspond to undamped weekly multipliers 0.857051 and 0.862157; damping weakens their extrapolated effect over time. Let `lambda = log(2)/2` and, for day `t` after the anchor, define `A(t) = 3/7 + (1 − exp(−lambda × t/7))/lambda`. The `3/7` term moves from the center of the last observed seven-day window to its endpoint. The continuous trend is then damped with a two-week half-life. For interval `h`, the deterministic central count is `M[h] = sum_t r × exp(g × A(t))`, summed over its 8 or 7 days. Calculated values are:

| Metric | M[1] | M[2] | M[3] | M[4] |
|---|---:|---:|---:|---:|
| Cases | 387.816844 | 303.353096 | 282.146772 | 268.060922 |
| Deaths | 199.483817 | 156.715770 | 146.168473 | 139.145701 |

The predictive distribution adds multiplicative uncertainty at the reporting-interval level. For each path and metric, draw a standard normal level error `ZL`, a standard normal trend error `ZG`, independent interval reporting errors `E[h]`, and a Gaussian random walk `B[h]` sampled at interval midpoints `u[h] = (4.5, 12, 19, 26)` days after the anchor. `B[0] = 0`, with independent increments of variance `(u[h] − u[h−1])/7`, using `u[0] = 0` for the first increment. The notation for initial indices is implemented explicitly by `previous_mid = 0` in the code. Then:

```text
shock[h] = 0.10 ZL + 0.10 A(u[h]) ZG + 0.08 B[h]
           + s_report × sqrt(7 / interval_length[h]) × E[h]
new[h] = floor(M[h] × exp(scale[metric] × shock[h]) + 0.5)
cumulative[h] = observed_anchor[metric] + sum(new[1:h])
```

This is a rounded lognormal model for aggregate reported additions. It is not a transmission model. Zero-centered log errors specify medians, not means; no lognormal mean correction is intended. The shared level, trend and random walk induce positive dependence across horizons. The fresh reporting errors allow temporary interval-specific discrepancies. Corresponding Gaussian errors for cases and deaths have correlation 0.60; the metric marginals remain separately fitted and calibrated. Counts are not restricted to identical quantile ranks across horizons or metrics. A guard limits simulated cumulative deaths to simulated cumulative cases, without limiting new deaths to same-interval new cases; it affected **zero** of the final simulated interval pairs.

The reporting log standard deviation is `max(0.10, sqrt(log(1 + daily_CV²/7)))`. `daily_CV` is the sample standard deviation divided by the mean of available nonnegative consecutive-day increments over the preceding 28 days. Missing-day pairs are excluded without interpolation. Cases use 28 pairs, CV 0.222726 and `s_report = 0.100000`; deaths use 26 pairs, CV 0.275513 and `s_report = 0.103853`. Scaling by `sqrt(7/L)` allows longer intervals to average transient reporting variability, while cumulative drift and process uncertainty continue to grow with elapsed time.

All judgment calls are named in the code's `PARAMS`; their grounds and limitations are explicit below. Structural constants such as seven-day weeks, four horizons, the required quantile grid and calendar Sundays follow the user specification.

| Named parameter | Value | Rationale |
|---|---|---|
| `weekly_window_days`, `trend_lookback_weeks` | 7, 3 | Weekly differencing reduces daily report noise; three recent weeks adapt to the two successive declines. |
| `trend_shrinkage` | 0.75 | Partial shrinkage toward stable reporting avoids taking short-term decreases at face value. A judgment, not an estimated intervention effect. |
| `trend_half_life_weeks` | 2 | Weakens persistent extrapolation within the forecast window. Statistical damping, not a biological time parameter. |
| `last_week_center_offset_days` | 3 | Last seven observed days run from anchor minus six through anchor; their center is anchor minus three. |
| `daily_variation_lookback_days` | 28 | A recent window with enough daily pairs to estimate reporting variation. |
| `weekly_report_log_sd_floor` | 0.10 | Retains interval noise despite smooth recent reports; does not infer actual completeness. |
| `level_log_sd`, `weekly_growth_log_sd` | 0.10, 0.10 | Initial uncertainty in the baseline and extrapolated trend; their overall magnitude is recalibrated retrospectively. |
| `process_log_sd_per_sqrt_week` | 0.08 | Allows future rate deviations shared across later intervals. |
| `case_death_gaussian_correlation` | 0.60 | Moderate positive dependence from common reporting conditions; not identified precisely by the available series. It does not alter either unconstrained marginal. |
| `explicit_intervention_log_adjustment` | 0 | No separately identified quantitative effect beyond the trend; reasoning above. |
| `calibration_first_origin`, `calibration_origin_stride_days`, `calibration_bridge_days` | August 15, 7, 8 | Recreate the Saturday-anchor/eight-day bridge setting; start after the July reporting step is outside fitting windows. |
| `calibration_pooling` | Separately by metric; combine types and horizons within a metric | Avoid allowing better case performance to hide weak death calibration. Limited sample size prevents reliable per-horizon calibration. |
| `calibration_scale_grid` | 1, 1.25, 1.5, 1.75, 2, 2.5 | Broadening-only uncertainty candidates; no shrinkage below the uncertainty floors. |
| `calibration_min_coverage_50`, `_80`, `_90` | 0.50, 0.80, 0.90 | Screen out candidates that under-cover these central intervals in the pooled historical sample, then minimize normalized WIS. |
| `calibration_paths`, `final_paths`, `seed` | 6,000; 100,000; 20260929 | Reproducible Monte Carlo approximation. Calibration seed is base plus origin index plus one; common random numbers compare scales. |
| `rounding`, `quantiles` | Nearest nonnegative integer; inverse empirical CDF | Retains integer counts and exact translation of first-horizon cumulative quantiles. |
| `death_cumulative_cap_at_cases` | True | Maintains the cumulative subset relationship; no effect in this run. |

Retrospective calibration fits each origin using only earlier observations in the frozen series. Origins are August 15, 22, 29 and September 5, 12. Only fully observed Sunday endpoints are scored: five at +1, four at +2, three at +3 and two at +4. This gives 14 resolved horizon targets per metric, evaluated as both new and cumulative: 28 scores per metric. It does **not** mean 28 independent observations. Revisions in this single frozen series may make the results more favorable than true real-time validation; original historical publication vintages are unavailable.

For a central coverage `c`, let `alpha = 1 − c`, with bounds `l,u`. The interval score is `IS = u−l + 2/alpha × max(l−y,0) + 2/alpha × max(y−u,0)`. With the nine requested intervals, `WIS = (0.5 × abs(y−median) + sum(alpha/2 × IS))/9.5`. Each score is divided by that origin's latest observed weekly addition to compare the two output types without basing normalization on the future outcome. Among scales passing the 50%, 80%, and 90% coverage floors, the code selects the lowest mean normalized WIS **for each metric separately**. If none passed, it would use the largest candidate and expose that limitation in the audit; both metrics have passing candidates here.

Selected uncertainty multipliers are **1.0 for cases and 1.5 for deaths**. Mean normalized WIS is respectively 0.194084 and 0.329789. The initial pooled-scale draft covered only 33.9% of observations with its nominal 50% band. A second pooled calibration met that aggregate target but still obscured lower death coverage. The final separate-metric calibration addresses that issue. This is calibration on a small, correlated retrospective sample, not a guarantee of nominal prospective coverage.

| Nominal central interval | Case coverage, final calibration | Death coverage, final calibration |
|---:|---:|---:|
| 10% | 14.3% | 0.0% |
| 20% | 21.4% | 10.7% |
| 30% | 28.6% | 14.3% |
| 40% | 32.1% | 32.1% |
| 50% | 50.0% | 64.3% |
| 60% | 71.4% | 71.4% |
| 70% | 78.6% | 82.1% |
| 80% | 92.9% | 92.9% |
| 90% | 100.0% | 100.0% |

The narrow death intervals remain weakly calibrated, whereas the outer intervals are conservative in this sample. There is too little independent evidence to correct each of nine probability levels separately without substantial overfitting. The CSV therefore reports honest model marginal quantiles at every required level, with this limitation visible rather than claiming demonstrated calibration of every interval. It is also too thin to identify provincial aggregation effects, reporting-delay distributions, outcome lags, or quantitative intervention coefficients.

The mounted September 22 forecast's +1 target, September 27, has passed in calendar time, but September 27 is absent from the current series. Thus **none of its Sunday targets can yet be scored exactly**. Partial follow-up from its September 19 anchor through September 26 adds `8067−7672 = 395` cases and `3901−3699 = 202` deaths in seven days. Its eight-day +1 medians were 475 and 225. A purely rate-normalized diagnostic gives `475×7/8 = 415.625` and `225×7/8 = 196.875`, compared with which the partial observations are −5.0% and +2.6%. This rescaling is not an observed Sunday outcome, does not define prior interval coverage, and is not included in calibration. It supports updating to the latest lower case rate, while offering no evidence of a large death-rate forecast miss. Relative to that prior, the final method explicitly accounts for the eight-day bridge, uses separately fitted death dynamics, and produces a genuine simulated joint distribution instead of summing same-rank marginal quantiles.

Selected final marginal results are below; the CSV contains all central 10%, 20%, …, 90% intervals.

| Sunday | Metric | New median | New central 90% | Cumulative median | Cumulative central 90% |
|---|---|---:|---|---:|---|
| October 4 | cases | 388 | 288–523 | 8,455 | 8,355–8,590 |
| October 11 | cases | 304 | 202–454 | 8,761 | 8,572–9,021 |
| October 18 | cases | 283 | 174–456 | 9,046 | 8,759–9,458 |
| October 25 | cases | 268 | 156–460 | 9,317 | 8,926–9,900 |
| October 4 | deaths | 200 | 127–314 | 4,101 | 4,028–4,215 |
| October 11 | deaths | 157 | 86–288 | 4,261 | 4,124–4,484 |
| October 18 | deaths | 147 | 71–302 | 4,410 | 4,204–4,767 |
| October 25 | deaths | 140 | 62–314 | 4,554 | 4,274–5,063 |

The case new-count 90% widths are 235, 252, 282 and 304; death widths are 187, 202, 231 and 252. Cumulative widths grow to 974 cases and 789 deaths by +4. Wider relative uncertainty at later horizons reflects shared trend uncertainty and accumulated process deviations, despite falling central additions. The +1 bridge has eight days of exposure instead of seven and therefore has a larger central total than a comparable seven-day interval. The outer tails allow higher report rates without a separately imposed turning point.

Each cumulative **path** equals the anchor plus its own increments. Marginal quantiles generally do not add. For example, the case sum of new medians is `388+304+283+268 = 1243`, while the median total increase is `9317−8067 = 1250`. For deaths those quantities are `200+157+147+140 = 644` and `4554−3901 = 653`. Only +1 has exact matching-quantile addition, including medians `8067+388 = 8455` and `3901+200 = 4101`. Quantiles use the sorted draw at index `ceil(p×100000)−1`, for `p = 0.05,0.10,…,0.95`: `lo90` is the fifth percentile, `lo10` the forty-fifth, `median` the fiftieth, and upper bounds are symmetric probability levels.

Validation succeeded for all 100,000 joint paths and the exported file: exact requested header; 16 unique metric/type/horizon rows; DRC only; all 19 count quantiles per row nonnegative integers and ordered; first four strictly future Sundays; correct day offsets and 8/7/7/7-day intervals; cumulative values above anchors and nondecreasing across horizons; exact +1 quantile translation; and pathwise cumulative arithmetic. Run the independent file-read validation with:

```text
python reasoning/code/2026-09-29_numbers_forecast_v3.py --validate forecasts/numbers/2026-09-29_full_v3.csv
```
