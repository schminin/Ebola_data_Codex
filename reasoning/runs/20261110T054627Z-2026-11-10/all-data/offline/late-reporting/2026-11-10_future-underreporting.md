DRC reporting-delay and backfill nowcast — 10 November 2026

This estimates reporting delay among cases and deaths that will eventually be reported as confirmed. Never-reported events are excluded. Cases are grouped by symptom-onset week and deaths by death-occurrence week; these are different cohorts, not a case cohort followed to its eventual deaths. All forecast arithmetic, intermediate quantities, scenario construction and quantiles were calculated by hand. Tools were used only to discover, search, read and write files. No calculation script, internet retrieval or Git command was used.

The pipeline contract fixes forecast_date at 2026-11-10 and the information cutoff at 2026-11-10T06:09:12Z. The most recent Sunday is 2026-11-08. The occurrence cohort is therefore 2–8 November inclusive. The reference series, `data/processed/DRC_numerical_data_daily.csv`, ends on 7 November with 10,920 cumulative confirmed cases and 5,323 cumulative confirmed deaths. Both metrics have values on that date: anchor_date is 2026-11-07. These cumulative anchors are not the cohort denominators.

The Sunday observation is absent. It is not a zero, and the forecast targets completeness by Sunday, rather than by the Saturday anchor or Tuesday issue time. Reporting dates in the reference series are the notification convention used here; publication of a situation report on the following day is a separate source-availability lag. Individual notification timestamps are unavailable.

| Horizon | Reporting period | horizon_week_ending, also horizon_date |
|---|---|---|
| 0 | Reported through Sunday 8 November | 2026-11-08 |
| +1 | 9–15 November | 2026-11-15 |
| +2 | 16–22 November | 2026-11-22 |
| +3 | 23–29 November | 2026-11-29 |
| +4 | 30 November–6 December | 2026-12-06 |

The output is `forecasts/future_underreporting/2026-11-10.csv`. Discovery found no same-date CSV or reasoning file, so no rerun suffix is needed.

Evidence actually inspected and cutoff discipline

Directory discovery found current aggregate summaries with November updates, newer than the September-named run files. Selective reading used only population-surveillance statements and source metadata. Mixed biological or clinical implementation material was excluded; no missing operational detail was reconstructed. Other-country observations do not enter this DRC estimate. URLs in the summaries were not followed.

