DRC reporting-delay / backfill nowcast — 3 November 2026

This is a prior-informed population-level scenario estimate for **eventually reported confirmed** cases with symptom onset, and deaths with date of death, during **26 October–1 November 2026**. Never-reported events are excluded from every denominator. Aggregate report-date counts cannot identify this cohort's reporting-delay distribution, so these intervals express uncertain assumptions, not an empirically calibrated posterior.

Forecast date: **2026-11-03**. Information cutoff: **2026-11-03T00:50:55Z**. Current week ending: **2026-11-01**. Anchor date: **2026-10-31**, at **10,467 cumulative confirmed cases / 5,103 cumulative confirmed deaths**, both last observed that date. Horizon 0 is status at the end of 1 November, not at issue time. Horizons +1 to +4 end **8, 15, 22 and 29 November 2026**. The case clock starts at symptom onset; the death clock starts at death, without adding onset-to-death time.

Files and reproducibility

- CSV: [forecasts/future_underreporting/2026-11-03_full.csv](../forecasts/future_underreporting/2026-11-03_full.csv).
- Generator: [reasoning/code/build_future_underreporting_2026-11-03.py](code/build_future_underreporting_2026-11-03.py).
- Documentation renderer: [reasoning/code/render_future_underreporting_2026-11-03.py](code/render_future_underreporting_2026-11-03.py).
- Audit: [reasoning/2026-11-03_future-underreporting-audit.json](../reasoning/2026-11-03_future-underreporting-audit.json); records unrounded quantiles, parameters, evidence calculations, sensitivities and SHA-256 hashes of inputs, generator and CSV.

From the repository root:

```sh
python3 reasoning/code/build_future_underreporting_2026-11-03.py
python3 reasoning/code/render_future_underreporting_2026-11-03.py reasoning/2026-11-03_future-underreporting-audit.json
python3 reasoning/code/build_future_underreporting_2026-11-03.py --validate-only forecasts/future_underreporting/2026-11-03_full.csv
```

On a rerun the generator selects the next common free `_vN` suffix for CSV, audit and reasoning. Pass the new audit filename to the renderer; neither script overwrites existing deliverables. The last command regenerates and compares all 342 numerical fraction cells without writing. Scripts require only the Python standard library. All forecast values arise from the joint simulation, rather than from a typed forecast table. The discovered mounted prior is pinned by path so new outputs cannot become accidental new inputs on reruns.

Sources and information cutoff

All local files and web summaries were accessed on **3 November 2026**. `run-context.json` fixes the date and issue time; `bundle-metadata.json` declares frozen-bundle availability at that issue time. Individual report publication times are unavailable, so inclusion relies on that frozen-bundle contract plus exclusion of observation dates after cutoff. The metadata's `checked_at` remains 17 July 2026 despite later rows; it is not used as a fresh publication timestamp.

