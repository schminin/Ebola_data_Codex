# DRC eventual-confirmation underreporting nowcast — 2026-11-10

Estimated median shares never reported as confirmed are **52.7% for cases** and **36.2% for deaths**. These are assumption-dependent ascertainment distributions, not measured undercounts or empirically calibrated confidence intervals. Absolute completeness is not identifiable from this aggregate series alone.

## Target, cutoff, and anchor

[run-context.json](../run-context.json) fixes forecast date **2026-11-10** and information cutoff **2026-11-10T06:09:12Z**; the bundle availability agrees. The latest eligible date with either cumulative confirmed metric in [the reference DRC CSV](../data/processed/DRC_numerical_data_daily.csv) is **2026-11-07**. Both metric values are observed on this date: **10,920 confirmed cases** and **5,323 confirmed deaths**. Every current-outbreak case/death figure used here comes from that file. Source publication dates precede the cutoff; information first published after it is not used.

The target is the eventual confirmed fraction of all true symptomatic BDBV cases with onset through the anchor, and all true BDBV deaths occurring through the anchor, in DRC only. Cases include illness never brought into surveillance; asymptomatic infections lack a symptom-onset date and are outside this target. Pending events that will eventually be confirmed are counted as captured. Deaths that have not yet occurred are outside the death target. This is a present-state nowcast with no forecast horizons.

```text
Observed confirmed CFR O = 5,323/10,920 = 0.4874542125 = 48.7454%.
```

At the anchor the CSV also reports 2,940 recoveries and an isolation stock of 1,010. The isolation stock is 1,010/10,920 = 9.249% of cumulative confirmations; it is not a true-case or permanent-omission denominator. The residual 10,920 − 5,323 − 2,940 = 2,657 is not a linked cohort of unresolved outcomes; 5,323/(5,323+2,940) = 64.420% is therefore not used as a completed-cohort CFR.

Latest nonmissing suspected-case and under-investigation values are 282 and 14,673, both on 5 August; latest suspected-death value is 91 on 11 July. They are stale, nonmonotone series with no linked final classifications, despite some column labels saying cumulative. No conversion of these stocks to true unreported events is justified. All these auxiliary values are read into the audit from the reference CSV.

[Repository metadata](../data/processed/DRC_numerical_data_daily_metadata.json) has a stale July `checked_at`, direct source summaries through 6 November, and a fallback supplying the 7 November anchor. The CSV remains authoritative. Missing observations, including 2 November and confirmed counts on 7–8 October, are not zeros. Recent increments use the last nonmissing value at or before each boundary without interpolation. ECDC's latest same-date headline totals agree with the series; its narrative change totals use a different apparent comparison baseline, so they are not used. No external count is imported or used to repair the series.

## Bounded external evidence

All sources below were accessed 2026-11-10; publication dates are given beside URLs. Only population-level epidemiological and surveillance findings are retained. Incidental current-outbreak counts and operational biological/clinical material are excluded.

