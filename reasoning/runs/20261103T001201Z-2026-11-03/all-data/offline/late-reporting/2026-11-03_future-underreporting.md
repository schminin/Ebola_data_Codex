DRC reporting-delay / backfill nowcast, issued 3 November 2026

The runtime contract fixes forecast_date at 2026-11-03 and the information cutoff at 2026-11-03T00:50:55Z. The target is the occurrence cohort of 26 October–1 November 2026: cases with symptom onset, and deaths with date of death, in that interval, conditional on eventual reporting as confirmed. current_week_ending is Sunday 2026-11-01. Never-reported events are excluded. The residual after four weeks consists entirely of reports that eventually arrive.

The reference file `data/processed/DRC_numerical_data_daily.csv` ends on 2026-10-31. Its cumulative confirmed anchors are 10,467 cases and 5,103 deaths. Both metrics have a value on that date, which is anchor_date. These national cumulative counts are not occurrence-cohort denominators. The Sunday endpoint is unobserved; it is not assigned zero reports. Horizon 0 targets reporting by Sunday, not Saturday or the issue time.

| Horizon | Reporting window | horizon_week_ending, also horizon_date |
|---|---|---|
| 0 | Through 1 November | 2026-11-01 |
| +1 | 2–8 November | 2026-11-08 |
| +2 | 9–15 November | 2026-11-15 |
| +3 | 16–22 November | 2026-11-22 |
| +4 | 23–29 November | 2026-11-29 |

The deliverable is `forecasts/future_underreporting/2026-11-03.csv`. Discovery found the 27 October prior and no same-date deliverable or reasoning file, so no suffix is required. All subtraction, multiplication, ratios, scenario construction and quantiles below were calculated by hand. Tools only listed, searched, read and wrote literal files; no calculation scripts, external retrieval or Git commands were used.

Evidence and cutoff discipline

The current aggregate summary files contain updates later than the September-named run files. Their screening histories extend to the 31 October INSP report and a 1 November regional report. The INSP report histories date publication of the 31 October report to 1 November, before the cutoff. Screening and access dates are not publication dates. News used here is dated no later than 2 November; a 3 November access label is not treated as a new observation. Undated dashboard descriptions are not assigned an assumed publication time. The old metadata checked_at and the mobility README's September runtime do not replace this run's contract.

Only high-level population-surveillance findings are used from mixed sources. Operational biological and clinical material is excluded from the model and this document. Other-country findings do not alter this DRC forecast. URLs in repository summaries were not followed.

