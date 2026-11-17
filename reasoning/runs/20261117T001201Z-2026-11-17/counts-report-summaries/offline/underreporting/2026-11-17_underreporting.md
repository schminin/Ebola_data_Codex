# DRC permanent-underreporting nowcast: 17 November 2026

The median estimated share never reported as confirmed is **78.0% for cases**, with central 90% interval **50.0–94.0%**, and **71.0% for deaths**, with interval **34.0–91.0%**. The corresponding factors are **4.55 (2.00–16.67)** and **3.45 (1.52–11.11)**. These are elicited, strongly prior-dependent distributions: the surveillance evidence does not identify the true denominator or measure absolute completeness.

## Target, cutoff and anchor

The runtime contract sets forecast_date to **2026-11-17** and the information cutoff to **2026-11-17T00:37:04Z**. The latest eligible row in `data/processed/DRC_numerical_data_daily.csv` is **2026-11-14**, containing **11,376 cumulative confirmed cases** and **5,568 cumulative confirmed deaths**. Both metric anchors therefore have that date. The latest metadata component values agree with this row. The metadata's July `checked_at` timestamp is stale; it is not the information cutoff.

For DRC alone, reporting rate r means the fraction of all true BDBV cases with symptom onset through the anchor, or true BDBV deaths occurring through the anchor, that are ever reported as confirmed. Subsequent confirmations of eligible events count as reported. Pending reports, incomplete daily follow-up and unresolved suspects are not automatically permanent omissions. Deaths occurring after the anchor are outside the death target. There are no future horizons, spillover estimates or forecasts of counts.

All forecast and intermediate arithmetic was performed by hand. Tools only listed files, selected/read source text and wrote/read static output. No program computed forecast values, intermediate quantities or numerical checks. Only population-level surveillance and access findings were retained; no biological or clinical implementation material was used or reproduced here.

## Sources read and temporal eligibility

Directory listings identify the consolidated summaries as the newest versions: context, spread, NPI and pharma summaries were modified on 16 November; dated September run outputs are older. These modification dates establish artifact versions, not publication dates. Selected INSP report histories run through publication on 15 November for observations on 14 November. `data/context-summaries/screened_reports.json` records screening of the latest INSP report on 16 November. The WHO report named `2026-11-07_afro_who_reports.pdf` has a null publication-date field in the selected community-death history, but was screened on 11 November, establishing availability before the cutoff without inventing an exact publication date. No source after the cutoff or internet source was used.

