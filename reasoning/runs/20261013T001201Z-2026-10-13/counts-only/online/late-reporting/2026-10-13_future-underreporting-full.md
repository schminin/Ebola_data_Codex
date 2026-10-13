# DRC reporting-delay / backfill nowcast — 13 October 2026

This estimates population fractions among **eventually reported confirmed** cases with symptom onset, and deaths with date of death, during **5–11 October 2026**. Permanent underreporting is excluded from every denominator and from the beyond-four-week tail. The numerical result is a prior-informed scenario distribution: these aggregate data cannot identify an occurrence-to-report delay distribution or calibrate its uncertainty empirically.

## Frame, inputs, and reproducibility

The forecast date is **2026-10-13** and the frozen information cutoff is **2026-10-13T00:38:29Z**, as recorded in `run-context.json` and `bundle-metadata.json`. Current week ending is **2026-10-11**, the latest Sunday on or before the forecast date. Anchor date is **2026-10-10**, with **8,978 cumulative confirmed cases** and **4,336 cumulative confirmed deaths** in `data/processed/DRC_numerical_data_daily.csv`; each metric's latest observation is on that date. Horizon +1/+2/+3/+4 ends **18 October, 25 October, 1 November, and 8 November 2026**. Horizon 0 describes the cohort at the end of 11 October, one day after the last available confirmed totals.

Only DRC rows dated on or before the cutoff are used. The contract establishes availability of this counts-only bundle at issue time; individual report publication timestamps are not supplied by the reference CSV. No claim of independent timestamp verification is made. A missing feed day is not zero incidence or necessarily a day with no public reporting.

- Output: [2026-10-13_full.csv](../forecasts/future_underreporting/2026-10-13_full.csv).
- Reproducibility code: [build_future_underreporting_2026-10-13.py](code/build_future_underreporting_2026-10-13.py), with [reasoning template](code/future_underreporting_2026-10-13_template.md).
- Audit: [2026-10-13_future-underreporting-audit.json](2026-10-13_future-underreporting-audit.json), including parameters, unrounded quantiles, evidence arithmetic, sensitivity results, source conflicts, prior CSV values, checks, and input/code/output hashes.

Run with Python 3, standard library only, from repository root:

```sh
python3 reasoning/code/build_future_underreporting_2026-10-13.py
python3 reasoning/code/build_future_underreporting_2026-10-13.py --validate-only forecasts/future_underreporting/2026-10-13_full.csv
```

Generation selects the next unused common `_vN` suffix for CSV, reasoning and audit. Validation regenerates and compares all 342 fraction cells without writing. Every CSV fraction is computed by simulation and quantile extraction; no forecast output is hand-entered. The template supplies interpretation and source descriptions, not numerical forecast cells.

## Sources and permitted scope

All repository inputs were accessed on **13 October 2026**:

