# DRC permanent-underreporting nowcast — 6 October 2026

## Target, timing, and source discipline

The pipeline runtime contract sets forecast_date to **2026-10-06** and the information cutoff to **2026-10-06T14:39:38Z**. This is a DRC-only present-state nowcast, with no forecast horizons. Cases mean true BDBV disease with symptom onset through the anchor; deaths mean true BDBV deaths occurring through the anchor. Reporting rate r is the fraction of those events EVER reported as confirmed, including confirmation after the anchor. Underreporting is permanent non-confirmation, not delayed confirmation. Future deaths among people already ill are outside the death target until they occur.

All evidence was read locally, without internet. All calculations and quantile construction below were performed by hand; tools were used only to discover/read files and write the results. Only high-level population-surveillance and access findings were retained. Mixed-content passages contribute no biological or clinical implementation details.

Directory listings identified these newest consolidated summaries, all modified on 5 October, rather than the older dated run-output files. Publication dates within their report histories, not filesystem modification times, determine eligibility. Relevant latest reports were published by 3 October, before the cutoff. Selected passages were read rather than treating entire large files as reviewed:

| Source actually read | Evidence used |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` | Reference national counts; complete series through 2 October, particularly the 26 September and 2 October rows. |
| `data/processed/DRC_numerical_data_daily_metadata.json` | Latest confirmed case/death dates and values agree with the CSV. The stale July `checked_at` field is not evidence of the information cutoff; the metadata's older latest-value entries for some suspected-case fields are not used. |
| `data/context-summaries/context_summary.json` | Community mortality, line 18656 and its WHO report history through 20 September; historical incomplete contact listing, line 20995; North Kivu alerts, line 18003; count harmonization, line 3339; Mandima access, line 23539; newer Nizi, Pawa, and Ituri data-quality entries near lines 23980–24105. |
| `data/npi-summaries/npi_summary.json` | National contact follow-up through 2 October, line 747; national alert verification and suspect investigation for 14–20 September, line 5. The latter entry supplies no equally current national linked ascertainment denominator. |
| `data/spread-summaries/spread_summary.json` | Latest Alimbongo entry near line 18768: newly affected DRC health zone in the report for 2 October, published 3 October; onset/introduction timing is unspecified. No spillover estimate or non-DRC counts are used. |
| `data/pharma-summaries/pharma_summary.json` | High-level continuity-of-care constraint from Haut-Uele stockouts, line 5716, reported for 23 September and published 24 September; latest entries have publication dates through 3 October but supply no direct national completeness measurement. No pharmaceutical efficacy or treatment adjustment is made. |
| `data/context-summaries/screened_reports.json` | Screening provenance through 5 October, including the INSP No. 141 file and Africa CDC reports for 1 and 2 October. Screening date is not substituted for publication date. |
| `reasoning/2026-09-29_underreporting.md` and `prior_forecasts/underreporting/2026-09-29.csv` | Mounted prior for this task: anchor 26 September; prior subjective distributions and their limitations. This is a prior, not an independent observation of completeness. |

The context and spread report histories identify INSP No. 141 as published **3 October**, containing data for **2 October**, despite its filename `2026-10-01_n141_INSP_report.pdf`. The national series determines the anchor date. All retained source findings precede the issue time; no post-cutoff evidence or extrapolation to the issue date is used.

## Anchor and arithmetic from the reference series

The last nonmissing confirmed case/death row on or before the cutoff is **2026-10-02**:

- Confirmed cases: **8,442**.
- Confirmed deaths: **4,080**.
- Reported recoveries: **2,213**; suspected cases in isolation: **846**.

Observed confirmed CFR by hand:

`8,442 × 0.48 = 4,052.16; 4,080 - 4,052.16 = 27.84;`

`4,080 / 8,442 = 0.48 + 27.84 / 8,442 ≈ 0.483298 = 48.33%.`

Incomplete recorded outcomes:

`8,442 - 4,080 - 2,213 = 2,149; 2,149 / 8,442 ≈ 25.5%.`

This is incomplete death/recovery accounting, not proof that all 2,149 people remain ill. It makes a resolved-cohort interpretation of the crude CFR inappropriate.

The prior's 26 September anchor remains unchanged in the current series at 8,067 cases and 3,901 deaths. Subsequent reports add `8,442 - 8,067 = 375` cases and `4,080 - 3,901 = 179` deaths. Prior CFR was `3,901 / 8,067 ≈ 48.3575%`, versus `48.3298%` now: a decrease of about `0.0277` percentage points. That stability supplies little new information on permanent ascertainment. These are increments in reported counts, mixing event dates and possible backfill; they cannot validate the prior reporting fractions.

No competing summary count replaces the national series. Source-quality caveats include conflicting provincial contact figures for 27 September in the NPI summary and historical count harmonization in the context summary. The latest context entry says some confirmed deaths in Ituri have not yet been allocated to a health zone; those are already confirmed deaths, not additional missing national deaths. The metadata's stale timestamps and suspected-field summaries are also not used to override the CSV. I found no competing current national total in the selected evidence that warrants replacing the reference anchors.

## Signals, their direction, and limits on magnitude

### CFR and missed milder cases

An apparent CFR of 48.33% is consistent with preferential detection of severe/fatal illness and missed milder cases. However, true fatality can also be high when access is poor. No independent applicable all-case BDBV CFR estimate is supplied by the selected repository evidence. I therefore use hypothetical expected-CFR sensitivity, explicitly as judgment rather than as a sourced outbreak observation.

For a matured cohort without differential reporting delay, `observed CFR = true CFR × r_death / r_case`. Holding `r_death = 0.300`, hypothetical true CFRs of 0.30, 0.40, and 0.50 imply:

- `r_case = 0.30 × 0.30 / 0.483298 = 0.090 / 0.483298 ≈ 0.186`.
- `r_case = 0.40 × 0.30 / 0.483298 = 0.120 / 0.483298 ≈ 0.248`.
- `r_case = 0.50 × 0.30 / 0.483298 = 0.150 / 0.483298 ≈ 0.310`.

Thus a case reporting centre around one-fifth to one-quarter is compatible with the prior death-reporting centre and these assumed fatality scenarios, but CFR does not identify either absolute reporting rate. The sensitivity is conditional on the assumed death reporting rate; it is not independent confirmation of that prior.

At the selected medians, the anchor-scaled death/case ratio would be `0.483298 × 0.220 / 0.300 ≈ 0.354418`, or 35.44%. A hypothetical 10% increase in deaths solely from subsequent outcome maturation would give `0.354418 × 1.10 ≈ 0.389860`, or 38.99%. This illustrates why future outcomes must not be interpreted as permanently missed deaths at the anchor. Neither the hypothetical maturation increment nor unresolved outcomes are added to the CSV. Differential late reporting further weakens any direct CFR inversion. These ratios are illustrations, not final cohort CFRs or medians of an estimated joint distribution.

### Contact listing and follow-up

The context summary's assessment as of 10 August reported about eight contacts listed per confirmed case versus an expected 40–60: `8 / 60 = 13.3%` and `8 / 40 = 20.0%`. Africa CDC separately estimated actual tracing coverage at 12–18%. These are historical surveillance-coverage measures, not fractions of true Ebola cases ever confirmed. They support the prior's concern about large upstream omissions but are too old and too differently defined to be inverted into a current case multiplier.

The newest NPI entry reports 23,876 of 32,654 listed contacts seen on 2 October:

`32,654 - 23,876 = 8,778; 8,778 / 32,654 ≈ 26.9% not seen; coverage ≈ 73.1%.`

At the prior anchor, 23,187 of 31,034 were seen, or 74.7%; thus the latest headline rate is `74.7 - 73.1 = 1.6` percentage points lower. It was 81.3% on 1 October, so the daily decline is `81.3 - 73.1 = 8.2` points. North Kivu's latest follow-up rate was 60.2%. These observations are adverse for case detection, especially combined with incomplete listing, but daily misses and missing activity reports may subsequently recover. A 26.9% daily gap is not a 26.9% permanent omission rate.

Magnitude judgment: keep substantial uncertainty about unobserved case chains and modestly lower the pessimistic case-reporting quantiles by one percentage point. Do not apply a measured one-for-one change to the cumulative median. The cumulative population includes earlier events, and this brief deterioration does not establish a national cumulative shift.

### Alerts, suspected cases, and never-tested illness

The NPI summary's weekly surveillance data for 14–20 September give 13,285 of 15,668 alerts verified. By hand, `15,668 - 13,285 = 2,383`, and `2,383 / 15,668 ≈ 15.2%` were unverified in that window. Conversely, `3,667 / 3,687 = 1 - 20 / 3,687 ≈ 99.46%` of validated suspected cases were investigated. High investigation conditional on validation is an offset to pessimism, but neither investigation nor an alert necessarily means a true BDBV event or eventual confirmed reporting.

The context summary reports North Kivu community alerts at 39.4% of expected on 1 October and 71.7% on 2 October: a rise of `71.7 - 39.4 = 32.3` percentage points, still `100 - 71.7 = 28.3` points below the expected level. These are expected-alert benchmarks, not denominators of true cases. The rebound argues against treating all weak daily performance as permanent loss and supports retaining the optimistic case tail.

The 846 suspects in isolation in the reference series are a pending stock, not 846 proven missed BDBV cases. The permitted evidence lacks a representative linked denominator of true illnesses that are never tested or never ultimately confirmed, and lacks their final dispositions. No suspect stock, blank field, or temporarily unverified alert is added to permanent underreporting. Rough magnitude: upstream alert gaps support substantial possible omission; conditional investigation performance moderates it, but no independent numerical multiplier can be identified.

### Community deaths, burial acceptance, and fatal-event capture

The latest national community-death share in the selected context entry is still the week of 14–20 September: 61.3% of confirmed deaths, down from 68.0% for the week ending 13 September and 75.0% for the week ending 6 September. Hand differences: `68.0 - 61.3 = 6.7` points most recently; `75.0 - 61.3 = 13.7` points across those weeks. This is older than the anchor and is not silently updated to October.

These deaths are already reported. A large recorded community-death share is simultaneously evidence of poor access/late detection and evidence that the reporting system captures some deaths outside formal care. It is not the percentage of true deaths missed. The context summary describes burial-access constraints from insecurity in Mandima during 14–20 September and subsequent response suspension in Nizi on 28 September; these support a persistent risk that fatal events remain unconfirmed. The 1 October Beni resistance incident concerned an already-confirmed patient, so it adds no unreported death.

No representative unsafe-burial fraction, total true community-death denominator, or eventual-confirmation follow-up is available. Death underreporting therefore remains broad and prior-dominated. There is no new national mortality ascertainment measure sufficient to change its quantiles. Fatal illness is generally more conspicuous than mild illness, and actual confirmed community deaths demonstrate a route to capture beyond formal care. On balance, death reporting is centred above case reporting by `0.300 - 0.220 = 0.080`, eight percentage points. That advantage is a judgment, limited by insecurity, distrust, and access barriers; it is not a measured comparative rate.

### Care seeking, access, abscondments, and harmonization

The newer context evidence records response suspension in Nizi because of insecurity on 28 September. The Pawa assessment reported on 30 September describes attendance falling by more than 40% and only 43% of services functioning. These are facility/service indicators, not national Ebola-completeness denominators. Alongside the high-level Haut-Uele stockout finding and WHO's account of refusal of referral and no prior health-care contact, they support continued under-ascertainment. They receive no additional independent multiplier because their effects overlap with alert and contact gaps.

Abscondment of an already-confirmed patient does not create an unreported case. It can complicate outcome follow-up, but the permitted evidence does not quantify permanent loss of outcomes. Milder illness plausibly lowers care seeking; no measured mild-case detection fraction is available. Alimbongo's new recognition shows that the geographic surveillance picture continues to change, but without onset linkage it does not measure how many earlier events were missed.

Harmonization, geographic assignment, and missing daily activity reports can reflect delayed data entry rather than permanent non-confirmation. Their independent permanent-loss adjustment is zero; uncertainty about their ultimate disposition remains in the broad distributions. No national count is augmented from subnational incident reports.

## Combining the evidence and updating the mounted prior

This is an elicited probability distribution, not a statistically identified estimate or a frequentist confidence interval. Surveillance conditional on being seen cannot reveal the population that is never seen. The mounted prior provides the starting magnitude; the present observations update its plausibility and uncertainty. The very low central reporting rates remain contestable. In particular, the historical contact-listing denominator does not itself prove case reporting of 22%, and the observed community-death share does not prove death reporting of 30%.

Combination rule: start from the prior reporting-rate knots; reassess the centre using CFR consistency, mortality visibility, and the balance of alert/access evidence; adjust tails for new adverse or compensating evidence without multiplying overlapping surveillance deficits. There are no hidden numeric signal weights or extra multipliers.

| Metric | Prior p05, p25, p50, p75, p95 | Current p05, p25, p50, p75, p95 |
|---|---|---|
| Cases | 0.070, 0.110, 0.220, 0.340, 0.500 | **0.060, 0.100, 0.220, 0.340, 0.500** |
| Deaths | 0.090, 0.170, 0.300, 0.460, 0.660 | **0.090, 0.170, 0.300, 0.460, 0.660** |

Each choice is judgmental:

- Case p05 and p25 fall by `0.070 - 0.060 = 0.010` and `0.110 - 0.100 = 0.010`. These small one-point changes represent greater downside uncertainty from the latest follow-up decline and new insecurity/service-use evidence. Their exact size is an elicitation choice, not a regression estimate from the 1.6-point contact decline.
- Case median 0.220 stays unchanged: the crude CFR is nearly unchanged, alert performance rebounded, and the data do not establish a cumulative national shift. The median implies `1 - 0.220 = 0.780` permanently missed.
- Case p75 0.340 and p95 0.500 remain plausible better-ascertainment scenarios, supported by strong investigation once suspects enter surveillance and demonstrated alert recovery. At p95, half of all cases would ultimately be confirmed. This upper bound is an uncertain prior judgment, not a measured ceiling.
- Death knots stay unchanged. Recent access failures reinforce concerns already included in the prior; reported community mortality shows functioning fatal-event capture; no newer representative mortality completeness denominator justifies a directional update. Its median implies `1 - 0.300 = 0.700` permanently missed, with a 90% reporting interval of 0.090–0.660.

Observed new reports cannot score permanent non-confirmation: no independent census, representative ascertainment study, or final event-linked follow-up is mounted. The prior medians are therefore retained as uncertain judgments, not because they have been empirically validated. Relative to that prior, the case factor's 90% upper endpoint increases from `1 / 0.070 = 14.29` to `1 / 0.060 = 16.67`; the death distribution is unchanged. This explicitly separates the new evidence from the inherited magnitude assumptions.

These are separate marginal distributions. Their dependence is not estimated; they should not be independently combined to simulate a joint CFR. Both include geographic heterogeneity and structural uncertainty over severity selection, invisible chains, outcome maturation, and the distinction between temporary and permanent loss.

## Hand construction of every CSV quantile

Define a continuous, piecewise-linear reporting-rate quantile function through the five current knots above. Complete its support using p00/p100 endpoints `(0.020, 0.900)` for cases and `(0.030, 0.980)` for deaths. These broad outer support choices are retained from the prior; they keep all reporting rates positive and at most one and do not affect the displayed p05–p95 values.

For p between adjacent knot percentiles a and b:

`Q_r(p) = Q_r(a) + [(p-a)/(b-a)] × [Q_r(b)-Q_r(a)].`

Case five-percentile increments, calculated by hand:

- p05–p25: `(0.100 - 0.060) / 4 = 0.010`.
- p25–p50: `(0.220 - 0.100) / 5 = 0.024`.
- p50–p75: `(0.340 - 0.220) / 5 = 0.024`.
- p75–p95: `(0.500 - 0.340) / 4 = 0.040`.

Death five-percentile increments:

- p05–p25: `(0.170 - 0.090) / 4 = 0.020`.
- p25–p50: `(0.300 - 0.170) / 5 = 0.026`.
- p50–p75: `(0.460 - 0.300) / 5 = 0.032`.
- p75–p95: `(0.660 - 0.460) / 4 = 0.050`.

For example, case p35 is `0.100 + 2 × 0.024 = 0.148`; death p65 is `0.300 + 3 × 0.032 = 0.396`. Interpolation produces exact three-decimal values here, so no intermediate rate rounding is needed.

Both transformations decrease with reporting rate. Therefore at every percentile p:

`Q_underreporting(p) = 1 - Q_r(100-p)`;

`Q_factor(p) = 1 / Q_r(100-p)`.

The following hand ledger gives every rate and its two transformations. Reporting columns are read top-to-bottom for the CSV; complement and reciprocal columns are read bottom-to-top, since they belong at percentile 100-p. Rates have three decimals; factors are rounded to two decimals.

| p | Case Q_r | 1 − case Q_r | 1 / case Q_r | Death Q_r | 1 − death Q_r | 1 / death Q_r |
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

Reciprocal calculations use division directly: `1/0.124 = 1000/124 = 8.064516... → 8.06`; `1/0.148 = 1000/148 = 6.756756... → 6.76`; `1/0.172 = 1000/172 = 5.813953... → 5.81`; `1/0.222 = 1000/222 = 4.504504... → 4.50`; `1/0.364 = 1000/364 = 2.747252... → 2.75`. Every remaining ledger entry is the same explicit division of one by its exact displayed rate; complements are subtraction from one.

The CSV's quantile-field order is:

`lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90`

corresponding to percentiles:

`5,10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,85,90,95`.

For example, case factor lo90 is `1/0.500 = 2.00` and hi90 is `1/0.060 ≈ 16.67`; case underreporting lo90 is `1 - 0.500 = 0.500` and hi90 is `1 - 0.060 = 0.940`. Death factor lo90 is `1/0.660 ≈ 1.52` and hi90 is `1/0.090 ≈ 11.11`. Medians map without reversal ambiguity.

## Implied corrected totals for context only

Using unrounded factors to scale the reported anchors, under the simplifying assumption of no additional late confirmations of eligible events:

- Cases: `8,442 / 0.220 = 844,200 / 22 ≈ 38,372.73`; 90% endpoints `8,442 / 0.500 = 16,884` and `8,442 / 0.060 = 140,700`.
- Deaths: `4,080 / 0.300 = 13,600`; 90% endpoints `4,080 / 0.660 ≈ 6,181.82` and `4,080 / 0.090 ≈ 45,333.33`.

These are anchor-scaled illustrations, not full estimates of event-date totals. If A is the currently reported eligible anchor count and L is future confirmation of events that occurred by the anchor, the target total is `(A + L) / r`, not `A / r`. L belongs to the separate late-reporting task and is deliberately not estimated here. Aggregate report-date counts also cannot allocate each event to an onset/death-date cohort, which adds structural uncertainty. No illustrative counts appear in the CSV.

## Manual self-check and output

Output files are `forecasts/underreporting/2026-10-06.csv` and `reasoning/2026-10-06_underreporting.md`. Discovery found no existing same-date output, so no version suffix was needed.

- Exactly six data rows: two metrics × three quantities, all DRC, forecast date 2026-10-06 and anchor date 2026-10-02. No horizon or days-from-anchor fields.
- Header matches the requested 24 fields exactly: five identifiers followed by nineteen quantiles.
- Reporting-rate values satisfy `(0,1]`: cases 0.060–0.500, deaths 0.090–0.660. Underreporting rates satisfy `[0,1)`: cases 0.500–0.940, deaths 0.340–0.910. Factors are all at least one: cases 2.00–16.67, deaths 1.52–11.11. The full interpolated supports also satisfy these domain restrictions.
- Each row is ordered `lo90 ≤ lo80 ≤ … ≤ lo10 ≤ median ≤ hi10 ≤ … ≤ hi90`. All interpolation increments are positive; reversing the decreasing transformations gives the same ascending order.
- All nineteen values per quantity were manually matched to the ledger, reversing percentiles for complements and reciprocals. Complements agree exactly at three decimals; reciprocals agree within rounding to two decimals. No independent factor or underreporting distribution was fitted.
- Median case reporting 0.220 transforms to underreporting 0.780 and factor 4.55; factor 90% interval 2.00–16.67. Median death reporting 0.300 transforms to underreporting 0.700 and factor 3.33; factor 90% interval 1.52–11.11.
- Case/death differences are justified by severity selection and demonstrated community-death capture, offset by fatal-event access barriers. All CSV probabilities are explicitly elicited, every numerical transformation is specified above, and current-outbreak observations trace to files actually read. National count calculations use only the processed reference series; hypothetical CFR and maturation sensitivities are labelled assumptions.

Main limitations are the absence of a true-event denominator or linked eventual-confirmation study, substantial reliance on prior judgments for absolute magnitude, old national community-mortality evidence, fluctuating and incomplete activity reporting, and inability to separate every temporary loss from permanent non-confirmation using aggregate data alone. This is a nowcast of permanent ascertainment, not a four-week count, regime, or spillover forecast.
