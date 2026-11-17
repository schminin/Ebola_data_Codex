DRC permanent-underreporting nowcast, issued 2026-11-17

The estimated median share of true events never reported as confirmed is 0.570 for cases (central 90% interval 0.170–0.840) and 0.420 for deaths (0.060–0.730). Corresponding factors are 2.33 (1.20–6.25) and 1.72 (1.06–3.70). These are broad expert-elicited distributions: absolute completeness is not identifiable from the mounted counts-only evidence. Reassessment against this week's observations supports retaining the prior distributions, without narrowing their uncertainty.

Scope, anchor, and evidence

Forecast date is 2026-11-17; the shared information cutoff is 2026-11-17T00:37:04Z. These come from the supplied runtime contract and are corroborated by run-context.json and bundle-metadata.json. The latest reference-series date with either confirmed metric is 2026-11-14. Both are present: 11,376 confirmed cases and 5,568 confirmed deaths. That row also records 3,083 recoveries and 1,681 suspected cases in isolation. There is no subsequent reference-series row. Both metric anchors therefore use November 14, rather than extending the counts to the issue date.

For metric m, T_m is all true BDBV events in DRC through the anchor and E_m is the number of those events ever reported as confirmed, including confirmations arriving after the anchor. Cases are dated by symptom onset and deaths by date of death, including events never tested. Define R_m=E_m/T_m, U_m=1−R_m, and F_m=1/R_m. Later confirmations remain in E_m; deaths occurring after the anchor are outside the death target. There are no forecast horizons. Aggregate reports cannot independently establish the requested event-date alignment, which remains a limitation.

Files actually read, with their roles:

- data/processed/DRC_numerical_data_daily.csv: sole reference for all adopted outbreak counts; the available series was read, including the latest November 14 row, November 7 comparison, and historical suspected-category entries below.
- data/processed/DRC_numerical_data_daily_metadata.json: component endpoints, latest fallback and source disagreements. Confirmed component endpoints agree with the November 14 reference anchors. The top-level checked_at is July 17 and cannot establish publication times for later observations. The latest fallback has no replacement values.
- data/processed/outdated_INSP_reports.csv: supersession log, with latest listed supersession October 4; no independent completeness denominator.
- reasoning/2026-11-10_underreporting.md and prior_forecasts/underreporting/2026-11-10.csv: newest mounted reasoning and forecast discovered in the specified directories. They provide previous judgments and their rationale, not independent ascertainment observations. Earlier files mentioned within that reasoning were not mounted and are not claimed as read.
- run-context.json and bundle-metadata.json: current forecast date, issue/availability time, offline execution and counts-only setting.

Discovery under data/ found the DRC numerical files and Uganda numerical files, with no narrative epidemiological summaries, community mortality survey, or direct reporting-completeness study. Uganda files were not used. All used observation dates precede the cutoff. Individual original publication timestamps cannot be independently verified from this bundle; eligibility rests on the frozen-availability contract. No internet or operational biological or clinical material was used. Tools only discovered/read files and wrote literal results. All arithmetic, interpolation, divisions and checks were performed by hand; no code computed forecast values or intermediate quantities. No same-date output existed, so no version suffix was needed.

What changed relative to the mounted prior

The November 10 nowcast had a November 7 anchor of 10,920 cases and 5,323 deaths. Those observations remain unchanged in the current reference series. New anchor increments are 11,376−10,920=456 cases and 5,568−5,323=245 deaths. The report-increment ratio is 245/456: 456×0.537=244.872, leaving 0.128/456≈0.000281, so the ratio is about 0.53728. This is not a cohort CFR; it combines events and their reporting histories.

The previous R medians were 0.430 for cases and 0.580 for deaths, with 90% intervals [0.160,0.830] and [0.270,0.940]. No true-event denominator or completed eventual-confirmation cohort is now available against which to score these estimates. Additional confirmed reports neither validate nor refute permanent-underreporting factors. The prior's scaled totals were explicitly omission-only illustrations, not predictions of subsequent reports.

The new information is a slightly higher apparent CFR, a slightly smaller outcome-recording residual fraction, and a larger, fluctuating suspected isolation stock. None identifies a change in eventual capture. I update the anchor, diagnostics, provenance assessment and illustrative totals, while assigning a zero update to every prior reporting-rate knot. This is an explicit stability judgment under non-identification, not a claim that surveillance performance is known to be unchanged. More cumulative reports alone do not warrant tighter intervals.

