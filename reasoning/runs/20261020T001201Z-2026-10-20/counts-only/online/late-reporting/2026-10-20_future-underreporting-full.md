DRC reporting-delay / backfill nowcast, issued 20 October 2026

This estimates fractions among **eventually reported confirmed** cases with symptom onset, and deaths with date of death, during **12–18 October 2026**. The estimates are a prior-informed scenario distribution: aggregate report-date totals do not identify the occurrence-to-report distribution. Never-reported events are excluded from the denominator and from the beyond-four-week tail.

The forecast date is **2026-10-20**, the shared information cutoff is **2026-10-20T00:35:36Z**, and the current week ends **2026-10-18**. The anchor is **2026-10-18**, with **9,552 cumulative confirmed cases** and **4,602 cumulative confirmed deaths**, both last observed on that date. Horizons +1, +2, +3 and +4 end **25 October, 1 November, 8 November and 15 November 2026**, respectively. All cohort fractions describe status at the specified week boundary, including horizon 0 at 18 October, rather than status on the issue date.

The deliverables and reproduction instructions are:

- CSV: [forecasts/future_underreporting/2026-10-20_full.csv](../forecasts/future_underreporting/2026-10-20_full.csv).
- Code: [build_future_underreporting_2026-10-20.py](code/build_future_underreporting_2026-10-20.py).
- Reasoning template: [future_underreporting_2026-10-20_template.md](code/future_underreporting_2026-10-20_template.md).
- Audit, including all unrounded quantiles, parameters, arithmetic, sensitivity results and input/output hashes: [reasoning/2026-10-20_future-underreporting-audit.json](../reasoning/2026-10-20_future-underreporting-audit.json).

```sh
python3 reasoning/code/build_future_underreporting_2026-10-20.py
python3 reasoning/code/build_future_underreporting_2026-10-20.py --validate-only forecasts/future_underreporting/2026-10-20_full.csv
```

The script uses Python's standard library. Generation chooses the next unused common `_vN` suffix for CSV, reasoning and audit. Validation deterministically regenerates and compares all 342 numerical fraction cells without writing. Every forecast fraction comes from the simulation, not from a hand-entered forecast table. The code reads the mounted prior's latent parameter table and computes a new joint distribution.

Evidence sources and timing

All repository inputs were accessed **20 October 2026**. `run-context.json` and `bundle-metadata.json` fix the issue date and availability of the frozen counts-only bundle. The code excludes observations dated after the cutoff date. Individual report publication timestamps are absent, so availability is established by the frozen-bundle contract rather than independently verified report timestamps; the metadata's stale `checked_at` of **17 July 2026** cannot establish later publication dates.

