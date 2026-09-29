# DRC underreporting nowcast, 2026-09-29

## Target and evidence cutoff

Forecast date is **2026-09-29**, from the pipeline runtime contract, and the shared information cutoff is **2026-09-29T08:48:40Z**. This is a DRC-only present-state estimate of permanent non-confirmation, not a forecast of future counts or a reporting-delay adjustment. Cases are true BDBV disease cases with symptom onset through the anchor; deaths are true BDBV deaths occurring through the anchor. The reporting rate is the fraction of each group that will EVER be reported as confirmed, including subsequent reports. A pending report is not a permanently missed event. No horizons are used.

All searches and reads were local. All arithmetic below and all output quantiles were calculated by hand; no scripts, calculators, or computational forecast code were used. Only population-level surveillance, access, and ascertainment findings were retained from the summaries. No biological or clinical implementation material was used or reproduced.

## Sources actually read and anchor

Directory discovery identified the following current files. Large summaries were read through selected relevant passages rather than in their entirety.

* `data/processed/DRC_numerical_data_daily.csv`: the complete national series, particularly the September rows. This is the reference for national case/death counts.
* `data/processed/DRC_numerical_data_daily_metadata.json`: latest-value and fallback metadata. It identifies the 26 September national report and agrees with the series endpoint. Its top-level `checked_at` is anomalously dated July; that field is not used to establish the current information cutoff.
* `data/context-summaries/context_summary.json`: community mortality (line 18501); upstream contact-list gaps and September follow-up (20767); North Kivu alert completeness (17888); access and resistance (6708, 7763, 14450, 21474, 22427, 22695, 22747, 22972, 23078, 23129); Ituri activity-reporting coverage (23190); count harmonization (3339).
* `data/npi-summaries/npi_summary.json`: national alert investigation (line 5), latest contact follow-up (747), and recent surveillance/response support, including the Lubero burial-team support entry dated 22 September. This file contains follow-up evidence newer than the corresponding context passage.
* `data/spread-summaries/spread_summary.json`: historical count harmonization and the latest Bulu and Dungu entries. First detection through community mortality and geographically dispersed continuing detections support concern about unseen chains, but are not a quantitative completeness denominator.
* `data/pharma-summaries/pharma_summary.json`: high-level access findings, particularly continuing medicine stockouts in Haut-Uele reported 24 September (line 5652) and supplies reported delivered elsewhere. These inform care-seeking uncertainty only; no treatment-effect or efficacy adjustment is made.
* Discovery/provenance: all four `screened_reports.json` files include screening through 28 September of the 26 September INSP report. `data/context-summaries/context_run_2026-09-26.json`, `data/spread-summaries/run_output_2026-09-28.json`, and `data/pharma-summaries/run_output_2026-09-28.json` were read for update/publication context. Publication dates, rather than filename dates alone, govern eligibility. The latter run records publication of the 25 and 26 September INSP reporting-day files on 26 and 27 September, respectively. Both precede the cutoff. The community-mortality weekly finding has a 20 September report-history date in the context summary. No post-cutoff evidence is used.
* Prior: `reasoning/2026-09-22_underreporting.md` and `prior_forecasts/underreporting/2026-09-22.csv`. These supply prior judgments, not independent observations of completeness. The present task includes DRC only, regardless of the prior's broader country scope.

The newest eligible series row is **2026-09-26**, with **8,067 cumulative confirmed cases** and **3,901 cumulative confirmed deaths**. Both metric anchors are reported on that date; no extrapolation to 29 September is made. The report was published before the cutoff. No competing summary count replaces these values. Historical summaries describe harmonization and internally inconsistent subnational counts; those are reasons for caution, not extra missed-event counts.

Observed confirmed CFR, by hand:

`3,901 / 8,067 = 0.48 + 28.84 / 8,067 = 0.483575 approximately = 48.36%.`

The same row has 2,070 reported recoveries. Thus `8,067 - 3,901 - 2,070 = 2,096`, or about `2,096 / 8,067 = 26.0%`, lack a reported death/recovery outcome in this snapshot. This is incomplete outcome accounting, not proof that all those people remain ill. It cautions against treating the observed CFR as a final resolved-cohort fatality risk.

## Signals and their interpretation

### CFR and severity selection