Fatality signal and outcome timing: manual calculations

Current confirmed CFR is 5,568/11,376. Dividing numerator and denominator by 48 gives 116/237. Since 237×0.49=116.13, subtract 0.13/237≈0.00054852 to obtain 0.48945148, or 48.9451%. At the prior anchor, 10,920×0.4875=5,323.5; subtract 0.5/10,920≈0.00004579 to give 5,323/10,920≈0.48745421, or 48.7454%. The change is about 48.9451−48.7454=0.1997 percentage points.

An apparent CFR above a representative true fatality proportion could indicate missed milder or nonfatal cases. The repository supplies no representative expected BDBV CFR for this population, so the observed CFR cannot confidently be labelled elevated. As sensitivity assumptions only, take eventual fatality proportions pi=0.30, 0.40 and 0.50. With mature outcomes and equal relative timeliness, the implied ratio R_cases/R_deaths is pi divided by apparent CFR:

- 0.30×237/116=71.1/116. Since 116×0.61=70.76, adding 0.34/116 gives approximately 0.61293.
- 0.40×237/116=94.8/116. Since 116×0.81=93.96, adding 0.84/116 gives approximately 0.81724.
- 0.50×237/116=118.5/116=1+2.5/116≈1.02155.

These hypothetical values are not observed outbreak fatality estimates or literature claims. They permit lower case capture but also approximately equal capture; they identify neither absolute reporting rate. The small observed CFR increase supplies no defensible numerical permanent-loss increment.

Cases less recorded deaths and recoveries equal 11,376−5,568−3,083=2,725. Since 11,376×0.24=2,730.24, 2,725/11,376=0.24−5.24/11,376≈0.23953938, or 23.9539%. Previously, 10,920−5,323−2,940=2,657; 10,920×0.2433=2,656.836, so 2,657/10,920=0.2433+0.164/10,920≈0.24331502, or 24.3315%. The residual fraction fell about 0.3776 percentage points. This residual is not an audited unresolved cohort: incomplete recovery reporting can contribute alongside immature outcomes. It is not a count of permanently missed deaths.

For a conceptual separation, let a_m=A_m/E_m denote the share of eventual confirmations already reported, conditional on aligning the observed anchor A_m to the event-date target. Then A_m=a_m R_m T_m. If q is the proportion of eventual deaths among the onset cohort that has occurred by the anchor, the conceptual identity is:

`A_deaths/A_cases = (a_deaths/a_cases) × (R_deaths/R_cases) × q × pi`.

Neither q nor relative timeliness is observed. At the selected R medians and equal timeliness, the implied through-anchor true death/case ratio is (116/237)×(43/58)=86/237≈0.3628692: 237×0.36=85.32, with remainder 0.68. An illustrative q=0.9 would imply eventual fatality about 0.3628692/0.9=0.403188. This shows compatibility with immature outcomes; it is not a fitted fatality estimate, estimate of delay, or future death forecast. Future outcomes and pending confirmations receive no permanent-loss penalty. Net fatality/timing contribution is weak conditional support for lower case capture, with zero change to the prior knots.

Other signals: what can and cannot be assessed

Community deaths and unsafe burials: neither a community-death share nor an unsafe-burial proportion is supplied. The latest nonempty suspected-death entry is July 11: 91 suspected and 702 confirmed deaths. The scale ratio 91/702=7/54≈0.12963 is stale and is neither a community-death proportion nor a permanent-loss rate. Suspected deaths can have different final classifications or be confirmed later. Unobserved community mortality could substantially reduce death capture; its local magnitude is unidentified. There is no quantified update. The lower death R knot 0.270, corresponding to U=1−0.270=0.730, allows extensive omissions as a judgment of uncertainty, not as a measured community-death effect.

Contact-follow-up gaps: no follow-up completion fraction, unlinked-case share, or final-classification cohort is mounted. Such gaps would tend to lower capture, but neither prevalence nor effect size is measurable. The signed numerical update is zero; this means no identified update, not evidence of no gaps.

Suspected events never confirmed: the isolation stock rose from 1,010 to 1,681, a difference of 671. Relative to cumulative confirmed cases, the new stock is 1,681/11,376. Since 11,376×0.148=1,683.648, subtract 2.648/11,376≈0.00023277 to obtain 0.14776723, or 14.7767%. Previously, 1,010/10,920=0.0925−0.1/10,920≈0.09249084, or 9.2491%. The rise is about 5.5276 percentage points. The current series also records 1,676 on November 11, 1,538 on November 12, and 1,055 on November 13, before 1,681 on November 14. These changing stocks may reflect pending classifications, ascertainment activity, throughput, or harmonization; the series cannot distinguish them.

