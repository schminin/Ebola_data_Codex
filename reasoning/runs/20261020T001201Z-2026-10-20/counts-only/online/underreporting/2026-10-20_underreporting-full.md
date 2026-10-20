# DRC eventual-confirmation underreporting nowcast — 20 October 2026

The median estimated shares **never reported as confirmed** are **52.5% of cases** and **36.3% of deaths**. Median permanent-gap factors (central 90% intervals) are **2.10 (1.22–5.78) for cases** and **1.57 (1.10–4.18) for deaths**. These are elicited scenario distributions informed by aggregate surveillance, not empirically identified estimates of absolute completeness.

## Target, cutoff and anchor

`run-context.json` fixes `forecast_date=2026-10-20` and issue time `2026-10-20T00:35:36Z`; `bundle-metadata.json` agrees. The latest eligible observation of either confirmed cumulative metric in [the reference series](../data/processed/DRC_numerical_data_daily.csv) is **2026-10-18**, with **9,552 confirmed cases** and **4,602 confirmed deaths**, both reported for that date. The apparent CFR is `4,602 / 9,552 = 0.481783920`, or **48.178%**. The frozen pipeline availability contract governs inclusion: the daily CSV has observation dates, not row-level publication timestamps. No event is extrapolated from the anchor to issue time.

The target is eventual confirmed reporting among all true symptomatic BDBV cases with onset through the anchor, and separately among all true BDBV deaths occurring through the anchor, in DRC. Untested and mild symptomatic cases are included; asymptomatic infections do not have a symptom-onset date and are not added. Future deaths of already-onset cases are outside the death target. Pending reports that eventually arrive are not permanent omissions. This is a present-state ascertainment nowcast with no horizons, regime forecast or spillover projection.

Other reference-series observations at the anchor are 2,550 recoveries and 937 suspected cases in isolation. The latter is `937/9,552=9.809%` of the confirmed tally but is not a denominator for underreporting. The residual `9,552−4,602−2,550=2,400` is not a linked unresolved-outcome cohort. Likewise `4,602/(4,602+2,550)=64.346%` is not a completed-cohort CFR: outcome reporting and linkage are incomplete. Neither enters the model. Latest other fields are 282 suspected cases and 14,673 under investigation on 5 August, and 91 suspected deaths on 11 July. Their nonmonotone histories and changing classification preclude treating the nominally cumulative fields as counts of true events permanently unconfirmed.

[Repository metadata](../data/processed/DRC_numerical_data_daily_metadata.json) attributes the anchor to the 18 October INSP fallback. Its underlying source summaries stop at 16 October with 9,415 confirmed cases and 4,536 confirmed deaths; these earlier values agree with that date in the CSV and do not replace the anchor. The metadata's `checked_at` is stale (17 July). Fallback parser values for 7 and 8 October are 4 cases and 2 deaths, whereas the authoritative CSV correctly retains missing confirmed observations for both dates; the parser values are not used as cumulative counts or evidence of missed cases. Suspected/investigation metadata summaries also end before the last nonmissing CSV values. These are harmonization cautions, not permanent-loss corrections. No other country series or outdated-count file supplies model inputs.

## External evidence and provenance

The following bounded searches and relevant epidemiological extracts were reviewed on 20 October. All cited publications precede the shared cutoff. Current-outbreak case/death observations and all recency calculations come exclusively from the repository. Web current-outbreak counts and numerical surveillance indicators were excluded; only historical CFR, methodological context, qualitative surveillance context and an existing broad magnitude assessment were used. No operational biological or clinical details are retained in the code or this note.

