# DRC underreporting nowcast, issued 2026-10-20

The estimated share of true events never reported as confirmed has median 0.570 for cases (central 90% interval 0.170–0.840) and 0.420 for deaths (0.060–0.730). Underreporting factors are respectively 2.33 (1.20–6.25) and 1.72 (1.06–3.70). These are subjective distributions retained after reassessing the mounted prior against the new observations. Counts alone do not identify absolute ascertainment; the estimates remain dominated by prior judgments, with wide uncertainty.

This is a present-state nowcast for events through anchor_date 2026-10-18: cases by symptom onset, deaths by date of death, in DRC only. The denominator includes true events whether or not ever tested. The numerator includes all eventual confirmed reports of those events, including reports arriving after the anchor. Pending reports are not permanent omissions. Deaths occurring after the anchor are outside this death target. There are no future horizons, and reporting delay is left to the separate late-reporting task.

## Files read, cutoff, and anchor

- `run-context.json` specifies forecast_date 2026-10-20 and issue_time_utc 2026-10-20T00:35:36Z, an offline counts-only bundle and this underreporting task. `bundle-metadata.json` gives the same frozen availability time. These agree with the runtime contract in the request.
- `data/processed/DRC_numerical_data_daily.csv` is the sole reference for all surveillance counts used in calculations. Its latest populated confirmed row is October 18: 9,552 cumulative confirmed cases and 4,602 cumulative confirmed deaths. These are the two anchors. The same row has 2,550 reported recoveries and 937 suspected cases in isolation. No later confirmed observation is present.
- `data/processed/DRC_numerical_data_daily_metadata.json` was read for provenance and disagreements, including its October fallback records and reconciliation entries. The October 18 fallback agrees with the reference anchor. Subsidiary confirmed-series endpoints stop at October 16; the combined reference series includes later fallback observations. Its top-level checked_at is July 17, so that field cannot independently establish October publication times.
- `data/processed/outdated_INSP_reports.csv` records source supersessions, the latest being an October 4 replacement of an October 1 report. It gives no validated revision magnitude.
- `reasoning/2026-10-13_underreporting.md` and `prior_forecasts/underreporting/2026-10-13.csv` are the latest mounted prior reasoning and forecast discovered. They are prior judgments, not independent ascertainment data. Earlier files mentioned inside that reasoning were not mounted or used as separately verified evidence here.

Directory discovery under data found only the DRC numerical series, metadata, supersession log, and other-country numerical files. No DRC narrative surveillance summary or ascertainment study is mounted. Other-country data were not used. Original source publication timestamps are not independently recoverable from this bundle; cutoff eligibility relies on the supplied frozen-availability contract and the dated records, all at or before the issue time. No internet or operational biological or clinical material was retrieved or used.

All estimates and intermediate arithmetic below were calculated by hand. Tools only listed, searched, read, and wrote literal files; no script, calculator, or code computed forecast values, intermediate quantities, or numerical validation. No same-date output existed, so no rerun suffix was needed.

## New evidence and ascertainment signals

### Confirmed CFR and outcome timing

The apparent confirmed CFR is 4,602 / 9,552. Hand division: 9,552 × 0.480 = 4,584.96, leaving 17.04; 17.04 / 9,552 is approximately 0.001784. Thus CFR is approximately 0.481784, or 48.1784%. At the mounted prior's October 10 anchor, today's reference series still has 8,978 cases and 4,336 deaths. Since 8,978 × 0.483 = 4,336.374, its CFR is 0.483 − 0.374/8,978, approximately 0.482958, or 48.2958%. The new difference is about 48.1784 − 48.2958 = −0.1174 percentage points. This is a small shift in an aggregate reporting ratio, not evidence of a material change in permanent completeness.

An apparent CFR elevated relative to the true fatality proportion could indicate missed milder cases. However, no permitted source provides a representative population BDBV fatality benchmark for this outbreak. Hypothetical eventual fatality proportions of 0.30, 0.40, and 0.50 give the following sensitivity calculations under mature outcomes and equal relative reporting timeliness:

