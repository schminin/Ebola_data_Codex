**DRC reported confirmed-count forecast — 2026-10-06**

CSV: `forecasts/numbers/2026-10-06_full.csv`. This forecasts population-level reported confirmed cases and reported confirmed deaths separately, as new and cumulative counts. The runtime date is **2026-10-06** and the information cutoff is **2026-10-06T14:39:38Z**, as specified in `run-context.json` and `bundle-metadata.json`. No evidence published after this cutoff enters the forecast. The frozen summaries' latest dated source histories are October 3. Dates without a publication history were not used as fresh evidence.

The common anchor is **2026-10-02: 8,442 confirmed cases and 4,080 confirmed deaths**. Both metrics are observed on that date. The first four Sundays strictly after the forecast date are **October 11, October 18, October 25 and November 1, 2026**, at **9, 16, 23 and 30 days from anchor**. New +1 covers October 3–11 inclusive, a nine-day bridge that includes the reporting gap before issuance. The subsequent intervals are October 12–18, October 19–25 and October 26–November 1, each seven days. Missing reports after October 2 are not zero reports.

All current-outbreak case/death counts, fitted observations, and retrospective outcomes come from `data/processed/DRC_numerical_data_daily.csv`, exclusively the columns `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. Counts for other definitions are not substituted. The file's metadata points to the [national confirmed-case source series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [national confirmed-death source series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), both through October 2 in this frozen repository. These links document provenance only; no current-outbreak figures were fetched from the web.

Directory discovery identified the newest substantive consolidated files as `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json` and `data/pharma-summaries/pharma_summary.json`. September 26/28 dated run-output files are older processing summaries. I used only separable, high-level population surveillance, coverage and response-context statements. No operational biological or clinical material supplies a model input or is reproduced here.

Relevant evidence, with zero-based array indices for reproducibility:

- **Context:** `context_summary.json` entry 134 reports incomplete North Kivu community alert reporting on October 1–2. Entry 231 describes continuing Ituri reporting and mobility gaps on September 26. Entry 273 notes incomplete health-zone allocation of some Ituri deaths in the October 2 table. Entry 274 identifies unavailable vaccination funding in Bas-Uele on October 2. These support uncertainty about reported counts and their timing; they do not identify an under-ascertainment multiplier or backlog release date.
- **Spread:** `spread_summary.json` entries 0, 1 and 8 label DRC, Ituri and North Kivu active, with latest confirmed-case dates of October 2. Entry 79 likewise records activity in Alimbongo through October 2. This provides context for continuing national reports; no regional total is added to the national series, and no non-DRC series enters the forecast.
- **Public response:** `npi_summary.json` entry 3 reports national contact-follow-up coverage of 81.3% on October 1 and 73.1% on October 2, with uneven provincial coverage. The stated national totals and listed provincial components do not fully reconcile, so these figures are qualitative coverage signals rather than model coefficients. Entries 24 and 82 document continuing community communication, with incomplete geographical reporting. Public response is ongoing, but its reach is uneven.
- **Pharmaceutical response at the population level:** `pharma_summary.json` entry 67 describes ongoing vaccination in Bas-Uele through October 2; entries 99 and 101 document uneven coverage in assessed facilities, without enough product/timing information to infer a national effect. In combination with the funding constraint in context entry 274, the summaries do not support an additional quantified national case or death reduction within this window. `extra_intervention_log_effect_per_week=0` means there is no separately identifiable adjustment on top of the trend already present in reports. It does not assume existing interventions are ineffective. No clinical or biological effectiveness parameter is invented.

These statements are recorded in the repository histories as INSP/Africa CDC reports for October 1–2, published October 2–3, 2026. The latest INSP source is [SitRep 141](https://insp.cd/sitrep-n141-mve-bdbv-01-10-2026/) and its [dated report](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_141_02_10_2026.pdf); the September 26 context is associated with [SitRep 135](https://insp.cd/sitrep-n135-mve-bdbv-26-09-2026/), published September 27. These outbreak links were not opened. The latest report has an October 1 filename/page label but October 2 activity statements and an October 3 publication history in the summaries; the national series supplies all count dates.

There are explicit provenance disagreements in `DRC_numerical_data_daily_metadata.json`. On August 8, alternative values are 4,209 cases/1,916 deaths versus retained series values 4,294/1,960; on August 25, alternative deaths are 2,755 versus retained 2,744. For October 1, the parser's putative cumulative fields are 4 cases and 2 deaths, in conflict with retained series values 8,376 and 4,042. Those parser fields are not credible cumulative replacements and are not used. No correction is applied to the reference series. Metadata's top-level July `checked_at` timestamp is stale and is not the information cutoff. A prior reasoning statement that September 16 deaths were missing does not match this frozen series, which reports 3,605 on that date; this run uses the present series and cannot reconstruct the earlier vintage.

The only external method input is [Bracher et al., *Evaluating epidemic forecasts in an interval format*, published February 12, 2021](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008618), with its [October 5, 2022 correction](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1010592), accessed October 6, 2026 before forecast construction. It motivates central predictive intervals and weighted interval score (WIS). The correction concerns numerical examples, not the scoring rule used here. No external outbreak figures, biological parameters, or operational methods were used. The statistical specification and its parameter judgments below are mine.

The four fitted weekly increments, obtained by subtracting cumulative counts at exact seven-day endpoints, are:

| Week ending | New confirmed cases | New confirmed deaths | Death/case increment ratio |
| --- | --- | --- | --- |
| 2026-09-11 | 591 | 303 | 51.27% |
| 2026-09-18 | 501 | 239 | 47.70% |
| 2026-09-25 | 375 | 176 | 46.93% |
| 2026-10-02 | 453 | 228 | 50.33% |

For example, the latest case increase is 8,442 − 7,989 = 453, and the death increase is 4,080 − 3,852 = 228. These equal 64.714 reported cases/day and 32.571 reported deaths/day. The latest week rose **20.80% for cases and 29.55% for deaths**, after two declining weekly increments. This weakens evidence for continuing the previous steep decline, but a single increasing week does not establish sustained growth. Daily case increases for September 30, October 1 and October 2 were 76, 76 and 66; death increases were 36, 24 and 38. The last observation is not interpreted as a complete onset-time curve. Weekly fitting reduces day-to-day reporting noise; it does not correct unknown reporting delays. The July 22 jumps of 369 cases and 236 deaths in the reference series illustrate that abrupt reporting changes have occurred. No specific recent backlog amount, confirmation expansion multiplier or right-truncation adjustment is identifiable.

The cumulative death/case ratio is 4,080/8,442 = 48.33%, while the latest increment ratio is 228/453 = 50.33%. Neither is a cohort fatality estimate. Death counts have their own fitted level, slope and random observations, with shared statistical shocks linking them to case reports. They are not a fixed proportion of forecast cases. Available aggregate counts do not identify a defensible mortality delay distribution or a separate future pharmaceutical mortality effect.

**Joint reported-count model and judgments.** For each metric, let W_j be its four weekly increases, oldest first. Fit log(W_j)=a+b*x_j by weighted least squares, with x=(-3,-2,-1,0) and weights (1,2,3,4). Explicitly, xbar=sum(w*x)/sum(w), ybar=sum(w*log(W))/sum(w), b=sum(w*(x-xbar)*(log(W)-ybar))/sum(w*(x-xbar)^2), and a=ybar-b*xbar. The short window and recency weights favor current dynamics while smoothing daily noise.

Set A=(1−0.75)*a+0.75*log(W_latest), and g=0.35*b. Giving the latest week 75% weight in the log level responds to the new higher reported rate; the other 25% tempers a potentially noisy one-week rebound. Shrinking the slope to 35% gives less persistence to the previous decline than the prior forecast's 65%. These are named structural judgments prompted by the latest increase and partial prior diagnostic, not independently validated causal estimates. All subsequent calibration origins apply the same rules. Weekly slope retention remains 0.80. No future turning date is imposed.

For day d after the anchor, define t=0.5+(d−0.5)/7, lambda=−log(0.80), and H(t)=(1−exp(−lambda*t))/lambda. The midpoint offset recognizes that the latest observed weekly count represents a period ending at the anchor. The no-noise daily rate is exp(A−log(7)+g*H(t)). Summing those rates over 9/7/7/7 days gives:

| Metric | WLS level exp(a) | Latest-week blended level exp(A) | Raw slope b/week | Shrunk slope g/week | No-noise interval totals (+1 to +4) |
| --- | --- | --- | --- | --- | --- |
| cases | 416.801424 | 443.665798 | -0.073327574 | -0.025664651 | 556.032, 423.804, 417.977, 413.373 |
| deaths | 205.048886 | 222.031958 | -0.066301020 | -0.023205357 | 278.947, 213.025, 210.375, 208.279 |

These explanatory no-noise sums are not the CSV medians. The CSV values are generated from 250,000 coherent integer sample paths. On each path and for each metric,

`log(rate_d) = A − log(7) + g*H(t) + s*0.12*Z_level + s*0.10*H(t)*Z_slope + B_d`,

where Z_level and Z_slope are standard normal path-level shocks and B_0=0, with independent daily increments of B having SD s*0.12/sqrt(7). Corresponding case/death shocks have correlation 0.65; different shock families are independent. This correlation represents shared surveillance and national conditions, with distinct metric residuals. It is a judgment, not an identifiable causal relationship. The level SD 0.12, slope SD 0.10 and weekly process SD 0.12 represent uncertain reported level, trend persistence and future reporting conditions. All three are rescaled by the calibrated multiplier s. They are zero-centered in log space, with no lognormal mean correction.

Conditional on the latent rates, each day's report count is Poisson with a Gamma-distributed rate of shape 12/s² and scale rate/(12/s²), independently for each metric and day. The base shape 12 allows excess day-level variation beyond a Poisson process; it is also scaled by s. For the selected **s=0.75**, the daily Gamma shape is **21.333333**. This models variable reported counts, without estimating unreported infections.

Daily deaths are capped at cumulative cases after that day's case addition minus the preceding cumulative deaths. The cap affected **0** of 7,500,000 final path-days. For every path, `cumulative[m,h] = anchor[m] + sum(new[m,j] for j<=h)`. Common level/slope shocks and persistent process noise induce dependence across horizons; cumulative quantiles are extracted from cumulative paths, never constructed by adding marginal quantiles. Final new-count correlations were:

| Metric | Corr(new +1, +2) | Corr(new +1, +4) |
| --- | --- | --- |
| cases | 0.685 | 0.616 |
| deaths | 0.646 | 0.585 |

**Calibration and its limits.** Candidate origins are Fridays from July 3 through September 18, with the same 9/16/23/30-day horizon geometry as the current forecast. Origins lacking one of the five required weekly cumulative endpoints are skipped; missing dates are never interpolated or replaced by zeros. The retained origins are 2026-07-31, 2026-08-07, 2026-08-14, 2026-08-21, 2026-08-28, 2026-09-04, 2026-09-11, 2026-09-18; skipped origins are 2026-07-03, 2026-07-10, 2026-07-17, 2026-07-24. Targets require exact observed endpoints. The two latest origins, September 11 and 18, are held out of scale selection; only their matured targets are assessed.

There are 46 training metric/horizon outcomes per output type and 6 held-out outcomes per type. Each candidate scale uses 10,000 paths per origin with fixed seeds. Fits use only values through each origin. Nevertheless, this is **pseudo-retrospective calibration using the current revised history**, not genuine real-time vintage validation. Outcomes overlap, and cases and deaths are correlated. The held-out origins exclude their outcomes from scale selection, but they do not make the structural model judgments independently prospective.

For coverage 1−alpha and interval [l,u], `IS_alpha = (u−l) + (2/alpha)*max(l−y,0) + (2/alpha)*max(y−u,0)`. Across nine intervals, `WIS = (0.5*abs(y−median) + sum((alpha/2)*IS_alpha))/9.5`. The selection objective divides new-count WIS by each origin's latest weekly increase, averages origins with a six-week recency half-life within each metric/horizon cell, then averages the eight cells equally. This prevents larger case counts or more numerous short horizons from dominating. Require at least 90% pooled training coverage of the central 90% interval for each of new and cumulative counts; among eligible candidates choose the lowest objective. If none is eligible, the script stops rather than silently claiming calibration.

| Scale | Training normalized new WIS | Training new 90% coverage | Training cumulative 90% coverage |
| --- | --- | --- | --- |
| 0.75 | 0.118067 | 100.0% | 100.0% |
| 1.0 | 0.125372 | 100.0% | 100.0% |
| 1.25 | 0.137579 | 100.0% | 100.0% |
| 1.5 | 0.152783 | 100.0% | 100.0% |
| 1.75 | 0.168287 | 100.0% | 100.0% |
| 2.0 | 0.188155 | 100.0% | 100.0% |
| 2.5 | 0.227286 | 100.0% | 100.0% |

The selected scale is **0.75**. Coverage for all requested central probabilities is:

| Central interval | Training new | Training cumulative | Held-out new | Held-out cumulative |
| --- | --- | --- | --- | --- |
| 10% | 10.9% | 6.5% | 0.0% | 0.0% |
| 20% | 23.9% | 13.0% | 0.0% | 0.0% |
| 30% | 32.6% | 30.4% | 0.0% | 0.0% |
| 40% | 39.1% | 37.0% | 0.0% | 0.0% |
| 50% | 45.7% | 45.7% | 0.0% | 0.0% |
| 60% | 60.9% | 63.0% | 0.0% | 0.0% |
| 70% | 78.3% | 78.3% | 0.0% | 0.0% |
| 80% | 89.1% | 87.0% | 0.0% | 0.0% |
| 90% | 100.0% | 100.0% | 50.0% | 50.0% |

These are descriptive frequencies, not guarantees of future calibration. Selection on the same training outcomes and the outer-coverage guard can make inner intervals conservative. Six held-out outcomes cannot validate nine probability levels, four horizons and two metrics separately. The forecast is statistically calibrated against the available history to this limited extent; precise probability-by-probability or outbreak-regime calibration is not defensible from this short, revised series. No additional adjustment was made after inspecting the held-out scores.

**Comparison with the mounted prior.** `reasoning/2026-09-29_numbers-forecast-full_v3.md` identifies the v3 CSV as the delivered prior, superseding the unsuffixed and v2 variants. All three mounted CSVs were inspected. Their first target, October 4, has elapsed, but this series ends October 2. Thus **none of their Sunday targets has a fully observed outcome**, and no coverage hit/miss or complete-target score can be assigned. The available six-day bridge diagnostic is:

| Prior CSV | Metric | Oct 4 median, 8 days | Observed Sep 27–Oct 2, 6 days | 6/8 of prior median, diagnostic only |
| --- | --- | --- | --- | --- |
| 2026-09-29_full.csv | cases | 417 | 375 | 312.75 |
| 2026-09-29_full.csv | deaths | 213 | 179 | 159.75 |
| 2026-09-29_full_v2.csv | cases | 413 | 375 | 309.75 |
| 2026-09-29_full_v2.csv | deaths | 210 | 179 | 157.50 |
| 2026-09-29_full_v3.csv | cases | 414 | 375 | 310.50 |
| 2026-09-29_full_v3.csv | deaths | 211 | 179 | 158.25 |

For the delivered v3 forecast, 375 observed case additions by October 2 exceed the simple six-day constant-rate reference of 310.5; 179 observed death additions exceed the corresponding 158.25. Reaching the prior eight-day medians would require only 39 more cases and 32 more deaths over October 3–4. This arithmetic is not an observed October 4 outcome, and scaling a median by elapsed days is not a valid probabilistic forecast for the partial interval. It suggests that carrying forward the earlier declining level would risk understating the current reporting rate when combined with the latest full-week increase. I therefore refitted to October 2, raised latest-week level weight to 0.75, reduced trend persistence from 0.65 to 0.35, extended the first bridge from eight to nine days, and recalibrated uncertainty on the new geometry. The mounted prior's code was not supplied, so its implementation cannot be audited here.

The forecast values below summarize the full CSV; all nine central intervals are in that file:

| Metric | Type | Sunday | Median | Central 90% interval |
| --- | --- | --- | --- | --- |
| cases | new | 2026-10-11 | 555 | 428–717 |
| cases | new | 2026-10-18 | 423 | 293–606 |
| cases | new | 2026-10-25 | 417 | 269–642 |
| cases | new | 2026-11-01 | 412 | 251–673 |
| cases | cumulative | 2026-10-11 | 8997 | 8870–9159 |
| cases | cumulative | 2026-10-18 | 9421 | 9183–9737 |
| cases | cumulative | 2026-10-25 | 9841 | 9471–10352 |
| cases | cumulative | 2026-11-01 | 10256 | 9741–10996 |
| deaths | new | 2026-10-11 | 278 | 212–363 |
| deaths | new | 2026-10-18 | 213 | 145–306 |
| deaths | new | 2026-10-25 | 210 | 134–324 |
| deaths | new | 2026-11-01 | 208 | 125–341 |
| deaths | cumulative | 2026-10-11 | 4358 | 4292–4443 |
| deaths | cumulative | 2026-10-18 | 4572 | 4450–4733 |
| deaths | cumulative | 2026-10-25 | 4783 | 4595–5042 |
| deaths | cumulative | 2026-11-01 | 4992 | 4731–5367 |

The first interval contains nine days rather than seven, so its new total should not be compared directly to a later weekly total as a growth measure. Rate, slope and process uncertainty propagate across all horizons, increasing relative uncertainty in later new counts and widening cumulative intervals. The uncertainty includes reporting variation and uncertain future reported trajectories; it is not an estimate of unreported burden. There is insufficient evidence to separately identify backlog releases, national intervention effects, or a mechanistic turning point.

**Reproduction and validation.** The generating script is `reasoning/code/numbers_forecast_2026-10-06.py`; the reasoning renderer is `reasoning/code/write_numbers_report_2026_10_06.py`. Exact fit coefficients, all named parameters, retrospective observations and quantiles, scale selection, sample-path correlations, hashes and final rows are in `reasoning/code/2026-10-06_numbers-diagnostics.json`. Every CSV value comes from `fit` → `simulate` → `quantiles`; dates come from the runtime contract and series. The empirical quantile uses NumPy `inverted_cdf`: at probability p, return order statistic ceil(N*p), for p=0.05,0.10,…,0.95. Thus all endpoints are integers, lo10/hi10 are the 45th/55th percentiles and lo90/hi90 the 5th/95th. Only +1 cumulative quantiles necessarily equal anchor plus matching new quantiles.

Run from `/work` with `PYTHONPATH=tmp/python_deps python reasoning/code/numbers_forecast_2026-10-06.py`. NumPy 2.5.3 and Python 3.12.14 were used. Dependencies and download caches reside below `tmp/`. Re-runs choose the next free `_vN` suffix for CSV, reasoning and diagnostics; no prior outputs are overwritten. Validate with `PYTHONPATH=tmp/python_deps python reasoning/code/validate_numbers_2026_10_06.py reasoning/code/2026-10-06_numbers-diagnostics.json`. The validator checks the exact header, 16 unique rows, all integer ordered quantiles, calendar and bridge definitions, cumulative monotonicity, anchor lower bounds, exact +1 translations, source/code/output hashes, and reproduction of all final quantiles from the specified seed and model. Path-level checks in the generator also enforce cumulative identities and cumulative deaths no greater than cumulative cases. The checks concern numerical and structural coherence; the inferential limitations above remain.

Reference-series SHA-256: `e2595ca03477153e3b4b4f31ae23b3de32dba5883cb48de02c68e15631ea975c`.

All named parameters for this run:

```json
{
  "fit_weeks": 4,
  "fit_weights_oldest_first": [
    1,
    2,
    3,
    4
  ],
  "latest_week_log_level_weight": 0.75,
  "trend_shrinkage": 0.35,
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
    1.75,
    2.0,
    2.5
  ],
  "minimum_training_90_coverage_each_type": 0.9,
  "calibration_first_candidate_origin": "2026-07-03",
  "calibration_holdout_origins": [
    "2026-09-11",
    "2026-09-18"
  ],
  "calibration_last_origin": "2026-09-18",
  "calibration_recency_half_life_weeks": 6.0,
  "calibration_paths": 10000,
  "final_paths": 250000,
  "calibration_seed": 1006000,
  "final_seed": 20261006,
  "quantile_method": "inverted_cdf",
  "weekly_interval_days": 7,
  "horizon_count": 4,
  "missing_endpoint_policy": "skip fitting/evaluation; no interpolation or zero filling",
  "negative_revision_policy": "reject negative fitted/evaluation increments",
  "cumulative_death_constraint": "cap each daily death draw at cumulative cases minus previous cumulative deaths"
}
```
