**DRC reported confirmed-count forecast — 2026-10-13**

CSV: `forecasts/numbers/2026-10-13_full.csv`. This forecasts reported confirmed cases and reported confirmed deaths separately, with new and cumulative counts at each of four Sundays. Forecast date is **2026-10-13**, and the frozen information cutoff is **2026-10-13T00:38:29Z**, from `run-context.json` and `bundle-metadata.json`. All outbreak count inputs come exclusively from the frozen repository's `data/processed/DRC_numerical_data_daily.csv`, columns `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`.

The common anchor is **2026-10-10: 8,978 confirmed cases and 4,336 confirmed deaths**. Both metrics were reported on that date; there is no metric-specific stale anchor. The next four Sundays strictly after the forecast date are **2026-10-18, 2026-10-25, 2026-11-01, 2026-11-08**, at **8, 15, 22, 29 days from anchor**. New +1 covers October 11–18 inclusive, an **eight-day bridge**, including unobserved days before issuance. New +2, +3 and +4 cover October 19–25, October 26–November 1 and November 2–8, respectively, each seven days. Missing October 7–8 confirmed counts and the gap after October 10 are not zero counts.

**Evidence and provenance.** Directory discovery found the following newest consolidated summaries. The dated September 26/28 processing-run JSON files are older than their consolidated histories. All used histories were published on or before October 11, before the cutoff; undated claims were not treated as new evidence.

| Latest consolidated summary | Entries | Latest source publication date |
| --- | --- | --- |
| data/context-summaries/context_summary.json | 299 | 2026-10-11 |
| data/spread-summaries/spread_summary.json | 83 | 2026-10-11 |
| data/npi-summaries/npi_summary.json | 198 | 2026-10-11 |
| data/pharma-summaries/pharma_summary.json | 116 | 2026-10-11 |

Only separable population surveillance, geographical activity, coverage and public-response information was used. No operational biological or clinical material was extracted as evidence, used as a parameter, or reproduced in this artifact. Array indices below are zero-based.

- `data/context-summaries/context_summary.json`, entries 134 and 252: October 10 community-alert reporting in North Kivu remained below expected levels, and Ituri community-engagement reporting covered 11 of 28 health zones (39.3%). Entry 298 records a missing service-continuity report in Bas-Uele that day. These indicate uneven visibility; community-engagement coverage is not a case ascertainment rate.
- `data/spread-summaries/spread_summary.json`, entries 0, 1 and 8: DRC, Ituri and North Kivu remain marked active with latest confirmed activity dated October 10. This supports continued national reporting. Regional figures are not summed or substituted for the national reference series. No other country's counts enter the model.
- `data/npi-summaries/npi_summary.json`, entry 3: contact-follow-up coverage is reported as 83.1% nationally on October 9 and 81.0% in reporting provinces on October 10. The October 10 denominator excludes Ituri and differs from the previous day's coverage, so the percentages are not interpreted as a like-for-like deterioration or used as numerical effects. Entries 24 and 82 describe continuing community communications in Ituri with incomplete geographical reporting.
- `data/pharma-summaries/pharma_summary.json`, entry 67: October 8 population-level reporting describes vaccination coverage of 11.4% of the targeted frontline population in Bas-Uele, along with supply interruptions elsewhere. Entry 111 describes a campaign launched October 8 in Haut-Uele, while entries 112–115 record uneven facility-staff coverage through October 10. Vaccine identity, relevant effectiveness and timing are insufficiently established in the selected population-level summaries to quantify a national reduction over the four forecast intervals. Context entry 274 also records a vaccination funding constraint on October 2. These are signs of ongoing, uneven response, not evidence for a separately identifiable national effect.

