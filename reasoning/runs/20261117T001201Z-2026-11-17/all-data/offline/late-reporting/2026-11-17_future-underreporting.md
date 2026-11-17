DRC reporting-delay / backfill nowcast, issued 17 November 2026

This estimates reporting delays among cases and deaths that will eventually be reported as confirmed. Never-reported events are excluded. The case cohort is defined by symptom onset and the death cohort by date of death; these are separate occurrence cohorts. The result is not a forecast of total notifications over the next four weeks. All forecast values, intermediate arithmetic and checks below were calculated by hand. Tools were used for file discovery, text/metadata inspection and literal file writing, without calculation scripts, internet access or Git commands.

The runtime contract fixes forecast_date=2026-11-17 and the information cutoff at 2026-11-17T00:37:04Z. The latest Sunday is 2026-11-15, so the occurrence cohort covers 9–15 November inclusive. The reference file, `data/processed/DRC_numerical_data_daily.csv`, ends on 14 November: anchor_date=2026-11-14, cumulative confirmed cases=11,376 and cumulative confirmed deaths=5,568. Both metrics are present on that date. These cumulative anchors are not cohort denominators.

The absent Sunday observation is missing information, not zero notifications. The target is reporting completeness by Sunday, not by the Saturday anchor or Tuesday issue time. I use the series' reporting-day convention; the subsequent publication of a situation report is a distinct availability lag. Individual notification timestamps are unavailable. The spread summary dates the 14 November INSP report to publication on 15 November, before the cutoff. No same-date output existed when the directories were checked; the files therefore have no version suffix.

| Horizon | Reporting period | horizon_week_ending, also horizon_date |
|---|---|---|
| 0 | Reported through 15 November | 2026-11-15 |
| +1 | 16–22 November | 2026-11-22 |
| +2 | 23–29 November | 2026-11-29 |
| +3 | 30 November–6 December | 2026-12-06 |
| +4 | 7–13 December | 2026-12-13 |

Evidence and source discipline

Directory discovery found aggregate summaries with November updates, newer than the September-named run files. Only population-level surveillance findings are used below. Biological and clinical implementation material in mixed sources is excluded; no omitted implementation detail is reconstructed. Repository URLs were not followed. Publication dates, rather than access dates, govern eligibility; an undated item is not assigned an issue time from its retrieval date. All current national case/death count calculations use the reference CSV.

