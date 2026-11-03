# DRC eventual-confirmation underreporting nowcast — 3 November 2026

The estimated median shares of true symptomatic cases and true BDBV deaths that are **never reported as confirmed** are **52.9% for cases** and **36.2% for deaths**. These are broad, assumption-dependent ascertainment distributions, not measured undercounts or calibrated confidence intervals. Aggregate confirmed totals cannot identify absolute completeness without an independent denominator.

## Target, cutoff, and repository evidence

The runtime contract in [run-context.json](../run-context.json) fixes the forecast date at **2026-11-03** and the shared information cutoff at **2026-11-03T00:50:55Z**; [bundle-metadata.json](../bundle-metadata.json) gives the same availability time. The newest eligible date in the required reference series, [DRC_numerical_data_daily.csv](../data/processed/DRC_numerical_data_daily.csv), on which either cumulative confirmed metric is reported is **2026-10-31**. Both are observed that day: the case anchor is **10,467 confirmed cases** and the death anchor is **5,103 confirmed deaths**. Therefore the crude confirmed CFR is

```text
O = 5,103 / 10,467 = 0.4875322442 = 48.7532%.
```

No web case or death total is used. The repository series is the sole source of all current-outbreak case/death figures in this analysis.

The case target is all true symptomatic BDBV cases in DRC with onset through 31 October, whether or not ever tested. The death target is all true BDBV deaths in DRC occurring through that date. Asymptomatic infections do not have a symptom-onset date and are outside the case target. Events that are pending but eventually confirmed count as reported, not underreported. Deaths occurring after the anchor are outside the death target. This is a present-state eventual-ascertainment nowcast, with no horizons or future count forecast.

At the anchor the reference series also contains **2,824 recoveries** and an **isolation stock of 980**. The stock is `980 / 10,467 = 9.363%` of cumulative confirmations, but it is neither a true-case denominator nor a count known to be permanently omitted. The residual `10,467 − 5,103 − 2,824 = 2,540` is not a linked cohort of unresolved outcomes; likewise, `5,103 / (5,103 + 2,824) = 64.374%` is not used as a completed-cohort CFR.

Other surveillance columns do not support an undercount denominator. The latest nonmissing suspected-case and under-investigation values are **282** and **14,673**, both on 5 August, while the latest suspected-death value is **91** on 11 July. These series are nonmonotone despite some column names saying cumulative, and they have no linked final classifications. They cannot be converted into true unreported cases or deaths.

[Repository metadata](../data/processed/DRC_numerical_data_daily_metadata.json) says the direct source-file summaries stop on 29 October at 10,351 cases and 5,026 deaths, while its INSP fallback supplies the 31 October anchor. It also records a stale `checked_at` date and older summaries for several auxiliary fields. The reference CSV—not those summaries—is authoritative for this task. The discrepancy motivates harmonization uncertainty but not an extra permanent-loss penalty. Missing death data on 30 October are treated as missing, not zero.

## Bounded external evidence

Only population-level epidemiological and surveillance findings published no later than the cutoff were retained. All sources were accessed 3 November 2026. Operational biological and clinical material was excluded.

