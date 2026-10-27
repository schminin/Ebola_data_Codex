# DRC reported confirmed-count forecast — 2026-10-27

Output: `forecasts/numbers/2026-10-27_full.csv`. The forecast date and information cutoff are respectively **2026-10-27** and **2026-10-27T00:39:54Z**, supplied by the runtime contract. This is a forecast of reported national *confirmed* counts only; it does not estimate infections, ascertainment, a change in curve shape, or spillover.

## Evidence and scope

The sole source of current-outbreak numbers is `data/processed/DRC_numerical_data_daily.csv`, using only `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. Its source metadata is `data/processed/DRC_numerical_data_daily_metadata.json`; it records that the final national observation uses the repository's INSP fallback, with provenance [INSP SitRep 163](https://insp.cd/sitrep-n163-mve-bdbv-24-10-2026/) (activity date 2026-10-24; link recorded in the repository; accessed in the frozen input on 2026-10-27). The cached upstream component in the metadata ends earlier, but the prescribed combined series contains the 24 October fallback; that reference series controls this forecast. No web source was used for current-outbreak figures or for model inputs.

I read the newest qualitative summaries: `context_summary.json`, `spread_summary.json`, `npi_summary.json`, and `pharma_summary.json`. Their latest report-history entries are published **2026-10-25**, before the cutoff. I use only population-level reporting context. In particular, the context/NPI summaries report 87.1% contact follow-up on 24 October (with variation across reporting provinces), 94% reporting completeness at listed points of entry/control but much lower completeness in South Kivu, and continued resistance or refusals at several locations. These facts motivate ample reported-count uncertainty; they are neither an ascertainment multiplier nor a numerical correction. They also show continuing response activity, but no evidence identifies a DRC-wide effect size and timing within the four forecast weeks. Accordingly, `extra_intervention_log_effect_per_week=0`; any already-realized net effect remains in the recent reported trend.

The reference series has missing confirmed fields on 7–8 October, which are treated as missing rather than zero. The fixed seven-day differences below do not use either missing date as an endpoint. The processed-series metadata records historical parser/source discrepancies; none replaces the mandated combined national series.

## Anchor, targets, and observed dynamics

The last date on or before the cutoff reporting either requested metric is **2026-10-24**, and it reports both: **9,964 confirmed cases and 4,841 confirmed deaths**. Thus it is the common anchor. The first four Sundays strictly after the forecast date are 1, 8, 15, and 22 November.

| Horizon | Horizon date | Days from anchor | `new` interval |
|---|---:|---:|---|
| +1 | 2026-11-01 | 8 | 25 October–1 November (8 days; bridge) |
| +2 | 2026-11-08 | 15 | 2–8 November (7 days) |
| +3 | 2026-11-15 | 22 | 9–15 November (7 days) |
| +4 | 2026-11-22 | 29 | 16–22 November (7 days) |

The recent fixed-week increments that are actually fitted are:

| Week end | Cases calculation | Cases | Deaths calculation | Deaths |
|---|---|---:|---|---:|
| 2026-10-03 | 8,544 − 8,067 | 477 | 4,114 − 3,901 | 213 |
| 2026-10-10 | 8,978 − 8,544 | 434 | 4,336 − 4,114 | 222 |
| 2026-10-17 | 9,455 − 8,978 | 477 | 4,561 − 4,336 | 225 |
| 2026-10-24 | 9,964 − 9,455 | 509 | 4,841 − 4,561 | 280 |

This supports a roughly stable-to-rising reported case level. Death reports rose in the final week, but four observations do not support treating that as a certain sustained acceleration or a turning point. Deaths are modeled as their own reported series, rather than as a fixed fraction of cases; the observed weekly ratio is descriptive only, not an outcome probability or a delay model.

## Joint predictive distribution and reproducibility

Generator: `reasoning/code/numbers_forecast_2026_10_27.py`; diagnostics written by it: `reasoning/code/2026-10-27_numbers-diagnostics.json`; independent structural checker: `reasoning/code/validate_numbers_forecast_2026_10_27.py`. The CSV is generated from **250,000** simulated joint paths using seed `20261027`, and is not entered by hand. Reproduce from repository root with:

```sh
PYTHONPATH=tmp/python_deps python reasoning/code/numbers_forecast_2026_10_27.py
python reasoning/code/validate_numbers_forecast_2026_10_27.py
```

For each metric, the code fits weighted least squares to `log(W)` for the four increments above, with time `(-3,-2,-1,0)` and weights `(1,2,3,4)`. Let `a` be the fitted log weekly level and `b` its log slope. It uses

`A = 0.25*a + 0.75*log(W_latest)` and `g = 0.30*b`.

The fitting arithmetic generated in the diagnostics is:

| Metric | WLS weekly level `exp(a)` | Blended weekly level `exp(A)` | Raw log slope/week | Retained `g` |
|---|---:|---:|---:|---:|
| cases | 502.433 | 507.350 | 0.044867 | 0.013460 |
| deaths | 269.490 | 277.335 | 0.101122 | 0.030337 |

At day `d` after anchor, with `t=(d−0.5)/7`, `lambda=-log(0.80)`, and `H(t)=(1-exp(-lambda*t))/lambda`, the latent daily reported rate for metric `m` is

`log rate[m,d] = A[m] − log(7) + g[m]*H(t) + 0.13*Zlevel[m] + 0.10*H(t)*Zslope[m] + Walk[m,d]`.

`Walk` has daily increment SD `0.12/sqrt(7)`. The level, slope, and daily-walk shocks each have cases/deaths correlation 0.65; their families are independent. The weekly trend decays by a factor 0.80 per week, so it is not extrapolated indefinitely. Conditional daily counts are Gamma-Poisson with Gamma shape 12.0. These named uncertainty parameters represent noisy reported counts, reporting gaps, and uncertain trend persistence—not biology—and are forecast judgments rather than quantities estimable from four weeks. `extra_intervention_log_effect_per_week=0.0` names the decision not to add an unsupported separate intervention effect.

The simulated daily counts are summed into the 8-, 7-, 7-, and 7-day intervals above; on each path, `cumulative = anchor + cumulative sum(new)`. A bookkeeping cap prevents simulated cumulative deaths from exceeding simulated cumulative cases. Persistent shocks induce positive dependence across horizons and metrics. Quantiles use NumPy's `inverted_cdf` order-statistic method at 5%, 10%, ..., 95%; `loX`/`hiX` are the requested `(50−X/2)`/`(50+X/2)` percentiles. Thus only the +1 cumulative quantiles are exact anchor translations of matching `new` quantiles; later marginal quantiles are calculated from the cumulative paths, not by adding displayed quantiles.

The data are too thin for reliable re-estimation of each uncertainty component or for a strong formal calibration claim. The 0.13 level, 0.10 slope, 0.12 process, Gamma-shape-12 and 0.65 cross-metric settings are explicit conservative choices, held broad enough to cover reporting variability and the three-day information lag between the anchor and issue time. Later intervals widen because persistent trend uncertainty and new process shocks accumulate; the first bridge is eight rather than seven days.

## Prior comparison

The mounted prior is `prior_forecasts/numbers/2026-10-20_full.csv`, with supporting local reasoning `reasoning/2026-10-20_numbers-forecast-full.md`. Its first target ended 25 October, but the frozen current series stops at 24 October; therefore no prior horizon can be scored against a complete observed endpoint. Its anchor-to-24-October partial increase is 412 cases and 239 deaths over six days, within its seven-day +1 central 90% intervals (350–688 and 156–315 respectively), but this is not a valid interval-score comparison and does not tune the model. The current fit instead updates to the now-observed 17–24 October weekly increments above.

## Forecast summary

| Metric | Type | 1 Nov median (central 90%) | 8 Nov median (central 90%) | 15 Nov median (central 90%) | 22 Nov median (central 90%) |
|---|---|---:|---:|---:|---:|
| Cases | new | 582 (420–802) | 514 (329–798) | 518 (301–887) | 522 (279–972) |
| Cases | cumulative | 10,546 (10,384–10,766) | 11,064 (10,745–11,516) | 11,588 (11,077–12,354) | 12,116 (11,384–13,277) |
| Deaths | new | 321 (230–444) | 288 (183–448) | 294 (170–503) | 298 (158–556) |
| Deaths | cumulative | 5,162 (5,071–5,285) | 5,452 (5,273–5,706) | 5,749 (5,462–6,179) | 6,051 (5,638–6,707) |

The validator checks the exact header, 16 unique metric/type/horizon rows, Sunday geometry, 8/7/7/7 bridge structure, non-negative integer and ordered quantiles, cumulative non-decrease, and the required +1 anchor translation. It completed successfully on the delivered CSV.
