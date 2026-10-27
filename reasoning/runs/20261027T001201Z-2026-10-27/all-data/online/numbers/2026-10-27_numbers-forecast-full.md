DRC reported confirmed count forecast — 2026-10-27

CSV: `forecasts/numbers/2026-10-27_full.csv`. Information cutoff: **2026-10-27T00:39:54Z**. Anchor: **2026-10-24: 9,964 confirmed cases and 4,841 confirmed deaths**. Both metrics are reported at the anchor. Only the two specified national confirmed-count columns in `data/processed/DRC_numerical_data_daily.csv` enter the numerical model.

This forecasts population-level reported counts only, with no estimate of under-ascertainment, spillover, or curve-shape change. The issue date comes from `run-context.json`, matching the pipeline contract. The frozen bundle is available at the shared issue time. All selected publications precede that time.

The first new interval is 25 October–1 November inclusive (8 days). Subsequent intervals are 2–8, 9–15, and 16–22 November (7 days each). Leads from the anchor are 8, 15, 22 and 29 days. Missing days before issuance are forecast as part of the first bridge, never treated as zeros.

Evidence and source selection

The requested directories were inventoried. Accumulated summary contents are newer than the September run-output filenames: the latest dated report history in each of `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json` and `data/pharma-summaries/pharma_summary.json` is **25 October 2026**, covering the 24 October situation report. Latest dated web-summary publications are 25 October for effectiveness, 26 October for acceptance and other findings, and 23 October for flexible research. Null publication dates were not treated as dates; date-only 27 October publications were not used. Future scheduled activities described by an earlier publication are plans, not completed interventions.

`data/processed/DRC_numerical_data_daily_metadata.json` identifies the 24 October INSP report as the combined series' fallback source; the summary histories date its publication to 25 October. Its provenance is [INSP SitRep 163, data 24 October; publication 25 October 2026](https://insp.cd/sitrep-n163-mve-bdbv-24-10-2026/). The metadata's upstream GitHub series stops at 21 October and its top-level `checked_at` field is stale. The required combined CSV determines the anchor. The series itself has no row-level publication timestamps; this run relies on the frozen-bundle availability contract and the corroborating report history, not a reconstructed release archive.

Review was restricted to population-level surveillance, access, response status and statistical forecasting. Full mixed technical/clinical pages were not fetched. No biological or clinical implementation details enter the code, evidence file or forecast. All current-outbreak case/death figures used numerically come from the required repository CSV. Repository source URLs below are provenance citations for frozen summaries, not separately downloaded count inputs.

| Input and zero-based records | Safe finding retained | Forecast implication |
|---|---|---|
| Context 17, 150, 156, 190, 206, 373 | Reconciliation warnings and uneven provincial activity reporting through 24 October; some alert reporting resumed while other data remained unavailable. | Missing activity reports are not zero confirmed cases. Retain broad reporting uncertainty. |
| Context 338, 390, 391, 402, 404–406 | Threats to teams, access/resource constraints, interrupted services and uneven cooperation, publications 23–25 October. | Continued interruption risk; no measured national count effect. |
| Spread province/country status fields | Geographic status remains heterogeneous, with several DRC provinces active and others ended or silent. | A local improvement does not establish a national decline. No foreign-country target or count enters this forecast. |
| NPI 76, 132, 147, 191, 238, 243 | Community engagement and prevention support continue, with some interruptions, through reports published 25 October. | Benefits can already affect recent rates; no separately quantified national change. |
| Pharma 0, 66, 67, 111, 129, 142, 146, 147 | Expanded access to free care and supplies, uneven vaccination availability, delayed activities and a newly launched research initiative, reports published 21–25 October. | Improvement within the window is plausible, but neither effect size nor timing for the confirmed-count targets is identified. General vaccination activity is not evidence of efficacy against this outbreak. No extra numerical reduction is imposed. |
| Web effectiveness 51–52 | Nia-Nia response interruption and Katwa continuing services under resource constraints, 24–25 October publications. | Retain uncertainty about stable reporting and access. |
| Web acceptance 82–87 | Local refusal/hostility and interrupted attendance coexist with survivor endorsements and youth outreach, 21–26 October. | No quantified population-wide change in acceptance. |
| Web other findings 56–58, 60–62 | Coordination meeting planned, attacks reported, pay-related stoppages threatened, and unreconciled media cutoffs, 21–26 October. | Plans and allegations do not establish implementation or magnitude. Media totals do not replace the reference series. |
| Web flexible 121 | Public model evaluation differs by surveillance target and depends on weakly informed reporting assumptions (16 October manuscript). | Do not transfer an onset-curve or total-infection forecast into a reported-confirmed-count target. No external model estimate is an input. |