| Repository material actually read or selectively inspected | Relevant finding and use |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv`, full series | Reference counts, including latest daily and weekly differences below. No symptom-onset dates, death-occurrence dates or publication-vintage columns. The 30 October confirmed-death field is blank. |
| `data/processed/DRC_numerical_data_daily_metadata.json`, latest fallback and conflict entries | INSP report 170 provides the 31 October endpoint. Cached upstream series end on 29 October. A one-case parser/reference disagreement on 11 October is retained below. |
| `data/processed/outdated_INSP_reports.csv` | Report-replacement log ends with an October replacement of an earlier report; it supplies no numerical occurrence-week revision triangle. |
| `data/spread-summaries/spread_summary.json`, selected national reporting sentences | Historical May backlog clearance and July retrospective reconciliation. Explicitly describes daily notifications without individual onset dates. Historical geographical reallocation alone does not create additional national cases or deaths. |
| `data/context-summaries/context_summary.json`, selected recent surveillance passages, especially lines 26921, 29041 and 29777 | South Ubangi alert reporting alternates between available and unavailable during 27–31 October; North Ubangi alert data are absent on 30 October. The 27 October Tshopo report describes a health-worker strike disrupting surveillance and contact follow-up, with onset and cause unspecified. Other selected passages describe threats to teams and uneven reporting. These support delayed catch-up, without quantifying the affected share of the national cohort. |
| `data/npi-summaries/npi_summary.json`, selected high-level reporting/capacity statements and latest report dates | Historical expansion of reporting capacity coexisted with backlogs and data-integration limitations. Recent entries do not provide a measured national October reporting-delay distribution. No operational detail is retained. |
| `data/pharma-summaries/pharma_summary.json`, final DRC entry and report history | The 31 October Tshopo entry was published 1 November and describes reduced use of public-health services, without a measured delay effect. No pharmaceutical parameter is used. |
| `data/context-summaries/screened_reports.json`, `data/spread-summaries/screened_reports.json`, `data/npi-summaries/screened_reports.json`, `data/pharma-summaries/screened_reports.json` | Recency checks only; screening is not independent epidemiological evidence. |
| `data/web_research/effectiveness_summary.json`, latest descriptions, especially lines 2954, 2991 and 3105–3188 | News dated 31 October and 1 November describes severe Bafwasende disruption and staff departures; a 30 October account describes a work stoppage beginning 29 October, without confirmed resumption. Historical strike lists cannot establish recovery merely because fewer sites are named. Neither national reporting impact nor transmission effects are measured. |
| `data/web_research/acceptance_summary.json`, final descriptions including lines 3712 and 3750 | Reports of hostility coexist with a 1 November local assessment of better adherence in Nia-Nia. Neither supplies a representative acceptance trend or a national reporting-delay fraction. No numerical acceptance multiplier. |
| `data/web_research/other_findings_summary.json`, latest entries | Reports of a late-October attack differ on timing and damage; local death allegations lack confirmed attribution and consistent windows. A 2 November account of a 28–30 October review does not establish implementation of its decisions. These do not revise confirmed reference counts or prove reporting recovery. |
| `data/web_research/flexible_summary.json`, selected epidemiological/model summaries at lines 3861, 4129, 4181 and final entries | A 16 October development-manuscript summary calls delay/ascertainment assumptions poorly informed. An 8 October article interprets changing confirmed fatality patterns as progressive reclassification. The modeling-hub description advertises delay data but supplies no usable numerical delay table here and lacks an established publication date; no external data are retrieved. Other final entries do not measure reporting delays. |
| `data/processed/README_bdbv2026_mobility_data.md`; first five lines of `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/raw/drc-bvd_ituri-cohort_subscriber-days-2026_06_08-v1.0-external.csv`; mobility directory inventory | The README describes static routes, historical displacement, March/April relocations and May/June subscriber presence. Actual subscriber-day observations were inspected. These are not October reporting-delay observations; no mobility-to-delay or cross-border multiplier is applied. |
| `reasoning/2026-10-27_future-underreporting.md` and `prior_forecasts/future_underreporting/2026-10-27.csv` | Previous elicited distribution, used as a prior and compared with newly available aggregate reporting below. It is not independent outbreak evidence. |

Hand arithmetic from the reference series

| Endpoint | Cumulative cases | Cumulative deaths | Difference from preceding listed Sunday |
|---|---:|---:|---|
| 4 October | 8,603 | 4,148 | Baseline |
| 11 October | 9,066 | 4,381 | 9,066−8,603=463 cases; 4,381−4,148=233 deaths |
| 18 October | 9,552 | 4,602 | 9,552−9,066=486; 4,602−4,381=221 |
| 25 October | 10,060 | 4,887 | 10,060−9,552=508; 4,887−4,602=285 |
| 31 October, Saturday | 10,467 | 5,103 | 10,467−10,060=407; 5,103−4,887=216, only six reporting days |

The latest daily report increments are calculated without filling missing observations:

| Date | Cases | Deaths |
|---|---|---|
| 26 October | 10,141−10,060=81 | 4,928−4,887=41 |
| 27 October | 10,193−10,141=52 | 4,960−4,928=32 |
| 28 October | 10,274−10,193=81 | 4,992−4,960=32 |
| 29 October | 10,351−10,274=77 | 5,026−4,992=34 |
| 30 October | 10,414−10,351=63 | Missing |
| 31 October | 10,467−10,414=53 | 5,103−5,026=77 across 30–31 October, not a one-day increment |

Hand sums: cases `81+52=133`, `+81=214`, `+77=291`, `+63=354`, `+53=407`; deaths `41+32=73`, `+32=105`, `+34=139`, `+77=216`. The largest one-day case addition is 81, or `81/407≈0.199` of the six-day flow. No inspected source attributes that addition to a backlog dump. The two-day death change cannot be used as evidence of a one-day dump either.

A complete rolling seven-day reporting interval, 25–31 October, is `10,467−9,964=503` cases and `5,103−4,841=262` deaths. Checks: the newly available 25 October increments are `10,060−9,964=96` and `4,887−4,841=46`; thus `96+407=503`, `46+216=262`. The preceding rolling interval used in the prior, 18–24 October, remains `9,964−9,455=509` and `4,841−4,561=280`. Differences are `503−509=−6` cases and `262−280=−18` deaths. These modest aggregate changes do not distinguish incidence, surveillance coverage or delayed reporting; they are not proof that the occurrence cohort is more complete.

The clearer historical backfill signal is July reconciliation. The reference totals give `3,262−2,423=839` case reports and `1,437−967=470` death reports between 19 and 26 July. The spread summary identifies 272 cases and 174 deaths through retrospective reconciliation. Ratios by hand are `272/839≈0.324` and `174/470≈0.370`. These describe components of historical report flow, not the fraction of an October occurrence cohort initially missing. They support the possibility of substantial backfill and separate death attribution; they do not directly calibrate U.

Source disagreements are not silently averaged. The spread narrative's 28/29 May case increments are 84/54, whereas the reference differences are `210−125=85` and `263−210=53`; both pairs sum to 138. Metadata records 9,065 parser cases versus the reference 9,066 on 11 October. All arithmetic uses the reference series. News tallies with unmatched cutoffs and unconfirmed local deaths are excluded. Previously counted deaths subsequently assigned to geographical areas are not added again to the national total.

Prior comparison and update

The 27 October forecast concerned occurrences during 19–25 October and anchored at 24 October, 9,964 cases and 4,841 deaths. Its quoted 4, 11, 18 and 24 October endpoints still agree with the current file; this detects no revision at those comparison points, not an absence of all record revisions. The newly available 25 October reports close its occurrence week. The 407 cases and 216 deaths reported during 26–31 October cover six days of that prior cohort's first late-reporting week, which ends 1 November.

Those 407/216 reports combine older cohorts, the prior cohort and current-week occurrences. No onset/death-date allocation or eventual cohort denominator is available, so they cannot score the prior's U=.620/.740, L1=.230/.210, or S1=.390/.530. In particular, all 503/262 reports since its Saturday anchor cannot be assigned to its late-reporting week. No empirical coverage or accuracy claim is made.

After reassessment I retain the prior's broad U distribution: there is no quantitative national evidence to move initial completeness up or down. Newly described Tshopo surveillance interruptions and Bafwasende disruption reinforce persistence beyond a short catch-up window. I make a small judgmental timing adjustment on every path: transfer .010 of each eventual cohort from +1 to after +4. Cases L1 `.230−.010=.220`, tail `.110+.010=.120`; deaths L1 `.210−.010=.200`, tail `.170+.010=.180`. Weeks +2–+4 remain unchanged. The associated residuals at every horizon increase by .010.

This one-percentage-point stress adjustment is not an estimated strike effect. Reports may overlap disruptions already reflected in the prior; the exposed national share and duration are unknown. That overlap, continued national notifications, and intermittent restoration of provincial reports argue against a larger adjustment or automatic upward drift in U. Persistence of the prior's substantial uncertainty is deliberate, not evidence of validation.

Truncation, delay shape and judgment calls

The absent Sunday observation creates an endpoint-availability gap. Separately, late-week occurrences have little time to enter that week's confirmed notifications. The target is completeness by Sunday even though Sunday is unobserved. Missing Sunday is not converted into a one-seventh delay penalty. Publication of Saturday's report on Sunday is source-publication lag, not an observed individual onset-to-report interval; within-day timestamps are unavailable, so the series' notification-date convention is used.

The permitted evidence does not establish an explicit national incomplete-epi-week flag for this cohort, a current onset-versus-report gap, a representative current turnaround distribution, a current national backlog stock, a current confirmed backlog-dump fraction, or an occurrence-week revision triangle. Historical reporting expansion could both accelerate catch-up and reveal older events; no October capacity gain is assigned a numerical effect. Suspected-event stocks and activity-report completeness are not denominators for this forecast.

The median choice U=.620 for cases means .380 are reported by Sunday. For deaths U=.740 means .260. These are elicited assumptions anchored by the prior, the short time available to late-week events, historical reconciliation and ongoing interruptions; they are not fitted estimates. General epidemiological reasoning supports more persistent retrospective attribution for deaths. The case late bins decline more steeply than the death bins, allowing prompt catch-up plus a substantial longer tail. The exact allocations, uniform uncertainty rank, support limits and stress adjustment are all judgment calls; the evidence supports their direction and wide uncertainty rather than their decimal precision.

Coherent scenario distribution and reconstruction of every CSV value

For each metric let z be uniformly distributed on [−10,10]. The three paths below specify endpoints and center; all other paths are linear interpolations. U is unreported by Sunday, Lk is the incremental fraction reported in week +k, and R is the fraction arriving after +4. The latter has no never-reported mass; eventual timing within the after-four-week category is unspecified.

| Metric / z | Reported by Sunday | L1 | L2 | L3 | L4 | R | U |
|---|---:|---:|---:|---:|---:|---:|---:|
| cases / −10 | .630 | .150 | .100 | .050 | .020 | .050 | .370 |
| cases / 0 | .380 | .220 | .150 | .090 | .040 | .120 | .620 |
| cases / +10 | .130 | .290 | .200 | .130 | .060 | .190 | .870 |
| deaths / −10 | .510 | .160 | .130 | .090 | .040 | .070 | .490 |
| deaths / 0 | .260 | .200 | .170 | .120 | .070 | .180 | .740 |
| deaths / +10 | .010 | .240 | .210 | .150 | .100 | .290 | .990 |

Within a metric all late bins share a rank: more initially missing events increase every late bin, with considerable extra mass in the tail. This is perfect positive rank dependence. It does not represent swaps between arrival weeks at fixed U, an important simplification. Independent case/death ranks complete the joint distribution; their actual dependence is unidentified and does not affect the requested marginal quantiles.

For each row write `X=b+a z`. Define `Sk=U−(L1+...+Lk)`; then S4=R. The following coefficients reconstruct every fraction in the CSV:

| Metric | Quantity | Horizon | b | a |
|---|---|---|---:|---:|
| cases | unreported_this_week | 0 | .620 | .025 |
| cases | late_report_fraction | +1 | .220 | .007 |
| cases | late_report_fraction | +2 | .150 | .005 |
| cases | late_report_fraction | +3 | .090 | .004 |
| cases | late_report_fraction | +4 | .040 | .002 |
| cases | still_unreported_fraction | +1 | .400 | .018 |
| cases | still_unreported_fraction | +2 | .250 | .013 |
| cases | still_unreported_fraction | +3 | .160 | .009 |
| cases | still_unreported_fraction | +4 | .120 | .007 |
| deaths | unreported_this_week | 0 | .740 | .025 |
| deaths | late_report_fraction | +1 | .200 | .004 |
| deaths | late_report_fraction | +2 | .170 | .004 |
| deaths | late_report_fraction | +3 | .120 | .003 |
| deaths | late_report_fraction | +4 | .070 | .003 |
| deaths | still_unreported_fraction | +1 | .540 | .021 |
| deaths | still_unreported_fraction | +2 | .370 | .017 |
| deaths | still_unreported_fraction | +3 | .250 | .014 |
| deaths | still_unreported_fraction | +4 | .180 | .011 |

The quantile formula is `Q(p)=b+a(20p−10)`. The CSV columns `lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90` are percentiles `5,10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,85,90,95`. Thus their z values are `−9,−8,−7,−6,−5,−4,−3,−2,−1,0,1,2,3,4,5,6,7,8,9`. Each row starts at b−9a and increases by a eighteen times. All values terminate at three decimals, so no rounding correction is needed.

Worked hand examples: case U lo90 `.620−9×.025=.395`, hi90 `.620+.225=.845`; death U bounds `.740−.225=.515`, `.740+.225=.965`. Case L1 begins `.220−.063=.157`, then `.164,.171,...,.283`. Case S2 lo70 is `.250−7×.013=.159`. Death S1 hi40 is `.540+4×.021=.624`. Death R hi90 is `.180+9×.011=.279`. The formula and coefficient table specify every other displayed value without an unreported fitting step.

Hand derivation of conservation:

- Cases: intercepts `.220+.150+.090+.040+.120=.620`; slopes `.007+.005+.004+.002+.007=.025`. Therefore U=L1+L2+L3+L4+R on every path. Subtract L1: S1=`(.620−.220)+(.025−.007)z=.400+.018z`; subtract L2: S2=`.250+.013z`; then S3=`.160+.009z` and S4=`.120+.007z`.
- Deaths: intercepts `.200+.170+.120+.070+.180=.740`; slopes `.004+.004+.003+.003+.011=.025`. Subtraction gives S1=`.540+.021z`, S2=`.370+.017z`, S3=`.250+.014z`, S4=`.180+.011z`.
- Endpoint checks: cases `.150+.100+.050+.020+.050=.370` and `.290+.200+.130+.060+.190=.870`; deaths `.160+.130+.090+.040+.070=.490` and `.240+.210+.150+.100+.290=.990`. In every scenario, adding reported-by-Sunday gives one.

Quantiles generally do not add. Here every quantity is an increasing function of the same within-metric rank, so same-rank quantiles do add. The conservation identities hold exactly at the reported quantiles and medians, as well as on every interpolated scenario. This property follows from the dependence assumption, not from a general rule about uncertainty intervals.

Interpretation and conditional counts

Median U is .620 for cases (central 90% [.395,.845]) and .740 for deaths ([.515,.965]). Median incremental late fractions in weeks +1 through +4 are cases `.220,.150,.090,.040` and deaths `.200,.170,.120,.070`. Median residual sequences are cases `.400,.250,.160,.120` and deaths `.540,.370,.250,.180`, always expressed as shares of the whole eventual cohort.

Cases: first-two-week arrivals `.220+.150=.370`; `.370/.620=37/62≈59.7%` of initially late reports. Four-week arrivals `.220+.150+.090+.040=.500`; `.500/.620=25/31≈80.6%` of initially late reports. Deaths: first-two-week arrivals `.200+.170=.370`; `.370/.740=1/2=50%`. Four-week arrivals `.200+.170+.120+.070=.560`; `.560/.740=28/37≈75.7%`. By +4 the cumulative reported shares are `1−.120=.880` for cases and `1−.180=.820` for deaths; the remainder arrives later.

Actual eventual cohort totals C and D are not identifiable here. Conditional median late counts are `(.220C,.150C,.090C,.040C)` and `(.200D,.170D,.120D,.070D)`, with `.120C` and `.180D` after +4. For scale only, suppose C=503 and D=262, equal to the rolling seven-day report flows calculated above. This is a hypothetical denominator assumption, not an estimated occurrence cohort or a four-week count forecast. Dividing mixed-cohort report flow or the cumulative anchors by same-week completeness would not recover the target denominator.

| Hypothetical cohort | Initially missing | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
|---|---:|---:|---:|---:|---:|---:|
| C=503 | 503×.620=311.86 | 503×.220=110.66 | 503×.150=75.45 | 503×.090=45.27 | 503×.040=20.12 | 503×.120=60.36 |
| D=262 | 262×.740=193.88 | 262×.200=52.40 | 262×.170=44.54 | 262×.120=31.44 | 262×.070=18.34 | 262×.180=47.16 |

Hand sums: cases `110.66+75.45=186.11`, `+45.27=231.38`, `+20.12=251.50`, `+60.36=311.86`; deaths `52.40+44.54=96.94`, `+31.44=128.38`, `+18.34=146.72`, `+47.16=193.88`.

Manual self-check and limitations

The CSV has the requested 27-column header: eight identifying columns and nineteen fraction columns. Its eighteen rows comprise nine per metric: one U at 0, four L and four S at +1 through +4. DRC is the only country; all fractions have three decimals. Dates advance in seven-day steps from 1 November.

Every slope a is positive, proving ordered quantiles and nested central intervals. Endpoint scenario fractions lie in [0,1], so all interpolations do too. Every Lk is nonnegative throughout the support, proving that Sk is non-increasing in k and no greater than U on every path and at every reported quantile. Outer-quantile checks by hand are:

- Cases, 5th: `.395=.157+.105+.054+.022+.057`; residuals `.238,.133,.079,.057`.
- Cases, 95th: `.845=.283+.195+.126+.058+.183`; residuals `.562,.367,.241,.183`.
- Deaths, 5th: `.515=.164+.134+.093+.043+.081`; residuals `.351,.217,.124,.081`.
- Deaths, 95th: `.965=.236+.206+.147+.097+.279`; residuals `.729,.523,.376,.279`.

The central limitation is non-identifiability from notification-date aggregates. Missing Sunday data, unknown geographical exposure to interruptions, unclear catch-up timing, changing ascertainment among eventual reports, and lack of empirical cohort validation all remain. The one-rank construction understates the diversity of possible delay shapes conditional on a fixed U; wide initial-completeness and tail ranges partly accommodate uncertainty but are not empirical coverage guarantees. Three-decimal output is formatting, not measurement precision. This is solely a reporting-delay/backfill nowcast for the most recent occurrence week among eventually confirmed reports; never-reported cases and deaths belong to the separate underreporting task.
