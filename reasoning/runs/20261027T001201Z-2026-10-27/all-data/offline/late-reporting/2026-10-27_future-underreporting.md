DRC reporting-delay / backfill nowcast — 27 October 2026

The pipeline runtime contract sets forecast_date to **2026-10-27** and the information cutoff to **2026-10-27T00:39:54Z**. The target occurrence cohort is cases with symptom onset, and deaths with date of death, during **19–25 October 2026**, conditional on eventual reporting as confirmed. The current_week_ending is Sunday **2026-10-25**. Never-reported events are excluded from every denominator and scenario; the after-four-week residual consists entirely of eventual reports.

The reference series, `data/processed/DRC_numerical_data_daily.csv`, ends on **2026-10-24**, with **9,964 cumulative confirmed cases and 4,841 cumulative confirmed deaths**. These define anchor_date and the metric anchors. They are not cohort denominators. Horizon 0 means reporting by 25 October, despite the missing Sunday observation. Horizons +1,+2,+3,+4 have horizon_week_ending, also horizon_date, **2026-11-01, 2026-11-08, 2026-11-15, 2026-11-22**. The corresponding reporting windows are 26 October–1 November, 2–8 November, 9–15 November, and 16–22 November.

Deliverables are `forecasts/future_underreporting/2026-10-27.csv` and this reasoning file. Discovery found only the 20 October prior, and no current-date output, so no rerun suffix was needed. All arithmetic and scenario values were calculated by hand. Tools were used only to discover, select and read repository text, and to write/read literal deliverables. No calculation code, scripts, external retrieval or Git commands were used.

Evidence read and cutoff discipline

The cumulative series is the authority for counts. The current aggregate summaries contain October updates newer than their dated September run files. Screening histories in all four summary directories extend through the 24 October INSP report, screened 26 October. The selected report histories date publication of that report to 25 October. Screening/access dates do not establish publication dates; substantive news used here is dated no later than 26 October, before the cutoff. The old metadata checked_at and the mobility README's September runtime are not this run's issue time. No later event is treated as observed.

Only population-level reporting findings from mixed sources enter the reasoning. Operational biological or clinical material is excluded. Repository URLs were not visited. Undated items and other-country observations do not adjust this DRC delay forecast.

