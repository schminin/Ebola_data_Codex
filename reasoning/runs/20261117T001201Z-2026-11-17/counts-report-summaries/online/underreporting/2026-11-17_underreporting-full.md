# DRC permanent-underreporting nowcast — 17 November 2026

Forecast date **2026-11-17**; information cutoff **2026-11-17T00:37:04Z**, both supplied by the pipeline runtime contract. The anchor is **2026-11-14: 11,376 confirmed cases and 5,568 confirmed deaths**. Both are the latest eligible cumulative values in `data/processed/DRC_numerical_data_daily.csv` on or before the cutoff. Country is **DRC only**.

The target is eventual ascertainment of events that occurred through the anchor: symptomatic BDBV cases by symptom onset and BDBV deaths by date of death. A report received after the anchor still counts as reported. Pending reports and reporting delay are therefore not permanent underreporting and are not estimated here. There are no forecast horizons and no future-count forecast.

This is an elicited distribution informed by surveillance indicators, not an identified estimate from a measured true denominator. The repository does not contain linked event, report and final-disposition dates or a representative independent denominator. The uncertainty intervals deliberately reflect this limitation.

## Reproduction and artifacts

- Forecast: `forecasts/underreporting/2026-11-17_full.csv`
- Generator: `reasoning/code/2026-11-17_underreporting.py`
- Full-precision parameters, quantiles, input hashes and arithmetic: `reasoning/code/2026-11-17_underreporting-audit.json`
- Validator: `reasoning/code/2026-11-17_validate_underreporting.py`
- Validation result: `reasoning/code/2026-11-17_underreporting-validation.json`

Run from the repository root:

```text
python reasoning/code/2026-11-17_underreporting.py
python reasoning/code/2026-11-17_validate_underreporting.py reasoning/code/2026-11-17_underreporting-audit.json
```

The generator uses only the Python standard library. It reads the anchor from the processed series, calculates beta quantiles by inversion of the regularized incomplete beta function, maps every quantile to all three requested quantities, and writes rates to three decimals and factors to two. Every judgment call is named in `PARAMETERS`. A rerun selects the next free `_vN` output suffix.

## Evidence discovery, cutoff and provenance

The newest cumulative summary files are `data/context-summaries/context_summary.json`, `data/npi-summaries/npi_summary.json`, `data/spread-summaries/spread_summary.json`, and `data/pharma-summaries/pharma_summary.json`. Their latest report-history dates are respectively 15 November, 15 November, 14 November and 15 November 2026, all before the cutoff. Only population-level surveillance, access, reporting, community response and geographic findings were used. No pharma-summary observation changes the ascertainment model; entries that concern operational biological or clinical topics were excluded.

