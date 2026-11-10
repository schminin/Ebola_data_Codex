DRC reporting-delay / backfill nowcast — 2026-11-10

This is an explicitly prior-informed scenario estimate for confirmed cases with symptom onset and confirmed deaths with date of death during **2026-11-02–2026-11-08**, conditional on eventual reporting. Never-reported events are excluded. The available aggregate report-date series does not identify occurrence-cohort delay; these are uncertainty intervals under stated assumptions, not a fitted or calibrated posterior.

Forecast date: **2026-11-10**. Frozen information cutoff: **2026-11-10T06:09:12Z**. Current week ending: **2026-11-08**. Anchor: **2026-11-07**, with **10,920 cumulative confirmed cases and 5,323 cumulative confirmed deaths**, both observed on that date. Horizon 0 targets reporting status at the end of Sunday, even though the series ends Saturday. Horizons +1 through +4 end **2026-11-15, 2026-11-22, 2026-11-29, 2026-12-06**. The death delay clock starts on date of death; it does not include time from onset to death.

Reproducibility and sources

- CSV: [forecasts/future_underreporting/2026-11-10_full.csv](../forecasts/future_underreporting/2026-11-10_full.csv).
- Generator and validator: [reasoning/code/build_future_underreporting_2026-11-10.py](code/build_future_underreporting_2026-11-10.py). Requires Python 3.10+ and the standard library only.
- Audit with unrounded quantiles, full named parameters, evidence calculations, sensitivity outputs and input/output SHA-256 hashes: [2026-11-10_future-underreporting-audit.json](2026-11-10_future-underreporting-audit.json).

```sh
python3 reasoning/code/build_future_underreporting_2026-11-10.py
python3 reasoning/code/build_future_underreporting_2026-11-10.py --validate-only forecasts/future_underreporting/2026-11-10_full.csv
```

The generator selects the next common free `_vN` suffix for CSV, reasoning and audit on reruns. Validation writes nothing and compares every CSV cell against a fresh simulation. Mounted prior paths are pinned to 3 November so a rerun cannot use its own output as a prior.

All local inputs were accessed on **2026-11-10**. `run-context.json` supplies the date/cutoff; `bundle-metadata.json` declares availability at the frozen cutoff. Individual publication times are not present, so current-data inclusion relies on that bundle contract and dates no later than the cutoff. Metadata `checked_at` is stale (17 July 2026 despite later rows) and is not a publication timestamp.

