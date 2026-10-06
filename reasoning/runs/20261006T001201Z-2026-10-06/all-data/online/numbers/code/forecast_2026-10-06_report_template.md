# DRC reported confirmed counts: 6 October 2026

The forecast is `{{CSV}}`. Its 16 rows cover cases/deaths × new/cumulative × four Sundays, with a median and central 10%, 20%, …, 90% predictive intervals. The information cutoff is **2026-10-06T14:39:38Z**, and the forecast date is **2026-10-06**, from `run-context.json`. The frozen bundle's `available_at` matches that cutoff. This is a forecast of reported confirmed counts only; it does not estimate infections, under-ascertainment, spillover, or a date of curve-shape change.

The national-series anchor is **2026-10-02: 8,442 confirmed cases and 4,080 confirmed deaths**. Both metrics are present on that date; there is no later reported observation in the frozen series. The four Sundays are **11, 18, 25 October and 1 November 2026**. Days from the anchor are **9, 16, 23, 30**. New counts at +1 cover 3–11 October inclusive, a nine-day bridge including the unobserved days before issuance; subsequent rows cover 12–18 October, 19–25 October, and 26 October–1 November, seven days each. Missing days after the anchor are not assumed to be zeros.

The generator and its path/CSV checks are `reasoning/code/forecast_2026-10-06_numbers_full.py`; this prose template is `reasoning/code/forecast_2026-10-06_report_template.md`. The machine-readable parameter values, fitted quantities, every retrospective residual and coverage level, source hash, and validation status are in `{{DIAGNOSTICS}}`. Run `python reasoning/code/forecast_2026-10-06_numbers_full.py` from the repository root using Python {{PYTHON}} (standard library only). A rerun preserves all existing artifacts and uses the next free common `_vN` suffix for CSV, reasoning, and diagnostics. The RNG seed and empirical quantile indexing are fixed. The surveillance input SHA-256 is `{{HASH}}`.

## Evidence and source discipline

Directories were listed to identify the latest materials. The undated main summary files contain updates later than their dated 26/28 September run logs, so recency was assessed using their embedded report/publication dates. Population-level summary fields were selected; operational biological or clinical material was not used. No current-outbreak number was imported from a live web source. All numerical fitting uses **only** `data/processed/DRC_numerical_data_daily.csv`, columns `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`, filtered to DRC and dates at or before the cutoff. No suspected, probable, recovered, or foreign-country counts enter either target.