The principal repository source histories identify INSP reports for October 8–10, published October 9–11. Provenance URLs (not opened for outbreak counts) include [INSP SitRep 149, activity date October 10, published October 11, 2026](https://insp.cd/sitrep-n149-mve-bdbv-10-10-2026/) and its [October 10 report](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_149_10_10_2026.pdf). The numerical metadata identifies October 10 as an INSP fallback extending the national source series past October 9. The underlying [national case-series URL](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [national death-series URL](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv) document origin only and were not fetched. Publication dates come from repository histories; the metadata's top-level July `checked_at` timestamp is stale and does not set the cutoff.

The following count disagreements are explicitly recorded in `data/processed/DRC_numerical_data_daily_metadata.json`. The retained DRC series governs throughout; no web figure or alternative metadata field overrides it. Values of 4 and 2 in the October parser fields conflict with cumulative totals and are not credible replacements. The summaries' partial regional coverage also prevents independent reconciliation to a national count.

| Date | Metric | GitHub field | Parser field | Metadata resolution |
| --- | --- | --- | --- | --- |
| 2026-08-08 | cases | 4209 | 4294 | parser_preferred_override |
| 2026-08-08 | deaths | 1916 | 1960 | parser_preferred_override |
| 2026-08-25 | deaths | 2755 | 2744 | parser_preferred_override |
| 2026-10-01 | cases | 8376 | 4 | github_retained |
| 2026-10-01 | deaths | 4042 | 2 | github_retained |
| 2026-10-04 | cases | 8603 | 4 | github_retained |
| 2026-10-04 | deaths | 4148 | 2 | github_retained |
| 2026-10-05 | cases | 8665 | 4 | github_retained |
| 2026-10-05 | deaths | 4178 | 2 | github_retained |
| 2026-10-06 | cases | 8728 | 4 | github_retained |
| 2026-10-06 | deaths | 4205 | 2 | github_retained |

The sole external methodological reference is [Bracher et al., *Evaluating epidemic forecasts in an interval format*, February 12, 2021](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008618), and its [October 5, 2022 correction](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1010592), consulted via bounded web search on October 13, 2026. These pre-cutoff publications support use of weighted interval score (WIS) and central predictive intervals; no current-outbreak web figures or biological parameters enter the forecast. The model specification and judgment parameters are the forecaster's, not claims made by that paper.

**Recent dynamics and death reasoning.** Weekly increments use exact seven-day cumulative endpoints. This aggregates across the October 7–8 missing observations without assigning report counts to those days.

| Week ending | New confirmed cases | New confirmed deaths | Death/case increment ratio |
| --- | --- | --- | --- |
| 2026-09-19 | 472 | 224 | 47.46% |
| 2026-09-26 | 395 | 202 | 51.14% |
| 2026-10-03 | 477 | 213 | 44.65% |
| 2026-10-10 | 434 | 222 | 51.15% |

The latest weekly case increase is 8978 − 8544 = **434**, or 62.000 reported cases/day; the death increase is 4336 − 4114 = **222**, or 31.714 reported deaths/day. Compared with the previous week, these change by **-9.01%** and **4.23%**, respectively. The four-week sequence supports a broadly stable current reporting level after a dip and rebound; it does not establish a new sustained change. Between October 6 and 9, the series rises from 8,728 to 8,914 cases and from 4,205 to 4,315 deaths, increases of 186 and 110 across three days, not single-day incidence. October 10 adds 64 cases and 21 deaths. Earlier, July 22 adds 369 cases and 236 deaths, illustrating that large report jumps occur. No known backlog size or scheduled release is inferred from these changes.

The anchor death/case ratio is 4336/8978 = **48.30%**; the latest weekly increment ratio is 222/434 = **51.15%**. Neither is a cohort fatality probability. Deaths have their own fitted reporting level, slope and observation draws; they are not a fixed fraction of forecast cases. The aggregate reported series does not identify a defensible outcome-delay distribution, an onset-time correction, or a separate pharmaceutical mortality effect. Weekly fitting reduces daily noise but cannot resolve reporting delays, changes in confirmation volume or right-truncation. These are represented as reporting-rate uncertainty, not corrected into estimated unreported burden.

**Method: one joint predictive distribution.** The generating code is `/work/reasoning/code/numbers_forecast_2026_10_13.py`; the report renderer is `reasoning/code/write_numbers_report_2026_10_13.py`. For each metric, fit `log(W_j) = a + b*x_j` to four weekly increments, with `x=(-3,-2,-1,0)` and weights `(1,2,3,4)`. Let `xbar=sum(w*x)/sum(w)`, `ybar=sum(w*log(W))/sum(w)`, `b=sum(w*(x-xbar)*(log(W)-ybar))/sum(w*(x-xbar)^2)` and `a=ybar-b*xbar`.

The fitted weekly log level is `A=0.25*a+0.75*log(W_latest)` and the projected log trend is `g=0.35*b`. These are retained structural choices from the previous forecast: four weeks and recency weighting follow current dynamics while limiting sensitivity to day-level batches; the 75% latest-week level weight adapts to recent reports; 35% slope retention avoids extrapolating a short-lived dip or rebound too strongly. They are judgments, not estimated intervention effects. The updated data and partial prior diagnostic do not justify another structural change.

For day `d` after the anchor, set `t=0.5+(d-0.5)/7`, `lambda=-log(0.80)` and `H(t)=(1-exp(-lambda*t))/lambda`. The half-week offset treats the last observed weekly count as a period ending at the anchor, and 0.80 trend retention gradually damps extrapolation without imposing a future turning date. The deterministic daily reporting rate is `exp(A-log(7)+g*H(t))`.

| Metric | WLS weekly level exp(a) | Blended weekly level exp(A) | Raw log slope/week | Shrunk log slope/week | No-noise interval totals +1…+4 |
| --- | --- | --- | --- | --- | --- |
| cases | 442.744421 | 436.169779 | 0.002044864 | 0.000715702 | 498.816, 436.700, 436.874, 437.013 |
| deaths | 219.064225 | 221.262388 | 0.017088203 | 0.005980871 | 254.303, 223.521, 224.266, 224.864 |

The deterministic totals explain the projection; they are not the predictive medians. For 250,000 paths, with calibrated scale `s=1.0`, the stochastic daily rate is

`log(rate_d) = A-log(7)+g*H(t) + s*0.12*Z_level + s*0.10*H(t)*Z_slope + B_d`,

where the path-level level and slope shocks are standard normal, and `B_0=0` with daily independent increments of standard deviation `s*0.12/sqrt(7)`. Corresponding case/death shocks have correlation 0.65, representing shared reporting conditions. Separate shock families are independent. The correlation is a retained judgment and cannot be identified precisely from this series. Level SD 0.12, weekly slope SD 0.10 and process SD 0.12 per square-root week allow uncertain initial reporting rate, persistence and future conditions; calibration rescales them jointly. The log shocks are zero-centered without a lognormal mean correction, producing right-skewed counts.

Given each daily rate, draw a Gamma random rate with shape `12/s²` and scale `rate/(12/s²)`, then a Poisson count from that rate, independently conditional on the latent case/death paths. Base shape 12 allows extra daily reporting variation and is another retained judgment. Daily deaths are capped at cumulative cases after that day's case addition minus previous cumulative deaths, preserving logical count bounds. The cap affected **0 of 7,250,000 path-days**. There is no daily requirement that new deaths be less than new cases, since deaths can refer to earlier reports.

`extra_intervention_log_effect_per_week=0` adds no identifiable national effect beyond the dynamics already present in reported counts. It does not exclude benefits of ongoing response. The coverage and supply evidence supports retaining uncertainty, not inventing effectiveness coefficients or a turning point. There is no independent reporting-backlog amount, ascertainment multiplier or clinical parameter.

On every path, `cumulative[m,h]=anchor[m]+sum(new[m,j],j<=h)`. Level and slope shocks persist across all four horizons, while the random walk transmits new shocks forward. Observational variation is conditionally independent. Sample new-count correlations are:

| Metric | Corr(new +1,+2) | Corr(new +1,+4) |
| --- | --- | --- |
| cases | 0.677 | 0.597 |
| deaths | 0.657 | 0.585 |

Marginal quantiles are taken separately from new and cumulative paths. They are never obtained by adding marginal weekly quantiles. Quantiles use NumPy `inverted_cdf`, namely the order statistic at `ceil(N*p)` for `p=0.05,0.10,…,0.95`. This gives integer endpoints; central interval X has percentiles `50-X/2` and `50+X/2`. At +1 only, every cumulative quantile equals the anchor plus the matching new quantile. Nonnegative path increments ensure cumulative quantiles cannot decrease across horizons.

**Calibration and limitations.** Candidate Saturday origins run from 2026-08-01 through 2026-09-26, with exactly the present 8/15/22/29-day geometry. Retained origins: 2026-08-01, 2026-08-08, 2026-08-15, 2026-08-22, 2026-08-29, 2026-09-05, 2026-09-12, 2026-09-19, 2026-09-26. Skipped origins: []. August 1 starts a recent calibration window after the most irregular early reporting period, while retaining the July reporting jump in the earliest fitting windows. September 26 is the latest Saturday with an observed eight-day Sunday target; the October 3 origin would require the missing October 11 outcome. These window limits are explicit design choices. Fits use only observations dated through each origin, and targets require exact observed endpoints. Missing endpoints are skipped, not interpolated. Only targets available by the cutoff are evaluated. The two recent calibration origins are September 19 and 26; they are part of scale selection, not an independent holdout.

For interval `[l,u]` at miscoverage alpha, `IS=(u-l)+(2/alpha)*max(l-y,0)+(2/alpha)*max(y-u,0)`. With nine intervals, `WIS=(0.5*abs(y-median)+sum((alpha/2)*IS))/9.5`. Divide each new-count WIS by its origin's latest weekly increment. Within each metric/horizon cell, average using a six-week recency half-life, then average the eight cells equally. This avoids dominance by larger case counts and more numerous short-horizon outcomes. The six-week half-life balances recent reporting conditions against the need to retain several historical origins; it is a retained judgment, not a fitted biological parameter. Calibration uses 12,000 simulated paths per origin and candidate scale with fixed origin-specific seeds.

Eligibility requires at least 90% observed coverage of the central 90% interval separately for new and cumulative counts, both pooled and in the recent subset. A retained uncertainty floor `s>=1` prevents narrowing below the delivered prior's scale while its first full target remains unavailable and current reporting has gaps. This is a conservative judgment, not an empirical optimum or a guarantee of calibration. The 0.5 and 0.75 scales are shown diagnostically but cannot be selected. Among eligible scales select minimum normalized WIS; if none qualify, the code stops. Selected scale: **1.0**.

| Scale | Normalized new-count WIS | All new 90% | All cumulative 90% | Recent new 90% | Recent cumulative 90% | Eligible |
| --- | --- | --- | --- | --- | --- | --- |
| 0.5 | 0.114866 | 80.0% | 73.3% | 66.7% | 66.7% | False |
| 0.75 | 0.115107 | 95.0% | 91.7% | 100.0% | 100.0% | False |
| 1.0 | 0.121812 | 100.0% | 100.0% | 100.0% | 100.0% | True |
| 1.25 | 0.132275 | 100.0% | 100.0% | 100.0% | 100.0% | True |
| 1.5 | 0.145884 | 100.0% | 100.0% | 100.0% | 100.0% | True |
| 1.75 | 0.161041 | 100.0% | 100.0% | 100.0% | 100.0% | True |
| 2.0 | 0.177625 | 100.0% | 100.0% | 100.0% | 100.0% | True |
| 2.5 | 0.214869 | 100.0% | 100.0% | 100.0% | 100.0% | True |

The selected scale has 60 pooled new and 60 pooled cumulative metric/horizon outcomes; the recent subset has 6 and 6, respectively. Coverage at all nine requested levels is:

| Central interval | All new | All cumulative | Recent new | Recent cumulative |
| --- | --- | --- | --- | --- |
| 10% | 11.7% | 5.0% | 16.7% | 0.0% |
| 20% | 30.0% | 25.0% | 33.3% | 16.7% |
| 30% | 41.7% | 40.0% | 33.3% | 33.3% |
| 40% | 50.0% | 50.0% | 33.3% | 33.3% |
| 50% | 68.3% | 65.0% | 66.7% | 66.7% |
| 60% | 80.0% | 73.3% | 66.7% | 66.7% |
| 70% | 88.3% | 88.3% | 83.3% | 83.3% |
| 80% | 95.0% | 93.3% | 100.0% | 100.0% |
| 90% | 100.0% | 100.0% | 100.0% | 100.0% |

These are pseudo-retrospective diagnostics using the present revised series, not real-time data vintages. Origins and outcomes overlap; cases and deaths are correlated, and recent outcomes also select the scale. Structural choices come from the prior forecast rather than a pre-specified independent validation exercise. The floor and coverage guards may make bands conservative. Nine probability levels cannot be separately established as calibrated from this small, dependent sample. The intervals are empirically checked and calibrated in the limited scale-selection sense above; reliable nominal coverage across every future regime, metric and horizon cannot be claimed. No apparent narrow-band coverage result is treated as independent validation.

**Mounted prior comparison.** The latest mounted reasoning, `reasoning/2026-10-06_numbers-forecast-full_v2.md`, identifies `prior_forecasts/numbers/2026-10-06_full_v2.csv` as the delivered prior. The unsuffixed draft was also inspected. The October 11 target has passed by issuance, but the present reference series ends October 10, so no prior Sunday target has a fully observed outcome. Consequently no complete-target error, WIS or interval hit/miss is assigned. The eight-day partial diagnostic is:

| Prior CSV | Metric | Oct 11 median (9 days) | Observed through Oct 10 (8 days) | 8/9 × median: diagnostic only |
| --- | --- | --- | --- | --- |
| 2026-10-06_full.csv | cases | 555 | 536 | 493.33 |
| 2026-10-06_full.csv | deaths | 278 | 256 | 247.11 |
| 2026-10-06_full_v2.csv | cases | 554 | 536 | 492.44 |
| 2026-10-06_full_v2.csv | deaths | 278 | 256 | 247.11 |

For the delivered v2 prior, the remaining additions needed to reach its nine-day medians after October 10 would be **18 cases and 22 deaths**: 554−536 and 278−256. The observed eight-day case increase of 536 is somewhat above the simple 8/9 constant-rate diagnostic of 492.44; the death increase of 256 is close to 247.11. Scaling a median by time is not a valid probabilistic partial-interval forecast and does not prove the prior missed. These diagnostics support refitting the level to the new anchor while retaining the cautious trend damping and uncertainty floor, rather than tightening uncertainty or introducing a new structural trend. The bridge changes from nine to eight days, weekly calibration is realigned to Saturday origins, and scale selection is rerun. Prior code was not mounted, so this implementation is independently written from the documented statistical specification.

**Forecast and uncertainty.** All nine intervals are in the labelled CSV; selected values are:

| Metric | Type | Sunday | Median | Central 90% interval |
| --- | --- | --- | --- | --- |
| cases | new | 2026-10-18 | 497 | 353–695 |
| cases | new | 2026-10-25 | 434 | 272–689 |
| cases | new | 2026-11-01 | 434 | 247–758 |
| cases | new | 2026-11-08 | 434 | 228–824 |
| cases | cumulative | 2026-10-18 | 9475 | 9331–9673 |
| cases | cumulative | 2026-10-25 | 9912 | 9628–10325 |
| cases | cumulative | 2026-11-01 | 10351 | 9898–11045 |
| cases | cumulative | 2026-11-08 | 10790 | 10148–11833 |
| deaths | new | 2026-10-18 | 253 | 178–356 |
| deaths | new | 2026-10-25 | 222 | 138–355 |
| deaths | new | 2026-11-01 | 223 | 126–391 |
| deaths | new | 2026-11-08 | 223 | 116–426 |
| deaths | cumulative | 2026-10-18 | 4589 | 4514–4692 |
| deaths | cumulative | 2026-10-25 | 4813 | 4666–5027 |
| deaths | cumulative | 2026-11-01 | 5039 | 4805–5398 |
| deaths | cumulative | 2026-11-08 | 5264 | 4933–5803 |

The first new-count interval is eight days and later intervals are seven, so a smaller later new total need not indicate a falling daily rate. Persistent rate and trend uncertainty, additional process shocks and accumulation generally widen relative uncertainty in later new counts and absolute uncertainty in cumulative counts. The distribution forecasts reported counts only. It neither estimates hidden infections nor produces a spillover or curve-change forecast. The available aggregate data are too thin to separate reporting artifacts from transmission changes or quantify independent national intervention effects.

**Reproduction and checks.** Run from `/work`:

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=tmp/python_deps python reasoning/code/numbers_forecast_2026_10_13.py
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=tmp/python_deps python reasoning/code/validate_numbers_2026_10_13.py reasoning/code/2026-10-13_numbers-diagnostics.json
```

Runtime: Python 3.12.14, NumPy 2.5.4. Dependencies and caches are below `tmp/`. The generator chooses a shared next-free `_vN` suffix for CSV, reasoning and diagnostics on reruns. The diagnostics `reasoning/code/2026-10-13_numbers-diagnostics.json` contain exact coefficients, calibration targets and quantiles, selection results, path correlations, all final CSV rows, named parameters and provenance hashes. Every CSV value follows from `load_data` → `fit` → `simulate` → `quantiles` → `rows_from_paths` with the recorded seed. No forecast value is manually entered.

The generator checks nonnegative integer counts, the exact header, 16 unique rows, calendar/bridge definitions, ordered quantiles, cumulative lower bounds and monotonicity, exact +1 translation, pathwise cumulative identities and cumulative deaths no greater than cases. The standalone validator additionally checks source/code/CSV hashes and reproduces all final quantiles from the seed and stored fit. These establish numerical coherence, not perfect predictive calibration.

Reference-series SHA-256: `90e42680c7b4f3f281cb7f3184b8a072154e28e555b47d994bc78a93782b9875`.

All judgments and numerical settings are named below. Window, recency and trend settings follow the prior's cautious short-window specification; uncertainty components and cross-metric dependence are retained baseline judgments; only the scale is selected on the available rolling calibration. Seeds and sample sizes control reproducibility and simulation precision, not epidemiological assumptions. Missing endpoints are omitted and negative revisions would stop a fit rather than silently converting them into incidence.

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
    0.5,
    0.75,
    1.0,
    1.25,
    1.5,
    1.75,
    2.0,
    2.5
  ],
  "inherited_uncertainty_scale_floor": 1.0,
  "minimum_calibration_90_coverage_each_type": 0.9,
  "minimum_recent_90_coverage_each_type": 0.9,
  "calibration_first_origin": "2026-08-01",
  "recent_calibration_origins": [
    "2026-09-19",
    "2026-09-26"
  ],
  "calibration_last_origin": "2026-09-26",
  "calibration_recency_half_life_weeks": 6.0,
  "calibration_paths": 12000,
  "final_paths": 250000,
  "calibration_seed": 1013000,
  "final_seed": 20261013,
  "weekly_interval_days": 7,
  "horizon_count": 4,
  "quantile_method": "inverted_cdf",
  "missing_endpoint_policy": "skip; no zero filling or interpolation",
  "negative_revision_policy": "reject negative fitted or evaluation increments",
  "cumulative_death_constraint": "cap daily deaths at cumulative cases minus previous deaths"
}
```