1. `data/processed/DRC_numerical_data_daily.csv` is the sole reference for current-outbreak case/death totals and their differences. Latest numerical row: 10 October. Neither web outbreak totals nor alternative totals are substituted.
2. `data/processed/DRC_numerical_data_daily_metadata.json` supplies provenance and source-conflict context only. Locally recorded URLs include the [INRB-UMIE case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv), [death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), and [INSP report 149, dated 10 October 2026](https://insp.cd/sitrep-n149-mve-bdbv-10-10-2026/). These URLs were not fetched. The GitHub subseries summary ends 9 October at 8,914/4,315; the combined reference adds the documented 10 October fallback, 8,978/4,336. These are different dates, not competing same-date anchors. `checked_at` remains 17 July and cannot authenticate later publication times.
3. `data/processed/outdated_INSP_reports.csv` records report replacement, most recently replacement of the 1 October document on **4 October at 14:35:43Z**. It supplies no old/new cohort counts and no new post-prior numerical revision triangle.
4. The newest mounted prior is [6 October reasoning](2026-10-06_future-underreporting-full.md), together with `prior_forecasts/future_underreporting/2026-10-06_full.csv`. Earlier raw vintages and the prior's cited code/audit are not mounted. The prior is an unvalidated distributional starting point, not observed evidence for its own predictions. Its latent parameter table is read directly by the code.

Bounded web research used only population-surveillance statistical sources published before the cutoff, accessed **13 October 2026**:

- McGough et al., **6 April 2020**, [Nowcasting by Bayesian Smoothing](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735): search-visible abstract and publication record describe correcting incomplete reports and allowing time-varying reporting delays. The [PubMed abstract record](https://pubmed.ncbi.nlm.nih.gov/32251464/) was visible in search but its direct fetch returned HTTP 429. Only the retrieved abstract-level methodological finding is used; no numerical delay distribution is imported.
- Bastos et al., online **10 July 2019**, issue **30 September 2019**, [A modelling approach for correcting reporting delays in disease surveillance data](https://pubmed.ncbi.nlm.nih.gov/31292995/): the abstract and reporting-triangle caption distinguish occurred-but-unreported events from future occurrences and motivate explicit delay uncertainty.

These papers motivate the accounting structure, not this outbreak's parameter values. We do not claim to fit either published model. No web input supplies current-outbreak counts, numerical delay estimates, or current security/access claims. No operational biological or clinical material was sought or used.

## Evidence and arithmetic

Complete Sunday-ended **report-date additions**, calculated by subtracting consecutive Sunday cumulative totals:

| Week ending | Cases | Deaths |
|---|---:|---:|
| 2026-08-30 | 516 | 270 |
| 2026-09-06 | 586 | 276 |
| 2026-09-13 | 572 | 284 |
| 2026-09-20 | 475 | 222 |
| 2026-09-27 | 383 | 192 |
| 2026-10-04 | 487 | 224 |

The latest full reporting week is `8,603 − 8,116 = 487` cases and `4,148 − 3,924 = 224` deaths. The next six elapsed calendar days, through 10 October, add `8,978 − 8,603 = 375` cases and `4,336 − 4,148 = 188` deaths. Their seven-day flow equivalents are `375 × 7/6 = 437.5` cases and `188 × 7/6 = 219.333` deaths, **89.8% / 97.9%** of the previous reporting week's flow. These flow comparisons cannot distinguish occurrence changes, ascertainment changes, or changing delays.

| Reporting interval | Elapsed days | Case additions | Death additions | Cases/day equivalent | Deaths/day equivalent |
|---|---:|---:|---:|---:|---:|
| 4→5 October | 1 | 62 | 30 | 62.0 | 30.0 |
| 5→6 October | 1 | 63 | 27 | 63.0 | 27.0 |
| 6→9 October | 3 | 186 | 110 | 62.0 | 36.7 |
| 9→10 October | 1 | 64 | 21 | 64.0 | 21.0 |

Both confirmed fields are blank on **7 and 8 October**. The 9 October step must therefore be compared with three elapsed days: `8,914 − 8,728 = 186` and `4,315 − 4,205 = 110`. It constitutes 49.6% and 58.5% of the six-day additions, but three days constitute 50% of that time span. Its magnitude alone is not evidence that a one-day backlog dump occurred, and distributing it evenly is only a rate comparison, not an imputation of daily reports. Case reporting flow is especially steady across these intervals; death flow varies more, without identifying death-attribution delay. No negative steps occur between nonmissing cumulative observations.

An older spike remains compatible with batching: on 22 July, `2,905 − 2,536 = 369` cases and `1,269 − 1,033 = 236` deaths; the week ending 26 July adds `3,262 − 2,423 = 839` and `1,437 − 967 = 470`. That day accounts for **44.0% / 50.2%** of its week. It motivates allowing a persistent tail as a judgment, but its age mix and backlog component are unknown. Smooth recent report flow does not establish short occurrence-to-report delays.

The last confirmed point precedes the cohort Sunday by one day. This is a feed-coverage limitation, not a measured one-day occurrence delay or an automatic 1/7 missing fraction. The series has no incomplete-epi-week indicator, occurrence curve, symptom-onset/report pair, death-date/report pair, age-stratified backlog, or occurrence-by-report-date revision triangle. Consequently the magnitude of right-truncation, onset-to-report gap, fraction attributable to old backlog, and fast versus persistent delay shape are not estimable from these inputs. Surveillance/confirmation scale-up and current access or security effects also cannot be quantified. Other aggregate surveillance-stock columns are not used as delay denominators.

Metadata disagreements are retained in the audit and do not override the reference. On 1, 4, 5 and 6 October the alternate parser lists **4 cases / 2 deaths** against reference **8,376/4,042; 8,603/4,148; 8,665/4,178; 8,728/4,205**, respectively. This scale/field conflict is not interpreted as cumulative revision or backlog. On 8 August the alternative is **4,209/1,916** against reference **4,294/1,960**, and on 25 August alternative deaths are **2,755** against **2,744**. These locally recorded disagreements cannot be allocated to occurrence cohorts. There is no empirical numerical revision history against which to fit a delay distribution.

## Prior comparison and update

The 6 October prior concerned **28 September–4 October** occurrences and anchored on **2 October**, at 8,442 cases and 4,080 deaths. Those anchor values agree with the present reference. Its then-observed five-day reporting flow of **326 cases / 156 deaths** now completes to **487 / 224**, adding `8,603 − 8,442 = 161` and `4,148 − 4,080 = 68` over its missing weekend. Relative to the prior's mechanical seven-day flow illustrations, 456.4/218.4, those full-week reporting totals are 6.7%/2.6% higher; these were only scale illustrations, not occurrence-cohort forecasts.

Through 10 October, total additions since the prior anchor are **536 / 256**: the missing weekend's **161 / 68** plus the following six days' **375 / 188**. The latter six days fall in the prior's +1 reporting week, but the +1 Sunday, 11 October, is still absent. More importantly, these reports mix occurrence cohorts and the earlier cohort's eventual denominator is unknown. They cannot score the prior's +1 late medians **0.119 cases / 0.148 deaths** or its +1 residual medians **0.157 / 0.216**. Neither confirmation nor rejection of those predictions is warranted.

No directional delay change is identifiable, so the update preserves the prior's latent centers and dependence, **not its marginal output rows**. It carries forward the prior's already-added 0.15 logit innovation and adds one new independent 0.15 innovation for the new occurrence week. This modestly widens uncertainty without assuming deterioration. New evidence is incorporated through the reporting-continuity assessment, corrected treatment of the three-day interval, updated count context and explicit limits on prior verification. The prior's statement that its then-mounted series had no blank confirmed fields does not apply to the new 7–8 October rows. No numerical backfill is inferred from that change.

## Joint model and documented judgments

For each metric, `U` is the fraction unreported at the end of its occurrence week. `Hk` is the conditional reporting probability in week +k among those still unreported at the previous boundary. These are week-averaged reporting fractions. Death delay starts at death, and includes possible later attribution; it does not include any onset-to-death interval.

The following latent parameters are read from the mounted prior's parameter table:

| Metric | u* | baseline headline logit SD s | h*1 | h*2 | h*3 | h*4 |
|---|---:|---:|---:|---:|---:|---:|
| cases | 0.285000 | 0.553575 | 0.438596 | 0.343750 | 0.209524 | 0.120482 |
| deaths | 0.375000 | 0.519173 | 0.413333 | 0.386364 | 0.348148 | 0.261364 |

For independent standard normals `Z0…Z4, D0…D4`, define `a = sqrt(0.15² + 0.15²)`:

```text
logit(U)  = logit(u*) + headline_center_shift + s Z0 + a D0
logit(Hk) = logit(h*k) + hazard_center_shift
            + 0.50 [-0.50 Z0 + sqrt(1-0.50²) Zk] + a Dk
R0 = U
Lk = R(k-1) Hk
Rk = R(k-1) (1-Hk), k = 1,2,3,4
```

The two 0.15 innovations represent last week's documented shock and this week's additional uncertainty; a single normal with their summed variance is distributionally equivalent. `unreported_this_week = U`; `late_report_fraction(+k) = Lk`; `still_unreported_fraction(+k) = Rk`. Equivalently the joint reporting-week masses are `(1−U, L1, L2, L3, L4, R4)`, summing to one. Each path obeys `U = Σ Lk + R4` and `Rk = U − Σ(j≤k) Lj`. Repeating that path's positive H4 after +4 makes the tail tend to zero, so R4 represents eventual very late reports and contains no permanent nonreporting.

| Named choice in code | Value and basis |
|---|---|
| Prior `u`, `headline_logit_sd`, `hazards` | Table above; inherited, unvalidated judgments. Larger initial death missingness reflects potential retrospective attribution. The fast first two weeks and persistent small case hazards represent a mixture of faster and harder-to-resolve reporting, not a fitted empirical distribution. |
| `headline_center_shift`, `hazard_center_shift` | Both 0: the available totals do not identify a directional change. |
| `hazard_logit_sd` | 0.50, retained uncertainty in conditional catch-up. |
| `shared_severity_loading` | 0.50: more initial missingness tends to accompany slower catch-up through the shared negative Z0 loading. This is an assumed association, not measured correlation. |
| `inherited_innovation_logit_sd` | 0.15, already present in the 6 October model. |
| `new_week_innovation_logit_sd` | 0.15, modest uncertainty over one additional week; a central 90% odds multiplier of about 0.78–1.28. It is not inferred from the feed gap. Independent shocks apply to U and each Hk. |
| `within_week_timing` | Included implicitly in U/Hk; no weekday occurrence profile or individual delay-time curve is imposed. |
| `cross_metric_dependence` | Separate metric simulations; no joint case/death total is estimated. |
| `uncertainty_target` | Uncertain population fractions; finite-cohort noise is not added because the eventual cohort sizes are unidentified. No incidence likelihood is fitted. |
| `draws`, `seeds` | 200,000 paths per metric, 100,000 normal vectors plus their negatives; seeds 20261013 cases and 20261014 deaths. |
| Quantiles | Linear interpolation at sorted-sample index `(n−1)p`, for p=0.05,0.10,…,0.95; loX/hiX use `(50∓X/2)/100`. Rounded to three decimals only for CSV output. |
| `week_days`, `count_context_assumption` | Seven days; illustrative locally stationary occurrence and stable delays make weekly report flow a proxy for eventual weekly occurrence. This does not alter the fraction forecast. |
| `sensitivity_draws` | 40,000 antithetic paths per metric/scenario, same seeds; zero *new* shock retains the inherited shock. |
| `stress_headline_odds_multiplier`, `stress_hazard_odds_multiplier` | 2 and 0.5, explicit stress judgments assessing slower reporting. They receive no probability weight in the primary model. |
| `tail_completion` | Repeat each sampled H4 indefinitely only to establish eventual reporting; no detailed tail schedule is claimed. |
| `path_tolerance`, `median_tolerance` | 1e−12 for exact accounting and 0.03 absolute cohort fraction for approximate marginal-median accounting; CSV rounding allowance is 0.003. These validate rather than adjust results. |

The source does not justify calibrating more precise parameter values, narrowing uncertainty, or shifting centers on the basis of smooth report flow. Inherited same-week case completeness could be optimistic for symptom-onset cohorts. Initial death backfill is larger, but the inherited case tail can exceed the death tail at +4 because later death catch-up hazards are larger. That tail ordering is an explicit prior assumption, not a finding about the outbreak.

## Results and count context

Fractions of each eventual occurrence cohort; brackets give central 90% intervals:

| Metric | Unreported at week-end | Late +1 | Late +2 | Late +3 | Late +4 | Still unreported after +4 |
|---|---|---|---|---|---|---|
| cases | 0.285 [0.130, 0.515] | 0.119 [0.058, 0.218] | 0.051 [0.019, 0.113] | 0.020 [0.006, 0.051] | 0.009 [0.003, 0.025] | 0.068 [0.016, 0.196] |
| deaths | 0.375 [0.192, 0.602] | 0.147 [0.077, 0.253] | 0.079 [0.033, 0.159] | 0.043 [0.015, 0.099] | 0.020 [0.006, 0.054] | 0.059 [0.013, 0.175] |

Residual medians and pathwise catch-up shares:

| Metric | Residual +1 | Residual +2 | Residual +3 | Residual +4 | Share of initial missingness recovered by +2 | Recovered by +4 |
|---|---:|---:|---:|---:|---:|---:|
| cases | 0.157 | 0.100 | 0.078 | 0.068 | 0.641 | 0.759 |
| deaths | 0.215 | 0.129 | 0.082 | 0.059 | 0.650 | 0.839 |

Catch-up shares are medians of `1−Rk/U` across joint paths, not ratios of marginal medians. All central 10%, 20%, …, 90% intervals for all requested quantities are in the CSV and unrounded in the audit.

The actual eventual cohort size N cannot be inferred from report-date totals. For any assumed N, missing/late/residual counts are `N×U`, `N×Lk`, `N×Rk`; their interval endpoints also scale by N. For context only, use six-day report-flow equivalents **N_cases = 375×7/6 = 437.5** and **N_deaths = 188×7/6 = 219.333…**, assuming local stationarity and stable delays. Reports include older cohorts, so dividing these report increments by estimated same-week completeness would be unjustified.

Multiplication by the unrounded marginal medians gives:

| Metric | Assumed N | Initially missing | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
|---|---:|---:|---:|---:|---:|---:|---:|
| cases | 437.5 | 124.7 | 52.1 | 22.4 | 8.8 | 3.9 | 29.6 |
| deaths | 219.3 | 82.3 | 32.3 | 17.3 | 9.4 | 4.5 | 13.0 |

These counts are conditional illustrations, not observed cohort counts or a four-week count forecast. Uncertainty in N is not estimated or included in this table. Marginal medians need not add.

Sensitivity summaries:

| Scenario | Metric | Median initially unreported | Median after +4 |
|---|---|---:|---:|
| no_new_week_shock | cases | 0.285 | 0.068 |
| no_new_week_shock | deaths | 0.375 | 0.060 |
| slower_reporting | cases | 0.444 | 0.197 |
| slower_reporting | deaths | 0.545 | 0.191 |

Removing only the new-week shock approximately reproduces the previous latent distribution up to Monte Carlo variability and six-decimal parameter rounding. The slower-reporting scenario adds `ln(2)` to headline log-odds and `ln(0.5)` to each catch-up log-odds. It shows structural sensitivity to assumptions that the counts cannot resolve; its medians are not folded into the primary output. The intervals are conditional scenario uncertainty, not an empirically calibrated posterior or guaranteed frequentist coverage.

## Validation and remaining uncertainty

The code checks the exact header, 18 rows, 9 per metric, correct Sundays and horizon labels, all 342 cells in [0,1], ordered quantiles, and non-increasing residuals bounded by U at every quantile, before and after rounding. It validates both accounting identities on every primary and sensitivity path and reproduces the written CSV exactly.

- cases: maximum path accounting error 1.67e-16; maximum unrounded median accounting discrepancy over +1…+4 0.01798.
- deaths: maximum path accounting error 2.22e-16; maximum unrounded median accounting discrepancy over +1…+4 0.02634.

Those small median discrepancies are consequences of summarizing nonlinear joint distributions; no mass is lost on any path. The dominant uncertainty remains the absent occurrence/report linkage. Neither the recent multi-day gap, historical batching-compatible spike, nor newly completed prior reporting week supplies the missing cohort denominator or delay-age allocation. Testing/surveillance scale-up, insecure-zone delays, and death-attribution timing remain unquantified. The estimates therefore retain a broad, transparent prior and a stress scenario while keeping eventual reporting strictly separate from permanent underreporting.