| Repository evidence | Latest relevant dates and interpretation | Modeling consequence |
|---|---|---|
| `data/processed/DRC_numerical_data_daily.csv` and its metadata JSON | National confirmed series through 2 October. The metadata contains an old top-level check timestamp, while its per-series latest-date fields and the actual CSV extend into October. The frozen contract and dated source histories establish the available snapshot; the obsolete top-level timestamp is not used as the cutoff. | Sole source of anchors, recent changes, and calibration outcomes. |
| `data/context-summaries/context_summary.json` | INSP/Africa CDC reports through 3 October: access and resource constraints remain; funds unavailable for vaccination in Bas-Uele; some Ituri confirmed deaths await health-zone allocation. Relevant entries include indices 273–275 (zero based). | Reporting and implementation uncertainty persists. Incomplete geographic allocation does not justify adding deaths to the national total. |
| `data/spread-summaries/spread_summary.json` | Reports through 3 October describe continuing DRC activity and a newly affected Alimbongo health zone in the 2 October report (index 79). | Geographic heterogeneity argues against mechanically extending national decline. No foreign-country counts or modeled importations enter this forecast. |
| `data/npi-summaries/npi_summary.json` | Reports through 3 October describe continuing community engagement and contact follow-up, with uneven reach. For example, North Kivu engagement and Sud Ubangi follow-up remain active. | Ongoing response can affect counts within this window; its realized effects are already partly reflected in recent reported rates. No unmeasured nationwide step reduction is added. |
| `data/pharma-summaries/pharma_summary.json` | Updates through 3 October describe partial staff vaccination, ongoing response activity, and capacity changes. Some entries concern routine services unrelated to these targets. | Deployment or activity alone does not quantify population-level protection, timing, or mortality benefit. No defensible new effect size is available for either target. A zero **additional** effect is a neutral modeling choice, not a claim that interventions cannot work. |
| `data/web_research/acceptance_summary.json` | Source records through 4 October, accessed by 6 October. Recent hostility accounts and social commentary have uncertain representativeness; repeated reposts are not independent evidence. | No numerical population acceptance rate is inferred. These observations support retaining uncertainty, not a fixed transmission multiplier. |
| `data/web_research/effectiveness_summary.json` | Publication records through 3 October: mixed official improvement claims, persistent security restrictions, outreach gaps, and response-capacity loss. Relevant entries 5, 42, 45, 47. | No causal intervention effect or well-supported turning point can be identified. |
| `data/web_research/other_findings_summary.json` | Public reports through early October describe the Kigonze facility fire, wage grievances, and funding accountability concerns; the original reports underlying 4 October reposts are dated 2 October. Entries 41–43. | Public pledges and continuing activity do not establish reliable delivery or restored capacity. No speculative national disruption fraction is imposed. |
| `data/web_research/flexible_summary.json` | Includes September mobility monitoring, financing commitments through 30 September, and a 1 October archive of an external nowcast. Entries 29, 98, 114. | The external nowcast targets unreported infections as well as reported disease, and its outputs are not copied into this confirmed-count forecast. Financing commitments are not assumed disbursed. |
| `data/processed/README_bdbv2026_mobility_data.md` and `data/raw/bdbv2026_mobility_data/` | Manifest snapshot checked 17 July; the README is an earlier review, not the runtime contract. All five dataset families were inspected, including processed matrix dimensions and representative values: roads, IDP relocation, Flowminder relocation, short-trip cohorts, and border movement. Their observations are static, historical, or partial, mostly ending well before this forecast. | They do not identify an October national reporting-rate change. No quantitative mobility multiplier, geographic allocation, or spillover component is fitted. |
| `reasoning/2026-09-29_numbers-forecast-full.md` and `prior_forecasts/numbers/2026-09-29_full.csv` | Previous issue, reviewed as a prior and checked against the updated series below. | Replace its preset declining increments with a data-derived multiscale rate projection. |

The dated public sources used through repository-held summaries are listed here for traceability. Their linked full texts were **not fetched** for current counts:

