# DRC permanent underreporting nowcast, 29 September 2026

## Target, cutoff and anchors

Forecast date is **2026-09-29**, from the pipeline runtime contract. The information cutoff is **2026-09-29T08:48:40Z**. This is a DRC-only present-state estimate for events occurring through **2026-09-26**, by symptom onset for cases and date of death for deaths. The reporting rate means the fraction of true BDBV events that will EVER be reported as confirmed, including later reports. Pending reports are not permanently unreported events. There are no forecast horizons.

The final available row of `data/processed/DRC_numerical_data_daily.csv` has **8,067 cumulative confirmed cases and 3,901 cumulative confirmed deaths on 26 September**. Both metrics have an observation on the anchor date. The numerical metadata identifies INSP SitRep 135; `data/spread-summaries/run_output_2026-09-28.json` identifies its publication date as **27 September**, before the cutoff. No later observation is present. The metadata's older top-level check timestamp is inconsistent with its September contents; I use the actual series and report-specific dates, not that timestamp as an information cutoff.

Hand calculation: `8,067 × 0.48 = 3,872.16`; the remainder is `3,901 − 3,872.16 = 28.84`. Thus `3,901 / 8,067 = 0.48 + 28.84 / 8,067 ≈ 0.483575`, a **48.36% crude confirmed-count CFR**. This is not an outcome-complete cohort fatality probability.

## Repository evidence and provenance

I listed the input, prior and output directories and searched/read the following files. Only population-level epidemiological findings were retained from mixed-content summaries; no biological or clinical procedures enter this analysis. No internet, scripts, numerical code, or calculators were used. All calculations below and CSV values were worked out by hand.

