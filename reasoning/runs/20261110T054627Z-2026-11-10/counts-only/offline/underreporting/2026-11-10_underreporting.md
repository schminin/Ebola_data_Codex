DRC permanent-underreporting nowcast — issued 2026-11-10

The median estimated share of true events never reported as confirmed is 0.570 for cases (central 90% interval 0.170–0.840) and 0.420 for deaths (0.060–0.730). The corresponding factors are 2.33 (1.20–6.25) and 1.72 (1.06–3.70). Absolute completeness is not identifiable from this counts-only bundle. These are broad expert-elicited distributions, retained after reassessing the prior against the new evidence, rather than empirically measured completeness estimates.

Forecast date is 2026-11-10 and the information cutoff is 2026-11-10T06:09:12Z, as specified by the runtime contract and corroborated by run-context.json and bundle-metadata.json. The latest reference-series date on or before the cutoff with either confirmed metric is 2026-11-07. Both metrics are present on that date: the case anchor is 10,920 and the death anchor is 5,323. The same row has 2,940 recoveries and 1,010 suspected cases in isolation. No later reference-series row is present.

For each metric m, let T_m be all true BDBV events in DRC through the anchor, including events never tested, and E_m all confirmations that will ever be reported for those events. Cases are dated by symptom onset and deaths by death date. The target reporting rate is R_m=E_m/T_m; permanent underreporting is U_m=1−R_m and its factor is F_m=1/R_m. Late confirmations remain in E_m. Deaths after the anchor are outside the death target, even when illness began earlier. This is a present-state nowcast, with no +1 through +4 horizons; reporting delay is left to the separate task.

Evidence and provenance

The following files were actually read:

- data/processed/DRC_numerical_data_daily.csv: the sole reference for outbreak counts; the entire available series was read, including the November 7 anchor, October 31 comparison, and historical suspected-category observations cited below.
- data/processed/DRC_numerical_data_daily_metadata.json: provenance, November 7 fallback, component endpoints, and source disagreements. The November 7 fallback agrees with all four reference values cited above. Component confirmed-series endpoints are November 6, whereas the combined reference series includes November 7. The top-level checked_at is July 17 and is not a reliable publication timestamp for later observations.
- data/processed/outdated_INSP_reports.csv: a supersession log whose latest listed supersession is October 4. It supplies no independent completeness denominator.
- reasoning/2026-11-03_underreporting.md and prior_forecasts/underreporting/2026-11-03.csv: the newest mounted prior reasoning and forecast, discovered by listing the specified directories. They supply prior judgments and a description of the earlier data state, not independent ascertainment evidence. Earlier files mentioned inside that reasoning were not mounted and are not claimed as files read in this run.
- run-context.json and bundle-metadata.json: the forecast date, frozen issue/availability time, offline mode, and counts-only data setting.

File discovery found only the processed DRC series, metadata and supersession log, plus Uganda numerical files under data/. No narrative epidemiological summaries or direct completeness studies are mounted. Uganda files were not used. All observation dates used precede the cutoff. Original publication timestamps cannot be independently audited here; eligibility relies on the supplied frozen-availability contract, corroborated by the runtime files. No external sources were retrieved. No operational biological or clinical material was used.

All calculations and numerical checks were performed by hand. Tools were used for directory/file discovery, reading, directory creation, and literal writing only; no script or code calculated a forecast value or an intermediate quantity. No same-date output existed, so no version suffix was required.

Comparison with the mounted prior

The November 3 forecast used an October 31 anchor of 10,467 cases and 5,103 deaths. Those observations remain unchanged in the current reference series. The anchor increments are 10,920−10,467=453 cases and 5,323−5,103=220 deaths. Their ratio is 220/453: 453×0.486=220.158, so 0.486−0.158/453≈0.48565. This is a ratio of report increments, not a cohort fatality estimate. It can mix new events and late confirmations.

The prior reporting-rate medians were 0.430 and 0.580, with central 90% intervals [0.160,0.830] and [0.270,0.940]. Neither a true-event denominator nor an eventual-confirmation cohort is now available to score these completeness estimates. The additional confirmed reports therefore neither validate nor refute the previous permanent-loss estimates. In particular, the observed increments should not be compared with the prior's omission-only scaled totals as if those totals predicted new reports.

There is one informative change to the historical data state: the prior reasoning describes the October 30 death cell as blank, while the current reference series supplies 5,058. The current metadata retains that figure over a parser alternative of 5,372. The difference is 5,372−5,058=314. This shows why a missing cell or conflicting extraction cannot itself be called permanent underreporting; it does not quantify individual-event reporting delay either. A new November 6 discrepancy is documented below.

