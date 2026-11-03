# DRC permanent-underreporting nowcast, issued 2026-11-03

The median estimated share never reported as confirmed is **0.570 for cases** (central 90% interval 0.170–0.840) and **0.420 for deaths** (0.060–0.730). Corresponding factors are **2.33 (1.20–6.25)** and **1.72 (1.06–3.70)**. These are broad, prior-driven expert distributions; aggregate confirmed counts alone do not identify absolute completeness.

## Target, cutoff, and evidence actually read

Forecast date is **2026-11-03**, with information cutoff **2026-11-03T00:50:55Z**. The latest reference-series date with either confirmed metric is **2026-10-31**, when both are available: **10,467 cumulative confirmed cases** and **5,103 cumulative confirmed deaths**. These are the respective anchors. The same row records 2,824 recoveries and 980 suspected cases in isolation.

The population is DRC only. For each metric, R is eventual confirmed reports divided by all true events through the anchor, including events never tested: symptom onset defines the case date; death defines the death date. Eventual reports include those arriving after the anchor. U=1−R is permanent underreporting and F=1/R its factor. This is a present-state nowcast, with no future horizon. Reporting delay is reserved for the separate task; future deaths of people already ill are outside the current death target.

Files used:

- `run-context.json` and `bundle-metadata.json`: confirm the supplied forecast date, shared issue/frozen-availability time, and offline counts-only setting.
- `data/processed/DRC_numerical_data_daily.csv`: sole reference for surveillance counts. The latest row is October 31. October 24 is the prior anchor used for comparisons below. Historical rows cited below were also read directly.
- `data/processed/DRC_numerical_data_daily_metadata.json`: source provenance, fallback values and conflicts. Its October 31 fallback agrees with both current anchors. Subsidiary series endpoints stop at October 29; the combined reference series includes later fallback observations. The top-level checked_at is July 17 and cannot establish October publication dates.
- `data/processed/outdated_INSP_reports.csv`: report supersession log; its latest listed supersession is October 4, replacing an October 1 report. No ascertainment denominator or quantitative revision effect is supplied.
- `reasoning/2026-10-27_underreporting.md` and `prior_forecasts/underreporting/2026-10-27.csv`: newest mounted prior reasoning and task forecast, found by listing the specified directories. These provide prior judgments, not independent epidemiological observations. Earlier files named within the prior were not mounted and are not claimed as sources read in this run.

Directory discovery found only the processed DRC series, metadata and supersession log, plus Uganda numerical files under data. No narrative surveillance summary or direct completeness study is mounted. Uganda data were not used. All observation dates used precede the cutoff; original publication timestamps cannot be independently verified from this bundle, so eligibility relies on the runtime's frozen-availability contract, corroborated by the runtime files. No internet or operational biological or clinical material was used.

All arithmetic and checks below were done by hand. Tools were used only for listing, searching, reading, directory creation and literal file writing, with no computational script or code used to generate any intermediate quantity or forecast value. No same-date output existed, so no version suffix was needed.

## What changed since the prior

The October 27 estimate used the October 24 anchor: 9,964 cases and 4,841 deaths. These observations remain unchanged in the current reference CSV. The new anchors add 10,467−9,964=**503 cases** and 5,103−4,841=**262 deaths**. Their increment ratio is 262/503: 503×0.521=262.063, so 0.521−0.063/503 is approximately **0.520875**. This is a ratio of report increments, not a cohort fatality rate or a measure of permanent omission. The increments may mix recent events and delayed confirmations of earlier events.

The prior's reporting-rate medians were 0.430 for cases and 0.580 for deaths, with central 90% intervals [0.160,0.830] and [0.270,0.940]. No independent true-event denominator or eventual-confirmation follow-up is now available to score those predictions. Additional reported counts cannot validate or refute a forecast of the share never confirmed.

After reassessment, I retain those numerical distributions. I update the anchor, CFR, outcome and suspected-stock diagnostics, source discrepancies, and contextual totals. Small changes in these aggregate diagnostics have no identifiable signed effect on permanent capture. New metadata discrepancies strengthen the need for source discipline but supply no quantitative completeness correction. The zero numerical update is a judgment under non-identifiability, not a claim that ascertainment is constant; there is no basis for narrowing uncertainty just because more reports exist.

