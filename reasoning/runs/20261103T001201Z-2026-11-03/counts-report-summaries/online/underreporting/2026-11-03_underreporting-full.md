# DRC permanent-underreporting nowcast — 2026-11-03

Forecast date **2026-11-03**; frozen information cutoff **2026-11-03T00:50:55Z**, from `run-context.json` and the pipeline contract. Anchor **2026-10-31**: **10,467 confirmed cases and 5,103 confirmed deaths**, both reported for that date. Country is DRC only. The anchor is the latest eligible date with either confirmed cumulative field; each metric takes its last nonmissing value at or before that date.

The target is eventual confirmed reporting among all true symptomatic BDBV cases with onset through the anchor, and among all true attributable deaths occurring through the anchor. Untested cases/deaths belong in the denominators. Asymptomatic infections have no symptom-onset date and are outside this case definition. Confirmations arriving later count as reported, and future deaths are outside the death target. These are present-state distributions of permanent ascertainment, with no forecast horizons.

**This is an explicitly elicited estimate, not a statistically identified measurement of the true denominator.** The available surveillance indicators do not identify absolute permanent reporting rates. Intervals express substantial judgment and structural uncertainty, not empirically demonstrated coverage. The current evidence supports retaining the previous broad marginal distributions; it does not validate their centers.

## Reproduction and artifacts

- CSV: `forecasts/underreporting/2026-11-03_full.csv`.
- Generator: [2026-11-03_underreporting.py](code/2026-11-03_underreporting.py).
- Report template: [2026-11-03_underreporting_template.md](code/2026-11-03_underreporting_template.md).
- Full precision audit: [2026-11-03_underreporting-audit.json](code/2026-11-03_underreporting-audit.json), including parameters, all quantiles, evidence arithmetic, input hashes and source references.
- Independent validator: [2026-11-03_validate_underreporting.py](code/2026-11-03_validate_underreporting.py).

From the repository root run `python reasoning/code/2026-11-03_underreporting.py`, then `python reasoning/code/2026-11-03_validate_underreporting.py <CSV path> <audit path>`. Python's standard library is sufficient. Reruns select the next free matching `_vN` suffix for CSV, reasoning and audit, preserving existing artifacts. No forecast values are entered by hand or copied from the prior CSV.

## Sources, cutoff and evidence selection

