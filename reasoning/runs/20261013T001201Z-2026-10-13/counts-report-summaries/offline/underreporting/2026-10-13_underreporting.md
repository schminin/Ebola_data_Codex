# DRC permanent-underreporting nowcast, 13 October 2026

## Target and information cutoff

The runtime contract specifies forecast_date **2026-10-13** and issue time **2026-10-13T00:38:29Z**. The anchor is **2026-10-10**, the latest date with either confirmed cases or confirmed deaths in the reference series; both metrics are present on that date. This estimates the eventual confirmed-reporting fraction of all true BDBV cases with symptom onset through the anchor, and all true BDBV deaths occurring through the anchor, in DRC only. Pending reports that eventually become confirmed belong in the reporting numerator. Deaths occurring after the anchor are outside the death target even if illness began before it.

This is a present-state ascertainment nowcast, with no future horizons. Late reporting is a separate task. All calculations, including interpolation, reciprocals and checks, were done by hand. Tools only listed, searched, read and wrote files; no computational scripts or internet were used. Only population-surveillance and high-level access findings were retained; mixed-source biological and clinical implementation content was excluded.

## Sources actually read and eligibility

Listings identified the consolidated context, spread, NPI and pharma summaries as the newest files in their respective directories, modified on 12 October, ahead of the dated September run outputs. Relevant passages and report histories were read selectively, not every passage in the large summaries.

