# DRC eventual-confirmation underreporting nowcast — 6 October 2026

The estimate is **52.7% of cases and 36.2% of deaths never reported as confirmed** (medians). The corresponding factors are **2.11 (central 90% interval 1.22–5.80)** for cases and **1.57 (1.10–4.18)** for deaths. These are elicited, model-based uncertainty distributions; the available counts do not identify absolute completeness.

## Target, cutoff, inputs, and anchor

`run-context.json` sets `forecast_date=2026-10-06` and the frozen issue time to `2026-10-06T14:39:38Z`; `bundle-metadata.json` gives the same availability cutoff. Only DRC is estimated. The target is eventual confirmation among all true symptomatic BDBV cases with onset through the anchor, and among all true BDBV deaths occurring through the anchor, including people never assessed by surveillance. Cases that eventually die after the anchor are cases in scope, but their later deaths are not deaths in scope. Pending notifications are eventual reports, not permanent losses. There are no forecast horizons.

The authoritative numerical source is `data/processed/DRC_numerical_data_daily.csv`. The latest eligible date with either confirmed cumulative series is **2026-10-02**; both metrics have observations that day: **8,442 cases and 4,080 deaths**. Thus the reported confirmed CFR is `4,080 / 8,442 = 0.483297797`, or **48.33%**. No web case/death figure enters the calculation. The four days between anchor and run date do not receive extrapolated counts or an underreporting penalty.

The same CSV gives 2,213 recoveries and a suspected-case isolation stock of 846 at the anchor: `846 / 8,442 = 10.02%`. The residual `8,442 − 4,080 − 2,213 = 2,149` is **not** a reliable count of currently unresolved outcomes: recovery notification may be incomplete. Likewise, `4,080 / (4,080 + 2,213) = 64.83%` is not substituted for a completed-cohort CFR. The latest suspected-case, suspected-death and under-investigation entries are stale and not stable cumulative series; none is used as a count of never-confirmed true events.

The metadata file `data/processed/DRC_numerical_data_daily_metadata.json` records source harmonization. In its 1 October conflict, parser values of 4 cases and 2 deaths disagree with the retained series totals of 8,376 and 4,042; these are not alternate national totals to average. Its listed GitHub latest values agree with the anchor. Its July `checked_at` timestamp predates later rows and is stale provenance, not a publication cutoff. Frozen-bundle eligibility is taken from the runtime contract. Historical parser conflicts add caution, not a permanent-loss correction. All current-outbreak numerical observations in this note come from these repository files, including the prior-anchor comparisons below.

## Permitted external context

The following sources were consulted through bounded public-health search extracts on **2026-10-06**, restricted to material published before issue time. Only the findings stated here are used; operational biological and clinical material and web current-outbreak case/death figures are excluded.