The high apparent CFR is compatible with preferential capture of severe and fatal illness, hence missed milder cases. However, poor access can also raise true fatality, deaths among recent cases may not yet have occurred, and case and death reports can arrive on different schedules. The permitted passages do not provide an applicable, independently measured expected all-case BDBV CFR. Therefore the CFR supplies a consistency check, not a stand-alone completeness estimate.

For an illustrative fully matured cohort with no differential reporting delay, `observed CFR = true CFR × r_death / r_case`. Holding `r_death = 0.300`, hypothetical true CFRs of 0.30, 0.40, and 0.50 would imply case reporting rates `0.090 / 0.483575 ≈ 0.186`, `0.120 / 0.483575 ≈ 0.248`, and `0.150 / 0.483575 ≈ 0.310`. These are assumptions for sensitivity, not literature benchmarks or current-outbreak findings. They show why an apparently high CFR does not uniquely determine underreporting.

At the chosen medians, the illustrative event-to-date death/case ratio is `0.483575 × 0.220 / 0.300 = 0.354622`, about 35.5%. This is not a final cohort CFR or the median of an estimated joint ratio distribution. If maturation alone hypothetically increased deaths in that case cohort by 10%, the ratio would become `0.354622 × 1.10 = 0.390084`, about 39.0%. Such future deaths are excluded from the anchor's death target; this example prevents treating unresolved outcomes as permanent omissions. Differential backfill would further change the comparison. Neither sensitivity calculation is a multiplier in the CSV.

### Contact capture and follow-up

The context summary's historical assessment for 10 August reports about eight listed contacts per confirmed case against an expected 40–60. By hand, `8 / 60 = 13.3%` and `8 / 40 = 20.0%`; the source separately quotes Africa CDC's actual tracing coverage estimate of 12–18%. These are approximate, differently constructed surveillance measures, not identical fractions and not estimates of case reporting. They support a substantial missed-chain tail. They are old evidence and are not assumed to measure September coverage directly.

The latest NPI summary reports **23,187 of 31,034 listed contacts seen on 26 September**, or 74.7%. Arithmetic: `31,034 - 23,187 = 7,847`; `7,847 / 31,034 ≈ 25.3%` were not seen in that daily snapshot. This is down `79.9 - 74.7 = 5.2` percentage points from the prior anchor's 19 September daily figure in the context summary. Earlier improvement to 84.5% on 21 September and a weekly average of 85.8% for 14–20 September did not persist. Daily follow-up gaps can recover and omit unlisted contacts from the denominator. They therefore lower the pessimistic case-completeness quartile and maintain wide uncertainty, without equating a 25.3% daily gap to permanent underreporting.

### Alerts and suspected cases

For 14–20 September, the NPI summary reports 13,285 of 15,668 alerts verified: `15,668 - 13,285 = 2,383`; `2,383 / 15,668 ≈ 15.2%` unverified in that window, or 84.8% verified. Among validated suspected cases, `3,667 / 3,687 = 1 - 20 / 3,687 ≈ 99.46%` were investigated. This is an important offset: once validated, surveillance often proceeds. Investigation is not synonymous with eventual confirmation, and neither denominator includes entirely unreported illness.

In North Kivu, the context summary reports community suspect-case/death alerts at 50.4%, 47.6%, and 42.0% of expected levels on 22, 23, and 24 September. The latest shortfall is `100 - 42 = 58` percentage points; the decline is `50.4 - 42.0 = 8.4` points. These expected-alert benchmarks are not denominators of true Ebola cases/deaths, and cannot be inverted into a 2.38-fold Ebola correction. They nevertheless reinforce concern about upstream missed events.

The series reports 773 suspected cases in isolation on 26 September. That is a stock of suspects, not proven BDBV illness or a count of permanent omissions. There is no eligible linked national denominator of true suspected cases that are NEVER confirmed. Therefore no fraction of the 773, no blank suspected-case field, and no pending investigation is added to underreporting. No separate numerical testing/backlog adjustment is identifiable.

### Community deaths and burial/access barriers