1. [historical_cfr](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON602) — published/issued 2026-05-16; accessed 2026-10-20. Historical reported BDBV CFR 30%-50% only.
2. [community_deaths](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON618) — published/issued 2026-09-25; accessed 2026-10-20. Qualitative community-death and access concern; no current numerical indicators used.
3. [community_surveillance](https://afro.who.int/countries/democratic-republic-of-congo/news/surveillance-strengthens-ebola-response-democratic-republic-congo) — published/issued 2026-09-30; accessed 2026-10-20. Surveillance improvement alongside distrust, access and resource barriers; qualitative only.
4. [contacts](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON619) — published/issued 2026-10-08; accessed 2026-10-20. Fluctuating contact follow-up below target; qualitative only.
5. [external_magnitude](https://www.cdc.gov/port-health/media/pdfs/2026/10/Title-42-Order-October-11.pdf) — published/issued 2026-10-11; accessed 2026-10-20. Section B overall magnitude assessment of two to four times reported; contextual comparison only.
6. [external_magnitude_publication](https://www.govinfo.gov/content/pkg/FR-2026-10-15/pdf/2026-21036.pdf) — published/issued 2026-10-15; accessed 2026-10-20. Federal Register publication of the October order; same assessment, not independent evidence.
7. [earlier_magnitude](https://www.cdc.gov/port-health/media/pdfs/2026/08/August-T42-Order_08.11.2026-signed.pdf) — published/issued 2026-08-11; accessed 2026-10-20. Same broad magnitude assessment already appeared in August; not evidence of new deterioration.
8. [cfr_method](https://www.bmj.com/content/350/bmj.h1115) — published/issued 2015-03-16; accessed 2026-10-20. Atkins et al.: CFR, severity selection and notification/outcome timing are distinct. No imported numerical estimates.

The CDC October order, published in the Federal Register after the prior issue, repeats an overall two-to-four-fold magnitude assessment. The same wording already appeared in August, so it is newly considered evidence in this run, not evidence of deterioration since 13 October. The assessment lacks a probability-interval definition, a death-specific estimate, and a distinction between permanent omission, delayed reporting and broader infection ascertainment. It supports considering substantial underascertainment, but is not a calibrated likelihood for this target. Its range lies within the model's broad case-factor interval. It receives zero quantitative likelihood weight, and the death prior is not reset to this range.

The WHO contact report and community-surveillance account were already available to the prior run. The bounded search did not establish a newer, target-matched direct completeness estimate or a representative denominator. A July detection-ceiling preprint was located, but its abstract fetch returned 403 and no result was incorporated. No overlapping independent case lists for capture-recapture, linked onset/outcome histories for deconvolution, or representative symptomatic-case survey are mounted. The missing information prevents identification of absolute reporting rates. Web snapshots were not treated as competing numerical series; the repository provenance discrepancies are identified above.

## Signals, arithmetic and combination

| Signal | Evidence and arithmetic | Direction and quantitative treatment |
|---|---|---|
| Apparent versus expected CFR | `4,602/9,552=0.481783920`; historical reported BDBV benchmark 30–50%. At the elicited 40% true fatality centre, `0.40 / observed_CFR = 0.830248`. | Before timing/maturation adjustment, case reporting is approximately 17% lower than death reporting at the centre. A genuinely high true CFR could also explain the observation; missed mild cases are not proven. |
| Recent cases and unrealized fatal outcomes | Seven-day: 9,552 − 9,066 = 486; share 0.050879, boundary 2026-10-11. Fourteen-day: 9,552 − 8,603 = 949; share 0.099351, boundary 2026-10-04. Twenty-one-day: 9,552 − 8,116 = 1,436; share 0.150335, boundary 2026-09-27. | Central maturity `M=1−0.5×recent_14_share=0.950325`; scenario range 0.887249–0.987280. Interpreting observed CFR after allowing for unrealized fatal outcomes modestly increases inferred case underreporting; future deaths are never added to the death target. |
| Community deaths and unsafe burials | WHO qualitative community-death concern; no repository community-death share or unsafe-burial numerator/denominator. | Potential missed deaths support a broad absolute death-reporting prior. Magnitude cannot be measured; no invented burial fraction or independent numerical penalty. An observed community death is already reported and is not automatically a missing death. |
| Contact-follow-up gaps | WHO describes fluctuating shortfalls; no repository denominator linked to eventual cases. | May lower case capture, but temporary missed visits are not permanent omission. No direct conversion of contact coverage into a case-reporting probability. |
| Suspected cases never confirmed | Isolation stock 937; stale suspected/investigation fields; no final linked outcomes. | Could contain noncases and cases awaiting eventual reports. Permanent-loss contribution unidentified; no stock is added to true cases or deaths. |
| Care seeking, distrust and mild illness | WHO describes community reluctance and access/resource constraints alongside surveillance improvement. No measured mild-case fraction. | Supports lower case visibility and broad uncertainty, already represented by the CFR relation and capture prior. No second multiplicative correction. |
| Insecurity, access and abscondments | Qualitative insecurity/access concern; no usable quantified abscondment evidence. | Potentially reduces both reporting rates. No calibrated change in cumulative permanent loss since the prior; no shift or narrowing. |
| Harmonization and timing | Missing reporting days and parser discrepancies; aggregate reports lack event dates. | Use reference counts. Relative notification fractions enter only as a nuisance in the CFR identity, not as another permanent-loss factor. |

These are correlated signals, not independent observations to multiply as separate penalties. They inform a single joint scenario model and one marginal reporting-rate distribution for each metric. Only CFR and recency are updated numerically. Both absolute death ascertainment and the transfer of historical reported CFR to true symptomatic CFR remain judgment-dependent.

## Reproducible model and named assumptions

Generator: [reasoning/code/underreporting_nowcast_2026-10-20.py](code/underreporting_nowcast_2026-10-20.py). Markdown template: [reasoning/code/underreporting_reasoning_2026-10-20.template.md](code/underreporting_reasoning_2026-10-20.template.md). The [audit](../reasoning/code/2026-10-20_underreporting-audit.json) records input hashes, parameters, sources, all scenarios, unrounded quantiles, prior reconstruction, sensitivities and validation. No output quantile is typed into the code.

Let `R_C` and `R_D` denote eventual case and death reporting probabilities, `F` true eventual fatality among symptomatic onset-defined cases, `M` the fraction of those eventual fatal outcomes that have occurred by the anchor, and `H` the already-notified fraction among eventual death reports divided by that among eventual case reports. Under approximately stable capture across contributing cohorts:

```text
O = observed cumulative confirmed deaths / observed cumulative confirmed cases
O ≈ F × M × H × R_D / R_C
K = F × M × H / O
R_C = K × R_D
M = 1 − u × (reported case increment over window / cumulative reported cases)
```

Report-date recency is only a proxy for onset recency. Older fatal outcomes are assumed realized. Cohort, geographic and time-varying capture may violate this approximation, and aggregate data do not resolve those effects. `H` handles timing ambiguity in interpreting `O`; it does not estimate delay counts. There is no additive or multiplicative pending-report penalty in the final permanent-gap factor. At central inputs, `R_C=0.64×0.40×0.950325/ 0.481783920=0.504963`; the mixture median differs because averaging distributions is nonlinear.

Each pair in the scenario arrays is `[value, prior weight]`. All numeric assumptions are explicitly named below. The existing original elicitation is retained, rather than using the previous posterior as a new prior and counting the same evidence twice.

| Parameter | Value | Basis |
|---|---|---|
| `death_reporting_prior_median` | `0.64` | Retain mounted 13 October elicitation, not an identified observation. Community death/access concerns motivate incomplete capture, not the exact centre. |
| `death_reporting_logit_sd` | `1.05` | Retain broad prior uncertainty, about 24%-91% reporting at central 90%; no independent death denominator. |
| `true_cfr_scenarios` | `[[0.25, 0.05], [0.3, 0.2], [0.4, 0.5], [0.5, 0.2], [0.55, 0.05]]` | Historical reported BDBV CFR 30%-50% (WHO DON602); transfer to true symptomatic CFR is uncertain. Centre, weights and outer 25%/55% support are elicited. |
| `recency_window_days` | `[[7, 0.25], [14, 0.5], [21, 0.25]]` | Retained 7/14/21-day proxy windows, not estimated biological or reporting-delay distributions. |
| `recent_outcome_unrealized_share` | `[[0.25, 0.25], [0.5, 0.5], [0.75, 0.25]]` | Retained broad 25%/50%/75% unrealized fatal-outcome scenarios among recent cases; weights elicited. |
| `relative_notification_fraction` | `[[0.85, 0.2], [1.0, 0.6], [1.1764705882352942, 0.2]]` | Retained symmetric multiplicative timing uncertainty. Ratio of already-notified fractions, not permanent loss. |
| `input_independence` | `true` | Independent prior components before feasibility conditioning; creates one joint model and two marginals. |
| `feasibility_rule` | `"condition_on_case_reporting_at_most_one"` | Probability support restriction; reject impossible combinations rather than clipping rates. |
| `recent_case_proxy` | `"reported_cumulative_increment_no_interpolation"` | Aggregate notification dates are the only available timing proxy. Last nonmissing cumulative at or before window boundary; no zero fill. |
| `cohort_assumption` | `"approximately_stable_cumulative_reporting"` | Necessary approximation for CFR identity without linked event histories; heterogeneous reporting is not identified. |
| `older_outcomes_realized` | `true` | Approximation; sensitivity with no maturity adjustment and broad timing scenario shown. |
| `external_assessment_likelihood_weight` | `0.0` | CDC 2-4-fold overall magnitude assessment has no interval definition, metric separation, or separation of delay from permanent omission; context only. |
| `new_qualitative_evidence_logit_shift` | `0.0` | No new target-specific denominator or calibrated change since prior; keep centre and width, do not double count qualitative signals. |
| `bisection_iterations` | `70` | Deterministic numerical precision, not epidemiological evidence. |
| `sensitivity_death_medians` | `[0.5, 0.8]` | Elicited sensitivity to unidentifiable absolute completeness. |
| `sensitivity_fixed_cfr` | `[0.3, 0.5]` | Historical benchmark endpoints used for sensitivity, not new observations. |
| `sensitivity_notification_support` | `[0.7, 1.0, 1.4285714285714286]` | Wider elicited relative timing range to expose structural uncertainty. |

For a logit-normal death-reporting prior, `logit(R_D) ~ Normal(logit(0.64), 1.05²)`. Let `G(x)` be its CDF extended to zero for `x≤0` and one for `x≥1`. There are `5×3×3×3=135` joint discrete components with multipliers `k_j` and product weights `w_j`. Condition on feasible reporting probabilities:

```text
cap_j = min(1, 1/k_j)
Z = Σ_j w_j G(cap_j)
CDF_case(x)  = Σ_j w_j G(min(cap_j, x/k_j)) / Z
CDF_death(x) = Σ_j w_j G(min(cap_j, x)) / Z
```

Here `Z=0.991679299657682`; **0.8321%** of prior mass is excluded. There is no clipping or artificial atom at complete reporting. Death reporting can be lower than case reporting in some high-CFR/timing components; only the central tendency favours death ascertainment. The common reporting prior couples both metrics, and feasibility induces additional dependence.

Deterministic bisection inverts each marginal at `p=0.05, 0.10, …, 0.95`. For every requested percentile, including the median:

```text
Q_underreporting_rate(p)   = 1 − Q_reporting_rate(1−p)
Q_underreporting_factor(p) = 1 / Q_reporting_rate(1−p)
```

Bounds swap sides before rounding. Rates are formatted to three decimal places and factors to two. All 114 numeric cells in the six-row CSV come from these calculations. The audit stores each unrounded value and all component parameters so every cell is traceable.

## Results and sensitivity

| Metric | Reporting rate, median (90%) | Never-reported share, median (90%) | Permanent-gap factor, median (90%) |
|---|---|---|---|
| Cases | 0.475 (0.173–0.821) | 0.525 (0.179–0.827) | 2.10 (1.22–5.78) |
| Deaths | 0.637 (0.239–0.906) | 0.363 (0.094–0.761) | 1.57 (1.10–4.18) |

For context, applying the permanent-gap factor to already reported notifications gives **20,096 (11,632–55,167) case equivalents** and **7,219 (5,077–19,223) death equivalents**, calculated with unrounded factor quantiles. These are conditional corrected totals, not complete event-time totals. If `A` eligible eventual confirmations remain pending, the corresponding total is `(anchor+A)/R`, not simply `anchor/R`. This task does not estimate `A` or add later-onset cases or later-occurring deaths.

| Sensitivity, all other parameters unchanged | Median case factor | Median death factor |
|---|---|---|
| Main | 2.10 | 1.57 |
| Equal notification fractions | 2.09 | 1.56 |
| Mature outcomes and equal notification fractions | 1.99 | 1.57 |
| Death prior median 0.50 | 2.66 | 2.00 |
| Death prior median 0.80 | 1.70 | 1.26 |
| Fixed true CFR 0.30 | 2.67 | 1.56 |
| Fixed true CFR 0.50 | 1.62 | 1.58 |
| Wider relative notification uncertainty | 2.16 | 1.58 |

Absolute death completeness and true CFR dominate uncertainty. Lower central case reporting follows the high apparent CFR relative to the central fatality benchmark, with allowance for outcomes that have not yet occurred. Deaths are more visible centrally but community losses permit substantial underascertainment. The reported intervals are model-based scenario uncertainty, not sampling confidence intervals or calibrated coverage guarantees. Substantial reporting heterogeneity, true CFR outside the chosen support or more extreme timing imbalance could move the results outside these intervals.

## Comparison with the mounted prior

The newest mounted note is [13 October reasoning](2026-10-13_underreporting-full.md), and its CSV is [prior_forecasts/underreporting/2026-10-13_full.csv](../prior_forecasts/underreporting/2026-10-13_full.csv). Referenced prior scripts are not mounted. The code reconstructs **every prior CSV cell exactly** from the documented assumptions and the previous anchor before updating inputs.

The prior anchor was 10 October: 8,978 cases and 4,336 deaths. The new anchor adds **574 cases and 266 deaths** over eight days, and CFR changes from **48.2958%** to **48.178%**, a change of **-0.1174 percentage points**. The suspected-isolation stock changes from 945 to 937. These are all reference-series observations; reported increases cannot reveal the events that never appear and therefore cannot score the earlier completeness estimate.

Prior factors were **2.11 (1.22–5.79)** for cases and **1.57 (1.10–4.18)** for deaths. The updated factors are **2.10 (1.22–5.78)** and **1.57 (1.10–4.18)**, respectively. The small case change follows the updated CFR and recency inputs; no qualitative evidence is assigned a numerical trend. The newly reviewed CDC broad magnitude statement is compatible contextual evidence but repeats an older assessment and does not measure permanent reporting loss. This run adds that comparison and a wider timing sensitivity; it keeps the core prior assumptions and interval width because no target-specific completeness evidence justifies a tighter estimate.

## Artifacts and self-check

CSV: [forecasts/underreporting/2026-10-20_full.csv](../forecasts/underreporting/2026-10-20_full.csv). Reproduce with:

```text
python -B reasoning/code/underreporting_nowcast_2026-10-20.py
python -B reasoning/code/validate_underreporting_2026-10-20.py
```

The generator chooses the next free shared `_vN` suffix for CSV, Markdown and audit on reruns, preserving existing files. The validator accepts an optional audit path and recomputes the output without writing files.

Validation passes: **six unique rows; exact requested header; forecast date and anchor correct; no horizon columns; all reporting rates in `(0,1]`, underreporting rates in `[0,1)`, and factors at least one; all quantiles ascending; median and every bound coherent under complement and reciprocal transforms within rounding**. The reciprocal check propagates both the rate and factor rounding bins. Every numeric cell reproduces from code, and input/output hashes agree with the audit. Case/death differences, unassessable signals and every judgment are documented. All current-outbreak numerical observations used here trace to repository files; every external input has a dated URL. This is an eventual-ascertainment nowcast, separate from the late-reporting task and any four-week count forecast.
