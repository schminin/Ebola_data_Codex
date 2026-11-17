# DRC reported confirmed counts — 17 November 2026

CSV: `{{CSV_PATH}}`. Reproducible generator: `reasoning/code/numbers_forecast_2026_11_17.py`.
Full numerical diagnostics and retrospective scoring records: `{{DIAG_PATH}}`.
Independent checker: `reasoning/code/validate_numbers_forecast_2026_11_17.py`.

The forecast date is **2026-11-17** and the information cutoff is **2026-11-17T00:37:04Z**, from `run-context.json` and the supplied pipeline contract. The frozen bundle's `available_at` agrees with that cutoff. These are forecasts of **reported national confirmed cases and confirmed deaths**, separately, for DRC only. No estimate of infections, ascertainment, spillover, or a curve-shape-change probability is produced.

## Evidence, eligibility and provenance

All current-outbreak case and death observations, including retrospective outcomes, come exclusively from `data/processed/DRC_numerical_data_daily.csv`, columns `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. The newest row is 14 November. Its provenance in `data/processed/DRC_numerical_data_daily_metadata.json` is [INSP SitRep 184](https://insp.cd/sitrep-n184-mve-bdbv-14-11-2026/), activity **14 November 2026**, publication **15 November 2026** as recorded in local summary histories (`2026-11-14_INSP_report.pdf`). This is an in-repository source attribution; the linked report was not fetched. The metadata's old top-level `checked_at` is not used as a publication cutoff. The frozen bundle and dated report histories establish eligibility.

Directory discovery found consolidated `context_summary.json`, `spread_summary.json`, `npi_summary.json`, and `pharma_summary.json` in their respective `data/*-summaries/` directories, each with report histories through **15 November 2026**. These supersede the September run logs for recency. Only separable population-level passages were used, with no operational biological or clinical information incorporated. Relevant zero-based entry indices and publication dates are:

- `data/context-summaries/context_summary.json`, entry **18**: contact follow-up was **83.1% on 14 November**, with heterogeneous provincial coverage and South Ubangi data unavailable. This improves on **69.8% on 7 November**, documented in the mounted prior reasoning, but does not establish complete or stable reporting. Entry **19** reports uneven point-of-entry/control reporting and a Bas-Uele inconsistency: the table labels **17/22** as **72%**, while the narrative gives **77.3%**. Neither measure is a national confirmed-case ascertainment fraction. Both latest histories cite SitRep 184, publication 15 November, URL above.
- Context entries **620–622** report security-resource and communication constraints of unspecified geographic extent on 14 November (SitRep 184, publication 15 November). These support uncertainty about reporting stability, not a deterministic count correction.
- `data/npi-summaries/npi_summary.json`, entries **3** and **24**, report continuing contact follow-up and community risk communication through 14 November (SitRep 184, publication 15 November). Response activity may already influence the observed series; its additional aggregate effect is not identified.
- `data/spread-summaries/spread_summary.json`, entries **38** and **59**, record continuing reported activity in Fataki and Kalunguta on 14 November (SitRep 184, publication 15 November). Entry **92** records renewed reporting in Kambala on 12 November, with the introduction date and pathway unspecified (`2026-11-12_INSP_report.pdf`, publication 13 November). These findings argue against assuming an imminent nationwide cessation; no local count is substituted into the national model.
- `data/pharma-summaries/pharma_summary.json`, entry **66**, reports ongoing vaccination across several North Kivu health zones through 14 November (SitRep 184, publication 15 November). Entry **67**, latest publication 13 November (`2026-11-12_INSP_report.pdf`), reports continuing activity elsewhere and unreconciled coverage denominators. These summaries do not identify a defensible nationwide effective coverage, incremental effect size, or timing of a change in reported counts. Hence `extra_intervention_log_effect_per_week=0` adds no separately quantified effect. This does not assume zero benefit: effects already reflected in recent reports enter the fitted level and slope, and the predictive distribution allows subsequent improvement or deterioration. No product-specific efficacy, clinical advice or operational detail is assumed.

The newest mounted prior is `reasoning/2026-11-10_numbers-forecast-full.md`; its forecast CSV is `prior_forecasts/numbers/2026-11-10_full.csv`. Its model structure is treated as a prior modeling choice and independently implemented and refitted, not copied forecast values. The old generator and diagnostics referenced by that reasoning are not mounted.

Bounded web research used only statistical forecasting references: Hyndman and Athanasopoulos, *Forecasting: Principles and Practice*, third edition (**2021**), [damped trend methods](https://otexts.com/fpp3/exponential-smoothing.html) and [rolling-origin evaluation and distributional forecast scoring](https://otexts.com/fpp3/toolbox.html), accessed **2026-11-17**. The original requested URLs `/fpp3/holt.html`, `/fpp3/tscv.html` and `/fpp3/distaccuracy.html` redirect to those chapters. Only established pre-cutoff methods are used; no later substantive development, outbreak figure or numerical model parameter comes from the web. Damping moderates extrapolation, while rolling-origin evaluation fits only observations preceding each origin. The custom count simulation below is not an ETS implementation. No biological parameter or historical outbreak count is imported.

## Anchor, intervals and reporting artifacts

The common anchor is **2026-11-14: 11,376 confirmed cases and 5,568 confirmed deaths**. Both metrics are observed on that date. Each anchor is its latest nonmissing cumulative value at or before the common anchor date.

| Horizon | Sunday | Days from anchor | New-count interval, inclusive | Length |
| --- | --- | --- | --- | --- |
| +1 | 2026-11-22 | 8 | 15–22 November | 8 days |
| +2 | 2026-11-29 | 15 | 23–29 November | 7 days |
| +3 | 2026-12-06 | 22 | 30 November–6 December | 7 days |
| +4 | 2026-12-13 | 29 | 7–13 December | 7 days |

The first interval bridges unobserved days already elapsed by issue time as well as future days. Unreported days are not zero. Exact weekly endpoint differences avoid treating a multi-day reporting catch-up as a single-day surge: 2 November has no row, and confirmed observations are missing on 7–8 October. Neither imputation nor a delay correction is applied. The recent weekly totals show no isolated large backlog jump, but daily backlog sizes, delays and reporting-intensity changes are not separately identifiable. Right-truncation remains a source of predictive uncertainty. The model assumes future nonnegative reported increments and does not simulate downward retrospective revisions, consistent with the requested cumulative constraints.

The metadata records **5,058 reference deaths versus 5,372 parser deaths on 30 October**, and **10,878 reference cases versus 10,879 parser cases on 6 November**. Earlier October parser conflicts are also recorded. All calculations retain the prescribed national CSV values. Qualitative-summary local figures are not reconciled into a replacement national total. There is no complete archive of data vintages; backtesting the frozen series cannot eliminate revision bias or reproduce historic publication lags.

## Recent arithmetic and model

Four observed seven-day increments determine each metric's separate level and trend:

{{WEEKLY_TABLE}}

Cases changed from **453 to 456** in the latest week: `(456/453 − 1) × 100 = 0.66%`. Deaths changed from **220 to 245**: `(245/220 − 1) × 100 = 11.36%`. Four-week increases are `11,376 − 9,455 = 1,921` cases and `5,568 − 4,561 = 1,007` deaths. Latest and four-week death/case reporting ratios are `245/456 = 0.5373` and `1,007/1,921 = 0.5242`. These ratios describe reported increments, not individual fatality risks. Deaths are forecast from their own observations; no CFR multiplier or clinical outcome-delay assumption is used.

The latest case level is nearly unchanged, and the death level has rebounded from the preceding week. Across the four-week fitting window both fitted slopes remain slightly negative. Weak slopes are shrunk and damped; no future turning date or sign change is imposed.

For each metric, weighted least squares fits `log(W_j) = a + b*x_j` to four weekly increments with `x=(-3,-2,-1,0)` and weights `(1,2,3,4)`. Set `A=0.25*a+0.75*log(W_latest)` and `g=0.30*b`:

{{FIT_TABLE}}

At future day `d=1,...,29`, let `t=(d−0.5)/7`, `lambda=−log(0.80)` and `H(t)=(1−exp(−lambda*t))/lambda`. The midpoint assigns each day's rate within its day-long exposure. The simulation uses:

```text
log(rate[m,d]) = A[m] − log(7) + g[m]*H(t)
                + extra_intervention_log_effect_per_week*t
                + s*0.13*Zlevel[m] + s*0.10*H(t)*Zslope[m]
                + Walk[m,d]
Walk daily innovation = s*0.12/sqrt(7) * Zwalk[m,d]
daily intensity ~ Gamma(shape=12/s², scale=rate/(12/s²))
daily reported increment ~ Poisson(daily intensity)
```

Each Gaussian family is independent of the others; within a family, cases and deaths have correlation **0.65**. Level and slope shocks persist across all horizons, the walk accumulates daily, and the Gamma/Poisson reporting draws are conditionally independent across days and metrics. This creates dependence between horizons and between metrics without fixing a death-to-case proportion. All four intervals are aggregated from the same daily path. Lognormal mixing is asymmetric: the deterministic rate is not asserted to equal the marginal count median.

The empirically chosen base scale is **{{BASE_SCALE}}**. Multiplying by the named context allowance **1.15** gives **s={{DELIVERED_SCALE}}**. This retains the prior allowance because coverage remains uneven and uncertainty about reporting persists, despite the improvement in follow-up. It does not increase the allowance merely because response constraints remain, and does not convert the follow-up percentage into hidden infections. The allowance is judgmental, not an estimated causal effect.

A daily death increment is capped only if it would otherwise make cumulative confirmed deaths exceed cumulative confirmed cases. This affected **{{CAPPED}} path-days**. The generator asserts nonnegativity, the cap, and pathwise cumulative accounting. The same **250,000** joint paths, random seed **20261117**, produce every output quantile by the inverse empirical CDF (`numpy.quantile`, `method='inverted_cdf'`). Probabilities are 5%, 10%, …, 95%. Central width X uses `(50−X/2)%` and `(50+X/2)%`, so 45%/55% gives the central 10% interval and 5%/95% gives the central 90% interval. Integer order statistics require no post-hoc rounding.

For every path, `cumulative[h]=anchor+sum(new[0:h+1])`. The later cumulative quantiles are taken from these path totals, never from sums of marginal quantiles. At +1 every cumulative quantile equals its matching new-count quantile plus the anchor. Later cumulative quantiles are nondecreasing because every path is nondecreasing.

## Calibration, choices and limitations

The prior's short-memory structure is retained: four weeks, recency weights 1–4, latest-week log-level weight 0.75, slope retention 0.30, damping 0.80, log-level SD 0.13, log-slope SD 0.10, weekly process SD 0.12, and daily Gamma shape 12. These are named structural judgments, not biological quantities or independently estimated causal parameters. The 0.65 cross-metric correlation is also judgmental and weakly identified. Latest-week weighting makes the level responsive; slope shrinkage and damping avoid extrapolating short runs of changes too strongly. A common empirically selected uncertainty scale adjusts all standard deviations and Gamma variation. The lower candidate bound 0.75 is an explicit uncertainty floor for a smooth processed series. Simulation sizes and random seeds are numerical reproducibility choices. The dictionary below exposes every model choice.

Calibration origins are **1, 8, 15 and 22 August**; each fit uses only its four preceding weeks. Targets use exactly **8/15/22/29-day** endpoints and all end by **20 September**. Select the scale minimizing mean normalized weighted interval score (WIS) over `0.75, 1, 1.25, 1.5, 2`, with 20,000 paths per origin. Missing target endpoints are omitted and missing training endpoints reject a fit; no endpoint is interpolated. Every retained score is in the diagnostics.

For each observed row, `WIS = [0.5*abs(y−median) + Σ(alpha/2)*IS_alpha]/9.5`, over the nine central intervals, where `alpha=1−width/100` and `IS_alpha=hi−lo+(2/alpha)*max(lo−y,0)+(2/alpha)*max(y−hi,0)`. Scores are normalized by the origin's latest weekly increment times the relevant exposure divided by seven. Exposure means the interval length for new counts and total days since origin for cumulative counts. Metric, type and horizon rows receive equal weight.

{{CAL_TABLE}}

Later diagnostic origins are **26 September and 3, 10, 17, 24 and 31 October**; only observed endpoints through **14 November** are scored. There are **{{N_EVAL}}** metric/type/horizon rows, using 40,000 paths per origin, with base and delivered scales evaluated separately:

{{EVAL_TABLE}}

These are empirical tuning and diagnostic coverage results, not a claim of exact calibration. The effective sample is small: outcomes overlap, and new/cumulative rows are dependent. Evaluation uses the current frozen vintage, which may contain later revisions. The structural model and context allowance were informed by previous runs and their diagnostic evidence, so the later-origin assessment is not a wholly untouched model-selection holdout. Aggregate coverage may conceal horizon- or metric-specific miscalibration; all rows are supplied for inspection. No reported count forecast can defensibly identify individual reporting-delay changes, separate causal intervention effects, or lag-adjusted mortality from these inputs alone.

Persisting level/slope uncertainty and accumulating process uncertainty widen cumulative intervals with horizon. Weekly increments generally become more uncertain in relative terms. The first interval has eight days while the next three have seven, so its raw width need not be smaller than +2's. The output table shows the actual resulting widths; no artificial monotonic-width adjustment is applied to new-count intervals.

## Mounted prior comparison and update

The mounted **10 November** forecast anchored on **7 November**, at **10,920 cases and 5,323 deaths**, and targeted **15 November** first. That target has passed in calendar time, but the new frozen series ends on **14 November**. Therefore **no completed mounted-prior horizon can yet be scored**; this is a reporting gap, not a forecast success or failure.

Observed partial bridge increases are `11,376−10,920 = 456` cases and `5,568−5,323 = 245` deaths over seven of the prior eight days. The prior complete-bridge medians were **517 cases and 252 deaths**, with central 90% intervals **389–682** and **187–335**. Seven-day partial totals are not comparable as final errors or interval coverage. No numerical bias correction is fitted to this incomplete target. The generator reads the mounted CSV and performs this availability check rather than relying on prior narrative alone:

```json
{{PRIOR_JSON}}
```

The new observations refit the prior's weekly levels (**455.982 cases / 222.777 deaths**) and retained log-slopes (**−0.010091 / −0.015818**) to the fitted values above. The case level remains similar and the fitted death level rises. The prior's reported central 50% diagnostic coverage of **57.1%** and 90% coverage of **100%** do not support an additional broad uncertainty increase from an incomplete target. The 1.15 reporting allowance is retained, explicit scale selection is rerun, and later-origin evaluation is extended through newly observed endpoints. Prior numbers here are forecast artifacts, never replacements for observed counts.

## Output and reproduction

{{OUTPUT_TABLE}}

All 16 CSV rows include the median and central 10%, 20%, …, 90% intervals. Every forecast value is computed by the generator from the frozen count source, parameter dictionary and seed. Diagnostics save fitted arithmetic, complete calibration/evaluation records, prior comparison, interval correlations, software versions, input/code/prior hashes, and a hash of the joint increment paths. The reasoning template is `reasoning/code/numbers_reasoning_2026_11_17_template.md`.

From the repository root, use Python 3.12 and NumPy **{{NUMPY}}** (installed only below `tmp/python_deps` for this run):

```sh
PYTHONPATH=tmp/python_deps python reasoning/code/numbers_forecast_2026_11_17.py
python reasoning/code/validate_numbers_forecast_2026_11_17.py {{CSV_PATH}}
```

The generator selects a coordinated next-free `_vN` suffix for CSV, reasoning and diagnostics without overwriting mounted files. The same input, code, parameters, seed and NumPy version reproduce numerical values. The independent validator reopens the saved CSV, checks the exact header, 16 unique combinations, dates and exposures, DRC scope, nonnegative ordered integer quantiles, cumulative anchor bounds and monotonicity, and every +1 translation. Generator assertions verify sample-path accounting; the validator checks the exported marginal summaries. Structural checks do not establish predictive accuracy.

```json
{{PARAMETERS}}
```