The context summary reports the community share of confirmed deaths falling from **75.0%** in the week ending 6 September to **68.0%** in the week ending 13 September and **61.3%** during 14–20 September. Arithmetic: `75.0 - 61.3 = 13.7` percentage points lower across the period; the most recent weekly decrease is `68.0 - 61.3 = 6.7` points. These deaths ARE reported. The share cannot be treated as the percentage of deaths missed. It simultaneously shows substantial mortality outside formal care and functioning community-death ascertainment.

Recent context entries report death-ascertainment failures associated with insecurity in Beni on 25 September, resistance in Katwa on 26 September, and access/cooperation gaps in Ituri. These are used only as high-level evidence that some deaths can remain unconfirmed. Resistance to safe burials and limitations in burial-team access increase the pessimistic death tail. There is no representative denominator of all true community deaths, no reliably measured national unsafe-burial proportion, and no way to tell which initially missed events will later be confirmed. Hence the rough magnitude is substantial but highly uncertain, not a sum of incident counts or local failure percentages.

Death reporting is centred above case reporting because fatal illness is more conspicuous than mild disease, and the large recorded community-death share demonstrates that some deaths are captured outside formal care. That advantage is limited by the documented barriers. The median difference is `0.300 - 0.220 = 0.080`, an eight-percentage-point judgment, not a measured surveillance contrast.

### Care-seeking, access, and harmonization

Recent summaries describe refusal of referral, suspected patients leaving after the Mambasa hospital fire on 22 September, transport limitations, insecurity affecting surveillance, and continuing access constraints. Suspect abscondments may prevent future capture; already-confirmed patients leaving care do not create additional unreported cases and are not counted again. Mild disease is plausibly less likely to prompt care, but no measured mild-case ascertainment rate is available.

In Ituri, community-engagement activity reporting covers `9 / 28 = 32.1%` of health zones on 24 September, after `10 / 28 = 35.7%` on 23 September. These are activity-report submissions, not case-report completeness. Likewise other response-pillar reporting gaps and late data entry can reflect delay. They widen uncertainty about the surveillance picture but receive no independent permanent-loss multiplier. High-level supply and response-support findings in the pharma and NPI summaries give mixed access signals and do not establish national ascertainment improvements.

Harmonization can revise counts in either direction and can represent eventual backfill. All national count arithmetic uses the processed series; no additional factor is applied for cleaning, missing daily reports, or reporting delay. The signs of access, contact, and alert signals overlap strongly, so multiplying their apparent gaps would double-count the same unseen events.

## Combining the evidence into one distribution per metric

This is a **judgmental probability distribution**, not an identified likelihood estimate or a validated confidence interval. The available surveillance indicators condition on visibility and cannot reveal the true denominator. The dominant magnitude information is the prior assessment of persistent upstream detection loss, reassessed against the current evidence; the present data chiefly update uncertainty. The exact probabilities below are elicitation choices, not measured percentage-point effects of individual interventions.

The previous DRC reporting-rate knots at percentiles 5, 25, 50, 75, 95 were cases `(0.070, 0.125, 0.220, 0.340, 0.480)` and deaths `(0.095, 0.170, 0.300, 0.460, 0.640)`. I retain both medians: recent improvements in within-system investigation and community mortality indicators do not establish a cumulative improvement, while deteriorating follow-up does not quantify a cumulative permanent loss. Case reporting at 22% corresponds to a substantial but uncertain 78% permanent omission; deaths at 30% correspond to 70% omission. Alternative centres remain plausible.

Current selected reporting-rate knots:

| Metric | p05 | p25 | p50 | p75 | p95 |
|---|---:|---:|---:|---:|---:|
| Cases | 0.070 | 0.110 | 0.220 | 0.340 | 0.500 |
| Deaths | 0.090 | 0.170 | 0.300 | 0.460 | 0.660 |

Judgments relative to the prior: the case p25 moves down by `0.125 - 0.110 = 0.015` in response to late-September contact/alert deterioration; p05 stays at 0.070 because no national denominator quantifies further catastrophic loss. Case p95 rises by `0.500 - 0.480 = 0.020` to retain an optimistic alternative given strong investigation among validated suspects. Death p05 decreases by `0.095 - 0.090 = 0.005` for continuing direct mortality-ascertainment barriers, while p95 rises by `0.660 - 0.640 = 0.020` because recorded community mortality and its declining share allow better capture than the pessimistic interpretation. Death quartiles and median are retained. These small changes broaden possibilities rather than assert a detected national shift.

