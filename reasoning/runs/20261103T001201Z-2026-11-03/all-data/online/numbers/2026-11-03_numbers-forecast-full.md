DRC reported confirmed count forecast — 2026-11-03

CSV: `forecasts/numbers/2026-11-03_full.csv`. Anchor: **2026-10-31: 10,467 confirmed cases and 5,103 confirmed deaths**. Information cutoff: **2026-11-03T00:50:55Z**.

This forecast uses the frozen issue time **2026-11-03T00:50:55Z** and date **2026-11-03** from the pipeline runtime contract. All current-outbreak numerical inputs come exclusively from `data/processed/DRC_numerical_data_daily.csv`, using `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. The combined reference CSV takes precedence over its metadata and all qualitative accounts. The CSV has no publication timestamps: availability relies on the frozen-bundle contract, corroborated by report histories dating the 31 October report to 1 November. No information dated after the cutoff is used; date-only 3 November publications are excluded.

The requested directories were inventoried. The latest report-history dates in `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json` are **1 November**. The latest source-publication dates in web acceptance, effectiveness and other-findings summaries are **2 November**, and flexible research **31 October**. Thus the accumulated summaries, rather than the September run-output filenames, are the newest evidence. Only separable population-health findings were retained; operational biological and clinical content was excluded. Web-summary citations below refer to frozen repository summaries, not newly fetched outbreak counts.

| Repository source and zero-based records | Population-level evidence and implication |
|---|---|
| Context 17, 150, 206, 453 | Mixed reporting cutoffs, incomplete provincial activity reporting, connectivity problems and pay-related stoppage threats persist. Missing activity reports are not zero confirmed counts. Retain reporting uncertainty. |
| Spread province status fields | Ituri, North Kivu, Haut-Uele, Tshopo, Bas-Uele and Nord Ubangi are labelled active; South Kivu ended and Sud Ubangi silent. Local improvement cannot establish a national decrease. No other-country count enters the model. |
| NPI 265–268 | Community outreach continues in several locations through 31 October. Effects may already enter recent reported rates; a further national effect size is not identified. |
| Pharma 0, 67, 129, 142, 167 | Free-care access and resupply coexist with delayed programmes and uneven availability. Vaccination activity and research on effectiveness are reported through 31 October; activity alone does not demonstrate an effect against Bundibugyo disease. The evidence does not identify a national reduction in either target during November. No separate effect multiplier is applied. |
| Web effectiveness 54–60; acceptance 90, 91, 94, 95, 100 | Prevention engagement and local claims of improvement coexist with relaxed adherence, violent disruption, work stoppages and communication barriers. Local improvement claims lack comparative surveillance confirmation. |
| Web other findings 64, 65, 67 | An unconfirmed local death tally has inconsistent reporting windows; an attack and governance-review decisions are reported. Unconfirmed totals are excluded; decisions are not assumed implemented. |
| Web flexible 131 | The 31 October Epistorm forecast targets eventual confirmed counts by symptom-onset week, including later reports. Its reporting assumptions and target differ from reported notifications. No numerical forecast or onset correction is transferred. Undated dashboard/hub entries were inspected for target definitions but excluded as dated forecast evidence. |

Selected provenance URLs and publication dates (repository-summary access **3 November 2026**; only pre-cutoff publications used):

- INSP report for **31 October**, published **1 November 2026**: [SitRep 170](https://insp.cd/sitrep-n170-mve-bdbv-31-10-2026/). The URL comes from numerical metadata; publication is corroborated by summary report histories. The 30 October metadata extract reports **5,372** confirmed deaths, but the authoritative CSV leaves that cell missing and reports **5,103** on 31 October. That conflicting extract is not fitted or interpolated as an observed value. Older metadata `checked_at` and upstream-series end dates are stale and do not determine the anchor.
- Radio Okapi, **30 October 2026**, [prevention adherence in North Kivu](https://www.radiookapi.net/2026/10/30/actualite/sante/ebola-au-nord-kivu-les-mesures-de-prevention-encore-peu-respectees-beni), via effectiveness 54 and acceptance 90.
- Bunia Actualité, **30 October 2026**, [pay-related Tchomia stoppage](https://buniaactualite.cd/tchomia-4-mois-darrieres-les-prestataires-du-cte-suspendent-les-activites/), via effectiveness 57. Only the interruption status is used.
- Actualite.cd, **31 October 2026**, [Bafwasende response disruption](https://actualite.cd/2026/10/31/tshopo-le-cte-de-bafwasende-incendie-avant-son-inauguration), via effectiveness 56, acceptance 94 and other findings 65.
- Bunia Actualité, **1 November 2026**, [Nia-Nia local assessments and access context](https://buniaactualite.cd/ebola-inquietude-a-nia-nia-apres-les-violences-a-bafwasende/), via effectiveness 55–56 and acceptance 95. Claims of improvement were explicitly not established by updated comparative data.
- Actualite.cd, **2 November 2026**, [Kisangani response review](https://actualite.cd/2026/11/02/ebola-en-rdc-la-riposte-evaluee-de-nouvelles-decisions-prises-revue-intra-action), via effectiveness 59–60 and other findings 67. Promised support and governance changes have no measured national count effect.
- Epistorm, **31 October 2026**, [weekly forecast](https://epistorm.github.io/EBV2026/forecast.html), via flexible 131. Used solely to distinguish its onset-week target; peer review is not established. The mutable live page was not fetched.

Bounded live web research on **3 November 2026** used only statistical forecasting literature: Bracher et al., published **12 February 2021**, [Evaluating epidemic forecasts in an interval format](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008618). It supports empirical coverage and weighted interval score for central-interval forecasts. It supplies no numerical outbreak parameter, dependence estimate, or justification for the particular judgment floors below. No live-web current-outbreak count was searched for or used.

The mobility README `data/processed/README_bdbv2026_mobility_data.md` (review dated 1 September) and actual latest tables were read. Under `data/raw/bdbv2026_mobility_data/data/`, inspected files were `osrm/processed/osrm__travel_time__static.matrix.csv` (519 origins); `cross-border-movements/processed/cross_border__poe_passengers__static.csv` (7 rows, averaging window unknown); `IDP/processed/idp__individuals__weekly.matrix.csv` (12,584 rows, 15 February 2016–22 December 2025); `flowminder/processed/flowminder__outflow_202604__static.matrix.csv` (467 origins, April 2026); and `flowminder_short_trips/processed/flowminder_short_trips__ituri_subscriber_days_followup_20260608__static.csv` (428 destinations, June 2026). These are static roads, passenger averages, historical displacement, relocations and subscriber presence, not interchangeable measurements or current national mobility. Partial coverage, missing/redacted values and repeated cohort profiles prevent a defensible November national count coefficient. The additional mobility log effect is zero.

Reporting gaps on 7–8 October and the missing 30 October death cell are covered by differences between observed weekly endpoints, never filled with zero. The 22 July jump was associated with reconciliation in prior contextual evidence; calibration begins after that period. Recent reported counts can reflect surveillance expansion, delayed notification or backlog release as well as disease activity. There is no onset-based right-truncation correction or under-ascertainment multiplier. The model conditions on fixed anchors and nonnegative future increments, so it does not represent future downward revisions. A causal intervention effect, current mobility coefficient, death reporting-delay distribution, or sudden backlog-release probability cannot be reliably estimated from these inputs.


Forecast intervals (start excluded, end included):

| Horizon | Interval | Days | Days from anchor |
|---|---|---:|---:|
| +1 | 2026-10-31 to 2026-11-08 | 8 | 8 |
| +2 | 2026-11-08 to 2026-11-15 | 7 | 15 |
| +3 | 2026-11-15 to 2026-11-22 | 7 | 22 |
| +4 | 2026-11-22 to 2026-11-29 | 7 | 29 |

The bridge includes unreported days between anchor and issue date. Later intervals are seven days. Neither missing dates nor the unobserved 1 November endpoint are treated as zeros.

| Weekly endpoints, newest first | Cases | Deaths |
|---|---:|---:|
| 2026-10-24 to 2026-10-31 | 10467 − 9964 = 503 | 5103 − 4841 = 262 |
| 2026-10-17 to 2026-10-24 | 9964 − 9455 = 509 | 4841 − 4561 = 280 |
| 2026-10-10 to 2026-10-17 | 9455 − 8978 = 477 | 4561 − 4336 = 225 |
| 2026-10-03 to 2026-10-10 | 8978 − 8544 = 434 | 4336 − 4114 = 222 |

Cases: newest week versus previous = 503/509−1 = -1.18%; latest fortnight versus previous = (503+509)/(477+434)−1 = 11.09%. L=(0.75×503+0.25×509)/7=72.071429 per day. Weekly log growth after shrinkage = 0.010178.

Deaths: newest week versus previous = 262/280−1 = -6.43%; latest fortnight versus previous = (262+280)/(225+222)−1 = 21.25%. L=(0.75×262+0.25×280)/7=38.071429 per day. Weekly log growth after shrinkage = 0.007477.

Reported cumulative death/case ratio is 5103/10467=48.75%; newest weekly increment ratio is 262/503=52.09%. Neither ratio estimates eventual fatality risk. Deaths have their own fitted level and growth; no fixed case-to-death ratio or reporting lag is imposed. Weekly growth is tempered by the longer window; no turning point is imposed.

The mounted prior forecast and its reasoning were read as a prior, not copied. Only its first target (1 November) has calendar-matured; its reference endpoint is absent, so no endpoint error, coverage or WIS is assigned. Partial comparisons follow:

- cases: 7 of 8 days observed through 2026-10-31: increase 503; published full-interval median 582, 90% interval 378–895. Reconstructing the documented prior deterministic center over those observed days gives 508.1; this is a trajectory check, not a published partial-interval forecast. Daily level changes 71.571429 → 72.071429, and weekly log growth 0.026122 → 0.010178.
- deaths: 7 of 8 days observed through 2026-10-31: increase 262; published full-interval median 318, 90% interval 200–506. Reconstructing the documented prior deterministic center over those observed days gives 277.0; this is a trajectory check, not a published partial-interval forecast. Daily level changes 38.035714 → 38.071429, and weekly log growth 0.073324 → 0.007477.

The update responds to slower recent increments, especially deaths, by reducing extrapolated growth. Partial observations are near or below the reconstructed prior centers; they do not justify a separate bias correction. Judgment floors and dependence are retained, with an additional week of retrospective outcomes for calibration.

Run `python reasoning/code/forecast_2026-11-03_numbers_full.py` from the repository root (standard library only). The generator produces CSV, this reasoning, and diagnostics, choosing the next common free `_vN` suffix on reruns. Evidence prose is `reasoning/code/numbers_2026-11-03_context.md`; diagnostics are `reasoning/2026-11-03_numbers-diagnostics.json`.

For newest-to-oldest complete weekly increments W0…W3, the calculation is:

```text
L = (0.75 W0 + 0.25 W1)/7
g_short = log(W0/W1)
g_long = 0.5 log((W0+W1)/(W2+W3))
g = 0.5 (0.5 g_short + 0.5 g_long)
H(d) = sum[u=1..d] (g/7) * 0.8**((u-1)/7)
r(d) = L * exp(H(d) + additional_intervention_log_effect + additional_mobility_log_effect)
B[k] = sum r(d) over forecast interval k
```

L is placed at the anchor without an extra midpoint correction. This is a damped statistical extrapolation of reported counts, not a mechanistic transmission model.

| Metric | g_short | g_long | g | B1 | B2 | B3 | B4 |
|---|---:|---:|---:|---:|---:|---:|---:|
| cases | -0.011858 | 0.052570 | 0.010178 | 580.093614 | 511.954979 | 515.208302 | 517.825899 |
| deaths | -0.066445 | 0.096354 | 0.007477 | 305.936898 | 269.387262 | 270.643835 | 271.653328 |

Named judgment parameters (values are model choices, not inferred causal effects):

| Parameter | Value | Basis |
|---|---|---|
| history_weeks | 4 | Four weeks smooth reporting variation while retaining recent dynamics. |
| week_days | 7 | Calendar definition. |
| horizons | 4 | Required four Sundays. |
| latest_level_weight | 0.75 | Retain prior responsive 75/25 newest/previous-week smoothing. |
| short_growth_weight | 0.5 | Equal weight on weekly and fortnight growth evidence. |
| growth_shrinkage | 0.5 | Retain prior halving of noisy growth extrapolation. |
| weekly_growth_damping | 0.8 | Retain prior gradual damping without forcing a sign change. |
| log_sd_base | {'cases': 0.25, 'deaths': 0.27} | Prior conservative reporting-risk floors; slightly greater death uncertainty. Small retrospective samples and continuing disruptions do not justify narrowing. |
| log_sd_per_extra_week | 0.08 | Prior allowance for greater elapsed-lead uncertainty, including an extended bridge. |
| residual_rmse_inflation | 1.15 | Small-sample buffer above empirical log RMSE. |
| minimum_calibration_outcomes | 4 | At least four earlier completed residuals before empirical widening. |
| persistent_variance_fraction | 0.65 | Shared reporting/access conditions across intervals; judgment, not fitted. |
| cross_metric_shock_correlation | 0.6 | Shared national conditions with metric-specific noise; judgment, not a causal conversion. |
| additional_intervention_log_effect | 0.0 | No identified additional national effect beyond recent rates; benefits and disruptions both plausible. |
| additional_mobility_log_effect | 0.0 | Mobility inputs are stale and partial, with no identified current national effect. |
| backtest_first_origin | 2026-08-08 | Post-July reconciliation regime; Saturday origins match current anchor. |
| paths | 200000 | Monte Carlo precision for integer quantiles. |
| backtest_paths | 20000 | Adequate simulation size for small retrospective samples. |
| seed | 20261103 | Date-derived reproducibility, not fitted. |
| backtest_seed_offset | 1000 | Separate historical random streams. |
| rounding | floor(x+0.5) | Nonnegative integer path increments. |
| quantile_method | empirical inverse CDF | Order statistic preserves exact anchor shifts. |
| enforce_deaths_within_cases | True | Cumulative confirmed deaths cannot exceed cumulative confirmed cases. |

Retrospective origins are Saturdays starting 8 August, with the same 8/7/7/7-day structure. Only exactly observed endpoints are scored. At each origin, scale estimation uses only earlier-origin outcomes completed by that origin. All data nevertheless come from the current frozen vintage: this is not a historical release-vintage backtest.

Log residual = log(observed interval increment / B[k]). Scale is the maximum of the elapsed-lead floor, 1.15×log-RMSE when at least four earlier completed residuals exist, and the preceding horizon scale. Floor = metric base + 0.08×max(0,(days_from_anchor−7)/7). Final fit uses all eligible residuals through the anchor.

| Metric | Horizon | N | Log RMSE | Floor | Final log SD |
|---|---:|---:|---:|---:|---:|
| cases | +1 | 11 | 0.1453 | 0.2614 | 0.2614 |
| cases | +2 | 10 | 0.1955 | 0.3414 | 0.3414 |
| cases | +3 | 9 | 0.1894 | 0.4214 | 0.4214 |
| cases | +4 | 8 | 0.2292 | 0.5014 | 0.5014 |
| deaths | +1 | 11 | 0.1650 | 0.2814 | 0.2814 |
| deaths | +2 | 10 | 0.2145 | 0.3614 | 0.3614 |
| deaths | +3 | 9 | 0.2268 | 0.4414 | 0.4414 |
| deaths | +4 | 8 | 0.2771 | 0.5214 | 0.5214 |

Retrospective new-count coverage (all nine levels and cumulative results are in diagnostics):

| Metric | Horizon | N | 50% coverage | 90% coverage | Mean WIS |
|---|---:|---:|---:|---:|---:|
| cases | +1 | 11 | 81.8% | 100.0% | 56.278 |
| cases | +2 | 10 | 90.0% | 100.0% | 64.114 |
| cases | +3 | 9 | 77.8% | 100.0% | 70.771 |
| cases | +4 | 8 | 87.5% | 100.0% | 86.114 |
| deaths | +1 | 11 | 63.6% | 100.0% | 32.929 |
| deaths | +2 | 10 | 80.0% | 100.0% | 36.172 |
| deaths | +3 | 9 | 66.7% | 100.0% | 41.505 |
| deaths | +4 | 8 | 75.0% | 100.0% | 51.022 |

WIS = [0.5×absolute median error + Σ(alpha/2)×interval score]/9.5 over the nine central intervals. Interval score = upper−lower + (2/alpha)×max(lower−observed,0) + (2/alpha)×max(observed−upper,0), alpha=1−central width. Small overlapping final-vintage samples cannot establish exact calibration. These are calibration-informed nominal central intervals; empirical overcoverage is disclosed rather than presented as proof of exact coverage. Conservative floors allow for reporting/access disruptions absent from historical residuals.

Each simulated joint path draws independent standard normals U, V_m, A_k and D_mk:

```text
Z_m = sqrt(0.60)*U + sqrt(0.40)*V_m
E_mk = sqrt(0.60)*A_k + sqrt(0.40)*D_mk
shock_mk = s_mk*(sqrt(0.65)*Z_m + sqrt(0.35)*E_mk)
new_mk = floor(B_mk * exp(shock_mk) + 0.5)
cumulative_mk = anchor_m + sum[j<=k] new_mj
```

Within-metric cross-horizon log-shock correlation is 0.65; cross-metric same-interval correlation is 0.60; cross-metric different-interval correlation is 0.39. Death increments are capped only if necessary to keep cumulative deaths within cumulative cases; this activated 0 times in 200,000 paths. Rounding creates a discrete lognormal count distribution; additional Poisson variation is not separately layered on the empirical/judgment reporting uncertainty.

For each marginal, sort all paths and take order statistic ceil(n×p) for p=.05,.10,…,.95. loX/hiX use (50−X/2)/(50+X/2) percentiles. All 304 CSV quantiles are computed from paths. Cumulative quantiles are calculated directly and generally do not add; the fixed-anchor first-interval identity is exact. The eight-day bridge increases total and relative uncertainty; later relative uncertainty rises with elapsed lead. Persistent shared shocks increase cumulative uncertainty as intervals accumulate.

| Metric | Type | Sunday | Median | lo90 | hi90 |
|---|---|---|---:|---:|---:|
| cases | new | 2026-11-08 | 580 | 377 | 891 |
| cases | new | 2026-11-15 | 512 | 292 | 897 |
| cases | new | 2026-11-22 | 515 | 258 | 1031 |
| cases | new | 2026-11-29 | 517 | 227 | 1182 |
| cases | cumulative | 2026-11-08 | 11047 | 10844 | 11358 |
| cases | cumulative | 2026-11-15 | 11568 | 11173 | 12192 |
| cases | cumulative | 2026-11-22 | 12096 | 11473 | 13136 |
| cases | cumulative | 2026-11-29 | 12632 | 11745 | 14201 |
| deaths | new | 2026-11-08 | 306 | 193 | 486 |
| deaths | new | 2026-11-15 | 270 | 149 | 489 |
| deaths | new | 2026-11-22 | 270 | 131 | 560 |
| deaths | new | 2026-11-29 | 272 | 116 | 639 |
| deaths | cumulative | 2026-11-08 | 5409 | 5296 | 5589 |
| deaths | cumulative | 2026-11-15 | 5683 | 5465 | 6041 |
| deaths | cumulative | 2026-11-22 | 5961 | 5618 | 6555 |
| deaths | cumulative | 2026-11-29 | 6244 | 5759 | 7134 |

Validation passed: exact header, 16 unique rows, all integer and nonnegative quantiles in order, correct Sundays and interval lengths, cumulative anchor floors and horizon monotonicity, exact first-horizon anchor shifts, and pathwise cumulative identities. Independent validation: `python reasoning/code/validate_2026-11-03_numbers_full.py forecasts/numbers/2026-11-03_full.csv`.

This forecasts reported confirmed counts only. It does not forecast spillover, ascertainment fractions, or the probability/timing of a curve-shape change. Uncertainty is conditional on the fixed anchors; exact tail calibration remains weakly identified.

Input and code SHA-256 hashes:
- `data/processed/DRC_numerical_data_daily.csv`: `e71733d001111b98ab1ef998062a31b4fbb14a2b4726f3e7b1e795f40bf75f49`
- `/work/reasoning/code/forecast_2026-11-03_numbers_full.py`: `170d494d2a0d9d75a0ed954d0b2f3b41eb7da46ca300df2fd87800246be1a86f`
- `reasoning/code/numbers_2026-11-03_context.md`: `2f207d497e1eeb418724b8f496670ac27f69c85d8bfdbd3fc3d6545271a7ed93`
- `prior_forecasts/numbers/2026-10-27_full.csv`: `0b8386a121f067f5576b49162d66af5b6f25754ae31d6b65a0de1d727d6010b1`
- `reasoning/2026-10-27_numbers-forecast-full.md`: `d70ae746e0517a1fac4f3466ad00004f69942051d77c83dffa0905b3053ef960`
