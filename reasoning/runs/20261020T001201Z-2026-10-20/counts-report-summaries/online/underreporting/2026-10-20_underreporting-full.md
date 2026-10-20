# DRC permanent-underreporting nowcast — 2026-10-20

Forecast date **2026-10-20**; shared information cutoff **2026-10-20T00:35:36Z**, from the user-supplied pipeline runtime contract. Anchor **2026-10-18**: **9,552 confirmed cases and 4,602 confirmed deaths**, both observed on that date in `data/processed/DRC_numerical_data_daily.csv`. This is the latest eligible row with either cumulative confirmed field populated. Country is DRC only.

The target is the fraction of true symptomatic BDBV cases with onset through the anchor, or attributable deaths occurring through the anchor, that are **ever** reported as confirmed. True cases include people never tested; asymptomatic infections have no symptom-onset date and are outside this case denominator. Eventual reports arriving after the anchor count as reported. The CSV estimates permanent ascertainment, with no horizons and no estimate of reporting delay.

These are evidence-elicited uncertainty distributions. Available data do not identify absolute ascertainment: there is no representative all-case denominator, linked independent enumeration for capture-recapture, or complete event/report-date linkage. Intervals express model and judgment uncertainty, not calibrated frequentist coverage or a fitted Bayesian posterior.

## Reproduction, input selection, and provenance

Run `python reasoning/code/2026-10-20_underreporting.py` from `/work`, then `python reasoning/code/2026-10-20_validate_underreporting.py <CSV path> <audit path>`. The generator uses only Python's standard library, preserves existing outputs with the next `_vN` suffix, and writes all 114 numeric CSV values by inverse-beta computation and exact transforms. It also computes this report's result tables and diagnostics.

- CSV: `forecasts/underreporting/2026-10-20_full.csv`.
- Generator: [code/2026-10-20_underreporting.py](code/2026-10-20_underreporting.py).
- Full-precision audit, parameters, arithmetic, input hashes, and source URLs: [2026-10-20_underreporting-audit.json](code/2026-10-20_underreporting-audit.json).
- Independent validation: [code/2026-10-20_validate_underreporting.py](code/2026-10-20_validate_underreporting.py). Its saved result is appended to the audit after validation.

Directory discovery found the four cumulative `*_summary.json` files to be newer than the dated September run logs. Each summary has report histories reaching **19 October**, before the cutoff. Only population-level surveillance, access, and geography findings were used. Entries below are zero-based list indices; historical descriptions were not mistaken for new observations. No underlying operational reports were needed.