I update the anchor, CFR, outcome residual, suspected-stock comparison, provenance assessment, and contextual totals. I retain all reporting-rate knots and uncertainty widths: the numerical update to each knot is zero. This judgment follows from near-unchanged aggregate diagnostics and the continued absence of independent ascertainment evidence, not an assumption that surveillance performance must be constant. No additional precision is claimed merely because cumulative counts increased.

Fatality signal and timing — hand calculations

The apparent confirmed CFR is 5,323/10,920. Since 10,920×0.4875=5,323.5, subtract 0.5/10,920≈0.00004579 to obtain 0.48745421, or approximately 48.7454%. At the prior anchor, 10,467×0.4875=5,102.6625, leaving 0.3375/10,467≈0.00003224; thus 5,103/10,467≈0.48753224, or 48.7532%. The change is approximately 48.7454−48.7532=−0.0078 percentage points.

If apparent fatality exceeds representative true fatality, preferential omission of nonfatal or milder cases is one possible explanation. No mounted source supplies a representative expected BDBV fatality proportion for this population. I therefore use hypothetical eventual fatality values 0.30, 0.40 and 0.50 only as sensitivity assumptions, not as observed outbreak figures or claims about historical fatality. Under mature outcomes and equal relative report timeliness, implied case/death reporting-rate ratios are:

- 0.30×10,920/5,323=3,276/5,323. Since 5,323×0.615=3,273.645, the remaining 2.355/5,323 gives approximately 0.61544.
- 0.40×10,920/5,323=4,368/5,323. Since 5,323×0.820=4,364.86, the remaining 3.14/5,323 gives approximately 0.82059.
- 0.50×10,920/5,323=5,460/5,323=1+137/5,323≈1.02574.

These scenarios permit materially lower case capture, but also similar or slightly higher case capture. None identifies either absolute reporting rate. The observed CFR should not be labelled definitively elevated without a suitable population fatality benchmark.

Recorded cases less deaths and recoveries are 10,920−5,323−2,940=2,657. The fraction is 2,657/10,920: 10,920×0.2433=2,656.836, leaving 0.164/10,920≈0.00001502, for approximately 24.3315%. At the prior anchor, 10,467−5,103−2,824=2,540; 10,467×0.2427=2,540.3439, so 2,540/10,467≈0.242667, or 24.2667%. The residual fraction increased about 0.0648 percentage points. This is an aggregate recording residual, not an audited unresolved cohort or a count of missed deaths. It could include incomplete recovery recording as well as immature outcomes.

For timing clarity, let A_m be the reported anchor and a_m=A_m/E_m, conditional on aligning aggregate counts to the requested event-date population. Then A_m=a_m R_m T_m. If pi denotes eventual fatality for the onset cohort and q the fraction of those eventual fatal outcomes occurring by the anchor, a conceptual identity is:

`A_deaths/A_cases = (a_deaths/a_cases) × (R_deaths/R_cases) × q × pi`.

Neither q nor relative timeliness is measured. At the chosen rate medians and equal timeliness, the implied through-anchor true death/case ratio is (5,323/10,920)×(0.430/0.580)=228,889/633,360≈0.36139. Hand check: 633,360×0.3614=228,896.304, so subtract 7.304/633,360≈0.00001153. With an illustrative q=0.9, implied eventual fatality is about 0.36138847/0.9≈0.40154. This is a compatibility illustration, not a fitted fatality value, delay adjustment, or future-death prediction.

Net contribution: weak conditional support for relatively poorer case capture, but no identifiable percentage of permanent omission. The nearly unchanged CFR and residual receive a zero percentage-point update to the prior knots. Future deaths and reports still pending are not counted as permanent losses.

Other ascertainment signals and their weight

Community-death share and unsafe burials: neither is measured in the mounted data. The last nonempty suspected-death observation is July 11, with 91 suspected deaths and 702 confirmed deaths. For scale only, 91/702=7/54≈0.12963. It is stale and is neither a community-death share nor a proportion of true deaths never confirmed. Suspected events can be reclassified or later confirmed. Unobserved community mortality could lower death reporting substantially, but its magnitude is unknown. This signal produces zero quantified update; the elicited death p05 reporting rate of 0.270 allows permanent loss of 1−0.270=0.730 at the opposite 90% bound. That bound is an uncertainty judgment, not a measured community-death effect.

Contact-follow-up gaps: no follow-up completion rate, unlinked-case share, or final-classification cohort is supplied. Gaps would tend to lower capture, but their prevalence and magnitude cannot be assessed. No percentage is imputed; the update is zero and the uncertainty remains broad.