The case/death distributions are separate marginal assessments, not independent draws intended for computing a joint CFR. Their dependence is not estimated. Uncertainty includes unseen chains, fatality selection, geographic heterogeneity, outcome maturity, source inconsistencies, and the unresolved boundary between temporary and permanent loss.

## Hand construction of all quantiles and transforms

Define the reporting-rate quantile function to be linear between the five knots above. To fully specify each distribution, extend linearly to p00/p100 values `(0.020, 0.900)` for cases and `(0.030, 0.980)` for deaths. Those unreported outer endpoints are broad elicited support choices; they do not affect any displayed interval. All support is positive and at most one.

For a percentile p between adjacent knots a and b, `Q(p) = Q(a) + (p-a)/(b-a) × [Q(b)-Q(a)]`.

Cases: from p05 to p25, each five-percentile step adds `(0.110 - 0.070)/4 = 0.010`; from p25 to p50 it adds `(0.220 - 0.110)/5 = 0.022`; from p50 to p75 it adds `(0.340 - 0.220)/5 = 0.024`; from p75 to p95 it adds `(0.500 - 0.340)/4 = 0.040`.

Deaths: the corresponding steps are `(0.170 - 0.090)/4 = 0.020`, `(0.300 - 0.170)/5 = 0.026`, `(0.460 - 0.300)/5 = 0.032`, and `(0.660 - 0.460)/4 = 0.050`.

For example, case p35 is `0.110 + 2 × 0.022 = 0.154`; death p65 is `0.300 + 3 × 0.032 = 0.396`. No intermediate rounding is needed for the reporting-rate grid.

For every percentile p, `Q_underreporting(p) = 1 - Q_reporting(100-p)` and `Q_factor(p) = 1 / Q_reporting(100-p)`. Medians map to medians. The following hand-calculation ledger gives every reporting quantile and its complement/reciprocal. The last two columns belong at percentile **100-p** in the output, so they are read bottom-to-top for the corresponding CSV rows. Rates are rounded to three decimals and reciprocals to two.

| p | Case Q(p) | 1 − Q(p) | 1 / Q(p), rounded |
|---:|---:|---:|---:|
| 5 | 0.070 | 0.930 | 14.29 |
| 10 | 0.080 | 0.920 | 12.50 |
| 15 | 0.090 | 0.910 | 11.11 |
| 20 | 0.100 | 0.900 | 10.00 |
| 25 | 0.110 | 0.890 | 9.09 |
| 30 | 0.132 | 0.868 | 7.58 |
| 35 | 0.154 | 0.846 | 6.49 |
| 40 | 0.176 | 0.824 | 5.68 |
| 45 | 0.198 | 0.802 | 5.05 |
| 50 | 0.220 | 0.780 | 4.55 |
| 55 | 0.244 | 0.756 | 4.10 |
| 60 | 0.268 | 0.732 | 3.73 |
| 65 | 0.292 | 0.708 | 3.42 |
| 70 | 0.316 | 0.684 | 3.16 |
| 75 | 0.340 | 0.660 | 2.94 |
| 80 | 0.380 | 0.620 | 2.63 |
| 85 | 0.420 | 0.580 | 2.38 |
| 90 | 0.460 | 0.540 | 2.17 |
| 95 | 0.500 | 0.500 | 2.00 |

| p | Death Q(p) | 1 − Q(p) | 1 / Q(p), rounded |
|---:|---:|---:|---:|
| 5 | 0.090 | 0.910 | 11.11 |
| 10 | 0.110 | 0.890 | 9.09 |
| 15 | 0.130 | 0.870 | 7.69 |
| 20 | 0.150 | 0.850 | 6.67 |
| 25 | 0.170 | 0.830 | 5.88 |
| 30 | 0.196 | 0.804 | 5.10 |
| 35 | 0.222 | 0.778 | 4.50 |
| 40 | 0.248 | 0.752 | 4.03 |
| 45 | 0.274 | 0.726 | 3.65 |
| 50 | 0.300 | 0.700 | 3.33 |
| 55 | 0.332 | 0.668 | 3.01 |
| 60 | 0.364 | 0.636 | 2.75 |
| 65 | 0.396 | 0.604 | 2.53 |
| 70 | 0.428 | 0.572 | 2.34 |
| 75 | 0.460 | 0.540 | 2.17 |
| 80 | 0.510 | 0.490 | 1.96 |
| 85 | 0.560 | 0.440 | 1.79 |
| 90 | 0.610 | 0.390 | 1.64 |
| 95 | 0.660 | 0.340 | 1.52 |