- [WHO Disease Outbreak News, 23 October 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON622): the prior BDBV outbreaks had reported CFRs of about 30% and 50%; WHO also described a high share of deaths occurring in communities and incomplete contact follow-up. Its current-outbreak case/death numbers are not imported.
- [ECDC public-health event update, 28 October 2026](https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-10-28): **84.5% of identified contacts** were under follow-up as of 26 October, and DRC totals remained under continuous review and harmonization. Its current-outbreak case/death numbers are not imported.
- [WHO surveillance feature, 30 September 2026](https://www.afro.who.int/countries/democratic-republic-of-congo/news/surveillance-strengthens-ebola-response-democratic-republic-congo): surveillance expansion coexisted with reluctance among some families to report illness or accept investigation. No web outbreak totals are used.
- [WHO trust feature, 26 October 2026](https://www.afro.who.int/countries/democratic-republic-of-congo/news/ebola-response-disinformation-kills-care-saves-lives): disinformation and fear can delay or deter care seeking. Individual clinical details are excluded.
- [Atkins et al., BMJ, 16 March 2015](https://www.bmj.com/content/350/bmj.h1115): crude CFR can be biased by preferential ascertainment of severe cases and by outcome/reporting delay. No numerical undercount is transferred.
- [Izudi and Bajunirwe, published online 27 October 2023](https://pubmed.ncbi.nlm.nih.gov/37992431/): a historical meta-analysis reported a BDBV CFR of **32.8% (95% CI 25.8%–40.2%)**. This is a reported outbreak CFR rather than an identified fatality probability among all true symptomatic cases, so it informs a sensitivity rather than directly replacing the main mixture.
- [Gignoux et al., Emerging Infectious Diseases, December 2015](https://wwwnc.cdc.gov/eid/article/21/12/15-0756_article): overlapping independent lists can support capture–recapture estimation, and a historical setting showed substantial omission. Its magnitude is not transported to this outbreak because the repository has no second person-level list and the settings and definitions differ.

The newly available ECDC contact-follow-up observation points toward some surveillance improvement since the prior issue. It does not reveal whether unreached contacts became cases, whether those cases were later found, or what fraction was permanently lost. It therefore supports no calibrated shift in cumulative eventual completeness. No representative symptomatic-case survey, serosurvey aligned with this target, independent overlapping case lists, linked event histories, or excess-mortality denominator is mounted. Capture–recapture, direct CFR deconvolution, and back-calculation cannot identify absolute completeness from the available single aggregate series.

## Signal triangulation

| Signal | Value available under the evidence rules | Direction and model treatment |
|---|---|---|
| Apparent versus expected CFR | Repository crude CFR **48.7532%**; main true symptomatic-fatality mixture 25%–55%, centered at 40%; historical reported benchmarks about 30%–50%, with 32.8% historical meta-analytic sensitivity. At central fatality, `0.40 / O = 0.820459`. | The high apparent CFR supports lower case than death capture at the center, consistent with preferential detection of severe illness. CFR, maturity, care context, and selective reporting are confounded, so this signal gives a relative—not absolute—constraint. |
| Deaths not yet occurred among recent cases | Seven-, 14-, and 21-day reported case shares are **4.806%**, **9.668%**, and **14.226%**. With 25%, 50%, or 75% of recent eventual fatal outcomes not yet realized, maturity spans **0.8933–0.9880** across scenarios; the central 14-day/50% value is **0.951658**. | Prevents future deaths among recent cases from being misread as missed cases. It modestly lowers the inferred case/death reporting ratio. Future deaths are not added to the anchor. |
| Community deaths and unsafe burials | WHO describes a high community-death share, but the repository has no community-death or burial denominator; no permitted numeric share of true deaths or unsafe burials is available. | Supports a broad death-completeness distribution and the possibility of missed deaths. No invented share or separate multiplier is applied; a community death already recorded as confirmed is captured, not missed. |
| Contact-follow-up gaps | ECDC reports **84.5%** of identified contacts under follow-up as of 26 October, improved from the earlier WHO description but still incomplete. No linked eventual-case outcomes exist. | Suggests potential missed case detection, but a missed follow-up is neither a case nor necessarily a permanent omission. It produces **zero numerical shift** and argues against narrowing uncertainty. |
| Suspected cases never tested/resolved | Anchor isolation stock **980**; older auxiliary values above; no linked status history or true-case yield. | Could conceal cases, noncases, and pending reports. Magnitude cannot be identified, so no stock-to-undercount conversion is made. |
| Care seeking, distrust, and mild presentation | WHO qualitatively documents reluctance, fear, and surveillance expansion; no measured mild-case fraction or permanent nonattendance rate. | Lower visibility of mild illness is represented once through CFR/capture scenarios. Distrust supports lower completeness and broad intervals but no separately estimated multiplier. |
| Insecurity, access gaps, and abscondment | General access constraints persist in the cited surveillance context; no usable repository rate of access failure or abscondment is available. | Supports broad uncertainty for both metrics. Abscondment magnitude is unassessable and gets no numeric penalty. |
| Harmonization and reporting timing | ECDC says counts are under continuous review; repository metadata and missing dates show harmonization issues. | Use the frozen cumulative reference series and include relative notification timing as a nuisance scenario. Pending reports are not classified as permanent omissions. |

Recent-case arithmetic uses the last nonmissing cumulative case value at or before each boundary, with no interpolation:

| Window | Boundary/base date | Increment | Share of anchor cases |
|---|---|---:|---:|
| 7 days | 2026-10-24 | `10,467 − 9,964 = 503` | `503 / 10,467 = 0.0480557944` |
| 14 days | 2026-10-17 | `10,467 − 9,455 = 1,012` | `1,012 / 10,467 = 0.0966848190` |
| 21 days | 2026-10-10 | `10,467 − 8,978 = 1,489` | `1,489 / 10,467 = 0.1422566160` |

These signals overlap causally, so they are combined in one joint scenario model rather than multiplied as independent penalties.

## Reproducible model and judgment calls

Generator and validator: [reasoning/code/underreporting_nowcast_2026-11-03.py](code/underreporting_nowcast_2026-11-03.py). Machine-readable audit: [reasoning/code/2026-11-03_underreporting-audit.json](code/2026-11-03_underreporting-audit.json). The audit contains every parameter, all 135 mixture components, source-series hash, evidence arithmetic, unrounded quantiles, sensitivities, prior reconstruction, and validation results. No forecast quantile is typed into the script.

Let `R_C` and `R_D` be eventual confirmed reporting fractions for cases and deaths; `F` be true eventual fatality among all symptomatic cases with onset through the anchor; `M` be the share of those eventual fatal outcomes that has already occurred by the anchor; and `H = L_D/L_C`, the relative fraction of eventual eligible death versus case reports already notified. Under approximately stable cumulative capture across contributing cohorts,

```text
O ≈ F × M × H × R_D / R_C
K = F × M × H / O
R_C = K × R_D
M = 1 − u × recent_reported_case_share(window).
```

`M` concerns outcomes not yet occurring and `H` concerns eligible reports not yet arriving. Neither is a permanent-loss rate. They are nuisance variables used only to avoid confusing timing with underreporting.

At central inputs,

```text
M = 1 − 0.50 × (1,012 / 10,467) = 0.9516575905
K = 0.40 × 0.9516575905 × 1 / 0.4875322442 = 0.7807956104
R_C at central R_D = 0.64 × 0.7807956104 = 0.4997091907.
```

The mixture median is not this plug-in value because mixture quantiles are nonlinear.

| Named parameter in code | Main value | Basis and interpretation |
|---|---|---|
| `death_reporting_prior_median` | 0.64 | Elicited eventual death completeness. Fatal events are centrally more visible than mild cases, while community deaths and access/trust gaps allow substantial loss. No independent death denominator identifies the center. |
| `death_reporting_logit_sd` | 1.05 | Deliberately broad logit uncertainty; before feasibility conditioning this is roughly 24%–91% reporting over a central 90% range. |
| `true_cfr_scenarios` | 0.25, 0.30, 0.40, 0.50, 0.55 with weights 0.05, 0.20, 0.50, 0.20, 0.05 | Historical 30%–50% reported range, widened because reported CFR is not true symptomatic fatality. The historical 32.8% estimate is tested separately. |
| `recency_window_days` | 7, 14, 21 with weights 0.25, 0.50, 0.25 | Coarse report-date proxies for recent onset cohorts; not fitted delay distributions. |
| `recent_outcome_unrealized_share` | 0.25, 0.50, 0.75 with weights 0.25, 0.50, 0.25 | Elicited fraction of eventual fatal outcomes not yet occurred among cases in the selected recent window. |
| `relative_notification_fraction` | 0.85, 1, `1/0.85` with weights 0.20, 0.60, 0.20 | Symmetric multiplicative uncertainty in relative notification timing; not permanent loss. |
| `new_qualitative_evidence_logit_shift` | 0 | Improved contact follow-up and persistent barriers are not an eventual-completeness denominator; no shift or narrowing is identifiable. |
| `input_independence` | true before feasibility conditioning | Computational elicitation, not a claim that mechanisms are independent in reality. |
| `feasibility_rule` | condition on `R_C ≤ 1` | Impossible combinations are excluded rather than clipped, avoiding a false atom at complete reporting. |
| `cohort_assumption` | approximately stable capture | Needed to link cumulative CFR to relative reporting. Geographic/time heterogeneity is not identifiable in aggregate data. |
| `bisection_iterations` | 80 | Numerical precision only. |

The continuous prior is

```text
logit(R_D) ~ Normal(logit(0.64), 1.05²).
```

Let `G` be its CDF. For each of the `5 × 3 × 3 × 3 = 135` components `j`, with multiplier `k_j`, product weight `w_j`, and `cap_j = min(1, 1/k_j)`, feasibility-conditioned marginal CDFs are

```text
Z = Σ_j w_j G(cap_j)
CDF_cases(x)  = Σ_j w_j G(min(cap_j, x/k_j)) / Z
CDF_deaths(x) = Σ_j w_j G(min(cap_j, x)) / Z.
```

Here `Z = 0.9926007037`; **0.7399%** of prior mass is excluded. The script inverts each CDF at probabilities 0.05, 0.10, …, 0.95. For every requested percentile `p`, it computes

```text
Q_underreporting_rate(p)   = 1 − Q_reporting_rate(1−p)
Q_underreporting_factor(p) = 1 / Q_reporting_rate(1−p).
```

Thus medians map directly and interval bounds reverse. Rates are rounded to three decimals and factors to two only after transformation.

## Results, implied totals, and sensitivity

| Metric | Reporting rate, median (90%) | Never-reported share, median (90%) | Underreporting factor, median (90%) |
|---|---|---|---|
| Cases | 0.471 (0.172–0.815) | 0.529 (0.185–0.828) | **2.12 (1.23–5.83)** |
| Deaths | 0.638 (0.239–0.906) | 0.362 (0.094–0.761) | **1.57 (1.10–4.18)** |

Applying the unrounded factor quantiles directly to the reported anchors gives conditional corrected notification equivalents of **22,224 cases (12,844–61,012)** and **8,002 deaths (5,629–21,308)**, medians and central 90% ranges. These are context, not target-identifying event-time totals. If `A` anchor-eligible confirmations are still pending, the corresponding total is `(reported anchor + A)/R`, not simply `anchor/R`; this task does not estimate `A`.

| Sensitivity, all else fixed | Median case factor | Median death factor |
|---|---:|---:|
| Main | 2.12 | 1.57 |
| Equal relative notification fractions | 2.11 | 1.56 |
| Mature outcomes and equal notification fractions | 2.01 | 1.57 |
| Death-reporting prior median 0.50 | 2.68 | 2.00 |
| Death-reporting prior median 0.80 | 1.71 | 1.26 |
| Fixed true CFR 0.30 | 2.69 | 1.56 |
| Fixed historical meta-analytic BDBV CFR 0.328 | 2.46 | 1.56 |
| Fixed true CFR 0.50 | 1.63 | 1.58 |
| Wider relative notification support, 0.70 to `1/0.70` | 2.18 | 1.58 |

Absolute death completeness and true symptomatic-case fatality dominate uncertainty. The high apparent CFR, after allowing for unrealized outcomes and relative notification timing, drives lower central case completeness. Community losses, incomplete follow-up, trust/access barriers, and harmonization support broad uncertainty for both metrics, but none independently calibrates permanent omission.

## Comparison with the mounted prior

The mounted prior is [27 October reasoning](2026-10-27_underreporting-full.md), with [its CSV](../prior_forecasts/underreporting/2026-10-27_full.csv). The current generator reconstructs all **114 numeric cells and all row labels exactly** from the prior assumptions and its 24 October anchor before applying the new frozen data. This confirms continuity of the implementation, not calibration of the unobservable undercount.

From the prior anchor to the current anchor, the repository adds **503 confirmed cases** and **262 confirmed deaths**. The crude CFR rises from `4,841/9,964 = 48.5849%` to `5,103/10,467 = 48.7532%`, an increase of **0.1683 percentage points**. The isolation stock falls from 1,008 to 980. Because newly reported events reveal nothing directly about events that never appear, these updates cannot validate the prior completeness estimate.

| Metric | Prior factor, median (90%) | Current factor, median (90%) |
|---|---|---|
| Cases | 2.12 (1.22–5.82) | 2.12 (1.23–5.83) |
| Deaths | 1.57 (1.10–4.18) | 1.57 (1.10–4.18) |

The ECDC follow-up rate is new ascertainment context since the prior issue, but it is not linked to permanent case loss. Accordingly, the main elicited completeness and timing parameters are retained; the changed CFR and recency shares produce the small numerical revision. This avoids treating repeated qualitative reports as independent likelihood evidence.

## Self-check and artifacts

CSV: [forecasts/underreporting/2026-11-03_full.csv](../forecasts/underreporting/2026-11-03_full.csv). Reproduce and validate from the repository root:

```text
python -B reasoning/code/underreporting_nowcast_2026-11-03.py
```

The validation run confirms: exactly **6 rows**; exact requested header; no horizon columns; DRC only; correct forecast and anchor dates; unique metric/quantity combinations; all reporting rates in `(0,1]`, underreporting rates in `[0,1)`, and factors at least 1; monotone ordering `lo90 ≤ … ≤ median ≤ … ≤ hi90`; and complement/reciprocal transforms with reversed bounds for every quantile within formatting precision. Every CSV numeric cell is regenerated from the two reporting-rate distributions, every judgment is a named code parameter, current-outbreak case/death inputs come only from the repository, and every web input is dated and cited. The case/death difference follows from the CFR identity plus the explicit fatality, maturity, timing, and death-completeness assumptions—not from treating reporting delay as permanent underreporting.
