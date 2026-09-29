**DRC reported confirmed-count forecast, 2026-09-29**

Delivered CSV: `forecasts/numbers/2026-09-29_full_v3.csv`. This forecasts population-level reported confirmed cases and reported confirmed deaths, separately, as new and cumulative counts. It does not forecast a curve-shape event, spillover, infections, or an under-ascertainment multiplier. The issue cutoff is **2026-09-29T08:48:40Z**; the runtime date is **2026-09-29**, even though the last numerical observation is older. All surveillance evidence was frozen by that cutoff.

The common anchor is **2026-09-26: 8,067 confirmed cases and 3,901 confirmed deaths**, both reported on that date. Horizons are **4, 11, 18 and 25 October 2026**, the first four Sundays strictly after the forecast date. Days from anchor are **8, 15, 22 and 29**. New +1 covers **27 September–4 October inclusive (8 days)**, including the unreported days before issuance; new +2, +3 and +4 each cover seven days. Missing reports after September 26 are not treated as zeros or replaced with web figures.

All current-outbreak case and death values in this report, the fitting data, and retrospective outcomes derive exclusively from `data/processed/DRC_numerical_data_daily.csv`, columns `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. The metadata file `data/processed/DRC_numerical_data_daily_metadata.json` associates the anchor with [INSP SitRep 135, reporting September 26, 2026](https://insp.cd/sitrep-n135-mve-bdbv-26-09-2026/). Summary histories mark publication as September 27. The metadata's top-level `checked_at` is stale (July 17); it is not used as the information cutoff. No linked outbreak page or PDF was fetched for numerical inputs.

Directory discovery found the current `context_summary.json`, `spread_summary.json`, `npi_summary.json` and `pharma_summary.json` as the newest substantive consolidated inputs. All four have source histories extending through September 27. Dated September 26/28 run files are processing summaries, not newer epidemiological observations. I reviewed only separable, high-level surveillance, response-coverage and availability statements; technical biological and clinical portions were excluded.

The qualitative evidence used is traceable as follows (array indices are zero-based):

- `data/context-summaries/context_summary.json`, entries 134 and 231, describes persistent North Kivu reporting delays and missing provincial data, and continued Ituri data-entry and mobility gaps on September 26. Entry 194 records continuing resistance to contact follow-up. These favor wider reporting uncertainty; they do not identify a correction factor or a backlog release date. Source: INSP SitRep 135 above, reporting September 26, published September 27.
- `data/spread-summaries/spread_summary.json`, entries 0, 1 and 8, records ongoing activity in DRC, Ituri and North Kivu through September 26. This is qualitative national context only; no country outside DRC enters the model and no regional count is added to the national series. Same source/publication date.
- `data/npi-summaries/npi_summary.json`, entry 3, reports national contact follow-up of 74.7% on September 26, after 77.8% on September 25. Entries 24 and 82 document continuing community communication. Entry 13 records a security disruption affecting response personnel. These support recognizing ongoing public response while retaining uncertainty about its reach and future reporting. Sources: [INSP SitRep 134, September 25, published September 26](https://insp.cd/sitrep-n134-mve-bdbv-25-09-2026/) and SitRep 135.
- `data/pharma-summaries/pharma_summary.json`, entries 67 and 91, documents ongoing but incomplete and uneven vaccination coverage, with product and timing unspecified in one September 26 summary. Entry 66 says North Kivu rollout had not started as of September 24. This supports allowing existing response effects to be reflected in the fitted counts, but does not supply national effectiveness, timing, or coverage evidence sufficient to quantify an additional four-week reduction. `extra_intervention_log_effect_per_week=0` is an assumption about an **additional identifiable model adjustment**, not a claim that interventions have no effect. No separate pharmaceutical mortality reduction can be estimated from these summaries. Sources: SitRep 135 and [INSP SitRep 133, September 24, published September 25](https://insp.cd/sitrep-n133-mve-bdbv-24-09-2026/).

Numerical provenance disagreements remain resolved in favor of the processed DRC series. Its metadata records August 8 alternative cumulative values of 4,209 cases/1,916 deaths versus the retained 4,294/1,960, and August 25 alternative deaths of 2,755 versus the retained 2,744. These are repository metadata values, not independently fetched figures. Neither is overwritten. Some summary contact-coverage totals also do not reconcile with their listed provincial components, so they are used only as qualitative indicators. The current anchor itself agrees with the metadata. Deaths are missing on September 16; there is no zero-death assumption or daily interpolation. All fitted weekly endpoints have both metrics available.

The sole web method input was [Bracher et al., Evaluating epidemic forecasts in an interval format, published February 12, 2021](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008618), accessed for this September 29, 2026 run. It supports central predictive-interval representation and weighted interval score (WIS) for assessment. No outbreak numbers, biological parameters, or operational content were taken from the web. The predictive model below is my specified statistical model; the citation does not validate its parameters.

Recent arithmetic from the reference series:

| Week ending | Confirmed case increase | Confirmed death increase | Reported death/case increment ratio |
| --- | --- | --- | --- |
| 2026-09-05 | 563 | 264 | 46.9% |
| 2026-09-12 | 596 | 300 | 50.3% |
| 2026-09-19 | 472 | 224 | 47.5% |
| 2026-09-26 | 395 | 202 | 51.1% |

Case increments changed by -20.8% and -16.3% in the last two weeks; death increments changed by -25.3% and -9.8%. The latest week averages 56.429 cases/day and 28.857 deaths/day. September 26 alone adds 78 cases and 49 deaths, against September 25 increases of 43 and 19; an end-of-series jump should not be extrapolated as a daily rate. Weekly aggregation dampens this reporting noise. Earlier July 22 increments were 369 cases and 236 deaths in the same series: the model treats such abrupt reported changes as a reason to assess heavy forecast errors rather than infer smooth incidence from every daily point. No recent backlog amount, confirmation scale-up multiplier, or right-truncation adjustment is identifiable, so none is invented.

The anchor death/case ratio is 3,901/8,067 = 48.36%; the most recent increment ratio is 202/395 = 51.14%. Neither is a cohort fatality probability. Deaths have their **own** fitted level, trend and daily count draws. They are not calculated by multiplying forecast cases by a fixed CFR. This accommodates divergent reporting trajectories without assuming an unobserved delay distribution or clinical effect.

For each metric, form the last four seven-day increments W_j at exact endpoints, using x=(-3,-2,-1,0) and weights w=(1,2,3,4), oldest first. Fit log(W_j)=a+b*x_j by weighted least squares: xbar=sum(w*x)/sum(w), ybar=sum(w*log W)/sum(w), b=sum(w*(x-xbar)*(log W-ybar))/sum(w*(x-xbar)^2), a=ybar-b*xbar. The four-week window and recency weights balance recent evidence against day-to-day artifacts. The fitted intercept is retained and the future slope is g=0.65*b; this shrinkage reflects uncertainty about the persistence of the recent change. The slope's influence decays with weekly retention 0.80, rather than forcing a reversal or a specific turning date.

For future day d=1,...,29 after the anchor, t=0.5+(d-0.5)/7 places the latest weekly total at its interval midpoint. Let lambda=-log(0.80), H(t)=(1-exp(-lambda*t))/lambda. The no-noise daily expected count is exp(a-log(7)+g*H(t)). Summing these expectations over the prescribed intervals gives:

| Metric | WLS weekly level exp(a) | Raw log slope b/week | Shrunk slope g/week | No-noise interval totals (+1, +2, +3, +4) |
| --- | --- | --- | --- | --- |
| cases | 402.169783 | -0.153149753 | -0.099547340 | 418.555, 339.690, 321.358, 307.409 |
| deaths | 202.859387 | -0.132639237 | -0.086215504 | 213.779, 175.259, 167.038, 160.741 |

The no-noise totals are explanatory calculations, **not** the CSV medians: the latter are marginal order statistics from simulated integer paths. No forecast count or interval endpoint is typed into the generation script.

For each of 200,000 paths, log daily rate = a-log(7)+g*H(t)+s*0.12*Z_level+s*0.10*H(t)*Z_slope+B_d. Z_level and Z_slope are independent standard normals for a given metric, drawn once per entire path. B_0=0; daily increments of B have standard deviation s*0.12/sqrt(7). Corresponding case/death Gaussian components have correlation 0.65, with distinct independent residual components; this judgment represents shared surveillance and national conditions, not a fitted causal relationship. The process noise is on log expected reports. Gaussian effects are zero-centered in log space, so no lognormal mean correction is applied. Daily independent Gamma(shape=12/s^2, scale=expected_rate/(12/s^2)) rates followed by Poisson draws supply overdispersed integer reporting noise. At the selected scale s=1.8, the daily Gamma shape is 3.703704.

Level SD 0.12, weekly slope SD 0.10, process SD 0.12/sqrt(week), Gamma shape 12, and latent cross-metric correlation 0.65 are explicit structural judgments rather than precisely estimated parameters. A common fitted uncertainty multiplier s rescales the three SDs and the Gamma overdispersion. They represent incomplete reporting, unsettled trend persistence and episodic reporting variability, without modeling undetected infections. Correlation 0.65 is too weakly identified to claim calibration for joint case/death events; the requested outputs are marginal distributions.

Uncertainty calibration uses rolling Saturday origins from July 4 through September 12. Each origin is fitted only to its preceding four weekly increments and is evaluated at +8,+15,+22,+29 days wherever both observed endpoints exist in the frozen series. This emulates the present Saturday-anchor/Tuesday-issue/eight-day-bridge schedule. There are 11 origins, yielding 76 metric/horizon evaluations, including partially matured origins. Missing endpoints are skipped. No information after an origin enters its model fit, but this is a **pseudo-retrospective** check using today's historical revisions: historical publication vintages are unavailable, so genuine real-time calibration and reporting-delay reconstruction cannot be established.

For central interval coverage 1-alpha, IS_alpha=(u-l)+(2/alpha)*max(l-y,0)+(2/alpha)*max(y-u,0). With the nine central intervals, WIS=(0.5*abs(y-median)+sum((alpha/2)*IS_alpha))/9.5. The tuning objective uses new-count WIS divided by that origin's latest weekly increment, averages origins with six-week recency half-life, then averages the eight metric/horizon cells equally. This avoids allowing the larger case totals or more numerous short horizons to dominate. Simulations use 12,000 paths per origin per scale, with fixed origin seeds. A candidate must also attain at least 90% pooled empirical coverage in the 90% band **for each of new and cumulative counts**, after which the lowest objective is selected.

| Uncertainty scale | Normalized weighted interval score | New 90% coverage | Cumulative 90% coverage |
| --- | --- | --- | --- |
| 0.75 | 0.234510 | 77.6% | 76.3% |
| 1.0 | 0.234373 | 81.6% | 81.6% |
| 1.25 | 0.238859 | 82.9% | 85.5% |
| 1.5 | 0.245956 | 89.5% | 88.2% |
| 1.6 | 0.250072 | 92.1% | 88.2% |
| 1.7 | 0.254946 | 94.7% | 89.5% |
| 1.8 | 0.259847 | 98.7% | 94.7% |
| 2.0 | 0.270949 | 98.7% | 97.4% |

The coarse grid initially favored s=1.0 by WIS but missed too many outer-band outcomes. I added the named 90% coverage guard, then refined the grid between 1.5 and 2.0 to avoid unnecessary widening. The final selected scale is **1.8**. This is a data-informed, conservative calibration choice; the guard and refinement were adopted after examining retrospective performance and were not tested on an independent holdout. Earlier CSVs from this same run are superseded by the delivered suffixed file. The final code and parameter manifest reproduce the selected forecast directly.

Observed coverage at the selected scale:

| Nominal central interval | New empirical coverage | Cumulative empirical coverage |
| --- | --- | --- |
| 10% | 12/76 (15.8%) | 9/76 (11.8%) |
| 20% | 33/76 (43.4%) | 27/76 (35.5%) |
| 30% | 43/76 (56.6%) | 32/76 (42.1%) |
| 40% | 50/76 (65.8%) | 41/76 (53.9%) |
| 50% | 58/76 (76.3%) | 56/76 (73.7%) |
| 60% | 62/76 (81.6%) | 60/76 (78.9%) |
| 70% | 63/76 (82.9%) | 62/76 (81.6%) |
| 80% | 65/76 (85.5%) | 66/76 (86.8%) |
| 90% | 75/76 (98.7%) | 72/76 (94.7%) |

These frequencies are descriptive. Outcomes overlap in time, cases and deaths are correlated, and the same outcomes selected the scale. They are not 76 independent validation trials or a guarantee of future nominal coverage. Inner intervals may be conservative because the outer-coverage requirement controls the single common scale. Full level-by-level or horizon-specific recalibration is too weakly supported by this short, revised series. The 10% through 90% labels identify the requested **central model probabilities**, not a claim of exactly matching these historical percentages.

Daily increments are accumulated on each single path: cumulative_m,h=anchor_m+sum(new_m,j for j<=h). Death draws are capped at cumulative confirmed cases minus preceding cumulative confirmed deaths, to preserve the basic cumulative constraint; this cap activated 0 times across 5,800,000 simulated path-days. No future weekly death-to-case ratio is forced. Shared level, slope and accumulated process shocks create dependence across horizons; daily reporting noise remains distinct. Simulated new-count correlations illustrate that dependence:

| Metric | Corr(new +1, +2) | Corr(new +1, +4) |
| --- | --- | --- |
| cases | 0.681 | 0.582 |
| deaths | 0.675 | 0.574 |

All marginal quantiles use NumPy's `inverted_cdf` empirical quantile: for N paths and probability p, take sorted order statistic ceil(N*p), using probabilities 0.05,0.10,...,0.95. Thus lo90 is the 5th percentile, lo10 the 45th, median the 50th, hi10 the 55th, and hi90 the 95th. Every output is an integer. Cumulative quantiles are extracted from cumulative paths, not from sums of quantiles. Only +1 has exact anchor-plus-matching-new-quantile equality. Later cumulative medians likewise need not equal anchor plus summed marginal new medians.

The eight-day bridge has a longer exposure than subsequent seven-day intervals. Even though the central new counts decline, uncertainty in the common slope and the persistent process accumulates, widening later relative intervals. Cumulative uncertainty incorporates correlated contributions across all earlier intervals. The broad upper tails allow much higher reported totals; they are not an estimate of unreported burden.

Prior comparison uses `reasoning/2026-09-22_numbers-forecast-full.md` and `prior_forecasts/numbers/2026-09-22_full.csv`. Only its DRC rows are relevant. Its first target, September 27, has elapsed by issuance, but the series stops on September 26, so **no prior target is yet fully evaluable**. The later targets have not elapsed. The seven available days after its September 19 anchor give this partial diagnostic:

| Metric | Prior 8-day median | Observed 7-day increase to Sep 26 | 7/8 of prior median (diagnostic only) | Partial difference | Sep 27 increase needed to reach prior median |
| --- | --- | --- | --- | --- | --- |
| cases | 540 | 395 | 472.500 | -77.500 | 145 |
| deaths | 265 | 202 | 231.875 | -29.875 | 63 |

Multiplying the prior eight-day median by 7/8 is only a constant-rate reference, not an observed September 27 outcome or a valid coverage score. The seven-day case/death increases are below that reference, supporting a lower current reported-count level when considered with the second successive weekly decline. I replaced manually specified prior central increments with the data-fitted damped model and separated death fitting from a fixed ratio. I also replaced the prior's stated matching-quantile cumulative sums with marginal quantiles from coherent sample paths. The prior script named in its reasoning was not mounted, so its code could not be audited. No claim is made that its September 27 forecast missed its interval.

Selected output summary (the CSV additionally contains all nine central intervals):

| Metric | Type | Sunday | Median | Central 90% interval |
| --- | --- | --- | --- | --- |
| cases | new | 2026-10-04 | 414 | 226–753 |
| cases | new | 2026-10-11 | 335 | 144–765 |
| cases | new | 2026-10-18 | 316 | 115–867 |
| cases | new | 2026-10-25 | 303 | 94–960 |
| cases | cumulative | 2026-10-04 | 8481 | 8293–8820 |
| cases | cumulative | 2026-10-11 | 8824 | 8465–9526 |
| cases | cumulative | 2026-10-18 | 9152 | 8605–10327 |
| cases | cumulative | 2026-10-25 | 9466 | 8721–11228 |
| deaths | new | 2026-10-04 | 211 | 114–385 |
| deaths | new | 2026-10-11 | 173 | 74–396 |
| deaths | new | 2026-10-18 | 164 | 59–450 |
| deaths | new | 2026-10-25 | 158 | 49–502 |
| deaths | cumulative | 2026-10-04 | 4112 | 4015–4286 |
| deaths | cumulative | 2026-10-11 | 4289 | 4103–4651 |
| deaths | cumulative | 2026-10-18 | 4459 | 4176–5069 |
| deaths | cumulative | 2026-10-25 | 4623 | 4235–5539 |

Reproducibility and traceability: [generation and path validation code](code/numbers_forecast_2026-09-29.py), [reasoning renderer and independent CSV validation](code/write_numbers_report_2026-09-29.py), and [full numerical diagnostics](code/2026-09-29_numbers-diagnostics_v3.json). Diagnostics include exact fitted coefficients, the full named parameter dictionary, every retrospective outcome/quantile at the selected scale, scale scores, correlations, input/code hashes and runtime versions. Each CSV number is generated by `fit` → `simulate` → `quantiles`; calendar fields come from the runtime date and reference-series anchor. The input series SHA-256 is `99508264da8df0211b3a57aad5cee37b35600c582ecd27eb24b7e8974027dd88`. NumPy version is 2.5.3; Python version is 3.12.14.

To regenerate from `/work` with NumPy available, run `PYTHONPATH=tmp/python_deps python reasoning/code/numbers_forecast_2026-09-29.py`, then run `python reasoning/code/write_numbers_report_2026-09-29.py <new diagnostics JSON path printed by the generator>`. Dependencies and download cache for this run reside only in `tmp/python_deps` and `tmp/pip_cache`. No forecast randomness depends on wall-clock time. A rerun writes the next free `_vN` suffix and preserves earlier files.

All named configuration values for the delivered run:

```json
{
  "fit_weeks": 4,
  "fit_weights_oldest_first": [
    1,
    2,
    3,
    4
  ],
  "trend_shrinkage": 0.65,
  "weekly_trend_retention": 0.8,
  "extra_intervention_log_effect_per_week": 0.0,
  "log_level_sd": 0.12,
  "weekly_log_slope_sd": 0.1,
  "log_process_sd_per_sqrt_week": 0.12,
  "cross_metric_latent_correlation": 0.65,
  "daily_gamma_shape": 12.0,
  "uncertainty_scale_candidates": [
    0.75,
    1.0,
    1.25,
    1.5,
    1.6,
    1.7,
    1.8,
    2.0
  ],
  "minimum_pooled_90_coverage_each_type": 0.9,
  "calibration_start": "2026-07-04",
  "calibration_recency_half_life_weeks": 6.0,
  "calibration_paths": 12000,
  "final_paths": 200000,
  "calibration_seed": 929000,
  "final_seed": 20260929,
  "quantile_method": "inverted_cdf",
  "negative_revisions": "reject; not present at fitted or evaluation endpoints",
  "missing_weekly_endpoint": "skip origin; never replace missing with zero",
  "cumulative_death_constraint": "cap daily deaths at cumulative cases minus preceding cumulative deaths"
}
```

Validation passed for the exact 27-column header, all 16 unique DRC metric/type/horizon rows, nonnegative integer ordered quantiles at every level, Sunday dates, 8/7/7/7-day interval construction, days-from-anchor metadata, pathwise cumulative identities, cumulative deaths not exceeding cumulative cases, cumulative quantiles at least their anchors and non-decreasing over horizons, and all 19 exact +1 anchor translations for each metric. The independent renderer re-read the CSV, checked the source hash and reference anchors, and repeated the schema, calendar and marginal arithmetic checks. The limitations above concern inferential uncertainty and limited retrospective validation, not these file-format or coherence checks.