Examples of reciprocal arithmetic: `1/0.132 = 1000/132 = 7.575757... → 7.58`; `1/0.154 = 1000/154 = 6.493506... → 6.49`; `1/0.222 = 1000/222 = 4.504504... → 4.50`; `1/0.364 = 1000/364 = 2.747252... → 2.75`. Each remaining reciprocal uses the same division of 1 by the displayed exact rate.

CSV percentiles in order are `5,10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,85,90,95`, corresponding exactly to `lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90`.

## Prior comparison and illustrative totals

The prior anchored on 19 September at 7,672 cases and 3,699 deaths. The current series retains those values. New reports through 26 September add `8,067 - 7,672 = 395` cases and `3,901 - 3,699 = 202` deaths. CFR was `3,699 / 7,672 = 48.2143%`, versus 48.3575% now, a difference of about 0.1432 percentage points. These increments mix newer events and possible backfill; without event-date linkage they cannot score or validate the prior permanent-reporting rates. No gold-standard ascertainment follow-up is mounted. The retained medians are therefore a cautious prior-informed judgment, not evidence that the prior was correct. The uncertainty changes above explicitly incorporate the newly observed follow-up deterioration, lower community-death share, and persistent access failures.

For context only, multiply the reported anchors by the **unrounded** permanent-underreporting factors:

* Cases: `8,067 / 0.220 = 36,668.18`; 90% endpoints `8,067 / 0.500 = 16,134` and `8,067 / 0.070 = 115,242.86`.
* Deaths: `3,901 / 0.300 = 13,003.33`; 90% endpoints `3,901 / 0.660 = 5,910.61` and `3,901 / 0.090 = 43,344.44`.

These are **anchor-scaled illustrations assuming no additional late reports**, not full corrected onset/death-date totals. If A is the currently reported eligible anchor count and L is eventual additional confirmation of pre-anchor events, the intended true total is `(A + L) / r`, not `A / r`. L is deliberately not estimated here; it belongs to the late-reporting task. The present distribution concerns permanent ascertainment alone. The aggregate series cannot itself assign every report to the target event-date cohort, adding structural uncertainty.

## Manual self-check

Output: `forecasts/underreporting/2026-09-29.csv`. There was no same-date output to overwrite, so no version suffix was needed.

* Six data rows: two metrics times three quantities; DRC only; forecast date and anchor date fixed as above. No horizon columns or count outputs.
* The header matches the requested 24-column header: five identifiers plus nineteen percentile fields.
* All reporting values are in `(0,1]` (cases 0.070–0.500, deaths 0.090–0.660); all underreporting values are in `[0,1)` (cases 0.500–0.930, deaths 0.340–0.910); every factor is at least one (cases 2.00–14.29, deaths 1.52–11.11).
* Each complete CSV row is nondecreasing from lo90 through median to hi90. The interpolation steps are positive, and reversing a decreasing transform preserves that ordering.
* Every complement and reciprocal was manually matched against the ledger in reverse percentile order, including all eighteen interval bounds and each median. Complements are exact to displayed precision; factors agree within rounding to two decimals.
* Median case underreporting is `1 - 0.220 = 0.780`; factor `1/0.220 = 4.54545... → 4.55`; factor 90% interval `1/0.500 = 2.00` to `1/0.070 = 14.2857... → 14.29`.
* Median death underreporting is `1 - 0.300 = 0.700`; factor `1/0.300 = 3.33333... → 3.33`; factor 90% interval `1/0.660 = 1.51515... → 1.52` to `1/0.090 = 11.1111... → 11.11`.
* Case/death differences follow the severity-selection, community-mortality, and access arguments above. Every CSV value is specified by the elicited knots, hand interpolation, and transform ledger. Every current-outbreak numerical observation is tied to a repository source actually read; all hypothetical sensitivities and judgmental probabilities are explicitly labelled.