A stock/cumulative-count ratio is not a probability of never being confirmed, and the stock is not a denominator of true BDBV cases. Its increase is a reason to monitor reporting pressure, not to move pending reports into permanent underreporting. The last nonempty suspected-case and under-investigation fields are August 5: 282 and 14,673, alongside 4,053 confirmed cases. For scale, 282/4,053=0.07−1.71/4,053≈0.06958, and 14,673/4,053=3.62+1.14/4,053≈3.62028. These are stale, potentially overlapping categories. A field labelled cumulative suspected cases can fall; an investigation ratio greater than one is not a loss probability. No permanent-loss rate is calculated from these fields. Final classifications are absent, so the net update is zero, with broad uncertainty retained despite the stock increase.

Care-seeking and access: there are no local measurements of distrust, mild presentation, abscondments, insecurity, or access gaps. Such barriers can lower reporting, but their prevalence and rough numerical effect cannot be responsibly assigned from this bundle. General surveillance reasoning gives a weak prior that less severe illness is easier to miss than fatal illness, while deaths outside surveillance may also remain unconfirmed. This supports a higher death reporting median without establishing the size of the difference. The inherited difference 0.580−0.430=0.150, or 15 percentage points, is an explicit judgment, conditionally compatible with the CFR sensitivity. The overlapping intervals admit much weaker contrasts; no joint probability that death capture exceeds case capture is claimed. These overlapping mechanisms are not summed as independent penalties.

Count harmonization: metadata records November 6 parser alternatives of 10,879 cases and 2,935 recoveries, versus reference values 10,878 and 2,919; discrepancies are 1 and 16. October 30 parser deaths are 5,372 versus reference 5,058, a difference of 314. These disagreements were already discussed in the mounted prior and do not constitute new ascertainment evidence. The current confirmed component endpoints agree with the November 14 reference values. Metadata suspected-case and investigation endpoints remain August 4 with 270 and 13,393, whereas the reference contains August 5 values 282 and 14,673. The reference CSV takes precedence in every case. Parsing alternatives and stale metadata cannot be interpreted as unobserved events, so there is no signed completeness adjustment. The supersession log offers no quantitative correction.

Combining the signals into one distribution per metric

This is a prior-based elicitation reassessed using the new aggregate evidence, not a fitted or empirically calibrated posterior. The counts do not provide an independent likelihood for absolute completeness. The small CFR/residual changes and larger pending stock do not identify the direction or magnitude of a permanent-capture change. Missing contact, community-death and access measurements preserve uncertainty rather than generating invented corrections. I retain these five reporting-rate knots per metric:

| Metric | p05 | p25 | p50 | p75 | p95 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Cases | 0.160 | 0.280 | 0.430 | 0.630 | 0.830 |
| Deaths | 0.270 | 0.430 | 0.580 | 0.780 | 0.940 |

Centers encode substantial possible omission and the weak severity/visibility prior. Lower knots allow extensive unrecognized illness and community mortality; upper knots allow much more complete reporting. Quartiles describe broad central uncertainty. All five knot choices, their retention, and their exact widths are judgment calls inherited from the prior after reassessment; they are not measured effect sizes. Equal central 90% widths, 0.830−0.160=0.670 and 0.940−0.270=0.670, are a modeling choice, not equal empirical precision. Alternative centers remain plausible within these ranges.

Define each complete distribution by a continuous piecewise-linear quantile function through these knots and endpoints Q_cases(0)=0.050, Q_deaths(0)=0.100, and both Q(1)=1.000. Endpoints are judgment choices ensuring strictly positive reporting rates over the support; they do not change any requested quantile. Only R is elicited. U and F are deterministic transforms of it.

Hand interpolation per five-percentile step:

- Cases p05–p25: (0.280−0.160)/4=0.030; p25–p50: (0.430−0.280)/5=0.030; p50–p75: (0.630−0.430)/5=0.040; p75–p95: (0.830−0.630)/4=0.050.
- Deaths p05–p25: (0.430−0.270)/4=0.040; p25–p50: (0.580−0.430)/5=0.030; p50–p75: (0.780−0.580)/5=0.040; p75–p95: (0.940−0.780)/4=0.040.

