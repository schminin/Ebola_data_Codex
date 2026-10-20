DRC reporting-delay / backfill nowcast, issued 20 October 2026

The runtime contract sets forecast_date = **2026-10-20** and the information cutoff = **2026-10-20T00:35:36Z**. The latest Sunday on or before that date is **2026-10-18**. The occurrence cohort is DRC cases with symptom onset during **12–18 October**, and deaths occurring during those dates, conditional on eventually being reported as confirmed. Never-reported events are excluded. This estimates reporting delay, not four-week incidence or permanent underreporting.

The reference `data/processed/DRC_numerical_data_daily.csv` ends on **2026-10-18**, with **9,552 cumulative confirmed cases and 4,602 cumulative confirmed deaths**. Thus anchor_date and current_week_ending are both 2026-10-18; the metric anchors are 9,552 and 4,602. The anchors are context, not cohort denominators. Horizon 0 is reporting by Sunday 18 October, not by issue time. Reporting weeks +1 through +4 end on **25 October, 1 November, 8 November, and 15 November**; these are also horizon_date at each horizon. The residual at +4 arrives after 15 November.

Output: `forecasts/future_underreporting/2026-10-20.csv`. Discovery found only the 13 October prior reasoning and prior forecast, with no current-date output, so no version suffix was required. All arithmetic, scenario construction, quantiles and checks below were performed by hand. Tools were used for file discovery, text selection, writing literal text and reading it back; no calculation scripts, simulation, fitting code, internet or Git were used.

Evidence actually read and publication cutoff

Only population-health surveillance findings enter this analysis. Operational biological and clinical material in mixed summaries is excluded from the forecast and this reasoning. Repository URLs were not visited. The aggregate summary files contain October updates newer than the dated September run files; screening histories for all four summary directories extend through the 18 October INSP report. Screening/access dates are not publication dates. The substantive dated findings used here were published no later than 19 October, before the cutoff. Undated web items were not used to adjust the forecast.

