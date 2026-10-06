# DRC reporting-delay / backfill nowcast — 2026-10-06

This estimates reporting fractions among **eventually reported confirmed** cases with symptom onset, and deaths with date of death, during **28 September–4 October 2026**. Never-reported events are excluded, including from the beyond-four-week tail. This is an explicitly prior-informed scenario distribution: aggregate cumulative reports do not identify an occurrence-to-report delay distribution.

## Frame and reproducibility

Forecast date **2026-10-06**, information cutoff **2026-10-06T14:39:38Z**, from `run-context.json`. The counts-only bundle was available at this shared issue time according to `bundle-metadata.json`. Only DRC rows dated on or before the cutoff are used. Individual source publication timestamps cannot be verified from the series; availability is taken from the frozen pipeline contract.

Latest Sunday: **2026-10-04**. Anchor: **2026-10-02**, **8,442 cumulative confirmed cases**, **4,080 cumulative confirmed deaths**; both metrics are present that day in `data/processed/DRC_numerical_data_daily.csv`. Horizon 0 measures status at the target Sunday, two days after the anchor. The +1/+2/+3/+4 reporting weeks end **11/18/25 October and 1 November 2026**, respectively. The two unavailable feed days are not assumed to contain zero reports, nor automatically converted into 2/7 missing cohort members.

CSV: [2026-10-06_full.csv](../forecasts/future_underreporting/2026-10-06_full.csv). Code: [build_future_underreporting_2026-10-06.py](code/build_future_underreporting_2026-10-06.py). Audit: [2026-10-06_future-underreporting-audit.json](2026-10-06_future-underreporting-audit.json), containing unrounded quantiles, input/code/output SHA-256 hashes, evidence arithmetic, parameters, sensitivity results and path checks. Run from repository root:

```sh
python3 reasoning/code/build_future_underreporting_2026-10-06.py
python3 reasoning/code/build_future_underreporting_2026-10-06.py --validate-only forecasts/future_underreporting/2026-10-06_full.csv
```

Generation writes the next free CSV/Markdown/audit suffix as a group; validation recomputes all cells without writing. Python standard library only; no web or changing inputs are fetched by the code. All 342 numerical forecast cells are computed from simulated paths, not manually assigned.

## Sources and safe scope

All current-outbreak counts below are computed from the reference CSV. Source metadata and the prior are used only as noted:

1. `data/processed/DRC_numerical_data_daily.csv`, frozen through 2 October, accessed 6 October 2026. Its cumulative confirmed columns supply every observed case/death count and every difference below.
2. `data/processed/DRC_numerical_data_daily_metadata.json`, accessed 6 October. Local provenance points to the [INRB-UMIE case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv), [death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), and [INSP sitrep 141, labelled 1 October 2026](https://insp.cd/sitrep-n141-mve-bdbv-01-10-2026/). These are locally recorded provenance URLs, not fetched outbreak inputs. The metadata `checked_at` remains 17 July despite later records; it is not a valid publication-time audit. Its latest metric summaries agree with the reference anchor.
3. `data/processed/outdated_INSP_reports.csv`, accessed 6 October. It indexes superseded reports, including the 1 October document replaced on **4 October at 14:35:43Z**. It contains no before/after numeric tables or cohort allocation. Replacement is evidence of reconciliation, not a measurable backlog release.
4. Newest mounted prior: [29 September reasoning](2026-09-29_future-underreporting-full.md) and `prior_forecasts/future_underreporting/2026-09-29_full.csv`, issued 29 September for the week ending 27 September. Its code, audit and earlier vintages are not mounted. The documented latent model is recovered from its parameter table; no earlier file is assumed available.

Web research was restricted to population-surveillance statistical methods. Both publications predate the cutoff and were accessed on **6 October 2026**:

- McGough et al., **6 April 2020**, [Nowcasting by Bayesian Smoothing](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735), abstract and reporting-triangle section: organize eventual reports by occurrence week and reporting delay; recent occurrence rows are right-truncated. This motivates a joint delay distribution and sensitivity to changing delays. We do not fit NobBS without those data, or import its disease-specific delay estimates.
- Bastos et al., online **10 July 2019**, issue **30 September 2019**, [A modelling approach for correcting reporting delays in disease surveillance data](https://pubmed.ncbi.nlm.nih.gov/31292995/), population-surveillance abstract and reporting-triangle figure caption: delayed reporting can be modelled with explicit uncertainty. This is methodological context, not numerical evidence about this outbreak.

No web outbreak figures, current access/security claims, biological procedures or clinical instructions enter the analysis. No web numerical delay parameter is used; all delay parameter values below are judgments or the documented prior's judgments.

## Evidence arithmetic and interpretation

Sunday-ended report-date additions (not onset/death cohorts):

| Week ending | Cases | Deaths |
|---|---:|---:|
| 2026-08-30 | 516 | 270 |
| 2026-09-06 | 586 | 276 |
| 2026-09-13 | 572 | 284 |
| 2026-09-20 | 475 | 222 |
| 2026-09-27 | 383 | 192 |

The latest complete report week is `8,116 − 7,733 = 383` cases and `3,924 − 3,732 = 192` deaths. The current five-day observation is `8,442 − 8,116 = 326` cases and `4,080 − 3,924 = 156` deaths. Daily additions during 28 September–2 October are **55, 53, 76, 76, 66 cases** and **30, 28, 36, 24, 38 deaths**. Their largest-day/mean ratios are **1.166** and **1.218**, with no obvious one-day dump in these five observations.

Mechanical seven-day flow equivalents are `326 × 7/5 = 456.4` and `156 × 7/5 = 218.4`, **119.2%** and **113.8%** of the previous full week's flow. Thus the smaller raw latest total is confounded by the missing weekend: it does not establish a further incidence decline or a larger delay. The rate increase could reflect changing occurrence, catch-up, or ascertainment; it does not select among them.

Historical batching-compatible spike: 22 July adds `2,905 − 2,536 = 369` cases and `1,269 − 1,033 = 236` deaths. The week ending 26 July adds `3,262 − 2,423 = 839` and `1,437 − 967 = 470`, so that day represents **44.0% / 50.2%** of the respective week. This supports retaining a possible long tail, but cannot establish the spike's actual age or how much was backlog. Routine daily additions do not establish rapid reporting from onset.

There are no negative cumulative steps and no missing confirmed-case or confirmed-death fields in the current reference rows. The prior reasoning described a missing 16 September death field; the present file contains **3,605**, between **3,577** and **3,639**, yielding increments **28** and **34** rather than the prior's combined **62**. That earlier missing-field statement is not propagated. Without its raw CSV vintage, we cannot distinguish a filled field from an earlier description error; this is not an occurrence-cohort revision.

Metadata disagreements are recorded, never substituted for the reference. On 1 October the parser has values **4 cases / 2 deaths**, versus retained cumulative **8,376 / 4,042**; the scale/field discrepancy prevents treating these as competing cumulative outbreak estimates or a negative revision. The locally recorded 8 August conflict is alternate **4,209 / 1,916** versus reference **4,294 / 1,960** (differences **85 / 44**), and 25 August alternate deaths **2,755** versus reference **2,744** (difference **11**). These cannot be converted into dated cohort backfill. No externally fetched outbreak count is used.

The permitted inputs contain no onset curve, death-date curve, incomplete-epi-week flag, paired occurrence/report dates, dated backlog inventory, or numerical revision triangle. They also do not quantify surveillance scale-up, confirmation/reporting throughput, or current access/security delays. Therefore neither the magnitude of occurrence right-truncation nor the fast versus persistent tail is identified. Other aggregate surveillance-stock columns are not used as delay denominators.

## Prior forecast comparison and changes

The previous forecast was anchored on 26 September and concerned 21–27 September occurrences. Its anchor agrees with the present series:

- cases: 26 September 8,067; 27 September 8,116; newly available Sunday +49; next five reporting days +326; total since the prior anchor +375.
- deaths: 26 September 3,901; 27 September 3,924; newly available Sunday +23; next five reporting days +156; total since the prior anchor +179.

The prior's partial reporting week of **334 cases / 169 deaths** therefore completes to **383 / 192**. The prior +1 late medians were **0.120 cases / 0.148 deaths**; its +1 residual medians were **0.157 / 0.216**. Neither can be scored: subsequent totals mix multiple occurrence cohorts, the prior cohort's eventual denominator is unknown, and the +1 Sunday endpoint is itself absent. Assigning the new **326 / 156** reports to that cohort would be unjustified. The prior forecast remains unvalidated, not confirmed by this comparison.

No directional change in delay is identified. We retain the prior's *latent* headline centers, hazard centers and uncertainty, then add one week's modest, zero-mean process uncertainty. We do **not** reconstruct hazards from its marginal late medians, since quantiles do not add and doing so would create artificial weekly drift. Changes are the updated evidence and cohort, explicit new-week uncertainty, correction of the missing-field claim, source-conflict assessment, and a slower-reporting sensitivity. No repeated 1.5-fold inflation of the prior's already widened intervals is applied.

## Joint distribution and named judgments

`U` is the share still unreported at the end of the occurrence week. `Hk` is the conditional chance that a member still unreported at the previous boundary is reported in week +k. These are week-averaged population reporting fractions, not individual biological durations. No case-onset-to-death interval is included in death delays.

Prior latent values, read by code from the prior Markdown table (six-decimal precision available there):

| Metric | u* | headline logit SD | h*1 | h*2 | h*3 | h*4 |
|---|---:|---:|---:|---:|---:|---:|
| cases | 0.285000 | 0.553575 | 0.438596 | 0.343750 | 0.209524 | 0.120482 |
| deaths | 0.375000 | 0.519173 | 0.413333 | 0.386364 | 0.348148 | 0.261364 |

For independent standard normals `Z0..Z4, D0..D4`:

```text
logit(U)  = logit(u*) + headline_center_shift + s Z0 + 0.15 D0
logit(Hk) = logit(h*k) + hazard_center_shift
            + 0.50 [−0.50 Z0 + sqrt(1−0.50²) Zk] + 0.15 Dk
R0 = U
Lk = R(k−1) Hk
Rk = R(k−1) (1−Hk)
```

`unreported_this_week = U`; `late_report_fraction(+k) = Lk`; `still_unreported_fraction(+k) = Rk`. Thus every path has `U = sum(L1..L4) + R4` and `Rk = U − sum(L1..Lk)`. For mathematical completion after +4, repeat each sampled positive H4 indefinitely: residual mass tends to zero. All terminal tail members are eventually reported; the post-+4 schedule is otherwise unspecified.

| Named parameter / choice | Value and justification |
|---|---|
| `headline_center_shift`, `hazard_center_shift` | 0, 0: report-date totals do not identify a directional delay change. Centers retain an unvalidated weak prior, not a current-data likelihood. |
| Prior `u`, `sd`, `hazards` | Table above. Greater initial death backfill is a judgment about retrospective attribution. Early catch-up dominates but smaller conditional hazards among persistent late reports allow a long tail. These are not empirically estimated here. |
| `hazard_logit_sd` | 0.50, retained from the prior; broad hazard uncertainty. |
| `shared_severity_loading` | 0.50, retained judgment: more initial missingness tends to coincide with slower catch-up. Additional D shocks are independent. |
| `new_week_headline_logit_sd`, `new_week_hazard_logit_sd` | 0.15 each: modest one-week process variation, independently added to headline and each hazard. A 90% new-week odds multiplier spans about 0.78–1.28. This is judgment, not a measured deterioration or an adjustment of 2/7 for the publication gap. |
| Within-week timing | Absorbed into U and Hk as week-averaged distributions. No observed onset-day profile or weekday effect is available to estimate separately. |
| Cross-metric dependence | Separate simulations. No paired case/death total or cross-metric risk is estimated. |
| `draws`, seeds | 200,000 paths per metric: 100,000 independent normal vectors plus their negatives; seeds 20261006 cases and 20261007 deaths. Antithetic sampling stabilizes the central quantiles. |
| Quantiles | Sorted-sample linear interpolation at index `(n−1)p`; p = 0.05, 0.10, …, 0.95. `loX`/`hiX` are p = `(50∓X/2)/100`. Output rounds to three decimals. |
| `scale_days` | 7; solely for illustrative count scaling of five observed report days. |
| `sensitivity_draws` | 40,000 antithetic paths each, same seeds. Alternatives: zero new-week shocks; or headline odds ×2 and catch-up hazard odds ×0.5. |
| Check tolerances | 1e−12 for exact path identities; 0.03 maximum absolute median accounting difference. Tolerances do not alter quantiles. |

No incidence likelihood, permanent underreporting factor or finite-cohort binomial noise is applied. Cohort size is unidentified; intervals describe uncertainty in population fractions under the specified scenario model, not validated frequentist coverage or a fitted posterior. The case tail can exceed the death tail after +4 despite greater initial death missingness, because the inherited conditional hazards differ; no unobserved tail ordering is forced.

## Results, count context, and sensitivity

Fractions of the eventually reported occurrence cohort; brackets are central 90% intervals:

| Metric | Missing at week-end | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
|---|---|---|---|---|---|---|
| cases | 0.285 [0.134, 0.507] | 0.119 [0.061, 0.211] | 0.052 [0.020, 0.110] | 0.020 [0.007, 0.050] | 0.009 [0.003, 0.024] | 0.068 [0.017, 0.194] |
| deaths | 0.375 [0.198, 0.593] | 0.148 [0.081, 0.246] | 0.079 [0.035, 0.154] | 0.043 [0.016, 0.096] | 0.021 [0.006, 0.052] | 0.060 [0.014, 0.173] |

Median residuals after +1/+2/+3/+4 are **cases: 0.157/0.101/0.078/0.068; deaths: 0.216/0.130/0.083/0.060**. Median pathwise shares of initially missing reports recovered by +2 are **0.640 cases** and **0.649 deaths**. These are computed as `median(1−R2/U)`, not as a ratio of marginal medians.

The cohort denominators cannot be inferred from these cumulative data. For any eventual cohort size N, implied missing and late counts are `N×U`, `N×Lk`, and `N×Rk`. For scale context only, assume locally stationary occurrence and stable reporting, so the weekly report flow approximates eventual occurrence flow: `N_cases = 326×7/5 = 456.4`, `N_deaths = 156×7/5 = 218.4`. This assumption is questionable when flow is changing and does not fit or alter the fraction model. Do not divide current report increments by on-time completeness: reports include older cohorts.

Multiplying these fixed proxies by unrounded marginal fraction medians gives:

| Metric | Assumed N | Initially missing | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
|---|---:|---:|---:|---:|---:|---:|---:|
| cases | 456.4 | 130.1 | 54.4 | 23.5 | 9.3 | 4.2 | 31.1 |
| deaths | 218.4 | 81.9 | 32.3 | 17.4 | 9.4 | 4.5 | 13.1 |

These conditional count illustrations are not observed cohort counts or a four-week incidence forecast. Their marginal medians need not add.

Without new-week process noise, the main latent model reproduces the prior distribution up to simulation and documented parameter rounding; full sensitivity quantiles are in the audit. To expose reliance on potentially optimistic same-week completeness, the slower-reporting scenario multiplies initially-missing odds by 2 and each catch-up-hazard odds by 0.5 (logit shifts +ln2 and −ln2). These are explicit stress assumptions, not outbreak evidence:

- cases: slower-reporting headline 0.444, after-four-week residual 0.199.
- deaths: slower-reporting headline 0.545, after-four-week residual 0.193.

No probability weight is assigned to this stress scenario; the reported central intervals are conditional on the primary model and cannot encompass every unidentifiable structural alternative.

## Validation and uncertainty

The CSV contains exactly 18 rows, 9 per metric, the requested header, only DRC, correct horizons and Sunday dates, 19 ordered quantiles per row, and fractions within [0,1]. Every quantile of residual missingness decreases with horizon and is bounded by the corresponding headline quantile, including after rounding. Every underlying path satisfies both accounting identities; maximum error is **2.2e-16**.

Quantiles do not add. At +4 the unrounded median accounting discrepancies are **0.01658 cases** and **0.02404 deaths** of the cohort, below the predeclared 0.03 tolerance. Rounded late-plus-tail medians sum to **0.268 cases** versus headline **0.285**, and **0.351 deaths** versus **0.375**. These differences reflect nonlinear marginal summaries and are not mass lost from the joint model.

The dominant limitation is lack of occurrence-by-reporting-date data. Neither latest-point right-truncation, onset-to-report gaps, the age of any backlog, changing surveillance scale, nor death-attribution lag can be quantified. The two-day feed gap and source replacement reinforce uncertainty but are not measured delay durations. The retained same-week reporting assumptions may be optimistic when anchored to symptom onset; observed totals cannot resolve this. This is a reporting-delay nowcast conditional on eventual confirmed reporting, excluding permanent underreporting throughout.