Manual ledger tracing every CSV quantile

For the decreasing transforms, Q_U(p)=1−Q_R(1−p), and Q_F(p)=1/Q_R(1−p). Read each R column downward for its CSV row, and each complement/reciprocal column upward for its U/F row. Every complement below is literal subtraction from one; each reciprocal is the indicated hand division, rounded to two decimals only at the end.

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

Column mapping is lo90=p05, lo80=p10, lo70=p15, lo60=p20, lo50=p25, lo40=p30, lo30=p35, lo20=p40, lo10=p45, median=p50, hi10=p55, hi20=p60, hi30=p65, hi40=p70, hi50=p75, hi60=p80, hi70=p85, hi80=p90, hi90=p95. This defines all central 10% through 90% intervals.

Example divisions: 100/43=2+14/43=2.325581…→2.33; 100/58=1+42/58=1.724138…→1.72; 100/19=5+5/19=5.263158…→5.26. Medians transform directly: case U=1−0.430=0.570; death U=1−0.580=0.420. Case 90% U is [1−0.830,1−0.160]=[0.170,0.840], and F is [100/83,100/16]≈[1.20,6.25]. Death 90% U is [1−0.940,1−0.270]=[0.060,0.730], and F is [100/94,100/27]≈[1.06,3.70]. The same side reversal applies to every interior bound as shown in the ledger. Rounded factors are never inverted to construct rates.

Illustrative corrected totals, with delay kept separate

Applying omission factors alone to observed anchors, using exact R rather than rounded factors:

- Cases median: 11,376/0.430=1,137,600/43. Since 26,455×43=1,137,565, this is 26,455+35/43≈26,455.81. The 90% scaled limits are 1,137,600/83=13,706+2/83≈13,706.02 (13,706×83=1,137,598), and 1,137,600/16=71,100.
- Deaths median: 5,568/0.580=556,800/58=9,600. The 90% scaled limits are 556,800/94=5,923+38/94≈5,923.40 (5,923×94=556,762), and 556,800/27=20,622+6/27≈20,622.22 (20,622×27=556,794).

These are omission-only scaled anchors, not fully corrected event-date totals. If B_m denotes later confirmations of events occurring through the anchor, then E_m=A_m+B_m and T_m=(A_m+B_m)/R_m. The illustrative values set B_m=0 solely to show the scale implied by the omission factor; they do not assert that no confirmations are pending. B_m is left to the late-reporting task. Dates of reports cannot be exactly aligned to onset/death dates in these aggregates. The rate distributions and contextual total intervals are marginal, and no joint case/death distribution is asserted.

Manual self-check and remaining uncertainty

The CSV is forecasts/underreporting/2026-11-17.csv; this reasoning is reasoning/2026-11-17_underreporting.md. Six data rows cover two metrics times three quantities. All rows use forecast_date 2026-11-17, anchor_date 2026-11-14, and country DRC. The header exactly matches the requested five label columns and nineteen quantile columns; no horizon or days_from_anchor column is present. Rates have three decimal places and factors two.

All reporting-rate entries are in (0,1], underreporting entries in [0,1), and factors at least one. Case displayed ranges are R 0.160–0.830, U 0.170–0.840, F 1.20–6.25; death ranges are R 0.270–0.940, U 0.060–0.730, F 1.06–3.70. Every row is ordered lo90 ≤ lo80 ≤ … ≤ lo10 ≤ median ≤ hi10 ≤ … ≤ hi90. All nineteen entries of each U and F row are the correct reversed-quantile transforms of its R row within final rounding. The interpolation rules and manual ledger trace every CSV number; runtime and reference-series observations trace its labels. These checks were done manually.

The case/death difference is justified as a weak surveillance prior, compatible with conditional CFR calculations, not as an empirically established local completeness contrast. Every current-outbreak observation cited above comes from a repository file actually read; metadata alternatives are explicitly distinguished from adopted reference counts. Dominant uncertainties remain the absent true-event denominator, unknown representative fatality and outcome maturity, unmeasured community mortality and access/contact gaps, unknown eventual classification of suspected events, relative timeliness, event-date alignment, and harmonization. They support broad uncertainty and no unsupported change to permanent-loss estimates. This is a present-state nowcast of events never reported as confirmed, distinct from reporting delay and from four-week forecasts of counts, regime, or spillover.
