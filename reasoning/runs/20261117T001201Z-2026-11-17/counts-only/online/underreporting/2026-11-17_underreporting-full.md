# DRC underreporting nowcast — 2026-11-17

Median shares never reported as confirmed are **52.7% of cases** and **36.2% of deaths**. These are assumption-dependent scenario distributions. Absolute ascertainment is not identifiable from the aggregate confirmed series alone; the intervals are not empirically calibrated confidence intervals.

## Target and frozen inputs

[Runtime](../run-context.json): forecast date **2026-11-17**, issue cutoff **2026-11-17T00:37:04Z**. The frozen bundle is available at that issue time. Anchor **2026-11-14** is the latest eligible date with either metric in [DRC_numerical_data_daily.csv](../data/processed/DRC_numerical_data_daily.csv). Both metric anchors occur on that date: **11,376 confirmed cases and 5,568 confirmed deaths**. All current-outbreak case/death figures in the calculation and this report come from that CSV, including auxiliary and historical-date figures. Web case/death figures and proportions are excluded as inputs.

The target is eventual confirmation among all true symptomatic BDBV cases with onset through the anchor, and among all true BDBV deaths occurring through the anchor, in DRC. All severities and events never presented to surveillance are included. Asymptomatic infections have no symptom onset and are outside this case target. Pending reports that eventually become confirmed are captured, not permanently omitted. Deaths occurring after the anchor are outside the death target. This is a present-state nowcast, with no +1…+4 horizons and no prediction of counts, regime, or spillover.

Observed confirmed CFR O = 5568/11376 = **0.4894514768 (48.9451%)**. Neither this crude ratio nor confirmed deaths divided by deaths plus recoveries identifies true symptomatic fatality. The latter is not a linked completed cohort.

Latest auxiliary series:

| Field | Date | Value |
| --- | --- | --- |
| `national_cumulative_recovered_cases` | 2026-11-14 | 3083 |
| `national_cumulative_suspected_cases` | 2026-08-05 | 282 |
| `national_cumulative_suspected_deaths` | 2026-07-11 | 91 |
| `national_suspected_cases_in_isolation` | 2026-11-14 | 1681 |
| `national_suspected_cases_under_investigation` | 2026-08-05 | 14673 |

The isolation stock is 1681/11376 = 14.777% of cumulative cases. It is neither an unreported true-case denominator nor a permanent-loss fraction. The residual cases minus deaths minus recoveries is 2,725; it is not used as an outcome cohort. Suspected and under-investigation series are stale and lack final classifications; despite column labels, their nonmonotone values cannot be added to confirmed totals.

[Metadata](../data/processed/DRC_numerical_data_daily_metadata.json) contains a stale July `checked_at`, while metric entries extend to the anchor. It also documents count-source conflicts and missing observations. The frozen processed CSV remains authoritative: no revisions from the web, interpolation, or zero-filling. Missing confirmations on 7–8 October and the missing 2 November row do not imply zero incidence. ECDC's 13 November headline values for 11 November agree with the reference series. No count disagreement requiring adjustment was found in this bounded check; WHO's rounded headline is not used to overwrite the series. Publication timestamps are not available per CSV row, so cutoff eligibility relies on the supplied frozen bundle contract rather than a reconstructed release history.

## External evidence, restricted to population health

Sources accessed 2026-11-17, all published before cutoff. Only the epidemiological findings specified here were retained; no operational biological or clinical material was used or stored.