Suspected cases never tested or never confirmed: the available stocks do not identify those probabilities. The November 7 suspected isolation stock relative to cumulative confirmed cases is 1,010/10,920. Since 10,920×0.0925=1,010.1, subtract 0.1/10,920 to obtain approximately 0.092491, or 9.2491%. The October 31 ratio is 980/10,467: 10,467×0.0936=979.7112, so add 0.2888/10,467 to obtain approximately 9.3628%. The decline is about 0.1137 percentage points. Stock divided by cumulative reports is not a confirmation-failure probability; the change has no identified signed effect on permanent capture.

The last nonempty suspected-case and under-investigation entries are August 5: 282 and 14,673, alongside 4,053 confirmed cases. Hand scale checks are 282/4,053=0.07−1.71/4,053≈0.06958 and 14,673/4,053=3.62+1.14/4,053≈3.62028. These stale fields do not establish mutually exclusive cohorts. The series labelled cumulative suspected cases can decline, and the investigation-to-confirmed ratio above one cannot be treated as a loss probability. Metadata component endpoints stop on August 4 with 270 and 13,393, while the reference CSV includes the August 5 values; the reference takes precedence. Pending suspected reports are assigned no permanent-loss increment. Final classification is unavailable, so the size of permanent loss remains unidentified.

Care-seeking and access: distrust, mild presentation, abscondments, insecurity and access gaps have no local measurement in this bundle. Their possible direction is toward lower reporting, but no local percentage or observed prevalence is asserted. General population-surveillance reasoning suggests that less severe illness may escape recognition more readily than fatal illness, while deaths outside surveillance can also remain unconfirmed. This weak prior supports a higher death reporting median. The chosen difference is 0.580−0.430=0.150, or 15 percentage points, inherited as an explicit elicitation judgment. Its size is not measured locally; the CFR sensitivity is compatible with it but cannot establish it. These mechanisms overlap, so no additive penalties are applied. The wide marginal intervals overlap, and no joint probability that death reporting exceeds case reporting is claimed.

Harmonization: the new November 6 metadata comparison has parser alternatives of 10,879 cases and 2,935 recoveries versus reference values 10,878 and 2,919. Differences are 1 and 16 respectively. The November 7 fallback agrees with the reference anchors. October 30's 5,372 parser deaths versus 5,058 reference deaths, and October 27's 36 parser suspected isolation cases versus 936 reference cases (936−36=900), illustrate source conflict. An older October 1 parser pair of 4 cases/2 deaths disagrees with reference 8,376/4,042. These are provenance disagreements, not estimates of unobserved disease. The reference CSV is retained throughout; no alternate value is substituted or interpreted as missing events. Their effect on permanent capture has no identified direction or size, so the signed rate adjustment is zero. The supersession log supplies no quantitative ascertainment correction.

Combining the evidence into one distribution per metric

The counts-only signals constrain relative plausibility more than absolute completeness. I use the mounted prior as an elicited starting distribution, reassess it using the calculations above, and retain it because no new observation identifies a permanent-capture shift. This is not a fitted likelihood or a calibrated statistical posterior. The judgment knots for the reporting rate R are:

| Metric | p05 | p25 | p50 | p75 | p95 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Cases | 0.160 | 0.280 | 0.430 | 0.630 | 0.830 |
| Deaths | 0.270 | 0.430 | 0.580 | 0.780 | 0.940 |

The centers encode potentially substantial omission and the weak visibility difference described above. The lower knots allow extensive missed illness and community mortality; the upper knots allow relatively complete reporting. The quartiles represent broad central uncertainty. The numerical knot choices are expert judgments inherited from the prior, not derived from the confirmed count denominator. Equal central 90% widths, 0.830−0.160=0.670 and 0.940−0.270=0.670, are a modeling choice, not evidence of equal empirical precision. Alternative centers within these broad ranges remain plausible.

Define each full distribution by a continuous, piecewise-linear quantile function through those knots, with judgment endpoints Q_cases(0)=0.050, Q_deaths(0)=0.100 and Q_cases(1)=Q_deaths(1)=1.000. These endpoints ensure positive rates throughout the support and do not affect requested quantiles. Only R is elicited. U and F are deterministic decreasing transforms of that same R distribution.

Manual interpolation gives the increment for each five-percentile step:

- Cases p05–p25: (0.280−0.160)/4=0.030; p25–p50: (0.430−0.280)/5=0.030; p50–p75: (0.630−0.430)/5=0.040; p75–p95: (0.830−0.630)/4=0.050.
- Deaths p05–p25: (0.430−0.270)/4=0.040; p25–p50: (0.580−0.430)/5=0.030; p50–p75: (0.780−0.580)/5=0.040; p75–p95: (0.940−0.780)/4=0.040.

