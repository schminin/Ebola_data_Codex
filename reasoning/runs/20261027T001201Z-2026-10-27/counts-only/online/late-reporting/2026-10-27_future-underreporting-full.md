DRC reporting-delay / backfill nowcast — 27 October 2026

This estimates population fractions among **eventually reported confirmed** cases with symptom onset, and deaths with date of death, during **19–25 October 2026**. It is a prior-informed scenario estimate, not an empirically identified delay fit. The denominator excludes never-reported events; the tail beyond four weeks consists entirely of very late eventual reports.

Forecast date: **2026-10-27**. Frozen issue cutoff: **2026-10-27T00:39:54Z**. Current week ending: **2026-10-25**. Anchor: **2026-10-24**, with **9,964 cumulative confirmed cases** and **4,841 cumulative confirmed deaths**, each last observed on that date. Horizon 0 describes status by the end of 25 October, including the unobserved Sunday; horizons +1…+4 end **1, 8, 15 and 22 November 2026**. These are week-boundary fractions, not status at the issue time.

Files and reproduction

- CSV: [forecasts/future_underreporting/2026-10-27_full.csv](../forecasts/future_underreporting/2026-10-27_full.csv).
- Code: [reasoning/code/build_future_underreporting_2026-10-27.py](../reasoning/code/build_future_underreporting_2026-10-27.py); all judgments are named in `PARAMS` and the parsed prior parameter table.
- Audit: [reasoning/2026-10-27_future-underreporting-audit.json](../reasoning/2026-10-27_future-underreporting-audit.json); includes unrounded quantiles, parameters, evidence arithmetic, sensitivities, input hashes and CSV hash.

```sh
python3 reasoning/code/build_future_underreporting_2026-10-27.py
python3 reasoning/code/build_future_underreporting_2026-10-27.py --validate-only forecasts/future_underreporting/2026-10-27_full.csv
```

The standard-library script generates the values from a joint simulation, selects the next common free `_vN` suffix on reruns, and preserves existing outputs. Validation regenerates the distribution deterministically and compares every one of the 342 numerical fraction cells without writing. It uses the explicitly pinned mounted prior discovered for this run, so newly generated reasoning files do not silently alter reproducibility.

Sources and cutoff discipline

All repository sources were read on **27 October 2026**. `run-context.json` fixes the date/cutoff and `bundle-metadata.json` declares the frozen bundle available at that cutoff. The script filters out observation dates after the cutoff. Individual publication timestamps are absent: frozen-bundle availability, rather than the stale metadata `checked_at` of 17 July 2026, establishes inclusion. No post-cutoff web information is used.

