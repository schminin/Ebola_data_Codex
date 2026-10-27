# DRC permanent-underreporting nowcast, 27 October 2026

The median share of true events never reported as confirmed is **0.780 for cases and 0.700 for deaths**. The corresponding factors are **4.55 (central 90% interval 2.00–16.67)** and **3.33 (1.52–11.11)**. These are judgmental uncertainty distributions, strongly dependent on the mounted prior; the surveillance evidence does not identify absolute reporting completeness. New evidence is mixed and does not warrant a numerical change to that prior.

The runtime contract specifies forecast_date **2026-10-27** and information cutoff **2026-10-27T00:39:54Z**. The latest eligible reference-series row is **2026-10-24**, with **9,964 cumulative confirmed cases and 4,841 cumulative confirmed deaths**. This is anchor_date for both metrics. The target is eventual confirmed reporting of all true BDBV cases with onset, or deaths with date of death, through that date in DRC. Later confirmation of an eligible event belongs in the reporting numerator. A death occurring after the anchor is outside the death target, even if its case began earlier. There are no future horizons.

All arithmetic below was done by hand, including the quantiles and reciprocals. Tools were used for repository discovery, selective searches/reads and writing, without internet or computational forecasting code. Only population-level surveillance and high-level access findings enter the estimate. No operational biological or clinical implementation content is used or reproduced in this document.

## Repository evidence and cutoff

Directory listings identify the consolidated context, spread, NPI and pharma summaries as the newest versions, modified on 26 October; September run-output files are older. Modification dates only identify versions. Publication histories or pre-cutoff screening establish availability of the retained evidence. The latest INSP findings concern 24 October and have publication date 25 October; the relevant report was screened on 26 October. The WHO report dated 19 October was screened on 22 October, establishing availability before this cutoff despite a null exact publication date in some summary records.

Files actually read, with reproducible locators:

| File | Evidence used |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` | Authoritative national counts; 18 and 24 October rows; recoveries and suspected cases in isolation; blank confirmed fields on 7–8 October. |
| `data/processed/DRC_numerical_data_daily_metadata.json` | `insp_fallback`: 24 October, INSP report 163; case/death component latest dates are 21 October. Its old July `checked_at` is not the issue time. |
| `data/context-summaries/context_summary.json` | Contact follow-up at line 4579; mortality at 19414; listing and alert investigation at 22144; reporting discrepancy at 3359; Bolebole fear-related low service use at 28147; final entries on concealed illness in Bakanja, North Ubangi facility access, Wapinda abscondment, Yakoma refusal and Bole Bole service suspension. |
| `data/npi-summaries/npi_summary.json` | Contact totals at line 747; Ituri burial completion at 1640; associated report histories. |
| `data/spread-summaries/spread_summary.json` | DRC records with province `Nord Ubangi`, locations `Nord Ubangi` and `Wapinda`: new confirmed notifications on 19 October, unresolved introduction date, publication 20 October. |
| `data/pharma-summaries/pharma_summary.json` | Mayogo/Isiro entry at line 6513: fear-related low service use, observation 12 October/publication 13 October. Latest Yakoma and Wapinda entries concern high-level service support on 24 October/publication 25 October, without an ascertainment outcome; no quantitative correction inferred. |
| `data/context-summaries/screened_reports.json` | WHO 19 October report screened 22 October; INSP 24 October report screened 26 October. |
| `reasoning/2026-10-20_underreporting.md` | Mounted prior for this task: assumptions, anchor and quantile construction. Older references inside it were not assumed to have been read in this run. |
| `prior_forecasts/underreporting/2026-10-20.csv` | Prior six-row reporting/complement/reciprocal distribution. |

All national case/death counts in this analysis come from the processed CSV. Contacts and burial requests are separately labelled process denominators, not alternate national outbreak totals. Metadata component values of 9,765 cases and 4,727 deaths on 21 October are older than the combined-series anchor, not conflicting same-date totals. The selected qualitative evidence supplies no competing same-date national case/death total used here. The unresolved September/October Wapinda introduction date and the 23 October contact percentage discrepancy are retained as data-quality uncertainties. No local counts are added to the national series.

## Anchor arithmetic and comparison with the prior

Manual confirmed CFR at the new anchor:

`9,964 × 0.485 = 4,832.54; 4,841 − 4,832.54 = 8.46;`

`4,841 / 9,964 = 0.485 + 8.46/9,964 ≈ 0.485849 = 48.5849%.`

The row also records 2,670 recoveries and 1,008 suspected cases in isolation. The incomplete-outcome residual is `9,964 − 4,841 − 2,670 = 2,453`. Since `9,964 × 0.246 = 2,451.144`, its share is `0.246 + 1.856/9,964 ≈ 0.246186`, or 24.62%. These are not necessarily people still ill: outcome reporting can be incomplete. The residual is not a count of missed deaths. The suspected stock is pending and is not added to true cases or permanent omissions. Blank confirmed cells on 7–8 October are missing reports, not zero incidence.

The prior's anchor was 18 October: 9,552 cases and 4,602 deaths. Those historical values remain unchanged in the current CSV. Subsequent reported increments are `9,964 − 9,552 = 412` cases and `4,841 − 4,602 = 239` deaths. The prior-anchor CFR is `4,602/9,552 = 0.48 + 17.04/9,552 ≈ 0.481784`. Its change is `48.5849 − 48.1784 ≈ +0.4065` percentage points. This small rise is compatible with maturation, differential reporting delay, severity selection or changes in fatality; it does not independently establish more permanent omission.

The prior had reporting medians 0.220 for cases and 0.300 for deaths, with central 90% intervals 0.060–0.500 and 0.090–0.660. Compared with evidence available then, contact follow-up and the latest burial-completion snapshot improved and weekly community-death share fell, while alert investigation worsened and local access problems continued. Changes in geographic coverage prevent treating the daily percentages as a consistent national trend. The cumulative target also includes earlier events, so recent process changes have diluted relevance to its reporting rate.

No independent true-event denominator or final ascertainment audit has appeared. Therefore the prior cannot be scored against observed reporting completeness. The 412/239 increments include newer events and possibly late reports; they are not prediction errors for this underreporting task. I retain every quantile after reassessment, updating the anchor, evidence, arithmetic and contextual totals. This is prior retention under weak identification, not empirical validation or an inference that reporting remained exactly constant.

## Signal assessment and separation from delay

**CFR and missed milder cases.** A 48.58% apparent confirmed CFR supports concern about selection toward severe illness, although high underlying mortality under poor access could also explain it. No independent all-case eventual fatality estimate is identified in the retained evidence. As explicit sensitivity assumptions, consider eventual true CFRs of 30%, 40% and 50%, rather than treating any of them as an observed current-outbreak value.

For an aligned, matured cohort with eventual reporting, `observed CFR ≈ true CFR × r_death/r_case`. Conditional on the death reporting median 0.300, illustrative case rates are:

- `0.30 × 0.300 / 0.485849 = 0.090/0.485849 ≈ 0.185`.
- `0.40 × 0.300 / 0.485849 = 0.120/0.485849 ≈ 0.247`.
- `0.50 × 0.300 / 0.485849 = 0.150/0.485849 ≈ 0.309`.

The selected case median 0.220 is compatible with this broad sensitivity range, but the exercise cannot identify either absolute reporting rate. At both medians, the anchor-scaled death/case ratio is `0.485849 × 0.220/0.300 ≈ 0.356289`, or 35.63%. A hypothetical 10% cohort-maturation increase gives `0.356289 × 1.10 ≈ 0.391918`, or 39.19%. That is a sensitivity to future outcomes, not an addition to deaths through the anchor. Late reporting could alter the apparent ratio in either direction. The incomplete outcomes and unaligned reporting dates prevent a direct CFR-based correction. Net judgment: lower case than death reporting remains plausible; zero additional point adjustment from the small CFR change.

**Contact listing and follow-up.** The historical August assessment in the context summary reports about eight listed contacts per confirmed case against an expected 40–60. By hand, `8/60 = 13.3%` and `8/40 = 20.0%`; the source's assessed actual tracing coverage is 12–18%. This is an older warning of upstream omissions, not a current reporting-rate estimate.

On 24 October, 32,697 of 37,552 listed contacts were seen. The daily gap is `37,552 − 32,697 = 4,855`; `4,855/37,552 ≈ 0.129287`, leaving 87.0713% seen, consistent with 87.1% reported. Compared with the prior's 76.9% snapshot, the headline increase is `87.1 − 76.9 = 10.2` points. It is not a matched comparison: the reporting geography changes. The context summary says no contacts were seen in Kayna or Manguredjipa that day, and describes other local gaps. For 23 October, 88.4% in the surveillance section conflicts with 88.1% in key messages, a `0.3`-point discrepancy.

Magnitude judgment: a roughly 13% daily gap among listed contacts, alongside historical listing failures, keeps substantial unobserved-chain scenarios plausible. Improved follow-up supports the upper reporting tail. Missed visits may be recovered; the never-listed population remains unknown. Neither the daily gap nor the historical listing ratio is assigned a direct permanent-loss multiplier. Numerical update: zero.

**Suspected illness and alert investigation.** On 23 October the summary reports 84.2% alert verification and 81.8% investigation of validated suspected patients across five reporting provinces. Complements are `100 − 84.2 = 15.8%` and `100 − 81.8 = 18.2%`. On 24 October investigation is 88.4% across four provinces, leaving `100 − 88.4 = 11.6%`. For 19 October the corresponding investigation rate was 95.9%, leaving 4.1%; the headline investigation gap increased by `11.6 − 4.1 = 7.5` points, but coverage changes and daily fluctuation limit comparison.

These process gaps concern a selected population already in surveillance. They neither identify true BDBV status nor establish final failure to confirm. The reference-series 1,008 suspects in isolation have unknown final status here. There is no representative denominator for true cases never tested, no final disposition of all pending alerts, and no estimate of the frequency or detection probability of milder disease. Net direction: concern about permanent loss remains, with competing scope/delay explanations; magnitude is not identifiable. Zero direct numerical adjustment; uncertainty remains broad.

**Community deaths and burial access.** Newly available WHO evidence for 12–18 October reports 61.1% of confirmed deaths in the community, down from 67.4% the preceding week: `67.4 − 61.1 = 6.3` points. The mounted prior used the older 67.0% value for 28 September–4 October; the new value is `67.0 − 61.1 = 5.9` points lower than that earlier observation. These are different observation windows, not a revision of the same value.

A majority of confirmed deaths still occur outside designated facilities. This indicates access failures while demonstrating that community fatal events can reach confirmed reporting. It is not the proportion of deaths missed. On 24 October Ituri completed 56 burials from 78 requests, including eight carried over: `56/78 = 28/39 ≈ 71.79%`; `78 − 56 = 22` uncompleted, `22/78 = 11/39 ≈ 28.21%`. Resistance was reported in Bambu, Mangala, Fataki and Mandima. The prior's snapshot was `44/76 = 11/19 ≈ 57.89%`, so the latest completion snapshot is higher by about `71.79 − 57.89 = 13.90` points.

Burial requests are not confirmed BDBV deaths; carryover is explicit, and failed completion does not establish absent confirmation. No representative unsafe-burial prevalence or final confirmed-status audit of community mortality is available. Net direction: recent improvement favors greater capture, but resistance and unseen fatalities justify a wide lower death-reporting tail. Zero conversion of the 28.21% process gap into permanent death omission, and zero separate numerical update.

**Care seeking, access, concealment and harmonization.** The Mayogo/Isiro pharma entry documents fear-related low service use; the newer Bolebole context entry reports the same barrier for 19 October. Concealed sick people in Bakanja were subsequently identified on 23 October, without stated confirmation status. The 24 October context entries report no dedicated Ebola care/isolation facility in North Ubangi, an already-confirmed patient leaving care in Wapinda, a family's refusal of isolation in Yakoma, and service suspension at Bole Bole after an incident following a death. These are high-level access observations, not quantified final losses.

Concealed illness that is later identified may represent delay rather than permanent omission. A confirmed person leaving care is already counted as a case, though later outcome capture may be incomplete. Fear and access barriers plausibly keep milder illness out of surveillance, a general epidemiological judgment without a measured current prevalence. Recognition of new notifications in Wapinda on 19 October supports continuing geographic uncertainty; the spread summary's conflicting introduction dates prevent assigning a precise unseen duration. Administrative harmonization or reporting discrepancies can reflect delayed entry or reclassification, not permanent loss.

Net direction and magnitude: these overlapping barriers support substantial possible omission and wider uncertainty, especially for less conspicuous illness, but no national percentage can be extracted. Their individual direct numerical adjustments are zero. They are considered jointly, not multiplied with contact, alert or burial gaps. The newest pharma entries provide no quantified change in eventual ascertainment.

## Combining evidence into one distribution per metric

This is an elicited distribution, not a fitted likelihood or a frequentist confidence interval. The absolute levels are judgment calls inherited from the mounted prior and reassessed against the current evidence. The method has no hidden weights: use CFR to check plausibility of the relative case/death ordering; use surveillance failures to retain substantial omission scenarios; use functioning surveillance and recent improvements to retain optimistic scenarios; and make no numerical shift without evidence distinguishing permanent losses from recoverable delay. This leaves the five reporting-rate knots below unchanged.

| Reporting percentile | Cases | Deaths | Judgment and evidence basis |
|---:|---:|---:|---|
| 5 | 0.060 | 0.090 | Severe upstream omissions from unobserved chains and inaccessible communities. |
| 25 | 0.100 | 0.170 | Large omissions despite functioning surveillance for some events. |
| 50 | 0.220 | 0.300 | Substantial cumulative omission; case/death ordering compatible with the CFR sensitivity. |
| 75 | 0.340 | 0.460 | Better eventual capture through recovered follow-up and successful alert entry. |
| 95 | 0.500 | 0.660 | Optimistic capture including late confirmations, with residual unobserved events. |

The exact levels are weakly identified and contestable. Historical contact-listing failures cannot validate a 22% case reporting median; community-death share cannot validate a 30% death reporting median. A different defensible prior could give substantially different medians. The broad tails reflect this missing information, rather than false precision from daily process percentages.

Cases have lower reporting because milder illness may escape recognition and care seeking. Deaths are more conspicuous, and many community deaths demonstrably enter confirmed reporting. The median reporting advantage for deaths is `0.300 − 0.220 = 0.080`, eight percentage points; this is an assumption rather than a measured contrast. Deaths remain highly uncertain because some fatal events may never enter surveillance. The two marginal distributions do not specify a joint dependence model and should not be independently sampled to infer a joint CFR.

## Manual quantile construction and complete value ledger

Define a continuous piecewise-linear reporting-rate quantile function through the five knots. Add support endpoints at p00/p100 of 0.020/0.900 for cases and 0.030/0.980 for deaths; these prior-derived support judgments keep the whole distributions in (0,1] and do not change any displayed quantile. For percentile p between knots a and b:

`Q_r(p) = Q_r(a) + [(p−a)/(b−a)] × [Q_r(b)−Q_r(a)].`

The hand-calculated increase for each five-percentile step is:

| Segment | Cases | Deaths |
|---|---|---|
| p05–p25 | `(0.100−0.060)/4 = 0.010` | `(0.170−0.090)/4 = 0.020` |
| p25–p50 | `(0.220−0.100)/5 = 0.024` | `(0.300−0.170)/5 = 0.026` |
| p50–p75 | `(0.340−0.220)/5 = 0.024` | `(0.460−0.300)/5 = 0.032` |
| p75–p95 | `(0.500−0.340)/4 = 0.040` | `(0.660−0.460)/4 = 0.050` |

For example, case p40 is `0.100 + 3×0.024 = 0.172`; death p65 is `0.300 + 3×0.032 = 0.396`. The reporting rates are exact to the displayed three decimals, without intermediate rounding.

Both requested transforms decrease as reporting increases. Therefore `Q_underreporting(p) = 1 − Q_r(100−p)` and `Q_factor(p) = 1/Q_r(100−p)`. The following table lists the direct transform of each reporting quantile. Read reporting columns downward and complement/factor columns upward to obtain the CSV rows.

| p | Case r | 1−r | 1/r, rounded | Death r | 1−r | 1/r, rounded |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 0.060 | 0.940 | 16.67 | 0.090 | 0.910 | 11.11 |
| 10 | 0.070 | 0.930 | 14.29 | 0.110 | 0.890 | 9.09 |
| 15 | 0.080 | 0.920 | 12.50 | 0.130 | 0.870 | 7.69 |
| 20 | 0.090 | 0.910 | 11.11 | 0.150 | 0.850 | 6.67 |
| 25 | 0.100 | 0.900 | 10.00 | 0.170 | 0.830 | 5.88 |
| 30 | 0.124 | 0.876 | 8.06 | 0.196 | 0.804 | 5.10 |
| 35 | 0.148 | 0.852 | 6.76 | 0.222 | 0.778 | 4.50 |
| 40 | 0.172 | 0.828 | 5.81 | 0.248 | 0.752 | 4.03 |
| 45 | 0.196 | 0.804 | 5.10 | 0.274 | 0.726 | 3.65 |
| 50 | 0.220 | 0.780 | 4.55 | 0.300 | 0.700 | 3.33 |
| 55 | 0.244 | 0.756 | 4.10 | 0.332 | 0.668 | 3.01 |
| 60 | 0.268 | 0.732 | 3.73 | 0.364 | 0.636 | 2.75 |
| 65 | 0.292 | 0.708 | 3.42 | 0.396 | 0.604 | 2.53 |
| 70 | 0.316 | 0.684 | 3.16 | 0.428 | 0.572 | 2.34 |
| 75 | 0.340 | 0.660 | 2.94 | 0.460 | 0.540 | 2.17 |
| 80 | 0.380 | 0.620 | 2.63 | 0.510 | 0.490 | 1.96 |
| 85 | 0.420 | 0.580 | 2.38 | 0.560 | 0.440 | 1.79 |
| 90 | 0.460 | 0.540 | 2.17 | 0.610 | 0.390 | 1.64 |
| 95 | 0.500 | 0.500 | 2.00 | 0.660 | 0.340 | 1.52 |

Every reciprocal is calculated from the exact adjacent rate and rounded only at the end. Examples of hand division: `1/0.124 = 1000/124 = 8.064516… → 8.06`; `1/0.148 = 1000/148 = 6.756756… → 6.76`; `1/0.222 = 1000/222 = 4.504504… → 4.50`; `1/0.364 = 1000/364 = 2.747252… → 2.75`.

CSV columns lo90 through hi90 correspond to p05, p10, p15, p20, p25, p30, p35, p40, p45, p50, p55, p60, p65, p70, p75, p80, p85, p90, p95. The ledger plus reversal therefore specifies every numeric cell. In particular:

- Cases: median `1−0.220 = 0.780`, factor `1/0.220 = 4.54545… → 4.55`; 90% underreporting bounds `[1−0.500,1−0.060] = [0.500,0.940]`; factor bounds `[1/0.500,1/0.060] → [2.00,16.67]`.
- Deaths: median `1−0.300 = 0.700`, factor `1/0.300 = 3.33333… → 3.33`; 90% underreporting bounds `[1−0.660,1−0.090] = [0.340,0.910]`; factor bounds `[1/0.660,1/0.090] → [1.52,11.11]`.

## Contextual corrected totals, conditional on later reports

Using exact reporting rates rather than rounded factors, the anchor-scaled illustrations are:

- Cases: `9,964/0.220 = 996,400/22 ≈ 45,290.91`; illustrative central 90% endpoints `9,964/0.500 = 19,928` and `9,964/0.060 ≈ 166,066.67`.
- Deaths: `4,841/0.300 ≈ 16,136.67`; illustrative central 90% endpoints `4,841/0.660 = 484,100/66 ≈ 7,334.85` and `4,841/0.090 ≈ 53,788.89`.

These are conditional illustrations, not fully estimated onset/death-date totals. If A is currently reported eligible events and L is additional eventual confirmations of events through the anchor, true total is `(A+L)/r`, not `A/r`. L belongs to the separate late-reporting task. Aggregate reports do not fully link to event dates, adding uncertainty about the target. No pending stock, future death or missed daily visit is counted as permanent underreporting here.

## Manual self-check

No existing 27 October underreporting output was found, so the new files use unsuffixed names: `forecasts/underreporting/2026-10-27.csv` and `reasoning/2026-10-27_underreporting.md`.

- Six data rows: two metrics times three quantities, DRC only. Header matches the requested five identifiers and nineteen quantile fields exactly. No horizon or days_from_anchor column.
- All reporting entries are in (0,1]: cases 0.060–0.500, deaths 0.090–0.660. All underreporting entries are in [0,1): cases 0.500–0.940, deaths 0.340–0.910. All factors are at least one: cases 2.00–16.67, deaths 1.52–11.11. The full support endpoints also satisfy the domains.
- Positive increments establish ordered reporting quantiles; reversing both decreasing transforms gives ordered complement and reciprocal rows. Every row satisfies `lo90 ≤ lo80 ≤ … ≤ lo10 ≤ median ≤ hi10 ≤ … ≤ hi90`.
- All nineteen positions of all six rows were manually matched to the ledger. Complements agree exactly to three decimals; factors agree with reciprocal transforms within final two-decimal rounding. Medians and every bound come from the same distribution for each metric.
- Date/identifier cells trace to the runtime contract and reference series. Every other CSV value traces to the stated elicitation, interpolation and transform ledger. Every retained current-outbreak observation traces to a listed file actually read; assumed CFR sensitivities and distribution parameters are explicitly judgments.
- Case/death differences are justified by severity selection, fatal-event recognition and demonstrated reporting of community deaths, with separate uncertainty about missed fatalities. The prior comparison makes no claim of validation against unobserved truth.

Main uncertainties are the missing true-event denominator, unknown final status of people outside surveillance, geographic heterogeneity, incomplete outcome linkage, changing process denominators and the division between delay and permanent loss. The result is a present-state nowcast of events never reported as confirmed, separate from late reporting and from any four-week count, regime or spillover forecast.