Manual ledger for every CSV quantile

For either decreasing transform, quantile sides reverse: Q_U(p)=1−Q_R(1−p) and Q_F(p)=1/Q_R(1−p). Each row below gives one reporting quantile and its hand-calculated complement and reciprocal. Read R downwards for its CSV row; read the U and F columns upwards for their respective CSV rows. Rates are exact to the elicited precision; reciprocals are rounded only at the final step.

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

CSV mapping: lo90=p05, lo80=p10, lo70=p15, lo60=p20, lo50=p25, lo40=p30, lo30=p35, lo20=p40, lo10=p45, median=p50, hi10=p55, hi20=p60, hi30=p65, hi40=p70, hi50=p75, hi60=p80, hi70=p85, hi80=p90, hi90=p95. Thus every requested central interval comes from its specified equal-tail percentiles.

Examples of hand division are 100/43=2+14/43=2.325581…→2.33; 100/58=1+42/58=1.724138…→1.72; and 100/19=5+5/19=5.263158…→5.26. Median U is 1−0.430=0.570 for cases and 1−0.580=0.420 for deaths. Case 90% U is [1−0.830,1−0.160]=[0.170,0.840]; F is [100/83,100/16]≈[1.20,6.25]. Death 90% U is [1−0.940,1−0.270]=[0.060,0.730]; F is [100/94,100/27]≈[1.06,3.70]. The ledger applies the same reversed mapping to every interior bound. Rates are written to three decimals and factors to two; rounded factors are never inverted to generate reporting rates.

Contextual totals and the separation from delay

Applying omission factors alone to the observed anchors gives the following illustrative scaled totals, using exact R rather than rounded F:

- Cases median: 10,920/0.430=1,092,000/43. Since 25,395×43=1,091,985, the result is 25,395+15/43≈25,395.35. The central 90% scaled limits are 1,092,000/83=13,156+52/83≈13,156.63 and 1,092,000/16=68,250.
- Deaths median: 5,323/0.580=532,300/58. Since 9,177×58=532,266, the result is 9,177+34/58≈9,177.59. The central 90% scaled limits are 532,300/94=5,662+72/94≈5,662.77 and 532,300/27=19,714+22/27≈19,714.81.

These are omission-only scaled anchors, not fully corrected true event-date totals. If B_m is future confirmations of events occurring through the anchor, E_m=A_m+B_m and T_m=(A_m+B_m)/R_m. Scaling A_m alone sets B_m=0 only for illustration; it is not an estimate that no reports are pending. B_m is not estimated in this task. Aggregate report-date totals cannot be independently aligned to onset/death dates here; that alignment remains an assumption and uncertainty. The two rate distributions are marginal, and no joint distribution of corrected case/death totals is asserted.

Manual self-check

Output paths are forecasts/underreporting/2026-11-10.csv and reasoning/2026-11-10_underreporting.md. The CSV has exactly six data rows: two metrics times three quantities. Each row uses forecast_date 2026-11-10, anchor_date 2026-11-07 and country DRC. The header matches the requested five label columns and nineteen quantile columns exactly, without horizon or days_from_anchor columns.

Every displayed reporting rate is in (0,1], every underreporting rate is in [0,1), and every factor is at least 1. Displayed ranges are case R 0.160–0.830, U 0.170–0.840, F 1.20–6.25; death R 0.270–0.940, U 0.060–0.730, F 1.06–3.70. All six rows are ordered lo90 ≤ lo80 ≤ … ≤ lo10 ≤ median ≤ hi10 ≤ … ≤ hi90. For each metric, all nineteen U and F entries are the decreasing transforms of the same R distribution with sides reversed, within final rounding. The interpolation and ledger trace every numerical CSV entry; runtime and reference-series evidence trace the labels. All these checks were performed manually.

Every current-outbreak figure in this reasoning traces to a repository file actually read, with metadata alternatives distinguished from reference observations. The case/death difference rests on the stated weak surveillance prior and conditional CFR compatibility, not a measured local completeness contrast. Main uncertainties are absent true-event denominators, true fatality, outcome maturity, relative timeliness and event-date alignment, unobserved community mortality, final classifications, contact and access gaps, and source harmonization. The missing measurements justify broad uncertainty and retention of the prior, without treating pending reports as permanent losses. This nowcast is distinct from reporting delay and from forecasts of four-week counts, regimes, or spillover.
