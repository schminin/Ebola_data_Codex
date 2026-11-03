# DRC permanent-underreporting nowcast — 3 November 2026

This is a **present-state nowcast**, not a forecast of future case counts. It estimates the eventual fraction of true DRC BDBV cases with onset through the anchor and true deaths through the anchor that will ever appear as confirmed. Reports arriving after the anchor are deliberately retained in the eventual-reporting numerator; they are not permanent underreporting. Forecast date: **2026-11-03**; frozen issue time: **2026-11-03T00:50:55Z**; country: **DRC**.

Output: `forecasts/underreporting/2026-11-03_full.csv`. Generator: `reasoning/code/underreporting_nowcast_2026-11-03.py`. Its fixed-seed, unrounded quantiles, parameters, input arithmetic and validation result are saved in `reasoning/code/2026-11-03_underreporting-audit.json`.

## Anchor and input discipline

The last eligible row at or before the issue time in `data/processed/DRC_numerical_data_daily.csv` is **31 October 2026**. It supplies the only current-outbreak counts used here: **10,467 confirmed cases** and **5,103 confirmed deaths**. Thus the apparent confirmed CFR is `5,103 / 10,467 = 0.487532244` (48.753%). The reference-series metadata identifies the 31 October row as an INSP fallback; it is nevertheless the required processed-series reference.

For a deliberately conservative outcome-maturation nuisance check, the last case value no later than 28 days earlier is 8,544 on 3 October. Hence the recent report-date proxy is `(10,467 - 8,544) / 10,467 = 0.183720264`. This proxy is used only to avoid reading incomplete outcomes and reconciliation as permanent loss. It is **not** a reporting-delay model.

I reviewed the current processed series, its metadata, the newest context/spread/NPI/pharmaceutical summaries and source inventories, all four web-research summaries, the mobility README/inventory, and the mounted 27 October underreporting nowcast. Mobility data are historical, partial movement/access measures rather than an ascertainment audit, so no mobility multiplier was used. All current-outbreak numerical figures above come from the processed series, not the web.

## Evidence and signal interpretation

| Signal | Value and arithmetic | Implication and use |
|---|---:|---|
| Older aggregate size assessment | The retained WHO assessment says the early epidemic may have been 3–4 times surveillance, i.e. eventual case reporting `1/4–1/3`. | A broad high-undercount case component, retained at 30% because it is older. |
| Newer multi-model size synthesis | The retained 16 October WHO Collaboratory synthesis gives 14,028–29,258 infections against 8,978 confirmations: `14,028/8,978=1.562` and `29,258/8,978=3.259` (about 1.6–3.3 times). | The timelier main component (50%). It shifts the case distribution toward greater ascertainment, but it is beta/model-derived and uses infections rather than exactly this onset-defined case target. |
| Independent onset-targeted model context | A 10 October public projection gives 12,151–19,694 symptomatic cases against a 10,465 reported-case reference by 31 October: `12,151/10,465=1.161` to `19,694/10,465=1.882`. | A 20% low-factor component. The target is closer to onset-defined cases but its projected/reference denominator is not the current cumulative series, so it cannot dominate the model. |
| Contact and alert surveillance | On 31 October, follow-up across six reporting provinces was 86.6% versus the 95% required level: deficit `95.0-86.6=8.4` percentage points; several provinces were 73.0–79.4%. A repository-retained August assessment warns that the headline follow-up covered only listed contacts and put actual contact-tracing coverage around 12–18%. | Supports a substantial unobserved-case tail and broad residual uncertainty. These are not population denominators, so they are not mechanically converted to an underreporting rate. |
| Care access, acceptance and reporting completeness | Recent summaries retain missed/incomplete community alerts, refusal/absence barriers, people leaving observation, 71% case-management completeness in North Kivu, unavailable provincial alert data, and a 29 October reconciliation that raised deaths after data harmonisation. | Supports both case and death loss/heterogeneity; reconciliation and delayed data are explicitly not counted as permanently unreported. |
| Community-death ascertainment | On 31 October, the Ituri surveillance summary reports 16.7% unsuccessful death-ascertainment sampling; Tshopo had repeated high failure in the preceding days. The latest usable reported community-death share remains 67%. | Supports lower, wider eventual death capture for deaths outside facilities. The failure percentages are alerts/attempts rather than true-death denominators, so they inform an elicited component rather than being inverted directly. |
| Apparent CFR and outcome timing | Apparent CFR is 48.753%; the 28-day proxy recent share is 18.372%. | It constrains the joint case/death draws only after allowing for unfinished outcomes and relative notification/reconciliation. It cannot identify permanent ascertainment by itself. |

