# DRC reported confirmed-count forecast — 2026-11-03

CSV: `forecasts/numbers/2026-11-03_full.csv`. Generator: `reasoning/code/numbers_forecast_2026_11_03.py`. Full numerical diagnostics, input hashes, software versions and historical scoring records: `reasoning/code/2026-11-03_numbers-diagnostics.json`. Independent structural checker: `reasoning/code/validate_numbers_forecast_2026_11_03.py`.

The forecast date is **2026-11-03** and the shared information cutoff is **2026-11-03T00:50:55Z**, both taken from the pipeline contract. This artifact forecasts national reported confirmed case and death counts only. It does not forecast infections, under-ascertainment, spillover, or a curve-shape change.

## Sources and cutoff

The sole input for all current-outbreak case/death figures and every model fit is `data/processed/DRC_numerical_data_daily.csv`, columns `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. National confirmed totals are not replaced by probable/suspected totals or by figures from qualitative summaries. The metadata file is `data/processed/DRC_numerical_data_daily_metadata.json`. It attributes the last observation to [INSP SitRep 170](https://insp.cd/sitrep-n170-mve-bdbv-31-10-2026/) (activity date 31 October; publication 1 November 2026, as recorded by local report histories). This URL is repository provenance, not a fetched source. The metadata's `checked_at` predates its own observations and is unsuitable as the information cutoff; the frozen contract and report publication dates govern.

Directory discovery found the current consolidated `context_summary.json`, `spread_summary.json`, `npi_summary.json` and `pharma_summary.json` under their respective `data/*-summaries/` directories. Their newest dated report-history entries are **2026-11-01**. September run logs are older. Only separable population-level reporting, access, response and coverage statements were used; no operational biological or clinical material was used or reproduced. All selected publication dates precede the issue time; undated claims are not used for intervention effects.

Relevant local evidence, using zero-based entry indices for traceability:

- `data/context-summaries/context_summary.json`, entries 18–19, and `data/npi-summaries/npi_summary.json`, entry 3: for 31 October, contact follow-up was 86.6% across six reporting provinces and entry/control-point reporting completeness was 87.1% across the five provinces tabulated. These are different denominators and are not used as ascertainment multipliers. Source: INSP SitRep 170, published 1 November, URL above.
- Context entry 241 reports disruption at a North Kivu control point and a continuing closure elsewhere, attributed to the local Africa CDC summary published 1 November; context entry 451 records a rumour in Bunia that the response had ended, explicitly denied by the report. Source for the latter: [INSP SitRep 169](https://insp.cd/sitrep-n169-mve-bdbv-30-10-2026/), activity 30 October, published 31 October. The Africa CDC item is used only through the repository; its local history identifies `2026-11-01_bundibugyo_sitrep.pdf`, with no URL supplied in that history.
- Spread entry 59 records continuing reported activity in Kalunguta in the 31 October daily table; this supports ongoing national reporting, without importing local case counts into the fit. NPI entry 265 records continuing community outreach in North Kivu. Both cite SitRep 170, published 1 November.
- `data/pharma-summaries/pharma_summary.json`, entries 66 and 164, reports ongoing vaccination and partial, uneven coverage, with product identification absent in the selected reports. These are population-level coverage findings (SitReps 169–170, published 31 October–1 November), not evidence of a quantified nationwide effect on these confirmed-count targets. Possible benefits are neither assumed absent nor assigned an unsupported magnitude or onset. Effects already visible in reports enter the fitted trend; the separate effect parameter is zero. Low/high paths allow the net trajectory to improve or worsen.

For bounded forecasting-method background only, I consulted Hyndman and Athanasopoulos, *Forecasting: Principles and Practice*, third edition (2021), [damped trend methods](https://otexts.com/fpp3/exponential-smoothing.html) and [rolling-origin evaluation and distributional scores](https://otexts.com/fpp3/toolbox.html), accessed 2026-11-03. These support damping uncertain extrapolations and testing forecasts using past-only fitting. They supply no outbreak figures or parameter values. The model below is a custom reported-count simulation, not a claim to reproduce the textbook ETS model. Only longstanding methods published before the cutoff are used.

## Anchor, dates and reporting artifacts

The common anchor is **2026-10-31: 10,467 confirmed cases and 5,103 confirmed deaths**. Both metrics are observed that day; there is no metric-specific stale anchor. The first four Sundays strictly after 3 November are:

| Horizon | Target | Days from anchor | New-count interval |
|---|---|---:|---|
| +1 | 2026-11-08 | 8 | 1–8 November, 8-day bridge |
| +2 | 2026-11-15 | 15 | 9–15 November, 7 days |
| +3 | 2026-11-22 | 22 | 16–22 November, 7 days |
| +4 | 2026-11-29 | 29 | 23–29 November, 7 days |

Missing confirmed values on 7–8 October remain missing, not zero. The 30 October confirmed-death field is also missing in the reference series. Its metadata records a conflicting fallback death value of **5,372**, versus the reference's **5,026 on 29 October** and **5,103 on 31 October**. Substituting the metadata value would create a jump and reversal unsupported by the prescribed series. I retain the missing field, fit fixed-week differences with observed endpoints, and anchor on 5,103. The metadata also records older parser/source disagreements; none overrides the reference CSV. No daily backlog allocation, reporting-delay distribution or completeness adjustment is identifiable here. Historical report vintages are unavailable, which limits retrospective calibration.

## Growth and death arithmetic

Four complete seven-day increments ending at the anchor are fitted:

| Week end | Confirmed cases | Confirmed deaths |
|---|---|---|
| 2026-10-10 | 8978 − 8544 = 434 | 4336 − 4114 = 222 |
| 2026-10-17 | 9455 − 8978 = 477 | 4561 − 4336 = 225 |
| 2026-10-24 | 9964 − 9455 = 509 | 4841 − 4561 = 280 |
| 2026-10-31 | 10467 − 9964 = 503 | 5103 − 4841 = 262 |

Cases changed from 509 to 503 in the latest week, **−1.18%**; deaths changed from 280 to 262, **−6.43%**. The four-week totals are **1,923 cases and 989 deaths** (10,467−8,544 and 5,103−4,114). The death/case increment ratio is 262/503 = **0.521** in the latest week and 989/1,923 = **0.514** over four weeks. These are reporting ratios, not an individual fatality probability. A longer upward tendency and a one-week easing coexist; neither warrants a forced turning point.

Deaths have their own level and trend. There is no fixed CFR multiplier, assumed individual outcome delay or imported biological parameter. The cumulative death/case ratio 5,103/10,467 = **0.488** is descriptive and not a model input. Available aggregate data cannot identify a reliable lag-adjusted CFR.

For each metric, weighted least squares fits `log(W_j) = a + b*x_j` to the four weekly increments with `x=(-3,-2,-1,0)` and weights `(1,2,3,4)`. The forecast log weekly level is `A=0.25*a+0.75*log(W_latest)` and retained slope is `g=0.30*b`. The fitted values are:

| Metric | exp(a) | exp(A) | Raw b per week | Retained g per week |
|---|---:|---:|---:|---:|
| cases | 512.295746 | 505.308003 | 0.040124 | 0.012037 |
| deaths | 271.739733 | 264.401707 | 0.063582 | 0.019075 |

At day `d=1,...,29` after the anchor, `t=(d−0.5)/7`, `lambda=−log(0.80)`, and `H(t)=(1−exp(−lambda*t))/lambda`. The daily rate on each path is:

```
log(rate[m,d]) = A[m] - log(7) + g[m]*H(t)
                + extra_intervention_log_effect_per_week*t
                + s*0.13*Zlevel[m] + s*0.10*H(t)*Zslope[m]
                + Walk[m,d]
Walk daily increment = s*0.12/sqrt(7) * Zwalk[m,d]
shape = 12 / s**2
daily intensity ~ Gamma(shape, scale=rate/shape)
daily reported increment ~ Poisson(daily intensity)
```

Level, slope and walk families are independent, but each has cases/deaths correlation 0.65. Shocks are standard normal. The level and slope draws persist across horizons; walk shocks accumulate. Conditional Gamma and Poisson draws are independent by day and metric. The selected uncertainty multiplier is **s=0.75**. The slope damping reduces unsupported long-term extrapolation, without imposing a sign change. Rates are lognormal across paths; `rate` is a conditional count mean, not an assertion that its deterministic value equals the marginal count median.

Each day's death increment is capped only if necessary to keep cumulative confirmed deaths no greater than cumulative confirmed cases. This cap applied to **0 path-days** in the delivered simulation. Non-negative daily counts are aggregated into 8/7/7/7-day increments. Every path obeys `cumulative[h]=anchor+sum(new[0:h+1])`; no marginal quantiles are added to form later cumulative quantiles.

## Calibration, assumptions and limitations

The base structure is informed by, but independently refitted from, the prior reasoning. All base uncertainty settings are explicit judgments: log-level SD 0.13 protects against uncertain recent reporting; slope SD 0.10 and process SD 0.12 allow divergent reported trends; daily Gamma shape 12 permits extra-Poisson variation; correlation 0.65 encodes shared epidemic/reporting pressures. Four-week recency, weights 1–4, latest-week blend 0.75, trend retention 0.30 and damping 0.80 stabilize a thin series. These constants are not estimated biological quantities. The coefficient of any separately added intervention effect is zero because coverage/effect/timing data are insufficient, not because interventions cannot work.

Uncertainty is empirically tuned by a **single common multiplier** on level, slope, process and Gamma extra-Poisson noise, selected by minimum mean normalized weighted interval score (WIS). Candidate multipliers are 0.75, 1, 1.25, 1.5 and 2. The minimum 0.75 is a judgmental uncertainty floor: the smooth processed series should not eliminate plausible future reporting variation. For each candidate, historical origins 1, 8, 15 and 22 August use only the preceding four weekly increments for their level/trend. Their targets use exactly the current 8/15/22/29-day geometry and all end by 20 September. Missing endpoints are omitted, never imputed. The model uses 20,000 paths per origin. Thus this is retrospective tuning on the current frozen series, not historical real-time validation.

For each scored row, WIS is `(0.5*abs(y−median)+sum(alpha/2*IS_alpha))/9.5`, where `alpha=1−central_width`, and `IS_alpha=(hi−lo)+(2/alpha)*max(lo−y,0)+(2/alpha)*max(y−hi,0)`. Its normalizer is the fitted origin's latest weekly increment times interval exposure/7 (total exposure for cumulative). This gives comparable weight to metrics and horizons; new and cumulative are both scored and are explicitly dependent observations. No current target outcome is used in tuning.

| Multiplier | Mean normalized WIS | Calibration 50% coverage | Calibration 90% coverage |
|---|---:|---:|---:|
| 0.75 | 0.094851 | 46.9% | 100.0% |
| 1.0 | 0.100935 | 62.5% | 100.0% |
| 1.25 | 0.110616 | 79.7% | 100.0% |
| 1.5 | 0.122665 | 87.5% | 100.0% |
| 2.0 | 0.150409 | 100.0% | 100.0% |

A fixed selected scale is then assessed at later origins 26 September–17 October, using 40,000 paths per origin and all available target endpoints through 31 October. The earliest validation target is 4 October, after the final calibration target on 20 September. These records are disclosed in the diagnostics. No adjustment is made using their scores. There are **40 metric/type/horizon scores**, with repeated and overlapping validation outcomes; they must not be interpreted as independent coverage trials. Nominal versus observed coverage across those records is:

| Nominal central interval | Later-origin observed coverage |
|---|---:|
| 10% | 7.5% |
| 20% | 7.5% |
| 30% | 17.5% |
| 40% | 22.5% |
| 50% | 32.5% |
| 60% | 47.5% |
| 70% | 62.5% |
| 80% | 82.5% |
| 90% | 100.0% |

The reported intervals are quantiles of an empirically tuned predictive distribution, but exact 10%–90% calibration is not established: there are few independent epidemic weeks, overlapping outcomes, no report-vintage archive and unresolved reporting artifacts. The code and coverage table make deviations visible rather than asserting calibration guarantees. The current missing death report and heterogeneous response favor retaining the declared uncertainty floor. There is insufficient evidence for a defensible separate backlog, intervention-effect, onset-date, or mortality-delay model.

Persistent level/slope shocks generate dependence across all four intervals; cumulative intervals widen as uncertainty accumulates. Weekly-increment intervals generally widen in relative terms with horizon. The +1 bridge includes eight days and unobserved days between anchor and issue time, so its raw width/median need not be smaller than +2's seven-day width/median. All 19 marginal quantiles are computed with the inverse empirical CDF at 5%,10%,...,95%. Thus central 10% is 45%–55%, central 90% is 5%–95%. Integer order statistics preserve ordering and +1 anchor translation.

## Mounted prior comparison

Read `reasoning/2026-10-27_numbers-forecast-full.md` and `prior_forecasts/numbers/2026-10-27_full.csv`. The prior anchor was 24 October (9,964 cases, 4,841 deaths) and its first target was 1 November. That horizon has passed in calendar time, but the frozen series ends on 31 October, so **no complete prior target can yet be scored**. The observed partial increase through 31 October is **503 cases and 262 deaths over seven of the prior bridge's eight days**. The prior's full eight-day median was 582 cases / 321 deaths, with central 90% intervals 420–802 / 230–444. Partial counts being inside those intervals is not evidence of coverage, nor a valid error score.

The latest week's death increase eased from 280 to 262, so the newly fitted death level and slope replace the prior's 277.335/week level and 0.030337/week retained slope. The case fit similarly updates from a 507.350/week level and 0.013460/week slope. No ad hoc bias correction is based on the incomplete prior target. A new explicit historical WIS scale selection and later-origin coverage assessment replace an untested assertion about interval widths; the base process structure remains interpretable alongside the prior.

## Forecast output and reproducibility

| Metric | Type | Sunday | Median | Central 90% |
|---|---|---|---:|---:|
| cases | new | 2026-11-08 | 580 | 452–740 |
| cases | new | 2026-11-15 | 513 | 366–712 |
| cases | new | 2026-11-22 | 516 | 342–773 |
| cases | new | 2026-11-29 | 519 | 324–830 |
| cases | cumulative | 2026-11-08 | 11047 | 10919–11207 |
| cases | cumulative | 2026-11-15 | 11562 | 11312–11884 |
| cases | cumulative | 2026-11-22 | 12081 | 11683–12621 |
| cases | cumulative | 2026-11-29 | 12604 | 12030–13415 |
| deaths | new | 2026-11-08 | 305 | 235–392 |
| deaths | new | 2026-11-15 | 271 | 191–379 |
| deaths | new | 2026-11-22 | 274 | 180–411 |
| deaths | new | 2026-11-29 | 276 | 171–442 |
| deaths | cumulative | 2026-11-08 | 5408 | 5338–5495 |
| deaths | cumulative | 2026-11-15 | 5680 | 5545–5853 |
| deaths | cumulative | 2026-11-22 | 5955 | 5742–6243 |
| deaths | cumulative | 2026-11-29 | 6233 | 5927–6664 |

The full CSV contains all nine central intervals. Every number is computed from the generator; none is typed as a forecast input. Reproduce from repository root (NumPy was installed only under `tmp/python_deps`):

```sh
PYTHONPATH=tmp/python_deps python reasoning/code/numbers_forecast_2026_11_03.py
python reasoning/code/validate_numbers_forecast_2026_11_03.py forecasts/numbers/2026-11-03_full.csv
```

The generator selects the next free `_vN` suffix on reruns for the CSV, Markdown and diagnostics, preserving earlier artifacts. Repeating the same inputs, parameters, NumPy version and seed regenerates the same numerical values. There are 250,000 final joint paths with seed 20261103. The diagnostics retain the full parameter dictionary, input SHA-256 hashes, software versions, fit arithmetic, scoring records, and a hash of the final new-count paths.

Named parameters (the generator is authoritative):

```json
{
  "forecast_date": "2026-11-03",
  "issue_time": "2026-11-03T00:50:55Z",
  "seed": 20261103,
  "n_paths": 250000,
  "calibration_paths": 20000,
  "validation_paths": 40000,
  "fit_weeks": 4,
  "fit_weights": [
    1,
    2,
    3,
    4
  ],
  "latest_week_log_level_weight": 0.75,
  "slope_retention": 0.3,
  "weekly_trend_damping": 0.8,
  "level_log_sd": 0.13,
  "slope_log_sd_per_week": 0.1,
  "process_log_sd_per_sqrt_week": 0.12,
  "daily_gamma_shape": 12.0,
  "cross_metric_correlation": 0.65,
  "extra_intervention_log_effect_per_week": 0.0,
  "scale_candidates": [
    0.75,
    1.0,
    1.25,
    1.5,
    2.0
  ],
  "calibration_origins": [
    "2026-08-01",
    "2026-08-08",
    "2026-08-15",
    "2026-08-22"
  ],
  "validation_origins": [
    "2026-09-26",
    "2026-10-03",
    "2026-10-10",
    "2026-10-17"
  ],
  "quantile_method": "inverted_cdf",
  "negative_training_increment_policy": "reject_origin",
  "missing_endpoint_policy": "omit_target_or_reject_fit_without_imputation",
  "death_cumulative_cap": true
}
```

Structural checks enforce the exact requested header, 16 unique rows, DRC only, confirmed metrics, four correct Sundays, days from anchor, non-negative integer and ordered quantiles, non-decreasing cumulative quantiles above each anchor, and exact +1 anchor translation. Path-level checks enforce non-negative increments and cumulative accounting. The independent checker also reopens the saved CSV and verifies the calendar and anchor against the input series. Both the generator's checks and the independent checker passed for the delivered CSV.
