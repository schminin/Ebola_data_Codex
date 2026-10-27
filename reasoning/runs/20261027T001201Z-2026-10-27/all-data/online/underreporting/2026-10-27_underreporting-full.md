# DRC permanent-underreporting nowcast — 27 October 2026

This is a **present-state nowcast**, not a forecast of future counts.  It estimates, for events through the anchor, the eventual share of true DRC BDBV cases (by symptom onset) and deaths (by date of death) that will ever be reported as confirmed.  Thus reports that arrive after the anchor are part of the numerator, not underreporting.  Forecast date: **2026-10-27**; frozen information cutoff: **2026-10-27T00:39:54Z**; country: **DRC**.

Output: `forecasts/underreporting/2026-10-27_full.csv`.  Reproducible generator: `reasoning/code/underreporting_nowcast_2026-10-27.py`.  The generated, unrounded quantiles, counts, parameters, seed and validation result are retained in `reasoning/code/2026-10-27_underreporting-audit.json`.

## Anchor and input discipline

The last eligible DRC row in `data/processed/DRC_numerical_data_daily.csv` is **24 October 2026**, giving **9,964 confirmed cases** and **4,841 confirmed deaths**.  These are the only current-outbreak case/death figures used.  The apparent confirmed CFR is `4,841 / 9,964 = 0.485849057` (**48.585%**).  The figures are taken from the required processed reference series, even though its metadata identifies this date as an INSP fallback.

I reviewed the newest processed series; `context`, `spread`, `npi`, and `pharma` summaries and their report inventories; all four `data/web_research/*_summary.json` products; and the mobility data README/inventory.  I also compared the mounted 20 October nowcast and its CSV.  The mobility material is historic or partial movement/access data, not an ascertainment audit, so it supplies no multiplier.  Only high-level population-surveillance evidence was used.

## Evidence and signal interpretation

| Signal | Value / arithmetic | Use and direction |
|---|---:|---|
| Older WHO size triangulation | `data/web_research/flexible_summary.json[93]` retains WHO's 28 August assessment that true epidemic size was 3–4 times surveillance.  Converted to eventual case reporting, this is `1/4=.250` to `1/3=.333`. | Retained as one broad case-capture component; it favours substantial missed cases. |
| Newer multi-model size synthesis | `flexible_summary.json[124]` records a 16 October WHO Collaboratory synthesis, frozen at 10 October, of `14,028–29,258` cumulative infections versus `8,978` confirmed cases: `14,028/8,978=1.56` and `29,258/8,978=3.26`, reported as about 1.6–3.3 times. | The more timely signal shifts the case distribution toward greater reporting than the older WHO assessment.  It is beta, model-dependent, and says *infections* rather than exactly the requested symptomatic-onset case target, so it receives 55%, not all, of the evidence mixture. |
| Contact and alert surveillance | The previous evidence record, `context_summary.json[18]`, reports 76.9% contact follow-up on 18 October versus the 95% target: `95.0−76.9=18.1` percentage points.  `context_summary.json[373]` reports unavailable North Ubangi alert data on 21 October, restored by 24 October. | Supports a persistent low-capture tail, but neither listed-contact follow-up nor missing administrative data is a population denominator, so neither is mechanically converted into a loss rate. |
| Care-seeking, access and resistance | `context_summary.json[338]` documents resistance that obstructed investigations and death-alert follow-up through 22 October; `[400]` records sick people hidden in Bakanja and later identified on 23 October.  The summaries also retain geographic, staffing and reporting gaps. | Supports permanent case loss and heterogeneous capture, without treating already identified/confirmed people as unreported. |
| Community deaths / death-alert gaps | `context_summary.json[141]` gives a 67.0% recent reported community-death share.  `[281]` says 28.6% of relevant Ituri death-alert evaluations were not completed on 21 October; `[365]` records 5 of 6 planned burial activities not conducted in Tshopo on 19 October. | Motivates a lower and wider community-death capture distribution.  These operational denominators are not true BDBV-death denominators, so they are evidence for the elicited distribution rather than direct estimates of it. |
| Apparent CFR and reconciliation | The anchor's apparent CFR is 48.585%.  The reference series has 8,067 cases on 26 September, the last value no later than 28 days before anchor, so its recent report-date proxy share is `(9,964−8,067)/9,964=.190385387`.  `context_summary.json[17]` documents ongoing harmonisation/reclassification and notification timing concerns. | CFR constrains the *joint* case/death draws, but cannot by itself identify permanent reporting.  Recent outcomes and relative report-arrival are nuisance terms only; neither is counted as underreporting. |

