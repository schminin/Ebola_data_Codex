DRC reported confirmed count forecast, issued 20 October 2026

The forecast is `forecasts/numbers/2026-10-20_full.csv`. It contains 16 rows and all 19 required marginal quantiles for cases/deaths × new/cumulative × four Sundays. The forecast date is **2026-10-20**, and the information cutoff is **2026-10-20T00:35:36Z**, both taken from the pipeline runtime contract. This forecasts reported confirmed counts only; it does not estimate unreported infections, under-ascertainment, spillover, or the timing of a change in curve shape.

The sole current-outbreak count input is `data/processed/DRC_numerical_data_daily.csv`, using `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. The anchor is **2026-10-18: 9,552 cases and 4,602 deaths**. Both metrics are reported on that date, so neither requires an older metric-specific anchor. The metadata identifies the 18 October INSP report as the fallback source for that row; its report history in the qualitative summaries dates publication to 19 October, before the cutoff. The metadata's upstream-series entries stop at 16 October and its top-level `checked_at` timestamp is stale; the required combined CSV, rather than those stale metadata fields, determines the anchor. There is no substitution of web counts.

The first four Sundays strictly after the forecast date are 25 October, 1 November, 8 November and 15 November. Leads from the anchor are 7, 14, 21 and 28 days. The first new-count interval is **19–25 October inclusive**, including the two unobserved days before issuance; the later intervals are 26 October–1 November, 2–8 November and 9–15 November. Each happens to contain seven days in this run. Counts on the anchor date are excluded from the first increment.

Reference CSV SHA-256: `e45fa919eee8fc4a757e2cdb7e1c031b78c3379bbd769deaa9c310f36a78a160`. Generator SHA-256: `0a8afde6cc1bbc830d039a81d5efac21943d93ef0f6f5e998c3ce9037f348c3b`. The diagnostics record the Python version and complete parameter dictionary.

Evidence selection and source provenance

All requested directories were listed. The newest retained report history in each of the context, spread, NPI and pharma summaries is 19 October, covering activities or surveillance through 18 October. The dated run-output filenames ending in September are older than the accumulated summary contents. Repository web-research summaries include publications through 19 October, marked accessed on 20 October. These are frozen pipeline inputs; only publication dates before issue time were used. Date-only publications on 20 October, undated claims, and later publications were not introduced. Source review was limited to population-level findings and response status; operational biological or clinical material was excluded.

The following repository locations supply the qualitative evidence. Array indices below are zero-based and identify the reviewed records, not independent observations.

| Repository input | Dated finding used | Effect on model |
|---|---|---|
| `data/context-summaries/context_summary.json` | Records 126, 338, 346, 348–350, 353: access incidents, community resistance, financing/resource gaps, and a local mobility disruption, reported 17–19 October. Records 252, 263, 265: incomplete activity reporting. | Retain reporting uncertainty; these activity-reporting gaps do not quantify missing confirmed cases. |
| `data/spread-summaries/spread_summary.json` | Location/status fields remain active across multiple DRC provinces through 18 October; report history through 19 October. | No geographically uniform decline or imposed turning point. |
| `data/npi-summaries/npi_summary.json` | Records 3, 24, 76, 140, 147: ongoing follow-up and community engagement, with uneven coverage, reported through 19 October. | Existing effects can already be embedded in recent rates; no separately identified national step change. |
| `data/pharma-summaries/pharma_summary.json` | Records 0, 53, 66, 67, 111, 123, 129, 130: expanded access, a newly opened facility, continuing but uneven staff vaccination, supply constraints, and an initiative still in preparation; reports through 19 October. | Some response benefits are plausible during the window, but rollout status alone supplies no target-specific causal effect size. No additional numerical coefficient is inferred. |
| `data/web_research/effectiveness_summary.json` | Records 42 and 50: qualified improvement claims and a local interruption of confirmations, publications 15–19 October. | Local improvement does not establish a national decline or causal intervention effect. |
| `data/web_research/acceptance_summary.json` | Records 77–79: concern about low care uptake, appeals against attacks, and stigma, publications 15–19 October. | Retain uncertainty about the stability of reported rates. |
| `data/web_research/other_findings_summary.json` | Records 52–55: reported accreditation restrictions, incomplete financial accounting, audit requests, and new financing announcements, publications 16–19 October. | Potential disruption and potential improvement both remain unquantified; announcements are not measured effects. |
| `data/web_research/flexible_summary.json` | Record 121: 16 October development-manuscript summary reports forecast performance that differs by surveillance target and uncertainty in assumptions. | Supports evaluating this specific reported-count target; no outbreak-size estimate or model output imported. |
| `reasoning/2026-10-13_numbers-forecast-full.md` and `prior_forecasts/numbers/2026-10-13_full.csv` | Prior forecast and its completed 18 October horizon. | Update rates and assess errors as described below; no forecast values copied. |

The selected public source URLs and dates below were recorded in the repository summaries, accessed there on **20 October 2026**. They were used only for qualitative context. Full source pages were not fetched; no counts from these pages enter the model.

- INSP, report dated **18 October**, published **19 October 2026**, [national situation report](https://insp.cd/sitrep-n157-mve-bdbv-18-10-2026/); provenance URL in `DRC_numerical_data_daily_metadata.json`, with publication timing in the summary report histories.
- DW, **19 October 2026**, [qualified local improvement and continued geographic reach](https://amp.dw.com/en/ebola-kenya-cases-rise-to-8-spreads-to-8th-congo-province/a-79694614). Only the qualitative assessment was retained; foreign-country figures in the title and source are not inputs.
- Radio Okapi, **15 October 2026**, [Tchomia local update](https://www.radiookapi.net/journal-journal-francais/journal-soir-859).
- Forum des As, **15 October 2026**, [Tchomia community concerns](https://www.forumdesas.cd/ituri-les-autorites-sanitaires-appellent-la-population-de-tchomia-au-respect-strict-des-mesures-de).
- ACP, **16 October 2026**, [Kisangani youth appeal against attacks on response teams](https://acp.cd/science-sante-environnement/ebola-les-jeunes-de-kisangani-interdits-de-sattaquer-aux-agents-de-la-riposte/).
- Africanews, **19 October 2026**, [stigma and conflict](https://www.africanews.com/2026/10/19/dr-congo-ebola-outbreak-deepens-mental-health-crisis-amid-stigma-and-conflict/).
- AP via ABC News, **19 October 2026**, [response financing and accreditation restrictions](https://abcnews.com/amp/International/wireStory/millions-dollars-unaccounted-ebola-response-officials-137386655).
- Le Point, **19 October 2026**, [audit request and transparency concerns](https://lepoint.cd/fonds-ebola-apres-africa-cdc-lacaj-saisit-ligf-sur-les-50-millions-de-letat/). The summary describes concerns, not proven financial wrongdoing.
- Ouragan, **16 October 2026**, [additional financing announcement](https://www.ouragan.cd/2026/10/ebola-la-banque-mondiale-decaisse-encore-80-millions-usd). The summary distinguishes commitments from verified expenditure.
- Abbott and Funk, development manuscript dated **16 October 2026**, [BVDOutbreakSize](https://epiforecasts.io/BVDOutbreakSize/dev/paper/). Only the repository's high-level evaluation finding was used; the mutable development page was not opened, and peer review is not established.

Bounded live web research on 20 October was limited to two pre-cutoff forecasting-method sources: Bracher et al., **12 February 2021**, [Evaluating epidemic forecasts in an interval format](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008618), for central intervals, coverage and weighted interval score (WIS); and Hyndman and Athanasopoulos, **2018, second edition**, [Forecasting: Principles and Practice, trend methods](https://otexts.com/fpp2/holt.html), for damping extrapolated trends. These sources motivate general methods, not the numerical damping or uncertainty parameters chosen here. No live-web current-outbreak figure was searched for or used.

Mobility review used `data/processed/README_bdbv2026_mobility_data.md` (reviewed 1 September) plus actual processed tables under all five families in `data/raw/bdbv2026_mobility_data/data/`: `osrm/processed/osrm__travel_time__static.matrix.csv`, `cross-border-movements/processed/cross_border__poe_passengers__static.csv`, `IDP/processed/idp__individuals__weekly.matrix.csv`, `flowminder/processed/flowminder__outflow_202604__static.matrix.csv`, and `flowminder_short_trips/processed/flowminder_short_trips__ituri_subscriber_days_followup_20260608__static.csv`. The local inventory has a static 519-zone road matrix; a seven-row border vector with no documented averaging window; 44-origin historical IDP data ending 22 December 2025; a sparse 467-zone April relocation matrix; and a 428-destination June subscriber-presence vector. The README identifies missing/redacted observations, repeated cohort-origin profiles, and an unresolved March matrix orientation issue. These are not current October national mobility measurements. No mobility coefficient can be estimated defensibly from them for these national reported-count targets; the additional coefficient is zero. No foreign-country count or spillover target is modeled.

Recent dynamics, reporting artifacts, and prior performance

The exact weekly differences below are derived from the required national series. Weeks are defined by the listed cumulative endpoints; the beginning endpoint is excluded.

| Interval endpoints | Cases arithmetic | Deaths arithmetic |
|---|---|---|
| 11–18 October | 9,552 − 9,066 = 486 | 4,602 − 4,381 = 221 |
| 4–11 October | 9,066 − 8,603 = 463 | 4,381 − 4,148 = 233 |
| 27 September–4 October | 8,603 − 8,116 = 487 | 4,148 − 3,924 = 224 |
| 20–27 September | 8,116 − 7,733 = 383 | 3,924 − 3,732 = 192 |

Cases rose 486/463 − 1 = 5.0% week over week; the latest fortnight rose (486+463)/(487+383) − 1 = 9.1%. Deaths fell 221/233 − 1 = −5.2% in the latest week, while their fortnight rose (221+233)/(224+192) − 1 = 9.1%. This favors a modest positive case trend and approximately level deaths after shrinkage, without imposing a peak or reversal.

The anchor reported death/case ratio is 4,602/9,552 = 48.2%, while the newest increment ratio is 221/486 = 45.5%. These are reported-count ratios, not estimates of eventual fatality risk. Deaths are fitted separately because their report timing can differ from case timing. The data do not identify a reliable reporting-delay distribution; none is invented and no fixed case/death conversion is imposed.

The reference CSV has missing confirmed-count observations on 7–8 October. The 6–9 October totals bridge that gap: 8,914−8,728 = 186 cases and 4,315−4,205 = 110 deaths over three days. These are not treated as one day's incidence or as two days of zero reports. The much larger 22 July one-day increases, 2,905−2,536 = 369 cases and 1,269−1,033 = 236 deaths, illustrate potential reporting artifacts; the series alone does not establish their cause. The current fit uses four recent complete weekly differences and does not infer an abrupt trend from the latest individual daily fluctuations. No separate right-truncation or ascertainment correction is justified for this reported-count target. Recent scale-up, backlog release or disruption remain possible sources of forecast error.

The newest qualitative downtrend statements and local improvement claims do not align with a uniform national decline in the reference series: confirmed case increments increased in the last week and fortnight. This is a difference in aggregation and interpretation, not grounds to replace the series. No alternative current-outbreak numerical value from a web source is adopted.

The mounted 13 October forecast used an 8-day first interval from 10 to 18 October. Its now-observed increases are **9,552−8,978 = 574 cases** and **4,602−4,336 = 266 deaths**. The prior medians were 503 and 253: underpredictions of 71 and 13, respectively. Both outcomes fall in the prior 50% and 90% intervals; cases are at the upper boundary of the central 40% interval, and deaths lie in the central 20% interval. The cumulative errors are identical to the new-count errors, so they are not independent validation cases. WIS was 46.484 cases and 17.879 deaths. Later prior horizons have not matured and were not scored.

This comparison supports updating the case level upward, but one matured horizon does not justify a separate multiplicative bias correction or narrower tails. The newly fitted daily levels are 68.607 cases versus the prior 63.536, and 32.000 deaths versus 31.393. The first interval is now seven rather than eight days, so its median increase need not exceed the previous first-interval median even with a higher daily level. The prior's conservative uncertainty floors are retained, while all centers and simulated paths are recomputed from the current series.

Method and reproducibility

Run `python reasoning/code/forecast_2026-10-20_numbers_full.py` from the repository root. It uses only the Python standard library, generates the CSV and diagnostics, and picks the next free `_vN` suffix if an artifact already exists. The narrative renderer is `reasoning/code/write_2026-10-20_numbers_reasoning.py`; it reads this run's diagnostics and refuses to overwrite an existing narrative. Independent file checks are in `reasoning/code/validate_2026-10-20_numbers_full.py`. Full fitted inputs, every retrospective residual and score, every output quantile, parameters, source hashes and validation results are saved in `reasoning/2026-10-20_numbers-diagnostics.json`.

For each metric, let W0,...,W3 be newest-to-oldest weekly increments. The level and growth formulas are:

```text
L       = (0.75*W0 + 0.25*W1)/7
g_short = log(W0/W1)
g_long  = 0.5*log((W0+W1)/(W2+W3))
g       = 0.50*(0.50*g_short + 0.50*g_long)
H(d)    = sum(u=1,...,d) [(g/7)*0.80**((u-1)/7)]
r(d)    = L*exp(H(d) + additional_intervention_log_effect
                        + additional_mobility_log_effect)