The sole authority for national case/death/recovery/suspected totals is `data/processed/DRC_numerical_data_daily.csv`. The metadata file attributes the anchor to **INSP SitRep 170, reporting day 31 October 2026**, with this [repository-recorded provenance URL](https://insp.cd/sitrep-n170-mve-bdbv-31-10-2026/). The NPI/context histories identify publication on **1 November** and screening metadata records availability on **2 November**, before cutoff. The metadata's July `checked_at` and 29 October component-cache dates are stale; its explicit 31 October fallback agrees with the series and governs this anchor. Missing confirmed fields on 7–8 October and the missing death value on 30 October are not zeroes or permanent omissions.

Directory discovery found the cumulative `context_summary.json`, `npi_summary.json`, `pharma_summary.json` and `spread_summary.json` under the four specified summary directories; each has a maximum nonnull report-history date of **2026-11-01**, newer than the September run logs. The generator checks these dates against cutoff. Only population surveillance, access and geographic context were selected. Recent pharma entries offered no separately usable new access/financing observation after exclusion of biological/clinical content; earlier free-care access context (pharma entry 0, publication 24 October) is retained, counterbalanced by context entry 410's newer funding shortfall. No operational biological or clinical material is reproduced or used as a parameter.

Indices below are **zero-based**. Summary sources cite original report filenames and dates; they are in-repository evidence, not new web counts. Context 141's WHO observation week ends 18 October and its publication date is null, but `data/context-summaries/screened_reports.json` dates screening of `2026-10-19_afro_who_reports.pdf` to **22 October**. This establishes availability before cutoff without inventing a publication date. No after-cutoff observation enters the estimate.

Mounted prior files read and compared: `reasoning/2026-10-27_underreporting-full.md` and `prior_forecasts/underreporting/2026-10-27_full.csv`. Their referenced code is not mounted. This run implements its own numerical calculation and validation.

Bounded external background, retrieved **3 November 2026**, from publications predating cutoff:

1. [WHO Disease Outbreak News, 8 June 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON606): historical reported BDBV CFRs **30% and 50%**. Used only as a broad relative-ascertainment plausibility benchmark. These are reported-case CFRs, not estimates of fatality among all true cases; no current-outbreak web counts enter the calculation.
2. [Dalziel et al., PLOS Neglected Tropical Diseases, 22 January 2018](https://journals.plos.org/plosntds/article?id=10.1371/journal.pntd.0006161): reporting varied substantially over space and time; the paper summarizes earlier reporting estimates **0.33–0.83**. Only these population reporting findings are used, supporting broad uncertainty and caution in transferring rates between settings. The range is neither a DRC likelihood nor a hard bound.

No external source supplies a new current-outbreak case or death figure. No operational sections, protocols, serosurvey procedures or biological methods are needed. No disagreement in national totals was resolved by replacing the processed series with another source.

## Evidence, arithmetic and interpretation

Apparent confirmed CFR = `5,103 / 10,467` = **48.753%**. At the prior 24 October anchor it was `4841/9964` = **48.585%**, a change of **+0.168 percentage points**. Reported totals increased by **503 cases and 262 deaths**. These are report-date increments, potentially containing revisions, not onset/death incidence or a linked-cohort fatality ratio. Recorded recoveries are **2,824**; `C−D−R = 2540`, or **24.27%** of confirmed cases. Administrative unresolved status cannot be converted into future deaths or a permanent-loss count. Deaths divided by deaths plus recoveries is not used.

| Signal and repository locator | Observed value and arithmetic | Direction, rough magnitude and how used |
|---|---|---|
| Confirmed CFR; processed series | 48.753%; matched-timing historical benchmark gives `r_case/r_death = .30/CFR to .50/CFR = 0.615–1.026` | Weak relative support for missed less severe cases, compatible with multiple true CFRs. Does not identify absolute rates. Used as timing-sensitive coherence check below, with no direct likelihood or additive penalty. |
| Contact follow-up; NPI 3, context 18 | 31 October `31621/36517 = 86.59%`, versus 24 October `32697/37552 = 87.07%`: **-0.48 points**. 25–31 October pooled contact-day ratio **85.34%** | Moderate persistent negative case signal, approximately stable nationally among reporting provinces. Not unique people and not eventual case capture. Provincial scope changes; Ituri absent on 25 October. No net mean revision. |
| Local follow-up/access; context 18, 338, 415; NPI 3 | Tshopo follow-up 44.5% on 27 October, 73.0% on 31 October; 31 October Beni 66.2%, Kalunguta 61.9%. Strike/assaults disrupt surveillance; Bafwasende unable to transmit data on 25 October | Strong local gap, uncertain national cumulative impact. Some disruption produces delay, some could prevent capture entirely. Reinforces broad uncertainty; no assumed national multiplier. |
| Community alerts; context 134 | North Kivu 27 October `364/650 = 56.0%` of expected; 30 October 63.4%; 31 October 78.5% | Moderate adverse baseline with recent improvement. Selected dates and changing activity do not establish a sustained improvement in permanent ascertainment. Expected alerts include illnesses other than BDBV. Zero direct update. |
| Investigations; context 181 | 57.0%, 95.9%, 98.4%, 99.0%, 78.7% on 25, 26, 28, 29, 30 October respectively | Variable completeness, a visibility concern rather than a never-reported fraction. The 30 October unresolved share is `1−.787 = 21.3%`, not permanent loss. No final dispositions, so no conversion to unconfirmed true cases. |
| Community deaths; context 141 | Latest permitted share remains **61.1%** of confirmed deaths in 12–18 October, versus **67.4%** preceding week, difference **−6.3 points** | Strong baseline concern for access and death capture, but stale and already represented in prior. These deaths are already confirmed. Never equate the community share to the missed-death fraction. Zero new decrement. |
| Explicit burial failures; NPI 4 | 27 October Ituri `16/72 = 22.22%` failed burial interventions per request episode. Prior explicitly documented days: `(21+22+23+22)/(115+86+87+78) = 88/366 = 24.04%` | Persistent moderate-to-strong death ascertainment concern; one recent day cannot establish improvement. Repeated requests and non-BDBV deaths may be included. A failed burial episode does not establish a never-confirmed death. Zero new national decrement. |
| Deferred burials; NPI 4 and 148 | Ituri 31 October reports 12 deferred requests; North Kivu reports 48 deferred, with totals not reconciled | Delay/data quality only without final dispositions. Zero permanent-loss adjustment. Do not infer failures by subtracting completed from requested episodes. |
| Trust and access; context 410, 415, 451 | New free-care subsidy shortfall (25 October), surveillance strike (27 October), false claim that response had ended (30 October); previous refusal/hidden illness episodes in context 400, 405, 406 | Moderate adverse qualitative evidence for both metrics; plausibly greater effect on less severe case detection. Unknown geographic weights and persistence prevent a quantified cumulative decrement. Previous barriers are not counted again as fresh loss. |
| Access counterweight; pharma 0 | Earlier support for free care, published through 24 October; no newer safely separable quantitative access effect | Potentially favorable care seeking, but funding shortfall weakens confidence. No assumed effect size. |
| Harmonization; context 441 | 29 October exercise revised data across 97% of Ituri health zones; upward cumulative death revisions described, published 31 October and 1 November | Evidence of recovered reporting and unstable report-date totals. No quantified number of remaining omissions. Do not assign revisions to new deaths or to permanent losses; no delay multiplier here. |
| Geographic coverage; spread 84, 87, 88 | Ongoing heterogeneous DRC coverage; Yakoma first appears in the extraction on reporting day 28 October, published 29 October, while original report says no zone newly affected that day | First appearance in a summary is not established new onset. Wapinda introduction-date inconsistency remains. Supports heterogeneity, not a count adjustment. Other countries excluded. |
| Suspected series; processed CSV | Last nonmissing suspected case field **282 on 5 August**; suspected death field **91 on 11 July**; suspected isolation field **980 on 31 October** | Stale/nonmonotone suspected fields and a current pending stock cannot quantify true disease never confirmed. No multiplication by a presumed positivity or permanent-dropout fraction. |

The old prior mentions an August contact-listing deficit, but this run does not add another penalty from that stale observation. Current follow-up denominators contain listed contacts only and cannot assess people never listed. There are no suitable linked independent case/death lists for capture–recapture, no representative true-case denominator, no permanent final dispositions of suspected/untested cases, and no quantified missed-mild-case fraction. Abscondment or refusal after confirmation does not erase a confirmed case. Unsafe-burial prevalence among all true deaths and its relationship to eventual confirmation remain unmeasured.

All signal ratios use different, overlapping denominators. Multiplying them together, or treating them as independent binomial capture samples, would falsely identify the reporting rate and make intervals artificially narrow.

## Combining signals into one distribution per metric

Use `r_metric ~ Beta(alpha, beta)`, with `mu = prior_mean + sum(signal deltas)`, `alpha = mu*k`, `beta = (1−mu)*k`. All six named signal groups and their metric-specific deltas are in `SIGNAL_JUDGMENTS` in the generator. **Each delta is zero in this update**: this is a conservative carry-forward judgment under mixed, denominator-incomplete evidence, not a fitted claim that effects exactly cancel. The signals establish direction/concern and challenge the prior; none supplies an independent absolute denominator adequate to move its cumulative center.

| Metric | Prior mean | Net evidence shift | Concentration k | Alpha | Beta |
|---|---:|---:|---:|---:|---:|
| cases | 0.41 | 0.00 | 9 | 3.69 | 5.31 |
| deaths | 0.51 | 0.00 | 8 | 4.08 | 3.92 |

The two means are inherited **elicitation parameters**, not estimates obtained by multiplying surveillance coverage indicators. Their approximate scale is compatible with substantial historical under-ascertainment, but is not uniquely supported by those analogues. Incomplete contact listing/follow-up, alert gaps and access/trust barriers favor lower case capture, especially for less severe illness. Deaths may be more visible and have a dedicated alert stream, supporting a higher central death reporting rate; persistent community access and burial failures keep death uncertainty particularly broad. The ten-point difference in means is judgmental. It need not hold in every province or every possible outcome.

Concentrations **9 and 8** are named uncertainty controls, not effective sample sizes. They retain the prior's broad intervals because no genuinely independent denominator has appeared. No joint dependence between case/death rates is estimated. Marginal interval endpoints should not be combined as if they represented a single joint corrected epidemic.

At probabilities `p=.05,.10,…,.95`, the code computes beta inverse CDF `Q(p)`. It then computes:

```
reporting_rate(p)       = Q(p)
underreporting_rate(p)  = 1 - Q(1-p)
underreporting_factor(p)= 1 / Q(1-p)
```

Thus central bounds swap sides under both decreasing transformations. The 19 probabilities map to `lo90,…,lo10,median,hi10,…,hi90`. Rates round to three decimals and factors to two; every value uses the same unrounded base quantile. This formula, the complete audit and executable code trace all 114 numerical CSV entries.

## Results and implied totals

All intervals below are central 90% intervals.

| Metric | Reporting rate | Never-reported share | Underreporting factor | Anchor-scaled total, context only |
|---|---|---|---|---|
| cases | 0.403 (0.166–0.678) | 0.597 (0.322–0.834) | 2.48 (1.47–6.03) | 25,969 (15,439–63,078) |
| deaths | 0.511 (0.234–0.783) | 0.489 (0.217–0.766) | 1.96 (1.28–4.28) | 9,989 (6,516–21,819) |

Anchor-scaled totals are `currently reported anchor / r`. They deliberately **exclude any late-reporting completion adjustment** and therefore are not complete event-date corrected totals. In notation, true cases/deaths through the anchor equal `anchor × L_metric / r_metric`, where `L_metric` is the eventual/current confirmed-report completion multiplier for already-occurring events, to be estimated in the separate late-reporting task. Setting `L=1` gives the illustrative totals shown here. Future deaths are never added to the death target.

## CFR timing sensitivity

Recent onset cases may not yet have experienced fatal outcomes; event-date records may also arrive late. Let `m` denote the fraction of eventual fatal outcomes of the onset cohort already occurring by the anchor, and let `L_c,L_d` denote completion multipliers for events already occurring. A simplified cohort consistency relation is:

```
eventual cohort fatality fraction ≈ (D/C) × (r_case/r_death) × (L_d/L_c) / m
```

This approximation is a sensitivity check, not a reconstruction from report-date records. No event linkage permits estimating `m` or either `L` here. At marginal median rates and balanced late completion, the corrected ratio is **38.46%**. Named maturity scenarios **1, .95, .90** give **38.46%, 40.49%, 42.74%**. Relative late-completion scenarios **.90, 1, 1.10**, combined with those maturity scenarios, span **34.62–47.01%**. They are illustrative scenario choices, not measured timing bounds or an estimated delay distribution.

These values are broadly compatible with the historical reported-CFR benchmark without requiring that elevated apparent fatality be entirely attributed to missed mild cases. Historical reported CFR is not true-population CFR; selection, setting and outcome timing can change it. The ratio of marginal medians is not a posterior median fatality fraction. More extreme maturation/completion or a different true CFR could change the relative-ascertainment interpretation; no precise adjustment is defensible from these data.

## Comparison with the mounted prior and sensitivity

The 27 October nowcast anchored **24 October at 9,964 cases and 4,841 deaths**, with case factor **2.48 (1.47–6.03)** and death factor **1.96 (1.28–4.28)**. This run recalculates the same distributions from the named parameters, with updated anchors, diagnostics and evidence. Reported increments of 503/262 and the small CFR change are compatible with continuing reporting, but **cannot validate the permanent-loss factors**: no true denominator or event linkage has been observed. The prior did not predict future counts, so a count forecast error would be meaningless.

Newly available evidence includes almost unchanged endpoint contact follow-up, partial community-alert improvement, variable investigation completeness, continuing strikes/assaults, a free-care funding shortfall, additional burial-failure episodes, and explicit death-data reconciliation. These mostly local or process measures neither establish a national change in eventual ascertainment nor justify narrower intervals. The latest community-death share is unchanged in the mounted evidence. The current anchor and reconciliation discussion change; the marginal parameters do not. No repeated decrement is imposed simply because a barrier persists.

Named mean perturbations **−.03/+ .03**, holding concentration fixed, produce median factors **cases: 2.70/2.30; deaths: 2.09/1.84**. Halving each concentration, keeping its mean, gives factor 90% intervals **cases: 1.29–10.82; deaths: 1.15–7.03**. These are sensitivity diagnostics, not additional CSV forecasts. They expose the dependence on elicitation and uncertainty-width assumptions.

## Self-check and limitations

The generator checks the 24-column header and six metric-by-quantity rows, domains and ordering. The independent validator recomputes beta cumulative probabilities by numerical integration (separate from the generator's continued-fraction algorithm), checks every exported value against its full precision result, checks input hashes and the anchor, and verifies transform coherence using rounding intervals. The required conditions are reporting `(0,1]`, underreporting `[0,1)`, factors `≥1`, and `lo90≤lo80≤…≤lo10≤median≤hi10≤…≤hi90`. The median and every bound use the same distribution with reversed quantile sides for decreasing transforms. No horizon column is present. Validation output is stored next to the audit.

Principal limitations are unobserved true denominators, unknown final dispositions, incomplete contact listing, variable geographic scope, repeated alert episodes, access/trust barriers, administrative reconciliation and lack of onset/death/report linkage. No process gap is assumed automatically permanent. Case/death differences, every numeric judgment, external URL/publication date and current-outbreak repository locator are documented above. The resulting estimates should be interpreted as broad, prior-dependent population ascertainment nowcasts, distinct from reporting delay and from forecasts of future counts, regimes or spillover.