| Repository file and specific locator | Finding used |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv`, rows 7–14 November | Authoritative national case/death counts, recoveries and suspected stock; current and previous anchors. |
| `data/processed/DRC_numerical_data_daily_metadata.json`, component records and `insp_fallback` | Latest case/death values and date; report 184 provenance. |
| `data/context-summaries/context_summary.json`, record containing “For 14 November 2026, contact follow-up” and its report history | Latest and prior follow-up, missing provincial data, suspended activity in Bafwasende, and historical incomplete contact listing. |
| Same context file, record containing “During 1–7 November 2026, 66.8%” | Latest retained WHO community-death share and its comparison period. |
| Same context file, record containing “99.6% of notified alerts” | Alert verification on 11 November, missing Haut-Uele data, and 6 November comparison. |
| Same context file, entries for 12–14 November describing Bas-Uele burial capacity, resumed Haut-Uele alert reporting, community resistance, and North Ubangi communication constraints | Persistent death-ascertainment and access barriers, with some improvement in reporting coverage. |
| Same context file, community-behavior entries for 10–12 November | Transfer fears, community incident resolution, and compromise over response infrastructure; no measured national care-seeking omission rate. |
| `data/npi-summaries/npi_summary.json`, provincial contact entries explicitly dated 14 November | Five current contact-follow-up numerator/denominator pairs. |
| Same NPI file, North Kivu burial record containing “460 of 566”, and latest provincial burial entries | Weekly completion, deferrals, repeated older figures, latest Ituri ambiguity, and Bas-Uele/South Ubangi gaps. |
| `data/spread-summaries/spread_summary.json`, DRC country record and report history for report 184 | Latest notification date 14 November, publication 15 November; individual onset dates unavailable. |
| `data/pharma-summaries/pharma_summary.json`, free-of-charge-care record, sentence dated 12 November and published 13 November | Referrals from an Indigenous community to free care: limited favorable access evidence, without a population denominator. |
| `data/context-summaries/screened_reports.json`, final WHO and INSP entries | Pre-cutoff availability of selected reports. |
| `reasoning/2026-11-10_underreporting.md` and `prior_forecasts/underreporting/2026-11-10.csv` | Mounted prior assumptions, distributions and historical anchor; assessed against the newly read evidence. |

All national BDBV counts below come from the processed series. Qualitative sources interpret ascertainment; contacts, burial requests and community alerts are distinct surveillance denominators, not extra BDBV cases or deaths. No retained same-date national total conflicts with the series. The NPI summary explicitly flags unreconciled older North Kivu burial figures repeated in newer reports; these are not new-day totals. Ituri's latest burial percentages also have unclear denominators, discussed below. References cited inside the prior reasoning are not treated as independently read evidence unless retrieved from the current summaries in this run.

## Anchor arithmetic and comparison with the mounted prior

The apparent confirmed CFR is:

`5,568 / 11,376 = (5,568/48)/(11,376/48) = 116/237 = 0.489451...`, or **48.9451%**.

The prior anchor, 7 November, remains **10,920 cases and 5,323 deaths** in the current series. Its CFR is checked by `10,920 × 0.4875 = 5,323.5`, so `5,323/10,920 = 0.4875 − 0.5/10,920 ≈ 0.487454`, or **48.7454%**. The change is approximately `48.9451 − 48.7454 = 0.1997` percentage points: too small and too timing-sensitive to identify a change in permanent ascertainment.

Reported increments are `11,376 − 10,920 = 456` cases and `5,568 − 5,323 = 245` deaths. The new case reports constitute `456/11,376 = 9.5/237 ≈ 0.040084`, or **4.01%**, of the current reported cumulative total. This is a scale check, not the weight of new true events: report dates and event dates differ, and the unseen denominator is unknown. It argues against allowing one week's process indicators to radically shift an outbreak-to-date estimate.

At the current anchor, the series records **3,083 recoveries** and **1,681 suspected cases in isolation**. The outcome residual is `11,376 − 5,568 − 3,083 = 2,725`. Since `11,376 × 0.24 = 2,730.24`, its fraction is `0.24 − 5.24/11,376 ≈ 0.239539`, or **23.95%**. This residual is not a count of current illness or missed deaths: incomplete recovery/outcome records can contribute. Neither the residual nor the suspected stock is added to permanent omissions.

The mounted prior used reporting medians **0.210 for cases** and **0.290 for deaths**, with broad uncertainty. New observations show contact-follow-up recovery from 69.8% to 83.1% and stronger verification among notified alerts. However, the listed-contact denominator is smaller, provincial reporting remains incomplete, and death-alert/burial gaps persist. I make a small **+0.010 absolute case-reporting median adjustment**, `0.210 + 0.010 = 0.220`, reversing the prior's one-point deterioration judgment for cases. The death median remains **0.290**, a **zero** net revision. Quartile and outer reporting knots stay unchanged for both metrics.

These are judgmental changes, not fitted effect sizes. The modest case improvement reflects better visible surveillance; incomplete coverage prevents translating the full process improvement into completeness. Persistent community-death notification and burial problems offset favorable surveillance evidence for deaths. There is no true-event denominator with which to score the prior's absolute reporting rates. The 456/245 report increments are not errors in an underreporting forecast, which did not predict increments. Historical anchors are confirmed, while the prior's extrapolation of worsening contact performance is moderated by the subsequent recovery. Retaining the death distribution reflects mixed new evidence, not a claim that it has been validated.

## Triangulation and separation from reporting delay

### CFR and missed milder illness

An apparent CFR near 49% supports concern about severity selection, but access barriers can also raise true mortality. No representative all-case CFR is available in the retained evidence. Use eventual true CFRs of **30%, 40% and 50%** as broad epidemiological sensitivity assumptions, not observed current-outbreak values. For aligned, mature cohorts with eventual reports, approximately:

`observed CFR = true CFR × r_death/r_case`.

Holding the death-reporting median at 0.290, the implied case reporting sensitivities are:

- `0.30 × 0.290 / (116/237) = 0.087 × 237/116 = 0.17775`.
- `0.40 × 0.290 / (116/237) = 0.116 × 237/116 = 0.23700`.
- `0.50 × 0.290 / (116/237) = 0.145 × 237/116 = 0.29625`.

Thus the selected case median 0.220 is compatible with this illustrative range. At both reporting medians, the anchor-scaled death/case ratio becomes `(116/237) × (0.220/0.290) = 88/237 ≈ 0.371308`, or **37.13%**. An illustrative 10% maturation uplift would give `0.371308 × 1.10 ≈ 0.408439`, or **40.84%**. This is a sensitivity check only, not an estimate of late reports or future deaths and not an addition to the death anchor.

Recent cases may not yet have died, and deaths already occurring may be reported later. Differential reporting delays can move the observed CFR in either direction. Aggregate report-date data cannot align cohorts or establish a final CFR. Net: CFR supports lower case than death reporting and a broad case-reporting sensitivity range conditional on assumed death capture; it does not identify either absolute rate. The small recent CFR change causes no separate numerical update.

### Contact listing and follow-up

The NPI summary gives these pairs for 14 November: Ituri **4,258/5,298**, North Kivu **14,130/17,074**, Haut-Uele **2,227/2,497**, Tshopo **723/841**, and North Ubangi **154/154**.

By hand:

`4,258 + 14,130 + 2,227 + 723 + 154 = 21,492` followed;

`5,298 + 17,074 + 2,497 + 841 + 154 = 25,864` listed;

`25,864 × 0.831 = 21,492.984`, so `21,492/25,864 = 0.831 − 0.984/25,864 ≈ 0.830962`, or **83.0962%**, matching the stated **83.1%**.

The daily gap is `25,864 − 21,492 = 4,372`, or approximately **16.9038%**. The headline improvement over the prior anchor is `83.1 − 69.8 = 13.3` percentage points; the gap to the stated 95% target is `95.0 − 83.1 = 11.9` points. Nevertheless, relative to the prior's read and documented 33,346 listed contacts and 23,276 followed, the listed denominator fell by `33,346 − 25,864 = 7,482` and the followed count fell by `23,276 − 21,492 = 1,784`. These are not the same cohort or geographic coverage. South Ubangi is unreported on 14 November; the context history still documents Bafwasende suspension through 9 November without establishing subsequent restoration.

The current context summary also retains the historical 10 August warning of about **eight contacts listed per confirmed case**, versus an expected **40–60**, and estimated actual tracing coverage of **12–18%**. Arithmetic `8/60 = 13.3%` and `8/40 = 20.0%` shows the rough listing shortfall; these historical benchmarks are not a current national completeness estimator.

Net: the roughly 17% current daily gap and incomplete listing support substantial hidden-chain uncertainty, but missed visits can be recovered and cases can enter through other routes. They are not 17% permanent case loss. Recovery in the observed follow-up rate supports the small +1 percentage point case-reporting judgment; denominator changes and geographic exclusions limit its size. No contact percentages are multiplied into the reporting distribution.

### Alerts, unresolved suspects and never-tested illness

The context summary reports **99.6%** verification of notified alerts on **11 November**, across six reporting provinces, with Haut-Uele alert data unavailable. The verification gap is `100 − 99.6 = 0.4%`, compared with `100 − 92.3 = 7.7%` on 6 November: an improvement of `7.7 − 0.4 = 7.3` percentage points among notified alerts. Haut-Uele alert reporting resumed on 13 November with all its notified alerts verified. These are favorable observations about the visible surveillance pipeline, not evidence that all illness is notified or eventually confirmed.

The latest retained national aggregate verification finding is dated 11 November; I do not extrapolate an unobserved 14 November rate. The series' 1,681 unresolved suspected cases is a stock, not a cohort of never-confirmed BDBV cases. The evidence does not establish how many suspects are never tested, their true BDBV prevalence, final case classification, or the frequency of unrecognized mild illness. Net: improved processing supports the small case-reporting revision; unknown upstream losses sustain broad uncertainty. There is no identifiable permanent-loss percentage from this signal, and pending cases contribute zero automatic omission adjustment.

### Community deaths, burial gaps and fatal-event capture

The latest retained WHO community-death observation is **66.8% of confirmed deaths during 1–7 November**, unchanged from **25–31 October**. The prior used **64.9% during 26 October–1 November**. Their numerical difference is `66.8 − 64.9 = 1.9` percentage points, but the windows overlap and differ; the report's matched-window comparison is unchanged, so this is not treated as a measured deterioration. Confirmed community deaths demonstrate capture outside facilities while indicating major access gaps. They are not a 66.8% missed-death share.

The newer WHO burial aggregate is **460 of 566 requested burials** in North Kivu during **30 October–5 November**. `566 × 0.813 = 460.158`; therefore `460/566 ≈ 0.812721`, or **81.2721%**. The residual is `566 − 460 = 106`, or **18.7279%**. The earlier aggregate was **407/510** during 26 October–1 November: `510 × 0.798 = 406.98`, so `407/510 ≈ 79.8039%`. The completion difference is approximately `81.2721 − 79.8039 = 1.4682` percentage points, with overlapping windows, not a clean trend estimate. Requests can carry over; the NPI summary explicitly describes deferrals and repeated older figures.

Latest local evidence remains adverse: on 14 November Bas-Uele burial teams performed no burials and did not manage **four reported community deaths**; South Ubangi had **one unsuccessful burial attempt**. Those deaths are not established as BDBV deaths. The context summary describes absent burial teams, weak community-death alerts and low engagement in Bas-Uele on 13 November. Ituri's 14 November NPI entry reports **55 burials (59%)** and **23 failures/refusals (20%)** without a common reconciled denominator. In particular, `55 + 23 = 78`, while `59 + 20 = 79%`; the reported categories cannot be assumed to exhaust a common population. I do not infer a national unsafe-burial or omission fraction from them.

Net: functioning community-death reporting and substantial burial completion support better-capture scenarios; weak alerts, capacity gaps and refusal support a broad missed-death tail. The final unsafe-burial share among all true BDBV deaths is unknown. Burial failure is neither necessary nor sufficient for a death to remain unconfirmed. This mixed signal supports **no median death-reporting change**, not an extra multiplicative loss factor.

### Care seeking, distrust, abscondment, access and count harmonization

Current context reports transfer fears, persistent localized resistance, insecurity, strikes/payment disruptions and inadequate communication resources for contact follow-up and active case finding. Countervailing evidence includes a reported compromise over response infrastructure at Mangothe on 12 November and resolution of **16 of 18** recorded North Kivu community incidents within 48 hours that day: `16/18 = 8/9 ≈ 88.9%`, leaving `18 − 16 = 2` unresolved. These are selected incident reports, not a representative care-seeking survey. The pharma summary records **eight** people from an Indigenous community referred for free care on 12 November; without a denominator this is only limited favorable access evidence, not a numerical completeness estimate.

Historical abscondment and care refusal support concern about outcomes outside surveillance. An already confirmed person who absconds is still a reported case; only a subsequently unascertained death could create a new omission in the death target. No representative mild-presentation, care-seeking, abscondment or distrust loss rate is available. Geographic omissions, table reconciliation and count harmonization can produce late entry rather than permanent loss. Net: barriers favor incomplete reporting, especially for less conspicuous illness, but their national magnitude is unidentified. They overlap with contact and community-death signals and are not added as independent losses.

## Combining the evidence into one distribution per metric

This is an explicit elicitation update, not a fitted model or independent multiplication of process failures. The prior supplies a broad distribution for the unobserved denominator; the new evidence changes only the central case scenario. CFR constrains the relative case/death interpretation weakly, while contacts and alerts inform the direction of the case update. Community mortality, burial capacity and upstream notification constrain death optimism. No current denominator audit supports narrowing uncertainty or relocating the tails.

| Reporting percentile | Cases | Deaths | Judgment and basis |
|---:|---:|---:|---|
| 5 | 0.060 | 0.090 | Retained severe-omission prior scenario: never-listed chains and inaccessible populations remain unmeasured. These are not observed rates. |
| 25 | 0.100 | 0.170 | Retained substantial-omission scenario; good processing among notified events does not identify upstream capture. |
| 50 | 0.220 | 0.290 | Cases: prior 0.210 + 0.010 for recovering visible surveillance, restrained by changing denominators. Deaths: prior 0.290 + 0.000 because fatal-event evidence remains mixed. |
| 75 | 0.340 | 0.460 | Retained better-capture scenario, crediting subsequent confirmation and functioning community surveillance. |
| 95 | 0.500 | 0.660 | Retained optimistic prior scenario; its placement is uncertain, not empirically estimated. Higher completeness remains possible above this percentile. |

The evidence cannot distinguish these absolute levels from substantially higher completeness with confidence. Retaining them is a prior-dependent judgment, not a conclusion that the latest process rates imply 78% or 71% omission. A zero central update would also be defensible; the exact one-point case adjustment expresses a modest response to the new evidence, without claiming measured precision.

Cases receive lower reporting than deaths because mild or less conspicuous illness is easier to miss; fatal events are more visible and confirmed community deaths demonstrate some reporting outside care. The median difference is `0.290 − 0.220 = 0.070`, or **seven percentage points**, versus eight in the prior. That difference is an assumption informed by mechanism and CFR consistency, not an observed reporting-rate contrast. Deaths still have large permanent-loss uncertainty. The distributions are separate marginals; no assumption of independent case/death uncertainty is made.

For each metric define a continuous piecewise-linear quantile function through these knots, with p0/p100 endpoints **0.020/0.900 for cases** and **0.030/0.980 for deaths**, retained from the prior. Thus the entire reporting support is positive and no greater than one. For percentiles a ≤ p ≤ b:

`Q_r(p) = Q_r(a) + [(p−a)/(b−a)] × [Q_r(b)−Q_r(a)]`.

The hand-calculated step per five percentile points is:

| Segment | Cases | Deaths |
|---|---|---|
| p5–p25 | `(0.100−0.060)/4 = 0.010` | `(0.170−0.090)/4 = 0.020` |
| p25–p50 | `(0.220−0.100)/5 = 0.024` | `(0.290−0.170)/5 = 0.024` |
| p50–p75 | `(0.340−0.220)/5 = 0.024` | `(0.460−0.290)/5 = 0.034` |
| p75–p95 | `(0.500−0.340)/4 = 0.040` | `(0.660−0.460)/4 = 0.050` |

For example, case p40 is `0.100 + 3 × 0.024 = 0.172`, and death p65 is `0.290 + 3 × 0.034 = 0.392`. The case revision tapers to zero at the unchanged quartiles; it does not shift the extreme scenarios.

## Complete quantile and transform ledger

Let U = 1−r and F = 1/r. Both transforms decrease as r increases, so `Q_U(p) = 1−Q_r(100−p)` and `Q_F(p) = 1/Q_r(100−p)`. Read the reporting columns below downward for the reporting CSV rows; read complement and reciprocal columns upward for the underreporting rows. Each complement is ordinary subtraction. Each reciprocal is calculated as `1000/(1000r)` and rounded only at the final step to two decimals.

| p | Case r | 1−r | 1/r | Death r | 1−r | 1/r |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 0.060 | 0.940 | 16.67 | 0.090 | 0.910 | 11.11 |
| 10 | 0.070 | 0.930 | 14.29 | 0.110 | 0.890 | 9.09 |
| 15 | 0.080 | 0.920 | 12.50 | 0.130 | 0.870 | 7.69 |
| 20 | 0.090 | 0.910 | 11.11 | 0.150 | 0.850 | 6.67 |
| 25 | 0.100 | 0.900 | 10.00 | 0.170 | 0.830 | 5.88 |
| 30 | 0.124 | 0.876 | 8.06 | 0.194 | 0.806 | 5.15 |
| 35 | 0.148 | 0.852 | 6.76 | 0.218 | 0.782 | 4.59 |
| 40 | 0.172 | 0.828 | 5.81 | 0.242 | 0.758 | 4.13 |
| 45 | 0.196 | 0.804 | 5.10 | 0.266 | 0.734 | 3.76 |
| 50 | 0.220 | 0.780 | 4.55 | 0.290 | 0.710 | 3.45 |
| 55 | 0.244 | 0.756 | 4.10 | 0.324 | 0.676 | 3.09 |
| 60 | 0.268 | 0.732 | 3.73 | 0.358 | 0.642 | 2.79 |
| 65 | 0.292 | 0.708 | 3.42 | 0.392 | 0.608 | 2.55 |
| 70 | 0.316 | 0.684 | 3.16 | 0.426 | 0.574 | 2.35 |
| 75 | 0.340 | 0.660 | 2.94 | 0.460 | 0.540 | 2.17 |
| 80 | 0.380 | 0.620 | 2.63 | 0.510 | 0.490 | 1.96 |
| 85 | 0.420 | 0.580 | 2.38 | 0.560 | 0.440 | 1.79 |
| 90 | 0.460 | 0.540 | 2.17 | 0.610 | 0.390 | 1.64 |
| 95 | 0.500 | 0.500 | 2.00 | 0.660 | 0.340 | 1.52 |

Manual division details for the revised case entries are `1000/124 = 8.0645... → 8.06`; `1000/148 = 6.7568... → 6.76`; `1000/172 = 5.8140... → 5.81`; `1000/196 = 5.1020... → 5.10`; `1000/220 = 4.5455... → 4.55`; `1000/244 = 4.0984... → 4.10`; `1000/268 = 3.7313... → 3.73`; `1000/292 = 3.4247... → 3.42`; `1000/316 = 3.1646... → 3.16`.

For death central entries: `1000/194 = 5.1546... → 5.15`; `1000/218 = 4.5872... → 4.59`; `1000/242 = 4.1322... → 4.13`; `1000/266 = 3.7594... → 3.76`; `1000/290 = 3.4483... → 3.45`; `1000/324 = 3.0864... → 3.09`; `1000/358 = 2.7933... → 2.79`; `1000/392 = 2.5510... → 2.55`; `1000/426 = 2.3474... → 2.35`. All other entries use the same displayed division rule; for instance `1000/60 = 16.6667... → 16.67`, `1000/660 = 1.5152... → 1.52`.

CSV columns `lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90` correspond respectively to p5,p10,p15,p20,p25,p30,p35,p40,p45,p50,p55,p60,p65,p70,p75,p80,p85,p90,p95. This mapping and the ledger trace every numeric CSV quantile to the knot assumptions and hand arithmetic.

In particular, case U median is `1−0.220 = 0.780`, with 90% bounds `[1−0.500,1−0.060] = [0.500,0.940]`; case F median is `1/0.220 → 4.55`, with bounds `[1/0.500,1/0.060] → [2.00,16.67]`. Death U median is `1−0.290 = 0.710`, with bounds `[1−0.660,1−0.090] = [0.340,0.910]`; death F median is `1/0.290 → 3.45`, with bounds `[1/0.660,1/0.090] → [1.52,11.11]`.

## Conditional corrected totals for context

Using exact rates, not rounded factors:

- Cases: `11,376/0.220 = 1,137,600/22 ≈ 51,709.09`; illustrative 90% endpoints `11,376/0.500 = 22,752` and `11,376/0.060 = 189,600`.
- Deaths: `5,568/0.290 = 556,800/29 = 19,200`; illustrative 90% endpoints `5,568/0.660 = 556,800/66 ≈ 8,436.36` and `5,568/0.090 = 556,800/9 ≈ 61,866.67`.

These are anchor-scaled illustrations conditional on no additional eligible confirmations, not complete event-date nowcasts of totals. If A denotes already reported eligible events and L later confirmations of events occurring through the anchor, the appropriate relationship is `true total = (A+L)/r`, not simply `A/r`. L belongs to the separate late-reporting task. Report-date aggregates also do not fully establish onset/death-date eligibility. No unresolved suspect or deferred report is declared permanently missing here.

## Manual self-check and limits

No output for 17 November existed at discovery, so the unsuffixed paths are `forecasts/underreporting/2026-11-17.csv` and `reasoning/2026-11-17_underreporting.md`.

- Six data rows, one for each of two metrics crossed with three quantities; all use forecast_date 2026-11-17, anchor_date 2026-11-14 and country DRC. The exact requested header has five identifying fields plus nineteen quantile fields and no horizon columns.
- Reporting entries lie in (0,1]: cases 0.060–0.500 and deaths 0.090–0.660. Underreporting entries lie in [0,1): cases 0.500–0.940 and deaths 0.340–0.910. Factors are at least one: cases 2.00–16.67 and deaths 1.52–11.11. Full-distribution endpoints also respect the domains.
- All reporting interpolation steps are positive. Reversing complements and reciprocals yields ascending underreporting rows. Every row satisfies `lo90 ≤ lo80 ≤ ... ≤ lo10 ≤ median ≤ hi10 ≤ ... ≤ hi90`.
- Every median and bound was manually matched to the ledger. Complements are exact at three decimals; factors agree with the reciprocal transform of the corresponding opposite reporting quantile within two-decimal rounding. No independently chosen underreporting bounds are used.
- Every CSV value traces to the runtime dates, reference series, judgmental knots, interpolation and ledger. All current-outbreak observations used here trace to repository files actually read. Prior-only comparator counts are explicitly identified. Assumed CFRs, maturation sensitivity and reporting parameters are labeled judgments, not measurements.
- The case/death difference is justified by severity selection, fatal-event visibility and observed community confirmation, tempered by missed community deaths. Its exact size and the one-point case revision remain uncertain.

The main limitations are the unobserved true-event denominator, unseen or never-listed chains, nonrepresentative surveillance process denominators, incomplete geographic coverage, unresolved final case/outcome status, and separation of permanent loss from later capture. The wide intervals represent elicited uncertainty rather than frequentist coverage guarantees. This is a present-state nowcast of the fraction never confirmed, distinct from reporting delay and from any four-week forecast of counts, regime or spillover.
