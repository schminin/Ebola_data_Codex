# DRC permanent-underreporting nowcast — 20 October 2026

## Target, cutoff and method limits

The runtime contract fixes forecast_date at **2026-10-20** and the information cutoff at **2026-10-20T00:35:36Z**. The anchor_date is **2026-10-18**. The reference series reports **9,552 cumulative confirmed cases and 4,602 cumulative confirmed deaths** on that date, with no later row. This estimates, separately for cases and deaths in DRC, the fraction of true BDBV events through the anchor that will ever be reported as confirmed. Cases are defined by symptom onset and deaths by date of death. Subsequent confirmations of eligible events belong in the reporting numerator; deaths occurring after the anchor do not belong in the death target.

The resulting median permanently unreported shares are **0.780 for cases and 0.700 for deaths**, corresponding to factors **4.55 and 3.33**. These are weakly identified, judgmental estimates with broad uncertainty, not measured omission percentages. Current data constrain surveillance failures much better than they constrain the absolute fraction never confirmed. No future horizons, reporting-delay correction, foreign-country forecast or count forecast is included.

All arithmetic, interpolation, reciprocals and validation below were performed by hand. Tools were used only to discover, search, read and write files, with no internet and no computational scripts. Only population-level surveillance and high-level access findings were retained. Operational biological and clinical implementation material was excluded from the analysis and outputs.

## Evidence actually read and publication eligibility

Directory listings identify the consolidated summaries as newest: context modified at 00:29, spread at 00:26, NPI at 00:24 and pharma at 00:25 on 20 October, all before the issue time. Their older September run-output files are not the latest evidence. Modification times identify the current files; they do not establish publication dates. Relevant summary passages were read selectively.

