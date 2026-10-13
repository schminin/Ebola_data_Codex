# DRC eventual-confirmation underreporting nowcast — 13 October 2026

The estimated median shares **never reported as confirmed** are **52.6% of cases** and **36.2% of deaths**. Median underreporting factors are **2.11 for cases (central 90% interval 1.22–5.79)** and **1.57 for deaths (1.10–4.18)**. These are broad, elicited scenario distributions informed by surveillance counts, not identified empirical estimates of absolute completeness.

## Target, cutoff and repository evidence

`run-context.json` specifies `forecast_date=2026-10-13` and `issue_time_utc=2026-10-13T00:38:29Z`; `bundle-metadata.json` agrees. This is a DRC-only present-state nowcast anchored to **2026-10-10**, the latest eligible date with either reported cumulative confirmed series. The reference [DRC numerical series](../data/processed/DRC_numerical_data_daily.csv) supplies **8,978 confirmed cases and 4,336 confirmed deaths**, both on that date. The apparent confirmed CFR is `4,336 / 8,978 = 0.482958343`, or **48.296%**. The pipeline's frozen availability contract governs eligibility; the CSV has observation dates rather than individual publication timestamps. Nothing is extrapolated from 10 October to the issue time.

The target is the fraction of all true symptomatic BDBV cases with onset through the anchor, and all true BDBV deaths occurring through the anchor, that will **ever** be reported as confirmed. An onset-defined case includes untested and mild illness; asymptomatic infections have no symptom onset and are not an extra denominator here. Deaths occurring after the anchor are outside the death target even when their cases are in scope. Eventual reports still pending are not permanent underreporting. The model integrates notification-timing uncertainty only as a nuisance in interpreting CFR; it does not estimate late-report counts or forecast horizons.

Other reference-series values are 2,356 reported recoveries and an isolation stock of 945 suspected cases on 10 October: `945 / 8,978 = 10.526%`. The residual `8,978 − 4,336 − 2,356 = 2,286` is not a trustworthy unresolved-outcome cohort, and `4,336 / (4,336 + 2,356) = 64.794%` is not used as a completed-cohort CFR, because outcome reporting and cohort linkage are incomplete. Latest other fields are 282 suspected cases and 14,673 under investigation on 5 August, and 91 suspected deaths on 11 July. Despite some cumulative column names, their historical sequences are nonmonotone and classification-dependent; these stale figures cannot identify permanently unconfirmed true events.

[Repository metadata](../data/processed/DRC_numerical_data_daily_metadata.json) attributes the anchor to the 10 October INSP fallback. Its underlying GitHub summary stops at 9 October, with 8,914 cases and 4,315 deaths; this is an earlier snapshot, not a competing anchor. Metadata also records parser-versus-retained-series conflicts: for 6 October, parser values 4 and 2 disagree with the authoritative cumulative 8,728 and 4,205. A 7 October fallback likewise contains 4 and 2, whereas the reference CSV leaves confirmed counts blank; both 7 and 8 October are missing confirmed observations and are not filled as zero. The metadata `checked_at` is stale (17 July). These inconsistencies are provenance/harmonization cautions, not estimates of permanent loss; the reference series is retained throughout. The suspected-case and investigation metadata summaries also stop earlier than the CSV's last nonmissing entries, so the CSV governs those values too.

## Bounded external evidence

The following population-health findings were retrieved through bounded search extracts on **13 October 2026**. All cited publication dates precede the cutoff. Only historical CFR and methodological context, plus qualitative present-outbreak surveillance context, were used; no web current-outbreak count or quantitative surveillance indicator enters the model or is substituted for repository figures. Operational biological or clinical content was excluded. Search snippets can include irrelevant adjacent content, which was not used or saved in the artifacts.