1. [WHO Disease Outbreak News DON602, published 16 May 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON602): historical Bundibugyo reported CFRs of approximately **30–50%**. These are imperfect reported-population benchmarks, not measurements of true CFR for the present outbreak.
2. [WHO DON617, published 10 September 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON617): access restrictions and displacement impede surveillance and contact tracing; strengthened surveillance and reconciliation also contribute to reported growth. These findings support uncertainty about missed events and warn against treating backlog clearance as new transmission or permanent loss.
3. **New since the mounted prior:** [WHO AFRO, “Surveillance strengthens the Ebola response in the Democratic Republic of the Congo,” published 30 September 2026](https://afro.who.int/countries/democratic-republic-of-congo/news/surveillance-strengthens-ebola-response-democratic-republic-congo): community surveillance has expanded, while hesitancy to report illness and trust barriers persist. This is mixed directional evidence and contains no identified estimate of eventual reporting completeness. Its dated snapshot is not substituted for the repository anchor; its case/death figures were excluded, so no competing web numerical series is fitted.
4. [Atkins et al., “Under-reporting and case fatality estimates for emerging epidemics,” BMJ, published 16 March 2015](https://www.bmj.com/content/350/bmj.h1115): population CFR estimation must distinguish incomplete outcomes, notification timing, and severity-dependent ascertainment. This supplies the methodological rationale for nuisance timing and maturation scenarios rather than a numerical parameter estimate.

No new direct, anchor-matched capture-recapture estimate or ascertainment study was identified in this bounded search. No serosurvey-derived infection denominator is substituted for the symptomatic-case target.

## Signals and their quantitative role

| Signal | Available evidence and arithmetic | Effect on the estimate |
|---|---|---|
| Observed versus expected CFR | 48.33% observed versus historical 30–50%; central relative capture before maturation is `0.40 / 0.483297797 = 0.827648`. | At the central benchmark, case reporting is about 17% lower than death reporting before maturation. This is relative, not absolute, evidence and does not prove missed mild cases. |
| Recent cases and incomplete fatal outcomes | Recent confirmed increments are `8,442−7,989=453` over 7 days, `8,442−7,614=828` over 14 days, and `8,442−7,113=1,329` over 21 days. Shares are 0.053660, 0.098081, and 0.157427. | Proxy maturation scenarios give a central multiplier of `1−0.5×0.098081=0.950959`; later fatal outcomes are never counted as already-occurring deaths. No pending-report count is added. |
| Community deaths and unsafe burials | No relevant numerator or denominator in the frozen DRC series. | Direction could be substantial missed deaths, but magnitude is unidentified. Retain a broad death-reporting prior; assign no fabricated percentage or separate additive penalty. |
| Contact-follow-up gaps | Qualitative access and tracing barriers; no repository contact-follow-up numerator/denominator. | Supports uncertainty in case capture. Quantitative gap unavailable; not equated with an infection or reporting probability. |
| Suspected cases never confirmed | Isolation stock 846, but no linked final classifications or eventual-confirmation history. | No numerical correction. Suspected people may be noncases or eventually reported; a stock is not a permanent-loss flow. |
| Care-seeking, distrust, mild cases | Recent WHO trust barriers; severity-dependent selection is plausible. | Supports lower central case capture than death capture; no measured mild-case fraction or numerical effect is asserted. |
| Abscondments, insecurity, displacement and access | Abscondment counts unavailable; qualitative access restrictions and new community engagement evidence. | Opposing directions preclude a measured change in completeness; uncertainty retained. |
| Harmonization and notification timing | Metadata conflicts and WHO reconciliation warning. | Use the retained series; introduce relative timing uncertainty, not a permanent-gap count. |

These signals are not independent measurements. They inform one joint scenario distribution, whose case and death marginals supply the CSV. No qualitative risk is counted repeatedly as an extra multiplicative loss.

## Reproducible distribution and named judgments

Code: [`reasoning/code/underreporting_nowcast_2026-10-06.py`](code/underreporting_nowcast_2026-10-06.py). Full numerical audit, input SHA-256, runtime, all parameters, unrounded quantiles, and sensitivities: [`reasoning/code/2026-10-06_underreporting-audit.json`](code/2026-10-06_underreporting-audit.json). From the repository root run:

```text
python reasoning/code/underreporting_nowcast_2026-10-06.py
```

The standard-library-only code reads the source, selects anchors independently for each metric, computes recency fractions, and integrates the following distribution analytically. A rerun writes the next unused `_vN` CSV/audit suffix and reports the corresponding reasoning path; it preserves existing artifacts. This note documents the initial run.

Let `R_D` and `R_C` be eventual death and case reporting rates, `O=D_reported/C_reported`, `F` true eventual fatality among onset-defined cases, `M` the fraction of those fatal outcomes that have occurred by the anchor, and `H` the fraction of eventual death notifications already received divided by the corresponding fraction for case notifications. Under the explicitly approximate assumptions that reporting rates are sufficiently stable over the contributing cohorts and report-date recency represents onset recency,

```text
O ≈ F × M × H × R_D / R_C
R_C = K × R_D,    K = F × M × H / O.
```

`H` is timing only; it is not part of either permanent reporting rate. Separate fractions underlying `H` are not identified, and this task does not estimate their counts or report a late-reporting forecast. `M` handles events not yet occurring, rather than reports not yet arriving. This approximation cannot recover onset cohorts from aggregate notifications and remains a major limitation.

All judgment calls appear in the code's `PARAMETERS`:

| Parameter | Values and weights | Basis and interpretation |
|---|---|---|
| `death_reporting_prior_median` | 0.64 | Retained from the mounted prior: an absolute elicitation allowing material missed deaths, not a measured completeness rate. New evidence does not warrant moving it. |
| `death_reporting_logit_sd` | 1.05 | `logit(R_D) ~ Normal(logit(0.64), 1.05²)` before feasibility conditioning. Broad uncertainty approximately spans 24–91% reporting; counts cannot identify its scale. |
| `true_cfr_scenarios` | 0.25, 0.30, 0.40, 0.50, 0.55 with weights 0.05, 0.20, 0.50, 0.20, 0.05 | WHO's 30–50% history motivates the centre. Outer scenarios and elicited weights allow imperfect transfer and historical ascertainment bias. They are not an empirical CFR confidence interval. |
| `recency_window_days` | 7, 14, 21 days with weights 0.25, 0.50, 0.25 | Broad aggregate recency proxies; not a fitted onset-to-death distribution. Each fraction is computed from repository counts. |
| `recent_outcome_unrealized_share` | 0.25, 0.50, 0.75 with weights 0.25, 0.50, 0.25 | Unknown proportion of eventual fatal outcomes not yet realized among recent cases; `M=1−u×recent_share`. Older fatal outcomes assumed realized. Gives scenario range 0.881930–0.986585. |
| `relative_notification_fraction` | 0.85, 1, 1/0.85 with weights 0.20, 0.60, 0.20 | Symmetric reciprocal timing scenarios, centred on equal notification fractions. No line list supports an empirical estimate; ±approximately 15–18% ratio discrepancy prevents forcing timing differences into permanent ascertainment. |
| Independence and feasibility | Independent elicited inputs before conditioning on `0<R_C≤1` | A simplifying prior, not independence inferred from data. Shared `R_D` gives correlated case/death completeness. No assumption requires deaths to have higher reporting in every scenario. |
| Numerical integration | 70 bisection iterations for each quantile | Deterministic integration accuracy; no simulation seed or Monte Carlo sampling error. |

At the central inputs, `R_C = 0.64 × 0.40 × 0.950959 × 1 / 0.483297797 = 0.503718` (approximately). The mixture median differs because it integrates nonlinear transformations, all CFR scenarios, and feasibility. In particular, replacing uncertain CFR by its midpoint is not equivalent to taking the marginal median.

For complete traceability, let `G` denote the stated logit-normal death-prior CDF and let component `j` have weight `w_j` and multiplier `k_j`. Define `G(x)=0` for `x≤0` and `G(x)=1` for `x≥1`. Then:

```text
Z = Σ_j w_j G(min(1,1/k_j)) = 0.9920525925
P(R_C ≤ x | feasible) = Σ_j w_j G(min(x/k_j,1,1/k_j)) / Z
P(R_D ≤ x | feasible) = Σ_j w_j G(min(x,1,1/k_j)) / Z
```

There are 135 weighted components. Approximately 0.795% of prior mass is incompatible with reporting probabilities and is conditioned out, not clipped to one. This changes death reporting's median slightly from the input 0.640 to about 0.638. The relation holds for each feasible component; a ratio of marginal medians need not reproduce the median true CFR.

## Quantiles, totals for context, and sensitivity

For each metric the code solves its single marginal CDF at probabilities 0.05, 0.10, …, 0.95. `loX` has probability `(50−X/2)/100`; `hiX` has `(50+X/2)/100`. From the same unrounded reporting quantiles `Q_R`, it calculates **`Q_U(p)=1−Q_R(1−p)`** and **`Q_factor(p)=1/Q_R(1−p)`**, then prints rates to three decimals and factors to two. Thus medians and every bound are coherent; all 114 numeric cells are generated by the code, not manually selected.

Applying permanent-gap factors mechanically to the displayed notifications gives case equivalents **17,831** (90% interval **10,313–48,954**) and death equivalents **6,399** (**4,501–17,040**). These are `anchor / reporting_rate` transforms, not estimates of complete event-time totals. Actual totals through the anchor also require eventual notifications of already-occurring events still pending at issue time, which are outside this task. No future deaths or future cases are added.

Sensitivity runs use the same integration and are saved in the audit:

| Assumption | Median case factor | Median death factor |
|---|---:|---:|
| Main model | 2.11 | 1.57 |
| Equal notification fractions (`H=1`) | 2.10 | 1.56 |
| Fully mature outcomes and equal notification fractions (`M=H=1`) | 1.99 | 1.57 |
| Absolute death prior median 0.50 | 2.67 | 2.00 |
| Absolute death prior median 0.80 | 1.70 | 1.26 |

The absolute death-reporting assumption is a dominant uncertainty. Neither the CFR nor contact/suspected stocks resolve it. Broad intervals are uncertainty about ascertainment under these scenarios, not frequentist confidence intervals or guarantees against structural misspecification. Important unmodelled risks include prolonged outcome/reporting delays beyond the recency proxies, time-varying or geographically heterogeneous ascertainment, a true CFR outside the scenario support, and incomplete visibility of mild illness and community deaths.

## Mounted prior comparison

The newest mounted reasoning is `reasoning/2026-09-29_underreporting-full.md`; its CSV is `prior_forecasts/underreporting/2026-09-29_full.csv`. Referenced prior code was not mounted, so comparison uses its documented method and actual CSV. Its 26 September anchor was 8,067 cases and 3,901 deaths, also present in the current reference series. The new anchor adds **375 cases and 179 deaths over six days**, with reported CFR changing from **48.3575% to 48.3298%**. Isolation rises from 773 to 846. These observations do not reveal events that remain permanently missed; the earlier underreporting distribution cannot be scored against the reported increments, and late additions are not validation failures.

The prior median factors were **1.89 (1.17–5.61)** for cases and **1.56 (1.10–4.16)** for deaths. It used a fixed 40% comparator to set the case median and separate marginal logit-normal distributions. This run retains the absolute death prior, adds uncertain CFR, maturation and relative-notification scenarios, and derives linked case/death marginals. The new WHO community-surveillance account contains both improvement and persistent barriers; it prompts no arbitrary upward or downward shift in the death prior and no narrowing of uncertainty. Most of the case-factor change is a method change, not the essentially unchanged CFR or demonstrated deterioration in surveillance. The two estimates remain well within one another's broad uncertainty intervals.

## Output and self-check

CSV: [`forecasts/underreporting/2026-10-06_full.csv`](../forecasts/underreporting/2026-10-06_full.csv).

Additional read-only reconstruction: [`reasoning/code/validate_underreporting_2026-10-06.py`](code/validate_underreporting_2026-10-06.py), run as `python reasoning/code/validate_underreporting_2026-10-06.py`, independently rereads the source and reproduces every serialized numeric cell with the saved model.

The generation script reads back the serialized CSV and **passes** checks for: exact requested header with no horizon fields; six unique metric×quantity rows; DRC and runtime/anchor dates; all reporting rates in `(0,1]`, all underreporting rates in `[0,1)`, all factors at least one; ascending interval order; agreement of every cell with the unrounded method; and complement/reciprocal transforms at the median and all swapped bounds within display rounding. Reciprocal checks propagate the three-decimal rate rounding interval rather than requiring reciprocals of rounded rates to agree exactly. The audit preserves these results. Cases have lower median capture because the central true-CFR and maturation assumptions imply preferential observation of fatal disease; substantial missed-death uncertainty remains independently represented in the absolute prior. All numerical outbreak inputs trace to the repository, all external inputs above have URLs and publication/access dates, and all model judgments are named in the saved code.