| File actually inspected | Relevant evidence and use |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` | National notification-date cumulative counts through 14 November. No onset/death-date by report-date triangle is present. Daily and weekly differences are calculated below. |
| `data/processed/DRC_numerical_data_daily_metadata.json` | Identifies the latest 14 November endpoints and INSP report 184. Its old July checked_at field does not override the pipeline cutoff. |
| `data/processed/outdated_INSP_reports.csv` | Latest listed replacement concerns the 1 October report; no numerical occurrence-cohort revision table is supplied. |
| `data/context-summaries/context_summary.json` | Latest report histories reach 15 November for 14 November observations. Reported contact follow-up was 69.8% on 7 November, 79.2% on 8 November, 85.5% on 10 November and 83.1% on 14 November. Recovery argues against automatically worsening initial completeness. Haut-Uele alert reporting was unavailable on 11–12 November and resumed on 13 November. North Ubangi communication constraints affected follow-up and active case finding on 14 November. Strikes and payment delays still affected some reporting activities on 13 November. These support heterogeneous, persistent delays without quantifying a national delayed fraction. |
| Same context summary, historical truncation statements | WHO explicitly described incomplete latest epidemiological weeks during July and cautioned about reporting delays and retrospective reconciliation in August and September. These establish known truncation mechanisms; no explicit incomplete-week flag specific to 9–15 November was identified in the inspected passages. |
| `data/spread-summaries/spread_summary.json` | Latest DRC entry identifies report 184, reporting day 14 November, publication 15 November. WHO's week to 26 July includes 272 retrospectively reconciled cases and 174 deaths among 839 additional cases and 470 deaths. Historical national additions are distinguished from geographical reallocation of events already counted nationally. |
| `data/npi-summaries/npi_summary.json` | Dated updates through 14 November, published through 15 November, show continuing contact follow-up alongside local interruptions; Bas-Uele's 13 November account identifies weak community-death reporting. These support a longer death-attribution tail. A separate capacity statement, as of 7 November, lacks an unambiguously matched WHO publication date in the inspected record history; it is not used numerically or to claim a measured acceleration. |
| `data/pharma-summaries/pharma_summary.json` | Record dates reach 15 November. Inspected high-level access context supplies no national reporting-delay estimate. Mixed implementation passages are not used for calibration. |
| `data/web_research/acceptance_summary.json` | Latest explicitly dated history reaches 12 November. The funding-transparency discussion is distant, unverified commentary with no measured change in local acceptance; other recent entries concern Uganda. Neither changes the DRC delay parameters. |
| `data/web_research/effectiveness_summary.json` | Dated material extends through 16 November. Radio Okapi, 13 November, reports Komanda–Yedi activity stopped from 12 November during a wage strike. Bunia Actualite, 13 November, and RTVH, 14 November, describe disruption followed by partial service restoration around Butembo; the strike had not ended. Reuters/Bloomberg, 12 November, attribute to MSF that nearly two-thirds of reported Ebola-related deaths over the preceding month occurred outside treatment centres. This supports concern about retrospective death attribution but is neither a delay fraction nor a comparable trend estimate. Later social reposts are not treated as independent corroboration. |
| `data/web_research/other_findings_summary.json` | Latest dated histories reach 14 November. Burden-gap estimates, unreconciled financial accounting and unresolved local tallies do not supply eventual-confirmed-cohort delays. They are not substituted for reference counts. |
| `data/web_research/flexible_summary.json` | WHO's 11 November briefing uses data through 8 November for model-based ascertainment and projections; those estimates concern different denominators and are not converted to reporting delay. IOM's 10 November summary describes a financing shortfall threatening surveillance continuity; no numerical delay effect is supplied. An earlier model-evaluation statement says ascertainment and delay assumptions are poorly informed, reinforcing the uncertainty assessment. |
| `data/processed/README_bdbv2026_mobility_data.md`; `data/raw/bdbv2026_mobility_data/manifest.json`; mobility file inventory; first five lines of `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/raw/drc-bvd_ituri-cohort_subscriber-days-2026_06_08-v1.0-external.csv` | Inspected actual subscriber-presence data and documentation. Available inputs are static routing, historical displacement, March/April relocations and May/June cohort-presence profiles, not November notification delays. No numerical mobility-to-delay coefficient, national extrapolation or other-country adjustment is imposed. The README's September issue-time statement does not supersede this run's contract. |
| `reasoning/2026-11-10_future-underreporting.md`; `prior_forecasts/future_underreporting/2026-11-10.csv` | Previous scenario distribution, treated as a prior and compared with subsequent notification flow below. Its assumptions are not independent evidence about the current outbreak. |

The report-history dates and explicitly dated news/model summaries used here are before the frozen issue time. A source accessed on 17 November is eligible only when its underlying publication date establishes earlier availability. Undated posts are excluded from calibration. No new same-scope national case/death discrepancy was established by the selected qualitative passages. Differences in modelled infections, local unconfirmed tallies or multi-country scope are not revisions to the reference confirmed series. The latest daily field additions can be inspected, but a single cumulative-series vintage cannot establish the absence of all record-level revisions.

Hand arithmetic from the reference series

| Date | Cases cumulative | Deaths cumulative | Difference from previous listed Sunday |
|---|---:|---:|---|
| 18 October | 9,552 | 4,602 | Baseline |
| 25 October | 10,060 | 4,887 | 10,060−9,552=508; 4,887−4,602=285 |
| 1 November | 10,532 | 5,126 | 10,532−10,060=472; 5,126−4,887=239 |
| 8 November | 10,990 | 5,354 | 10,990−10,532=458; 5,354−5,126=228 |
| 14 November, Saturday | 11,376 | 5,568 | 11,376−10,990=386; 5,568−5,354=214, only six days |

| Reporting date | Case addition | Death addition |
|---|---|---|
| 9 November | 11,042−10,990=52 | 5,387−5,354=33 |
| 10 November | 11,114−11,042=72 | 5,433−5,387=46 |
| 11 November | 11,197−11,114=83 | 5,471−5,433=38 |
| 12 November | 11,254−11,197=57 | 5,505−5,471=34 |
| 13 November | 11,316−11,254=62 | 5,532−5,505=27 |
| 14 November | 11,376−11,316=60 | 5,568−5,532=36 |

Hand sums: cases 52+72=124, +83=207, +57=264, +62=326, +60=386. Deaths 33+46=79, +38=117, +34=151, +27=178, +36=214. No inspected source identifies these additions as a November backlog dump. Their variation alone cannot identify the occurrence dates of the reported events.

For an equal-length comparison, 2–7 November added 10,920−10,532=388 cases and 5,323−5,126=197 deaths. Thus the latest six-day flow changes by 386−388=−2 cases and 214−197=17 deaths. For complete rolling seven-day report windows, 8–14 November adds 11,376−10,920=456 cases and 5,568−5,323=245 deaths; 1–7 November added 10,920−10,467=453 cases and 5,323−5,103=220 deaths. Changes are 456−453=3 cases and 245−220=25 deaths. These are notification flows, not occurrence-cohort incidence or estimates of missing reports.

Historical batch reporting: the reference endpoints for 19 and 26 July are 2,423 and 3,262 cases, and 967 and 1,437 deaths. Differences are 3,262−2,423=839 and 1,437−967=470. The spread/context summaries' retrospective components imply 272/839 approximately .324, since 839×.324=271.836; and 174/470 approximately .370, since 470×.370=173.900. The larger death component is consistent with substantial retrospective attribution. These historical report-flow shares are not the missing fractions of the November occurrence cohort and are not inserted as such into the forecast.

For contact follow-up, 83.1−69.8=13.3 percentage points of improvement between 7 and 14 November; 85.5−83.1=2.4 points of deterioration from 10 to 14 November. These are coverage of listed contacts, not confirmation probabilities or coverage of all exposed people. Neither difference becomes a numerical correction to the cohort fractions.

What the prior can and cannot be checked against

The prior forecast targeted the 2–8 November occurrence week, anchored on 7 November at 10,920 cases and 5,323 deaths. Those anchor values and the quoted October/1 November endpoints agree with the present reference CSV. The new closing-Sunday observation adds 10,990−10,920=70 cases and 5,354−5,323=31 deaths. These are reports within the prior cohort's occurrence week, not late-week +1 reports. The subsequent 386 cases and 214 deaths cover 9–14 November, six observed days of that cohort's first late-reporting week ending 15 November. Check: 70+386=456 and 31+214=245 since the previous anchor.

Those additions mix the prior cohort, older cohorts and newly occurring events. They cannot be assigned to the prior cohort, whose eventual denominator is also unknown; the closing Sunday is still absent. Consequently the prior medians U=.640/.760, L1=.220/.200 and S1=.420/.560 cannot be scored or claimed validated. Stable cumulative endpoints are not evidence of stable occurrence-date allocation. No occurrence-week backfill triangle or newly quantified prior-week revision was available.

Chosen update and its rationale

I retain initial missing-fraction medians of .640 for cases and .760 for deaths after reassessment. Continuing notifications and recovery of listed-contact follow-up counterbalance the new strike and communication disruptions. There is no measured national effect that warrants another automatic upward shift in U. The prior's broad uncertainty ranges also remain; new information does not identify a narrower delay distribution.

I make a small, explicit delay-shape adjustment: transfer .010 of the case cohort and .020 of the death cohort from week +1 into the after-four-week category, at every scenario rank. Case L1 becomes .220−.010=.210 and tail .140+.010=.150. Death L1 becomes .200−.020=.180 and tail .200+.020=.220. Other arrival-week centers remain unchanged. The persistent disruptions, weak community-death reporting and partial rather than full restoration support some longer drag; the larger death transfer reflects retrospective attribution and the reported community-death burden. These one- and two-percentage-point transfers are judgment calls, not fitted effects, and do not claim the new evidence measures their sizes. They are deliberately small relative to uncertainty because the affected share of eventual national reports is unknown and many problems were already represented in the prior.

The central case allocation still favors catch-up in weeks +1–+2: .210+.150=.360 of the cohort, or .360/.640=.5625 of initially missing reports. For deaths, .180+.170=.350 of the cohort, about .461 of initially missing reports because .760×.461=.35036. Deaths therefore have a slower central fill-in. By +4, .640−.150=.490 of the case cohort and .760−.220=.540 of the death cohort have arrived late. The remaining .150 and .220 are eventual reports arriving after 13 December, with no never-reported mass and no specified arrival date beyond that boundary.

The data do not establish a current onset-to-report or death-to-report distribution, national pending-confirmation backlog, measured turnaround distribution, November backlog-dump share, or the magnitude of latest-week truncation. Suspected-event stocks are not confirmed backlogs. The missing Sunday adds endpoint uncertainty without justifying a one-seventh penalty. Greater testing/reporting capacity could accelerate current reporting while uncovering older events, but the inspected, publication-eligible evidence cannot quantify that balance. General epidemiological knowledge supplies the qualitative expectation that late-week occurrences are especially truncated and retrospective death attribution can take longer; it supplies no additional current-outbreak quantities.

Coherent scenario distribution and reconstruction of every CSV value

For each metric let z be uniform on [−10,10]. A row quantity is X=b+a z. This is a transparent elicited distribution over possible cohort delay fractions, not a fitted patient-level model. The endpoint and central paths are below; intermediate paths are linear interpolations. U is initially unreported, Lk is incremental arrival in week +k, and R is arrival after +4. Reported-by-Sunday is 1−U.

| Metric / z | Reported by Sunday | L1 | L2 | L3 | L4 | R | U |
|---|---:|---:|---:|---:|---:|---:|---:|
| cases / −10 | .610 | .140 | .100 | .050 | .020 | .080 | .390 |
| cases / 0 | .360 | .210 | .150 | .090 | .040 | .150 | .640 |
| cases / +10 | .110 | .280 | .200 | .130 | .060 | .220 | .890 |
| deaths / −10 | .470 | .140 | .130 | .090 | .040 | .130 | .530 |
| deaths / 0 | .240 | .180 | .170 | .120 | .070 | .220 | .760 |
| deaths / +10 | .010 | .220 | .210 | .150 | .100 | .310 | .990 |

Within a metric, every late bin shares the same rank: greater initial missingness increases all future-arrival bins. This assumes perfect positive rank dependence, with independent ranks between cases and deaths to complete a joint specification. Cross-metric dependence is unidentified and immaterial to these marginal CSVs. This simple distribution does not represent arbitrary shifts between late weeks at a fixed U; that structural limitation matters. Support widths are retained from the prior as elicited uncertainty, not empirically estimated confidence limits.

Set Sk=U−sum(Lj for j≤k); hence S4=R. Case median conservation is .210+.150+.090+.040+.150=.640. Death median conservation is .180+.170+.120+.070+.220=.760. Case slopes conserve: .007+.005+.004+.002+.007=.025. Death slopes conserve: .004+.004+.003+.003+.009=.023. Thus these equalities hold on every scenario, not just at the median. For example, case S1 has b=.640−.210=.430 and a=.025−.007=.018; successive subtraction of the next L gives each remaining S row.

| Metric | Quantity | Horizon | b (median) | a (column step) | b−9a (lo90) | b+9a (hi90) |
|---|---|---|---:|---:|---:|---:|
| cases | unreported_this_week | 0 | .640 | .025 | .415 | .865 |
| cases | late_report_fraction | +1 | .210 | .007 | .147 | .273 |
| cases | late_report_fraction | +2 | .150 | .005 | .105 | .195 |
| cases | late_report_fraction | +3 | .090 | .004 | .054 | .126 |
| cases | late_report_fraction | +4 | .040 | .002 | .022 | .058 |
| cases | still_unreported_fraction | +1 | .430 | .018 | .268 | .592 |
| cases | still_unreported_fraction | +2 | .280 | .013 | .163 | .397 |
| cases | still_unreported_fraction | +3 | .190 | .009 | .109 | .271 |
| cases | still_unreported_fraction | +4 | .150 | .007 | .087 | .213 |
| deaths | unreported_this_week | 0 | .760 | .023 | .553 | .967 |
| deaths | late_report_fraction | +1 | .180 | .004 | .144 | .216 |
| deaths | late_report_fraction | +2 | .170 | .004 | .134 | .206 |
| deaths | late_report_fraction | +3 | .120 | .003 | .093 | .147 |
| deaths | late_report_fraction | +4 | .070 | .003 | .043 | .097 |
| deaths | still_unreported_fraction | +1 | .580 | .019 | .409 | .751 |
| deaths | still_unreported_fraction | +2 | .410 | .015 | .275 | .545 |
| deaths | still_unreported_fraction | +3 | .290 | .012 | .182 | .398 |
| deaths | still_unreported_fraction | +4 | .220 | .009 | .139 | .301 |

For percentile p, Q(p)=b+a(20p−10). In CSV order lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90, p is .05,.10,.15,.20,.25,.30,.35,.40,.45,.50,.55,.60,.65,.70,.75,.80,.85,.90,.95. Corresponding z values are −9,−8,−7,−6,−5,−4,−3,−2,−1,0,1,2,3,4,5,6,7,8,9. Every literal fraction is reconstructed by starting at the table's lo90 and adding its a eighteen times. All calculations terminate at three decimals; no additional rounding or fitting rule is hidden.

Hand examples: case U lo90=.640−9×.025=.640−.225=.415; hi90=.640+.225=.865. Death U lo90=.760−9×.023=.760−.207=.553; hi90=.967. Case L1 starts .210−.063=.147, then .154,.161 and so on to .273. Death S2 starts .410−.135=.275 and advances .015 to .545. Case U lo10=.640−.025=.615 and hi10=.665 are the 45th and 55th percentiles. The identities happen to hold exactly at matching quantiles in this common-rank construction; quantiles would not generally add under other dependence assumptions.

Implied counts, conditional illustrations only

The eventual occurrence-cohort sizes C and D are unknown. For any specified C and D, missing counts are .640C and .760D; arrival counts are their respective cohort sizes multiplied by the L fractions. It would be incorrect to divide the latest notification increment by 1−U, since notifications already mix several occurrence cohorts.

For scale only, suppose eventual cohort sizes equalled the latest complete seven-day notification flows, C=456 and D=245. This stationary-flow approximation is an illustration, not an identified cohort denominator or a new count forecast; changing incidence and changing delay can invalidate it.

| Hypothetical cohort | Initially missing | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
|---|---:|---:|---:|---:|---:|---:|
| C=456 | 456×.640=291.84 | 456×.210=95.76 | 456×.150=68.40 | 456×.090=41.04 | 456×.040=18.24 | 456×.150=68.40 |
| D=245 | 245×.760=186.20 | 245×.180=44.10 | 245×.170=41.65 | 245×.120=29.40 | 245×.070=17.15 | 245×.220=53.90 |

Hand sums: cases 95.76+68.40=164.16, +41.04=205.20, +18.24=223.44, +68.40=291.84. Deaths 44.10+41.65=85.75, +29.40=115.15, +17.15=132.30, +53.90=186.20. These illustrative expected counts need not be integers; the deliverable contains fractions only.

Manual self-check and limitations

The CSV has the requested exact header: eight identifier columns and nineteen quantile columns. It contains nine rows per metric (one U, four L and four S), eighteen rows total, and only country DRC. All fraction cells have three decimal places. Dates advance by seven days from 15 November through 13 December. No horizon 0 late-report or still-unreported row is included.

All endpoint path components lie in [0,1], and linear interpolation preserves the bounds. All a values are positive, ensuring ordered quantiles and nested intervals. Every Lk is nonnegative on the full support, so Sk is non-increasing in k and never greater than U on every path. Common rank carries those inequalities to every displayed quantile. Outer-quantile hand checks are:

- Cases, 5th percentile: .415=.147+.105+.054+.022+.087; residuals .268,.163,.109,.087.
- Cases, 95th percentile: .865=.273+.195+.126+.058+.213; residuals .592,.397,.271,.213.
- Deaths, 5th percentile: .553=.144+.134+.093+.043+.139; residuals .409,.275,.182,.139.
- Deaths, 95th percentile: .967=.216+.206+.147+.097+.301; residuals .751,.545,.398,.301.

The main limitation is non-identifiability of occurrence-cohort reporting delays from notification-date totals. Additional uncertainty comes from the missing Sunday, unknown national exposure to local disruptions, uncertain restoration dates, unmeasured turnaround/backlogs and changing ascertainment within the eventually reported population. The prior could not be empirically scored; the modest tail adjustment is judgmental. The uniform common-rank family simplifies uncertainty and does not provide empirically validated coverage. Three-decimal formatting should not be read as measurement precision. Every remaining-tail event is assumed to arrive eventually; permanent non-reporting belongs to a separate underreporting task.