- Case/death reporting-rate ratio = 0.30 / 0.481784 = 2,865.6 / 4,602, approximately 0.623.
- At 0.40, the ratio = 3,820.8 / 4,602, approximately 0.830.
- At 0.50, the ratio = 4,776 / 4,602, approximately 1.038.

These assumed proportions are sensitivity scenarios, not historical claims, observed outbreak values, or fitted parameters. Their different implications show why CFR cannot identify either absolute reporting rate or even the direction of their difference without additional assumptions.

Outcome maturity is also uncertain. The aggregate residual is 9,552 − 4,602 − 2,550 = 2,400; 2,400/9,552 is approximately 0.251256, or 25.126%. Check: one quarter of 9,552 is 2,388, leaving 12; 12/9,552 is approximately 0.001256. This residual can reflect unresolved outcomes or incomplete outcome recording. It is not a verified cohort of unresolved cases and is not an estimate of missing deaths. Later deaths among recent cases must not be inserted into the through-anchor death denominator, and late reports about earlier deaths are not permanent omissions.

To keep these mechanisms explicit, let A_m be the reported anchor, E_m eventual confirmed reports of events through the anchor, T_m true events, R_m = E_m/T_m, and a_m = A_m/E_m. Then A_m = a_m R_m T_m. If T_deaths/T_cases = q × pi, with pi the eventual fatality proportion for the onset cohort and q its outcome-maturity fraction, then:

`A_deaths/A_cases = (a_deaths/a_cases) × (R_deaths/R_cases) × q × pi`.

Neither relative reporting timeliness nor outcome maturity is measured here. At the selected reporting medians and equal timeliness, the implied to-date true death/case ratio is 0.481784 × 0.430/0.580, approximately 0.3572. An illustrative q = 0.9 would imply pi approximately 0.3572/0.9 = 0.3969. This checks compatibility only; q is not estimated, and no timing correction is included in the CSV.

Net assessment: CFR provides conditional support for considering missed milder cases, but no identified permanent-loss magnitude. The new near-stability receives a zero percentage-point update to the prior reporting-rate knots. It does not justify narrowing uncertainty.

### Community deaths and unsafe burials

There is no community-death share, burial measure, or relevant denominator in the mounted data. The last nonempty suspected-death observation in the reference series is July 11: 91 alongside 702 confirmed deaths. Its ratio is 91/702 = 7/54, approximately 0.129630 or 12.963%. It is stale and is not a community-death fraction. Suspected events can include other causes or events eventually confirmed; this ratio cannot be added as a permanent death-loss rate.

Unseen community deaths would reduce death completeness, but their local frequency and any unsafe-burial pattern cannot be assessed. No measured numerical adjustment is possible. This absence supports retaining a broad death-reporting lower tail rather than assuming nearly complete death capture.

### Contact follow-up and suspected cases never confirmed

No contact-follow-up completion measure, unlinked-case fraction, or final classification cohort establishes the fraction of true cases never tested or never confirmed. These mechanisms could lower eventual case completeness; their magnitude is unidentified.

The current suspected isolation stock relative to cumulative confirmed cases is 937/9,552, approximately 0.098095 or 9.810%. For hand division, 9,552 × 0.098 = 936.096, leaving 0.904, which contributes approximately 0.000095. At the prior anchor it was 945/8,978, approximately 0.105257 or 10.526%; the ratio fell by approximately 0.716 percentage points. These are stock-to-cumulative ratios, not loss probabilities. The declining ratio does not establish improving permanent capture: suspected events may be non-BDBV or may still be confirmed.

The last nonempty suspected-case and investigation observations in the reference series are August 5: 282 and 14,673, alongside 4,053 confirmed cases. Their ratios are 282/4,053, approximately 0.069578, and 14,673/4,053, approximately 3.620281. The latter exceeds one, and the columns do not define mutually exclusive cumulative cohorts. Suspected counts sometimes decline despite the cumulative label. Metadata endpoints for these categories stop at August 4, while the reference CSV has August 5 values; calculations follow the CSV. Neither stale category nor pending isolation stock identifies permanent omission.