The permitted evidence does **not** provide a linked list of all true cases, a probability-sample validation study, a capture–recapture overlap, complete onset-to-outcome histories, or final dispositions for suspected illness.  It cannot separately estimate the fractions of mild illness, never-alerted illness, or deaths outside the alert system.  Accordingly this is an explicit, broad elicited synthesis, not a directly calibrated completeness survey.

## External contextual sources

No web count was used as a current-outbreak input.  The two external context inputs are retained in the repository summaries and were available before the issue time:

1. WHO, [Second IHR Emergency Committee meeting report](https://www.who.int/news/item/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo---meeting-report), published **28 August 2026**, accessed **27 October 2026**.  It reports an early 3–4× surveillance-adjusted epidemic-size assessment.  It is the older case-evidence component only.
2. WHO Ebola Outbreak Analytics Community of Practice, [Outbreak Size](https://who-collaboratory.github.io/ebola-resources/outbreak-size/), refreshed **16 October 2026** with a **10 October** data cutoff, accessed **27 October 2026**.  It labels the synthesis beta, reports 1.6–3.3× cumulative infections relative to confirmed cases and moderate confidence that under-detection persists.  It provides the newer case-evidence component and the broad CFR compatibility centre only.

Both are public aggregate surveillance/model context.  Neither supplies a current-outbreak count to the calculation; all anchor counts come from the processed repository series.

## Reproducible model

The generator uses the Python standard library, seed **20261027**, and **500,000** joint draws.  It reads the anchor, the 28-day proxy and all count-derived arithmetic from the reference CSV.  All subjective choices are named in the script and reproduced in its audit JSON.

| Parameter | Value | Meaning / evidence basis |
|---|---:|---|
| `who_factor_low`, `who_factor_high` | `3`, `4` | Older WHO size component. |
| `cop_factor_low`, `cop_factor_high` | `1.6`, `3.3` | Newer beta synthesis component. |
| `cop_evidence_weight` | `.55` | Judgment: timelier but target mismatch and model dependence justify partial rather than complete weight. |
| `case_logit_sd` | `.45` | Residual national/spatial/definition uncertainty beyond both size components. |
| `reported_community_share`, `community_share_concentration` | `.67`, `20` | `S ~ Beta(13.4,6.6)`; `.67` is the latest usable reported community-death share; concentration is subjective, not a sample size. |
| `community_capture_mean`, `community_capture_concentration` | `.38`, `8` | `Rcom ~ Beta(3.04,4.96)`: broad elicited eventual capture among community deaths.  It reflects death-alert/access evidence, not `1−.286`. |
| `facility_capture_mean`, `facility_capture_concentration` | `.88`, `18` | `Rfac ~ Beta(15.84,2.16)`: higher visibility of facility deaths with remaining loss; elicited, not directly measured. |
| `cfr_median`, `cfr_log_sd` | `.47`, `.32` | Broad compatibility target informed by the newer synthesis' `.39–.60` 90% CFR context, widened for model/definition uncertainty. |
| `maturation_window_days` | `28` | A report-date proxy only. |
| `recent_outcomes_unrealized_min`, `recent_outcomes_unrealized_max` | `0`, `.75` | Broad nuisance allowance for outcomes from recent reported cases not yet observed at anchor. |
| `relative_arrival_log_sd` | `.12` | Relative reporting-arrival/reconciliation nuisance sensitivity, central 90% about `.82–1.22`; it is explicitly not a reporting-delay estimate. |

For every draw, a case factor is selected from the evidence mixture.  The newer factor is log-uniform so neither multiplicative endpoint is privileged.  With `logit(x)=log[x/(1−x)]`:

```text
F0 ~ LogUniform(1.6, 3.3) with probability .55,
     Uniform(3, 4)          with probability .45
Rcase = expit(logit(1/F0) + Normal(0, .45^2))

S    ~ Beta(13.4, 6.6)
Rcom ~ Beta(3.04, 4.96)
Rfac ~ Beta(15.84, 2.16)
Rdeath = 1 / [S/Rcom + (1−S)/Rfac]
```

`S` is a **share of reported deaths**.  For reported total `D`, the two reported groups are `SD` and `(1−S)D`, which imply true deaths `SD/Rcom + (1−S)D`; hence the harmonic form.  At the parameter means, it is `1/[.67/.38 + .33/.88] = .467692`.  That is a construction check, not the posterior median.

The soft CFR consistency calculation is:

```text
A = 4,841 / 9,964 = .485849057
recent_fraction = (9,964 − 8,067) / 9,964 = .190385387
U ~ Uniform(0, .75)
M = 1 − recent_fraction*U, therefore M ∈ [.857210959, 1]
L = exp(Normal(0, .12^2))
implied_true_CFR = A * Rcase / (Rdeath * M * L)
weight = exp(-.5 * [log(implied_true_CFR/.47)/.32]^2)
```

Draws implying a CFR at least one receive zero weight; all other draws are weighted as shown.  This yielded **238,163.56 effective weighted draws**.  `M` and `L` exist only in this compatibility calculation: they do not enter any reported reporting factor, so late reports and unfinished outcomes are not called permanently missing.

For each metric, the reporting quantiles at `.05, .10, …, .95` are calculated from the same weighted draws.  The other two output distributions are direct monotone transforms of those unrounded quantiles:

```text
Q_underreporting_rate(p)   = 1 − Q_reporting_rate(1−p)
Q_underreporting_factor(p) = 1 / Q_reporting_rate(1−p)
```

Rates are rounded to three decimals and factors to two only after transforming.  Therefore a reciprocal computed from a displayed three-decimal rate can differ slightly from the displayed factor.

## Results and contextual totals

| Metric | Eventual reporting rate, median (90%) | Never-reported share, median (90%) | Underreporting factor, median (90%) |
|---|---:|---:|---:|
| Cases | .385 (.219–.621) | .615 (.379–.781) | **2.60 (1.61–4.56)** |
| Deaths | .456 (.246–.695) | .544 (.305–.754) | **2.19 (1.44–4.06)** |

For context only, multiplying confirmed anchors by the unrounded factor quantiles yields `9,964 × 2.595401 = 25,861` cases (90%: 16,036–45,412) and `4,841 × 2.192440 = 10,614` deaths (90%: 6,962–19,656).  These are anchor-scaled equivalents, not forecast counts or revised official totals: they condition on confirmations being the eventual numerator.  Pre-anchor reports still pending belong to the separate late-reporting task.

## Comparison with the mounted prior

The mounted 20 October nowcast was anchored at 18 October with 9,552 cases and 4,602 deaths and reported factors **4.00 (2.30–7.96)** for cases and **2.46 (1.50–5.11)** for deaths.  The new reference anchor adds `9,964−9,552=412` confirmed cases and `4,841−4,602=239` confirmed deaths; apparent CFR changes from 48.178% to 48.585% (`+.407` percentage points).  These increments combine new events, late reports and reconciliation, so they do not validate a permanent-underreporting parameter.

The substantive update is inclusion of the newer repository-recorded WHO Collaboratory 1.6–3.3× synthesis, with partial weight because of its infection-versus-symptomatic-case target mismatch and beta/model limitations.  That lowers the case-factor median and narrows its extreme upper tail relative to the older 3–4×-anchored prior.  Ongoing death-alert/access gaps support retaining a broad death distribution; no direct eventual-outcome audit justified a sharper change in its elicited components.

## Self-check

The generator passed validation: exactly **6 rows** (two metrics × three quantities); the exact requested **24-column** header; DRC only; no horizon fields; all reporting rates in `(0,1]`, underreporting rates in `[0,1)`, and factors at least one; and ascending bounds from `lo90` through `median` to `hi90`.  Before output, the code verifies every unrounded bound and median under the complementary and reciprocal transforms above.  Each CSV value is therefore traceable to the script, the retained audit, named parameters, and the processed-series anchor.
