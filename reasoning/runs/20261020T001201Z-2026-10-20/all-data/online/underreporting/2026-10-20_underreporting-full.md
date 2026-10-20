# DRC permanent-underreporting nowcast — 20 October 2026

This is a present-state estimate of the share of true symptomatic BDBV cases, by onset, and deaths, by date of death, through the anchor that will **ever** be reported as confirmed. It is not a forecast of future counts and does not treat reports that are merely late as permanently missing. Forecast date: **2026-10-20**; frozen information cutoff: **2026-10-20T00:35:36Z**; country: **DRC**.

Output: `forecasts/underreporting/2026-10-20_full.csv`. Reproducible generator: `reasoning/code/underreporting_nowcast_2026-10-20.py`. The generator's unrounded draws, inputs, parameters, quantiles, and validation result are retained in `reasoning/code/2026-10-20_underreporting-audit.json`.

## Anchor and input discipline

The newest eligible row in `data/processed/DRC_numerical_data_daily.csv` is **18 October 2026**. It gives **9,552 confirmed cases** and **4,602 confirmed deaths**; apparent confirmed CFR is `4,602 / 9,552 = 0.481783920` (**48.178%**). These are the only current-outbreak case/death figures used. The metadata identifies this row as an INSP fallback, but its current-outbreak figures are taken from the processed reference series, as required—not from the web.

Reviewed evidence comprises the newest `data/{context,spread,npi,pharma}-summaries/` summaries and their screened-report inventories, all four `data/web_research/*_summary.json` files, the mobility README and raw inventory, the mounted prior nowcast (`reasoning/2026-10-13_underreporting-full.md` and `prior_forecasts/underreporting/2026-10-13_full.csv`), and the reference time series. The latest qualitative records are dated 19 October; all are before the issue time. The mobility README says its sources are historic/partial mobility or access data, not an ascertainment audit; no mobility multiplier is fitted.

Only high-level population-surveillance findings were used. Mixed sources were used only for their safe, aggregate epidemiological statements. No operational biological, clinical, laboratory, or treatment material was used.

## Evidence signals and interpretation

| Signal | Value and arithmetic | Direction in this synthesis |
|---|---:|---|
| Independent outbreak-size context | `data/web_research/flexible_summary.json[93]` reports WHO's 28 August multi-method assessment that true epidemic size was 3–4 times the size reflected in surveillance. This corresponds to initial case reporting-rate anchors of `1/4=.250` through `1/3=.333`. It is an older epidemic-size estimate, not an audit of eventual symptomatic-case capture. | Centers the broad case prior at `.250`, retaining considerable definition, time-period, and delay uncertainty. |
| Contact listing/follow-up | `data/context-summaries/context_summary.json[18]` reports follow-up at 76.9% on 18 October against a 95% target, with 69.9% in Ituri and 78.6% in North Kivu; it also describes geographic gaps. Thus nominal shortfall is `95.0 − 76.9 = 18.1` percentage points. | Supports keeping the low-capture end of the WHO range. It is not multiplied into a rate because listed-contact follow-up is not population completeness and overlaps with access signals. |
| Alert detection and processing | `context_summary.json[28]` says 98.7% of validated suspected patients were investigated across reporting provinces on 18 October, while validated but uninvestigated suspected patients remained in Nyankunde and Mongbwalu. The same entry describes uneven alert detection and reporting. The series has 937 suspected cases in isolation on 18 October. | High investigation among detected alerts is counter-evidence to an extreme additional penalty; neither the 937 nor the alert count is a count of true, never-confirmed cases. No additive correction is made. |
| Community deaths | `context_summary.json[141]` gives the most recent reported share of confirmed deaths occurring in the community as 67.0% for 28 September–4 October, after 64.1% and 61.3% in the preceding weeks. These are already confirmed/reported deaths, not unreported deaths. | Provides an uncertain mixture weight for a location-specific death-capture prior. The weekly share is not asserted to equal the cumulative true location mix. |
| Death-alert and burial access gaps | `context_summary.json[232]` records 13 Ituri bodies linked to death alerts without swabs on 20 September; `context_summary.json[63]` records safe-burial failures of 32.3%, 28.6%, and 21.3% of reported Ituri burial alerts on 8–10 October. On 16 October, `context_summary.json[338]` records access obstruction and refusal around death-alert investigation. | Supports lower and broad community-death capture. These are not converted to `1 − failure share`, because the denominators are alerts/operations rather than true BDBV deaths and an unsuccessful operation can still be eventually confirmed. |
| Care seeking, access and resistance | `context_summary.json[37]`, `[126]`, `[188]`, `[233]`, `[337]`, `[348]`, `[349]`, and `[355]` retain ongoing access/resistance/abscondment context through 18 October. `context_summary.json[265]` reports continuing missing South-Ubangi alert information. | Supports heterogeneous, uncertain case and community-death capture once; no local incident is converted into a national loss count. Already confirmed absconding patients are not double-counted. |
| CFR and harmonisation | The series' apparent CFR is 48.178%. `context_summary.json[17]` documents ongoing reconciliation, reclassification and warning that notification timing affects crude CFR. The recent series has 7,733 cases on 20 September, so the 28-day report-date proxy fraction is `(9,552−7,733)/9,552 = .190431323`. | A broad CFR compatibility weight links case/death reporting distributions. The recent fraction is only a sensitivity allowance for outcomes not yet realized, never a permanent-underreporting correction. |