The sole reference for national case/death figures is `data/processed/DRC_numerical_data_daily.csv`. Its metadata, `data/processed/DRC_numerical_data_daily_metadata.json`, attributes the anchor to INSP fallback SitRep 157, data 18 October, published 19 October in the summary histories: [INSP source URL recorded in repository](https://insp.cd/sitrep-n157-mve-bdbv-18-10-2026/). This URL is provenance, not a separately fetched count source. Metadata documents a 11 October case discrepancy (parser 9,065 versus retained series 9,066); the series controls. Missing confirmed fields on 7–8 October and reconciliations are reporting issues, not evidence of permanent omission.

Sources reviewed: `data/context-summaries/context_summary.json` (especially 18, 28, 37, 63, 126, 134, 141, 181, 240, 252, 302, 306, 338, 346, 349, 352); `data/npi-summaries/npi_summary.json` (3, 4, 13, 148); `data/spread-summaries/spread_summary.json` (79, 82–84, DRC geography); and `data/pharma-summaries/pharma_summary.json` (0, free-care access context only). New observations through 18 October were published on or before 19 October. Community-death share entry 141 ends on 4 October and has a null publication date; `data/context-summaries/screened_reports.json` records screening of that WHO report on 10 October, establishing pre-cutoff availability. It is carried forward as old evidence, not a new worsening.

Mounted prior files are `reasoning/2026-10-13_underreporting-full.md` and `prior_forecasts/underreporting/2026-10-13_full.csv`. Earlier scripts and earlier forecasts referenced inside that reasoning are not mounted and are not claimed as independently reproduced. The current run's date/cutoff comes from this task's runtime contract, not a missing `run-context.json` or filesystem clock.

## Bounded external epidemiological context

All external inputs were retrieved on 20 October 2026, restricted to publications preceding the issue cutoff. Current-outbreak web counts were excluded; only the following historical or methodological findings enter interpretation:

1. [WHO Disease Outbreak News, 8 June 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON606): historical reported Bundibugyo CFRs around 30% and 50%. They are selected reported-outcome benchmarks, not known true CFRs for DRC.
2. [Dalziel et al., PLOS Neglected Tropical Diseases, 22 January 2018](https://journals.plos.org/plosntds/article?id=10.1371/journal.pntd.0006161): Ebola reporting varies across place and time; published reporting estimates summarized there span 0.33–0.83. This supports broad uncertainty, not direct transport of another outbreak's reporting rate.
3. [de Padua and Akhmetzhanov, Emerging Infectious Diseases, originally published 16 September 2026](https://wwwnc.cdc.gov/eid/article/32/10/26-1175_article): reanalysis of Uganda 2007 estimated adjusted CFRs of 31.4% (95% credible interval 21.8–42.8%) before and 25.1% (16.3–34.6%) after intervention, and 15% underascertainment. This historical estimate is much less omission than our DRC center and cautions against assuming all BDBV outbreaks have the same ascertainment. The differently situated historical outbreak is not a national DRC denominator; these estimates are sensitivity comparators only. No transmission parameter or biological-methods material is used.

The third source is newly considered in this run but was already published before the prior issue: it is not new current-outbreak evidence. It strengthens the uncertainty/transferability caveat, rather than creating a numerical likelihood or a forced change toward historical completeness.

## CFR arithmetic and separation from reporting delay

Apparent confirmed CFR is `4602/9552 = 0.481784` (**48.18%**), versus `0.482958` at the prior 10 October anchor. Since then the series added **574 cases and 266 deaths**, and CFR changed by **-0.1174 percentage points**. These are newly reported totals, not event incidence or outcomes of one linked cohort.

Recorded recoveries are **2550** and the unresolved field difference is `9552−4602−2550 = 2400` (**25.13%**). This includes incomplete outcome records; it is not an estimate of future deaths. We do not use `deaths/(deaths+recoveries)` as true CFR.

For a diagnostic only, let `r_c,r_d` be eventual reporting rates, `L_c,L_d` be eventual/current reporting-completion multipliers for events already occurring through the anchor, and `m` be the fraction of eventual fatal outcomes in the onset cohort already occurring by the anchor. Then an illustrative eventual CFR is `D/C × r_c/r_d × (L_d/L_c)/m`. This explicitly allows future outcomes and late reports, without adding either to permanent underreporting. Event/report linkage and these timing quantities are unavailable, so this equation cannot identify either reporting rate.

At the marginal reporting medians, the delay-unadjusted corrected ratio is **38.01%**. Named maturity scenarios `m = 1.00, 0.95, 0.90`, with balanced reporting completion, imply **38.01%, 40.01%, 42.23%**. Allowing the named relative completion scenarios `L_d/L_c = 0.90, 1.00, 1.10` gives **34.2–46.5%**. These are sensitivity assumptions, not estimated disease timing or reporting delays, and do not change CSV values. The resulting range is broadly consistent with WHO's historical range; some scenarios exceed the newer Uganda study's upper interval, emphasizing uncertain transportability.

With matched timing, the historical 30–50% CFR range would imply relative rates `r_c/r_d = 0.30/0.481784 to 0.50/0.481784 = 0.623–1.038`. It cannot determine absolute capture. Elevated apparent CFR weakly favors omission of less severe cases, but severe outcomes, death omission, and censoring can produce different explanations. Therefore CFR checks the centers and supplies direction, not spurious precision. Marginal distributions do not specify a joint case/death distribution, and this ratio of medians is not a posterior median CFR.

## Ascertainment signals and their combination

| Signal and repository locator | Value and arithmetic | Direction, magnitude, and role |
|---|---|---|
| Incomplete contact listing: context 181 | On 10 August, about 8 contacts listed per detected case versus 40–60 expected: `8/60–8/40 = 13.3–20.0%`; source-estimated actual tracing coverage 12–18%. | Strong historical negative case signal retained in the prior center. Conditional, stale, and not a true-case reporting denominator; no fresh decrement. |
| Contact follow-up: NPI 3; context 18 | 18 October: `25164/32744 = 76.85%`, 18.15 percentage points below the 95% target. Prior 10 October: `15672/19346 = 81.01%`; apparent decline 4.16 points. Bunia: `936/3599 = 26.01%`. | Moderate negative case update signal, but province coverage changed (prior excluded Ituri). It is not a matched national comparison. Supports only a small cumulative case revision. |
| Community alerts: context 134 | North Kivu, 11–15 October: 40.9, 66.9, 72.2, 86.3, 40.5% of expected alerts; unweighted mean 61.36%. Prior 10 October: `396/650 = 60.92%`. | Persistent substantial detection gap, with some improvement and high volatility. Target alerts include non-Ebola illness/death; improvement attenuates the case decrement, not a direct capture multiplier. |
| Reporting and processing: context 252, 28, 181 | Ituri activity reporting `10/28 = 35.71%` on 12 October versus `11/28 = 39.29%` on 10 October. Investigation coverage 98.7% among reporting provinces on 18 October, with outstanding investigations in Nyankunde/Mongbwalu. | Mixed: sparse upstream submissions but strong processing after recognition. Activity reports do not enumerate true cases. Missing submissions and pending investigations get zero automatic permanent-loss adjustment. |
| Access, refusal, and care seeking: context 37, 126, 302, 306, 338, 346, 349 | Refusal affected `4/5 = 80%` of validated live alerts at Ituri control points on 11 October, and half on 16–17 October; tiny selected denominators. New summaries describe disrupted access, reduced service attendance, unpaid surveillance staff, and continued community resistance. | Moderate negative support for both metrics, especially less severe cases whose illness may never enter surveillance. Neither national mild-case loss nor eventual outcomes of refusals are measured. Confirmed abscondments remain confirmed cases. |
| Community deaths: context 141 | Latest eligible share is 67.0% for 28 September–4 October, versus 64.1% and 61.3% in prior weeks. No newer share was found. | Strong persistent warning for death capture, but these deaths were already confirmed. The share is not a missed-death percentage; it was already included in the prior death center and is not penalized again. |
| Burial failures: NPI 4; context 63 | Ituri on 13, 15, 16, 17, 18 October: `(32+24+31+9+21)/(113+102+99+89+76) = 117/479 = 24.43%`. Prior 8–10 October: `(32+26+23)/(99+91+108) = 81/298 = 27.18%`. Latest: `21/76 = 27.63%`. | Strong negative baseline signal, no clear new deterioration in available episodes. Days without explicit failure counts were excluded, not set to zero. Repeated alerts, non-Ebola deaths, and unknown confirmation outcomes prevent conversion to a permanent death-loss fraction. |
| Active death reporting and deferred burials: NPI 148; context 240, 352 | North Kivu on 18 October: `62/(55+47) = 60.78%` completed, 40 deferred; Bas-Uele low community-death notification persists on 12 October. | Fatal illness and active death-alert systems support a higher death than case center, while incomplete notification keeps death uncertainty wide. The 40 deferred episodes belong to delay unless proven permanently lost. No added loss from backlog. |
| Suspected cases never confirmed: processed CSV | Latest suspected cumulative case field: 282 on 2026-08-05; suspected death field: 91 on 2026-07-11. Current suspected isolation field: 937. | No linked final dispositions or true-BDBV fraction. Labels and historical values are not a cumulative register of permanent omissions. No quantitative loss assigned; uncertainty retained. |
| Geography and access counterweights: spread 83–84; pharma 0 | Newly documented Nord Ubangi/Wapinda involvement in the 16 October report, published 17 October; source has conflicting September/October introduction dates. Free-care support reported for 16 October is a possible access improvement. | More heterogeneous ascertainment supports caution on case capture; the unresolved introduction date is not imputed. No separate geographic multiplier, no imported cases from other countries, and no assumed numerical effect of free care. |

These signals overlap. Their ratios have different denominators and are **not multiplied together**, treated as independent samples, or equated to permanent reporting rates. Net effects are deliberately small relative to the local process gaps because the target is cumulative over the outbreak and many gaps can resolve through late reporting.

**Cases:** `prior_mean=0.42`, `net_evidence_update=-0.01`, hence mean **0.41**. The one-percentage-point revision is an explicit judgment for weaker follow-up, recurring refusal/access barriers, and newly documented geographic heterogeneity, attenuated by some alert improvement and active response. Its magnitude is not an estimated regression coefficient. Keep `concentration=9` because additional process observations do not identify true completeness.

**Deaths:** `prior_mean=0.51`, `net_evidence_update=0.00`, hence mean **0.51**. No new community-death share is available and pooled burial-failure episodes do not clearly worsen, so repeating the prior's negative revision would double-count evidence. Keep `concentration=8`: death visibility and active notification favor greater capture than cases, but inaccessible community deaths and refusal leave large uncertainty. The ordering is a central judgment, not a claim that deaths are better captured everywhere.

No measured coefficient is assigned to mild presentation, unsafe burials themselves, suspected cases lacking final disposition, free care, or administrative count harmonization. Their relevant high-level implications are incorporated once into the centers/uncertainty; unknown quantities remain unknown. A representative linked ascertainment study could move these estimates substantially.

## Distribution and quantiles

For each metric, `r ~ Beta(alpha, beta)`, with `mu = prior_mean + net_evidence_update`, `alpha = mu × concentration`, `beta = (1−mu) × concentration`. Concentration is a judgmental width parameter, not a sample size.

| Metric | Prior mean | Net revision | Current mean | Concentration | Alpha | Beta |
|---|---:|---:|---:|---:|---:|---:|
| cases | 0.42 | -0.01 | 0.41 | 9 | 3.69 | 5.31 |
| deaths | 0.51 | +0.00 | 0.51 | 8 | 4.08 | 3.92 |

For probabilities `p = 0.05, 0.10, …, 0.95`, let `Q(p)` be the inverse beta CDF. The generator computes the 19 reporting quantiles once, then reverses that array for the decreasing transforms:

- `reporting_rate(p) = Q(p)`.
- `underreporting_rate(p) = 1 − Q(1−p)`.
- `underreporting_factor(p) = 1 / Q(1−p)`.

These match `lo90,…,lo10,median,hi10,…,hi90` exactly. Every CSV number is computed from this method, with rates rounded to three decimals and factors to two. Full-precision values are saved in the audit, enabling traceability of every bound without relying on rounded reciprocals.

| Metric | p05 | p25 | p50 | p75 | p95 |
|---|---:|---:|---:|---:|---:|
| cases | 0.165936221 | 0.294668560 | 0.403056749 | 0.518341733 | 0.677978130 |
| deaths | 0.233878445 | 0.389312411 | 0.510873177 | 0.631557240 | 0.783113364 |

## Results and comparison with mounted prior

| Metric | Median reporting | Never-reported share, median (90%) | Factor, median (90%) | Anchor-scaled total, median (90%) |
|---|---:|---:|---:|---:|
| cases | 0.403057 | 0.597 (0.322–0.834) | 2.48 (1.47–6.03) | 23,699 (14,089–57,564) |
| deaths | 0.510873 | 0.489 (0.217–0.766) | 1.96 (1.28–4.28) | 9,008 (5,877–19,677) |

Context totals are `reported anchor / r`. They are **delay-unadjusted scaling illustrations**, not fully corrected onset/death-date counts: pending confirmations would require an additional completion correction from the separate late-reporting task. No future death is included in the death target. Totals are absent from the CSV.

The mounted 13 October estimate used a 10 October anchor of 8,978 cases and 4,336 deaths. Its case factor was **2.42 (1.45–5.76)** and death factor **1.96 (1.28–4.28)**. Later confirmations increased while apparent CFR changed little. That is consistent with continuity of the relative correction, but does not validate permanent underreporting: no true-case or true-death denominator has since been observed. It would be incorrect to score the prior factors against new confirmed totals or treat the report increments as evidence that the prior omissions were all recovered.

Changes this run: case mean falls from 0.42 to 0.41; death mean stays 0.51; both concentrations are unchanged. The community-death share is explicitly recognized as stale, burial-failure arithmetic is refreshed, and the newly considered historical BDBV reanalysis broadens the discussion of transferability. The new date ambiguity in geographic summaries and minor 11 October parser discrepancy are retained as limitations, not converted into extra undercount.

Center sensitivity with concentration fixed: moving the case mean by −0.03/+0.03 changes its median factor to **2.70/2.30**; for deaths, **2.09/1.84**. These alternatives are diagnostic only; the CSV contains one distribution per metric.

## Uncertainty and self-check

Dominant uncertainties are the unseen denominator, selection toward severe illness, shifting provincial reporting scope, inaccessible communities, repeat burial-alert episodes, unknown eventual dispositions, incomplete outcomes, and event/report-date mismatch. The historical CFR comparisons constrain interpretation weakly and do not prove the case/death centers. Pending reports are never automatically counted as permanent loss.

The generator checks six rows, the exact 24-column requested header, all metric/quantity combinations, full-precision probability inversion, domain restrictions, and quantile ordering. The independent validator checks the saved CSV, verifies all 114 values against the audit, independently integrates the beta density to check quantiles, and tests median/bound transform coherence within the exported rounding cells. Required domains are reporting `(0,1]`, underreporting `[0,1)`, and factor `≥1`; order is `lo90 ≤ … ≤ lo10 ≤ median ≤ hi10 ≤ … ≤ hi90`. No horizon columns appear. The accompanying validation result records pass/fail; evidence-based case/death differences, count provenance, web URLs/publication dates, parameter choices, and every numeric transformation are documented above and in the cited code.