1. `data/processed/DRC_numerical_data_daily.csv` is the sole authority for all current-outbreak counts, increments and illustrative count scales below. Only cumulative confirmed cases/deaths enter numerical calculations. It contains report-date totals, not onset/death-date cohorts or a revision triangle.
2. `data/processed/DRC_numerical_data_daily_metadata.json` is used only for source provenance and disagreements. Its GitHub summaries end 6 November; the reference extends to 7 November via the recorded fallback. Repository provenance includes [INSP report 177, dated 7 November 2026](https://insp.cd/sitrep-n177-mve-bdbv-07-11-2026/); this URL was not fetched. Reference counts take precedence.
3. `data/processed/outdated_INSP_reports.csv` records document replacements, most recently a 1 October document replaced on 4 October at 14:35:43Z. It supplies no before/after counts or occurrence-cohort revisions.
4. `reasoning/2026-11-03_future-underreporting-full.md` and `prior_forecasts/future_underreporting/2026-11-03_full.csv` are the latest mounted prior. Its original data vintage, code and audit are absent. Only latent parameters are imported as unvalidated judgments; forecast fraction cells are used solely for comparison.

Bounded web research, accessed **2026-11-10**, used the statistical summaries of two primary publications published before the cutoff:

- McGough et al., **6 April 2020**, [Nowcasting by Bayesian Smoothing](https://pubmed.ncbi.nlm.nih.gov/32251464/), DOI 10.1371/journal.pcbi.1007735. Its indexed abstract describes occurred-but-not-yet-reported events, delay distributions and time-varying reporting. The direct PubMed fetch returned an access stub; the indexed publication summary was the usable evidence.
- Bastos et al., first published **10 July 2019**, [A modelling approach for correcting reporting delays in disease surveillance data](https://doi.org/10.1002/sim.8303), with [publication record](https://pubmed.ncbi.nlm.nih.gov/31292995/). Its statistical abstract motivates explicitly representing reporting delay and its uncertainty.

These sources motivate the framework, not numerical Ebola parameters. No current-outbreak web counts, operational biological or clinical instructions, or qualitative claims about current access/security were used. Other search results were not used as inputs. This is not a fitted implementation of either published method.

Observed reporting dynamics

Sunday-to-Sunday increments below are **mixed-cohort report flows**, not occurrence counts:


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
| 2026-11-01 | 472 | 239 |

For cases, latest complete reporting week: `10532 − 10060 = 472`. The target week's six observed days give `10920 − 10532 = 388`; the aligned preceding six-day flow is `407`, a change of `388/407 − 1 = -4.7%`.

For deaths, latest complete reporting week: `5126 − 4887 = 239`. The target week's six observed days give `5323 − 5126 = 197`; the aligned preceding six-day flow is `216`, a change of `197/216 − 1 = -8.8%`.

| Metric | From | To | Calendar days | Additions | Daily average |
| --- | --- | --- | --- | --- | --- |
| cases | 2026-11-01 | 2026-11-03 | 2 | 136 | 68.0 |
| cases | 2026-11-03 | 2026-11-04 | 1 | 73 | 73.0 |
| cases | 2026-11-04 | 2026-11-05 | 1 | 62 | 62.0 |
| cases | 2026-11-05 | 2026-11-06 | 1 | 75 | 75.0 |
| cases | 2026-11-06 | 2026-11-07 | 1 | 42 | 42.0 |
| deaths | 2026-11-01 | 2026-11-03 | 2 | 72 | 36.0 |
| deaths | 2026-11-03 | 2026-11-04 | 1 | 32 | 32.0 |
| deaths | 2026-11-04 | 2026-11-05 | 1 | 37 | 37.0 |
| deaths | 2026-11-05 | 2026-11-06 | 1 | 35 | 35.0 |
| deaths | 2026-11-06 | 2026-11-07 | 1 | 21 | 21.0 |

The 1→3 November interval spans two days because 2 November is absent; its full increment is not a one-day surge. The Sunday endpoint, 8 November, is absent, as is 9 November after the cohort week. Neither missing feed dates nor missing cumulative fields are treated as zero reports or converted into a measured missing-cohort fraction.

For cases, largest one-day current addition is 75 on 2026-11-06, `75/388 = 19.3%` of the six-day flow. Historical batching context: 22 July adds `2905 − 2536 = 369`, versus `3262 − 2423 = 839` in its reporting week (44.0%). The earlier spike permits a batching scenario but does not establish the age or size of a backlog.

For deaths, largest one-day current addition is 37 on 2026-11-05, `37/197 = 18.8%` of the six-day flow. Historical batching context: 22 July adds `1269 − 1033 = 236`, versus `1437 − 967 = 470` in its reporting week (50.2%). The earlier spike permits a batching scenario but does not establish the age or size of a backlog.

There is no dominant new daily surge in these observed increments. Smooth flow cannot rule out backlog. All successive nonmissing cumulative values are nondecreasing; this does not demonstrate absence of vintage revisions. The repository contains no incomplete-epidemiological-week flag, occurrence-date curve, paired occurrence/report observations, backlog ages, or revision triangle. It cannot measure onset-to-report gaps, recent cohort right-truncation, the split between one-to-two-week catch-up and three-to-four-plus-week delays, or the relative death-attribution delay. It also cannot assess surveillance/testing scale-up, its simultaneous effects on newer and older reports, or access/security effects. Those are unmeasured uncertainties, not asserted events.

Same-date source disagreements recorded locally are shown below. The reference series is used throughout; this table does not substitute the other values into the forecast.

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
| 2026-10-30 | deaths | 5058 | 5058 | 5372 |
| 2026-11-06 | cases | 10878 | 10878 | 10879 |

The newly relevant 30 October death discrepancy (5,058 versus 5,372) is a source conflict, not a measured retroactive cohort addition. The reference value restores the previously blank death field and lies between the adjacent cumulative totals. The 6 November case discrepancy is one case. Earlier parser entries of 4 cases / 2 deaths have a scale incompatible with the cumulative series. None of these disagreements identifies reporting delay.

Comparison with the prior forecast

The prior targeted 26 October–1 November, with anchor 31 October at 10,467 cases and 5,103 deaths. Both anchor values and all **9** completed weekly increments printed in its evidence table still agree with the current series. This is a comparison of documented summaries; no complete previous data vintage is mounted.

For cases, newly visible 1 November adds **65** beyond the prior anchor; total growth from the prior anchor to the new anchor is **453**. The prior +1 reporting window, 2–8 November, currently contains **388** reports through Saturday; its predicted incremental fraction was **0.118** of the earlier eventual cohort. These aggregate additions include other occurrence cohorts and cannot be used to score that predicted fraction.

For deaths, newly visible 1 November adds **23** beyond the prior anchor; total growth from the prior anchor to the new anchor is **220**. The prior +1 reporting window, 2–8 November, currently contains **197** reports through Saturday; its predicted incremental fraction was **0.146** of the earlier eventual cohort. These aggregate additions include other occurrence cohorts and cannot be used to score that predicted fraction.

The newly populated 30 October death value splits the previously observed 29→31 October increase of 77 into `5,058 − 5,026 = 32` and `5,103 − 5,058 = 45`; it adds no net reports to that two-day window. No evidence shows how much of either earlier occurrence cohort has filled in. Therefore there is no identified direction for updating the delay centers or hazards.

This run retains the prior's latent centers and its full existing uncertainty, but **stops automatic accumulation of an additional unobserved weekly shock**. The new-week shock is set to zero in the primary scenario; an extra 0.15 logit-SD is tested separately. This treats the inherited distribution as an exchangeable uncertain weekly reporting regime instead of assuming an indefinitely expanding random walk. This is a modeling judgment, not new empirical calibration. The week, anchors, coverage assessment, count scales and simulations are updated; prior forecast quantiles are not copied.

Joint delay model

Let U be the occurrence week's fraction not reported by its Sunday; let Hk be the conditional fraction arriving in week +k among those still missing at its start. Independently for each metric, draw independent standard normal Z0,…,Z4,D0,…,D4. Latent centers parsed from the prior reasoning are:

| Metric | u* | Base logit SD s | h1* | h2* | h3* | h4* |
| --- | --- | --- | --- | --- | --- | --- |
| cases | 0.285 | 0.553575 | 0.438596 | 0.34375 | 0.209524 | 0.120482 |
| deaths | 0.375 | 0.519173 | 0.413333 | 0.386364 | 0.348148 | 0.261364 |

```text
a = sqrt(5 × 0.15² + new_week_innovation_logit_sd²) = 0.3354101966
logit(U)  = logit(u*) + headline_center_shift + s Z0 + a D0
logit(Hk) = logit(hk*) + hazard_center_shift
            + 0.50 × (−0.50 Z0 + sqrt(1−0.50²) Zk) + a Dk
R0 = U
Lk = R(k−1) × Hk
Rk = R(k−1) × (1−Hk), k = 1,…,4
```

Output quantities are U (`unreported_this_week`, 0), Lk (`late_report_fraction`, +k), and Rk (`still_unreported_fraction`, +k). Every path has `(1−U) + L1 + L2 + L3 + L4 + R4 = 1` and `Rk = U − sum(L1,…,Lk)`. All mass is conditional on eventual reporting: repeating each path's strictly positive H4 after +4 would make the remaining tail `R4(1−H4)^n` tend to zero. Thus R4 is very late reporting, never permanent nonreporting; no detailed schedule beyond +4 is claimed.

Named judgments and computational choices

| Parameter | Value and basis |
| --- | --- |
| u, headline_logit_sd, hazards | Latent table above, inherited unvalidated judgments. Higher initial death missingness and a lower first hazard allow retrospective attribution; decreasing hazards allow a long tail. No numerical delay is estimated from cumulative increments. |
| headline_center_shift, hazard_center_shift | 0, 0: new flows do not identify a directional delay update. |
| hazard_logit_sd, shared_severity_loading | 0.50, 0.50: inherited conditional-hazard uncertainty and negative association between initial completeness and slow recovery via Z0. Dependence is assumed, not measured. |
| inherited_innovation_count, inherited_innovation_logit_sd | 5, 0.15: exactly the full innovation variance in the mounted 3 November prior. |
| new_week_innovation_logit_sd | 0: hold the prior uncertainty distribution fixed across weeks absent linked delay data; do not infer a penalty from missing feed days. |
| sensitivity_extra_week_logit_sd | 0.15: test continued variance accumulation as a sensitivity only. |
| within_week_timing | Implicit week-average probabilities; no estimated daily occurrence profile. |
| cross_metric_dependence | Independent simulations; no joint case/death probability or case-fatality ratio is inferred. |
| uncertainty_target | Population-probability scenario uncertainty, not finite-cohort binomial variation. Unknown N precludes a justified sampling layer; intervals are not empirical coverage guarantees. |
| draws, seeds, antithetic | 200,000 paths per metric; 20261110 cases, 20261111 deaths; 100,000 independent 10-normal vectors each paired with its negative. |
| quantile_method, rounding_digits | Linear interpolation at (n−1)p for p=0.05,0.10,…,0.95; 3 decimals. loX/hiX are percentiles 50−X/2 and 50+X/2. |
| week_days, count_context_assumption | 7; stable local eventual incidence and delays, used only to scale six days of report flow to one illustrative week. |
| tail_extension | Positive H4 repeated beyond four weeks solely to show eventual completeness. |
| sensitivity_draws | 40,000 paths per scenario and metric, same seeds and antithetic method. |
| slow_headline_odds_multiplier, slow_hazard_odds_multiplier | 2, 0.5: structural slower-reporting stress. |
| fast_headline_odds_multiplier, fast_hazard_odds_multiplier | 0.5, 2: structural faster-reporting stress. |
| path_tolerance, median_tolerance, rounding_allowance | 1e−12; 0.035 absolute cohort fraction plus 0.003 rounding allowance for marginal-median checks. Inherited validation convention; no estimates adjusted to pass. |

The same-week completeness assumption may be optimistic for symptom-onset cohorts. Although deaths initially have more missingness and slower first-week recovery, their inherited later hazards exceed those of cases, producing a slightly smaller death tail at +4. That crossover is unverified, not evidence that death attribution is generally quicker. Sensitivities expose substantial dependence on the chosen delay regime.

Results

Brackets are central 90% intervals; the CSV also contains all central 10%,20%,…,80% intervals.

| Metric | Unreported at 0 | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
| --- | --- | --- | --- | --- | --- | --- |
| cases | 0.285 [0.122, 0.535] | 0.118 [0.051, 0.235] | 0.050 [0.017, 0.122] | 0.020 [0.006, 0.056] | 0.009 [0.002, 0.027] | 0.066 [0.015, 0.201] |
| deaths | 0.375 [0.178, 0.624] | 0.146 [0.068, 0.274] | 0.078 [0.029, 0.170] | 0.042 [0.013, 0.105] | 0.020 [0.005, 0.058] | 0.058 [0.012, 0.179] |

| Metric | Still missing +1 | Still missing +2 | Still missing +3 | Still missing +4 | Initial missing recovered by +2 | By +4 |
| --- | --- | --- | --- | --- | --- | --- |
| cases | 0.155 | 0.099 | 0.076 | 0.066 | 0.644 | 0.763 |
| deaths | 0.214 | 0.127 | 0.080 | 0.058 | 0.653 | 0.843 |

Recovered shares are medians of the joint-path quantity `1−Rk/U`, not ratios of marginal medians. Marginal quantiles generally do not add; conservation holds on paths.

Implied counts for context

For an eventual cohort of size N, counts are `N×U`, `N×Lk`, `N×Rk`; interval endpoints scale by the same N. N is not observed. For illustration only, stable incidence and reporting delay would make weekly reported flow comparable to eventual occurrence flow. The following scales use recent six-day reports times `7/6`, without interpreting mixed-cohort reports as contemporaneous cohort reports or dividing them by `1−U`.

Illustrative cases N: `(388/6)×7 = 452.667`, -4.1% relative to the last complete reporting week's 472. All inputs are differences of the reference cumulative series.

Illustrative deaths N: `(197/6)×7 = 229.833`, -3.8% relative to the last complete reporting week's 239. All inputs are differences of the reference cumulative series.

| Metric | Illustrative N | Initially missing | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cases | 452.667 | 129.0 | 53.4 | 22.8 | 8.9 | 4.0 | 29.9 |
| deaths | 229.833 | 86.2 | 33.6 | 17.9 | 9.6 | 4.6 | 13.2 |

These are conditional count illustrations, not measured missing counts or a four-week count forecast. Uncertainty in N is omitted. Using the last complete reporting week as the scale instead changes all illustrated counts proportionally and leaves every forecast fraction unchanged. Cumulative outbreak anchors are not cohort denominators.

Sensitivity analyses, not weighted into the primary distribution

| Scenario | Metric | Unreported median [90%] | After +4 median [90%] |
| --- | --- | --- | --- |
| extra_week_shock | cases | 0.285 [0.118, 0.543] | 0.065 [0.014, 0.201] |
| extra_week_shock | deaths | 0.375 [0.173, 0.632] | 0.057 [0.012, 0.180] |
| slower_reporting | cases | 0.444 [0.217, 0.697] | 0.194 [0.063, 0.406] |
| slower_reporting | deaths | 0.545 [0.302, 0.769] | 0.187 [0.062, 0.387] |
| faster_reporting | cases | 0.166 [0.065, 0.365] | 0.014 [0.002, 0.066] |
| faster_reporting | deaths | 0.231 [0.097, 0.455] | 0.011 [0.001, 0.053] |

The extra-week scenario tests the prior practice of adding another unobserved innovation. Fast/slow stresses multiply the initial-missingness odds and all conditional arrival-hazard odds by the named factors, preserving conservation and dependence. Their large differences show that current aggregate data cannot choose a delay distribution. Main uncertainties are missing cohort linkage, time variation in reporting, the unobserved Sunday endpoint, within-week timing, retrospective death attribution and the long-delay tail.

Validation

The code checks 18 unique rows (nine per metric), the exact requested header, DRC country, anchor/week/horizon dates, Sunday horizons, three-decimal fractions in [0,1], ordered nested intervals, and residuals non-increasing and bounded by initial missingness at all 19 quantiles, before and after rounding. Every primary and sensitivity path satisfies both accounting identities. The validator regenerates and compares all 342 fraction cells.

| Metric | Maximum path identity error | Maximum marginal-median identity error |
| --- | --- | --- |
| cases | 2.22e-16 | 0.02201 |
| deaths | 2.22e-16 | 0.03210 |

The small marginal-median discrepancies arise from nonlinear quantities with different marginal rankings. No path loses mass, and no quantiles were independently edited to force accounting equality. This is a reporting-delay/backfill nowcast conditional on eventual reporting; the data cannot score the prior cohort's actual backfill or resolve never-reported events.