The permissible evidence cannot identify a linked list of all true cases, a probability sample, a capture–recapture overlap, onset-to-outcome histories, or a final disposition cohort for suspected illness. It therefore cannot directly estimate permanent capture. In particular, it cannot separately quantify mild illness, never-alerted illness, or deaths outside any alert system. The distribution below is an explicit elicited synthesis, not a calibrated empirical posterior.

## External contextual inputs

No web current-outbreak count was used. The two quantitative contextual inputs below are retained in the frozen repository and were published before the cutoff:

1. WHO, [IHR Emergency Committee meeting report](https://www.who.int/news/item/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo---meeting-report), published **28 August 2026**, accessed in the repository record **1 September 2026**: 3–4× surveillance size. It supplies the case-prior anchor only.
2. de Padua and Akhmetzhanov, [historical Uganda BDBV reanalysis](https://wwwnc.cdc.gov/eid/article/32/10/26-1175_article), published **16 September 2026**, accessed in the repository record **20 October 2026**: historical modeled CFR estimates around 25–31% with uncertainty. It is used only to motivate a deliberately broad `.32` CFR compatibility center; its underascertainment and death assumptions are not transferred to DRC.

The newer [BVDOutbreakSize manuscript](https://epiforecasts.io/BVDOutbreakSize/dev/paper/) (published/accessed **16/20 October 2026**) is noted in `flexible_summary.json[121]` as finding poorly informed ascertainment and delay assumptions. It is qualitative corroboration of uncertainty only; none of its size estimates or outputs is used.

## Reproducible model

The script uses the Python standard library, seed **20261020**, and **400,000** joint draws. It calculates the anchor from the reference CSV, so no output quantile or input count is typed into the generator. All named judgment parameters appear in the script and audit JSON.

| Parameter | Value | Basis / meaning |
|---|---:|---|
| `who_factor_low`, `who_factor_high` | `3`, `4` | WHO's older multi-method range. |
| `persistent_gap_position` | `1.0` | Chooses factor 4, i.e. reporting `.250`, given ongoing Oct follow-up/access gaps; judgment, not a fitted conversion of follow-up. |
| `case_logit_sd` | `.65` | Broad uncertainty around case reporting; before CFR weighting it gives a factor 90% interval about 2.03–9.72. |
| `reported_community_share`, `community_share_concentration` | `.67`, `20` | `S ~ Beta(13.4,6.6)`, with `.67` from the latest weekly reported community-death share. Concentration is subjective, not sample size. |
| `community_capture_mean`, `community_capture_concentration` | `.30`, `7` | `Rcom ~ Beta(2.1,4.9)`: broad elicited community-death capture, reflecting access and death-alert gaps. Not an observed completeness rate. |
| `facility_capture_mean`, `facility_capture_concentration` | `.90`, `20` | `Rfac ~ Beta(18,2)`: greater visibility of facility deaths with residual uncertainty. Not borrowed from a historical complete-death assumption. |
| `cfr_median`, `cfr_log_sd` | `.32`, `.30` | `CFR ~ LogNormal(log(.32),.30²)`: central 90% roughly `.195–.524`, deliberately broad for historic and setting uncertainty. |
| `maturation_window_days` | `28` | Statistical report-date proxy, not an inferred delay distribution or biological parameter. |
| `recent_outcomes_unrealized_min`, `recent_outcomes_unrealized_max` | `0`, `.75` | Broad fraction of potential fatal outcomes in the recent proxy cohort that have not yet occurred. |
| `relative_delay_log_sd` | `.15` | Relative report-arrival-completeness nuisance sensitivity, central 90% approximately `.781–1.280`; not a reporting-delay estimate. |

For each draw, with `Rcase` as eventual case reporting and `Rdeath` as eventual death reporting:

```text
case_prior_center = 1 / [3 + 1.0 × (4 − 3)] = .250
logit(Rcase) ~ Normal(logit(.250), .65²)

S    ~ Beta(13.4, 6.6)
Rcom ~ Beta(2.1, 4.9)
Rfac ~ Beta(18, 2)
Rdeath = 1 / [S/Rcom + (1−S)/Rfac]
```

The death formula is harmonic because `S` is the fraction of **reported** deaths occurring in the community. If `D` reported deaths are split `SD` and `(1−S)D`, implied true deaths are `SD/Rcom + (1−S)D`. At parameter means this is `1/[.67/.30 + .33/.90] = .384615`; this is a check, not the final estimate.

For the maturation sensitivity, the script uses the reference-series value 28 days before anchor: 7,733 cases on 20 September. With `U ~ Uniform(0,.75)`,

```text
recent_fraction = (9552 − 7733) / 9552 = .190431323
M = 1 − recent_fraction × U, so M ∈ [.857176508, 1]
L = exp(Normal(0, .15²))
A = 4602 / 9552 = .481783920
implied_eventual_CFR = A × Rcase / (Rdeath × M × L)
weight = exp(−0.5 × [log(implied_eventual_CFR/.32)/.30]²)
```

Draws with implied CFR at least one receive zero weight. `M` accommodates unresolved outcomes in a report-date proxy and `L` accommodates differential reporting arrival **only in this compatibility weight**; neither appears in the reported permanent-underreporting factors. The effective weighted draws were **204,265.2**. Weighted probability that death reporting exceeds case reporting was **93.9%**—directionally consistent with the visibility distinction, while preserving substantial community-death loss uncertainty.

For each metric, weighted reporting-rate quantiles are obtained at probabilities `.05,.10,…,.95`. The output quantities are transformations of exactly those same unrounded quantiles:

```text
Q_underreporting_rate(p)   = 1 − Q_reporting_rate(1−p)
Q_underreporting_factor(p) = 1 / Q_reporting_rate(1−p)
```

Rates are rounded to three decimals and factors to two decimals only after all transformations. This produces a slight, expected difference from taking a reciprocal of the displayed three-decimal reporting rate.

## Results and contextual totals

| Metric | Reporting rate, median (90%) | Never-reported fraction, median (90%) | Underreporting factor, median (90%) |
|---|---:|---:|---:|
| Cases | .250 (.126–.436) | .750 (.564–.874) | **4.00 (2.30–7.96)** |
| Deaths | .407 (.196–.666) | .593 (.334–.804) | **2.46 (1.50–5.11)** |

For context only, multiplying the confirmed anchors by the **unrounded** factor quantiles gives anchor-scaled equivalents of `9,552 × 3.998904 = 38,198` cases (90%: 21,926–76,062) and `4,602 × 2.458768 = 11,315` deaths (90%: 6,912–23,502). These are not corrected totals: they conditionally assume the anchor confirmations are the eventual numerator. Reports pending for pre-anchor events are deliberately outside this task and belong to the late-reporting assessment.

## Comparison with the mounted prior

The 13 October run was anchored on 10 October at 8,978 cases and 4,336 deaths, with case factor **4.00 (2.30–7.99)** and death factor **2.46 (1.50–5.09)**. The new reference anchor adds `9,552−8,978 = 574` confirmed cases and `4,602−4,336 = 266` confirmed deaths; the apparent CFR changes by `48.178%−48.296% = −0.117` percentage points. Those additions mix new events, late reporting and reconciliation, so they cannot validate an estimate about events that will never be confirmed.

The newer summaries show continued sub-target contact follow-up and resistance/death-alert gaps, but no direct completeness audit or eventual-status validation. I therefore retained the case center and the location-specific death judgments. The minor changes in interval endpoints arise from using the updated anchor and deterministic new random seed/draws, not from claiming measured improvement in reporting.

## Self-check

The generator passed validation: exactly **6 rows**, two metrics × three quantities; exact requested **24-column** header; DRC only; no horizon fields; all reporting rates in `(0,1]`, underreporting rates in `[0,1)`, and factors at least 1; and ascending quantiles from `lo90` to `hi90`. It checks every unrounded median and bound against the direct complementary/reciprocal transform above before writing the CSV. Thus every displayed number is traceable to the code, parameter table, reference CSV anchor, and audit file.