- [WHO Disease Outbreak News, 2026-10-23](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON622): Historical BDBV reported CFRs of 30% and 50%; qualitative community-death burden and access challenges. Current-outbreak case/death figures excluded.
- [ECDC earlier event update, 2026-10-28](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-10-28): 84.5% identified-contact follow-up with data through 26 October; harmonization context only.
- [ECDC latest eligible event update, 2026-11-09](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-09): 69.8% identified-contact follow-up in update with data through 7 November; information gaps and ongoing harmonization. No web case/death count enters the calculation.
- [WHO community-survey feature, 2026-11-04](https://www.afro.who.int/countries/democratic-republic-of-congo/news/community-surveys-contribute-behaviour-change-response-bundibugyo-virus-disease): Qualitative Nizi evidence: earlier reluctance and low recognition, followed by improved engagement and earlier alerts. No numerical case/death inputs or implementation details retained.
- [WHO disinformation feature, 2026-10-26](https://www.afro.who.int/countries/democratic-republic-of-congo/news/ebola-response-disinformation-kills-care-saves-lives): Only the population-level finding that fear and misinformation deter or delay care seeking.
- [Atkins et al., BMJ, 2015-03-16](https://www.bmj.com/content/350/bmj.h1115): CFR interpretation requires separate case/death ascertainment and outcome/reporting timing; preferential severe-case ascertainment can elevate CFR. No historical numerical undercount transferred.

The latest contact-follow-up percentage is used as surveillance context, not a case/death figure or reporting-rate input. The apparent decline is 69.8% − 84.5% = **−14.7 percentage points**, while the proportion not under follow-up is 30.2% versus 15.5%. These are cross-sectional snapshots of identified contacts, possibly with changing composition, not a permanent-loss fraction. The WHO community feature reports local improvement but is neither representative of DRC nor an independent true-case denominator. The new findings have opposing qualitative directions and neither identifies a numeric change in cumulative eventual ascertainment.

No independent overlapping case lists, representative symptomatic-case survey, target-aligned serosurvey, linked onset/death/notification records, or excess-mortality denominator is mounted. Capture–recapture cannot be fitted without list overlaps. Direct CFR deconvolution or back-calculation cannot separately identify fatality, timing, and absolute completeness from a single cumulative series.

## Signal triangulation

| Signal | Evidence and arithmetic | Direction and rough magnitude in the model |
|---|---|---|
| Apparent versus expected CFR | Confirmed CFR 48.7454%; historical reported BDBV CFRs 30% and 50%. True symptomatic-fatality scenarios span 25%–55%, centered at 40%. | Central 0.40/O = 0.820590; after outcome maturity, relative case/death reporting K = 0.784670. Thus cases are centrally about 21.5% less likely than deaths to be captured, conditional on assumptions. This is relative completeness, not proof of an absolute undercount. |
| Recent fatal outcomes not yet occurring | Recent reported-case shares below; maturity M spans 0.899382–0.989629, central 0.956227. | Reduces central inferred case/death capture ratio by 4.38% relative to fully mature outcomes. Future deaths are not put into the anchor death denominator. |
| Reports still pending | Relative notification fraction H spans 0.85–1/0.85, centered at 1. | Marginalized nuisance uncertainty, never an added permanent-loss rate. This task does not estimate the late-reporting distribution or pending counts. |
| Community deaths and unsafe burials | WHO describes a substantial community-death burden and local resistance. Repository has no community-death or burial denominator. | Supports broad uncertainty in eventual death completeness; magnitude unidentifiable. Already-confirmed community deaths are captured, not missed. No numeric web death share is imported and no separate burial penalty is added. |
| Contact follow-up gaps | ECDC snapshots: 84.5% to 69.8%; no linked subsequent outcomes. | Direction toward possible case-detection loss; zero calibrated center shift and no uncertainty narrowing. Unreached contacts are not necessarily cases or permanently missed. |
| Suspected cases never confirmed | Isolation stock 1,010; stale auxiliary series above; no final classification histories. | Could contain noncases, pending events, or eventual losses; true-case yield and permanent loss cannot be estimated. Zero additional multiplier. |
| Mild illness, care seeking, and distrust | High apparent CFR plus WHO descriptions of low recognition and fear; later local improvement. | Less visible mild illness represented once through fatality/relative-capture scenarios. No measured mild-case proportion or permanent nonattendance rate. |
| Access, insecurity, and abscondment | High-level access challenges; no current quantitative insecurity exposure, abscondment rate, or loss denominator. | Access uncertainty retained in broad priors; no specific numeric penalty. Abscondment cannot be assessed. |
| Harmonization | Metadata freshness problems and ECDC ongoing review; no independent revision history. | Keep frozen reference series; no count repair or harmonization-to-permanent-loss conversion. |

Recent-case arithmetic:

| Days | Base date | Reported increment | Recent share |
| --- | --- | --- | --- |
| 7 | 2026-10-31 | 10,920 − 10,467 = 453 | 453/10,920 = 0.0414835165 |
| 14 | 2026-10-24 | 10,920 − 9,964 = 956 | 956/10,920 = 0.0875457875 |
| 21 | 2026-10-17 | 10,920 − 9,455 = 1,465 | 1,465/10,920 = 0.1341575092 |

The mechanisms overlap, so independent penalty multipliers would double-count them. They inform one joint scenario distribution; its case and death marginals generate all six CSV rows.

## Model, parameters, and reproducibility

Generator and validator: [reasoning/code/underreporting_nowcast_2026-11-10.py](code/underreporting_nowcast_2026-11-10.py). Machine-readable audit: [reasoning/code/2026-11-10_underreporting-audit.json](code/2026-11-10_underreporting-audit.json). The audit records input/script hashes, every parameter, all 135 components, all unrounded quantiles, all source dates/URLs, sensitivity results, and validation. Run:

```text
python -B reasoning/code/underreporting_nowcast_2026-11-10.py
```

Reruns create the next free `_vN` CSV, reasoning, and audit paths. The calculation is deterministic and uses only Python's standard library.

Let R_C and R_D be eventual-confirmation probabilities for the two target populations; F the true eventual symptomatic fatality among cases with onset through the anchor; M the fraction of those fatal outcomes already occurring by the anchor; and H=L_D/L_C the relative fraction of eventual eligible reports already notified. Under approximately stable cumulative capture across contributing cohorts:

```text
O ≈ F × M × H × R_D/R_C
K = F × M × H/O
R_C = K × R_D
M = 1 − u × recent_reported_case_share(window)
logit(R_D) ~ Normal(logit(0.64), 1.05²), before feasibility conditioning.
```

Using report-date recency for onset recency and treating cumulative capture as approximately stable are explicit approximations. H allows differential reporting lags to change the observed CFR without labelling those lags as permanent omission. The model does not assume all unresolved reported cases die, nor that every unreported event is permanently lost.

| Named parameter | Value | Judgment and basis |
|---|---|---|
| `death_reporting_prior_median` | 0.64 | Retained elicited prior: fatal events centrally more visible, but community and access losses plausible. Not estimated from a death denominator. |
| `death_reporting_logit_sd` | 1.05 | Retained broad uncertainty: unconditioned 90% range roughly 24%–91% reporting. Absolute death capture dominates scale uncertainty. |
| `true_cfr_scenarios` | 0.25, 0.30, 0.40, 0.50, 0.55; weights 0.05, 0.20, 0.50, 0.20, 0.05 | Historical 30%–50% reported benchmarks widened because reported CFR differs from true symptomatic fatality. Weights and center are judgments, not estimates of scenario frequencies. |
| `recency_window_days` | 7, 14, 21; weights 0.25, 0.50, 0.25 | Coarse uncertainty about recent contributing cohorts; not fitted duration distributions. |
| `recent_outcome_unrealized_share` | 0.25, 0.50, 0.75; weights 0.25, 0.50, 0.25 | Elicited unresolved fraction of eventual fatal outcomes in the selected recent window. |
| `relative_notification_fraction` | 0.85, 1, 1/0.85; weights 0.20, 0.60, 0.20 | Symmetric multiplicative timing uncertainty, not permanent loss; wider support examined. |
| `new_qualitative_evidence_logit_shift` | 0 | No denominator links new surveillance context to cumulative permanent loss; mixed directions. |
| `new_qualitative_evidence_sd_multiplier` | 1 | No new precision justified by repeated descriptions or contact snapshots. |
| `unidentified_signal_extra_penalties` | 0 | No independent numerical penalties for overlapping/unmeasured signals. |
| `input_independence_before_feasibility` | true | Elicitation simplification, not asserted causal independence; capture marginals are dependent. |
| `feasibility_rule` | condition on R_C ≤ 1 | Exclude impossible joint combinations rather than clipping rates to 1. |
| `cohort_assumption`, `recency_proxy`, `case_target` | as defined above | Aggregate-data approximations and target definition. |
| `bisection_iterations` | 80 | Numerical precision only. |

Central arithmetic:

```text
M = 1 − 0.50 × (956/10,920) = 0.9562271062
K = 0.40 × M × 1/O = 0.7846702987
R_C at R_D=0.64 = 0.64 × K = 0.5021889912.
```

The mixture median need not equal this central plug-in value. For G the logit-normal death-prior CDF, component multiplier k_j, product weight w_j, and cap_j=min(1,1/k_j):

```text
Z = sum_j w_j G(cap_j)
CDF_cases(x)  = sum_j w_j G(min(cap_j, x/k_j)) / Z
CDF_deaths(x) = sum_j w_j G(min(cap_j, x)) / Z
```

Z=0.9922071093; 0.7793% of prior mass is infeasible. CDF inversion gives reporting quantiles at p=0.05,0.10,…,0.95. For each probability:

```text
Q_underreporting_rate(p)   = 1 − Q_reporting_rate(1−p)
Q_underreporting_factor(p) = 1 / Q_reporting_rate(1−p).
```

Column `loX` corresponds to (50−X/2)th percentile and `hiX` to (50+X/2)th percentile. Bounds reverse under both transforms. Round only after transformation: rates to three decimals, factors to two. Thus every one of the 114 numeric CSV cells follows from the same two reporting-rate marginals; no forecast quantile is typed into code.

## Results, context totals, and sensitivity

| Metric | Reporting rate: median (90%) | Never-reported share: median (90%) | Factor: median (90%) |
| --- | --- | --- | --- |
| Cases | 0.473 (0.172–0.818) | 0.527 (0.182–0.828) | 2.11 (1.22–5.80) |
| Deaths | 0.638 (0.239–0.906) | 0.362 (0.094–0.761) | 1.57 (1.10–4.18) |

Applying factor quantiles to the reported anchors gives conditional corrected notification equivalents: **23,086 cases (13,353–63,371)** and **8,348 deaths (5,873–22,230)**, median and 90% range. These are context, conditional on no additional anchor-eligible confirmations pending. They are not identified event-time totals: with A pending eventual confirmations, true total=(reported anchor+A)/R. This task does not estimate A.

| Sensitivity | Case median factor | Death median factor |
| --- | --- | --- |
| Main | 2.11 | 1.57 |
| Equal notification fractions | 2.10 | 1.56 |
| Mature outcomes and equal notification fractions | 2.01 | 1.57 |
| Death completeness center 0.50 | 2.67 | 2.00 |
| Death completeness center 0.80 | 1.70 | 1.26 |
| True CFR fixed at 0.30 | 2.68 | 1.56 |
| True CFR fixed at 0.50 | 1.63 | 1.58 |
| Wider notification ratio | 2.17 | 1.58 |
| Illustrative deterioration, logit shift -0.10 | 2.19 | 1.63 |
| Illustrative improvement, logit shift +0.10 | 2.04 | 1.52 |

The ±0.10 logit shifts are deliberately illustrative stress tests (odds multipliers exp(±0.10)), not fitted effects of the change in contact follow-up. Sensitivity parameters are explicitly stored in the code and audit. The prior's additional 0.328 historical-meta-analysis sensitivity is not repeated: its source could not be reverified in this run, and it was never an input to the main distribution. Main-model parameters are unchanged.

Absolute death completeness and the true symptomatic fatality range dominate uncertainty. Under the central assumptions, the high observed CFR implies preferential ascertainment of fatal/severe illness and hence a larger case underreporting factor. Some feasible high-fatality or timing scenarios permit higher case than death completeness; that ordering is not imposed universally. Heterogeneity, imperfect onset proxies, uncertain historical transportability, and the lack of independent denominators limit interpretation. Intervals express elicited scenario uncertainty, not frequentist coverage guarantees.

## Comparison with the mounted prior

The latest mounted reasoning is [3 November reasoning](2026-11-03_underreporting-full.md); its CSV is [the mounted 3 November output](../prior_forecasts/underreporting/2026-11-03_full.csv). Prior referenced scripts are not mounted. This run independently reconstructs **all 114 numeric cells and labels exactly** from its documented model before using new evidence. That checks implementation continuity, not forecast calibration.

The anchor advances from 2026-10-31 to 2026-11-07. Repository confirmations rise by 453 cases and 220 deaths. The crude CFR changes from 5,103/10,467=48.7532% to 48.7454%, a change of -0.0078 percentage points. The isolation stock changes from 980 to 1,010. The central recent-case share falls from 9.6685% to 8.7546%.

| Metric | 3 November factor (90%) | 10 November factor (90%) |
| --- | --- | --- |
| Cases | 2.12 (1.23–5.83) | 2.11 (1.22–5.80) |
| Deaths | 1.57 (1.10–4.18) | 1.57 (1.10–4.18) |

New ECDC contact context points to greater detection gaps; new WHO qualitative local findings point to improved engagement. Neither validates or falsifies prior never-reported shares. No observed true-event denominator is available, and later confirmations alone cannot test an eventual-ascertainment estimate. Retain prior center, width, and weights; update only the frozen-series CFR and recency arithmetic in the main distribution. Do not treat repeated qualitative observations as independent likelihood evidence.

## Self-check

Output: [forecasts/underreporting/2026-11-10_full.csv](../forecasts/underreporting/2026-11-10_full.csv). The executed validator confirms **6 rows**, exact requested header, no horizon columns, DRC only, correct forecast/anchor dates, unique metric/quantity pairs, and all 114 numeric cells regenerated. Reporting rates are in (0,1], underreporting rates in [0,1), and factors ≥1 for every bound and median. Every row has lo90≤lo80≤…≤lo10≤median≤hi10≤…≤hi90. All complementary and reciprocal quantile transforms hold exactly before rounding and are compatible with the rounding bins afterward. Sources, parameter rationale, arithmetic, metric differences, prior comparison, code, and all unrounded values are recorded. Current-outbreak case/death figures come only from the repository; every retained web input is dated and linked. This is an eventual-ascertainment nowcast separate from reporting delay and any future count or spillover forecast.