## Signals and manual arithmetic

### Observed versus expected fatality and timing

The apparent confirmed CFR is 5,103/10,467. Multiplication gives 10,467×0.4875=5,102.6625; the remaining 0.3375/10,467 is approximately 0.00003224. Thus CFR is approximately **0.487532**, or **48.7532%**. At the previous anchor, 9,964×0.486=4,842.504, so 4,841/9,964=0.486−1.504/9,964, approximately **0.485849**, or **48.5849%**. The increase is about **0.1683 percentage points**.

An apparent CFR above true fatality would suggest relatively poorer capture of nonfatal or milder cases. No mounted source supplies a representative expected BDBV fatality proportion for this population. For sensitivity only, assume hypothetical eventual fatality proportions of 0.30, 0.40 and 0.50, mature outcomes, and equal relative timeliness of case and death reports. The implied case/death reporting-rate ratio is then expected fatality divided by apparent CFR:

- 0.30×10,467/5,103=3,140.1/5,103. Since 5,103×0.615=3,138.345, the ratio is 0.615+1.755/5,103, approximately **0.615344**.
- 0.40×10,467/5,103=4,186.8/5,103. Since 5,103×0.820=4,184.46, the ratio is 0.820+2.34/5,103, approximately **0.820459**.
- 0.50×10,467/5,103=5,233.5/5,103=1+130.5/5,103, approximately **1.025573**.

These hypothetical scenarios are not measured fatality estimates or historical claims. They allow meaningfully lower case than death capture, but also allow the reverse. CFR alone cannot identify either absolute rate.

Recorded cases minus recorded deaths and recoveries is 10,467−5,103−2,824=**2,540**. Its fraction of cases is 2,540/10,467: 10,467×0.2427=2,540.3439, so subtract 0.3439/10,467 to get approximately **0.242667**, or **24.2667%**. At the prior anchor, 9,964−4,841−2,670=2,453, and 2,453/9,964=0.25−38/9,964, approximately **24.6186%**. The change is approximately **−0.3519 percentage points**. This aggregate residual can reflect unresolved outcomes or incomplete outcome recording; it is not an audited unresolved cohort or a count of missed deaths.

To separate timing from permanent omission, let A_m be the reported anchor, E_m eventual confirmed reports for events through the anchor, T_m true events, R_m=E_m/T_m, and a_m=A_m/E_m. Conditional on aligning the aggregate counts to event-date cohorts, A_m=a_m R_m T_m. If pi is eventual fatality in the onset cohort and q is its outcome-maturity fraction, then:

`A_deaths/A_cases = (a_deaths/a_cases) × (R_deaths/R_cases) × q × pi`.

Neither a_deaths/a_cases nor q is measured. At the chosen rate medians and equal timeliness, the implied true through-anchor death/case ratio is (5,103/10,467)×(0.430/0.580)=219,429/607,086, approximately **0.36145**. For a hand check, 607,086×0.361=219,158.046; the remaining 270.954/607,086 adds approximately 0.000446. An illustrative q=0.9 gives pi approximately 0.361446/0.9=**0.40161**. This is a compatibility check only, not an estimated delay adjustment or a prediction of future deaths. It shows how immature outcomes can coexist with the selected relative reporting rates.

Net contribution: weak conditional support for preferentially missed milder cases, but no measured permanent-loss percentage. The small new CFR movement receives a **zero percentage-point update** to the prior knots, given fatality and timing confounding. Future deaths and late reports are not reclassified as permanent losses.

### Community deaths and unsafe burials

No community-death share or unsafe-burial measure is available. The last nonempty suspected-death entry in the reference series is July 11: 91 alongside 702 confirmed deaths. The ratio is 91/702=7/54, approximately **0.129630**. It is stale, is not a community-death share, and does not establish how many true deaths will remain unconfirmed. Suspected events can have other causes or eventually be confirmed.

Unrecorded community mortality could lower death reporting substantially, but the local magnitude cannot be assessed. I make no numerical adjustment from the suspected-death ratio. The death distribution retains a low reporting tail, p05=0.270, permitting permanent loss as high as 0.730 at the corresponding upper bound. That tail is an uncertainty judgment, not an estimate of community mortality.

