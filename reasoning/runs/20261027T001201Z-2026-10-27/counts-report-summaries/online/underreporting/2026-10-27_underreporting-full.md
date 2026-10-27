# DRC permanent underreporting nowcast — 2026-10-27

Forecast date: **2026-10-27**. Shared issue cutoff: **2026-10-27T00:39:54Z**, from the runtime contract. Anchor: **2026-10-24**, **9,964 confirmed cases and 4,841 confirmed deaths**, both on that date. The latest eligible nonmissing cumulative confirmed field sets the common anchor; each metric uses its latest available value on or before it.

This estimates the fraction of true symptomatic BDBV cases with onset through the anchor, and attributable deaths occurring through the anchor, that are ever reported as confirmed. People never tested are included in the true denominator. Asymptomatic infections have no onset and are outside the case target. Later confirmations count as reported: pending reports and future fatal outcomes are not permanent omissions. This is a DRC present-state nowcast, with no forecast horizons.

The distributions are structured expert elicitation informed by surveillance, not an identified statistical fit. No representative true-case denominator, linked independent capture lists, final suspected-case dispositions, or event/report linkage is available. Central intervals express judgment and model uncertainty; coverage is not empirically calibrated.

## Reproduction and provenance

Run `python reasoning/code/2026-10-27_underreporting.py` from `/work`. The standard-library generator computes beta quantiles and transforms, selects the anchor, calculates diagnostics, and writes this report and the CSV; reruns choose the next free `_vN` suffix without overwriting. Run `python reasoning/code/2026-10-27_validate_underreporting.py <CSV> <audit JSON>` to validate the saved artifact independently.

- CSV: `forecasts/underreporting/2026-10-27_full.csv`.
- Generator: [2026-10-27_underreporting.py](code/2026-10-27_underreporting.py).
- Full-precision parameters, quantiles, evidence arithmetic, source URLs and hashes: [2026-10-27_underreporting-audit.json](code/2026-10-27_underreporting-audit.json).
- Validator: [2026-10-27_validate_underreporting.py](code/2026-10-27_validate_underreporting.py).