Net assessment: no numerical update from these proxies. Missing final-classification and contact data sustain broad uncertainty. No suspected stock is converted into a true-case or never-reported count.

### Care-seeking and access barriers; cases versus deaths

The repository does not quantify distrust, mild presentation, abscondments, insecurity, access gaps, or care-seeking in the current outbreak. These remain plausible surveillance mechanisms rather than documented local findings. General epidemiological knowledge provides a weak visibility prior: less severe and nonfatal illness may be missed more often than fatal illness, although deaths outside surveillance can also escape confirmation entirely.

This is the basis for a lower median reporting rate for cases than deaths. The retained difference is 0.580 − 0.430 = 0.150, or 15 percentage points. That magnitude is an elicited judgment from the reassessed prior, not an effect size measured in these data. The wide overlapping marginal intervals allow considerable uncertainty about the difference. No joint distribution or probability that death completeness exceeds case completeness is estimated. No measured access signal supports a new signed adjustment.

### Count changes, harmonization, and comparison with the mounted forecast

Relative to October 10, the October 18 reference anchors increase by 9,552 − 8,978 = 574 cases and 4,602 − 4,336 = 266 deaths. Relative increases are 574/8,978, approximately 6.39%, and 266/4,336, approximately 6.13%. The increment ratio is 266/574 = 133/287 = 19/41, approximately 46.34%; it is not a cohort CFR. These increments mix new events and possibly reports of earlier events, without event-date allocation. They cannot be classified as permanently missed events or used to validate the prior reporting rates.

A newly dated metadata disagreement on October 11 gives an alternative case value of 9,065 versus the retained reference 9,066, a difference of one. This small discrepancy does not establish a direction of permanent ascertainment change. Other October conflicts record parser alternatives of 4 cases and 2 deaths on October 1, 4, 5, and 6, versus reference cumulative values of 8,376/4,042, 8,603/4,148, 8,665/4,178, and 8,728/4,205 respectively. October 7 and 8 fallback entries also show 4/2 while the reference confirmed fields are blank. These alternatives are disclosed only as discrepancies; their cause and interpretation are not established. Blanks are not filled or counted as permanent omissions. All numerical inference uses the reference CSV.

The October 13 mounted forecast used October 10 anchors of 8,978 cases and 4,336 deaths, still consistent with today's series. It assigned reporting-rate medians 0.430 and 0.580, with 90% intervals [0.160, 0.830] and [0.270, 0.940]. The new counts preserve approximately the same apparent CFR, and there is still no independent true-event denominator or ascertainment measurement. Thus the prior cannot be scored against observed reporting completeness. Neither its accuracy nor improvement in surveillance can be claimed from the additional confirmed reports.

I change the anchor, diagnostics, contextual scaled totals, and source-disagreement discussion. I retain the completeness distributions after reassessment. The zero numerical update reflects non-identification of permanent loss by the new evidence, not a claim that the underlying mechanisms have no effect or that their rates are known to be stable.

## Combining the evidence into one distribution per metric

This is explicit expert elicitation, not a fitted likelihood model or an additive sum of unmeasured mechanisms. The visibility prior sets the case/death ordering of medians; the lack of direct ascertainment data, unknown true fatality, outcome timing, possible unseen mortality, and source inconsistencies set wide uncertainty. I do not assign separate percentages to overlapping mechanisms and then double-count their effects.

The retained judgment knots for reporting rate R are:

| Metric | p05 | p25 | p50 | p75 | p95 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Cases | 0.160 | 0.280 | 0.430 | 0.630 | 0.830 |
| Deaths | 0.270 | 0.430 | 0.580 | 0.780 | 0.940 |