| In-repository source | Evidence used |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` | Reference case/death totals, recoveries and pending suspect stock; series through 10 October, including comparison row for 2 October. |
| `data/processed/DRC_numerical_data_daily_metadata.json` | Combined-series fallback identifies the 10 October totals and INSP report No. 149. GitHub component latest values stop on 9 October; they do not override the combined CSV. The July `checked_at` timestamp is stale and is not the cutoff. |
| `data/context-summaries/context_summary.json` | Contact coverage, line 4469; community mortality and its report history, near line 18918; contact listing and alert investigation, line 21352; count reconciliation, line 3344; referral gaps, line 23489; Nizi insecurity, line 24730; Zunguluka interruption, line 24906; recent Viadana service-use and missing service-continuity entries near the end of the file. |
| `data/npi-summaries/npi_summary.json` | Detailed contact follow-up, line 747; burial-alert coverage, line 1565; older alert investigation, line 5. |
| `data/spread-summaries/spread_summary.json` | Dakwa entry, lines 19670–19688: newly recognized affected DRC health zone on 8 October, published 9 October; no first-onset or introduction date. Also read the report-history entries identifying No. 149 as published 11 October with data for 10 October. No foreign-country counts enter this estimate. |
| `data/pharma-summaries/pharma_summary.json` | High-level service-continuity entry, line 3; Haut-Uele medicine shortages affecting continuity of care, line 5821, for 23 September, published 24 September. These are access context only, with no efficacy or treatment adjustment. |
| `data/context-summaries/screened_reports.json` | WHO summary source for 4 October was screened on 10 October; latest INSP source for 10 October was screened on 12 October. |
| `reasoning/2026-10-06_underreporting.md` and `prior_forecasts/underreporting/2026-10-06.csv` | Mounted prior for exactly this task: prior anchor 2 October, reporting-rate distributions, and identification limitations. These are judgments to reassess, not observed reporting completeness. |

INSP reports retained here have publication dates through 11 October, before the issue time. The WHO report labelled 4 October has `date_report: null`; I do not invent its publication date or equate its filename with publication. Its recorded screening on 10 October establishes that it was available before this run's cutoff. Its findings are used with that provenance limitation. File modification dates establish which consolidated summaries are newest, not the underlying publication dates.

## Anchor, arithmetic and comparison with the prior

The reference row for **10 October** contains **8,978 confirmed cases**, **4,336 confirmed deaths**, **2,356 reported recoveries**, and **945 suspected cases in isolation**. There is no later case/death row. Blank confirmed fields on 7–8 October are missing reports, not zero events. The combined-series 10 October fallback supplies the latest anchor even though the metadata's component latest values stop on 9 October.

Manual confirmed CFR calculation:

`8,978 × 0.48 = 4,309.44; 4,336 − 4,309.44 = 26.56;`

`4,336 / 8,978 = 0.48 + 26.56 / 8,978 ≈ 0.482958 = 48.296%.`

Incomplete outcome accounting is `8,978 − 4,336 − 2,356 = 2,286`, or `2,286 / 8,978 ≈ 25.46%`. This does not establish that every person without a recorded outcome remains ill. It does show why the crude CFR cannot be treated as a completed-cohort fatality probability.

The prior anchor of 2 October remains at **8,442 cases and 4,080 deaths** in the current series. Reported increments are `8,978 − 8,442 = 536` cases and `4,336 − 4,080 = 256` deaths. The prior CFR is `4,080 / 8,442 = 0.48 + 27.84 / 8,442 ≈ 48.330%`; its change is approximately `48.296 − 48.330 = −0.034` percentage points. Stable crude CFR supplies little evidence of a change in permanent reporting completeness.

These increments combine later events and potentially delayed reports. They do not score the prior's estimate of never-confirmed events: no independent true-event census or linked final-confirmation study is mounted. The prior was not a count forecast, so the increments are not forecast errors. I retained its numerical distributions after reassessing the new evidence below; the anchor, source evidence, mortality trend, coverage caveats and illustrative corrected totals changed.

The reference CSV controls all national case/death count arithmetic. Surveillance-process denominators such as contacts and burial alerts necessarily come from the summaries and are not substituted for cases or deaths. The selected evidence supplies no competing current national case/death total requiring replacement of the anchor. It does document historical reconciliation and internally conflicting surveillance denominators, as well as the known difference between the 9 October component metadata and 10 October combined series. I do not add geographically unallocated, already-confirmed deaths to the national total or interpret reconciliation as permanent non-confirmation.

## Signals and their quantitative interpretation

### CFR, severity selection and outcome delay

The 48.30% crude confirmed CFR is compatible with preferential capture of severe/fatal disease and missed milder illness. It is also compatible with high true mortality where access is poor. No independent, applicable all-case fatality estimate in the selected repository material identifies a unique reporting rate. As explicitly hypothetical expected-CFR sensitivities, use 30%, 40% and 50%; these are judgments, not measured current-outbreak values or claimed historical estimates.

For a matured cohort with comparable reporting timing, `observed CFR ≈ true CFR × r_death / r_case`. Conditional on the prior death reporting median 0.300:

- True CFR 0.30 implies `r_case ≈ 0.30 × 0.300 / 0.482958 = 0.090 / 0.482958 ≈ 0.186`.
- True CFR 0.40 implies `r_case ≈ 0.120 / 0.482958 ≈ 0.248`.
- True CFR 0.50 implies `r_case ≈ 0.150 / 0.482958 ≈ 0.311`.

These scenarios make the prior case centre of 0.220 plausible conditional on its death centre; they do not independently establish either absolute reporting rate. The current anchor-scaled death/case ratio at those medians is `0.482958 × 0.220 / 0.300 ≈ 0.354169`, or 35.42%. A hypothetical 10% increase solely from later outcome maturation would give `0.354169 × 1.10 ≈ 0.389586`, or 38.96%. This sensitivity illustrates the effect of outcomes not yet occurring, not a projected or added death count. Differential late confirmation can move the crude ratio in either direction and is not fitted here. Neither the incomplete-outcome stock nor hypothetical future deaths enter underreporting.

Magnitude judgment: retain substantial case under-ascertainment and a case centre below death reporting, but assign no new CFR-based shift because the crude CFR barely changed and maturation is unresolved.

### Contact listing and follow-up

The context summary's historical assessment for 10 August reports about eight contacts listed per confirmed case against an expected 40–60: `8/60 = 13.3%` and `8/40 = 20.0%`. Africa CDC's actual-tracing-coverage assessment was 12–18%. These are dated coverage indicators, not percentages of all true cases ever confirmed. They support invisible-chain uncertainty but cannot be inverted into a present case multiplier.

New WHO weekly coverage for 28 September–4 October is 78.5%, compared with 79.0% the preceding week: `79.0 − 78.5 = 0.5` percentage points lower, with a daily gap of `100 − 78.5 = 21.5%` among listed contacts. INSP's 9 October snapshot is 26,170 of 31,476 seen: `31,476 − 26,170 = 5,306`; `5,306 / 31,476 ≈ 16.9%` not seen that day. Sud Ubangi did not submit data.

On 10 October the reported rate is 15,672 of 19,346, or about 81.0%: `19,346 − 15,672 = 3,674`; `3,674 / 19,346 ≈ 19.0%` not seen. This covers reporting provinces only; Ituri and Sud Ubangi supplied no updated data. It must not be treated as complete national coverage or as evidence of falling national contact workload. Compared with the prior snapshot's 73.1%, the headline rises by `81.0 − 73.1 = 7.9` points, but changing geographic coverage prevents a clean national comparison.

Magnitude judgment: some recovery offsets the prior snapshot's pessimism; low listing, persistent daily gaps and missing Ituri prevent an upward shift in cumulative completeness. Daily missed contact visits may be recovered later, so neither the 19.0% nor 21.5% gap is assigned directly to permanent non-confirmation. The exact new reporting-rate adjustment is zero, with the existing wide tails retained.

### Alerts, suspected cases and never-tested illness

For 28 September–4 October, the context summary reports alert volume up 14.7%, verification down from 96.4% to 92.5%, and investigation of validated suspects up from 97.1% to 99.2%. The manual gaps are `100 − 92.5 = 7.5%` unverified and `100 − 99.2 = 0.8%` not investigated conditional on validation; changes are `96.4 − 92.5 = 3.9` points worse for verification and `99.2 − 97.1 = 2.1` points better for investigation. On 9 October, 97.1% of reported alerts were verified, leaving `100 − 97.1 = 2.9%`, and all validated suspected cases were investigated.

The same weekly report gives 52.4% of investigated suspects transferred, versus 51.2% previously: `52.4 − 51.2 = 1.2` points improvement, leaving `100 − 52.4 = 47.6%` without that transfer in the reported cascade. This is an access/delay indicator, not a fraction never confirmed. Investigation is also not synonymous with eventual confirmed reporting.

The reference-series 945 suspects in isolation are a pending stock, not 945 true missed BDBV cases. There is no representative denominator or final disposition for true illness never tested, and no measured mild-case detection fraction. Strong investigation among cases entering surveillance supports the optimistic reporting tail; upstream omissions and care-seeking barriers support the pessimistic tail. Net new numeric adjustment is zero, and no pending suspect or alert stock is counted as permanent loss.

### Community deaths and burial gaps

New WHO evidence shows 67.0% of confirmed deaths occurring in the community during 28 September–4 October, compared with 64.1% the preceding week and 61.3% in 14–20 September. Changes by hand are `67.0 − 64.1 = 2.9` and `67.0 − 61.3 = 5.7` percentage points. This reverses the downward community-mortality pattern available to the prior. The source's community classification includes deaths outside designated treatment facilities; it need not mean a death at home.

These deaths are already confirmed. The share signals poor early access and possible unseen fatal events, while simultaneously demonstrating that surveillance captures many deaths outside designated care. It is not the share of true deaths missed.

For 10 October, the NPI summary reports 70 safe and dignified burials among 108 burial alerts in Ituri, including eight carried over: `70/108 ≈ 64.8%`; `108 − 70 = 38`, and `38/108 ≈ 35.2%` without a recorded completed safe burial in that snapshot. At the prior snapshot, 49 of 69 were completed, or 71.0%; the difference is approximately `71.0 − 64.8 = 6.2` points. These are changing alert cohorts, include backlog, and are not all proven BDBV deaths. Thus 35.2% is neither a representative unsafe-burial prevalence nor permanent death underreporting.

Magnitude judgment: the rebound in community mortality and incomplete burial coverage reinforce substantial death-ascertainment uncertainty, but do not identify a new national reporting fraction. Retain the death median and tails rather than applying an additional overlapping access multiplier. The absence of a true community-death denominator or final confirmed-status follow-up is a major limitation.

### Care seeking, distrust, access, abscondments and reconciliation

The context summary documents response suspension in Nizi due to insecurity on 28 September, a new interruption of traveler health checks in Mambasa following an attack on 3 October, and declining service use in Viadana reported for 8 October. The Viadana assessment's September bed occupancy was 20% against an expected 70%: a `70 − 20 = 50` point gap, or `20/70 ≈ 28.6%` of the benchmark. This is routine-service utilization at one facility, not national Ebola case completeness. The pharma summary's Haut-Uele continuity-of-care shortages are older evidence, not proof of a new October change. These access signals support both lower reporting tails.

The community-mortality entry describes trust barriers, care seeking outside formal facilities, refusal of referral and lack of prior health-care contact, without quantifying their separate contributions. Mild disease plausibly reduces care seeking, but its prevalence and omission rate cannot be measured here. Reports of abscondment concern already-confirmed patients; they add no unreported cases, although eventual death-outcome capture may be impaired. No final outcome-loss denominator permits a separate adjustment.

Dakwa's newly recognized affected status suggests ongoing geographic surveillance challenges, but without onset linkage does not quantify previously missed events. Missing activity reports and harmonization can represent temporary administrative delay. Their independent permanent-loss adjustment is zero. Access, listing, alerts and mortality overlap and are not multiplied together.

## Combining evidence into one distribution per metric

This is an elicited uncertainty distribution, not an identified statistical estimate or a frequentist confidence interval. Starting from the mounted prior, I reconsidered its centre using CFR sensitivity and severity selection, and its tails using the opposing follow-up recovery, missing-province reports, community-mortality rebound, strong conditional investigation, and continuing access failures. There are no hidden fitted weights. The rule is to retain prior quantile knots unless new evidence establishes a credible directional change in cumulative eventual confirmation; current evidence does not.

| Reporting-rate percentile | Cases: prior and current | Deaths: prior and current |
|---:|---:|---:|
| 5 | 0.060 | 0.090 |
| 25 | 0.100 | 0.170 |
| 50 | 0.220 | 0.300 |
| 75 | 0.340 | 0.460 |
| 95 | 0.500 | 0.660 |

All five knots per metric remain numerically unchanged. The cases' pessimistic 6–10% reporting scenarios represent extensive unlisted illness and access failures; they are inherited magnitude judgments, not an inversion of contact coverage. The optimistic 34–50% scenarios allow substantial eventual capture through functioning alert investigation and follow-up recovery. The median of 22% balances these under a still weakly identified prior; the data do not independently establish that 78% of cases are missed.

Deaths' 9–17% pessimistic reporting scenarios allow many fatal events outside accessible surveillance. Their 46–66% optimistic scenarios allow much stronger fatal-event recognition and the demonstrated capture of community deaths. The 30% centre exceeds case reporting by `0.300 − 0.220 = 0.080`, eight percentage points: fatal illness is more conspicuous than mild illness, and community deaths demonstrably enter confirmed reporting. Access failures limit that advantage. These assumptions support distinct marginal distributions, not an assertion that the difference is measured.

The broad 90% reporting intervals remain 0.060–0.500 for cases and 0.090–0.660 for deaths. Retaining them reflects insufficient new identification, not successful empirical validation of the very low centres. The severity of the central underreporting estimates is contestable. Their uncertainty includes geographic heterogeneity, unlisted chains, unknown severity selection and confusion between temporary and permanent losses. No dependence structure between the two marginal distributions is estimated; independently drawing them to construct a joint CFR is not justified.

## Manual construction and full quantile ledger

Define each reporting-rate distribution by a continuous piecewise-linear quantile function through the five knots above. Complete the support with p00/p100 of `(0.020, 0.900)` for cases and `(0.030, 0.980)` for deaths. These inherited outer support judgments ensure positive rates at most one; they do not affect any displayed percentile.

Between adjacent percentile knots a and b:

`Q_r(p) = Q_r(a) + [(p−a)/(b−a)] × [Q_r(b)−Q_r(a)].`

Hand-calculated increments for each five-percentile step:

| Segment | Cases | Deaths |
|---|---|---|
| p05–p25 | `(0.100−0.060)/4 = 0.010` | `(0.170−0.090)/4 = 0.020` |
| p25–p50 | `(0.220−0.100)/5 = 0.024` | `(0.300−0.170)/5 = 0.026` |
| p50–p75 | `(0.340−0.220)/5 = 0.024` | `(0.460−0.300)/5 = 0.032` |
| p75–p95 | `(0.500−0.340)/4 = 0.040` | `(0.660−0.460)/4 = 0.050` |

For example, case p40 is `0.100 + 3×0.024 = 0.172`; death p65 is `0.300 + 3×0.032 = 0.396`. All displayed reporting rates are exact to three decimals under this construction, without intermediate rounding.

The other quantities are decreasing transformations of this same distribution:

`Q_underreporting(p) = 1 − Q_r(100−p)` and `Q_factor(p) = 1 / Q_r(100−p)`.

The ledger below gives each reporting percentile and the direct complement and reciprocal of that rate. Read reporting columns top to bottom for the CSV; read complement and factor columns bottom to top because their percentile is 100−p. Each reciprocal means division by the exact rate in the adjacent column, rounded only at the end.

| p | Case r | 1−r | 1/r | Death r | 1−r | 1/r |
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

Examples of hand division: `1/0.124 = 1000/124 = 8.064516… → 8.06`; `1/0.148 = 1000/148 = 6.756756… → 6.76`; `1/0.222 = 1000/222 = 4.504504… → 4.50`; `1/0.364 = 1000/364 = 2.747252… → 2.75`. The same explicit reciprocal operation generates every factor entry above.

The CSV columns `lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90` correspond in order to percentiles `5,10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,85,90,95`.

Thus case underreporting lo90 is `1−0.500 = 0.500` and hi90 is `1−0.060 = 0.940`; factor lo90 is `1/0.500 = 2.00` and hi90 is `1/0.060 ≈ 16.67`. Death underreporting lo90 is `1−0.660 = 0.340` and hi90 is `1−0.090 = 0.910`; factor bounds are `1/0.660 ≈ 1.52` and `1/0.090 ≈ 11.11`. Medians transform directly: cases 0.220 → 0.780 and 4.55; deaths 0.300 → 0.700 and 3.33.

## Implied corrected totals, for context only

Using exact reporting-rate medians rather than rounded factors:

- Cases: `8,978/0.220 = 897,800/22 ≈ 40,809.09`; illustrative 90% bounds `8,978/0.500 = 17,956` and `8,978/0.060 ≈ 149,633.33`.
- Deaths: `4,336/0.300 ≈ 14,453.33`; illustrative 90% bounds `4,336/0.660 = 433,600/66 ≈ 6,569.70` and `4,336/0.090 ≈ 48,177.78`.

These are anchor-scaled illustrations assuming no additional late confirmations, not complete estimates of event-date totals. Let A be currently reported eligible events and L be subsequent confirmations of events occurring by the anchor. The target total is `(A+L)/r`, not `A/r`. L is not estimated here. Aggregate reporting dates cannot fully allocate each case to onset date or each death to death date, adding structural uncertainty. Counts appear only in this reasoning, never as forecast quantities in the CSV.

## Manual self-check

Files: `forecasts/underreporting/2026-10-13.csv` and `reasoning/2026-10-13_underreporting.md`. Discovery found no existing same-date result, so no version suffix was required.

- Six data rows: cases/deaths × reporting_rate/underreporting_rate/underreporting_factor, all DRC, forecast_date 2026-10-13, anchor_date 2026-10-10. There are no horizon fields.
- Header has exactly the requested five identifier fields and nineteen quantile fields, in the requested order.
- All displayed reporting rates are in `(0,1]`: cases 0.060–0.500, deaths 0.090–0.660. All underreporting rates are in `[0,1)`: cases 0.500–0.940, deaths 0.340–0.910. All factors are at least one: cases 2.00–16.67, deaths 1.52–11.11. The full distribution supports also satisfy the domain restrictions.
- Every row is ascending from lo90 through median to hi90. Positive interpolation increments establish reporting-rate order; reversing each decreasing transform establishes the other two orders, including every intermediate bound.
- All nineteen values per row were manually checked against the ledger. Complements agree exactly at three decimals; factors agree with exact reciprocals to two-decimal rounding. No independent underreporting or factor distribution was fitted.
- Every CSV identifier and numeric value traces to the runtime contract, anchor row, explicit judgmental knots, interpolation formula or transform ledger. All retained current-outbreak observations trace to in-repository files actually read; hypothetical CFR/maturation sensitivities and all probability judgments are clearly labelled.
- Cases have lower reporting than deaths at every displayed percentile, justified by severity selection and observed fatal-event capture, with separate broad uncertainty for death ascertainment. The prior comparison does not claim empirical validation.

Main limitations are the missing true-event denominator, inherited absolute-magnitude judgments, lack of linked eventual reporting outcomes, incomplete geographic activity reports, selection among confirmed deaths, and inability to fully distinguish temporary from permanent losses in aggregate data. This is a nowcast of the fraction never confirmed, separate from late reporting and from any four-week count, regime or spillover forecast.