| Repository evidence actually inspected | Finding and use |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` | Cumulative reference series through 24 October; latest daily and weekly differences below. Blank confirmed fields on 7–8 October remain missing. There are no occurrence dates or publication-vintage columns. |
| `data/processed/DRC_numerical_data_daily_metadata.json` | Latest endpoint is the 24 October INSP fallback, report 163. The cached GitHub endpoint stops at 21 October. Metadata retains 9,066 reference cases versus 9,065 parser cases for 11 October. |
| `data/processed/outdated_INSP_reports.csv` | Report-replacement log ends with the 4 October replacement of the 1 October report. This does not supply a numerical cohort-revision triangle. |
| `data/spread-summaries/spread_summary.json`, selected national-description sentences at line 9 | Historical backlog clearance; 272 cases and 174 deaths attributed to retrospective reconciliation in the July update; latest dates are notification dates without individual onset dates. Latest national date is 24 October. |
| `data/context-summaries/context_summary.json`, selected reporting passages at lines 22552, 25345, 25800, 26232, 26384, 27043, 27622 and 28237 | Bas-Uele alert data absent on 24 October; historical low and delayed community-death alerts there; weak Ituri submissions, partly associated with a Bunia strike; South Ubangi submission gaps; continued access disruption in Bafwasende; North Ubangi alerts absent on 21 October but restored on 24 October. Deaths awaiting geographical assignment were already counted nationally. |
| `data/npi-summaries/npi_summary.json`, selected high-level clauses at line 2518 and latest dated entries | Historical expansion of reporting capacity coexisted with delayed result reporting and weak data integration. Latest activity entries offer no measured national October delay distribution. No operational methods are retained or used. |
| `data/pharma-summaries/pharma_summary.json`, final October entries, and `data/pharma-summaries/screened_reports.json` | Observations extend through 24 October, published 25 October, but do not measure national reporting delay. No pharmaceutical parameter adjustment. |
| `data/context-summaries/screened_reports.json`, `data/spread-summaries/screened_reports.json`, `data/npi-summaries/screened_reports.json` | Discovery and recency checks, not independent outbreak measurements. |
| `data/web_research/effectiveness_summary.json`, final Nia-Nia entry | Actualite.cd (25 October) and Radio Okapi (24 October) report an indefinite strike suspending surveillance and community engagement in Nia-Nia. They disagree on its start: 22 versus 23 October. Interruption is documented; its national magnitude and duration are not. |
| `data/web_research/other_findings_summary.json`, final entries | 24 October reports describe threatened stoppages in Rwampara and Kasenyi, without establishing they occurred. The 26 October news-tally comparison lacks a common cutoff; it cannot revise the reference series. Alleged payment irregularities are not established facts. |
| `data/web_research/acceptance_summary.json`, final DRC entries | A 26 October Wapinda account does not establish motives or timing of an individual's departure; a 19 October Bunia expression of distrust is not population-level prevalence. Neither is assigned a national delay effect. Uganda social-media material is excluded from this DRC forecast. |
| `data/web_research/flexible_summary.json`, selected final epidemiological/model-summary entries | A 16 October development-manuscript summary identifies poorly informed ascertainment and delay assumptions. An 8 October publication interprets changing confirmed fatality patterns as progressive reclassification. These support uncertainty and metric separation, not a measured delay fraction. Recent dashboard descriptions lack publication dates and do not supply a usable cohort-delay estimate; no quantitative adjustment is taken from them. |
| `data/processed/README_bdbv2026_mobility_data.md`; `data/raw/bdbv2026_mobility_data/manifest.json`; header and first four rows of `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/raw/drc-bvd_ituri-cohort_subscriber-days-2026_06_08-v1.0-external.csv` | Inventory and actual mobility observations inspected. The available material comprises static routes, historical displacement, March/April relocation estimates and May/June subscriber presence. None measures October reporting delays. No mobility-to-delay multiplier or cross-border adjustment. |
| `reasoning/2026-10-20_future-underreporting.md`; `prior_forecasts/future_underreporting/2026-10-20.csv` | Previous elicited distribution, not new evidence. Its occurrence cohort and current observable follow-up are compared below. |

Hand arithmetic from the reference counts

| Reporting endpoint | Cases | Deaths | Change from previous listed Sunday |
|---|---:|---:|---|
| 27 September | 8,116 | 3,924 | baseline |
| 4 October | 8,603 | 4,148 | 8,603−8,116=487 cases; 4,148−3,924=224 deaths |
| 11 October | 9,066 | 4,381 | 9,066−8,603=463; 4,381−4,148=233 |
| 18 October | 9,552 | 4,602 | 9,552−9,066=486; 4,602−4,381=221 |
| 24 October, Saturday | 9,964 | 4,841 | 9,964−9,552=412; 4,841−4,602=239, only six reporting days |

The six-day latest interval cannot be compared as if it were a complete Sunday week. Its daily differences are:

| Date | Case subtraction | Death subtraction |
|---|---|---|
| 19 October | 9,637−9,552=85 | 4,646−4,602=44 |
| 20 October | 9,704−9,637=67 | 4,687−4,646=41 |
| 21 October | 9,765−9,704=61 | 4,727−4,687=40 |
| 22 October | 9,816−9,765=51 | 4,757−4,727=30 |
| 23 October | 9,876−9,816=60 | 4,803−4,757=46 |
| 24 October | 9,964−9,876=88 | 4,841−4,803=38 |

Hand sums: cases `85+67=152`, `+61=213`, `+51=264`, `+60=324`, `+88=412`; deaths `44+41=85`, `+40=125`, `+30=155`, `+46=201`, `+38=239`. The last-day case increment is `88/412=22/103≈21.4%` of these six days' reports. The largest death increment is `46/239≈19.2%`. Neither is identified as a backlog dump: occurrence dates are absent.

A complete rolling seven-day report interval, 18–24 October, uses the 17 October endpoints: `9,964−9,455=509` cases and `4,841−4,561=280` deaths. Check: `97+412=509` and `41+239=280`. This interval overlaps the preceding Sunday week; it is used only to illustrate scale, not to estimate a trend independently. Recent reports continue, but the elevated death flow cannot be divided into new deaths versus retrospective attribution.

The historical July reconciliation is a clearer backfill signal. From 19 to 26 July the reference increments are `3,262−2,423=839` cases and `1,437−967=470` deaths. The spread summary attributes 272 and 174 respectively to retrospective reconciliation. Thus `272/839≈0.324` and `174/470≈0.370` of that report flow were reconciled older records. These are historical report-flow components, not October occurrence-cohort missing fractions. They justify substantial possible backfill and a separate death tail, without calibrating either directly.

Two numerical disagreements are preserved. The spread narrative calls the 28/29 May case additions 84/54; reference differences are `210−125=85` and `263−210=53`, both pairs totalling 138. For 11 October, metadata gives 9,065 parser cases against reference 9,066, a one-case difference. All calculations use the reference. Recent news counts with different or unspecified cutoffs are not averaged into it. The unallocated health-zone deaths noted in context are not added again to national totals.

Prior comparison and update

The 20 October forecast targeted 12–18 October, with anchor 18 October at 9,552 cases and 4,602 deaths. Its quoted 27 September, 4 October, 11 October and 18 October endpoints still agree with the current reference file. This limited comparison detects no revision at those endpoints; it does not establish that every historical record is unrevised.

Since that anchor the series has added **412 cases and 239 deaths** through 24 October, as calculated above. These are the first six days of the prior cohort's +1 reporting window, which ends 25 October. They mix the prior cohort, earlier cohorts and the new cohort. There is no onset/death-date allocation and no eventual denominator, so the prior's U=.620/.740, L1=.250/.230, and S1=.370/.510 cannot be scored against observed cohort fill-in. The prior's hypothetical cohort sizes were illustrations, not denominators to which all these new reports may be assigned. No coverage or accuracy claim is possible.

The new Nia-Nia surveillance suspension and Bunia reporting disruption favour a somewhat slower catch-up shape. Restoration of North Ubangi alerts and continued national daily reporting argue against assuming universal reporting failure. I therefore retain the prior's broad initially-missing distributions after reassessment, but move **.020 of each eventual cohort from week +1 to after week +4** on every scenario: case L1 `.250−.020=.230`, tail `.090+.020=.110`; death L1 `.230−.020=.210`, tail `.150+.020=.170`. This is an explicit small judgmental stress adjustment, not an estimated strike effect. The fraction of the national cohort exposed to disruptions and their duration are unknown. There is no automatic weekly upward drift in U simply because old problems persist.

Truncation and delay-shape judgments

The missing 25 October observation creates an endpoint availability gap in addition to occurrence-week right-truncation. Late-week onsets and deaths have little time to be reported by Sunday even if Sunday's notification total were available. Missing Sunday is not zero reporting, and its absence is not evidence that exactly one seventh of the cohort is delayed. The forecast targets Sunday's completeness, not Saturday's or issue-time completeness. Publication on 25 October of the 24 October report is a source-publication lag, not an individual onset-to-report lag. I follow the series' notification-date convention because within-day reporting timestamps are absent.

No inspected current source identifies an explicit national incomplete-epi-week flag for this cohort, a current onset-versus-report gap, a representative October turnaround distribution, a current national backlog stock, or a recent backlog-dump share. The series has no occurrence-week revision triangle. Suspected-event stocks, activity-report coverage, and historical first-detection delays cannot substitute for these missing measurements.

Ituri community-engagement submission coverage on 24 October was ten of 28 zones (`10/28=5/14≈35.7%`), following strike-associated reporting problems. This is coverage of an activity-reporting channel, not confirmed-event completeness; I do not set U to one minus that percentage. Similarly, restored North Ubangi alert reporting does not prove that all delayed confirmations have cleared. Bas-Uele's low/delayed community-death alerts support slower death attribution conditional on eventual reporting, without adding any permanently missed events.

The four main quantitative judgments are:

- Same-week reporting central fractions are **.380 cases and .260 deaths**, leaving U=.620 and .740. Short follow-up within the occurrence week, reporting frictions, historical reconciliation and the prior support these as working judgments. Aggregate counts cannot identify them. Wide central 90% intervals reflect that lack of identification.
- Weeks +1 and +2 retain substantial catch-up: cases **.230,.150**, deaths **.210,.170** of the full eventual cohort. Historical clearance and capacity expansion make early catch-up plausible. Increased capacity can both accelerate new reporting and release old reports; rising report counts alone cannot distinguish these effects.
- Weeks +3,+4 and later are cases **.090,.040,.110**, deaths **.120,.070,.170**. Persistent submission/access problems support a long tail; death attribution is allowed to take longer than case reporting. The new stress adjustment goes to the tail because the suspension's duration is unknown. The exact placement is subjective, not inferred from a measured duration.
- The scenario range, uniform rank and dependence below are elicitation choices. The prior's already broad uncertainty is retained because the new local findings lack weights for a national re-estimation. Intervals are subjective uncertainty intervals, not calibrated confidence intervals. The model does not exhaust uncertainty from reallocating reports among weeks at fixed U.

Coherent scenario distribution and every CSV value

Let z be uniform on **[−10,10]** separately for each metric. Each row is linear in z. U is unreported by Sunday; L1–L4 are incremental late fractions; R is the share arriving after +4. The following endpoint and midpoint paths specify the distribution; linear interpolation gives all intermediate paths.

| Metric and rank | By Sunday | L1 | L2 | L3 | L4 | R | U |
|---|---:|---:|---:|---:|---:|---:|---:|
| cases, −10 | .630 | .160 | .100 | .050 | .020 | .040 | .370 |
| cases, 0 | .380 | .230 | .150 | .090 | .040 | .110 | .620 |
| cases, +10 | .130 | .300 | .200 | .130 | .060 | .180 | .870 |
| deaths, −10 | .510 | .170 | .130 | .090 | .040 | .060 | .490 |
| deaths, 0 | .260 | .210 | .170 | .120 | .070 | .170 | .740 |
| deaths, +10 | .010 | .250 | .210 | .150 | .100 | .280 | .990 |

All late fractions within each metric share the same rank: more initially missing events increase every late bin, especially the tail. This is perfect positive rank dependence. It excludes independent bin perturbations and swaps between weeks at fixed U. Independent case/death ranks define a valid joint distribution across metrics; their actual cross-metric dependence is unidentified and irrelevant to the requested marginal quantiles. R has no never-reported mass; its eventual arrival time after +4 is unspecified.

Define `Sk=U−sum(L1,...,Lk)`. Every output quantile is **Q(p)=b+a(20p−10)**, with b and a below. These coefficients, along with the dates and identifiers above, reconstruct every CSV cell.

| Metric | Quantity | Horizon | b | a |
|---|---|---|---:|---:|
| cases | unreported_this_week | 0 | .620 | .025 |
| cases | late_report_fraction | +1 | .230 | .007 |
| cases | late_report_fraction | +2 | .150 | .005 |
| cases | late_report_fraction | +3 | .090 | .004 |
| cases | late_report_fraction | +4 | .040 | .002 |
| cases | still_unreported_fraction | +1 | .390 | .018 |
| cases | still_unreported_fraction | +2 | .240 | .013 |
| cases | still_unreported_fraction | +3 | .150 | .009 |
| cases | still_unreported_fraction | +4 | .110 | .007 |
| deaths | unreported_this_week | 0 | .740 | .025 |
| deaths | late_report_fraction | +1 | .210 | .004 |
| deaths | late_report_fraction | +2 | .170 | .004 |
| deaths | late_report_fraction | +3 | .120 | .003 |
| deaths | late_report_fraction | +4 | .070 | .003 |
| deaths | still_unreported_fraction | +1 | .530 | .021 |
| deaths | still_unreported_fraction | +2 | .360 | .017 |
| deaths | still_unreported_fraction | +3 | .240 | .014 |
| deaths | still_unreported_fraction | +4 | .170 | .011 |

The CSV fraction columns `lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90` correspond to percentiles `5,10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,85,90,95`. Their z values are respectively `−9,−8,−7,−6,−5,−4,−3,−2,−1,0,1,2,3,4,5,6,7,8,9`. Start each row at b−9a and add a eighteen times. All results terminate at three decimal places, so rounding does not affect conservation.

Worked hand examples: case U lo90 `.620−9×.025=.620−.225=.395`, hi90 `.620+.225=.845`; death U limits `.740−.225=.515`, `.740+.225=.965`. Case L1 lo90 `.230−.063=.167`, followed by `.174,.181,...,.293`. Case S2 lo70 `.240−7×.013=.149`. Death S1 hi40 `.530+4×.021=.614`. Death R hi90 `.170+9×.011=.269`. These use the same rule as every other displayed interval.

Hand conservation and residual derivation:

- Cases: intercepts `.230+.150+.090+.040+.110=.620`; slopes `.007+.005+.004+.002+.007=.025`. Thus U equals L1+L2+L3+L4+R on every path. Subtracting L1 gives S1 `(.620−.230)+(.025−.007)z=.390+.018z`; subtract L2 to get S2 `.240+.013z`, then S3 `.150+.009z`, then S4 `.110+.007z`.
- Deaths: intercepts `.210+.170+.120+.070+.170=.740`; slopes `.004+.004+.003+.003+.011=.025`. Subtraction yields S1 `.530+.021z`, S2 `.360+.017z`, S3 `.240+.014z`, S4 `.170+.011z`.
- Case endpoints: `.160+.100+.050+.020+.040=.370`; `.300+.200+.130+.060+.180=.870`. Death endpoints: `.170+.130+.090+.040+.060=.490`; `.250+.210+.150+.100+.280=.990`. Adding the same-week share gives one.

Quantiles do not generally add. Here each quantity is an increasing function of one shared uniform rank, so the same-rank quantiles do add. The identities therefore hold exactly at every listed quantile, as well as on the underlying paths and at the medians.

Interpretation and conditional counts for context

Median initially unreported fractions are **.620 cases, central 90% [.395,.845]**, and **.740 deaths, central 90% [.515,.965]**. Median incremental arrivals during weeks +1 through +4 are cases **.230,.150,.090,.040** and deaths **.210,.170,.120,.070**. Their still-unreported sequences are cases **.390,.240,.150,.110**, deaths **.530,.360,.240,.170**. All are fractions of the eventual cohort, not fractions conditional on the remaining backlog.

For cases, `.230+.150=.380`, so `.380/.620=19/31≈61.3%` of initially late reports arrive within two weeks. Four-week arrivals sum `.230+.150+.090+.040=.510`, and `.510/.620=51/62≈82.3%` of initially late cases. For deaths, two-week arrivals also total `.380`; `.380/.740=19/37≈51.4%` of initially late deaths. Four-week arrivals total `.570`, and `.570/.740=57/74≈77.0%`. By +4, **89% of eventual cases and 83% of eventual deaths** are reported; the remaining **11% and 17%** arrive later.

Actual eventual cohort sizes C and D cannot be identified. Conditional late counts are `(.230C,.150C,.090C,.040C)` and `(.210D,.170D,.120D,.070D)`, with `.110C` and `.170D` after +4. For a concrete scale illustration only, suppose C=509 and D=280, equal to the complete rolling seven-day report flows calculated above. This is a hypothetical denominator assumption, not an estimated occurrence cohort, nor a four-week count forecast.

| Hypothetical cohort | Initially missing | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
|---|---:|---:|---:|---:|---:|---:|
| C=509 | 509×.620=315.58 | 509×.230=117.07 | 509×.150=76.35 | 509×.090=45.81 | 509×.040=20.36 | 509×.110=55.99 |
| D=280 | 280×.740=207.20 | 280×.210=58.80 | 280×.170=47.60 | 280×.120=33.60 | 280×.070=19.60 | 280×.170=47.60 |

Hand sums: cases `117.07+76.35=193.42`, `+45.81=239.23`, `+20.36=259.59`, `+55.99=315.58`; deaths `58.80+47.60=106.40`, `+33.60=140.00`, `+19.60=159.60`, `+47.60=207.20`. No cumulative anchor or mixed-cohort report flow is divided by same-week completeness to estimate occurrence counts.

Manual self-check and limitations

The output has the exact requested 27-column header: eight identifying columns and 19 quantile columns. There are 18 rows, nine per metric: U at 0, four L rows, four S rows. Fractions have three decimal places, with DRC as the only country. Dates advance by seven days from Sunday 25 October.

Every row has positive slope a, establishing ordered quantiles and nested central intervals. Endpoint scenarios are in [0,1], and interpolation preserves that. Every Lk is nonnegative for every rank, so Sk is non-increasing in k and no larger than U both on paths and at every reported quantile.

Outer-quantile hand checks:

- Cases, 5th: `.395=.167+.105+.054+.022+.047`; residuals `.228,.123,.069,.047`.
- Cases, 95th: `.845=.293+.195+.126+.058+.173`; residuals `.552,.357,.231,.173`.
- Deaths, 5th: `.515=.174+.134+.093+.043+.071`; residuals `.341,.207,.114,.071`.
- Deaths, 95th: `.965=.246+.206+.147+.097+.269`; residuals `.719,.513,.366,.269`.

The primary uncertainty is identification: report-date totals and qualitative summaries cannot recover occurrence-cohort delays. The missing Sunday, unknown geographic weights of disruption, possible changing ascertainment among eventual reports, and unknown future catch-up speed all matter. The center, stress adjustment, uniform rank, support and allocation across weeks are explicit judgments; the apparent precision of three decimals is output formatting. Dependence is simplified and the prior remains unscoreable against actual cohort fill-in. This is exclusively a reporting-delay/backfill nowcast among eventually confirmed reports, excluding never-reported cases and deaths.