### Contact follow-up and suspected cases never confirmed

No contact-follow-up completion rate, unlinked-case fraction, or final classification cohort is supplied. Thus neither the share of true suspected cases never tested nor the share never confirmed can be calculated. Follow-up gaps would reduce capture, but their magnitude is unidentified.

The current suspected isolation stock divided by cumulative confirmed cases is 980/10,467. Since 10,467×0.0936=979.7112, add 0.2888/10,467 to get approximately **0.093628**, or **9.3628%**. The prior ratio is 1,008/9,964=0.1+11.6/9,964, approximately **10.1164%**. The decline is about **0.7536 percentage points**. These are stock-to-cumulative ratios, not confirmation-failure probabilities; the decline does not demonstrate improved permanent capture.

The last nonempty suspected-case and under-investigation observations are August 5: 282 and 14,673, alongside 4,053 confirmed cases. For scale, 282/4,053=0.07−1.71/4,053, approximately **0.06958**, while 14,673/4,053=3.62+1.14/4,053, approximately **3.62028**. These stale categories do not form a mutually exclusive event cohort. The suspected series can decline despite its cumulative label; the investigation ratio above one cannot be interpreted as a loss probability. Metadata endpoints stop on August 4 for these categories, but the reference CSV's August 5 entries take precedence.

Net contribution: **zero quantified update**. Pending events are not counted as permanent losses, and missing final classification sustains broad uncertainty.

### Care-seeking, access barriers, and the case/death difference

Distrust, mild presentation, abscondments, insecurity and access gaps are not measured in this bundle. No local prevalence or additive loss percentage is assigned to these mechanisms. Their potential direction is toward lower reporting, with magnitude unknown.

General surveillance reasoning provides a weak prior: less severe illness can escape recognition more readily than fatal illness, while deaths outside surveillance can also remain unconfirmed. I retain a higher death reporting median, with difference 0.580−0.430=**0.150**, or **15 percentage points**. Its size is an explicit elicitation judgment inherited from the prior, not a locally measured effect. The CFR sensitivity calculation is compatible with that ordering but does not establish it. The intervals overlap broadly; marginal distributions alone do not specify a joint probability that death capture exceeds case capture.

### Harmonization and disagreements with the reference series

The metadata introduces two relevant discrepancies since the prior: October 27 suspected isolation is **36** in a parser alternative versus **936** retained in the reference, a difference of 936−36=**900**; October 30 has a fallback death value **5,372** while the reference death cell is blank. That alternative is 5,372−5,103=**269** above the October 31 reference death anchor. It is not used to fill the blank or infer missing deaths. The October 31 fallback agrees with the reference anchors.

Older conflicts include parser alternatives of 4 cases and 2 deaths for October 1, 4, 5 and 6, versus reference pairs 8,376/4,042; 8,603/4,148; 8,665/4,178; and 8,728/4,205. October 11 has 9,065 cases in a parser alternative versus 9,066 retained. These are provenance discrepancies, not validated estimates of permanent underreporting. Their causes cannot be established from the bundle. The supersession log likewise supplies no completeness correction.

Net contribution: retain the reference CSV, do not impute blanks, and apply **zero signed rate adjustment**. Broad prior uncertainty already reflects weak data harmonization; without an identified effect on eventual capture I do not manufacture an extra loss component or independently add overlapping uncertainties.

## Combining the evidence into distributions

This is expert elicitation reassessed against new counts, not a fitted likelihood or empirically calibrated completeness model. The counts-only evidence has no independent denominator for absolute capture. I retain five reporting-rate knots per metric, rather than adding unsupported percentages for overlapping mechanisms:

| Metric | p05 | p25 | p50 | p75 | p95 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Cases | 0.160 | 0.280 | 0.430 | 0.630 | 0.830 |
| Deaths | 0.270 | 0.430 | 0.580 | 0.780 | 0.940 |