- [WHO-history](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON622), published 2026-10-23: Historical BDBV reported CFR benchmarks 30% and 50% only.
- [ECDC-prior](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-09), published 2026-11-09: 69.8% identified-contact follow-up, data through 7 November; context only.
- [ECDC-new](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-13), published 2026-11-13: 80.9% identified-contact follow-up, data through 11 November; context only. Same-date headline counts checked against repository, never used as inputs.
- [WHO-new](https://www.afro.who.int/countries/democratic-republic-of-congo/news/six-months-accessing-hard-reach-communities-key-halting-ebola-outbreak), published 2026-11-15: Qualitative community-death burden, wider burial coverage, improved access in some locations, continued conflict/displacement, interrupted contact follow-up and payment delays. No current case/death figures or proportions imported.
- [CFR-method](https://www.bmj.com/content/350/bmj.h1115), published 2015-03-16: Separate case/death capture and outcome/reporting timing; selective severe-case ascertainment biases CFR.
- [Historical-model](https://wwwnc.cdc.gov/eid/article/32/10/26-1175_article), published 2026-10: Indexed abstract: Uganda 2007 model-adjusted CFR about 31%, declining to 25%; underascertainment 15%. Historical CFR sensitivity only; do not transport historical completeness to DRC.

The historical-model abstract was available in indexed primary-source search results; direct PMC/PubMed opens returned access/empty-content pages. Its abstract-level results alone support the sensitivity, with publication identified as October 2026. No supplementary methods were needed. The ECDC 16 November URL was inaccessible; the verified 13 November update is the new dated ECDC context used here. The search was bounded, not an exhaustive claim that no other updates existed.

ECDC identified-contact follow-up changes from 69.8% to 80.9%: **+11.1 percentage points**; the unmonitored fraction changes from 30.2% to 19.1%. These are snapshots of identified contacts, not all exposed people or true cases. WHO's newer account describes improved service reach and burial coverage alongside continued community deaths, insecurity, displacement, payment delays and interrupted follow-up. This mixed context does not identify a numerical change in cumulative eventual completeness. WHO's community-death and burial findings are used qualitatively; no current death proportions are imported from the web.

## Signal triangulation

| Signal | Value/arithmetic and direction | Quantitative role |
| --- | --- | --- |
| Apparent versus expected CFR | O=0.489451, versus historical reported 30%–50%; true symptomatic fatality scenarios 25%–55%, centered at 40%. | Central relative capture before maturity is 0.40/O=0.817241; after maturity it is K=0.784591, implying cases about 21.5% less likely than deaths to be captured. This is relative, not absolute, completeness. |
| Fatal outcomes not yet occurring | Central M=1−0.5×0.0799050633=0.9600474684; scenario range 0.906909–0.989979. | Central correction reduces K by 4.00% relative to mature outcomes. It does not add future deaths to the anchor denominator. |
| Reports still pending | Relative notification ratio H spans 0.85 to 1/0.85, centered at 1. | Marginal nuisance uncertainty only, distinct from permanent omission. No pending-case or pending-death count is estimated. |
| Community deaths / unsafe burials | WHO documents community-death burden and improved burial coverage. Neither true community-death completeness nor unregistered burials is observed in repo. | Supports broad death-reporting uncertainty, but magnitude cannot be calibrated. Already confirmed community deaths are captured. No additional multiplier. |
| Contact follow-up | +11.1 percentage points between ECDC snapshots, but localized disruptions in WHO account. | Opposing signals; zero fitted center shift, no precision gain. Missing contacts are not necessarily infections or permanently missed cases. |
| Suspected cases never confirmed | Isolation stock and stale auxiliary values above; no eventual classifications or true-case yield. | Cannot distinguish noncases, pending confirmations and permanent loss; zero added penalty. |
| Mild illness / care seeking / distrust | Selective detection of severe illness can elevate CFR; WHO describes access and community-engagement challenges. No measured mild-case or nonattendance fraction. | Severity selection is represented once in the CFR scenarios; no separate arbitrary mild-case penalty. Distrust's distinct effect is unmeasured. |
| Insecurity / access / abscondment | New WHO account documents interrupted access and follow-up. No representative eventual-loss denominator. | Retain broad prior. Abscondment-specific loss is not measurable; confirmed people subsequently unaccounted for are not newly unreported cases. |
| Harmonization | Repository metadata documents conflicts and stale metadata; no independent revision history. | Preserve reference series; do not convert discrepancies or backlog into permanent omission. |

These mechanisms overlap, so independent penalties would double-count evidence. One joint distribution yields a separate reporting-rate marginal for each metric. No overlapping case lists, representative symptomatic-case survey, target-aligned serosurvey, linked onset/death/notification histories, or excess-mortality denominator is mounted. Capture–recapture cannot be fitted without list overlaps; aggregate back-calculation cannot separately identify fatality, timing and absolute capture.

Recent reported-case arithmetic (last nonmissing observation on or before each boundary):

| Window days | Base date | Increment | Increment / anchor cases |
| --- | --- | --- | --- |
| 7 | 2026-11-07 | 11376 − 10920 = 456 | 0.0400843882 |
| 14 | 2026-10-31 | 11376 − 10467 = 909 | 0.0799050633 |
| 21 | 2026-10-24 | 11376 − 9964 = 1412 | 0.1241209564 |

## Model and named judgments

[Generator and validator](code/underreporting_nowcast_2026-11-17.py); [machine-readable audit](code/2026-11-17_underreporting-audit.json). Run `python -B reasoning/code/underreporting_nowcast_2026-11-17.py` from the repository or any directory. The script uses only the Python standard library, writes the next free version on reruns, and records hashes, parameters, all mixture components, unrounded quantiles, sensitivity and validation. No forecast quantiles are manually entered.

Let R_C and R_D be eventual confirmation probabilities, F true eventual symptomatic fatality for onset-eligible cases, M the fraction of those fatal outcomes occurring by anchor, and H=L_D/L_C the ratio of fractions of eligible eventual reports already notified. Under approximate stability of cumulative capture across contributing cohorts:

```text
O ≈ F × M × H × R_D / R_C
K = F × M × H / O;  R_C = K × R_D
M = 1 − u × recent_reported_case_share(window)
logit(R_D) ~ Normal(logit(0.64) + shift, (1.05 × sd_multiplier)^2)
```

Using report recency as an onset proxy and assuming roughly stable capture are explicit limitations. Timing can move the observed CFR without changing eventual reporting. H is a relative timing nuisance, not the late-reporting task's output. The broad prior is not evidence of a measured death denominator.

| Named parameter | Value |
| --- | --- |
| `death_reporting_prior_median` | `0.64` |
| `death_reporting_logit_sd` | `1.05` |
| `true_cfr_scenarios` | `[[0.25, 0.05], [0.3, 0.2], [0.4, 0.5], [0.5, 0.2], [0.55, 0.05]]` |
| `recency_window_days` | `[[7, 0.25], [14, 0.5], [21, 0.25]]` |
| `recent_outcome_unrealized_share` | `[[0.25, 0.25], [0.5, 0.5], [0.75, 0.25]]` |
| `relative_notification_fraction` | `[[0.85, 0.2], [1.0, 0.6], [1.1764705882352942, 0.2]]` |
| `new_qualitative_evidence_logit_shift` | `0.0` |
| `new_qualitative_evidence_sd_multiplier` | `1.0` |
| `unidentified_signal_extra_penalties` | `0.0` |
| `input_independence_before_feasibility` | `true` |
| `feasibility_rule` | `"condition on case reporting <= 1; do not clip"` |
| `recency_proxy` | `"reported-case increments proxy onset recency"` |
| `cohort_assumption` | `"approximately stable cumulative capture across contributing cohorts"` |
| `case_target` | `"symptomatic BDBV illness by onset date; all severities"` |
| `bisection_iterations` | `80` |

Parameter rationale: the death-reporting center 0.64 and logit SD 1.05 are retained elicited judgments from the mounted prior, reflecting visibility of fatal events but substantial potential community/access omissions. Before feasibility conditioning they imply about 24%–91% reporting in a 90% interval. The true-CFR weights 0.05/0.20/0.50/0.20/0.05 are elicited, not fitted frequencies; historical reported CFRs motivate the 30%–50% range, widened to 25%–55% because reported and true fatality differ and settings vary. The newly found historical 25%–31% modeled CFR reinforces the lower tail, but does not justify replacing DRC's broad prior with a single small historical outbreak; a dedicated sensitivity shows its impact.

The 7/14/21-day recency windows and 25%/50%/75% unrealized-outcome fractions, both with weights 0.25/0.50/0.25, are coarse timing judgments, not fitted duration distributions. H has weights 0.20/0.60/0.20 and symmetric multiplicative support. Independence before feasibility is an elicitation simplification, not causal independence. New qualitative center shift=0, SD multiplier=1 and extra penalties=0 prevent unjustified numerical calibration and double counting. These choices preserve the prior uncertainty despite mixed new context. The feasibility condition excludes impossible joint rates; 80 bisection steps control numerical precision.

Central calculation: M=0.9600474684; K=0.40×M/O=0.7845905172; R_C at R_D=0.64 is 0.5021379310. The mixture median need not equal this plug-in value.

For G the death-prior CDF, component weight w_j, multiplier k_j and cap_j=min(1,1/k_j):

```text
Z = Σ w_j G(cap_j)
CDF_cases(x) = Σ w_j G(min(cap_j, x/k_j)) / Z
CDF_deaths(x) = Σ w_j G(min(cap_j, x)) / Z
```

There are 135 components; Z=0.9922846273, excluding 0.7715% infeasible prior mass. Each CDF is inverted at p=0.05,0.10,…,0.95. This gives one continuous reporting distribution per metric. Transform its quantiles directly:

```text
Q_underreporting_rate(p) = 1 − Q_reporting_rate(1−p)
Q_underreporting_factor(p) = 1 / Q_reporting_rate(1−p)
```

`loX` and `hiX` correspond to probabilities (50−X/2)/100 and (50+X/2)/100. The median maps to the median and bounds reverse. Round only at export, rates to three decimals and factors to two. The audit contains all 114 unrounded numeric cells; the code generates every CSV cell.

## Results and sensitivity

| Metric | Reporting: median (90%) | Never reported: median (90%) | Factor: median (90%) |
| --- | --- | --- | --- |
| cases | 0.473 (0.172–0.817) | 0.527 (0.183–0.828) | 2.12 (1.22–5.81) |
| deaths | 0.638 (0.239–0.906) | 0.362 (0.094–0.761) | 1.57 (1.10–4.18) |

Conditional corrected notification equivalents, applying factor quantiles to reported anchors, are **24062 (13918–66043) cases** and **8732 (6143–23253) deaths**. These are context only, conditional on no additional anchor-eligible confirmations pending, not estimates of event-time totals. If A is pending eventual confirmation, the true target total is (reported anchor+A)/R. This task does not estimate A; multiplying the anchor by 1/R alone does not remove reporting delay.

| Sensitivity | Case median factor | Death median factor |
| --- | --- | --- |
| Main | 2.12 | 1.57 |
| Equal notification fractions | 2.10 | 1.56 |
| Mature outcomes, equal notification fractions | 2.02 | 1.57 |
| Death reporting center 0.50 | 2.67 | 2.00 |
| Death reporting center 0.80 | 1.71 | 1.26 |
| True CFR 0.30 | 2.68 | 1.56 |
| True CFR 0.50 | 1.63 | 1.58 |
| Historical-model CFR 0.25/0.31, equal weights | 2.92 | 1.56 |
| Wider notification ratio | 2.17 | 1.58 |
| Illustrative deterioration -0.10 logit | 2.19 | 1.63 |
| Illustrative improvement +0.10 logit | 2.05 | 1.52 |

All sensitivity overrides are named in `sensitivity_specs` in the code and retained in the audit. The historical-model sensitivity's equal weights are an illustrative judgment, not a new posterior. ±0.10 shifts multiply reporting odds by exp(±0.10) and are stress tests, not estimated consequences of changing follow-up. Absolute death completeness and true fatality dominate uncertainty. Higher central capture of deaths than cases follows from the elevated observed CFR relative to central F, plus maturity; it is not imposed on every scenario. Some high-F or timing scenarios permit the reverse ordering. Geographic heterogeneity and unknown time-varying capture can violate the aggregate equation.

## Comparison with the mounted prior

Read [latest prior reasoning](2026-11-10_underreporting-full.md) and [prior CSV](../prior_forecasts/underreporting/2026-11-10_full.csv). Its referenced code/audit were not mounted. This script independently reconstructs all 114 numeric cells and all labels exactly from its documented model before updating the anchor. Reproduction verifies implementation continuity, not accuracy of the undercount.

Anchor advances from 2026-11-07 to 2026-11-14. Repository counts change by 456 cases (10,920 to 11,376) and 245 deaths (5,323 to 5,568). CFR changes from 48.7454% to 48.9451% (+0.1997 percentage points); the 14-day recent-case fraction changes from 0.087546 to 0.079905. The latest isolation stock rises from 1,010 to 1,681, with no known link to permanent loss.

| Metric | Prior factor (90%) | Current factor (90%) |
| --- | --- | --- |
| cases | 2.11 (1.22–5.80) | 2.12 (1.22–5.81) |
| deaths | 1.57 (1.10–4.18) | 1.57 (1.10–4.18) |

New follow-up context improves at national snapshot level while insecurity and access disruptions persist. Neither supplies true-case/death denominators. The prior never-reported shares cannot be validated or falsified by these later confirmations: they mix new events and potentially late reports. The main parameters remain unchanged; only observed CFR and recency update. Added historical-CFR sensitivity makes a newly located, pre-cutoff benchmark explicit. Repeated qualitative reports are not independent likelihood evidence.

## Self-check

Output [CSV](../forecasts/underreporting/2026-11-17_full.csv). Executed validator passed: **6 rows**, exact requested header, DRC only, correct dates, unique metric/quantity pairs, no horizon columns, and every numeric cell regenerated. Reporting rates are in (0,1], underreporting rates in [0,1), factors ≥1, and lo90≤lo80≤…≤lo10≤median≤hi10≤…≤hi90 on every row. Complement and reciprocal transforms hold exactly before rounding and within compatible rounding bins afterward. Case/death differences, assumptions and uncertainties are justified above. All current-outbreak count arithmetic is traceable to the in-repo series; all retained external findings are dated and linked. No operational biological or clinical details were used. This is eventual under-ascertainment, separate from reporting delay.