Every knot is a prior judgment, not a measured estimate. The low tails admit extensive permanent omission; upper tails admit relatively complete ascertainment. For deaths, the upper tail allows near-complete reporting, while the lower tail leaves substantial room for unrecorded community mortality. Both 90% interval widths are 0.670: 0.830−0.160 and 0.940−0.270. Exact centers and tails are weakly identified; other centers inside these broad ranges remain plausible.

Define a continuous reporting-rate distribution by a piecewise-linear quantile function through these knots. Complete its support with Q_cases(0)=0.050, Q_deaths(0)=0.100, and Q_cases(1)=Q_deaths(1)=1.000. These judgment endpoints ensure positive reporting rates and do not alter requested quantiles. Define underreporting rate U=1−R and factor F=1/R from this same R for each metric.

Hand interpolation increments for each five-percentile step are:

- Cases, p05–p25: (0.280−0.160)/4=0.030; p25–p50: (0.430−0.280)/5=0.030; p50–p75: (0.630−0.430)/5=0.040; p75–p95: (0.830−0.630)/4=0.050.
- Deaths, p05–p25: (0.430−0.270)/4=0.040; p25–p50: (0.580−0.430)/5=0.030; p50–p75: (0.780−0.580)/5=0.040; p75–p95: (0.940−0.780)/4=0.040.

## Hand transformation ledger for every CSV value

Both transforms decrease with R, so Q_U(p)=1−Q_R(1−p) and Q_F(p)=1/Q_R(1−p). The table lists exact elicited or interpolated R, its subtraction from one, and its reciprocal rounded to two decimal places. For R=n/100, the reciprocal is 100/n; for example 1/0.190=100/19=5.263157... rounds to 5.26, and 1/0.580=100/58=50/29=1.724137... rounds to 1.72. All reciprocals below were checked by hand division in this way.

| R percentile | Case R | Case 1−R | Case 1/R | Death R | Death 1−R | Death 1/R |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 5 | 0.160 | 0.840 | 6.25 | 0.270 | 0.730 | 3.70 |
| 10 | 0.190 | 0.810 | 5.26 | 0.310 | 0.690 | 3.23 |
| 15 | 0.220 | 0.780 | 4.55 | 0.350 | 0.650 | 2.86 |
| 20 | 0.250 | 0.750 | 4.00 | 0.390 | 0.610 | 2.56 |
| 25 | 0.280 | 0.720 | 3.57 | 0.430 | 0.570 | 2.33 |
| 30 | 0.310 | 0.690 | 3.23 | 0.460 | 0.540 | 2.17 |
| 35 | 0.340 | 0.660 | 2.94 | 0.490 | 0.510 | 2.04 |
| 40 | 0.370 | 0.630 | 2.70 | 0.520 | 0.480 | 1.92 |
| 45 | 0.400 | 0.600 | 2.50 | 0.550 | 0.450 | 1.82 |
| 50 | 0.430 | 0.570 | 2.33 | 0.580 | 0.420 | 1.72 |
| 55 | 0.470 | 0.530 | 2.13 | 0.620 | 0.380 | 1.61 |
| 60 | 0.510 | 0.490 | 1.96 | 0.660 | 0.340 | 1.52 |
| 65 | 0.550 | 0.450 | 1.82 | 0.700 | 0.300 | 1.43 |
| 70 | 0.590 | 0.410 | 1.69 | 0.740 | 0.260 | 1.35 |
| 75 | 0.630 | 0.370 | 1.59 | 0.780 | 0.220 | 1.28 |
| 80 | 0.680 | 0.320 | 1.47 | 0.820 | 0.180 | 1.22 |
| 85 | 0.730 | 0.270 | 1.37 | 0.860 | 0.140 | 1.16 |
| 90 | 0.780 | 0.220 | 1.28 | 0.900 | 0.100 | 1.11 |
| 95 | 0.830 | 0.170 | 1.20 | 0.940 | 0.060 | 1.06 |