1. [WHO DON602, 16 May 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON602): historical BDBV outbreaks had reported CFRs around **30–50%**. This is an imperfect reported-case benchmark, not a true-population fatality measurement for this outbreak.
2. [WHO DON617, 10 September 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON617): insecurity, displacement and restricted access impede surveillance; reconciliation and surveillance improvement can contribute to reported growth. These provide qualitative context, not additional count corrections.
3. [WHO DON618, 25 September 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON618): persistent community deaths and access difficulties support uncertainty about missed fatal events. A reported community death is not automatically an unreported death. This source predates the mounted forecast and is supplemental context, not evidence of deterioration since that forecast.
4. [WHO AFRO, “Surveillance strengthens the Ebola response in the Democratic Republic of the Congo,” 30 September 2026](https://afro.who.int/countries/democratic-republic-of-congo/news/surveillance-strengthens-ebola-response-democratic-republic-congo): community surveillance improved while distrust, resource and access barriers persisted. This was already known to the prior run.
5. **New since the prior issue:** [WHO DON619, 8 October 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON619): contact follow-up has fluctuated and remains below target, supporting continued caution about incomplete surveillance. This does not determine eventual case confirmation or permanent loss among all cases; no numerical probability is inferred from a contact-follow-up gap.
6. [Atkins et al., “Under-reporting and case fatality estimates for emerging epidemics,” BMJ, 16 March 2015](https://www.bmj.com/content/350/bmj.h1115): aggregate CFR interpretation requires separating outcome maturation, notification timing and severity-dependent reporting. This motivates the structure below, without importing another outbreak's ascertainment estimates.

The bounded search did not identify an eligible direct estimate of this outbreak's eventual confirmation completeness. No independent overlapping case lists for capture-recapture, linked onset/outcome histories for deconvolution, or representative symptomatic-case denominator are available. Accordingly, absolute completeness remains prior-dominated. Web numerical snapshots were excluded rather than treated as alternate series; the in-repository discrepancies are described above.

## Signals and how they combine

| Signal | Value or available evidence | Direction and quantitative role |
|---|---|---|
| Observed versus expected CFR | Observed 48.296%; historical reported benchmark 30–50%. At a central 40% true CFR, `0.40 / 0.482958343 = 0.828229`. | Before maturation/timing adjustment, cases have about 17% lower reporting than deaths at the central benchmark. The observation is also consistent with a high true CFR, so it is not proof of missing milder cases. |
| Recent cases whose fatal outcomes have not yet occurred | Seven-day increment `8,978−8,544=434`; 14-day `8,978−8,067=911`; 21-day `8,978−7,672=1,306`. Fractions 0.048340, 0.101470, 0.145467. | Central maturity is `1−0.5×0.101470=0.949265`. Maturity across scenarios is 0.890900–0.987915. Accounting for unrealized fatal outcomes modestly raises the inferred case underreporting factor; future deaths are not added to the death denominator. |
| Community deaths and unsafe burials | WHO provides qualitative community-death concern. Repository has no community-death share or unsafe-burial numerator/denominator. | Potential missed deaths support a broad absolute death-reporting prior; magnitude unidentified. No separate numerical penalty or invented burial fraction. |
| Contact-follow-up gaps | New WHO qualitative shortfalls; no usable repository follow-up denominator or linked eventual case outcomes. | Supports continued uncertainty about missed cases. A daily follow-up failure may be temporary, and the unobserved contact population is unknown; no conversion to permanent reporting loss. |
| Suspected cases never tested or confirmed | Current suspected isolation stock 945; stale, changing other classifications; no linked final outcomes. | Stock includes noncases and eventually reported cases. Permanent-loss magnitude unknown; numerical contribution zero. |
| Care seeking, distrust and mild presentation | Qualitative trust/access barriers; milder illness is plausibly less visible. No measured mild-case fraction. | Supports differential reporting already represented through CFR and the shared prior. Not a second multiplicative loss. |
| Abscondments, insecurity and access | No quantified abscondment evidence; qualitative displacement and insecurity, alongside community surveillance improvement. | May lower completeness, but net cumulative change is not calibrated. Keep prior centre and width; no evidence-based narrowing. |
| Harmonization and reporting delay | Missing days and metadata discrepancies; WHO notes reconciliation. | Follow the reference counts. Relative timing scenarios absorb ambiguity in the CFR relationship without labeling eventual reports as never reported. |

These signals are correlated and do not provide independent likelihoods. They inform one joint scenario model, with one marginal reporting-rate distribution per metric. The only new numerical inputs are repository CFR and recency fractions. The qualitative update reinforces the existing broad prior but provides no defensible numerical shift in cumulative permanent ascertainment.

## Model and every judgment call

Reproducible code: [reasoning/code/underreporting_nowcast_2026-10-13.py](code/underreporting_nowcast_2026-10-13.py). Its `PARAMETERS`, `PARAMETER_BASIS`, `SOURCES`, and input-reading functions specify the assumptions and provenance. [The audit](code/2026-10-13_underreporting-audit.json) stores the input and script hashes, runtime, parameters, every scenario, all unrounded output quantiles, prior reconstruction, sensitivities, and checks.

Let `R_C` and `R_D` be eventual case and death confirmation probabilities; `F` the true eventual fatality probability among onset-defined cases; `M` the proportion of those eventual fatal outcomes already occurring by the anchor; and `H` the already-notified fraction among eventual death reports divided by the equivalent fraction for case reports. Then, under approximately stable reporting across contributing cohorts:

```text
O = reported deaths / reported cases ≈ F × M × H × R_D / R_C
K = F × M × H / O
R_C = K × R_D
```

The use of report-date recency as a proxy for onset recency is explicit and approximate. No individual outcomes or event times are recovered from the aggregate series. `H` reflects timing only and is not itself multiplied into the permanent-gap factor as an additional underreporting penalty. `M` separates deaths not yet occurring from already-occurring deaths not yet reported. The common-capture approximation can fail with substantial changes by cohort or geography, contributing structural uncertainty beyond the scenarios.

| Named parameter or assumption | Values | Basis |
|---|---|---|
| `death_reporting_prior_median` | 0.64 | Retained absolute elicitation from the mounted 6 October reasoning; not measured by the counts. |
| `death_reporting_logit_sd` | 1.05 | `logit(R_D)` is Normal with mean `logit(0.64)` and SD 1.05 before conditioning; roughly 24–91% central 90% reporting range. Retains broad missed-death uncertainty. |
| `true_cfr_scenarios` | Values 0.25, 0.30, 0.40, 0.50, 0.55; weights 0.05, 0.20, 0.50, 0.20, 0.05 | WHO historical range motivates the centre, outer values allow imperfect transfer and ascertainment bias. All weights and outer support are judgments. |
| `recency_window_days` | 7, 14, 21; weights 0.25, 0.50, 0.25 | Broad proxy windows retained from prior; not fitted biological or notification delays. |
| `recent_outcome_unrealized_share` | 0.25, 0.50, 0.75; weights 0.25, 0.50, 0.25 | For recent cases, uncertain unrealized share `u`; `M=1−u×recent_share`. Older fatal outcomes assumed realized. |
| `relative_notification_fraction` | 0.85, 1, 1/0.85; weights 0.20, 0.60, 0.20 | Reciprocal timing scenarios centred on equal already-notified fractions; retained prior judgment without empirical delay data. |
| `input_independence` | Independent prior components and death reporting before feasibility conditioning | Simplifies integration. Shared death reporting links both metrics, and feasibility induces dependence. |
| `feasibility_rule` | Condition on `0<R_C≤1` | Incompatible combinations are removed and weights renormalized, never clipped. Deaths need not be more completely reported in every scenario. |
| `new_qualitative_evidence_parameter_shift` | 0 | Recent contact gaps do not quantify a change in cumulative permanent loss. No shift and no tightening. |
| Numerical and sensitivity settings | 70 bisection iterations; alternative death-prior medians 0.50/0.80; fixed CFR 0.30/0.50 | Deterministic accuracy and explicit uncertainty probes, not additional evidence. |

At central inputs, `R_C=0.64×0.40×0.949265×1/0.482958343 ≈ 0.503173`. This single scenario is not the mixture median. Nonlinearity and uncertainty in CFR, maturity and timing produce the final marginal distributions.

Specifically, let `G(x)` be the death-prior logit-normal CDF, extended to 0 for `x≤0` and 1 for `x≥1`; component `j` has weight `w_j` and multiplier `k_j`. Integration uses:

```text
cap_j = min(1, 1/k_j)
Z = sum_j w_j G(cap_j) = 0.9918792266257147
CDF_case(x)  = sum_j w_j G(min(cap_j, x/k_j)) / Z
CDF_death(x) = sum_j w_j G(min(cap_j, x)) / Z
```

There are `5×3×3×3=135` components. About **0.8121%** of joint prior mass is infeasible and conditioned out. This is why the final death reporting median differs slightly from the preconditioning 0.640.

The code inverts each marginal at probabilities 0.05, 0.10, …, 0.95. These correspond exactly to the requested columns from `lo90` through `median` to `hi90`. For every percentile `p`, with unrounded reporting-rate quantile `Q_R`:

```text
Q_underreporting_rate(p) = 1 − Q_R(1−p)
Q_underreporting_factor(p) = 1 / Q_R(1−p)
```

Rates are then rounded to three decimals and factors to two. All **114 numeric CSV cells** come from these functions, with no manually chosen output quantiles. The audit records the unrounded values so that each serialized cell can be traced directly.

## Results, contextual totals and sensitivities

| Metric | Reporting-rate median (90% interval) | Never-reported share median (90% interval) | Factor median (90% interval) |
|---|---|---|---|
| Cases | 0.474 (0.173–0.820) | 0.526 (0.180–0.827) | 2.11 (1.22–5.79) |
| Deaths | 0.638 (0.239–0.906) | 0.362 (0.094–0.761) | 1.57 (1.10–4.18) |

For context only, multiplying the displayed notifications by the permanent-gap factor yields **18,924 case equivalents (10,951–51,950)** and **6,801 death equivalents (4,784–18,111)**. These are computed as `anchor × Q_factor`, using unrounded quantiles. They are not complete event-time total nowcasts: if `A` is the number of eventual confirmed reports for eligible events still pending, the corresponding true total is `(anchor+A)/R`, rather than `anchor/R`. This task does not estimate `A`, and no later-onset cases or later-occurring deaths are added.

| Sensitivity | Median case factor | Median death factor |
|---|---:|---:|
| Main model | 2.11 | 1.57 |
| Equal notification fractions (`H=1`) | 2.09 | 1.56 |
| Mature outcomes and equal notification fractions (`M=H=1`) | 1.99 | 1.57 |
| Death-prior median 0.50 | 2.66 | 2.00 |
| Death-prior median 0.80 | 1.70 | 1.26 |
| Fixed true CFR 0.30 | 2.67 | 1.56 |
| Fixed true CFR 0.50 | 1.62 | 1.58 |

The absolute death-reporting prior and true CFR are dominant uncertainties. Cases have lower central reporting because the central fatality benchmark and outcome-maturation adjustment imply preferential observation of fatal disease. Community losses still allow substantial missed deaths. Higher true fatality, extreme timing differences, changing severity selection, inaccessible populations and prolonged unresolved outcomes could move results beyond the stated scenario support. These intervals describe model-based ascertainment uncertainty, not sampling confidence intervals or an empirical calibration guarantee.

## Comparison with the mounted prior

The newest mounted note is [6 October reasoning](2026-10-06_underreporting-full.md); the available CSV is [prior_forecasts/underreporting/2026-10-06_full.csv](../prior_forecasts/underreporting/2026-10-06_full.csv). Referenced prior code is not mounted. Its anchor was 2 October, with 8,442 cases and 4,080 deaths, also present in the current reference series. Over eight days, the new anchor adds **536 cases and 256 deaths**; CFR moves from **48.3298% to 48.2958%**, a decrease of about **0.034 percentage points**. Suspected isolation increases from 846 to 945. These reported increments do not reveal the events that never appear, and cannot score the earlier underreporting estimate.

The prior had median factors **2.11 (1.22–5.80)** for cases and **1.57 (1.10–4.18)** for deaths. This run **reconstructs every cell of the prior CSV exactly** from its documented model and the prior anchor before updating inputs. The main assumptions are unchanged, rather than reusing the prior's posterior as a fresh prior and counting the same evidence twice. Updated CFR and recency fractions yield a case median of about 2.108 and death median about 1.569, with a small reduction in the upper case bound. The new 8 October contact-follow-up account argues against declaring surveillance complete or narrowing uncertainty, but does not identify a numerical shift in cumulative never-reported fractions. The 25 September community-death context reinforces a known risk; it is not a new temporal deterioration signal.

## Artifacts and self-check

Output: [forecasts/underreporting/2026-10-13_full.csv](../forecasts/underreporting/2026-10-13_full.csv). To reproduce values, run:

```text
python reasoning/code/underreporting_nowcast_2026-10-13.py
python -B reasoning/code/validate_underreporting_2026-10-13.py
```

The generator preserves existing output files and selects the next free `_vN` suffix for CSV/audit and the corresponding reasoning path. It prints that path; this Markdown documents the initial run. The read-only [validator](code/validate_underreporting_2026-10-13.py) accepts an optional CSV path for a rerun and reconstructs all values from the reference input and saved model.

Validation **passes**: exactly six unique metric×quantity rows; exact requested header and dates, with no horizon fields; every reporting rate in `(0,1]`, underreporting rate in `[0,1)`, factor at least one; ascending order from `lo90` to `hi90`; median and every swapped bound obey the complement and reciprocal transformations. Reciprocal validation propagates both rate and factor rounding bins, rather than reciprocating a rounded rate and demanding exact equality. Every CSV cell reproduces from code, and source/script hashes agree with the audit. Case/death differences, missing signals and named judgments are documented above. All current-outbreak numerical observations come from the in-repository reference or explicitly described repository metadata; every external input has a URL and publication/access date. This remains an eventual-ascertainment nowcast, separate from late-reporting estimation and any four-week forecast.