- INSP, data for 2 October, publication recorded 3 October 2026: [SitRep 141 PDF](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_141_02_10_2026.pdf), linked by the series metadata. The metadata's post/filename labels vary between 1 and 2 October; the forecast uses the CSV's observation date and values, supported by summary publication dates, without relabeling the anchor.
- Radio Okapi, 3 October 2026: [minister's improvement assessment](https://www.radiookapi.net/2026/10/03/actualite/sante/ebola-baisse-du-nombre-de-nouveaux-cas-assure-le-ministre-de-la-sante). The national series supports lower recent counts than early September, but its newest full week increased over the preceding week. The improvement claim is therefore not treated as an uninterrupted current decline.
- AP via Arab News, 2 October 2026: [response disruption and surveillance concerns](https://www.arabnews.com/world/an-ebola-treatment-center-was-burned-down-as-the-death-toll-in-congo-passes-4000-3004219). Only the repository's qualitative account is used, including the caution about interpreting falling reports. The web article's counts are not used.
- ACP, 2 October 2026: [Kigonze response-capacity loss](https://acp.cd/province/un-centre-de-transit-pour-patients-ebola-detruit-par-un-incendie-en-ituri/). Used only as a qualitative constraint, not as evidence of a quantified effect on counts.
- Beninipashe, 1 October 2026: [community dialogue and outreach gaps](https://beninipashe.cd/beni-autorites-et-communautes-appelees-a-renforcer-le-dialogue-contre-ebola/). No measured effectiveness estimate is supplied by the retained summary.
- Africa CDC, 24 September 2026: [financing commitments and disbursement tracking](https://africacdc.org/news-item/g20-mobilises-us2-9-billion-for-ebola-response-as-africa-cdc-calls-for-full-transparency-and-traceability-of-every-dollar/); US chair's statement, 30 September 2026, [archived statement](https://www.g20.utoronto.ca/2026/260930-ebola.html). Only the distinction between pledges and delivered resources matters here.
- IOM DTM, 25 September 2026: [Ituri population flow monitoring](https://dtm.iom.int/reports/drc-ituri-population-flow-monitoring-dashboard-context-ebola-virus-disease-evd-response-2). Local monitoring does not supply a national October count-rate coefficient.
- Epiforecasts, archive published 1 October 2026: [BVDOutbreakSize archive](https://zenodo.org/records/23073843). Its existence and different estimand are recorded from the repository summary; no external current-outbreak numerical output is read or adopted.

Bounded live web research was confined to a forecasting-method source: Bracher, Ray, Gneiting and Reich, **12 February 2021**, [Evaluating epidemic forecasts in an interval format](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008618), accessed 6 October 2026. It supports evaluating probabilistic epidemic forecasts with central intervals and the weighted interval score (WIS); it supplies no DRC observations or model parameters. All factual inputs used here were published by the shared issue time. Undated claims without a dated supporting history were not promoted into evidence.

## Anchor, rate arithmetic, and reporting limitations

These exact seven-day differences are from the required national series, aligned backwards from the anchor:

| Interval | Cases | Deaths |
|---|---:|---:|
| 5–11 September | 7,113 − 6,522 = 591 | 3,437 − 3,134 = 303 |
| 12–18 September | 7,614 − 7,113 = 501 | 3,676 − 3,437 = 239 |
| 19–25 September | 7,989 − 7,614 = 375 | 3,852 − 3,676 = 176 |
| 26 September–2 October | 8,442 − 7,989 = 453 | 4,080 − 3,852 = 228 |

Thus the most recent week rose by 20.8% for cases and 29.5% for deaths, while the latest fortnight remains below the preceding fortnight. The 28 recent daily increments range from 40 to 99 cases and 19 to 51 deaths. The series has no downward cumulative revisions in the supplied snapshot. These observations do not identify an exceptional recent one-day dump, but aggregate counts alone cannot distinguish delayed reports, ascertainment change, and changed underlying incidence. Weekly aggregation reduces daily reporting noise. No onset reconstruction or automatic upward nowcast is applied to the last observed count; uncertainty and the nine-day bridge account for the information gap, without estimating unreported infections. Future negative revisions are outside this required nonnegative-increment distribution.

The death model is fitted separately. The cumulative reported death/case ratio is 4,080/8,442 = 48.3%; the latest interval ratio is 228/453 = 50.3%. These are descriptive reporting ratios, **not** eventual case-fatality estimates: the numerator and denominator have different reporting and outcome delays. Death increments can reflect earlier cases, so no fixed same-week CFR or unsupported delay kernel is imposed. The separate death growth estimate, its slightly larger uncertainty floor, and positive dependence with case reporting allow shared conditions without equating the two series.

## Comparison with the mounted prior

The 29 September forecast anchored to 26 September (8,067 cases; 3,901 deaths). Its first target was 4 October, with median increases of 462 cases and 236 deaths and cumulative medians of 8,529 and 4,137. That Sunday has passed, but the newest frozen observation is **2 October**, two days earlier. No target-date outcome exists, so there is **no valid completed-horizon error, coverage score, or interpolation-based substitute** for that forecast. Later targets have not passed.

By 2 October, the actual six-day increases from its anchor were 8,442 − 8,067 = **375 cases** and 4,080 − 3,901 = **179 deaths**. A constant-rate eight-day extrapolation would be 375×8/6 = 500 and 179×8/6 = 238.7; this is only a partial-horizon diagnostic, not an observation or a score. It suggests that the prior's first bridge was plausible, while its subsequent preset falling weekly medians should be reconsidered given the latest full-week rebound. We therefore update the level, combine short and longer trend estimates, damp their extrapolation, and quantify uncertainty using rolling-origin residuals and explicit floors. We do not copy the prior's declining scenario increments or its escalation mixture.

The prior reasoning mentioned a missing death entry on 16 September. The current CSV now contains 3,605 deaths on that date; its earlier missingness claim is not carried into the present fit. Archived daily vintages are unavailable, so that change cannot be attributed to a specific revision mechanism.

## Reproducible distribution and every judgment parameter

Let `W0,W1,W2,W3` be the four weekly increments ordered newest first. For each metric the model computes

```
L = (0.75*W0 + 0.25*W1) / 7
g_short = log(W0/W1)
g_long  = 0.5*log((W0+W1)/(W2+W3))
g = 0.5 * (0.5*g_short + 0.5*g_long)
h(d) = sum_{u=1..d} (g/7)*0.8**((u-1)/7)
B[k] = sum_{d in interval k} L*exp(h(d))
```

The short estimate reacts to the latest rebound; the longer estimate smooths reporting changes. Equal growth weighting and 50% shrinkage toward zero avoid treating one week as an established new trend. The level gives the newest week 75% weight and the preceding week 25%; this is an explicit responsiveness choice rather than an estimated optimal weight. Damping by 0.8 per week gradually flattens the extrapolated growth without reversing its sign or imposing a turning point. The case level is (0.75×453+0.25×375)/7 = **61.9286/day**; the death level is (0.75×228+0.25×176)/7 = **30.7143/day**. The resulting weekly log-growth values are **0.0126474** and **0.0279840**, respectively. All interval centers are calculated from these equations, not entered as forecast values:

```json
{{FITTED}}
```

For metric `m`, simulation path `i`, and interval `k`, generate independent standard Normal national persistent `U_i`, metric persistent `V_mi`, national interval `A_ik`, and metric interval `D_mik`. Define

```
Z_mi  = sqrt(0.60)*U_i  + sqrt(0.40)*V_mi
E_mik = sqrt(0.60)*A_ik + sqrt(0.40)*D_mik
log_multiplier_mik = s_mk * (sqrt(0.65)*Z_mi + sqrt(0.35)*E_mik)
new_mik = floor(B_mk * exp(log_multiplier_mik) + 0.5)
cumulative_mik = anchor_m + sum_{j<=k} new_mij
```

This is a rounded lognormal predictive distribution for aggregate reported increments, with residual dispersion representing count and reporting uncertainty together; a second Poisson layer would double-count part of that observed residual variation. Each metric's cross-horizon log-shock correlation is 0.65; same-interval cross-metric correlation is 0.60 and different-interval cross-metric correlation is 0.65×0.60 = 0.39. Those correlations are judgment parameters reflecting persistent national conditions and common surveillance, not identified biological relationships. The shared persistent component prevents cumulative uncertainty from vanishing through independent weekly averaging. The remaining component permits interval-specific deviations, including reports arriving in uneven batches.

Deaths on each interval are capped, if necessary, at the cumulative cases available by its endpoint minus preceding cumulative deaths. This preserves the interpretation of confirmed deaths as a subset of confirmed cases without imposing a same-week deaths/cases bound. The cap affected **{{CAPS}}** simulated intervals; no additional cap is applied to the marginal quantiles.

Every judgment and numerical convention appears in the named code parameters below:

```json
{{PARAMETERS}}
```

Their remaining rationales are:

- `paths` and `seed`: 200,000 Monte Carlo paths and a fixed seed make the integer quantiles stable and reproducible. They do not represent 200,000 independent pieces of evidence.
- `week_days`, `history_weeks`: four seven-day differences give both recent and fortnightly trends, while reducing sensitivity to weekday reporting; the first interval length comes from actual anchor/target dates.
- `calibration_first_origin`, `calibration_origin_step_days`: weekly origins starting 7 August use more recent reporting than the initial outbreak phase and retain all matured exact-date outcomes. Four preceding weeks are required for fitting. Earlier large changes can still influence early fits; no residual is removed for being inconvenient.
- `minimum_count_for_log`: 0.5 prevents undefined logs if a historical interval is zero; it is inactive for the present positive fitting and validation counts.
- `minimum_log_sd`, `log_sd_floor_step`: log SDs start at 0.25 for cases and 0.27 for deaths, increasing by 0.08 per horizon. Persistent access, financing, acceptance and reporting uncertainty justify dispersion beyond the short recent residual sample. Death reporting and delayed outcomes motivate its slightly larger floor. These are conservative elicited allowances, not measured intervention effects or proven coverage guarantees.
- `calibration_rmse_inflation`: empirical log RMSE is multiplied by 1.15 for limited-sample uncertainty; the larger of that value, the horizon floor, and the preceding horizon's SD is used. RMSE retains bias as an error source rather than assuming a zero-mean fitted residual. Qualitative floors dominate the final fit in this run; calibration therefore informs/checks the uncertainty and could enlarge it, but does not alone determine these widths.
- `additional_intervention_log_effect`, `additional_mobility_log_effect`: both zero because a national near-term coefficient is not identified. Active response effects are allowed through observed rates and through higher/lower predictive paths; existing efforts are not assumed ineffective or absent.
- `increment_rounding`, `quantile_method`: increments use `floor(x+0.5)`; marginal 5th, 10th, …, 95th percentiles use the empirical inverse CDF, index `ceil(n*p)-1`. This gives nonnegative integers and an exact anchor shift at +1. No marginal quantiles are added to obtain later cumulative rows.

## Calibration exercise and its limits

For each historical origin, the same fitted equations use only observations up to that origin and predict intervals of 9, 7, 7, 7 days. Exact start/end cumulative values define realized new counts; missing endpoints are excluded rather than filled. Forecast errors are `e=log(observed/B)`. The final `s_mk` is `max(floor_mk,1.15*sqrt(mean(e**2)),s_m,k-1)`. The available origins give:

{{CALIBRATION_TABLE}}

An expanding retrospective evaluation recalculates each origin's uncertainty using only residuals whose target had already matured by that origin; it uses the prespecified floor when none are available. It therefore does not use that origin's future outcome to fit its uncertainty. However, all observations come from today's frozen series, so this is **not** a fully archived-vintage backtest. Weekly origins also produce overlapping outcomes across horizons and are not independent trials. Diagnostic scores below use the unrounded lognormal margins (a negligible integer-rounding difference) for new counts:

{{COVERAGE_TABLE}}

All nine coverage levels and the interval-level WIS values are saved in the diagnostics JSON. WIS combines the median absolute error and each central interval score, with weight `(1-coverage)/2` for that interval, divided by `9+0.5`. Lower WIS is better; these scores are diagnostic and do not establish superiority to another model. No hyperparameter grid was optimized against these outcomes. The positive/negative errors and incomplete prior outcomes do not support reliable fine tuning of all 19 quantiles. The recent exercise shows conservative outer coverage and variable inner coverage, and only four outcomes at +4. These are **calibration-informed nominal predictive intervals**, not empirically certified 10%–90% coverage. Their future reliability remains uncertain, especially under reporting changes. Marginal cumulative calibration and the dependence parameters cannot be established from this small sample.

Uncertainty grows in relative terms at every horizon through the specified SDs. The first row includes nine days, so its absolute new-count width reflects a longer exposure than a seven-day forecast. Subsequent new-count intervals need not be narrower despite being shorter, because trajectory uncertainty grows. Cumulative uncertainty accumulates across positively correlated interval paths. The upper tail is asymmetric on the count scale, accommodating higher reporting as well as higher underlying disease activity without assigning either explanation a separate unobserved count.

## Generated values and checks

{{OUTPUT_TABLE}}

Each displayed median and bound is selected from the exact simulated arrays used to write the CSV. All other CSV endpoints are traced by the same generator and empirical percentile rule. Cumulative medians at later horizons need not equal anchor plus the sum of marginal new medians.

The generator checks every simulated path's cumulative identity, nonnegative increments, and deaths not exceeding cases. It checks the exact requested 27-column header, exactly 16 unique metric/type/horizon rows, Sunday dates strictly after issuance, 9/16/23/30 days from the anchor, seven-day subsequent intervals, integer ordered quantiles, cumulative bounds at least the anchor and nondecreasing across horizons, and the exact +1 cumulative = anchor + new identity at every quantile. All checks passed. Data are adequate for a transparent short-horizon reported-count forecast, but too thin to identify a national intervention effect, precise reporting-delay distribution, causal CFR, or well-validated extreme tails; none is asserted.