The centers encode potentially substantial omission and the weak severity-visibility prior. Lower knots allow extensive unobserved illness and community mortality; upper knots permit relatively complete capture. Quartiles express broad central uncertainty. Both central 90% widths are 0.670: 0.830−0.160=0.670 and 0.940−0.270=0.670. Equal widths are a modeling choice, not equal empirically established precision. Death reporting can approach full capture at its upper bound while still allowing large losses at its lower bound. Alternative centers within these ranges remain plausible.

For a complete distribution, define a continuous piecewise-linear quantile function through these knots, with judgment endpoints Q_cases(0)=0.050, Q_deaths(0)=0.100, and Q_cases(1)=Q_deaths(1)=1.000. These endpoints ensure positive reporting rates and do not affect requested quantiles. The only distributions estimated are these two R distributions; U and F are exact transforms before rounding.

Manual interpolation gives each five-percentile increment:

- Cases: p05–p25, (0.280−0.160)/4=0.030; p25–p50, (0.430−0.280)/5=0.030; p50–p75, (0.630−0.430)/5=0.040; p75–p95, (0.830−0.630)/4=0.050.
- Deaths: p05–p25, (0.430−0.270)/4=0.040; p25–p50, (0.580−0.430)/5=0.030; p50–p75, (0.780−0.580)/5=0.040; p75–p95, (0.940−0.780)/4=0.040.

## Manual ledger tracing every CSV quantile

For either decreasing transform, quantile sides reverse: Q_U(p)=1−Q_R(1−p) and Q_F(p)=1/Q_R(1−p). Each row below gives R, its complement, and its reciprocal; reciprocal divisions are by hand, rounded only at the final step. All R knots/interpolations are exact as elicited. Read each R column downward for its CSV row, but read the complement and reciprocal columns upward for their CSV rows.

| R percentile | Case R | Case 1−R | Case 1/R | Death R | Death 1−R | Death 1/R |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 5 | 0.160 | 0.840 | 100/16=6.25 | 0.270 | 0.730 | 100/27≈3.70 |
| 10 | 0.190 | 0.810 | 100/19≈5.26 | 0.310 | 0.690 | 100/31≈3.23 |
| 15 | 0.220 | 0.780 | 100/22≈4.55 | 0.350 | 0.650 | 100/35≈2.86 |
| 20 | 0.250 | 0.750 | 100/25=4.00 | 0.390 | 0.610 | 100/39≈2.56 |
| 25 | 0.280 | 0.720 | 100/28≈3.57 | 0.430 | 0.570 | 100/43≈2.33 |
| 30 | 0.310 | 0.690 | 100/31≈3.23 | 0.460 | 0.540 | 100/46≈2.17 |
| 35 | 0.340 | 0.660 | 100/34≈2.94 | 0.490 | 0.510 | 100/49≈2.04 |
| 40 | 0.370 | 0.630 | 100/37≈2.70 | 0.520 | 0.480 | 100/52≈1.92 |
| 45 | 0.400 | 0.600 | 100/40=2.50 | 0.550 | 0.450 | 100/55≈1.82 |
| 50 | 0.430 | 0.570 | 100/43≈2.33 | 0.580 | 0.420 | 100/58≈1.72 |
| 55 | 0.470 | 0.530 | 100/47≈2.13 | 0.620 | 0.380 | 100/62≈1.61 |
| 60 | 0.510 | 0.490 | 100/51≈1.96 | 0.660 | 0.340 | 100/66≈1.52 |
| 65 | 0.550 | 0.450 | 100/55≈1.82 | 0.700 | 0.300 | 100/70≈1.43 |
| 70 | 0.590 | 0.410 | 100/59≈1.69 | 0.740 | 0.260 | 100/74≈1.35 |
| 75 | 0.630 | 0.370 | 100/63≈1.59 | 0.780 | 0.220 | 100/78≈1.28 |
| 80 | 0.680 | 0.320 | 100/68≈1.47 | 0.820 | 0.180 | 100/82≈1.22 |
| 85 | 0.730 | 0.270 | 100/73≈1.37 | 0.860 | 0.140 | 100/86≈1.16 |
| 90 | 0.780 | 0.220 | 100/78≈1.28 | 0.900 | 0.100 | 100/90≈1.11 |
| 95 | 0.830 | 0.170 | 100/83≈1.20 | 0.940 | 0.060 | 100/94≈1.06 |