`data/processed/DRC_numerical_data_daily_metadata.json` records the 14 November anchor as INSP SitRep 184, with repository-recorded provenance at [INSP SitRep 184](https://insp.cd/sitrep-n184-mve-bdbv-14-11-2026/). The processed DRC series remains authoritative for every current-outbreak case, death, recovery and pending-stock figure. The metadata has historical parser/source conflicts, but none at the anchor; no alternate web count is substituted.

The mounted prior is `reasoning/2026-11-10_underreporting-full.md`, with its CSV at `prior_forecasts/underreporting/2026-11-10_full.csv`. Its anchor was 7 November. The current generator uses the prior distribution as an explicit prior but calculates a new distribution and all new quantiles itself.

Bounded external background was retrieved on **2026-11-17**. No current-outbreak count was taken from the web:

1. [WHO Disease Outbreak News, 16 May 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON602) gives historical reported CFRs of **30%–50%** for the two previous BDBV outbreaks. This is a weak coherence benchmark, not an all-symptomatic true-fatality likelihood.
2. [Dalziel et al., PLOS Neglected Tropical Diseases, 22 January 2018](https://journals.plos.org/plosntds/article?id=10.1371/journal.pntd.0006161) summarizes historical Ebola reporting-rate estimates of **0.33–0.83** and demonstrates strong variation by place and time. It supports a broad distribution; it is not transferred as a likelihood or hard support bound.
3. [O'Keeffe et al., Conflict and Health, 30 August 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10466702/) reports, at a population-surveillance level, that a high alert-investigation percentage could be overestimated when uninvestigated alerts were absent from the data. Only this high-level measurement caution is used. Operational and clinical content in the article is excluded.

## Anchor arithmetic and CFR timing

From the processed national CSV:

```text
confirmed CFR = 5,568 / 11,376 = 0.489451 = 48.9451%
prior-anchor CFR = 5,323 / 10,920 = 0.487454 = 48.7454%
change = +0.1997 percentage points
newly reported since prior anchor = 456 cases and 245 deaths
unresolved administrative stock = 11,376 − 5,568 − 3,083 = 2,725 (23.95%)
```

The unresolved stock is not treated as a cohort-maturity fraction. Report-date increments are not linked case outcomes, and deaths among recent-onset cases may not yet have occurred or may be reported later. Consequently the crude confirmed CFR is used only as a relative coherence check, not as a direct estimator of missed mild cases.

With complete timing alignment,

```text
r_case / r_death = true symptomatic fatality / observed confirmed CFR
```

The historical 30%–50% reported-CFR benchmark therefore corresponds to `r_case/r_death = 0.30/0.489451` to `0.50/0.489451 = 0.613–1.022`. The model medians give `0.402152/0.500000 = 0.804`; with equal late completion and a mature onset cohort this implies `0.489451 × 0.804 = 39.37%`. Allowing illustrative onset-cohort maturity of 0.90–1.00 and a relative death/case late-completion multiplier of 0.90–1.10 gives about **35.4%–48.1%**. These are timing sensitivities, not extra forecast bounds. They show that the case/death reporting-rate difference is coherent without reading all recent outcome delay as underreporting.

## Ascertainment signals

The following values are from the named in-repository summary entries. Denominators differ, indicators overlap, and none is multiplied directly into the reporting rate.

| Signal and repository locator | Value and arithmetic | Direction and model use |
|---|---:|---|
| Contact follow-up, context entry 18 | Daily national follow-up moved from **69.8% on 7 Nov** to 79.2%, 79.7%, 85.5%, 80.9%, 82.6%, 83.8% and **83.1% on 8–14 Nov**. The latest unvisited share among listed contacts is `100−83.1 = 16.9%`. WHO's repository-recorded weekly value for 1–7 Nov was **80.6%**, down from 85.3% | Improvement from the prior endpoint is favorable, but coverage remains below the 95% target. The percentage covers listed contacts, not all contacts or all true cases. Assigned **+0.005** to the case mean for partial recovery, not +13.3 points. |
| Missing follow-up and listing coverage, context entries 18, 181, 265, 617 | On 14 Nov South Ubangi data were unavailable; earlier days also omitted Bas-Uele or South Ubangi. North Ubangi reported insufficient communication credit for follow-up and active case finding. Historical current-outbreak evidence in entry 181 says headline follow-up covered only listed contacts and incomplete listing made it optimistic | Adverse for case capture. Assigned **−0.005** to the case mean for reporting/active-finding constraints. No unlisted-contact denominator is available, so the observed follow-up percentage is not a national ascertainment probability. |
| Alerts and investigations, context entry 181 | On 11 Nov **99.6%** of notified alerts were verified across the six reporting provinces, but Haut-Uele alert data were unavailable | Favorable processing of received alerts, adverse incomplete geographic input. This is used as a qualitative counterweight only; notification coverage of all true events is unknown. |
| Community deaths, context entry 141 | **66.8%** of confirmed deaths during 1–7 Nov occurred in the community, up from **64.9%** during 26 Oct–1 Nov (`+1.9` points) | Strong continuing evidence of late detection/access barriers. These are already confirmed deaths, so 66.8% is not a missed-death fraction. Combined with burial evidence in the **−0.015** death-mean shift. |
| Ituri burial response, NPI entry 4 | Completion: `75/102=73.5%` (10 Nov), `61/79=77.2%` (11 Nov), `41/65=63.1%` (12 Nov); 13–14 Nov reports each state **59%** completed and **20%** failed/refused but do not reconcile with request totals | Moderate-to-strong death-capture concern and substantial denominator conflict. Deferrals are delay, not permanent loss. No pooling across days because carryovers can repeat. |
| Tshopo, Bas-Uele and Haut-Uele burials, NPI entries 112, 119, 204; context entries 308, 348, 613 | Tshopo completed `0/10` on 9 Nov, `0/7` on 11 Nov and `0/5` on 13 Nov. Bas-Uele completed no dedicated burials on 13–14 Nov and did not manage four reported community deaths on 14 Nov. Haut-Uele completed 5 burials with 2 uncompleted on 12 Nov, and 2 with 1 uncompleted on 14 Nov. One Wamba burial on 12 Nov was prevented and the death remained outside confirmed capture at that time | Strong, geographically repeated adverse evidence for death capture. Reported alerts are not all true BDBV deaths, and an uncompleted burial can still be confirmed later. It supports a modest downward mean adjustment and wider death uncertainty, not `1−completion` as permanent underreporting. |
| North Kivu burials, NPI entry 148 | 64, 53 and 53 completed on 12–14 Nov; 16, 15 and 20 were deferred | Evidence of an active capture stream, but the listed deferred events belong to late reporting unless never resolved. This is a favorable counterweight and contributes to the **+0.005** death shift. |
| Unconfirmed suspected events and pending stock, context entries 426, 614 and processed CSV | Some suspected patients in Bas-Uele remained without final confirmation; 118 North Kivu results were pending on 14 Nov. The processed CSV has **1,681 suspected cases in isolation** on 14 Nov, while its last cumulative suspected-case and suspected-death fields are stale (4 Aug and 11 Jul) | Indicates possible case/death loss but cannot separate non-cases, later reports and permanent losses. No assumed positivity or dropout rate. Pending events are explicitly excluded from the underreporting penalty. Only the high-level surveillance gap is used; no diagnostic procedures are used. |
| Access, insecurity and trust, context entries 338, 436, 567, 602, 612, 616, 617 | Bafwasende response suspension and threats remained unresolved in the latest available entry; violence in Mabalako caused suspected patients and contacts to be lost to follow-up; Avakubi was non-functional from insecurity; some control points were disrupted by strikes/payment delays; North Ubangi had poor communications and insufficient credit. Four Viadana control points resumed on 13 Nov | Adverse for both metrics, partly offset by local restoration. Assigned **−0.005** and **+0.005** to the case mean; the death model's local restoration/support counterweight is **+0.005**. Duration and population weights are unavailable. |
| Geographic heterogeneity, spread entries 91–92 | Watsa reported new activity through 13 Nov and Kambala through 12 Nov | New/recurrent reporting areas increase structural heterogeneity but do not quantify national permanent loss. This supports retaining broad case uncertainty and widening death uncertainty. |
| CFR and harmonization, processed CSV and context entry 17 | CFR changed only +0.20 points from the prior anchor; the surveillance summary continues to warn that counts are provisional and revised through harmonization | No mean shift. Stable report-date CFR does not validate completeness, but it gives no strong evidence for a large one-week change in the relative case/death centers. |

The permitted evidence does **not** supply final outcomes for never-confirmed suspects, a representative mild-symptomatic denominator, full contact-listing coverage, a census of all deaths, independent linked lists for capture–recapture, or event-to-report linkage. Community-death and burial indicators partly measure the same access failures. Abscondment or refusal after confirmation does not undo a reported event. These limitations prevent a direct likelihood calculation.

## Combining the evidence into one distribution per metric

For each metric, eventual reporting rate `r` has one beta distribution:

```text
mu = prior_mean + sum(signal_mean_changes)
k = prior_concentration + concentration_change
alpha = mu × k
beta = (1 − mu) × k
r ~ Beta(alpha, beta)
```

| Metric | Prior mean | Named mean changes | Current mean | Prior k | k change | Current k | alpha | beta |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| cases | .410 | `0 + .005 − .005 − .005 + .005 = 0` | .410 | 8.0 | 0 | 8.0 | 3.28 | 4.72 |
| deaths | .510 | `0 − .015 + .005 = −.010` | .500 | 7.0 | −.5 | 6.5 | 3.25 | 3.25 |

For cases, the recovery from the exceptionally low 7 November contact-follow-up endpoint is balanced by incomplete geographic reporting, active-finding constraints and continuing access barriers. The cumulative center is therefore retained. For deaths, the newer evidence is more consistently adverse: community-death share rose and burial failures were repeated across provinces. A one-percentage-point mean reduction is deliberately much smaller than the process-indicator changes because failures may be non-BDBV, overlap, or resolve late.

Concentration `k` is an elicitation width, not a sample size. Case `k=8` is retained because the evidence remains mixed. Death `k` falls from 7 to 6.5 because the inconsistent request denominators, deferrals and geographic variation add structural uncertainty. Deaths retain higher central reporting than cases because a fatal event has additional alert and burial opportunities, while less severe symptomatic cases may never enter any reporting stream. The death advantage is smaller than in the prior because the new burial evidence is adverse.

The historical 0.33–0.83 reporting estimates inform only the decision to keep broad support. They are not pseudo-observations. The current indicators are correlated and are not treated as independent binomial trials.

## Quantile transforms and results

For `p = .05, .10, ..., .95`, let `Q(p)` be the beta reporting-rate quantile. The generator computes:

```text
reporting_rate(p)        = Q(p)
underreporting_rate(p)   = 1 − Q(1−p)
underreporting_factor(p) = 1 / Q(1−p)
```

Thus decreasing-transform bounds swap sides exactly before rounding. The full-precision values for all 114 cells are in the audit JSON.

Central 90% summaries:

| Metric | Reporting rate | Never-reported share | Underreporting factor | Anchor-scaled total, context only |
|---|---|---|---|---|
| cases | 0.402 (0.154–0.693) | 0.598 (0.307–0.846) | **2.49 (1.44–6.50)** | 28,288 (16,410–73,957) |
| deaths | 0.500 (0.200–0.800) | 0.500 (0.200–0.800) | **2.00 (1.25–5.01)** | 11,136 (6,956–27,904) |

The context totals are `reported anchor / reporting_rate` with a deliberately explicit late-completion multiplier of 1. They are not estimates of complete event-date totals. If `L_metric` is the separate late-reporting completion multiplier for events already occurring by the anchor, the relevant context total is `anchor × L_metric / r_metric`. Future deaths are excluded.

## Comparison with the mounted prior

The 10 November forecast anchored 7 November at 10,920 cases and 5,323 deaths. It estimated case factor **2.49 (1.44–6.50)** and death factor **1.96 (1.25–4.60)**. The current series added 456 case reports and 245 death reports, while crude CFR rose only 0.20 percentage points. Those additions cannot validate the prior permanent-loss estimate without a true denominator or linked event dates; the prior was not a forecast of subsequent counts.

New evidence since that forecast is the recovery—but continued shortfall—in listed-contact follow-up; the weekly community-death share of 66.8%; repeated burial non-completion in Tshopo, Bas-Uele and Haut-Uele; continuing missing provincial inputs and communications constraints; and some local restoration and burial activity. The case distribution is retained. The death mean is reduced from .51 to .50 and its concentration from 7 to 6.5, moving its factor from 1.96 (1.25–4.60) to 2.00 (1.25–5.01).

Sensitivity to the elicited center remains material. Holding concentration fixed, shifting either mean by ±.03 would materially move the median factor; halving concentration would greatly widen the upper tail. This is why the forecast does not claim narrow precision.

## Validation and limitations

The validator passed all required checks:

- exact 24-column header and no horizon fields;
- exactly six rows, covering two metrics by three quantities;
- reporting rates in `(0,1]`, underreporting rates in `[0,1)`, and factors `>=1`;
- `lo90 <= lo80 <= ... <= lo10 <= median <= hi10 <= ... <= hi90` on every row;
- all 114 formatted cells recomputed from the named beta parameters;
- exact monotone-transform relationships at full precision for the median and every bound, with rounding allowed only at final formatting.

The case/death difference is justified by distinct capture opportunities and distinct new evidence. Every current-outbreak number above is located in an in-repository file; every web input has a URL and publication/retrieval date. Main uncertainties are the unobserved true denominator, incomplete contact listing, changing geographic coverage, overlapping burial/alert processes, unknown final dispositions, access and trust barriers, administrative harmonization, and absent event/report linkage. This is a present-state nowcast of the fraction **never reported**, separate from late reporting and from forecasts of future counts, regime or spillover.