| Repository file or selected passage inspected | Relevant evidence and use |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` | Full cumulative reference series, including the latest complete sequence of report dates through 18 October and blank confirmed-case/death fields on 7–8 October. All national totals and report-flow differences below use this file. |
| `data/processed/DRC_numerical_data_daily_metadata.json` | The latest endpoint is an INSP fallback dated 18 October, report 157. Metadata retains the reference value 9,066 cases on 11 October against a parser value of 9,065. Its old top-level checked_at is not the current cutoff. |
| `data/processed/outdated_INSP_reports.csv` | Document replacement history ends with the 4 October replacement concerning the 1 October report. This is not a numerical occurrence-week revision triangle. |
| `data/spread-summaries/spread_summary.json`, national description at line 9; `data/spread-summaries/screened_reports.json` | Historical backlog clearance and retrospective reconciliation; latest national description states that the 18 October daily table was published 19 October and represents notification dates without individual onset dates. |
| `data/context-summaries/context_summary.json`, selected passages at lines 3344, 4519, 5637, 12291, 18444, 24694, 25395, 25506, 26296, 26865; `data/context-summaries/screened_reports.json` | Ongoing data-quality problems and provincial submission gaps; delayed community-death alerts in Bas-Uele; unpaid-provider disruption; delayed North Kivu alerts; attacks preventing investigations in Bafwasende. Report histories at lines 24660–24694 date the Bas-Uele updates to 5 and 13 October publication; lines 26845–26865 date Bafwasende updates to 16–17 October publication. Latest context entries cover 18 October, published 19 October. |
| `data/npi-summaries/npi_summary.json`, selected high-level reporting-capacity clauses at line 2448 and final 18 October entries; `data/npi-summaries/screened_reports.json` | Historical reporting-capacity expansion and clearance coexisted with delayed result reporting and weak data integration. Latest activity entries do not measure national reporting delay. No technical methods or procedural detail is used. |
| `data/pharma-summaries/pharma_summary.json`, final entries; `data/pharma-summaries/screened_reports.json` | Latest status observations are dated 18 October, published 19 October. They provide no national delay estimate, and no pharmaceutical adjustment is made. |
| `data/web_research/acceptance_summary.json`, final October entries | ACP on 16 October describes condemnation of attacks and appeals for cooperation in Kisangani, without demonstrating improvement. Africanews on 19 October describes stigma in Bunia, without measuring its prevalence or effect on reporting. Social-media opinions are not additional independent surveillance evidence. |
| `data/web_research/effectiveness_summary.json`, national trend entry around lines 2395–2450 and final Tchomia entry | The 19 October account of WHO's 16 October assessment describes declining local outbreaks alongside expanding geography. The 15 October local Tchomia account is not evidence of faster national reporting. These qualified trend claims do not identify a delay distribution. |
| `data/web_research/other_findings_summary.json`, final October entries | Reports published 16 and 19 October describe accreditation restrictions on response organisations. The effect on service delivery is unmeasured. Financial-accounting disputes are not proof of missing funds; financing announcements are not verified receipts or shorter reporting delays. |
| `data/web_research/flexible_summary.json`, final entries | World Bank publication of 13 October describes coordination support. A public development-manuscript summary dated 16 October explicitly identifies poorly informed ascertainment and delay assumptions as a limitation. Neither provides a usable October delay estimate. The undated food-price entry is not used. |
| `data/processed/README_bdbv2026_mobility_data.md`; `data/raw/bdbv2026_mobility_data/manifest.json`; header and first four rows of `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/raw/drc-bvd_ituri-cohort_subscriber-days-2026_06_08-v1.0-external.csv` | Inventory and actual raw data inspected. Coverage consists of static routing, historical displacement, March/April relocations and May/June subscriber-presence measures. These are not October reporting delays. No mobility multiplier or other-country adjustment is applied. The README's old runtime information belongs to that earlier review. |
| `reasoning/2026-10-13_future-underreporting.md`; `prior_forecasts/future_underreporting/2026-10-13.csv` | Prior elicitation, anchors and forecast quantiles, compared with newly visible report flows below. They are prior judgments, not new observations. |

Hand arithmetic from the reference series

| Sunday | Cumulative cases | Weekly case reports | Cumulative deaths | Weekly death reports |
|---|---:|---:|---:|---:|
| 20 September | 7,733 | baseline | 3,732 | baseline |
| 27 September | 8,116 | 8,116−7,733 = 383 | 3,924 | 3,924−3,732 = 192 |
| 4 October | 8,603 | 8,603−8,116 = 487 | 4,148 | 4,148−3,924 = 224 |
| 11 October | 9,066 | 9,066−8,603 = 463 | 4,381 | 4,381−4,148 = 233 |
| 18 October | 9,552 | 9,552−9,066 = 486 | 4,602 | 4,602−4,381 = 221 |

The latest weekly report flow changed by `486−463=23` cases, `23/463≈5.0%`, and `221−233=−12` deaths, `−12/233≈−5.2%`. The recent flow is relatively steady; this does not establish steady incidence or faster reporting because occurrence cohorts are mixed in each report increment.

The latest daily differences are fully visible:

| Report date | Cases | Deaths |
|---|---:|---:|
| 12 October | 9,144−9,066 = 78 | 4,410−4,381 = 29 |
| 13 October | 9,212−9,144 = 68 | 4,441−4,410 = 31 |
| 14 October | 9,277−9,212 = 65 | 4,478−4,441 = 37 |
| 15 October | 9,348−9,277 = 71 | 4,510−4,478 = 32 |
| 16 October | 9,415−9,348 = 67 | 4,536−4,510 = 26 |
| 17 October | 9,455−9,415 = 40 | 4,561−4,536 = 25 |
| 18 October | 9,552−9,455 = 97 | 4,602−4,561 = 41 |

Hand sums: cases `78+68=146`, `+65=211`, `+71=282`, `+67=349`, `+40=389`, `+97=486`; deaths `29+31=60`, `+37=97`, `+32=129`, `+26=155`, `+25=180`, `+41=221`. The last-day increases are `97/486≈20.0%` and `41/221≈18.6%` of weekly report flows. They are not labelled backlog dumps: their occurrence dates are unknown.

The earlier 7–8 October blanks remain missing, not zero. The 7–9 October changes are `8,914−8,728=186` cases and `4,315−4,205=110` deaths across three days; `186/3=62` and `110/3≈36.7` per day. They do not establish one-day reconciliation events.

For historical reconciliation scale, 19–26 July reference-series additions were `3,262−2,423=839` cases and `1,437−967=470` deaths. The national spread summary attributes **272 cases and 174 deaths** in that update to retrospective reconciliation. Relative to the reference increments, `272/839≈0.324` and `174/470≈0.370`. These are historical narrative-attributed components of report flow, not measured October cohort missing fractions. They support allowing substantial catch-up and a separate death tail. Geographical reassignment of already-counted events is not additional national backfill.

Source disagreements are retained rather than averaged. The spread narrative describes 28 and 29 May as 84 and 54 new cases, while reference differences are `210−125=85` and `263−210=53`; both pairs total 138. For 11 October, the metadata records 9,065 parser cases versus the reference 9,066, a difference of one. All calculations use 9,066. Conflicting contact-follow-up and investigation-coverage statements within recent context reports are not resolved by inventing data, and their percentages are not used as confirmed-case completeness.

Comparison with the mounted prior

The 13 October prior targeted the occurrence week ending **11 October**, anchored on **10 October**, at 8,978 cases and 4,336 deaths. Its quoted 4 October and 10 October reference endpoints still agree with the current file. That limited comparison shows no endpoint revision; there is no full archived surveillance-vintage triangle from which to assess all historical revisions.

The newly visible 11 October additions are `9,066−8,978=88` cases and `4,381−4,336=45` deaths. The prior's six-day increments therefore become `375+88=463` cases and `188+45=233` deaths for the full report week. Its descriptive seven-day flow scalings were 437.5 and approximately 219.333, so the full flows exceed those illustrations by `463−437.5=25.5` cases and `233−219.333≈13.667` deaths. This checks a flow illustration, not the delay forecast.

The prior's first follow-up week, 12–18 October, now has 486 case reports and 221 death reports. The total advance since its anchor is `9,552−8,978=574=88+486` and `4,602−4,336=266=45+221`. We cannot assign those reports to the prior occurrence cohort, older cohorts, or the new cohort. Thus its initial missing fractions (.600 cases, .720 deaths), +1 late fractions (.250, .230), and +1 residuals (.350, .490) remain unscoreable. A complete first follow-up report week does not supply the eventual cohort denominator or observed fill-in.

I use the prior as an elicited starting point, not as a verified forecast. The latest evidence adds continued alert and submission delays, Bafwasende access disruption, and newly reported accreditation restrictions. I make a **judgmental .020 upward adjustment to each metric's initially missing fraction and after-four-week tail**, while retaining its four intermediate late bins and broad uncertainty slopes. This is not an estimated effect size or a percentage derived from the number of affected organisations. The change gives cases U=.620 and R=.090, and deaths U=.740 and R=.150. Continued low community-death reporting reinforces retaining a longer death tail, but is not counted again as a second independent numerical adjustment.

Truncation, delay shape and explicit judgment calls

The snapshot now contains Sunday itself, removing the prior's one-day endpoint gap. It does not remove right-truncation of the occurrence cohort: events late in 12–18 October have little follow-up before that Sunday, and later confirmations can still belong to earlier occurrence days. The previous forecast already targeted Sunday completeness, so filling the missing Sunday does not mechanically subtract one-seventh, or any other fixed fraction, from U. Publication on 19 October of the 18 October table is a source-availability lag, not an individual onset-to-report delay. I use the reference's reporting-date convention; exact within-day timestamps are unavailable.

The selected current summaries do not establish an explicit national October incomplete-epi-week flag or a numerical recent onset-versus-report gap. Historical incomplete-week warnings and reconciliation are reasons for caution, not a current correction factor. Nor do the permitted observations identify a representative October turnaround distribution, national backlog stock, current backlog-dump share, or occurrence-week revision triangle. Suspected-event stocks cannot substitute for those quantities.

Current context supports uneven reporting. On 18 October, North Kivu's reported data completeness for its case-management channel was 71%, with named zones missing; responses to point-of-control alerts were described as delayed in the recent entries. South Ubangi alert data remained unavailable on 17 October even as contact-follow-up data returned. On 18 October Ituri's ambulance-movement reporting ratio was 18/33, or `18/33=6/11≈54.5%`. These channels are not completeness measures for confirmed cases or deaths, and no numerical fraction is inferred from them. The Bas-Uele description explicitly records delayed community-death alerts on 4 October and continued low reporting on 12 October. Provider non-payment and attacks interfering with investigations support uncertainty about persistent delays, while the latest daily national counts show that reporting continues.

The four main elicitation decisions are:

- **Same-week completeness:** central values of .380 for cases and .260 for deaths (one minus U). These are subjective judgments grounded in weekly right-truncation, persistent reporting friction and the prior, not fitted estimates. The totals alone cannot identify them.
- **Catch-up in weeks 1–2:** retain case fractions .250 and .150 and death fractions .230 and .170. Historical capacity expansion and backlog clearance support appreciable early catch-up. Increased capacity can both shorten delays for new events and release old reports, so report growth alone does not identify improvement.
- **Weeks 3–4 and later:** retain case fractions .090 and .040 and death fractions .120 and .070; allocate .090 cases and .150 deaths beyond four weeks. Access and data-integration problems support a long tail. Death attribution can follow the death date by longer than case confirmation follows onset; the community-death alert evidence supports separate death parameters. No incubation period, onset-to-death interval or never-reported mass is added to this delay distribution.
- **Uncertainty and dependence:** retain broad prior support and use the coherent linear scenarios below. The very uncertain national impact of new disruptions does not warrant narrow intervals or a large center shift. The distribution is elicited, not empirically calibrated. The simple dependence does not represent every possible redistribution between arrival weeks.

Exact scenario construction and traceability of every CSV value

For each metric, let a scenario rank z be uniform on **[−10,10]**. Every reporting bin is linear between the following endpoint and central scenarios. U is initially unreported; L1–L4 are incremental reports during the following weeks; R is reported after week +4. All bins are fractions of the eventual confirmed occurrence cohort. R has no mass on never reporting; its timing after +4 is unspecified.

| Metric, rank | Reported by Sunday | L1 | L2 | L3 | L4 | R | U |
|---|---:|---:|---:|---:|---:|---:|---:|
| cases, −10 | .630 | .180 | .100 | .050 | .020 | .020 | .370 |
| cases, 0 | .380 | .250 | .150 | .090 | .040 | .090 | .620 |
| cases, +10 | .130 | .320 | .200 | .130 | .060 | .160 | .870 |
| deaths, −10 | .510 | .190 | .130 | .090 | .040 | .040 | .490 |
| deaths, 0 | .260 | .230 | .170 | .120 | .070 | .150 | .740 |
| deaths, +10 | .010 | .270 | .210 | .150 | .100 | .260 | .990 |

The uniform rank and bounded support are judgment calls. Within each metric, all late bins and U increase with the same rank, giving perfect positive rank dependence. More initially missing events increase every later bin, especially the long tail; this construction excludes swapping mass between weeks at fixed U. Independent case and death ranks can complete the cross-metric joint distribution; cross-metric dependence is not identified or needed for these marginal outputs.

Let Sk = U−(L1+...+Lk). For every output row the quantile at probability p is **Q(p)=b+a(20p−10)**. The following table specifies every fraction cell in the CSV exactly:

| Metric | Quantity | Horizon | b | a |
|---|---|---|---:|---:|
| cases | unreported_this_week | 0 | .620 | .025 |
| cases | late_report_fraction | +1 | .250 | .007 |
| cases | late_report_fraction | +2 | .150 | .005 |
| cases | late_report_fraction | +3 | .090 | .004 |
| cases | late_report_fraction | +4 | .040 | .002 |
| cases | still_unreported_fraction | +1 | .370 | .018 |
| cases | still_unreported_fraction | +2 | .220 | .013 |
| cases | still_unreported_fraction | +3 | .130 | .009 |
| cases | still_unreported_fraction | +4 | .090 | .007 |
| deaths | unreported_this_week | 0 | .740 | .025 |
| deaths | late_report_fraction | +1 | .230 | .004 |
| deaths | late_report_fraction | +2 | .170 | .004 |
| deaths | late_report_fraction | +3 | .120 | .003 |
| deaths | late_report_fraction | +4 | .070 | .003 |
| deaths | still_unreported_fraction | +1 | .510 | .021 |
| deaths | still_unreported_fraction | +2 | .340 | .017 |
| deaths | still_unreported_fraction | +3 | .220 | .014 |
| deaths | still_unreported_fraction | +4 | .150 | .011 |

The columns `lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90` map to percentiles `5,10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,85,90,95`, hence z values `−9,−8,−7,−6,−5,−4,−3,−2,−1,0,1,2,3,4,5,6,7,8,9`. Each row starts at b−9a and increases by a eighteen times to b+9a. No rounding beyond the displayed three decimals is needed. Thus the constants and rank rule reconstruct every CSV fraction, including every central interval.

Examples worked by hand: case U lo90 is `.620−9×.025=.620−.225=.395`, and hi90 is `.620+.225=.845`. Death U lo90 is `.740−.225=.515`, and hi90 is `.740+.225=.965`. Case L1 starts `.250−9×.007=.187`, then `.194,.201,...,.313`. Death S2 lo70 is `.340−7×.017=.340−.119=.221`. Death S1 hi40 is `.510+4×.021=.594`. Case R lo50 is `.090−5×.007=.055`; death R hi90 is `.150+9×.011=.249`.

Conservation and residual arithmetic, by hand:

- Cases: `.250+.150+.090+.040+.090=.620`. Slopes sum to `.007+.005+.004+.002+.007=.025`. Therefore U equals the sum of all five late bins for every z. S1 is `(.620−.250)+(.025−.007)z=.370+.018z`; subsequent subtraction gives S2=`.220+.013z`, S3=`.130+.009z`, S4=`.090+.007z`.
- Deaths: `.230+.170+.120+.070+.150=.740`. Slopes sum to `.004+.004+.003+.003+.011=.025`. S1 is `.510+.021z`, S2=`.340+.017z`, S3=`.220+.014z`, S4=`.150+.011z`.
- Endpoint cases: `.180+.100+.050+.020+.020=.370`; `.320+.200+.130+.060+.160=.870`. Endpoint deaths: `.190+.130+.090+.040+.040=.490`; `.270+.210+.150+.100+.260=.990`. Adding same-week reporting gives one on each path.

Quantiles generally do not add. In this particular common-rank linear construction they do, because all reported quantities are increasing functions of the same rank. Consequently conservation is exact at all listed quantiles and at the medians as well as on every scenario path. Residuals are derived rather than elicited separately.

Interpretation and implied counts for context

Median initially missing fractions are **.620 cases, central 90% [.395,.845]**, and **.740 deaths, central 90% [.515,.965]**. The case median incremental fractions for weeks +1 through +4 are **.250,.150,.090,.040**, leaving residuals **.370,.220,.130,.090**. The death increments are **.230,.170,.120,.070**, leaving **.510,.340,.220,.150**. These are unconditional fractions of the eventual cohort, not conditional fractions of the remaining backlog.

At the median, among initially delayed case reports, `.400/.620=20/31≈64.5%` arrive within two weeks and `.530/.620=53/62≈85.5%` within four. Among initially delayed death reports, `.400/.740=20/37≈54.1%` arrive within two weeks and `.590/.740=59/74≈79.7%` within four. By +4, 91% of the eventual case cohort and 85% of the eventual death cohort have been reported. The remaining 9% and 15% are very late reports.

The actual eventual cohort sizes C and D are unidentified. Conditional median late counts are `(.250C,.150C,.090C,.040C)` and `(.230D,.170D,.120D,.070D)`, with `.090C` and `.150D` arriving after +4. For scale only, suppose the eventual occurrence-cohort sizes equal this week's report flows: **C=486 and D=221**. This is an explicit illustrative assumption, not an estimated denominator, count forecast, or inference that these report increments belong to this occurrence cohort.

| Hypothetical cohort | Initially missing | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
|---|---:|---:|---:|---:|---:|---:|
| C=486 | 486×.620=301.32 | 486×.250=121.50 | 486×.150=72.90 | 486×.090=43.74 | 486×.040=19.44 | 486×.090=43.74 |
| D=221 | 221×.740=163.54 | 221×.230=50.83 | 221×.170=37.57 | 221×.120=26.52 | 221×.070=15.47 | 221×.150=33.15 |

Hand checks: case late counts `121.50+72.90=194.40`, `+43.74=238.14`, `+19.44=257.58`, `+43.74=301.32`. Death late counts `50.83+37.57=88.40`, `+26.52=114.92`, `+15.47=130.39`, `+33.15=163.54`. These fractional count illustrations are conditional on hypothetical cohort sizes. Neither cumulative anchors nor weekly report flows are divided by same-week completeness, which would mix occurrence cohorts.

Manual self-check and limitations

The CSV uses the exact requested 27-column header: eight identifying fields and 19 fraction fields. It has 18 rows, nine per metric: one U at horizon 0, four L rows and four S rows at +1 through +4. All fractions have three decimal places and all dates follow the frame above. Positive a in every row guarantees ascending quantiles and nested intervals. Endpoint scenarios are in [0,1]; linear interpolation preserves those bounds. Every Lk is nonnegative throughout the support, so Sk never increases with k and never exceeds U, on paths or at any listed quantile.

Additional hand checks at the outer reported quantiles:

- Cases, 5th percentile: `.395=.187+.105+.054+.022+.027`; residuals `.208,.103,.049,.027`.
- Cases, 95th percentile: `.845=.313+.195+.126+.058+.153`; residuals `.532,.337,.211,.153`.
- Deaths, 5th percentile: `.515=.194+.134+.093+.043+.051`; residuals `.321,.187,.094,.051`.
- Deaths, 95th percentile: `.965=.266+.206+.147+.097+.249`; residuals `.699,.493,.346,.249`.

The dominant uncertainty is identification: cumulative report counts and qualitative surveillance summaries cannot measure this occurrence cohort's delay distribution. The central values, support, small update and allocation across weeks are explicit judgments; the intervals are subjective uncertainty intervals, not calibrated confidence intervals. Perfect rank dependence simplifies arrival-week uncertainty, and unmeasured geographic variation and changes in the composition of eventually reported events could alter the result. This deliverable excludes never-reported cases and deaths, other-country forecasting and operational biological or clinical details.