| Repository source | Population-level finding and use |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` | Reference national counts; all count arithmetic below uses this series. It has reporting dates, not an onset/death-date reporting triangle. |
| `data/processed/DRC_numerical_data_daily_metadata.json` | The latest INSP fallback supplies 7 November, report 177. The old July checked_at field is not the current information cutoff. |
| `data/processed/outdated_INSP_reports.csv` | The latest listed replacement concerns the 1 October report. This replacement log contains no numerical cohort revisions. |
| `data/context-summaries/context_summary.json` | Selected national, Tshopo, Bas-Uele, North Kivu and Ubangi reporting statements. For 4 November, Bafwasende and Kabondo did not transmit contact-follow-up data because of insecurity. For 6 November, INSP specifically identifies weak Tshopo alert notification, especially death alerts. The 3 November Tshopo entry links an ongoing strike to disrupted follow-up; the 5 November Bas-Uele entry describes a province-wide nursing-provider strike. These support persistence of delay, without establishing what share of national eventual reports is affected. |
| Same context summary, national follow-up entry | The reported contact-follow-up percentage falls from 84.0% on 1 November to 69.8% on 7 November. Hand difference: 84.0−69.8=14.2 percentage points. This is an activity indicator, not case/death reporting completeness, and is not converted into a 14.2-point delay adjustment. |
| Same context summary, reporting availability | North Kivu reporting completeness for the cited service-activity stream is 79% on 4 November. South Ubangi follow-up data are unavailable on 6 November although alerts are reported; North Ubangi alert-table data are unavailable on 6 November. Different surveillance streams can be missing independently. None of these percentages is used as the eventual-confirmed-cohort denominator. |
| `data/spread-summaries/spread_summary.json`, DRC entry | Historical retrospective reconciliation: WHO's week to 26 July includes 272 cases and 174 deaths identified retrospectively among 839 additional cases and 470 additional deaths. Geographical reallocation of already counted events is distinct from adding national reports. The newest DRC report history reaches the 7 November INSP report, dated 8 November. |
| `data/npi-summaries/npi_summary.json` | Latest selected surveillance statements describe ongoing reporting and follow-up, including Tshopo disruption. A high-level WHO capacity statement for data as of 1 November reports 26 reporting testing facilities and national capacity exceeding 5,000 tests/day. Capacity is not realized throughput, turnaround, or the size of a confirmed backlog. It supports allowing prompt catch-up but supplies no measured current delay reduction. No implementation detail is used. |
| `data/pharma-summaries/pharma_summary.json` | Latest DRC record metadata inspected: Tshopo, 7 November report dated 8 November. The latest descriptive material did not yield a safely separable relevant reporting-delay statement under the applied exclusions, so it is not used to set any parameter. |
| `data/web_research/acceptance_summary.json` | Latest topics and publication histories inspected; selected dated high-level statements describe local hostility, with unknown prevalence or trend. The November journalist-assault repost has no established publication date in its source_history and is excluded from the update. A dated 28 October Bondeko repost describes a mixed local response and cannot quantify national acceptance. |
| `data/web_research/effectiveness_summary.json` | Latest topics and histories include 3–7 November reports about service pressure and community deaths. Selected high-level passages do not quantify national onset-to-report or death-to-report delays, nor establish a causal effect of service changes. Earlier strike accounts do not establish a date of recovery. These provide context, not numerical multipliers. |
| `data/web_research/other_findings_summary.json` | The early-November tally-scope entry says news totals mix countries and cutoff dates, while DRC-only reports dated 31 October agree. This is not established disagreement for an identical population and time window. Unconfirmed local tallies are not substituted for the reference series. Latest undated reposts are excluded. |
| `data/web_research/flexible_summary.json` | Selected 16 October model-evaluation summary says ascertainment and delay assumptions remain poorly informed; a dated 8 October epidemiological summary interprets changing confirmed fatality patterns as progressive reclassification. No numerical delay table is supplied by these entries. Latest environmental/data-source entries offer no measured reporting-delay effect and receive no adjustment. |
| `data/processed/README_bdbv2026_mobility_data.md`; mobility directory inventory; first five lines of `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/raw/drc-bvd_ituri-cohort_subscriber-days-2026_06_08-v1.0-external.csv` | Actual subscriber-presence data and their description were inspected. The collection consists of static routing, historical displacement, March/April relocations and May/June presence profiles. These are not November notification-delay observations. No mobility-to-delay coefficient or cross-border adjustment is applied. The README's September runtime statement does not supersede this run's contract. |
| `reasoning/2026-11-03_future-underreporting.md`; `prior_forecasts/future_underreporting/2026-11-03.csv` | Previous elicited distribution, used as a prior and compared with newly available reporting below; not treated as independent outbreak evidence. |

The INSP report histories explicitly date the latest 7 November report to 8 November, before the cutoff. Relevant Tshopo 6 November observations are attached to a report dated 7 November, and Bas-Uele 5 November observations to one dated 6 November. The WHO 1 November filename has a null date in one NPI history but is dated 1 November in the context history for that same file; it is used only for its high-level surveillance-capacity statement. No undated source is assigned a publication time from its access date. News used for context has explicit publication dates before 10 November. An access label of 10 November is not evidence of publication before 06:09:12; undated material is not used for calibration.

Hand arithmetic: report flow and revisions

| Endpoint | Cumulative confirmed cases | Cumulative confirmed deaths | Difference from preceding listed Sunday |
|---|---:|---:|---|
| 11 October | 9,066 | 4,381 | Baseline |
| 18 October | 9,552 | 4,602 | 9,552−9,066=486; 4,602−4,381=221 |
| 25 October | 10,060 | 4,887 | 10,060−9,552=508; 4,887−4,602=285 |
| 1 November | 10,532 | 5,126 | 10,532−10,060=472; 5,126−4,887=239 |
| 7 November, Saturday | 10,920 | 5,323 | 10,920−10,532=388; 5,323−5,126=197; only six reporting days |

Latest observed increments, without filling missing days:

| Reporting date | Cases | Deaths |
|---|---|---|
| 3 November | 10,668−10,532=136 across 2–3 November | 5,198−5,126=72 across 2–3 November |
| 4 November | 10,741−10,668=73 | 5,230−5,198=32 |
| 5 November | 10,803−10,741=62 | 5,267−5,230=37 |
| 6 November | 10,878−10,803=75 | 5,302−5,267=35 |
| 7 November | 10,920−10,878=42 | 5,323−5,302=21 |

Sums: cases 136+73=209, +62=271, +75=346, +42=388; deaths 72+32=104, +37=141, +35=176, +21=197. The largest separately observed daily case addition is 75, not the two-day addition of 136. No inspected source identifies these November increments as a confirmed backlog dump. The missing 2 November row does not imply zero notifications.

A complete rolling seven-day report window, 1–7 November, is 10,920−10,467=453 cases and 5,323−5,103=220 deaths. The prior rolling window, 25–31 October, was 10,467−9,964=503 and 5,103−4,841=262. Changes are 453−503=−50 cases and 220−262=−42 deaths. These decreases can reflect incidence, reporting coverage, timing, or mixtures; they cannot establish greater cohort completeness.

For the historical reconciliation comparison, reference-series totals give 3,262−2,423=839 cases and 1,437−967=470 deaths between 19 and 26 July. The spread summary identifies retrospectively added components of 272 and 174. By hand, 272/839 is about .324 because 839×.324=271.836; 174/470 is about .370 because 470×.370=173.900. These are historical shares of report flow, not estimates of the missing fraction of the November cohort. They demonstrate potentially substantial reconciliation and a distinct death-attribution process. Historical incomplete-week warnings in the context summary establish right-truncation as a known problem, not a measured November fraction. Reallocation among health zones is not counted again nationally.

The prior reasoning quoted a blank death field for 30 October. It is now 5,058 in the reference series, splitting the previously unresolved 30–31 October increment: 5,058−5,026=32 and 5,103−5,058=45; 32+45=77, unchanged at the 31 October endpoint. The prior's quoted 11, 18, 25 and 31 October cumulative endpoints agree with the current file. This is evidence of a daily field filling in without an endpoint revision, not an occurrence-week revision triangle. The replacement log provides no additional numerical triangle. Report-date aggregate stability does not rule out record-level changes.

The source-scope disagreements described in the web findings are not averaged into the reference counts. The prior reasoning also records an old parser discrepancy, but this forecast does not infer a new revision from that secondary statement. All counts and differences used here come directly from the current reference CSV.

Prior comparison and chosen update

The 3 November forecast targeted occurrences during 26 October–1 November, anchored on 31 October at 10,467 cases and 5,103 deaths. The newly observed closing Sunday adds 10,532−10,467=65 cases and 5,126−5,103=23 deaths. These close the prior occurrence week and are not late-week +1 reports. The 388 cases and 197 deaths during 2–7 November cover six days of its first late-reporting week, which ended 8 November. Check: 65+388=453 and 23+197=220 since its Saturday anchor.

Those 388/197 notifications mix the prior cohort, older cohorts and the new cohort. No occurrence allocation or eventual denominator is available, and 8 November remains unobserved. Consequently the prior U=.620/.740, L1=.220/.200 and S1=.400/.540 cannot be empirically scored. There is no defensible claim that observed backfill validated or refuted those fractions.

After reassessing the new evidence, I increase median U by .020 for each metric: cases .620+.020=.640; deaths .740+.020=.760. At the median I transfer .020 from reported-by-Sunday to the after-four-week category: case tail .120+.020=.140; death tail .180+.020=.200. Weeks +1–+4 retain the prior's absolute cohort fractions. The new Tshopo death-alert warning, ongoing strikes, missing reports and lower reported follow-up favor slightly worse initial completeness with delayed eventual attribution. Continuing national notifications and the capacity summary argue against a large change or removing prompt catch-up.

This two-percentage-point update is an elicited sensitivity judgment, not an estimated strike effect or a conversion of activity percentages. It is deliberately small because disruptions overlap those already in the prior, their national exposed share is unknown, and falling notifications are confounded with incidence. The prior's case uncertainty slope is retained. The death slope is reduced from .025 to .023 to keep the full upper support below one after shifting the center; this is a support constraint, not evidence that uncertainty has been empirically resolved. The death tail slope changes from .011 to .009 to preserve conservation while retaining the other four slopes. At a common rank z, the death U and tail change by .020−.002z, which is .040 at z=−10, .020 at the center and zero at z=10. The most delayed prior endpoint was already near complete initial non-reporting.

Delay interpretation and missing evidence

Late-week occurrences have little time to enter the same week's reports. This basic truncation mechanism, historical batch reconciliation and ongoing surveillance interruptions support substantial missing fractions. General epidemiological reasoning supports longer death-attribution backfill than case confirmation, consistent with the historical reconciliation evidence and current death-alert concern. The median reported-by-Sunday fractions are 1−.640=.360 for cases and 1−.760=.240 for deaths. These are elicited, not fitted, estimates.

The missing Sunday source observation creates additional uncertainty about the target endpoint; it is not automatically converted into a one-seventh penalty. The permitted evidence does not establish a current national onset-to-report distribution, death-to-report distribution, numerical backlog stock, measured current turnaround distribution, November backlog-dump fraction, or an occurrence-week revision triangle. No explicit incomplete-epi-week flag for 2–8 November was identified in the inspected statements. Historical flags cannot supply its size. Public-health capacity expansion could accelerate catch-up and simultaneously surface older backlog; nominal capacity alone cannot distinguish these effects. Suspected-event stocks, contact counts and activity completeness are not the denominator here. No clinical or biological implementation detail is needed or used.

The allocations favor weeks +1–+2 but retain a substantial long tail. The after-four-week category contains only eventual reports; its exact arrival times are unspecified, with no never-reported mass. The broad intervals express uncertainty in the cohort delay distribution, not binomial sampling uncertainty conditional on a known cohort size.

Coherent scenarios and reconstruction of every CSV fraction

For each metric, z is uniform on [−10,10]. Each row quantity is X=b+a z. The three representative paths below specify the endpoints and center; all intermediate scenarios are linear interpolations. U is initially unreported, Lk is incremental arrival in week +k, and R is arrival after +4. Reported-by-Sunday is 1−U.

| Metric / z | Reported by Sunday | L1 | L2 | L3 | L4 | R | U |
|---|---:|---:|---:|---:|---:|---:|---:|
| cases / −10 | .610 | .150 | .100 | .050 | .020 | .070 | .390 |
| cases / 0 | .360 | .220 | .150 | .090 | .040 | .140 | .640 |
| cases / +10 | .110 | .290 | .200 | .130 | .060 | .210 | .890 |
| deaths / −10 | .470 | .160 | .130 | .090 | .040 | .110 | .530 |
| deaths / 0 | .240 | .200 | .170 | .120 | .070 | .200 | .760 |
| deaths / +10 | .010 | .240 | .210 | .150 | .100 | .290 | .990 |

Within each metric all late bins share one rank: more initially missing reports increase every arrival bin and the remaining tail. This is perfect positive rank dependence. Independent case/death ranks complete the joint distribution; their actual cross-metric dependence is unidentified and does not change these marginal quantiles. The one-rank simplification does not represent redistribution across arrival weeks at fixed U. It is a limitation rather than a property established by surveillance data.

Define Sk=U−(L1+...+Lk), so S4=R. All CSV fractions follow from this coefficient table:

| Metric | Quantity | Horizon | b | a |
|---|---|---|---:|---:|
| cases | unreported_this_week | 0 | .640 | .025 |
| cases | late_report_fraction | +1 | .220 | .007 |
| cases | late_report_fraction | +2 | .150 | .005 |
| cases | late_report_fraction | +3 | .090 | .004 |
| cases | late_report_fraction | +4 | .040 | .002 |
| cases | still_unreported_fraction | +1 | .420 | .018 |
| cases | still_unreported_fraction | +2 | .270 | .013 |
| cases | still_unreported_fraction | +3 | .180 | .009 |
| cases | still_unreported_fraction | +4 | .140 | .007 |
| deaths | unreported_this_week | 0 | .760 | .023 |
| deaths | late_report_fraction | +1 | .200 | .004 |
| deaths | late_report_fraction | +2 | .170 | .004 |
| deaths | late_report_fraction | +3 | .120 | .003 |
| deaths | late_report_fraction | +4 | .070 | .003 |
| deaths | still_unreported_fraction | +1 | .560 | .019 |
| deaths | still_unreported_fraction | +2 | .390 | .015 |
| deaths | still_unreported_fraction | +3 | .270 | .012 |
| deaths | still_unreported_fraction | +4 | .200 | .009 |

The quantile formula is Q(p)=b+a(20p−10). In the exact CSV column order lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90, the percentiles are 5,10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,85,90,95. Their z values are −9,−8,−7,−6,−5,−4,−3,−2,−1,0,1,2,3,4,5,6,7,8,9. Thus each CSV row starts at b−9a and advances by a eighteen times. This specifies every displayed value, with no hidden fitting step. All values terminate at three decimals.

Hand examples: case U lo90=.640−9×.025=.640−.225=.415, hi90=.640+.225=.865. Death U lo90=.760−9×.023=.760−.207=.553, hi90=.967. Case L1 starts .220−.063=.157 and advances .007 each column. Case S2 lo70=.270−7×.013=.179. Death S1 hi40=.560+4×.019=.636. Death R hi90=.200+9×.009=.281. These examples and the complete coefficient table allow reconstruction of all 342 fraction cells.

Conservation by hand:

- Cases: .220+.150+.090+.040+.140=.640; slopes .007+.005+.004+.002+.007=.025. Hence U=L1+L2+L3+L4+R on every scenario. Subtracting successively gives S1=(.640−.220)+(.025−.007)z=.420+.018z; S2=.270+.013z; S3=.180+.009z; S4=.140+.007z.
- Deaths: .200+.170+.120+.070+.200=.760; slopes .004+.004+.003+.003+.009=.023. Subtraction gives S1=.560+.019z; S2=.390+.015z; S3=.270+.012z; S4=.200+.009z.
- Endpoints: cases .150+.100+.050+.020+.070=.390 and .290+.200+.130+.060+.210=.890. Deaths .160+.130+.090+.040+.110=.530 and .240+.210+.150+.100+.290=.990. Adding reported-by-Sunday makes one on every path.

Quantiles do not generally add. In this particular model every output is increasing in the same within-metric rank, so same-rank quantiles do add exactly. Thus conservation is exact for the displayed medians and quantiles as well as the underlying scenarios; this follows from the specified dependence assumption.

Interpretation and implied counts for scale

Cases: median U=.640, central 90% [.415,.865]. Incremental late fractions are .220,.150,.090,.040; residual fractions are .420,.270,.180,.140. First-two-week catch-up is .220+.150=.370 of the whole cohort, or .370/.640=37/64=.578125, about 57.8% of initially missing reports. Four-week catch-up is .500/.640=25/32=.78125, about 78.1%. By +4, 1−.140=.860 of the eventual cohort has reported.

Deaths: median U=.760, central 90% [.553,.967]. Incremental late fractions are .200,.170,.120,.070; residual fractions are .560,.390,.270,.200. First-two-week catch-up is .370/.760=37/76, about 48.7% of initially missing reports. Four-week catch-up is .560/.760=14/19, about 73.7%. By +4, 1−.200=.800 of the eventual cohort has reported.

The actual eventual cohort totals C and D cannot be estimated from the available reporting aggregates alone. Conditional median late counts are (.220C,.150C,.090C,.040C), with .140C after four weeks, and (.200D,.170D,.120D,.070D), with .200D after four weeks. For context only, suppose C=453 and D=220, equal to the latest complete rolling seven-day report flows calculated above. This is a hypothetical scale assumption, not an identified occurrence-cohort denominator, and not a four-week count forecast. Neither the cumulative anchors nor mixed-cohort weekly report flow should be divided by same-week completeness to infer C or D.

| Hypothetical eventual cohort | Initially missing | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
|---|---:|---:|---:|---:|---:|---:|
| C=453 | 453×.640=289.92 | 453×.220=99.66 | 453×.150=67.95 | 453×.090=40.77 | 453×.040=18.12 | 453×.140=63.42 |
| D=220 | 220×.760=167.20 | 220×.200=44.00 | 220×.170=37.40 | 220×.120=26.40 | 220×.070=15.40 | 220×.200=44.00 |

Hand sum checks: cases 99.66+67.95=167.61, +40.77=208.38, +18.12=226.50, +63.42=289.92. Deaths 44.00+37.40=81.40, +26.40=107.80, +15.40=123.20, +44.00=167.20.

Manual self-check and limitations

The literal CSV has the requested header with eight identifiers and nineteen quantile columns, 27 columns in all. There are 18 rows: one U, four L and four S for each of two metrics; 18×19=342 fraction cells. DRC is the only country. All fractions have three decimal places; horizon 0 is 8 November, and +1 through +4 advance in seven-day steps to 6 December.

All scenario endpoint fractions are between zero and one, so all linear interpolations are too. Every slope is positive, proving lo90≤lo80≤...≤lo10≤median≤hi10≤...≤hi90 and nested central intervals. Each Lk stays nonnegative, proving Sk is non-increasing in k and never exceeds U on every path and, because of common rank, at every displayed quantile. Outer quantiles provide additional hand checks:

- Cases, 5th percentile: .415=.157+.105+.054+.022+.077; residuals .258,.153,.099,.077.
- Cases, 95th percentile: .865=.283+.195+.126+.058+.203; residuals .582,.387,.261,.203.
- Deaths, 5th percentile: .553=.164+.134+.093+.043+.119; residuals .389,.255,.162,.119.
- Deaths, 95th percentile: .967=.236+.206+.147+.097+.281; residuals .731,.525,.378,.281.

The main uncertainty is non-identifiability of occurrence-cohort delays from notification-date aggregates. Missing Sunday observations, uncertain national exposure to disruptions, unknown recovery dates, changing ascertainment among eventual reports, and unmeasured turnaround and backlog prevent empirical calibration. The modest change from the prior is judgmental, and the prior could not be scored on cohort backfill. A uniform common-rank model gives transparent coherent scenarios but omits delay-shape variation at fixed U; its intervals are not empirically validated coverage guarantees. Three-decimal output is a formatting requirement, not measurement precision. This is a most-recent-week reporting-delay/backfill nowcast conditional on eventual confirmed reporting; never-reported cases and deaths remain outside its scope.