1. `data/processed/DRC_numerical_data_daily.csv`: the sole reference for all current-outbreak counts, differences and count scales. Only DRC cumulative confirmed case/death columns enter this analysis; rows end on 24 October. This is a report-date cumulative series, not an occurrence-week reporting triangle.
2. `data/processed/DRC_numerical_data_daily_metadata.json`: local provenance and source conflicts only. Its GitHub summary stops on 21 October at 9,765 cases / 4,727 deaths; the reference has those same values on that date and extends via the fallback to 24 October at 9,964 / 4,841. This is a coverage difference, not a same-date disagreement. Local source references include the [case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv), [death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), and [INSP report 163, dated 24 October 2026](https://insp.cd/sitrep-n163-mve-bdbv-24-10-2026/). These URLs were **not fetched**: all outbreak figures come from local files.
3. `data/processed/outdated_INSP_reports.csv`: the latest logged replacement is the 1 October document, moved on 4 October at 14:35:43Z. Replacement records contain no numerical before/after cohort data and do not establish delay-age revisions.
4. `reasoning/2026-10-20_future-underreporting-full.md` and `prior_forecasts/future_underreporting/2026-10-20_full.csv`: the newest mounted prior reasoning and forecast. The older vintages, prior audit and prior generating code are absent. The prior's parameters are treated as unvalidated judgments, not data observations.

Bounded web research, accessed **27 October 2026**, used only population-surveillance statistical summaries published before the cutoff:

- McGough et al., **6 April 2020**, [Nowcasting by Bayesian Smoothing](https://pubmed.ncbi.nlm.nih.gov/32251464/), DOI 10.1371/journal.pcbi.1007735: explicitly represent the reporting-delay distribution and incomplete surveillance. The indexed abstract was available; the direct PubMed open returned a limited page. No numerical outbreak parameters are taken from it.
- Bastos et al., first published **10 July 2019**, issue **30 September 2019**, [A modelling approach for correcting reporting delays in disease surveillance data](https://doi.org/10.1002/sim.8303): distinguish events that will eventually be reported from those never reported, and represent uncertainty in delayed reports. Only the indexed statistical abstract/introduction and reporting-triangle description were used.

These methodological sources motivate the estimand and uncertainty accounting, not the chosen numerical centers. This is not a fitted implementation of either paper. No operational biological/clinical material or web current-outbreak figures enter the analysis. There is no verified qualitative security/access or surveillance scale-up input for this run.

Reporting dynamics and arithmetic

Completed Sunday-to-Sunday cumulative differences are report-date additions mixing occurrence cohorts:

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

The latest complete reporting week adds `9,552 − 9,066 = 486` cases and `4,602 − 4,381 = 221` deaths. The target reporting week has only six observed days, 19–24 October:

| Report date | Case additions | Death additions |
| --- | --- | --- |
| 2026-10-19 | 85 | 44 |
| 2026-10-20 | 67 | 41 |
| 2026-10-21 | 61 | 40 |
| 2026-10-22 | 51 | 30 |
| 2026-10-23 | 60 | 46 |
| 2026-10-24 | 88 | 38 |

Its observed additions are `9,964 − 9,552 = 412` cases and `4,841 − 4,602 = 239` deaths. Over the same Monday–Saturday window one week earlier, they are `9,455 − 9,066 = 389` and `4,561 − 4,381 = 180`, giving **+5.9% cases / +32.8% deaths**. This aligned comparison is preferable to comparing six days with seven, but still confounds occurrence and reporting dynamics. More death reports could mean higher death occurrence or retrospective attribution; neither conclusion is identified.

Mean daily additions are `412/6 = 68.7` cases and `239/6 = 39.8` deaths. The largest case step is **88** on 24 October, **21.4%** of the six-day flow; the largest death step is **46** on 23 October, **19.2%**. There is no isolated dominant new dump in this window. The missing 25 October endpoint is a feed-coverage gap, not proof of a one-seventh unreported cohort or any particular delay increase. Dates 25–26 October have no rows; the latter is outside the target occurrence week. All six observed days are present, but completeness of report-date feed does not imply completeness of an onset/death cohort.

For historical batching context, 22 July adds `2,905 − 2,536 = 369` cases and `1,269 − 1,033 = 236` deaths. Relative to the week ending 26 July, `3,262 − 2,423 = 839` / `1,437 − 967 = 470`, that is **44.0% / 50.2%**. The step is compatible with batching, but its true backlog component and age distribution are unknown. It supports allowing a tail qualitatively, without converting it into a measured delay distribution.

Both confirmed fields are blank on 7–8 October. The 6→9 October step is `8,914 − 8,728 = 186` / `4,315 − 4,205 = 110`, spread across three calendar days, or **62.0 / 36.7 per day**. Treating it as a one-day dump would be incorrect. All nonmissing confirmed cumulative steps are nonnegative. Only a single data vintage is mounted, so revisions of older rows cannot be reconstructed reliably.

No incomplete-epi-week flag, onset curve, death-date curve, paired occurrence/report dates, backlog age distribution, or revision triangle is provided. Therefore the magnitude of occurrence-cohort right truncation, onset-versus-report gaps, and the balance between fast one-to-two-week catch-up and a three-to-four-plus-week drag cannot be estimated empirically here. Nor can the effects of surveillance/confirmation scale-up, insecure areas, or differential retrospective death attribution be assessed from these totals. Other surveillance stocks are not delay denominators and are not used.

The following same-date conflicts are recorded locally. The DRC reference always takes precedence:

| Date | Metric | Reference | GitHub metadata | Parser metadata |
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

The October parser entries 4 cases / 2 deaths have incompatible field/scale and are not valid corrections to cumulative totals. The 11 October alternative differs by one case; adopting it would shift adjacent weekly additions in opposite directions without revealing report delay ages. These conflicts are source/parser disagreements, not observed occurrence-cohort backfill.

Prior comparison and update

The mounted 20 October forecast concerns **12–18 October** occurrences and anchors at 18 October, **9,552 / 4,602**. Those anchor values and all Sunday endpoints quoted for its recent weekly table still match the reference. This limited consistency check does not establish that every historical row is unchanged, because the full old vintage is absent.

Its +1 reporting week is 19–25 October: only six days are now visible, adding **412 / 239**. The prior predicted incremental +1 fractions **0.119 cases / 0.147 deaths**, and residual +1 fractions **0.156 / 0.215**. We cannot allocate any known portion of the 412 / 239 reports to its occurrence cohort or recover the eventual cohort denominator, so the previous prediction cannot be scored. Calling these additions observed backfill of that cohort would be unjustified.

The update retains the prior's latent centers and severity dependence because the new evidence identifies no direction for a delay change. It adds one independent **0.15 logit-SD** innovation to the three already present, modestly widening uncertainty for a new cohort week. The incomplete Sunday feed is acknowledged rather than used to mechanically increase initial missingness. The comparison changes the frame, count context and coverage assessment; it does not validate or narrow the prior. Numerical forecast rows are newly simulated rather than copied.

Joint distribution and mapping

For each metric let U denote the fraction unreported at the cohort Sunday, and Hk the conditional fraction reported during week +k among events still unreported at the preceding boundary. These are week-averaged probabilities: no unsupported within-week occurrence profile is imposed. Death delay starts at **date of death**; no onset-to-death duration is added.

The following latent parameter centers and baseline uncertainty are parsed from the prior's table:

| Metric | u* | Baseline logit SD | h1* | h2* | h3* | h4* |
| --- | --- | --- | --- | --- | --- | --- |
| cases | 0.285 | 0.553575 | 0.438596 | 0.34375 | 0.209524 | 0.120482 |
| deaths | 0.375 | 0.519173 | 0.413333 | 0.386364 | 0.348148 | 0.261364 |

For independent standard normal variables Z0…Z4 and D0…D4, set `a = sqrt(4 × 0.15²) = 0.30`. For each metric:

```text
logit(U)  = logit(u*) + headline_center_shift + s Z0 + a D0
logit(Hk) = logit(hk*) + hazard_center_shift
             + 0.50 [−0.50 Z0 + sqrt(1−0.50²) Zk] + a Dk
R0 = U
Lk = R(k−1) Hk
Rk = R(k−1) (1−Hk), k = 1,2,3,4
```

The CSV maps `unreported_this_week(0)=U`, `late_report_fraction(+k)=Lk`, and `still_unreported_fraction(+k)=Rk`. Every path has total report-week mass `(1−U, L1, L2, L3, L4, R4)` equal to one, `U = ΣLk + R4`, and `Rk = U−Σ(j≤k)Lj`. Repeating that path's positive H4 for weeks beyond +4 makes the residual tend to zero, so R4 is **eventually reported after four weeks**, not permanent nonreporting. This extension establishes completion; its detailed beyond-four-week schedule is not a forecast output.

Judgments and computational choices

| Named parameter | Value and basis |
| --- | --- |
| `u`, `headline_logit_sd`, `hazards` | Prior table above; unvalidated population-level judgments. Larger initial death missingness allows retrospective attribution, while early catch-up and declining hazards preserve a late tail. Aggregate data cannot estimate them. |
| `headline_center_shift`, `hazard_center_shift` | 0, 0: no identifiable direction of delay change in the new report flow. |
| `hazard_logit_sd` | 0.50, inherited uncertainty in each conditional reporting fraction. |
| `shared_severity_loading` | 0.50: initial missingness and subsequent slow reporting share a latent burden factor. Not an observed correlation. |
| `inherited_week_innovation_logit_sds` | [0.15, 0.15, 0.15], already present in the mounted prior. |
| `new_week_innovation_logit_sd` | 0.15: one modest cohort-week drift, implying approximately 0.78–1.28 central 90% odds multipliers. It is not a fit to missing feed days. |
| `within_week_timing` | Implicit in week-averaged U/Hk; no daily occurrence assumptions. |
| `cross_metric_dependence` | Separate simulations; no joint case/death inference. |
| `uncertainty_target` | Population probability uncertainty; eventual cohort size unknown, so no finite-cohort sampling noise is added. |
| `draws`, `seeds`, `antithetic` | 200,000 paths per metric; seeds 20261027 and 20261028; 100,000 independent normal vectors plus their negatives. |
| `quantile_method`, `rounding_digits` | Linear interpolation at `(n−1)p`, p=0.05,0.10,…,0.95; three decimals in CSV only. Thus lo10/hi10 are 45th/55th percentiles and lo90/hi90 are 5th/95th. |
| `week_days`, `count_context_assumption` | 7; locally stationary occurrence and stable delay permit the latest six-day report flow to illustrate an eventual weekly cohort scale. This does not update delay probabilities. |
| `tail_extension` | Repeat each positive pathwise H4 after +4; no never-reported mass. |
| `sensitivity_draws` | 40,000 antithetic paths per metric/scenario with the same seeds. |
| `slow_headline_odds_multiplier`, `slow_hazard_odds_multiplier` | 2 and 0.5; structural slower-reporting stress only. |
| `fast_headline_odds_multiplier`, `fast_hazard_odds_multiplier` | 0.5 and 2; structural faster-reporting stress only. |
| `path_tolerance`, `median_tolerance`, `rounding_allowance` | 1e−12 exact-path numerical tolerance; 0.035 absolute cohort fraction for approximate marginal-median accounting, plus 0.003 rounding allowance. Tolerances never alter output values. |

The inherited same-week case completeness may be optimistic for onset cohorts. Deaths have more initial missingness and a smaller first-week hazard, but larger later catch-up hazards than cases. Consequently the case residual can exceed the death residual by +4. This crossover is an explicit inherited judgment, not evidence that death attribution is generally faster. Structural sensitivity below shows why preserving the prior is not evidence of calibration.

Results and conditional count context

All displayed intervals are central 90%; the CSV supplies central 10%, 20%, …, 90% intervals.

| Metric | Unreported at Sunday | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
| --- | --- | --- | --- | --- | --- | --- |
| cases | 0.285 [0.124, 0.528] | 0.118 [0.053, 0.230] | 0.051 [0.018, 0.119] | 0.020 [0.006, 0.055] | 0.009 [0.002, 0.027] | 0.067 [0.015, 0.199] |
| deaths | 0.375 [0.183, 0.616] | 0.147 [0.071, 0.267] | 0.078 [0.031, 0.166] | 0.042 [0.014, 0.103] | 0.020 [0.005, 0.056] | 0.058 [0.013, 0.177] |

| Metric | Residual +1 | Residual +2 | Residual +3 | Residual +4 | Recovered by +2 / initial missing | Recovered by +4 / initial missing |
| --- | --- | --- | --- | --- | --- | --- |
| cases | 0.156 | 0.099 | 0.077 | 0.067 | 0.643 | 0.762 |
| deaths | 0.214 | 0.128 | 0.081 | 0.058 | 0.652 | 0.842 |

Recovered shares are medians of `1−Rk/U` on joint paths, not ratios of marginal medians. Marginal quantiles need not add, even though every path conserves mass.

The eventual cohort size N is unknown. For any N, conditional missing/late/residual counts equal `N×U`, `N×Lk`, `N×Rk`; interval endpoints scale likewise. For illustration only, local stationarity gives **N_cases = (412/6)×7 = 480.667** and **N_deaths = (239/6)×7 = 278.833**. These are seven-day report-flow equivalents mixing occurrence cohorts, not estimates obtained by assigning all current reports to this cohort. In particular, dividing report-date flow by `1−U` would be inappropriate. Compared with the last completed week 486 / 221, these equivalents are **−1.1% / +26.2%**, highlighting the weakness of local stationarity, especially for deaths.

Multiplying these illustrative scales by unrounded fraction medians yields:

| Metric | Illustrative N | Initially missing | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cases | 480.667 | 137.0 | 56.9 | 24.4 | 9.5 | 4.2 | 32.0 |
| deaths | 278.833 | 104.6 | 40.9 | 21.8 | 11.7 | 5.6 | 16.2 |

These are conditional illustrations, not observed missing counts or a four-week total-count forecast; uncertainty in N is omitted. Using the last complete week's scale instead simply multiplies every case illustration by `486/480.667` and every death illustration by `221/278.833`, without changing the CSV fractions.

Structural sensitivities (not weighted into the primary distribution):

| Scenario | Metric | Median initially missing | Median after +4 |
| --- | --- | --- | --- |
| no_new_week_shock | cases | 0.285 | 0.067 |
| no_new_week_shock | deaths | 0.375 | 0.059 |
| slower_reporting | cases | 0.444 | 0.195 |
| slower_reporting | deaths | 0.545 | 0.188 |
| faster_reporting | cases | 0.166 | 0.015 |
| faster_reporting | deaths | 0.231 | 0.011 |

`no_new_week_shock` retains the prior's three innovations. Faster/slower stresses alter initial missingness odds and every subsequent reporting-hazard odds by the named factors while preserving uncertainty widths and dependence. These uncertainty intervals are conditional on the scenario family; they are not an empirically calibrated posterior or a coverage guarantee. Missing occurrence/report linkage is the dominant limitation, followed by the unmeasured time-varying delay, retrospective death attribution and within-week timing.

Validation

The generator checks 18 unique rows, nine per metric; exact header; DRC only; Sunday horizons; three-decimal fractions in [0,1]; all interval endpoints ordered; and non-increasing residuals bounded by initial missingness at every reported quantile, both before and after rounding. It checks mass conservation and both requested identities on every primary and sensitivity path. Read-only deterministic validation compares the full generated CSV.

| Metric | Max path identity error | Max unrounded median identity error |
| --- | --- | --- |
| cases | 2.22e-16 | 0.02076 |
| deaths | 2.22e-16 | 0.03015 |

Marginal-median discrepancies arise from nonlinear marginal summaries. Underlying paths lose no mass. The lack of cohort-level observations prevents assessing actual backfill of the mounted prior, estimating truncation magnitude from the new totals, or distinguishing rapid recovery from persistent reporting delays.