The quantitative series shows a modest recent increase in weekly confirmed cases and a larger increase in reported deaths. Broader qualitative accounts of local improvement, or estimates about other surveillance targets, therefore do not justify imposing a national decline. `other_findings_summary.json` record 62 notes that news reports repeat totals from different cutoffs without a common reporting date; that is an unresolved comparability problem, not an established contradiction for the same date. No alternative press tally was substituted. The summaries also document inconsistent activity figures; these are not used to estimate a missing-case multiplier.

Selected public-source provenance (publication dates; frozen summary access date **27 October 2026**, except the development manuscript accessed **20 October**):

- Radio Okapi, **24 October 2026**, [Nia-Nia response interruption](https://www.radiookapi.net/2026/10/24/actualite/sante/les-prestataires-de-la-riposte-contre-ebola-en-greve-nia-nia-pour), and Actualite.cd, **25 October 2026**, [Nia-Nia strike report](https://actualite.cd/index.php/2026/10/25/ebola-en-ituri-impayes-depuis-aout-les-agents-de-la-riposte-decretent-une-greve). They disagree on whether the start was 22 or 23 October; neither measures a national effect.
- Actualite.cd, **25 October 2026**, [Bafwasende access and community concerns](https://actualite.cd/2026/10/25/ebola-dans-la-tshopo-un-infirmier-pris-pour-cible-et-tue-sur-fond-de-rumeur-bafwasende), and AP, **26 October 2026**, [reported attack on responders](https://apnews.com/article/b739277681b530aef772cf66be7e41f0). The accounts differ on the circumstances of the incident; this forecast retains only the access-risk finding.
- Actualite.cd, **25 October 2026**, [Katwa service continuity and resource constraints](https://actualite.cd/2026/10/25/ebola-butembo-neuf-personnes-gueries-en-une-semaine-au-cte-de-katwa). Only the qualitative finding is used.
- Radio Moto, **26 October 2026**, [youth participation in outreach](https://www.radiomoto.net/2026/10/26/riposte-contre-ebola-a-butembo-leera-sensibilise-sa-jeunesse/). Participation does not establish changed behavior.
- Actualite.cd, **24 October 2026**, [Rwampara and Kasenyi pay disputes](https://actualite.cd/index.php/2026/10/24/ebola-en-ituri-les-prestataires-de-rwampara-et-kasenyi-menacent-de-suspendre-leurs). Threatened stoppages were not verified as having occurred by this report.
- El País, **26 October 2026**, [coordination and reporting context](https://elpais.com/sociedad/2026-10-26/un-caso-sospechoso-de-ebola-llega-a-suiza-desde-nigeria.html), and AP, **26 October 2026**, [reporting context](https://apnews.com/article/6390efb6d55bb43a40695425ef2317fb). Used only through repository other-findings records 56 and 62 for planned coordination and mismatched reporting cutoffs; no national or foreign case/death count is imported.
- Abbott and Funk, manuscript dated **16 October 2026**, [BVDOutbreakSize development paper](https://epiforecasts.io/BVDOutbreakSize/dev/paper/), via repository flexible-summary record 121. Peer review is not established; only the high-level target-specific evaluation finding is used. The mutable live page was not opened.

Bounded live web research on **27 October 2026** concerned only pre-cutoff forecasting methods. Bracher et al., **12 February 2021**, [Evaluating epidemic forecasts in an interval format](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008618), supports central predictive intervals, empirical coverage and weighted interval score. Hyndman and Athanasopoulos, **2018, second edition**, [Forecasting: Principles and Practice, exponential smoothing and damped trend](https://otexts.com/fpp2/exponential-smoothing.html), motivates tempering trend extrapolation. Neither source supplies the numerical growth damping, dependence or uncertainty floors chosen here. No live-web current-outbreak case/death figure was searched for or used.

Mobility review

`data/processed/README_bdbv2026_mobility_data.md` was reviewed alongside actual tables under `data/raw/bdbv2026_mobility_data/data/`: `osrm/processed/osrm__travel_time__static.matrix.csv` (519 origins); `cross-border-movements/processed/cross_border__poe_passengers__static.csv` (7 rows, unknown averaging window); `IDP/processed/idp__individuals__weekly.matrix.csv` (12,584 rows, dates 15 February 2016–22 December 2025); `flowminder/processed/flowminder__outflow_202604__static.matrix.csv` (467 origins, April 2026); and `flowminder_short_trips/processed/flowminder_short_trips__ituri_subscriber_days_followup_20260608__static.csv` (428 destinations, June 2026). This is the latest available material in these families, not October national mobility measurement.

The README (reviewed 1 September 2026) identifies sparse/redacted observations, partial geographic coverage, repeated cohort-origin profiles, and an unresolved direction issue in the older March matrices. Static road impedance, passenger averages, displacement and subscriber presence are different quantities. These cannot identify a current national reported-count mobility coefficient. The additional mobility log effect is therefore zero; no population-flow conversion or spillover output is attempted.


Recent reported-count dynamics

| Interval endpoints (start excluded) | Cases | Deaths |
|---|---:|---:|
| 2026-10-17 to 2026-10-24 | 9964 − 9455 = 509 | 4841 − 4561 = 280 |
| 2026-10-10 to 2026-10-17 | 9455 − 8978 = 477 | 4561 − 4336 = 225 |
| 2026-10-03 to 2026-10-10 | 8978 − 8544 = 434 | 4336 − 4114 = 222 |
| 2026-09-26 to 2026-10-03 | 8544 − 8067 = 477 | 4114 − 3901 = 213 |

Cases: newest week versus preceding week = 509/477−1 = 6.71%; latest fortnight versus preceding fortnight = (509+477)/(434+477)−1 = 8.23%. Smoothed daily level = (0.75×509+0.25×477)/7 = 71.571429.
Deaths: newest week versus preceding week = 280/225−1 = 24.44%; latest fortnight versus preceding fortnight = (280+225)/(222+213)−1 = 16.09%. Smoothed daily level = (0.75×280+0.25×225)/7 = 38.035714.

The cumulative reported death/case ratio is 4841/9964 = 48.58%; the latest weekly increment ratio is 280/509 = 55.01%. Neither is an eventual fatality-risk estimate. Deaths have their own level and growth fit; no fixed case-to-death conversion or invented reporting lag is imposed. Both fitted trends are positive, especially deaths; damped extrapolation imposes no turning point.

The 7–8 October confirmed-count fields are missing. Weekly endpoint differencing covers the gap: 6–9 October totals increased by 8,914−8,728=186 cases and 4,315−4,205=110 deaths over three days. These are neither one-day increments nor zero reports on missing days. The much larger 22 July changes (2,905−2,536=369 cases; 1,269−1,033=236 deaths) are identified as harmonisation in context-summary record 17. Four-week smoothing and post-July calibration reduce sensitivity to that artifact. The target is future reported totals, so there is no onset-curve right-truncation correction; delayed reports, reconciliation, surveillance expansion and interruptions contribute to forecast uncertainty.

Prior forecast comparison

The mounted 20 October forecast has one calendar-matured horizon, 25 October, but its endpoint is absent from the reference series. It therefore receives no endpoint error, interval-coverage score or WIS. By 24 October, six of its seven days have been observed: cases increased 9,964−9,552=412 and deaths 4,841−4,602=239. Its seven-day medians were 486 and 224, with central 90% intervals 323–735 and 144–349. Under nonnegative increments, deaths already exceed that median by at least 15; cases would need 74 more reported cases to reach their median. These partial observations cannot be scored as seven-day outcomes.

Reconstructing the prior documented deterministic center over six days gives approximately 416 cases and 192 deaths; this is an interim trajectory check, not a published six-day forecast. The new fit responds to the death acceleration by increasing its daily level from 32.000 to 38.036 and its fitted weekly log growth from −0.002292 to 0.073324. Case level rises from 68.607 to 71.571. No additional bias multiplier is fitted to a partially observed horizon. The prior uncertainty floors and dependence judgments are retained; all numerical output is regenerated from the new fit. The first bridge is now eight days, so its totals are not directly comparable with a seven-day prior interval.

Method, assumptions and reproducibility

Run `python reasoning/code/forecast_2026-10-27_numbers_full.py` from the repository root. Python standard library only; no installation or web access is needed. It generates the CSV, this narrative and detailed diagnostics, selecting the next free common `_vN` suffix on reruns. The reviewed evidence prose is in `reasoning/code/numbers_2026-10-27_context.md`; it contains no forecast numbers. All output quantiles are computed from simulated paths. Diagnostics: `reasoning/2026-10-27_numbers-diagnostics.json`.

For newest-to-oldest complete weekly increments W0,…,W3, the deterministic centers are:

```text
L = (0.75*W0 + 0.25*W1)/7
g_short = log(W0/W1)
g_long = 0.5*log((W0+W1)/(W2+W3))
g = 0.50*(0.50*g_short + 0.50*g_long)
H(d) = sum[u=1..d] (g/7)*0.80**((u-1)/7)
r(d) = L*exp(H(d) + additional_intervention_log_effect
                    + additional_mobility_log_effect)
B[k] = sum of r(d) in interval k
```

L is the smoothed recent daily reporting level placed at the anchor, without an additional midpoint correction. The fitted method uses damping on log growth and is not an implementation of Holt’s state-space model.

| Metric | g_short | g_long | g/week | B1 | B2 | B3 | B4 |
|---|---:|---:|---:|---:|---:|---:|---:|
| cases | 0.064932 | 0.039557 | 0.026122 | 581.601437 | 520.225118 | 528.750315 | 535.671366 |
| deaths | 0.218689 | 0.074606 | 0.073324 | 317.994613 | 295.953311 | 309.761811 | 321.273018 |

Every judgment parameter is named in the generator:

| Parameter | Value | Basis |
|---|---|---|
| history_weeks | 4 | Four recent complete weekly changes smooth reporting volatility. |
| week_days | 7 | Calendar week; required later interval length. |
| horizons | 4 | Four Sundays required by the task. |
| latest_level_weight | 0.75 | Retain prior responsive smoothing: 75% newest week, 25% preceding week. |
| short_growth_weight | 0.5 | Equal weighting of one-week and fortnight growth evidence. |
| growth_shrinkage | 0.5 | Halve noisy fitted growth to avoid extrapolating reporting artifacts fully. |
| weekly_growth_damping | 0.8 | Retain prior damping; flatten growth progressively without reversing its sign. |
| log_sd_base | {'cases': 0.25, 'deaths': 0.27} | Retain conservative prior reporting-risk floors, slightly wider for deaths; sparse validation cannot justify narrowing them. |
| log_sd_per_extra_week | 0.08 | Uncertainty grows with elapsed lead, including the longer first bridge. |
| residual_rmse_inflation | 1.15 | Small-sample buffer on historical log errors. |
| minimum_calibration_outcomes | 4 | Require four observed residuals before replacing judgment floors with residual estimates. |
| persistent_variance_fraction | 0.65 | Shared access/reporting conditions persist across intervals; not identifiable from this short series. |
| cross_metric_shock_correlation | 0.6 | Shared national conditions with distinct case/death reporting; not a fitted causal relationship. |
| additional_intervention_log_effect | 0.0 | Benefits and disruptions may already affect the recent series; no identified incremental national effect size. |
| additional_mobility_log_effect | 0.0 | Available mobility data are stale, partial, and not a current national time series. |
| backtest_first_origin | 2026-08-08 | Recent regime, after the July harmonisation, with four historical weekly increments; Saturdays match the current anchor. |
| paths | 200000 | Simulation precision for integer quantiles. |
| backtest_paths | 20000 | Adequate precision for small-sample retrospective interval evaluation. |
| seed | 20261027 | Reproducible date-derived seed; not fitted. |
| backtest_seed_offset | 1000 | Separate reproducible random streams at historical origins. |
| rounding | floor(x+0.5) | Nonnegative integer increments on every path. |
| quantile_method | empirical inverse CDF | Order statistic preserves exact anchor shifts at the first horizon. |
| enforce_deaths_within_cases | True | Cumulative confirmed deaths cannot exceed cumulative confirmed cases on a path. |

Calibration and dependence

Historical anchors are Saturdays from 8 August through 17 October, using the preceding four complete weekly changes and the same 8/7/7/7-day interval structure as this forecast. Only observed endpoints through 24 October are scored. At each historical anchor the uncertainty estimate uses only earlier-origin outcomes whose target date was already at or before that anchor; it cannot use later realized errors. All historical data come from today’s frozen series, however, so this is a final-vintage retrospective evaluation, not reconstruction of historical publication availability.

For metric m and interval k, log error is log(observed_new/B[k]). Scale is the maximum of (a) base + 0.08×max(0,(days_from_anchor−7)/7), (b) 1.15×log-RMSE if at least four earlier observed residuals exist, and (c) the preceding interval’s scale. Final scales use all eligible retrospective residuals available by the current anchor. The bridge is one day longer than a week, adding 0.08/7 to its log-SD floor. No retrospective downward revisions are simulated.

| Metric | Horizon | Outcomes | Log-RMSE | Floor | Final log-SD |
|---|---:|---:|---:|---:|---:|
| cases | +1 | 10 | 0.1484 | 0.2614 | 0.2614 |
| cases | +2 | 9 | 0.1992 | 0.3414 | 0.3414 |
| cases | +3 | 8 | 0.1997 | 0.4214 | 0.4214 |
| cases | +4 | 7 | 0.1895 | 0.5014 | 0.5014 |
| deaths | +1 | 10 | 0.1566 | 0.2814 | 0.2814 |
| deaths | +2 | 9 | 0.2113 | 0.3614 | 0.3614 |
| deaths | +3 | 8 | 0.2090 | 0.4414 | 0.4414 |
| deaths | +4 | 7 | 0.2361 | 0.5214 | 0.5214 |

Retrospective new-count coverage and WIS (all nine central intervals, both types, individual errors and quantiles are in the diagnostics):

| Metric | Horizon | N | 50% coverage | 90% coverage | Mean WIS |
|---|---:|---:|---:|---:|---:|
| cases | +1 | 10 | 80.0% | 100.0% | 57.408 |
| cases | +2 | 9 | 88.9% | 100.0% | 65.762 |
| cases | +3 | 8 | 75.0% | 100.0% | 72.983 |
| cases | +4 | 7 | 100.0% | 100.0% | 84.005 |
| deaths | +1 | 10 | 70.0% | 100.0% | 32.066 |
| deaths | +2 | 9 | 77.8% | 100.0% | 36.063 |
| deaths | +3 | 8 | 75.0% | 100.0% | 40.749 |
| deaths | +4 | 7 | 85.7% | 100.0% | 49.248 |

WIS is [0.5×absolute median error + Σ(alpha/2)×interval score]/9.5 for the nine central intervals, alpha=1−width. Interval score=(upper−lower)+(2/alpha)×max(lower−observed,0)+(2/alpha)×max(observed−upper,0). Overlapping, small, final-vintage samples cannot establish exact calibration. These are calibration-informed nominal central intervals; conservative judgment floors are retained because the newest access and reporting disruptions may not be represented in the historical sample.

Each path draws independent standard normal U, V_m, A_k and D_mk, then:

```text
Z_m = sqrt(0.60)*U + sqrt(0.40)*V_m
E_mk = sqrt(0.60)*A_k + sqrt(0.40)*D_mk
shock_mk = s_mk*(sqrt(0.65)*Z_m + sqrt(0.35)*E_mk)
new_mk = floor(B_mk*exp(shock_mk)+0.5)
cumulative_mk = anchor_m + sum[j<=k] new_mj
```

Within-metric log shocks have cross-horizon correlation 0.65; cases/deaths within an interval have correlation 0.60; different metrics in different intervals have correlation 0.39. These are explicit dependence judgments. Death increments are capped only if needed to keep cumulative deaths within cumulative cases. This constraint activated 0 times in 200000 paths.

CSV quantiles are empirical inverse CDFs: sorted_values[ceil(n×p)−1] for p=0.05,0.10,…,0.95. loX and hiX correspond to p=(50−X/2)/100 and p=(50+X/2)/100. Quantiles of cumulative paths are computed directly. They do not generally add across intervals; at +1 the fixed anchor guarantees exact matching quantile shifts. Later cumulative medians can differ from the anchor plus the sum of marginal new-count medians.

The first interval contains eight days while later intervals contain seven. Relative uncertainty increases with elapsed lead, and persistent shocks make cumulative uncertainty grow as totals accumulate. This represents uncertainty in reported counts; it does not inflate counts into estimated infections.

| Metric | Type | Sunday | Median | lo90 | hi90 |
|---|---|---|---:|---:|---:|
| cases | new | 2026-11-01 | 582 | 378 | 895 |
| cases | new | 2026-11-08 | 520 | 296 | 912 |
| cases | new | 2026-11-15 | 529 | 265 | 1057 |
| cases | new | 2026-11-22 | 535 | 235 | 1222 |
| cases | cumulative | 2026-11-01 | 10546 | 10342 | 10859 |
| cases | cumulative | 2026-11-08 | 11075 | 10675 | 11708 |
| cases | cumulative | 2026-11-15 | 11615 | 10982 | 12677 |
| cases | cumulative | 2026-11-22 | 12171 | 11264 | 13786 |
| deaths | new | 2026-11-01 | 318 | 200 | 506 |
| deaths | new | 2026-11-08 | 296 | 164 | 536 |
| deaths | new | 2026-11-15 | 310 | 150 | 640 |
| deaths | new | 2026-11-22 | 321 | 136 | 758 |
| deaths | cumulative | 2026-11-01 | 5159 | 5041 | 5347 |
| deaths | cumulative | 2026-11-08 | 5460 | 5226 | 5843 |
| deaths | cumulative | 2026-11-15 | 5778 | 5400 | 6429 |
| deaths | cumulative | 2026-11-22 | 6112 | 5565 | 7114 |

Validation and limitations

PASS: header, 16 unique rows, integer/order constraints, Sundays/leads, anchor floors, cumulative monotonicity and exact first-interval quantile shifts; path identities checked during simulation.

Independent verification: `python reasoning/code/validate_2026-10-27_numbers_full.py forecasts/numbers/2026-10-27_full.csv`. Every one of the 304 reported numeric quantiles is linked to its simulated marginal distribution through the generator and deterministic seed; diagnostics repeat all rows, fitted inputs, scales, retrospective errors and source hashes. No forecast quantiles are typed into code.

The available data are too thin to identify a causal national intervention coefficient, current mobility effect, reporting-delay distribution, sudden national backlog-release scenario probability, or precise tail calibration. No separate such coefficient is fitted. Continued improvements could lower reporting or mortality, while disruptions could either lower immediate reporting or increase later reported totals. The broad distribution permits both without inventing a supported direction. It conditions on the fixed confirmed-count anchor and nonnegative future increments.

Reference CSV SHA-256: `cc34b696476cbe0f28b71c11649535e7980486c58ecabe08a6596a3c93e4d8cd`. Generator SHA-256: `b47315827e1d93a51349359b3c0ed6f27898cac0913960424c6a97203deed66b`. Python 3.12.14; complete hashes and parameters are in the diagnostics.