1. `data/processed/DRC_numerical_data_daily.csv` is the **sole authority for outbreak counts** and derived increments. Only the two cumulative confirmed fields enter calculations. Rows end on 31 October. This is a report-date series, not an occurrence-date curve or a revision triangle.
2. `data/processed/DRC_numerical_data_daily_metadata.json` supplies provenance and conflicts only. Its GitHub summaries end on 29 October at 10,351 / 5,026, matching the reference on that date; the reference extends to 31 October through the fallback. This is a coverage difference. Repository-recorded provenance includes the [case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv), [death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), and [INSP report 170, dated 31 October 2026](https://insp.cd/sitrep-n170-mve-bdbv-31-10-2026/). These URLs were **not fetched**; their counts are read locally.
3. `data/processed/outdated_INSP_reports.csv` lists document replacements, most recently the 1 October report moved on 4 October at 14:35:43Z. It does not contain numerical before/after revisions or cohort linkage.
4. `reasoning/2026-10-27_future-underreporting-full.md` and `prior_forecasts/future_underreporting/2026-10-27_full.csv` are the newest mounted prior. Its original source vintage, generator and audit are absent. Its delay parameters are treated as unvalidated judgments, not measured evidence or forecast values to copy.

Bounded web research used the following pre-cutoff primary statistical publications, accessed **2026-11-03**:

- McGough et al., published **6 April 2020**, [Nowcasting by Bayesian Smoothing](https://pubmed.ncbi.nlm.nih.gov/32251464/) and its [reporting-triangle description](https://pmc.ncbi.nlm.nih.gov/articles/PMC7162546/), DOI 10.1371/journal.pcbi.1007735. The statistical summaries explain how onset weeks and reporting delays form a right-truncated triangle. They motivate explicit delay uncertainty; no numerical Ebola delay parameter is imported.
- Bastos et al., first published **10 July 2019**, [A modelling approach for correcting reporting delays in disease surveillance data](https://doi.org/10.1002/sim.8303). Its statistical abstract/introduction distinguishes delayed eventual reports from events never reported and describes time-varying delay. This motivates the estimand and uncertainty separation, without calibrating our parameters.

Only indexed population-surveillance/statistical summaries were used. No current-outbreak figures came from the web, no operational biological or clinical material was used, and no new security/access or surveillance scale-up claim was assumed. This simulation is not a fitted implementation of either cited method.

Reporting dynamics and arithmetic

Sunday-to-Sunday differences combine reports from multiple occurrence cohorts:

| Reporting week ending | Case additions | Death additions |
| --- | --- | --- |
| 2026-08-30 | 516 | 270 |
| 2026-09-06 | 586 | 276 |
| 2026-09-13 | 572 | 284 |
| 2026-09-20 | 475 | 222 |
| 2026-09-27 | 383 | 192 |
| 2026-10-04 | 487 | 224 |
| 2026-10-11 | 463 | 233 |
| 2026-10-18 | 486 | 221 |
| 2026-10-25 | 508 | 285 |

The latest complete report week, ending 25 October, adds `10,060 − 9,552 = 508` cases and `4,887 − 4,602 = 285` deaths. For the target week, only 26–31 October are covered: `10,467 − 10,060 = 407` cases and `5,103 − 4,887 = 216` deaths across six calendar days. The aligned preceding Monday–Saturday window adds `9,964 − 9,552 = 412` and `4,841 − 4,602 = 239`. Thus the new six-day flows change by `407/412 − 1 = −1.2%` and `216/239 − 1 = −9.6%`. These could reflect incidence, attribution or reporting timing; they do not identify a delay change.

| Metric | Observed interval | Calendar days | Additions | Daily average |
| --- | --- | --- | --- | --- |
| cases | 2026-10-25 → 2026-10-26 | 1 | 81 | 81.0 |
| cases | 2026-10-26 → 2026-10-27 | 1 | 52 | 52.0 |
| cases | 2026-10-27 → 2026-10-28 | 1 | 81 | 81.0 |
| cases | 2026-10-28 → 2026-10-29 | 1 | 77 | 77.0 |
| cases | 2026-10-29 → 2026-10-30 | 1 | 63 | 63.0 |
| cases | 2026-10-30 → 2026-10-31 | 1 | 53 | 53.0 |
| deaths | 2026-10-25 → 2026-10-26 | 1 | 41 | 41.0 |
| deaths | 2026-10-26 → 2026-10-27 | 1 | 32 | 32.0 |
| deaths | 2026-10-27 → 2026-10-28 | 1 | 32 | 32.0 |
| deaths | 2026-10-28 → 2026-10-29 | 1 | 34 | 34.0 |
| deaths | 2026-10-29 → 2026-10-31 | 2 | 77 | 38.5 |

Case additions peak at 81 on both 26 and 28 October: `81/407 = 19.9%` of the six-day flow. Death additions peak among one-day steps at 41 on 26 October: `41/216 = 19.0%`. The larger 29→31 October death step is `5,103 − 5,026 = 77`, or 35.6% of the six-day flow, but spans **two days** because the 30 October death field is blank. Its daily average is 38.5; treating it as a one-day backlog dump would be incorrect. There is no isolated dominant new report surge, but smooth totals do not prove absence of backlog.

The 1 November Sunday endpoint is absent for both metrics. That is a feed-coverage gap, not evidence that one-seventh of the cohort is unreported. No row covers 2 November either, which is already outside the occurrence week. The estimates target Sunday completeness despite this gap; they do not mechanically convert missing feed days into missing cohort fractions.

For historical batching context, 22 July adds `2,905 − 2,536 = 369` cases and `1,269 − 1,033 = 236` deaths. Compared with report-week totals ending 26 July (`3,262 − 2,423 = 839` and `1,437 − 967 = 470`), those steps represent 44.0% and 50.2%. They support allowing batching qualitatively but do not reveal how many were backlogged or how old those events were. The 6→9 October gap adds 186 / 110 across three days (62.0 / 36.7 per day), because both confirmed fields are blank on 7–8 October. All successive nonmissing cumulative values are nondecreasing; that is not evidence that prior vintages were never revised.

The permitted evidence provides no incomplete-epi-week flag, onset-date curve, death-date curve, occurrence/report pairs, backlog age distribution or revision triangle. It cannot measure occurrence-cohort truncation, onset-to-report gaps, fast one-to-two-week catch-up versus a three-to-four-plus-week drag, or differential retrospective death attribution. It also cannot separate the effects of surveillance scale-up, changing confirmation throughput or insecure/access-constrained areas. These mechanisms are uncertainty considerations, not asserted current observations.

The local metadata records these same-date disagreements. The reference series takes precedence throughout:

| Date | Metric | Reference series | GitHub metadata | Parser metadata |
| --- | --- | --- | --- | --- |
| 2026-08-08 | cases | 4294 | 4209 | 4294 |
| 2026-08-08 | deaths | 1960 | 1916 | 1960 |
| 2026-08-25 | deaths | 2744 | 2755 | 2744 |
| 2026-10-01 | cases | 8376 | 8376 | 4 |
| 2026-10-01 | deaths | 4042 | 4042 | 2 |
| 2026-10-04 | cases | 8603 | 8603 | 4 |
| 2026-10-04 | deaths | 4148 | 4148 | 2 |
| 2026-10-05 | cases | 8665 | 8665 | 4 |
| 2026-10-05 | deaths | 4178 | 4178 | 2 |
| 2026-10-06 | cases | 8728 | 8728 | 4 |
| 2026-10-06 | deaths | 4205 | 4205 | 2 |
| 2026-10-11 | cases | 9066 | 9066 | 9065 |

October parser entries of 4 cases / 2 deaths have an incompatible scale for cumulative totals and are not treated as corrections. The one-case discrepancy on 11 October could shift adjacent weekly differences by one without identifying reporting delay. The 27 October metadata conflict concerns a different surveillance stock and does not affect either confirmed series. Source/parser differences are not evidence of occurrence-cohort backfill.

Comparison with the mounted prior

The 27 October forecast covers **19–25 October** occurrences, with anchor 24 October at 9,964 / 4,841. Both anchor counts still agree with the reference. All eight completed weekly increments quoted in its August–October table also agree with current differences. This checks the documented summaries, not every historical row: the original full vintage is absent.

Newly visible 25 October additions are `10,060 − 9,964 = 96` cases and `4,887 − 4,841 = 46` deaths. Across 24→31 October, totals rise by `10,467 − 9,964 = 503` and `5,103 − 4,841 = 262`. Neither quantity is identifiable as backfill of the prior occurrence cohort. The prior's +1 reporting week is 26 October–1 November, now only six days visible, adding **407 / 216**; its predicted incremental +1 fractions were **0.118 / 0.147**. Eventual cohort denominators and allocation of new reports to that cohort remain unknown, so these predictions cannot be scored or called confirmed by the new totals.

Consequently no directional update to delay centers is supported. This run retains the prior's latent centers, hazard shape and dependence, and adds one zero-center **0.15 logit-SD** cohort-week innovation to the four already present. New data change the target week, coverage assessment, prior comparison and illustrative count scales. Forecast rows are newly simulated. Preserving the centers maintains continuity; it is not evidence of their calibration. The missing Sunday is handled as lack of information, not a measured delay penalty.

Joint delay distribution

Let U be the fraction unreported at the occurrence Sunday, and Hk the conditional fraction reported during week +k among events still missing at its start. Parameters are week-averaged probabilities; no daily occurrence profile is assumed. The mounted prior's numerical centers are:

| Metric | u* | Baseline logit SD | h1* | h2* | h3* | h4* |
| --- | --- | --- | --- | --- | --- | --- |
| cases | 0.285 | 0.553575 | 0.438596 | 0.34375 | 0.209524 | 0.120482 |
| deaths | 0.375 | 0.519173 | 0.413333 | 0.386364 | 0.348148 | 0.261364 |

For each metric use independent standard normals Z0,…,Z4,D0,…,D4. Set `a = sqrt(5 × 0.15²) = 0.3354101966`:

```text
logit(U)  = logit(u*) + headline_center_shift + s Z0 + a D0
logit(Hk) = logit(hk*) + hazard_center_shift
              + 0.50 [−0.50 Z0 + sqrt(1−0.50²) Zk] + a Dk
R0 = U
Lk = R(k−1) Hk
Rk = R(k−1) (1−Hk),  k = 1,2,3,4
```

The CSV contains `U` as `unreported_this_week(0)`, `Lk` as incremental `late_report_fraction(+k)`, and `Rk` as cumulative `still_unreported_fraction(+k)`. Every path has report-week mass `(1−U,L1,L2,L3,L4,R4)` summing to one. Thus `U = ΣLk + R4` and `Rk = U − Σ(j≤k)Lj` exactly up to machine precision. Extending each path's positive H4 to later weeks gives residual `R4(1−H4)^n → 0`. R4 therefore represents very late eventual reports, never permanent nonreporting; the beyond-four-week schedule itself is not forecast here.

Named judgments and computational parameters

| Parameter | Value and basis |
| --- | --- |
| `u`, `headline_logit_sd`, `hazards` | Parsed from the mounted prior's latent table above; elicited assumptions, not measured delays. Higher death U and lower first hazard allow extra retrospective attribution. Declining hazards retain a slow tail. |
| `headline_center_shift`, `hazard_center_shift` | Both 0: new aggregate flows provide no identified direction for a change. |
| `hazard_logit_sd` | 0.50, inherited uncertainty in conditional reporting hazards. |
| `shared_severity_loading` | 0.50, inherited positive association between high initial missingness and later slow reporting via Z0; this dependence is not observed. |
| `inherited_week_innovation_logit_sds` | [0.15,0.15,0.15,0.15], the mounted prior's accumulated cohort-week uncertainty. |
| `new_week_innovation_logit_sd` | 0.15: modest additional uncertainty for a new week without linked occurrence/report observations; central 90% innovation odds multipliers approximately 0.78–1.28. Not inferred from missing feed days. |
| `within_week_timing` | Implicit in week-averaged probabilities. Unknown within-week timing is a structural limitation. |
| `cross_metric_dependence` | Separate simulations; no joint case/death uncertainty or death-to-case ratio is inferred. |
| `uncertainty_target` | Population probability uncertainty. Unknown eventual N prevents a justified finite-cohort sampling layer; intervals are conditional scenario intervals. |
| `draws`, `seeds`, `antithetic` | 200,000 paths per metric; seeds 20261103 and 20261104; 100,000 independent normal vectors paired with their negatives. |
| `quantile_method`, `rounding_digits` | Linear interpolation at `(n−1)p`, p=0.05,0.10,…,0.95; 3 decimals for CSV. lo10/hi10 are 45th/55th, lo90/hi90 5th/95th percentiles. |
| `week_days`, `count_context_assumption` | 7; local stationarity converts the recent six-day report flow into an illustrative weekly cohort scale, without updating delay fractions. |
| `tail_extension` | Repeat the positive pathwise H4, ensuring zero permanent unreported mass. |
| `sensitivity_draws` | 40,000 antithetic paths per metric/scenario, using the same seeds. |
| `slow_headline_odds_multiplier`, `slow_hazard_odds_multiplier` | 2 and 0.5: slower-reporting structural stress. |
| `fast_headline_odds_multiplier`, `fast_hazard_odds_multiplier` | 0.5 and 2: faster-reporting structural stress. |
| `path_tolerance`, `median_tolerance`, `rounding_allowance` | 1e−12 exact path tolerance; 0.035 absolute fraction tolerance for primary marginal-median accounting, plus 0.003 rounding allowance; inherited acceptance convention, never used to modify estimates. Sensitivity paths also conserve mass; their marginal medians need not satisfy the primary tolerance. |

The prior's same-week case completeness could be optimistic for onset cohorts. Deaths start with more missing reports and slower first-week recovery, but the inherited later death hazards exceed the case hazards, so the case residual is slightly higher at +4. This crossover is a model judgment with no supporting current cohort data; it must not be read as evidence that death attribution is generally faster. Both faster and slower alternatives are explored below. Further weekly uncertainty accumulation without fresh delay observations is not a substitute for calibration.

Results and illustrative count context

All brackets below are central 90% intervals; CSV supplies central 10%,20%,…,90% intervals:

| Metric | Initially unreported | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
| --- | --- | --- | --- | --- | --- | --- |
| cases | 0.285 [0.121, 0.535] | 0.118 [0.051, 0.235] | 0.050 [0.017, 0.122] | 0.020 [0.006, 0.056] | 0.009 [0.002, 0.027] | 0.066 [0.015, 0.201] |
| deaths | 0.375 [0.179, 0.623] | 0.146 [0.068, 0.274] | 0.078 [0.029, 0.170] | 0.042 [0.013, 0.105] | 0.020 [0.005, 0.058] | 0.058 [0.012, 0.180] |

| Metric | Residual +1 | Residual +2 | Residual +3 | Residual +4 | Share of initially missing recovered by +2 | By +4 |
| --- | --- | --- | --- | --- | --- | --- |
| cases | 0.155 | 0.099 | 0.076 | 0.066 | 0.644 | 0.763 |
| deaths | 0.214 | 0.127 | 0.080 | 0.058 | 0.652 | 0.843 |

Recovered shares are medians of the joint-path quantity `1−Rk/U`, not ratios of marginal medians. Quantiles and medians generally do not add; conservation is a pathwise property.

For an eventual cohort of size N, implied counts are `N×U`, `N×Lk` and `N×Rk`, with interval endpoints scaled similarly. N is unknown. For **illustration only**, a locally stationary incidence and stable delay process would make weekly report flow comparable to weekly eventual occurrence flow: `N_cases = (407/6)×7 = 474.833`, `N_deaths = (216/6)×7 = 252.000`. These are report-flow equivalents, not measured cohort sizes, and all source counts come from the reference CSV. They are 6.5% and 11.6% below the latest complete report week (508 / 285), illustrating sensitivity to the stationarity assumption. Dividing mixed-cohort report-date counts by `1−U` would be unjustified and is not done.

Multiplying the illustrative scales by unrounded marginal fraction medians gives:

| Metric | Illustrative N | Initially missing | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cases | 474.833 | 135.3 | 56.0 | 23.9 | 9.3 | 4.2 | 31.3 |
| deaths | 252.000 | 94.5 | 36.8 | 19.6 | 10.5 | 5.0 | 14.5 |

These are conditional illustrations, not observed missing counts or a four-week count forecast; uncertainty in N is omitted. Alternatively using 508 / 285 as the illustrative N rescales the two rows by `508/474.833` and `285/252`, leaving every CSV fraction unchanged. The cumulative outbreak anchors are not used as cohort denominators.

Structural sensitivities, not weighted into the primary distribution:

| Sensitivity | Metric | Median initially missing | Median after +4 |
| --- | --- | --- | --- |
| no_new_week_shock | cases | 0.285 | 0.067 |
| no_new_week_shock | deaths | 0.375 | 0.058 |
| slower_reporting | cases | 0.444 | 0.194 |
| slower_reporting | deaths | 0.545 | 0.187 |
| faster_reporting | cases | 0.166 | 0.014 |
| faster_reporting | deaths | 0.231 | 0.011 |

`no_new_week_shock` keeps the four inherited innovations. Faster/slower stresses shift initial-missingness odds and all subsequent reporting-hazard odds by the specified factors while preserving baseline uncertainty and dependence. They show that the numerical estimates depend materially on an unverified delay family; central intervals are not coverage guarantees. Missing cohort linkage is the main uncertainty, followed by time-varying delays, retrospective death attribution, within-week occurrence timing and the feed gap.

Validation

The generator checks 18 unique rows, nine per metric, exact required header, country, dates, Sunday horizons, three-decimal fractions in [0,1], nested interval ordering and non-increasing residuals bounded by initial missingness at every quantile before and after rounding. Every primary and sensitivity path is checked for the requested conservation identities. The read-only validator regenerates and compares the full CSV.

| Metric | Maximum path identity error | Maximum unrounded median identity error |
| --- | --- | --- |
| cases | 2.22e-16 | 0.02227 |
| deaths | 2.22e-16 | 0.03218 |

The maximum marginal-median discrepancies are about 2.23 and 3.22 percentage points of the cohort. No path loses mass, and estimates are not adjusted to force marginal medians to add. The data do not permit scoring the previous cohort's actual backfill or estimating delay independently of the stated prior assumptions.