The permitted evidence has no linked all-case or all-death list, population validation sample, capture–recapture overlap, final disposition for every suspected illness, or complete onset-to-outcome history. It therefore cannot separately identify mild/non-alerted illness, never-reached households, or deaths outside alerts. This is an explicit, broad elicitation conditioned on the evidence, not a measured completeness survey.

## External contextual sources

No web count is used as a current-outbreak input. The aggregate/public sources below are cited context, were available before the issue time, and are represented in the repository's web-research summaries.

1. WHO, [Second IHR Emergency Committee meeting report](https://www.who.int/news/item/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo---meeting-report), published **28 August 2026**, accessed **27 October 2026**: older 3–4× surveillance-adjusted size context.
2. WHO Ebola Outbreak Analytics Community of Practice, [Outbreak Size](https://who-collaboratory.github.io/ebola-resources/outbreak-size/), refreshed **16 October 2026** with **10 October** data cutoff, accessed **27 October 2026**: beta multi-model 1.6–3.3× size context and moderate-confidence persistent under-detection statement.
3. Epistorm, [local-transmission report](https://epistorm.github.io/EBV2026/report9_transmission.html), published **10 October 2026**, accessed **27 October 2026**: conditional 31 October symptomatic/reported forecast context. It is downweighted because its reporting target and reference date do not exactly equal the required anchor target.

All other evidence statements in the table are high-level surveillance findings from the in-repository summaries; no operational biological or clinical methods are used.

## Reproducible model

The generator uses Python's standard library, seed **20261103**, and **400,000** joint draws. Every value below is a named constant in `reasoning/code/underreporting_nowcast_2026-11-03.py`; unrounded output is in the audit JSON.

| Parameter | Value | Judgment and basis |
|---|---:|---|
| `cop_factor_low`, `cop_factor_high`, `cop_weight` | `1.6`, `3.3`, `.50` | Newer beta synthesis; largest but not exclusive component. |
| `who_early_factor_low`, `who_early_factor_high`, `who_early_weight` | `3`, `4`, `.30` | Older WHO size component, reduced weight for age. |
| `epistorm_factor_low`, `epistorm_factor_high`, `epistorm_weight` | `1.161108`, `1.881892`, `.20` | Arithmetic from the conditional symptomatic/reported context above; downweighted for target mismatch. |
| `case_logit_sd` | `.45` | Residual geographic, definition and surveillance heterogeneity beyond the three factors. |
| `reported_community_share`, `community_share_concentration` | `.67`, `20` | `S ~ Beta(13.4,6.6)`; latest usable reported community-death share; concentration is elicited, not a sample size. |
| `community_capture_mean`, `community_capture_concentration` | `.36`, `8` | `Rcom ~ Beta(2.88,5.12)`: broad eventual capture among reported-community-death pathways, lowered from the previous `.38` following continuing cross-province missed-death evidence. It is not `1-.167`. |
| `facility_capture_mean`, `facility_capture_concentration` | `.88`, `18` | `Rfac ~ Beta(15.84,2.16)`: higher visibility of facility deaths but remaining loss; elicited. |
| `cfr_median`, `cfr_log_sd` | `.47`, `.32` | Broad compatibility centre, retained from the external synthesis context and widened for definition/model uncertainty. |
| `maturation_window_days` | `28` | Explicit report-date proxy only. |
| `recent_outcomes_unrealized_min`, `recent_outcomes_unrealized_max` | `0`, `.75` | Broad nuisance allowance for unfinished outcomes among the recent proxy share. |
| `relative_arrival_log_sd` | `.12` | Relative notification/reconciliation nuisance: central 90% approximately `.82–1.22`; it is not a delay estimate. |

For each draw, let `logit(x)=log[x/(1-x)]`. The case factor `F0` is selected from the mixture and transformed with residual uncertainty:

```text
F0 ~ LogUniform(1.6, 3.3) with probability .50,
     Uniform(3, 4)          with probability .30,
     LogUniform(1.161108, 1.881892) with probability .20
Rcase = expit(logit(1/F0) + Normal(0, .45^2))

S    ~ Beta(13.4, 6.6)
Rcom ~ Beta(2.88, 5.12)
Rfac ~ Beta(15.84, 2.16)
Rdeath = 1 / [S/Rcom + (1-S)/Rfac]
```

`S` is the share of **reported** deaths in the community pathway. For `D` reported deaths, true deaths implied by the components are `SD/Rcom + (1-S)D/Rfac`, so their reporting rate is the harmonic expression. At parameter means it is `1/[.67/.36 + .33/.88] = .447900`. This is a construction check, not a posterior quantile.

The CFR compatibility weight has a separate nuisance allowance:

```text
A = 5,103 / 10,467 = .487532244
recent_fraction = (10,467 - 8,544) / 10,467 = .183720264
U ~ Uniform(0, .75)
M = 1 - recent_fraction*U, so M is in [.862209802, 1]
L = exp(Normal(0, .12^2))
implied_true_CFR = A * Rcase / (Rdeath * M * L)
weight = exp(-.5 * [log(implied_true_CFR/.47)/.32]^2)
```

Draws with implied CFR at least one receive zero weight; the retained weighted total is **180,464.8253**. `M` and `L` occur only in this soft compatibility weight: they do not enter any reporting rate. This prevents reports that are late or outcomes that are unfinished from being called never-reported.

For reporting-rate quantiles at `p=.05,.10,...,.95`, the generator applies exact monotone transforms to the same unrounded distribution:

```text
Q_underreporting_rate(p)   = 1 - Q_reporting_rate(1-p)
Q_underreporting_factor(p) = 1 / Q_reporting_rate(1-p)
```

It rounds rates to three decimals and factors to two decimals only after transformation; displayed reciprocals can therefore differ slightly if recomputed from rounded rates.

## Results and contextual totals

| Metric | Eventual reporting, median (90%) | Never reported, median (90%) | Underreporting factor, median (90%) |
|---|---:|---:|---:|
| Cases | .416 (.226–.711) | .584 (.289–.774) | **2.40 (1.41–4.42)** |
| Deaths | .468 (.250–.707) | .532 (.293–.750) | **2.14 (1.42–3.99)** |

For context only, the unrounded median reporting factors imply anchor-scaled equivalents of `10,467 / .416289051 = 25,143` cases (90%: `14,714–46,304`) and `5,103 / .467887981 = 10,906` deaths (90%: `7,223–20,386`). These are not future forecasts, revised official totals, or estimates of reports pending after the anchor.

## Comparison with the mounted prior

The mounted 27 October nowcast was anchored on 24 October at 9,964 cases and 4,841 deaths, with factors **2.60 (1.61–4.56)** for cases and **2.19 (1.44–4.06)** for deaths. The processed series now adds `10,467-9,964=503` confirmations and `5,103-4,841=262` deaths; apparent CFR changes from 48.585% to 48.753% (`+0.168` percentage points). Those increments combine events, delayed confirmation and the explicitly documented harmonisation, so they do not validate permanent ascertainment.

The update adds a cautiously weighted onset-oriented external size signal, which raises the case reporting median; ongoing failures in death-alert ascertainment lower the community-capture component from `.38` to `.36`. The joint CFR compatibility weight counterbalances the latter, leaving the death factor modestly lower than the prior. No direct completeness survey justified a narrow interval.

## Self-check

The generator passed validation: exactly **6 rows** (two metrics × three quantities); the required **24-column** header; DRC only; no horizon fields; all unrounded reporting rates in `(0,1]`, underreporting rates in `[0,1)`, and factors at least one. For every bound and median it verifies the complementary/reciprocal transforms before rounding, and all three sequences are ascending from `lo90` through `median` to `hi90`. The audit records the exact quantiles, so every CSV value is traceable to the script, named parameters, current-series anchor, and cited contextual evidence.