Read each R column top to bottom for its CSV row. Read each 1−R and 1/R column bottom to top for its transformed CSV row because quantile sides reverse. The ordered CSV columns map to percentiles as follows: lo90=p05, lo80=p10, lo70=p15, lo60=p20, lo50=p25, lo40=p30, lo30=p35, lo20=p40, lo10=p45, median=p50, hi10=p55, hi20=p60, hi30=p65, hi40=p70, hi50=p75, hi60=p80, hi70=p85, hi80=p90, hi90=p95. This ledger specifies every bound without independently estimating transformed quantities.

Explicit checks: case median U=1−0.430=0.570 and F=100/43=2.325581... → 2.33. Case U 90% bounds are 1−0.830=0.170 and 1−0.160=0.840; F bounds are 100/83=1.204819... → 1.20 and 100/16=6.25. Death median U=1−0.580=0.420 and F=50/29 → 1.72. Death U bounds are 1−0.940=0.060 and 1−0.270=0.730; F bounds are 50/47=1.063830... → 1.06 and 100/27=3.703704... → 3.70. Interior examples: case F lo40=100/59=1.694915... → 1.69; death F hi40=100/46=2.173913... → 2.17, and death U hi40=1−0.460=0.540. Rates are printed to three decimals and factors to two; transformations use the exact R values before rounding factors.

## Implied totals for context only

Scaling reported anchors by permanent-omission factors alone, with no delay correction, gives these hand calculations:

- Cases: median 9,552/0.430=955,200/43=22,213 + 41/43, approximately 22,213.95. Central 90% scaled range: 955,200/83=11,508 + 36/83, approximately 11,508.43, to 955,200/16=59,700.
- Deaths: median 4,602/0.580=460,200/58=7,934 + 28/58, approximately 7,934.48. Central 90% scaled range: 460,200/94=4,895 + 70/94, approximately 4,895.74, to 460,200/27=17,044 + 12/27, approximately 17,044.44.

These are illustrative scaled anchors, not fully corrected estimates of true through-anchor totals. If B_m denotes future confirmations of events already occurring through the anchor, the relevant numerator is E_m=A_m+B_m and T_m=(A_m+B_m)/R_m. This task does not estimate B_m. Scaling A_m alone sets B_m=0 for context; it must not be read as a finding that there is no reporting delay. Event dates cannot be audited from aggregate report-date counts, so assigning these distributions to the requested event-date target is a modeling assumption.

## Manual self-check

Outputs are `forecasts/underreporting/2026-10-20.csv` and `reasoning/2026-10-20_underreporting.md`. There are six data rows: two metrics times three quantities. Every row uses forecast_date 2026-10-20, anchor_date 2026-10-18, and country DRC. The header matches the requested five label fields plus nineteen quantile fields exactly; no horizon or days_from_anchor field is present.

Manual comparison with the ledger confirms every reporting-rate entry is in (0,1], every underreporting-rate entry is in [0,1), and every factor is at least one. Reporting-rate ranges are 0.160–0.830 for cases and 0.270–0.940 for deaths; underreporting-rate ranges are 0.170–0.840 and 0.060–0.730; factor ranges are 1.20–6.25 and 1.06–3.70. Every row is ascending in the exact order lo90 through lo10, median, hi10 through hi90. Each metric's medians and every bound are the same R distribution under the specified decreasing transforms, within rounding; the reversal in the ledger checks every interior quantile as well as the endpoints.

All numeric CSV values trace to the explicit judgment knots, hand interpolation, and transformation ledger. Every current-outbreak observation used here traces to an in-repository file actually read, with reference-series counts distinguished from metadata alternatives. The case/death differential is an explicit general visibility judgment, not a measured local differential. Missing community-death, contact, access, final-classification, true-denominator, and expected-fatality data are the dominant limitations. The new evidence does not identify a reason to change or narrow the prior completeness distributions. This output estimates permanent omission through the anchor, separately from late reporting, and is not a forecast of future counts, regime, or spillover.