The sole source of national case/death/recovery/suspected figures is `data/processed/DRC_numerical_data_daily.csv`. Its metadata attributes the latest row to INSP SitRep 163, dated 24 October: [repository-recorded provenance URL](https://insp.cd/sitrep-n163-mve-bdbv-24-10-2026/). Summary histories record publication on **25 October**, before cutoff. The metadata has stale July `checked_at` and 21 October component-cache dates, but explicitly records the 24 October fallback; these stale fields do not supersede the series. The prior reasoning notes a one-case parser discrepancy on 11 October; the series value 9,066 remains authoritative. Missing confirmed fields on 7–8 October are not zero counts or permanent loss.

Directory discovery found the cumulative context, NPI, pharma and spread `*_summary.json` files newer in content than September run logs. Their maximum nonnull report-history dates are {"context": "2026-10-25", "npi": "2026-10-25", "pharma": "2026-10-25", "spread": "2026-10-25"}. Only population surveillance, access, and geography content was used; operational biological and clinical content was excluded. Below, entry indices are zero-based. Context entry 141's new WHO community-death share has a null publication date, but `data/context-summaries/screened_reports.json` records the 19 October WHO file as screened on **22 October**. That establishes availability before cutoff without inventing a publication date. New INSP observations through 24 October are published by 25 October. No after-cutoff evidence is used.

Mounted prior: `reasoning/2026-10-20_underreporting-full.md` and `prior_forecasts/underreporting/2026-10-20_full.csv`. The scripts referenced inside that prior are not mounted; this run implements and validates its own computation.

External context, retrieved **27 October 2026**, limited to publications before cutoff:

1. [WHO Disease Outbreak News, 8 June 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON606): historical reported Bundibugyo CFRs of 30% and 50%. Only this historical benchmark is used; no current-outbreak web figures enter the model. These are reported-case CFRs, not measured true-population CFRs.
2. [Dalziel et al., PLOS Neglected Tropical Diseases, 22 January 2018](https://journals.plos.org/plosntds/article?id=10.1371/journal.pntd.0006161): substantial spatial/temporal reporting heterogeneity and summarized estimates spanning 0.33–0.83. This supports broad uncertainty and caution about transferring estimates. No biological methods are used and no historical reporting estimate is treated as a DRC likelihood.

## Evidence and arithmetic

Confirmed CFR = `4841/9964` = **48.58%**, compared with **48.18%** at the prior 18 October anchor; change **+0.407 percentage points**. Newly reported totals increased by **412 cases and 239 deaths**. These are reporting increments, not event incidence or linked-cohort outcomes. Recorded recoveries are **2670**; `C−D−recoveries = 2453` (24.62%). Unresolved records do not identify future deaths; death/(death+recovery) is not used as true CFR.

| Signal, repository locator | Value / arithmetic | Direction, rough magnitude and use |
|---|---|---|
| Apparent CFR; processed series | 48.58%; with matched timing, historical 30–50% implies relative rates `r_case/r_death = .30/CFR to .50/CFR = 0.617–1.029` | Weak support for more missed nonfatal cases, but compatible with several true CFRs and timing patterns. Cannot identify absolute reporting. Used as a coherence check, not a fitted denominator. |
| Contact follow-up; NPI 3, context 18 | `32697/37552 = 87.07%` on 24 October versus `25164/32744 = 76.85%` on 18 October: +10.22 points; still 7.93 points below 95% | Moderate favorable new case signal, attenuated by changing reporting provinces, incomplete listing, and local gaps including zero follow-up in Kayna and Manguredjipa. This is daily follow-up among listed contacts, not eventual case capture. |
| Contact listing; context 181 / prior evidence | Historical August benchmark about 8 contacts per detected case against 40–60 expected: `8/60–8/40 = 13.3–20.0%` | Strong baseline upstream gap; stale, already reflected in prior. Zero fresh decrement. Not the reporting rate of true cases. |
| Community alerts; context 134 | North Kivu 19–23 October: 29.4, 58.9, 67.7, 76.3, 68.5% of expected; unweighted mean `60.16%`; earlier 11–15 October mean 61.36% | Moderate persistent case-detection concern; little clear sustained change. Expected alerts include non-BDBV events. No national capture multiplier. |
| Investigation and activity reporting; context 181, 252 | Investigation 98.7% on 18 October (prior), 81.8% on 23 October, 88.4% on 24 October; latest 10/28 = 35.71% Ituri engagement-report completeness | Negative visibility signal; the 18→24 comparison falls 10.3 points but scope changes to four reporting provinces. Outstanding investigations and missing submissions may arrive later: zero automatic permanent-loss penalty. |
| Community deaths; context 141, screening metadata | 61.1% of confirmed deaths in 12–18 October, versus 67.4% preceding week: −6.3 points. Prior nowcast's latest available share was 67.0% for 28 September–4 October | Still a strong baseline warning for death capture, but favorable new composition evidence. These deaths are already confirmed, so 61.1% is not a missed-death fraction. Lower share need not mean better overall ascertainment. |
| Burial failures; NPI 4 | Explicit failure counts on 19, 20, 21, 24 October: `(21+22+23+22)/(115+86+87+78) = 88/366 = 24.04%`; prior 117/479 = 24.43% | Strong persistent death ascertainment concern, no material worsening. These are alert episodes, potentially repeated/non-BDBV, not unique missed deaths. Exclude days without explicit failure counts. 19 October totals do not reconcile; no residual imputed as failure. |
| Deferred burials; NPI 4, 148; context 352 | Ituri separately deferred 10 and 13 requests on 20–21 October. North Kivu's 24 October deferred tally does not reconcile with requests/completions | Delay or data-quality signal only. Zero direct permanent-loss adjustment; no burial implementation detail used. |
| Refusal, distrust and access; context 37, 252, 338, 400, 405, 406 | Two of three suspected patients at selected Ituri control points refused transfer on 21 October; Bunia engagement strike on 20 October; threats on 22 October; hidden sick people subsequently identified on 23 October; refusal and a service suspension on 24 October | Moderate negative support for both metrics. Tiny selected refusal denominator cannot scale nationally. Recovered hidden cases are evidence of detection as well as barriers; confirmation status unknown. No quantitative mild-case fraction or final outcome of refusal. |
| Access counterweight; pharma 0 | 20/23 October summaries describe expanded support for free care in Ituri, published 21/24 October | Qualitatively favorable care-seeking/access signal; no measured reporting effect, so no distinct multiplier. |
| Geographic heterogeneity; spread 84, 87 | Ongoing Wapinda involvement and a renewed Mahagi episode reported 21 October/published 22 October; Wapinda introduction date remains inconsistent | Supports heterogeneity and wide intervals, not a national count adjustment. Other countries excluded. No independently extracted case count is added to the series. |
| Suspected cases and deaths; processed series | Latest suspected cumulative case field 282 on 2026-08-05; suspected death field 91 on 2026-07-11; suspected isolation field 1008 on anchor | Stale/nonmonotone suspected fields and missing final dispositions cannot enumerate true cases never confirmed. Pending suspected records are not counted as permanent loss. |

No available linked data quantify cases that were never tested, missed mild illness, permanently unreported unsafe burials, or final dispositions of abscondments/refusals. Already confirmed people remain confirmed even if later lost to care. Count harmonization and deferred activity are not loss by default. Process ratios have different, overlapping denominators: multiplying them or treating them as independent binomial samples would give false precision.

## One distribution per metric and judgment parameters

Use `r ~ Beta(alpha, beta)` where `mu = prior_mean + net_evidence_update`, `alpha = mu*k`, `beta = (1−mu)*k`. The prior is an elicited starting point, not a measured frequency. Fresh mixed evidence supports **no net center revision**, and does not supply an independent denominator with which to narrow uncertainty. The zero updates are explicit expert judgments, not fitted coefficients or claims of precisely offsetting numerical effects.

| Metric | prior_mean | net_evidence_update | concentration k | alpha | beta |
|---|---:|---:|---:|---:|---:|
| cases | 0.41 | 0.00 | 9 | 3.69 | 5.31 |
| deaths | 0.51 | 0.00 | 8 | 4.08 | 3.92 |

Cases retain the lower center because incomplete listing, community alert gaps and care-seeking barriers plausibly omit less severe illness. Deaths may be more visible and have dedicated reporting streams, supporting the higher center; inaccessible community deaths and refusal keep their uncertainty wide. This ordering is a central assumption, not guaranteed in each location or draw. Concentrations 9 and 8 are judgmental width controls, not effective sample sizes; they preserve broad uncertainty about absolute ascertainment. No joint case/death dependence is identified or asserted.

All numeric judgments are named in the generator's `PARAMETERS` and `SENSITIVITY`. Signal values are observations with locators, not fitted parameters. All additional signal-specific numerical adjustments are zero; correlated contextual concerns enter only the documented net update and retained width. No direct regression from process measures to permanent ascertainment is justified.

For each `p = .05,.10,…,.95`, compute `Q(p)` by inverse beta CDF. Then `reporting_rate(p)=Q(p)`, `underreporting_rate(p)=1−Q(1−p)`, and `underreporting_factor(p)=1/Q(1−p)`. These map to `lo90,…,lo10,median,hi10,…,hi90`. The same full-precision quantiles generate all three quantities; rates round to 3 decimals and factors to 2. The audit stores every unrounded value. No exported forecast value is hand-entered or read from the prior CSV.

## Results

| Metric | Reporting median | Never-reported share, median (90% interval) | Factor, median (90% interval) | Anchor-scaled total, median (90% interval) |
|---|---:|---:|---:|---:|
| cases | 0.403057 | 0.597 (0.322–0.834) | 2.48 (1.47–6.03) | 24,721 (14,697–60,047) |
| deaths | 0.510873 | 0.489 (0.217–0.766) | 1.96 (1.28–4.28) | 9,476 (6,182–20,699) |

Anchor-scaled totals are `reported anchor/r`, illustrative **without adjustment for late reporting**, not full event-date corrected totals. If eventual confirmations of already-occurring events exceed currently reported anchors, an additional late-completion multiplier is needed from the separate late-reporting task. Future deaths are outside the death target. These counts are not in the CSV.

## CFR timing sensitivity, not a delay estimate

Let `L_c,L_d` be eventual/current reporting-completion multipliers for events already occurring through the anchor, and `m` the fraction of eventual fatal outcomes in the onset cohort already occurring by the anchor. An illustrative eventual cohort fatality ratio is `(D/C)*(r_c/r_d)*(L_d/L_c)/m`. This distinguishes unoccurred outcomes and late reports from never-reported events. Without linkage none of `m,L_c,L_d` is estimated here.

At the marginal median rates with balanced late completion, corrected `D/C` is **38.33%**. Named maturity scenarios `m = 1,.95,.90` give **38.33%, 40.35%, 42.59%**. Relative completion scenarios `L_d/L_c = .90,1,1.10` jointly expand this to **34.50%–46.85%**. These broad arithmetic scenarios are not biological timing parameters, estimated delay distributions, or adjustments to the CSV. They are broadly compatible with the WHO historical reported-CFR range, which weakly checks plausibility without identifying either absolute rate. The ratio of marginal medians is not a posterior median CFR. A different true CFR could materially alter the relative ascertainment judgment.

## Comparison with prior and sensitivity

The 20 October mounted forecast anchored 18 October at 9,552 cases/4,602 deaths, with factors **2.48 (1.47–6.03)** for cases and **1.96 (1.28–4.28)** for deaths. This run independently recomputes the same marginal distributions. New confirmed totals increased and apparent CFR remained close; this does not validate permanent-loss factors because no true denominator was observed. A later report cannot distinguish a previously unseen permanent omission from an expected late confirmation without event linkage.

New evidence since that issue: substantially better listed-contact follow-up with changing scope; a newly available lower community-death share; approximately stable explicit burial-failure frequency; weaker investigation coverage; persistent refusal, strike and access problems; and additional free-care support. The balance does not justify a directional revision to cumulative ascertainment or narrower intervals. Unlike the previous run, no further case decrement is applied; the same long-standing access gaps are not penalized again.

For named center shifts ±0.03 holding concentration fixed, case median factors become **2.70/2.30**, and death factors **2.09/1.84**. This is a local elicitation sensitivity, not an alternative forecast ensemble. Structural uncertainty can be larger, as different historical ascertainment studies concern different settings and denominators.

## Self-check and limitations

Dominant limitations are the unobserved denominator, unknown final dispositions, incomplete event/report linkage, heterogeneous provincial scope, repeated alert episodes, community access barriers and uncertain transportability of historical CFRs. The numerical centers depend strongly on expert judgment; surveillance ratios alone do not identify the share never confirmed.

The generator asserts the exact 24-column header, six rows, all domains, and quantile ordering. The separate validator checks all 114 values against inverse-beta results, numerically integrates the beta density as an independent quantile check, verifies transform coherence using rounding intervals, and records results in the audit. Required domains are reporting `(0,1]`, underreporting `[0,1)`, factors `≥1`; ordering is `lo90≤lo80≤…≤lo10≤median≤hi10≤…≤hi90`. Bounds reverse under the two decreasing transforms. Country is DRC and no horizon columns appear. Every CSV value is traceable to the formula/code above. Every current-outbreak numeric input traces to the processed series or explicitly indexed in-repo population surveillance summary; every external numerical input has a URL/publication date above. Case/death differences and all judgment parameters are documented.