CSV mapping is lo90=p05, lo80=p10, lo70=p15, lo60=p20, lo50=p25, lo40=p30, lo30=p35, lo20=p40, lo10=p45, median=p50, hi10=p55, hi20=p60, hi30=p65, hi40=p70, hi50=p75, hi60=p80, hi70=p85, hi80=p90, hi90=p95.

Examples of hand division: 100/43=2+14/43=2.325581…→2.33; 100/58=1+42/58=1.724138…→1.72; 100/19=5+5/19=5.263158…→5.26. Thus median U is 1−0.430=0.570 for cases and 1−0.580=0.420 for deaths. Case 90% U bounds are [1−0.830,1−0.160]=[0.170,0.840], and F bounds [100/83,100/16]≈[1.20,6.25]. Death 90% U bounds are [1−0.940,1−0.270]=[0.060,0.730], and F bounds [100/94,100/27]≈[1.06,3.70]. The same reversed mapping applies to every interior bound in the ledger. Rates are written to three decimals, factors to two; rounded factors are not inverted to construct rates.

## Contextual implied corrected totals

Applying the omission factors alone to reported anchors, without adding delayed reports, gives these illustrative scaled totals:

- Cases median: 10,467/0.430=1,046,700/43. Since 24,341×43=1,046,663, the result is 24,341+37/43≈**24,341.86**. Central 90% scaled bounds are 1,046,700/83=12,610+70/83≈**12,610.84** and 1,046,700/16=**65,418.75**.
- Deaths median: 5,103/0.580=510,300/58. Since 8,798×58=510,284, the result is 8,798+16/58≈**8,798.28**. Central 90% scaled bounds are 510,300/94=5,428+68/94≈**5,428.72** and 510,300/27=**18,900**.

These are omission-only scaled anchors, not fully corrected true event-date totals. Let B_m denote future confirmations of events already occurring through the anchor. Then E_m=A_m+B_m and T_m=(A_m+B_m)/R_m. Scaling A_m alone sets B_m=0 only for this illustration, not as an estimate of actual delay. The task does not estimate B_m. Aggregate report-date counts cannot be audited against onset/death dates here; alignment with the requested event-date target is a modeling assumption. The case and death distributions are marginal and no joint corrected-total distribution is asserted.

## Manual self-check and limitations

Output is `forecasts/underreporting/2026-11-03.csv`, supported by `reasoning/2026-11-03_underreporting.md`. It has exactly **six data rows**, two metrics times three quantities. All rows use forecast_date 2026-11-03, anchor_date 2026-10-31 and country DRC. The header matches the requested five label columns and nineteen quantile columns exactly, with no horizon or days_from_anchor fields.

Manual comparison with the ledger confirms every reporting rate is in (0,1], every underreporting rate is in [0,1), and every factor is at least 1. The displayed ranges are case R 0.160–0.830, U 0.170–0.840, F 1.20–6.25; death R 0.270–0.940, U 0.060–0.730, F 1.06–3.70. All six rows are ordered lo90 ≤ lo80 ≤ … ≤ lo10 ≤ median ≤ hi10 ≤ … ≤ hi90. For each metric, all nineteen entries of U and F are the decreasing transforms of the same R distribution with quantile sides reversed, within rounding. These properties were checked by hand, without executing arithmetic code.

Every numerical CSV entry traces to the elicited knots, interpolation and transformation ledger; date and country fields trace to the runtime and reference series. Every current-outbreak figure used here traces to a repository file actually read, with metadata alternatives explicitly distinguished from the reference counts. The case/death difference is justified as a weak surveillance prior consistent with conditional CFR reasoning, not a measured local difference.

Dominant uncertainties are true fatality, outcome maturity, event-date alignment and relative timeliness, unobserved community mortality, final classifications, contact and access gaps, and source harmonization. The missing completeness denominator makes the distributions prior-driven. No pending report, pending suspected case, or death after the anchor is counted as permanent underreporting. This remains distinct from reporting delay, a four-week count forecast, regime forecasting and spillover forecasting.