1. `data/processed/DRC_numerical_data_daily.csv` is the sole reference for current-outbreak case/death figures, differences and contextual count scales. Only its DRC confirmed cumulative columns are used. The newest row is 18 October; no other country's figures enter this forecast.
2. `data/processed/DRC_numerical_data_daily_metadata.json` supplies provenance and discrepancy context. Its GitHub subseries summary stops on **16 October at 9,415 cases / 4,536 deaths**; the combined reference extends through **18 October at 9,552 / 4,602** with the documented fallback. These dates differ, so this is not a same-date disagreement. Locally recorded source URLs are the [case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv), [death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), and [INSP report 157, dated 18 October 2026](https://insp.cd/sitrep-n157-mve-bdbv-18-10-2026/). These outbreak URLs were **not fetched**; their numbers come only from the repository.
3. `data/processed/outdated_INSP_reports.csv` lists document replacements, most recently the 1 October report replaced on **4 October at 14:35:43Z**. It provides neither old/new numerical cohorts nor an occurrence-by-report-date revision triangle. There is no new replacement entry after the prior issue.
4. The latest earlier reasoning is [2026-10-13_future-underreporting-full.md](2026-10-13_future-underreporting-full.md); its corresponding mounted forecast is `prior_forecasts/future_underreporting/2026-10-13_full.csv`. Prior code, audit and raw data vintages are not mounted. Prior assumptions are inherited as judgments, not treated as observations or validation.

Bounded web research used the following primary statistical sources, published before the issue cutoff and accessed **20 October 2026**:

- McGough et al., **6 April 2020**, [Nowcasting by Bayesian Smoothing](https://pubmed.ncbi.nlm.nih.gov/32251464/), DOI 10.1371/journal.pcbi.1007735. Its abstract supports explicitly modeling delay distributions and incomplete reporting. Only the population-surveillance methodological finding is used.
- Bastos et al., online **10 July 2019**, issue **30 September 2019**, [A modelling approach for correcting reporting delays in disease surveillance data](https://pubmed.ncbi.nlm.nih.gov/31292995/), DOI 10.1002/sim.8303. The abstract and reporting-triangle caption motivate delay uncertainty and distinguish occurred-but-unreported events from future occurrences.

Neither paper supplies numerical parameters for this outbreak, and this is not a fitted implementation of either published model. No current-outbreak web counts, operational biological/clinical material, or unverified current access/security assertions were used. Search results outside the statistical scope were ignored; only the two cited sources enter the method.

Reporting dynamics and arithmetic

Consecutive Sunday cumulative differences give these **report-date additions**, which mix occurrence cohorts:

| Week ending | Case reports | Death reports |
| --- | --- | --- |
| 2026-08-30 | 516 | 270 |
| 2026-09-06 | 586 | 276 |
| 2026-09-13 | 572 | 284 |
| 2026-09-20 | 475 | 222 |
| 2026-09-27 | 383 | 192 |
| 2026-10-04 | 487 | 224 |
| 2026-10-11 | 463 | 233 |
| 2026-10-18 | 486 | 221 |

The latest reporting week adds `9,552 − 9,066 = 486` cases and `4,602 − 4,381 = 221` deaths. The preceding week adds `9,066 − 8,603 = 463` cases and `4,381 − 4,148 = 233` deaths. The latest changes are therefore `486/463 − 1 = +5.0%` and `221/233 − 1 = −5.2%`. These modest changes cannot distinguish changing occurrence, eventual ascertainment, or delay.

All seven daily confirmed totals in the latest week are present:

| Report date | Case additions | Death additions |
| --- | --- | --- |
| 2026-10-12 | 78 | 29 |
| 2026-10-13 | 68 | 31 |
| 2026-10-14 | 65 | 37 |
| 2026-10-15 | 71 | 32 |
| 2026-10-16 | 67 | 26 |
| 2026-10-17 | 40 | 25 |
| 2026-10-18 | 97 | 41 |

The largest daily increment is on 18 October: `9,552 − 9,455 = 97` cases and `4,602 − 4,561 = 41` deaths, or **20.0% / 18.6%** of weekly additions. The mean daily flow is **69.4 / 31.6**. This provides no clear evidence of a dominant new dump, but neither smooth reporting nor a Sunday endpoint establishes cohort completeness.

The older 22 July step is compatible with batching: `2,905 − 2,536 = 369` cases and `1,269 − 1,033 = 236` deaths. Against the reporting week ending 26 July, `3,262 − 2,423 = 839` and `1,437 − 967 = 470`, that day is **44.0% / 50.2%** of weekly additions. The size of any true backlog component and its age distribution are unknown; this supports allowing a persistent tail only qualitatively.

Both confirmed fields are blank on **7–8 October**. The next step spans three calendar days, 6→9 October: `8,914 − 8,728 = 186` cases and `4,315 − 4,205 = 110` deaths, equivalent to **62.0 / 36.7 per day**. It is not evidence for a one-day dump. The last two weeks' reporting endpoints are now present; unlike the prior run, the anchor does not precede the cohort Sunday. That resolves feed coverage, not occurrence-cohort right truncation. No negative steps occur between nonmissing cumulative confirmed observations.

No incomplete-epi-week flag, occurrence curve, paired onset/report or death/report dates, backlog age distribution, or cohort revision triangle is supplied. Right-truncation magnitude, onset-to-report gaps, fast one-to-two-week catch-up versus a persistent three-to-four-plus-week drag, and attribution delays are therefore **not empirically identifiable** here. The potential confounding effects of surveillance/confirmation scale-up and insecure or inaccessible areas also cannot be assessed. Other surveillance-stock fields are not valid delay denominators and do not enter the model.

Locally recorded source discrepancies are shown below. The reference series always wins; conflicts are not interpreted as occurrence-cohort revisions.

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

In particular, the newly available 11 October discrepancy is **9,065** alternative cases versus **9,066** in the reference. Using the alternative would shift adjacent report-week additions by one in opposite directions, but would reveal no delay-age information. The October parser values 4 cases / 2 deaths have an incompatible field/scale and cannot be treated as corrected cumulative totals.

Comparison with the mounted prior

The 13 October forecast targeted **5–11 October** occurrences, anchored on 10 October at **8,978 cases / 4,336 deaths**. Those anchor values still agree with the reference. Its incomplete reporting week has since gained the missing Sunday: `9,066 − 8,978 = 88` case reports and `4,381 − 4,336 = 45` death reports. The completed reporting week contains **463 / 233**, compared with the prior's illustrative six-day-flow equivalents **437.5 / 219.333**, about **5.8% / 6.2%** higher. These prior scales were not cohort-count forecasts.

The prior's full +1 reporting week now contributes **486 / 221**. Total additions since its anchor are `9,552 − 8,978 = 574` and `4,602 − 4,336 = 266`, comprising missing-Sunday **88 / 45** plus next-week **486 / 221**. The prior predicted +1 late fractions of **0.119 / 0.147** and residual fractions of **0.157 / 0.215**. The observed report additions mix cohorts, and the prior cohort's eventual denominator is absent, so those predictions cannot be scored or shown to have filled in at the predicted rate. Without the earlier data vintage, unchanged quoted anchors are not proof that all older rows are unrevised.

No directional shift in delay is identifiable. Accordingly, the centers and dependence of the prior distribution are retained; its forecast rows are not copied. The new model preserves the two existing independent **0.15 logit-SD** weekly innovations and adds one more **0.15** innovation for this new cohort week. This slightly widens uncertainty without claiming that reporting has worsened. Updated evidence changes the frame, count context, assessment of feed continuity, source discrepancies and prior comparison. It does not justify narrowing the delay distribution.

Joint reporting-week distribution

Let U be the unreported fraction at the cohort's Sunday, and Hk the conditional fraction reported in week +k among those still unreported at the previous Sunday. Death delays begin at date of death; no onset-to-death interval is included. The latent centers and baseline uncertainty read from the prior are:

| Metric | u* | Headline logit SD | h1* | h2* | h3* | h4* |
| --- | --- | --- | --- | --- | --- | --- |
| cases | 0.285000 | 0.553575 | 0.438596 | 0.343750 | 0.209524 | 0.120482 |
| deaths | 0.375000 | 0.519173 | 0.413333 | 0.386364 | 0.348148 | 0.261364 |

For independent standard normals Z0…Z4 and D0…D4, set `a = sqrt(0.15² + 0.15² + 0.15²) = 0.259808`. For each metric:

```text
logit(U)  = logit(u*) + headline_center_shift + s Z0 + a D0
logit(Hk) = logit(h*k) + hazard_center_shift
            + 0.50 [−0.50 Z0 + sqrt(1−0.50²) Zk] + a Dk
R0 = U
Lk = R(k−1) Hk
Rk = R(k−1) (1−Hk), k = 1,2,3,4
```

The requested mapping is `unreported_this_week = U`, `late_report_fraction(+k) = Lk`, and `still_unreported_fraction(+k) = Rk`. Reporting-week masses `(1−U, L1, L2, L3, L4, R4)` sum to one on every path. Thus `U = L1+L2+L3+L4+R4`, and `Rk = U−Σ(j≤k)Lj`. Repeating that path's positive H4 beyond +4 makes residual mass converge to zero; R4 denotes very late **eventual reports**, never permanent nonreporting. The extension establishes eventual completion only; its detailed tail schedule is not a forecast.

Named judgments and computational choices are recorded in `PARAMS` in the script and in the audit:

| Parameter | Value and justification |
| --- | --- |
| `u`, `headline_logit_sd`, `hazards` | Prior table above. Unvalidated population-level judgments: more initial death missingness allows later attribution; larger early catch-up and lower later hazards allow rapid recovery plus a persistent tail. No numerical delays can be estimated from these totals. |
| `headline_center_shift`, `hazard_center_shift` | Both 0; no evidence identifies a directional update. |
| `hazard_logit_sd` | 0.50; retained prior uncertainty in conditional reporting. |
| `shared_severity_loading` | 0.50; shared negative Z0 loading assumes larger initial missingness tends to accompany slower catch-up. This is not a measured correlation. |
| `inherited_week_innovation_logit_sds` | [0.15, 0.15], the two already present in the mounted prior. |
| `new_week_innovation_logit_sd` | 0.15; modest additional week-to-week uncertainty, about 0.78–1.28 central 90% odds multipliers. Independent innovations enter U and each Hk. This is not a fitted response to missing feed days. |
| `within_week_timing` | Implicit in week-averaged U and Hk; no unsupported weekday occurrence profile is imposed. |
| `cross_metric_dependence` | Separate case/death simulations; no cross-metric joint count inference. |
| `uncertainty_target` | Uncertain population fractions. No finite-cohort sampling noise is added because eventual cohort sizes are unidentified. |
| `draws`, `seeds` | 200,000 paths per metric; 100,000 independent normal vectors plus their negatives. Seeds 20261020 cases, 20261021 deaths. |
| `quantile_method`, `rounding_digits` | Linear interpolation at sorted index `(n−1)p`, p=0.05,0.10,…,0.95. loX/hiX are `(50∓X/2)/100`. Round to three decimals only for CSV cells. |
| `WEEK_DAYS`, `count_context_assumption` | Seven days. Locally stationary occurrence and stable delay make a completed weekly report flow an illustrative eventual weekly cohort scale. It does not update fractions. |
| `sensitivity_draws` | 40,000 antithetic paths per metric/scenario, using the same seeds. |
| `slow_headline_odds_multiplier`, `slow_hazard_odds_multiplier` | 2 and 0.5; slower-reporting structural stress. |
| `fast_headline_odds_multiplier`, `fast_hazard_odds_multiplier` | 0.5 and 2; faster-reporting structural stress. Neither stress scenario receives weight in the primary forecast. |
| `path_tolerance`, `median_tolerance`, `rounding_allowance` | 1e−12 for path identities; 0.03 absolute cohort fraction for approximate median identities, plus 0.003 for CSV rounding. Validation tolerances never modify values. |

The inherited case same-week completeness assumption may be optimistic for onset cohorts. Deaths have greater initial missingness but larger later conditional catch-up hazards: the inherited case residual can exceed the death residual at +4. This crossover is an explicit prior assumption, not observed evidence that deaths are generally reported faster. Retaining these assumptions avoids inventing an evidence-based correction where no cohort information exists; the sensitivity results expose the resulting dependence on judgment.

Results and implied count context

Fractions below use medians and central 90% intervals. All nine interval widths are supplied in the CSV.

| Metric | Missing at week-end | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
| --- | --- | --- | --- | --- | --- | --- |
| cases | 0.285 [0.127, 0.522] | 0.119 [0.056, 0.223] | 0.051 [0.019, 0.116] | 0.020 [0.006, 0.053] | 0.009 [0.002, 0.026] | 0.067 [0.016, 0.198] |
| deaths | 0.375 [0.188, 0.609] | 0.147 [0.074, 0.261] | 0.079 [0.032, 0.162] | 0.042 [0.014, 0.100] | 0.020 [0.006, 0.055] | 0.059 [0.013, 0.175] |

| Metric | Residual +1 | Residual +2 | Residual +3 | Residual +4 | Recovered by +2 / initial missing | Recovered by +4 / initial missing |
| --- | --- | --- | --- | --- | --- | --- |
| cases | 0.156 | 0.100 | 0.077 | 0.067 | 0.642 | 0.760 |
| deaths | 0.215 | 0.128 | 0.081 | 0.059 | 0.651 | 0.841 |

Recovered shares are quantiles of the pathwise expression `1−Rk/U`, not ratios of marginal medians. Marginal quantiles do not add, so marginal-median sums need only approximately satisfy path accounting.

The eventual cohort sizes N are unknown. For any specified N, implied missing/late/residual counts are `N×U`, `N×Lk`, `N×Rk`, and interval endpoints scale similarly. For context only, use the completed reporting week's **N_cases = 486** and **N_deaths = 221**, under local stationarity and stable reporting delays. These increments include older occurrence cohorts, so they must not be divided by same-week completeness to estimate this cohort's size.

Multiplying these illustrative Ns by unrounded fraction medians gives:

| Metric | Illustrative N | Initially missing | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cases | 486 | 138.5 | 57.6 | 24.8 | 9.7 | 4.3 | 32.6 |
| deaths | 221 | 82.9 | 32.5 | 17.4 | 9.4 | 4.5 | 13.0 |

These are conditional scale illustrations, not observed cohort counts or forecasts of total reports over the next four weeks. Uncertainty in N is not included. A departure from the stationarity assumption changes the count illustrations without changing the fraction CSV.

Sensitivity to the new weekly shock and to alternative delay centers:

| Scenario | Metric | Median initially missing | Median after +4 |
| --- | --- | --- | --- |
| no_new_week_shock | cases | 0.285 | 0.068 |
| no_new_week_shock | deaths | 0.375 | 0.059 |
| slower_reporting | cases | 0.444 | 0.196 |
| slower_reporting | deaths | 0.545 | 0.190 |
| faster_reporting | cases | 0.166 | 0.015 |
| faster_reporting | deaths | 0.231 | 0.011 |

`no_new_week_shock` retains the prior's two inherited shocks. The faster/slower scenarios shift initial missingness and all conditional reporting odds as named above; they keep the primary uncertainty widths and dependence. The intervals are conditional scenario uncertainty, not an empirically calibrated posterior or demonstrated coverage guarantee. The unresolved numerical delay distribution is the main source of uncertainty.

Validation

The script checks exact header and 18 unique rows, nine per metric; fraction bounds; ordered central intervals; correct Sunday horizons; and non-increasing residuals bounded by U at **every** reported quantile, before and after rounding. It checks mass conservation and both accounting identities on every primary and sensitivity path. Deterministic regeneration verifies the written CSV.

| Metric | Maximum path identity error | Maximum unrounded median identity error |
| --- | --- | --- |
| cases | 1.67e-16 | 0.01944 |
| deaths | 1.94e-16 | 0.02808 |

The median discrepancies reflect nonlinear marginal summaries; the underlying scenarios lose no mass. The absent occurrence/report linkage prevents direct validation of the prior, data-driven estimation of truncation magnitude, and discrimination between rapid catch-up and a persistent tail. Those limitations, and the unmeasured effects of reporting-system changes, are preserved in the interpretation rather than converted into claims of observed backfill.