| Repository file | Retained evidence and locator |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` | Reference national counts, especially 10 and 18 October; recoveries, pending suspect stock and missing confirmed fields on 7–8 October. |
| `data/processed/DRC_numerical_data_daily_metadata.json` | Combined-series fallback for 18 October, INSP report No. 157; component case/death entries stop on 16 October. The July checked_at field is stale and is not the issue time. |
| `data/context-summaries/context_summary.json` | Contact follow-up, line 4519; mortality/community deaths, line 19168; contact listing and alert investigation, line 21742; harmonization, line 3344; Ganga utilization, line 25607; access refusal in Isiro, line 27052; resistance in Wamba, line 27035; staffing disruption, line 26296; Bafwasende access disruption, line 26865, retaining only the high-level access finding. |
| `data/npi-summaries/npi_summary.json` | Contact totals through 18 October, line 747; burial-alert completion through 18 October, line 1605, and associated publication history. |
| `data/spread-summaries/spread_summary.json` | Final Nord Ubangi and Wapinda records, dated 16 October and published 17 October; conflicting September/October introduction dates and absent onset linkage. No foreign-country totals enter the analysis. |
| `data/pharma-summaries/pharma_summary.json` | Mayogo/Isiro entry, line 6437: reduced service use attributed to fear of infection, data for 12 October published 13 October. Buta/Bas-Uele entry, line 6612: care-facility access constraint, data for 16 October published 17 October. No product, efficacy, treatment or implementation assumptions are used. |
| `data/context-summaries/screened_reports.json` | WHO 4 October report recorded as screened on 10 October; latest INSP report for 18 October screened on 20 October. |
| `reasoning/2026-10-13_underreporting.md` | Mounted prior for this exact task: prior anchor, assumptions, uncertainty distribution and interpretation limits. |
| `prior_forecasts/underreporting/2026-10-13.csv` | Prior quantiles, compared with current evidence rather than treated as observations. |

The latest INSP observations used are for 18 October, with publication on 19 October in the summary report history. Thus they precede the cutoff even though screening occurred on 20 October. Older WHO weekly observations ending 4 October were already screened on 10 October, establishing pre-cutoff availability; their exact publication date is not supplied here. No later weekly community-death assessment was found in the selected latest mortality entry, so its 67.0% is explicitly an older observation, not an 18 October measurement.

The combined CSV is authoritative for all national case/death arithmetic. Metadata component totals of 9,415 cases and 4,536 deaths on 16 October are older, not replacements for the 18 October combined-series anchor. The selected summaries do not supply a conflicting same-date national total used in this estimate. Their process counts, such as contact and burial-alert denominators, are surveillance-performance measures rather than alternate national event counts. Historical reconciliation, differing geographic reporting scopes and the Wapinda date conflict are handled as uncertainty; no extra cases or deaths are added from them.

## Anchor and comparison with the mounted prior

The 18 October row also records 2,550 recoveries and 937 suspected cases in isolation. Blank case/death cells on 7–8 October mean missing reports, not zero events.

Manual apparent confirmed CFR:

`9,552 × 0.48 = 4,584.96; 4,602 − 4,584.96 = 17.04;`

`4,602 / 9,552 = 0.48 + 17.04 / 9,552 ≈ 0.481784 = 48.1784%.`

Recorded outcomes do not account for `9,552 − 4,602 − 2,550 = 2,400` confirmed cases. Since `9,552 × 0.25 = 2,388`, the residual share is `0.25 + 12/9,552 ≈ 25.13%`. This is incomplete outcome accounting, not a count of people necessarily still ill. It rules out interpreting the crude CFR as a fully observed cohort fatality probability.

The prior anchor, 10 October, remains 8,978 cases and 4,336 deaths in the present reference series. Increments are `9,552 − 8,978 = 574` cases and `4,602 − 4,336 = 266` deaths. The older CFR is `4,336/8,978 = 0.48 + 26.56/8,978 ≈ 48.2958%`. The change is `48.1784 − 48.2958 ≈ −0.1174` percentage points. This small change gives little evidence of a different cumulative severity-selection pattern.

The prior estimated reporting-rate medians of 0.220 for cases and 0.300 for deaths, with 90% intervals 0.060–0.500 and 0.090–0.660. New observations show continuing contact and access gaps, a poorer latest burial snapshot, and recognition of another affected DRC province. They do not establish a national change in *eventual* confirmation: the contact denominator now has a different geographic scope, burial completion fluctuates, new affected-area recognition can reflect detection, and the national CFR barely changed. I therefore retain the prior distribution after reassessing it, rather than mechanically translating process gaps into permanent losses. Updated items are the anchor, evidence, arithmetic, comparisons, rationale and illustrative totals; the numerical quantiles are unchanged.

There is no mounted independent census of true cases/deaths or linked final-confirmation assessment. Consequently the prior's ascertainment estimates cannot be scored against observed truth. The 574/266 increments combine subsequent events and possibly delayed reports; they are not errors of the prior, which was not a count forecast. Retention is not empirical validation of the low reporting medians.

## Signal-by-signal assessment

### Apparent CFR, severity selection and incomplete outcomes

An apparent confirmed CFR of 48.18% is compatible with missed milder illness, but also with high true mortality under poor access. No independent all-case fatality estimate in the selected material identifies reporting completeness. Use hypothetical expected eventual CFR values of 30%, 40% and 50% as sensitivity judgments, not current-outbreak observations or purported historical measurements.

For a matured cohort with aligned reporting, `observed CFR ≈ true CFR × r_death/r_case`. Conditional on death reporting of 0.300, hand division gives:

- `r_case ≈ 0.30 × 0.300 / 0.481784 = 0.090/0.481784 ≈ 0.187`.
- `r_case ≈ 0.40 × 0.300 / 0.481784 = 0.120/0.481784 ≈ 0.249`.
- `r_case ≈ 0.50 × 0.300 / 0.481784 = 0.150/0.481784 ≈ 0.311`.

The elicited case centre 0.220 lies within this sensitivity range, but the exercise does not independently identify either absolute reporting rate. At both reporting medians, the anchor-scaled death/case ratio is `0.481784 × 0.220/0.300 ≈ 0.353308`, or 35.33%. A hypothetical 10% maturation increase would give `0.353308 × 1.10 ≈ 0.388639`, or 38.86%. This only illustrates how deaths not yet occurring could alter a cohort ratio; it is not a forecast, added death count, or an underreporting adjustment. Differential late confirmation can also change the crude ratio in either direction.

Direction and magnitude judgment: case completeness below death completeness is plausible, with substantial uncertainty. The current CFR supports no additional numerical shift from the prior. The incomplete-outcome stock and future deaths contribute zero directly to permanent underreporting.

### Contact listing and follow-up

The context summary's historical August assessment reports about eight listed contacts per confirmed case against an expected 40–60. Hand comparison is `8/60 = 13.3%` and `8/40 = 20.0%`; Africa CDC assessed actual tracing coverage at 12–18%. These older indicators support substantial unobserved-chain uncertainty, but cannot be equated with current case reporting or inverted as a case multiplier.

For 18 October the NPI summary gives 25,164 of 32,744 listed contacts seen, described as covering seven reporting provinces. The manual daily gap is `32,744 − 25,164 = 7,580`; `7,580/32,744 ≈ 23.15%`, consistent with reported follow-up of 76.9%. Ituri coverage is 69.9%, while Bunia has 936 of 3,599 contacts seen: `3,599 − 936 = 2,663`, approximately 74.0% not seen that day. These are sizable local gaps within an already listed population, not permanent omission rates.

The prior's 10 October snapshot was 81.0%, excluding updated Ituri and Sud Ubangi data. The headline change is `76.9 − 81.0 = −4.1` points, but changing scope prevents a valid like-for-like national trend estimate. On 17 October coverage was 80.0%, so the latest daily decline is `80.0 − 76.9 = 3.1` points. The context summary also flags small internal reporting discrepancies for 15 October, another reason not to overinterpret daily precision.

Direction and rough magnitude: listing failures support a large possible omission burden; daily follow-up gaps of roughly one-fifth to one-quarter support continued concern. Daily missed visits may be recovered, so their direct permanent-loss increment is zero. Given scope changes and cumulative targeting, these observations maintain the lower reporting tails without a new quantified national shift.

### Alerts, pending suspected illness and unknown never-tested disease

The context summary reports 99.1% alert verification and 96.8% investigation of validated suspects on 16 October across five reporting provinces. Gaps are `100 − 99.1 = 0.9%` and `100 − 96.8 = 3.2%`, respectively. On 12 October the corresponding rates were 98.3% and 95.0%, leaving gaps of 1.7% and 5.0%. These conditional process percentages show both functioning surveillance and unresolved gaps; they omit events never entering the alert system.

The older WHO week ending 4 October had 92.5% verification and 99.2% investigation, gaps of 7.5% and 0.8%. Strong processing after entry supports the optimistic reporting tails. Its changing denominators and reporting periods do not support multiplying these rates together into national completeness. Investigation does not establish eventual confirmation.

The reference-series 937 suspects in isolation are pending, not 937 true BDBV cases that will never be confirmed. The evidence does not identify their final status or a representative denominator of true illness never tested. The prevalence of mild illness and its detection probability are also unavailable. Magnitude judgment: no identifiable permanent percentage can be assigned to this cascade; direct numeric adjustment is zero, with uncertainty about upstream non-entry retained in the distribution.

### Community mortality, burial access and missing deaths

The latest available weekly mortality assessment in the selected context entry remains 28 September–4 October: 67.0% of confirmed deaths were in the community, versus 64.1% the preceding week and 61.3% during 14–20 September. Differences are `67.0 − 64.1 = 2.9` and `67.0 − 61.3 = 5.7` percentage points. This was already available to the prior; it is not new evidence of an October-week deterioration. Community classification includes deaths outside designated treatment facilities and is not necessarily synonymous with death at home.

These deaths are already confirmed. Their high share supports access failures and concern about unseen deaths, while demonstrating that fatal events outside designated facilities can enter surveillance. It is not a direct estimate of the fraction missed.

On 18 October, Ituri recorded 44 safe and dignified burials among 76 burial alerts: `44/76 = 11/19 ≈ 57.89%`. The uncompleted snapshot share is `(76 − 44)/76 = 32/76 ≈ 42.11%`. Of the alerts, 21 had failed interventions, `21/76 ≈ 27.63%`; the remaining `76 − 44 − 21 = 11` cannot be assigned a final disposition from this summary. The prior snapshot was 70/108, or about 64.81%, making the completion difference `57.89 − 64.81 ≈ −6.92` points. However, 17 October was 74/89, about 83.1%, showing pronounced daily variation. Alerts may include carryover and deaths unrelated to BDBV, and incomplete burials do not imply unconfirmed deaths.

High-level access resistance in Bafwasende and refusal of response access in Isiro support concern that some fatal events escape surveillance. There is no representative final confirmed-status follow-up of community deaths and no measured population prevalence of unsafe burials. Direction and magnitude: strong grounds for a wide lower death-reporting tail, but zero defensible direct conversion of the 42.11% process gap into permanent death loss. These access signals overlap with contact and care-seeking failures and are not multiplied together.

### Care seeking, distrust, insecurity, abscondment and count harmonization

New high-level access evidence includes fear-related low service use at Mayogo/Isiro, ongoing absence of a standardized care centre in Bas-Uele, and Ganga General Referral Hospital utilization falling from 29.5% in June to 20.3% in September against a 60% standard. For Ganga, the decline is `29.5 − 20.3 = 9.2` points, the shortfall from the benchmark is `60 − 20.3 = 39.7` points, and utilization is `20.3/60 ≈ 33.8%` of the benchmark. This is one facility's routine-service measure, not Ebola completeness.

Reported resistance in Wamba, access refusal in Isiro where alerts had been reported, threats affecting response access in Bafwasende, and a staffing-payment disruption at PK12 Isiro reinforce a plausible pathway to non-entry into surveillance. The context mortality entry describes trust barriers and care seeking outside formal facilities without quantifying their separate effects. Milder illness plausibly has lower care seeking, a general epidemiological judgment, but its current prevalence cannot be estimated from these sources.

Abscondment and historical count harmonization are documented in the context summary. Already-confirmed people who leave care are not newly unreported cases; subsequent outcome capture may nevertheless be incomplete. No current final-outcome loss denominator supports a separate death correction. Administrative reconciliation may produce delayed reporting or reclassification. It is not automatically permanent underreporting.

The spread summary newly identifies Nord Ubangi through Wapinda in the 16 October reporting period, published 17 October. It explicitly records conflicting September/October introduction dates and lacks first-onset linkage. This supports geographic uncertainty; it does not quantify never-reported cases, and its local counts are not added to the reference national series.

Direction and magnitude: access evidence supports substantial omission and broad tails, with cases more vulnerable to unnoticed mild illness. Facility-level service-use deficits cannot be scaled into a national reporting fraction. Each separate direct numeric adjustment is zero to avoid double counting and confusion with delay; their combined qualitative effect is to retain the substantial omission scenarios below.

## Combining the evidence: explicit judgmental distribution

This is an elicited uncertainty distribution, not an identified likelihood fit or a frequentist confidence interval. The inference proceeds in three steps: assess whether CFR and fatal-event capture support the case/death ordering; assess whether evidence since the prior establishes a change in cumulative eventual confirmation; then retain or alter the prior's centre and tails. No new evidence identifies such a national change, so the update here is zero at every knot. The absolute levels remain inherited magnitude judgments, not outputs of an alert-coverage formula.

| Reporting percentile | Cases | Deaths | Interpretation |
|---:|---:|---:|---|
| 5 | 0.060 | 0.090 | Severe unobserved-chain and access-failure scenarios. |
| 25 | 0.100 | 0.170 | Substantial omissions despite some successful surveillance. |
| 50 | 0.220 | 0.300 | Prior centres, still compatible with the CFR sensitivity and continuing access gaps. |
| 75 | 0.340 | 0.460 | Greater eventual capture through functioning investigation and fatal-event recognition. |
| 95 | 0.500 | 0.660 | Optimistic eventual confirmation, including late reports, despite remaining gaps. |

Cases have lower reporting because milder illness can evade recognition and care seeking. Deaths are more conspicuous, and many community deaths demonstrably reach confirmed reporting; their median advantage is `0.300 − 0.220 = 0.080`, eight percentage points. This is a justified modeling assumption, not a measured differential. Deaths nevertheless have broad uncertainty because inaccessible fatal events may remain unseen.

The evidence gives no unique numerical answer: the pessimistic 6–10% case and 9–17% death scenarios, and optimistic 34–50% case and 46–66% death scenarios, are subjective anchors informed by the combined failures and functioning surveillance. The severe median omission levels are contestable. Retaining them promotes consistency with the mounted prior under weak new identification, not a claim that they are confirmed by the data. No independent process multipliers or hidden weights are applied. No joint dependence model is estimated; these marginal distributions should not be independently sampled to infer a joint CFR.

## Hand construction and complete transform ledger

Define each distribution by a continuous piecewise-linear reporting-rate quantile function. In addition to the five displayed knots, set support endpoints p00/p100 to 0.020/0.900 for cases and 0.030/0.980 for deaths. These inherited outer-support judgments keep all rates positive and at most one and do not affect any displayed quantile.

For percentile p between adjacent knots a and b:

`Q_r(p) = Q_r(a) + [(p−a)/(b−a)] × [Q_r(b)−Q_r(a)].`

Each five-percentile step is calculated by hand as follows:

| Segment | Cases | Deaths |
|---|---|---|
| p05–p25 | `(0.100−0.060)/4 = 0.010` | `(0.170−0.090)/4 = 0.020` |
| p25–p50 | `(0.220−0.100)/5 = 0.024` | `(0.300−0.170)/5 = 0.026` |
| p50–p75 | `(0.340−0.220)/5 = 0.024` | `(0.460−0.300)/5 = 0.032` |
| p75–p95 | `(0.500−0.340)/4 = 0.040` | `(0.660−0.460)/4 = 0.050` |

For example, case p40 is `0.100 + 3×0.024 = 0.172`, and death p65 is `0.300 + 3×0.032 = 0.396`. These reporting rates are exact at three decimals; there is no intermediate rounding.

Underreporting rate is `1−r` and factor is `1/r`. Both are decreasing transforms, so their quantile functions are `Q_u(p)=1−Q_r(100−p)` and `Q_f(p)=1/Q_r(100−p)`. Medians map directly; all interval bounds swap sides. The ledger below shows each reporting quantile and its direct hand-calculated complement and reciprocal. Read the reporting columns downward for the CSV and the complement/factor columns upward. Thus the transformed entries beside reporting p95 become transformed p05, and so on.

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

Every factor in the ledger is the reciprocal of the exact adjacent reporting rate, rounded only at the end to two decimals. Examples of long division are `1/0.124 = 1000/124 = 8.064516… → 8.06`; `1/0.148 = 1000/148 = 6.756756… → 6.76`; `1/0.222 = 1000/222 = 4.504504… → 4.50`; `1/0.364 = 1000/364 = 2.747252… → 2.75`.

The nineteen CSV columns from lo90 to hi90 correspond to percentiles `5,10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,85,90,95`. This mapping, the explicit knots, increments and full ledger trace every CSV value. In particular:

- Cases: median `r=0.220`, `1−r=0.780`, `1/r=4.54545… → 4.55`; 90% underreporting interval `[1−0.500,1−0.060]=[0.500,0.940]`; factor interval `[1/0.500,1/0.060]=[2.00,16.67]` after rounding.
- Deaths: median `r=0.300`, `1−r=0.700`, `1/r=3.33333… → 3.33`; 90% underreporting interval `[1−0.660,1−0.090]=[0.340,0.910]`; factor interval `[1/0.660,1/0.090]=[1.52,11.11]` after rounding.

## Implied corrected totals for context, with delay kept separate

Using exact reporting-rate medians rather than rounded factors:

- Cases: `9,552/0.220 = 955,200/22 ≈ 43,418.18`; illustrative 90% endpoints `9,552/0.500 = 19,104` and `9,552/0.060 = 159,200`.
- Deaths: `4,602/0.300 = 15,340`; illustrative 90% endpoints `4,602/0.660 = 460,200/66 ≈ 6,972.73` and `4,602/0.090 ≈ 51,133.33`.

These are anchor-scaled illustrations conditional on no further eligible confirmations, not fully estimated event-date totals. If A is currently confirmed eligible events and L is subsequent confirmations of events occurring by the anchor, true total is `(A+L)/r`, not `A/r`. L is estimated separately in the late-reporting task. The aggregate series does not fully link reports to onset/death dates, which limits identification of this event-date target. No pending stock is assigned to permanent underreporting or added here.

## Manual self-check and remaining uncertainty

Discovery found no existing 20 October output, so the unsuffixed paths are `forecasts/underreporting/2026-10-20.csv` and `reasoning/2026-10-20_underreporting.md`.

- Six rows: two metrics times three quantities, DRC only, forecast_date 2026-10-20 and anchor_date 2026-10-18. The CSV header exactly follows the requested five identifiers and nineteen quantile columns, without horizon or days_from_anchor.
- Every reporting rate is in `(0,1]`: displayed cases 0.060–0.500 and deaths 0.090–0.660. Every underreporting rate is in `[0,1)`: cases 0.500–0.940 and deaths 0.340–0.910. Every factor is at least one: cases 2.00–16.67 and deaths 1.52–11.11. The full supports also obey these domains.
- Positive interpolation increments establish ascending reporting quantiles. Reversing the decreasing transforms establishes ascending underreporting and factor rows: `lo90 ≤ lo80 ≤ … ≤ lo10 ≤ median ≤ hi10 ≤ … ≤ hi90` for every row.
- All nineteen positions in each row were manually compared with the ledger. Complements match exactly to three decimals; reciprocals match within two-decimal rounding. All medians and every bound come from the same reporting-rate distribution per metric.
- All CSV values trace to the runtime contract, reference anchor, stated elicitation, interpolation or transforms. All retained current-outbreak observations trace to files actually read; sensitivities and probability judgments are labeled as assumptions.
- Case/death differences are justified by severity selection and demonstrated capture of community deaths, with substantial separate uncertainty for missed fatalities. Prior comparison does not claim observed validation.

The dominant uncertainties are the absent true-event denominator, unmeasured eventual confirmation among people outside surveillance, geographic heterogeneity, incomplete outcome linkage, changing process denominators, and the separation of recoverable delay from permanent loss. The broad intervals and explicit prior dependence reflect these limitations. This is a present-state nowcast of events never reported as confirmed, distinct from reporting delay and from a four-week count, regime or spillover forecast.