B[k]    = sum r(d) over interval k
```

The rate L is used at the anchor as a smoothed recent reporting level, without an additional midpoint correction. Damping reduces extrapolated growth magnitude; it never reverses its sign.

| Metric | L/day | g_short | g_long | g/week | B1 | B2 | B3 | B4 |
|---|---|---|---|---|---|---|---|---|
| cases | 68.607143 | 0.048482 | 0.043458 | 0.022985 | 486.222167 | 495.279455 | 502.647114 | 508.620399 |
| deaths | 32.000000 | -0.052876 | 0.043706 | -0.002292 | 223.724484 | 223.312877 | 222.984140 | 222.721500 |

Thus L_cases=(0.75×486+0.25×463)/7 and L_deaths=(0.75×221+0.25×233)/7. B[k] is the unrounded marginal center before simulation; empirical medians can differ slightly through Monte Carlo sampling and integer rounding.

Each judgment is a named generator parameter. The following choices define the entire predictive distribution; none is a biological or clinical implementation parameter.

| Parameter | Value | Reason |
|---|---|---|
| history_weeks / week_days / horizons | 4 / 7 / 4 | Recent multiweek smoothing and required horizon structure. |
| latest_level_weight | 0.75 | Responsive to the newest complete week while smoothing reporting noise. |
| short_growth_weight | 0.50 | Equal one-week and fortnight trend contributions. |
| growth_shrinkage | 0.50 | Short noisy history does not support full exponential extrapolation. |
| weekly_growth_damping | 0.80 | Progressively flattens the fitted trend without imposing a reversal. |
| log_sd_base | cases 0.25; deaths 0.27 | Retained prior reporting-risk floors; death reporting gets a slightly wider floor. |
| log_sd_per_extra_week | 0.08 | Increasing uncertainty about future reporting and trajectory. |
| residual_rmse_inflation | 1.15 | Allowance for small retrospective samples. |
| persistent_variance_fraction | 0.65 | National reporting/access conditions tend to persist across weeks. |
| cross_metric_shock_correlation | 0.60 | Cases and deaths share national conditions but are distinct reports. |
| additional_intervention_log_effect | 0.0 | Effects already in recent counts are retained; an additional target-specific effect is not identified. |
| additional_mobility_log_effect | 0.0 | No sufficiently current national mobility measure. |
| backtest_first_origin | 2026-08-09 | Recent regime for calibration, with four preceding weekly endpoints available. |
| paths / backtest_paths | 200,000 / 20,000 per origin | Monte Carlo precision for integer quantiles and retrospective diagnostics. |
| seed / backtest_seed_offset | 20261020 / 1000 | Reproducible simulation; retrospective seed adds origin index. |
| rounding / quantile_method | floor(x+0.5) / empirical inverse CDF | Nonnegative integer path increments and coherent marginal quantiles. |
| enforce_deaths_within_cases | True | Cumulative reported deaths cannot exceed cumulative reported cases on a simulated path. |

Calibration and dependence

Rolling origins are weekly Sundays from 9 August through 11 October, fitted using only each origin's preceding four complete weekly changes. Outcomes are exact endpoint differences in today's frozen series; missing endpoints would be skipped. This is a final-vintage retrospective check, not a reconstruction of the historical information releases. For metric m and horizon k, log error is log(observed_new/B[k]); s[m,k] is the maximum of 1.15×log-RMSE, the lead-dependent floor, and the preceding horizon's s. The floor is base + 0.08×(days_from_anchor−7)/7, so it reflects the first bridging length as well as later lead. In this run the first bridge is exactly seven days.

| Metric | Horizon | Outcomes | Log-RMSE | Floor | Final log-SD |
|---|---|---|---|---|---|
| cases | 1 | 10 | 0.1419 | 0.25 | 0.25 |
| cases | 2 | 9 | 0.1939 | 0.33 | 0.33 |
| cases | 3 | 8 | 0.2148 | 0.41 | 0.41 |
| cases | 4 | 7 | 0.1653 | 0.49 | 0.49 |
| deaths | 1 | 10 | 0.1485 | 0.27 | 0.27 |
| deaths | 2 | 9 | 0.2020 | 0.35 | 0.35 |
| deaths | 3 | 8 | 0.2122 | 0.43 | 0.43 |
| deaths | 4 | 7 | 0.2122 | 0.51 | 0.51 |

The floors dominate every horizon. New-count central-50% retrospective coverage is 70%, 77.8%, 75%, 100% for cases and 80%, 66.7%, 75%, 100% for deaths; central-90% coverage is 100% in every metric/type/horizon cell. Coverage for all nine intervals and both new/cumulative targets, plus WIS, is recorded in the diagnostics. These overlapping samples of 7–10 outcomes suggest conservative outer intervals, not proof of exact calibration. The widths are deliberately not tightened to match a small final-vintage sample, particularly given current response-access uncertainty. The intervals are calibration-informed nominal central intervals; their future empirical coverage remains uncertain.

For every simulated path i, independent standard-normal variables U_i, V_mi, A_ik and D_mik produce:

```text
Z_mi    = sqrt(0.60)*U_i  + sqrt(0.40)*V_mi
E_mik   = sqrt(0.60)*A_ik + sqrt(0.40)*D_mik
shock   = s[m,k]*(sqrt(0.65)*Z_mi + sqrt(0.35)*E_mik)
new     = floor(B[m,k]*exp(shock) + 0.5)
cum     = anchor[m] + sum(j<=k) new[m,j]
```

Shared U and A create cross-metric dependence. Within a metric the cross-horizon log-shock correlation is 0.65; within an interval the case/death log-shock correlation is 0.60; across both metrics and different intervals it is 0.39. These are explicit reporting-dependence judgments, not fitted transmission parameters. Each path is non-decreasing in cumulative counts. Death increments would be reduced if necessary to keep cumulative deaths within cumulative cases; this constraint activated **zero times** in the 200,000 forecast paths, so it did not change the forecast.

For each metric/type/horizon, the CSV takes empirical inverse-CDF quantiles at p=0.05,0.10,...,0.95 from the simulated path values, using sorted[ceil(n*p)−1]. The 45th/55th percentiles are lo10/hi10, the 25th/75th are lo50/hi50, and the 5th/95th are lo90/hi90. Cumulative quantiles are computed from cumulative paths, never by summing marginal quantiles. At +1 the anchor shift guarantees exact equality at every quantile; later marginal medians and limits need not add.

The seven-day new-count interval length stays constant, while uncertainty expands with lead. Persistent shocks make cumulative uncertainty expand as weekly totals accumulate. Absolute central-90% new-case width grows from 412 at +1 to 913 at +4, and new-death width from 205 to 420. The distribution represents uncertain reported counts, including reporting volatility, rather than an estimate of unreported disease.

Generated medians and central 90% intervals; all intermediate interval endpoints are in the labelled CSV and diagnostics:

| Metric | Type | Sunday | Median | lo90 | hi90 |
|---|---|---|---|---|---|
| cases | new | 2026-10-25 | 486 | 323 | 735 |
| cases | new | 2026-11-01 | 495 | 288 | 852 |
| cases | new | 2026-11-08 | 504 | 256 | 989 |
| cases | new | 2026-11-15 | 509 | 227 | 1140 |
| cases | cumulative | 2026-10-25 | 10038 | 9875 | 10287 |
| cases | cumulative | 2026-11-01 | 10541 | 10194 | 11083 |
| cases | cumulative | 2026-11-08 | 11057 | 10489 | 11996 |
| cases | cumulative | 2026-11-15 | 11580 | 10762 | 13031 |
| deaths | new | 2026-10-25 | 224 | 144 | 349 |
| deaths | new | 2026-11-01 | 223 | 126 | 397 |
| deaths | new | 2026-11-08 | 223 | 110 | 454 |
| deaths | new | 2026-11-15 | 223 | 96 | 516 |
| deaths | cumulative | 2026-10-25 | 4826 | 4746 | 4951 |
| deaths | cumulative | 2026-11-01 | 5052 | 4886 | 5320 |
| deaths | cumulative | 2026-11-08 | 5281 | 5014 | 5736 |
| deaths | cumulative | 2026-11-15 | 5512 | 5130 | 6202 |

Validation and limits

The generator checks the exact 27-column header, 16 unique metric/type/horizon rows, nonnegative ordered integer quantiles, the four Sunday dates and anchor leads, cumulative quantiles at least the anchor and non-decreasing across horizons, and exact +1 anchor/new/cumulative equality for all 19 quantiles. Pathwise cumulative identities and the death-within-case constraint also pass. The independent validator checks the written CSV against these requirements, source and script hashes, and diagnostic quantiles.

Every forecast number follows from the national reference CSV, named parameters, deterministic random seed, simulation and quantile extraction in the cited code. The data support a transparent short-horizon forecast of reported counts, but are too thin to identify national causal intervention coefficients, a current mobility effect, reporting-delay correction, or precise tail calibration. This forecast conditions on the published anchor and nonnegative future increments; it does not model retrospective downward revisions of cumulative reports. Those limitations remain relevant even though all structural checks pass.