| Source actually read | Evidence retained and temporal use |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` and `DRC_numerical_data_daily_metadata.json` | Reference for every national case/death count, including the previous and current anchors, recoveries and current suspected-case stock. |
| `data/context-summaries/context_summary.json` | Latest entries cover 26 September, with INSP report histories through publication on 27 September. Used community-death shares, incomplete alerts, contact-follow-up denominators, death-ascertainment failures, service-use and access barriers. WHO weekly findings are attributed to the report dates in the repository histories. |
| `data/context-summaries/context_run_2026-09-26.json` | Audit of source publication dates and known denominator inconsistencies. The cumulative summary includes newer entries than this particular run log. |
| `data/spread-summaries/spread_summary.json` and `run_output_2026-09-28.json` | Active reporting through 26 September, source publication dates, and historical reconciliation/backlog context. No spillover estimate or other-country count is used. |
| `data/npi-summaries/npi_summary.json` | Latest source histories through 27 September; burial-response support in Lubero on 22 September and response-capacity additions. Activity is not evidence of complete ascertainment. |
| `data/pharma-summaries/pharma_summary.json` and `run_output_2026-09-28.json` | High-level service-access context only: a facility handover on 21 September, Haut-Uele service-supply shortages on 23 September, and supply support on 24 September. No measured improvement in permanent reporting completeness is supplied. |
| `data/web_research/flexible_summary.json` | WHO IHR Committee report published 28 August, assessment dated 12 August: true epidemic size estimated at three to four times surveillance size. Historical BDBV CFR range of 25–51% in the review dated 9 July, with a CDC-cited 25–50% comparator. A 30 July preprint warns that reported CFRs also reflect surveillance and administrative differences. The newly mounted 15 September preprint concerns transmission trends, not permanent ascertainment, and does not calibrate these rates. |
| `data/web_research/effectiveness_summary.json` | Historical contact-listing gap; 3 September account distinguishing followed listed contacts from expected contacts; 23 September staffing constraints; 24 September claim of burial coverage for identified community deaths only. |
| `data/web_research/acceptance_summary.json` | Reported 42% service-use fall in four hotspots between April and June, published 7 August; 24 September qualitative report of better community access; 25 September cooperation pledges and continuing stigma. These are not measured population reporting rates. |
| `data/web_research/other_findings_summary.json` | 28 September report of a 26 September attack on a response checkpoint, with disruption unquantified. The separate 27 September assault was after the anchor and has an unestablished motive; it receives no numerical adjustment. |
| `data/processed/README_bdbv2026_mobility_data.md` and `data/raw/bdbv2026_mobility_data/manifest.json` | Inventory and dating of the frozen mobility files. Road access is static; displacement coverage is historical and partial; phone-derived relocation and short-trip measures have missingness and restricted cohorts. None measures September case or death ascertainment. |
| `data/raw/bdbv2026_mobility_data/data/cross-border-movements/README.md` and `processed/cross_border__poe_passengers__static.csv` in that folder | Read the seven-row passenger vector and coverage caveats; it is a static, incomplete border inventory, not a denominator for national surveillance. No passenger multiplier is applied. |
| `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/processed/flowminder_short_trips__outflow_20260524__static.csv` | Inspected the beginning of the destination-share vector in conjunction with its description. Cohort percentages are not exclusive population flows or independent origin observations. No ascertainment adjustment is inferred. |
| `reasoning/2026-09-22_underreporting.md` and `prior_forecasts/underreporting/2026-09-22.csv` | Prior subjective distributions, evaluated below; no true-ascertainment outcome is available to score them. |

Dates here come from repository source histories, not external verification. Dated news used was published by 28 September; undated news/social-media assertions are excluded from quantitative calibration. The older runtime date embedded in the mobility README describes its own review, not this run. Other sources interpret the numerical series and never replace its counts. The spread summary's WHO total of 7,733 cases for 20 September agrees with the series; context entries document historical provincial/table disagreements and retrospective revisions. Those inconsistencies support uncertainty, not additional national deaths or cases.

## Signals, arithmetic and judgment

### Cases

1. **Institutional scale estimate: dominant but imperfect prior.** The WHO IHR finding maps `3–4 × surveillance size` to reporting approximately `1/4 = 0.250` through `1/3 = 0.333333`. This supports a central reporting rate around 0.30. It is an August estimate of contemporaneous epidemic size, not a demonstrated September *ever-confirmed* fraction. It could include reporting delay. I therefore use it as a soft prior, not a literal permanent-missing multiplier, and allow a substantial upper reporting tail.

2. **Contact-listing and follow-up gaps: strong downward signal with no direct multiplier.** The effectiveness summary's July account gives about 97,000 expected contacts, 10,000 identified and 8,500 followed: `10,000/97,000 ≈ 0.1031`; `8,500/97,000 ≈ 0.0876`. These describe tracing coverage, not the probability a true case is ever confirmed. The September account still distinguishes 81% followed among listed contacts from 19% of expected contacts traced. The newer context summary reports weekly follow-up of 85.8% for 14–20 September: `100 − 85.8 = 14.2` percentage points not followed within that listed-contact framework. Its previous week's 85.6% differs by only `85.8 − 85.6 = 0.2` points. That is weak evidence of improvement, with incomplete listing still unresolved. I do not multiply these rates together or equate the 14.2% gap with underreporting.

3. **Community alerts: strong corroboration of incomplete detection.** North Kivu reported 50.4%, 47.6% and 42.0% of expected suspect-case/death alerts on 22, 23 and 24 September, respectively. On the last of those days the alert shortfall is `100 − 42.0 = 58.0%`. This is an expected-alert benchmark in one province, not a census of true BDBV events; it therefore widens the low-reporting side without imposing a 58% national underreporting rate. Low DHIS2 alert entry persisted in Ituri through 26 September. Data entry can be late, whereas never-generated alerts are more relevant to permanent omission; the summary cannot separate them numerically.

4. **Care seeking and access: downward, with partial offsets.** The acceptance summary's 42% service-use decline means an index of `100 − 42 = 58` relative to a baseline of 100, not 42% missed BDBV cases. The latest context includes a suspected patient absconding before referral on 24 September, continued refusal of contact follow-up, insecurity and weak transport. A confirmed patient who leaves care is already a captured case and is not counted again as missing. The 24 September account of improved North Kivu access, community cooperation pledges and response support favour better eventual capture, but offer no measured national rate. Supply and staffing constraints prevent interpreting added facilities as full effective coverage.

5. **Suspected cases never tested: not quantifiable here.** The series records 773 suspected cases in isolation at the anchor, but that is a stock of unresolved suspects, not a count of true cases that will never be confirmed. There is no linked final-disposition denominator for true untested suspects, no representative mild-illness survey, and no rate for permanently missed mild presentations. Accordingly there is **zero mechanical addition** for the 773, backlog, or pending results. Mild illness being less visible is a general epidemiological judgment supporting lower case capture than death capture, not a measured current-outbreak statistic.

6. **CFR: consistency check, not identification.** The observed 48.36% lies near the upper edge of the historical 25–51% comparator. Under a hypothetical mature cohort with true CFR 40%, the reporting-rate ratio would be `r_cases/r_deaths ≈ 0.40/0.483575 = 0.8272`. The historical endpoints permit roughly `0.25/0.483575 = 0.5170` through `0.51/0.483575 = 1.0546`, showing how weak this constraint is. The chosen median ratio is `0.300/0.380 = 0.78947`, consistent with relatively better death capture. The historical range is itself affected by ascertainment and care context and is not a known biological constant.

**Case combination:** I elicit reporting quantiles `[p05,p25,p50,p75,p95] = [0.140,0.220,0.300,0.400,0.600]`. The 0.300 median lies within the soft WHO scale guide; the 0.220 lower quartile and 0.140 lower tail represent persistent unlisted transmission, early omissions, and inaccessible populations. The upper quartile 0.400 and upper tail 0.600 admit eventual backfill and improved access, plus possible overstatement of permanent omission by the old contemporaneous scale estimate. These are subjective probability judgments, not five independently measured rates or a fitted likelihood. Overlapping alert, contact and access evidence is counted once through this joint elicitation, not as additive penalties.

### Deaths

1. **Community-death share: substantial risk, with recent improvement.** The context summary reports 75.0% of confirmed deaths in the community for the week to 6 September, 68.0% for the week to 13 September and 61.3% during 14–20 September. The latest decline is `68.0 − 61.3 = 6.7` percentage points. These are already confirmed deaths: 61.3% is neither the missed-death rate nor a share to add to the death anchor. It indicates continuing exposure of mortality ascertainment to access and trust barriers, while its decline modestly favours greater reporting.

2. **Missed confirmation opportunities: direct evidence of a pathway to permanent loss.** For 22 September, the context summary reports 18.3% of bodies associated with burial alerts lacked testing, leaving `100 − 18.3 = 81.7%` outside that stated failure category. Additional ascertainment failures were recorded through 26 September, and insecurity limited access in Mandima. This is a local alert-based proportion of deaths from all causes; positivity, overlap, final outcomes and never-alerted deaths are unknown. It cannot establish national death reporting at 81.7%, nor be multiplied by the 61.3% confirmed community-death share. Unsafe or obstructed burials support lower completeness, but no national unsafe-burial denominator is available.

3. **Visibility and current improvements: upward relative to cases.** Fatal events can leave family, facility and community records even when illness was not reported earlier. The 24 September account of burial coverage for all *identified* North Kivu community deaths and better access favours eventual ascertainment, but excludes unidentified deaths and is not evidence of 100% reporting. Shared incomplete alerts, refusals and transport barriers preserve a broad lower tail.

**Death combination:** I elicit `[p05,p25,p50,p75,p95] = [0.180,0.280,0.380,0.500,0.740]`. Greater fatal-event visibility raises the median above case reporting by `0.380 − 0.300 = 0.080`; that eight-point offset is a judgment supported by the above mechanisms, not an observed national estimate. Death-alert failures and invisible deaths keep the median well below one and retain p05 at 0.180. The p75/p95 values allow much better eventual death capture than the prior did, because conditional burial coverage, improving community-death share, and retrospective reconciliation should not all be treated as permanent loss. There is no independent population mortality enumeration, so uncertainty is large.

## Separating timing from permanent omission

Deaths from recent onsets that have not yet occurred are not deaths through the anchor and are not missing deaths. Deaths already occurring but reported later are included in the *ever-reported* numerator. Unresolved case outcomes make the crude confirmed CFR immature. The series' residual `8,067 − 3,901 − 2,070 recovered = 2,096` is not a validated active-case cohort: reporting categories and timing differ. I do not assign deaths to that residual or use a resolved-case CFR as the severity target.

For a sensitivity check only, suppose outcome maturation made a comparable confirmed-cohort CFR 10% higher than the crude ratio. This **analyst-selected hypothetical**, not an estimated delay, gives `0.483575 × 1.10 = 0.531933`. Applying the median reporting-rate ratio gives `0.531933 × 0.300/0.380 ≈ 0.419947`, compared with `0.483575 × 0.300/0.380 ≈ 0.381770` without that hypothetical maturation. Both are plausible against the broad historical comparator. Thus elevated or changing crude CFR does not force a particular underreporting estimate. Differential case/death reporting delay could move the comparison either way; no onset-linked outcome series identifies it here.

Let `A` be the reported anchor, `B` the additional confirmations arriving after issue time for events that occurred by the anchor, and `T` true events through the anchor. Then `r = (A+B)/T` and `T = (A+B)/r`. These CSV rates concern `r`; I do not estimate `B` here. The older WHO scale signal is discounted specifically because it does not identify this separation. This definition also prevents interpreting recent national count increments, retrospective harmonisation or processing backlogs as permanently missed events.

## Comparison with the mounted prior

The prior DRC anchor was 19 September: 7,672 cases and 3,699 deaths, which agree with the same-date row of the current reference series. At the new anchor the cumulative increases are `8,067 − 7,672 = 395` cases and `3,901 − 3,699 = 202` deaths. These are net reporting increments, not onset/death incidence and not validation of permanent ascertainment. The previous crude ratio was `3,699/7,672 ≈ 0.482143`; the new ratio differs by `(0.483575 − 0.482143) × 100 ≈ 0.143` percentage points. It remains essentially stable. The true denominator is still unobserved, so the prior's factor accuracy and interval coverage cannot be scored.

Prior case reporting knots were `[0.140,0.220,0.290,0.350,0.450]`; death knots were `[0.180,0.280,0.360,0.460,0.600]`. New evidence includes the 22–26 September alert/death ascertainment gaps, the 24 September access and conditional burial-coverage account, and continuing service constraints. The improved weekly community-death signal is also now explicitly used. Together with a stricter interpretation of eventual confirmation, these warrant small median reporting increases (cases 0.290 to 0.300; deaths 0.360 to 0.380), unchanged lower reporting tails, and appreciably higher upper reporting tails. This reflects uncertainty about the definition mismatch of the old scale estimate as well as possible improvement; it is not a claim that surveillance improved by an exactly measured amount.

The prior median factors were 3.45 for cases and 2.78 for deaths; the new values are 3.33 and 2.63. Prior 90% factor intervals were 2.22–7.14 and 1.67–5.56; new intervals are 1.67–7.14 and 1.35–5.56. Unlike the prior file, the current output includes DRC only and all requested central intervals.

## Full distribution and hand calculation of every output quantile

For each metric define ONE continuous reporting-rate distribution by a piecewise-linear quantile function Q(p). Its elicited knots are the five listed above. To specify the unreported extreme tails as well, set Q(0)/Q(1) to 0.080/0.800 for cases and 0.100/0.950 for deaths. These endpoints are judgmental support choices, not measured bounds; they do not affect the requested p05–p95 outputs. Linear interpolation defines a valid, increasing distribution supported entirely within (0,1].

On a segment between `(a,Q(a))` and `(b,Q(b))`, use `Q(p) = Q(a) + (p−a)/(b−a) × [Q(b)−Q(a)]`. With p expressed as percentile points, the reporting-rate change per five percentile points is:

| Percentile segment | Cases, hand division | Deaths, hand division |
|---|---|---|
| 5 to 25 | `(0.220−0.140)/4 = 0.020` | `(0.280−0.180)/4 = 0.025` |
| 25 to 50 | `(0.300−0.220)/5 = 0.016` | `(0.380−0.280)/5 = 0.020` |
| 50 to 75 | `(0.400−0.300)/5 = 0.020` | `(0.500−0.380)/5 = 0.024` |
| 75 to 95 | `(0.600−0.400)/4 = 0.050` | `(0.740−0.500)/4 = 0.060` |

For example, case p35 is `0.220 + 2×0.016 = 0.252`; death p65 is `0.380 + 3×0.024 = 0.452`. The table below shows every reporting knot and both transforms worked from it. **The transformed entries belong at percentile 100−p**, not p. Thus reading reporting columns downward gives the CSV reporting rows; reading either transform column upward gives the corresponding CSV row. Factors use exact reciprocals before rounding to two decimals; exact halfway cases such as `1/0.320 = 3.125` round upward to 3.13. Rates have three decimals.

| p | Case Q(p) | 1−Q(p), at 100−p | 1/Q(p), at 100−p | Death Q(p) | 1−Q(p), at 100−p | 1/Q(p), at 100−p |
|---|---|---|---|---|---|---|
| 05 | 0.140 | 0.860 | 7.14 | 0.180 | 0.820 | 5.56 |
| 10 | 0.160 | 0.840 | 6.25 | 0.205 | 0.795 | 4.88 |
| 15 | 0.180 | 0.820 | 5.56 | 0.230 | 0.770 | 4.35 |
| 20 | 0.200 | 0.800 | 5.00 | 0.255 | 0.745 | 3.92 |
| 25 | 0.220 | 0.780 | 4.55 | 0.280 | 0.720 | 3.57 |
| 30 | 0.236 | 0.764 | 4.24 | 0.300 | 0.700 | 3.33 |
| 35 | 0.252 | 0.748 | 3.97 | 0.320 | 0.680 | 3.13 |
| 40 | 0.268 | 0.732 | 3.73 | 0.340 | 0.660 | 2.94 |
| 45 | 0.284 | 0.716 | 3.52 | 0.360 | 0.640 | 2.78 |
| 50 | 0.300 | 0.700 | 3.33 | 0.380 | 0.620 | 2.63 |
| 55 | 0.320 | 0.680 | 3.13 | 0.404 | 0.596 | 2.48 |
| 60 | 0.340 | 0.660 | 2.94 | 0.428 | 0.572 | 2.34 |
| 65 | 0.360 | 0.640 | 2.78 | 0.452 | 0.548 | 2.21 |
| 70 | 0.380 | 0.620 | 2.63 | 0.476 | 0.524 | 2.10 |
| 75 | 0.400 | 0.600 | 2.50 | 0.500 | 0.500 | 2.00 |
| 80 | 0.450 | 0.550 | 2.22 | 0.560 | 0.440 | 1.79 |
| 85 | 0.500 | 0.500 | 2.00 | 0.620 | 0.380 | 1.61 |
| 90 | 0.550 | 0.450 | 1.82 | 0.680 | 0.320 | 1.47 |
| 95 | 0.600 | 0.400 | 1.67 | 0.740 | 0.260 | 1.35 |

Manual reciprocal examples: `1/0.236 = 1000/236 ≈ 4.237288 → 4.24`; `1/0.404 = 1000/404 ≈ 2.475248 → 2.48`; `1/0.740 = 100/74 ≈ 1.351351 → 1.35`. All other reciprocal entries use the same division. Complements are exact subtraction from one.

CSV columns map to percentiles as follows: `lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90` correspond to `5,10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,85,90,95`. Both transforms decrease with reporting rate: `Q_under(p)=1−Q_reporting(1−p)` and `Q_factor(p)=1/Q_reporting(1−p)`. No transformed distribution was elicited separately.

## Context-only corrected totals and uncertainty

At median reporting, anchor-scaled totals are `8,067/0.300 = 26,890` cases and `3,901/0.380 = 390,100/38 ≈ 10,265.79` deaths. Their ratio is `10,265.79/26,890 ≈ 0.381770`, the 38.18% coherence check above, not an estimated final cohort CFR. Applying 90% factor bounds before rounding gives cases `8,067/0.600 = 13,445` to `8,067/0.140 ≈ 57,621.43`, and deaths `3,901/0.740 ≈ 5,271.62` to `3,901/0.180 ≈ 21,672.22`.

These are **anchor-scaled, zero-additional-backfill illustrations**. They are not fully delay-adjusted totals for the target: if B is positive, use `(A+B)/r`. No claim is made that B is zero or that these illustrative ranges cover uncertainty in B. Counts appear only here for context; the deliverable contains rates/factors only.

The largest uncertainties are the August-to-September transfer of a model-based scale assessment, its mismatch with eventual reporting, unobserved true community deaths, overlapping access/detection mechanisms, incomplete contact denominators, geographic heterogeneity and retrospective classification. Neither suspected-case stocks nor service activity provides the missing population denominator. The broad intervals are elicited uncertainty intervals, not frequentist confidence intervals from a sampling design.

## Manual self-check and output

Output: `forecasts/underreporting/2026-09-29.csv`.

- Exactly six data rows: DRC cases/deaths crossed with reporting_rate, underreporting_rate and underreporting_factor. No horizon fields. Header matches the requested sequence exactly.
- All displayed reporting values lie between 0.140 and 0.740, strictly within (0,1]; all underreporting values lie between 0.260 and 0.860, within [0,1); all factors lie between 1.35 and 7.14, at least one. The full underlying distributions also respect the domains.
- Each row was manually checked in ascending order from lo90 through median to hi90. Every complement and reciprocal is taken from the reversed reporting quantile, including all intermediate bounds, with the stated rounding.
- Case underreporting median is 0.700 with 90% interval 0.400–0.860, factor 3.33 with 90% interval 1.67–7.14. Death underreporting median is 0.620 with 90% interval 0.260–0.820, factor 2.63 with 90% interval 1.35–5.56.
- Case/death differences reflect fatal-event visibility versus missed mild illness, balanced against continuing community-death ascertainment failures. They are not derived by applying the same multiplier to both metrics.
- Every CSV value is traced by the interpolation increments, complete quantile table and transform rules. Every current-outbreak observation quoted here is attributed to an actually read repository file; subjective assumptions are explicitly labeled.
- This is a permanent-underreporting nowcast at the named anchor, distinct from late reporting and from any future count, regime or spillover forecast.
