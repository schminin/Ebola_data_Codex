# DRC reporting-delay nowcast issued 13 October 2026

## Target and information boundary

The runtime contract supplies forecast_date **2026-10-13** and cutoff **2026-10-13T00:38:29Z**. The latest Sunday is **2026-10-11**. The cohort is DRC cases with symptom onset during **5–11 October**, and deaths occurring during those dates, conditional on eventually being reported as confirmed. Never-reported events are outside the denominator. This is a reporting-delay/backfill nowcast, not a count forecast or an estimate of permanent underreporting.

The reference file `data/processed/DRC_numerical_data_daily.csv` ends on **2026-10-10**, with **8,978 cumulative confirmed cases and 4,336 cumulative confirmed deaths**. Both metric anchors therefore have that date. Horizon 0 means reported by 11 October, not by issue time or by the anchor. Subsequent reporting weeks end **18 October, 25 October, 1 November and 8 November**; these are also the horizon dates. The residual at +4 arrives after 8 November.

The output is `forecasts/future_underreporting/2026-10-13.csv`. No same-date output or reasoning file existed at discovery, so neither filename needs a version suffix. All arithmetic and scenario quantiles were constructed by hand. Tools were used only for discovery, text selection, writing and reading; no calculation code, fitting, simulation, internet or Git was used.

## Repository evidence and cutoff discipline

Only population-level surveillance findings are used below. Mixed-source operational biological and clinical material is excluded from this reasoning and the forecast. Repository source URLs were not visited.

| Files actually inspected | Usable evidence and interpretation |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv`; `data/processed/DRC_numerical_data_daily_metadata.json` | Cumulative series, missing case/death entries on 7–8 October, and the 10 October endpoint. Metadata identifies the latest endpoint as an INSP fallback; its older top-level checked_at does not define this run's cutoff. |
| `data/processed/outdated_INSP_reports.csv` | Document replacement log, latest replacement dated 4 October for the 1 October report. It contains no numerical occurrence-week revision triangle. |
| `data/spread-summaries/spread_summary.json`, especially national description at line 9; `data/spread-summaries/screened_reports.json` | Historical retrospective reconciliation and backlog clearance; the national description identifies SitRep 149's 10 October daily tables as published 11 October. Screening histories extend through that report, despite older dated run-log filenames. |
| `data/context-summaries/context_summary.json`, selected passages at lines 5547, 12141, 21538, 23979, 24359, 24843; `data/context-summaries/screened_reports.json` | Recent provincial reporting gaps, an earlier Bunia response-team strike constraint, local resolution of some resistance incidents, delayed community-death alerts, patchy community-engagement submissions, and geographical allocation gaps. The Bas-Uele death-alert finding is for 4 October, published 5 October. Latest report histories/screening include 10 October data published 11 October. |
| `data/npi-summaries/npi_summary.json`, selected reporting-capacity findings in the entry at line 2368; `data/npi-summaries/screened_reports.json` | Historical expansion of reporting capacity and clearance of backlogs coexisted with delayed result reporting and weak data integration. These are high-level historical findings, not a measured October turnaround distribution. Screening extends through the 10 October report. |
| `data/pharma-summaries/pharma_summary.json`, selected campaign-status entry at lines 6180–6205; `data/pharma-summaries/screened_reports.json` | Latest status entries have 8–10 October reporting days and 9–11 October publication dates. They provide no reporting-delay estimate; no pharmaceutical adjustment enters this forecast. |
| `data/web_research/acceptance_summary.json`, entries on Biakato, Beni and Watalinga; `data/web_research/effectiveness_summary.json`, latest Beni service-continuity entry | Publications of 8–9 October describe alleged threats against responders, denial of closure rumours, and appeals for cooperation. These are mixed qualitative signals, not measured changes in national attendance or reporting speed. The two files' Beni entries and overlapping news entries are not independent evidence. |
| `data/web_research/other_findings_summary.json`, latest October entries; `data/web_research/flexible_summary.json`, final financing and institutional entries | The 9 October account of alleged Biakato incidents supports continued access uncertainty. Financing commitments are distinct from disbursement and do not establish shorter delays. The 12 October humanitarian appeal supplies no quantified delay change. An undated ACLED publication was excluded from inference because its publication time cannot be verified against the cutoff. |
| `data/processed/README_bdbv2026_mobility_data.md`; `data/raw/bdbv2026_mobility_data/manifest.json`; header and initial rows of `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/raw/drc-bvd_ituri-cohort_subscriber-days-2026_06_08-v1.0-external.csv` | The inventory covers static road connectivity, historical displacement, March/April relocations and May/June subscriber-presence observations. The raw data measure presence days, not reporting delays. No contemporaneous October delay link is available, so mobility receives no numerical adjustment. The mobility README's older issue time belongs to its review, not this forecast. |
| `reasoning/2026-10-06_future-underreporting.md`; `prior_forecasts/future_underreporting/2026-10-06.csv` | Prior elicitation and endpoints, used for comparison below, not as new observations. |

Directory discovery identified the current aggregate summaries as newer in content than the dated September run logs. I used the aggregate entries and their report/publication histories. All substantive dated findings used were published by 12 October, before the shared cutoff. Web records marked accessed on 13 October were used only for their explicitly earlier publications; access date alone is not proof of publication time. No other-country counts or delays enter the DRC estimate.

## Report-stream arithmetic and revision comparison

All counts in this section come from the reference CSV. Report-date increments combine different occurrence cohorts.

| Endpoint | Cumulative cases | Case increment | Cumulative deaths | Death increment |
|---|---:|---:|---:|---:|
| 20 September | 7,733 | baseline | 3,732 | baseline |
| 27 September | 8,116 | 8,116−7,733 = 383 | 3,924 | 3,924−3,732 = 192 |
| 4 October | 8,603 | 8,603−8,116 = 487 | 4,148 | 4,148−3,924 = 224 |
| 10 October | 8,978 | 8,978−8,603 = 375, six days | 4,336 | 4,336−4,148 = 188, six days |

Latest case increments are `8,665−8,603=62` on 5 October, `8,728−8,665=63` on 6 October, `8,914−8,728=186` across 7–9 October, and `8,978−8,914=64` on 10 October. Their sum is `62+63+186+64=375`. Corresponding death increments are `4,178−4,148=30`, `4,205−4,178=27`, `4,315−4,205=110`, and `4,336−4,315=21`; `30+27+110+21=188`.

The 186 cases and 110 deaths are three-day changes across blank entries, not established one-day backlog dumps. Their daily averages are `186/3=62` and `110/3≈36.7`. The series provides no allocation to 7 versus 8 versus 9 October and no onset/death-date allocation. I leave the daily blanks missing.

For matched six-day windows, 28 September–3 October added `8,544−8,116=428` cases and `4,114−3,924=190` deaths. The latest changes are `375−428=−53`, or `−53/428≈−12.4%`, and `188−190=−2`, or `−2/190≈−1.1%`. These are report-flow comparisons, not evidence that occurrence incidence or reporting delays fell by those amounts.

For historical scale, the reference 19–26 July changes were `3,262−2,423=839` cases and `1,437−967=470` deaths. The national spread summary identifies 272 cases and 174 deaths in that update as retrospective reconciliation: `272/839≈0.324` and `174/470≈0.370`. These historical reconciliation counts are a subset attributed by the narrative, not a separately measured reference-series component. They demonstrate that substantial retrospective reporting has occurred, especially for deaths; they do not estimate October missing fractions.

One source disagreement is preserved: the national spread narrative calls the 28 and 29 May case increases 84 and 54, whereas the reference CSV gives `210−125=85` and `263−210=53`. Both sum to 138. Reference-series differences take precedence. Already-confirmed deaths awaiting geographical assignment in the 2 October context entry are not additional national missing deaths.

The mounted prior targeted 28 September–4 October, anchored on 2 October at 8,442 cases and 4,080 deaths. Those values, and its quoted 27 September baseline, still match the reference file; the available comparison demonstrates no revision of those historical endpoints. Newly visible 3–4 October values add `8,603−8,442=161` cases and `4,148−4,080=68` deaths. The prior's five-day report increments therefore become `326+161=487` and `156+68=224` for the full week. Its descriptive seven-day scalings were 456.4 and 218.4; differences are `487−456.4=30.6` and `224−218.4=5.6`. These are checks of a flow-scaling illustration, not checks of its delay forecast.

The next six days add 375 cases and 188 deaths. They fall within the prior +1 report week, whose final Sunday is still absent. Their occurrence dates are unknown: they may include older cohorts and the new cohort. Thus the prior +1 late fractions (.250 cases, .230 deaths), initial missing fractions and residuals cannot be scored. There is no observed cohort fill-in denominator. I do not label these new totals as prior-cohort backfill or claim forecast validation.

## Truncation and elicitation judgments

The report snapshot stops one day before the requested Sunday. This adds observational uncertainty; it does not imply that Sunday had zero reports or justify adding one-seventh to the missing share. The missing 7–8 October fields similarly indicate missing observations, not zero national reporting. I found no explicit current national epi-week incompleteness flag in the selected evidence. Independently, occurrences late in a week have little follow-up time before Sunday, so same-week reporting is inherently right-truncated.

Current high-level evidence supports uneven access and data flow. Ituri alert data were unavailable on 8 October, present on 9 October, and again lacked updated alerts/contact-follow-up data on 10 October (context line 5547). Community-engagement submissions covered `10/28≈35.7%`, published as 36%, on 8 October, and `11/28≈39.3%` on 10 October (line 24359). These channels are not confirmed-case completeness and are not converted into national delay fractions. The Bas-Uele entry explicitly reports low and delayed community-death alerts on 4 October (line 23979). The earlier Bunia strike constraint and recent alleged Biakato threats argue against presuming uniformly rapid reporting. Conversely, local resistance resolutions and Beni service-continuity claims do not support assuming a nationwide new shutdown.

Historical capacity expansion and backlog clearance make a substantial first- and second-week catch-up plausible. Persistent access and data-integration problems support a 3–4-week and later tail. Capacity growth can shorten new-event delays while surfacing older reports; observed increases or declines cannot distinguish these effects from changing incidence. Deaths may require retrospective attribution after their date of occurrence, a reason to elicit a longer tail separately from case confirmation. The Bas-Uele death-alert finding strengthens that judgment, but its national magnitude is unknown.

The selected evidence does not establish a current national backlog size, a representative paired onset-to-report or death-to-report distribution, quantitative October turnaround, the latest occurrence-week reconciliation fraction, an occurrence-week revision triangle, or eventual cohort sizes. I do not infer these from suspected-event stocks, contact-follow-up percentages, mobility or geographic allocation. Intervals below are broad subjective uncertainty intervals, not empirically calibrated confidence intervals.

After reassessing the latest evidence, I retain the prior case center U=.600 and its delay shape: there is no measured national improvement or deterioration warranting a numeric move. This is a considered prior update, not a claim that the previous forecast was verified. For deaths I increase U from .700 to **.720** and the after-four-week tail from .110 to **.130**, leaving the four intermediate bins unchanged. The .020 shift from same-week reporting to very late reporting is a small judgmental response to the explicit community-death delay signal and current reporting gaps. It is not a fitted effect size, and the Bas-Uele finding was published before the previous issue but was not incorporated explicitly in that prior's reasoning. Broad uncertainty and historical death reconciliation weigh more than this small change.

## Coherent joint scenarios and every CSV quantile

Let U be initially unreported, L1–L4 incremental late fractions, R the share arriving after +4, and Sk the residual after week k. For each metric, take a uniform scenario rank z on **[−10,10]**, with linear interpolation between the endpoint paths below. This specifies a continuous distribution over coherent scenarios without sampling or calculation code. Median rank is zero.

| Metric, rank | Reported by week 0 | L1 | L2 | L3 | L4 | R | U |
|---|---:|---:|---:|---:|---:|---:|---:|
| cases, −10 | .650 | .180 | .100 | .050 | .020 | .000 | .350 |
| cases, 0 | .400 | .250 | .150 | .090 | .040 | .070 | .600 |
| cases, +10 | .150 | .320 | .200 | .130 | .060 | .140 | .850 |
| deaths, −10 | .530 | .190 | .130 | .090 | .040 | .020 | .470 |
| deaths, 0 | .280 | .230 | .170 | .120 | .070 | .130 | .720 |
| deaths, +10 | .030 | .270 | .210 | .150 | .100 | .240 | .970 |

The center, endpoint bounds, uniform rank and tail allocation are explicit elicitation choices. They span high same-week completeness to severe delay; the death pessimistic endpoint allows almost the entire cohort to arrive later. R is assigned only to eventual reports after +4, with no mass on never reporting. Its finer timing is unspecified because the evidence does not identify it.

All late bins increase with z: greater reporting friction means more initially missing and more arriving in each later week, with a disproportionately growing long tail. This assumes perfect positive rank dependence among the reported quantities within a metric. It excludes redistribution between weeks at fixed U and can understate uncertainty about the specific week of arrival. Independent ranks across the two metrics can define the joint model; cross-metric dependence is not estimated or needed for these marginals.

For every CSV fraction, use **Q(p)=b+a(20p−10)** with the following constants. Derived S rows are successive differences, not separately elicited distributions.

| Metric | Quantity | Horizon | b | a |
|---|---|---|---:|---:|
| cases | unreported_this_week | 0 | .600 | .025 |
| cases | late_report_fraction | +1 | .250 | .007 |
| cases | late_report_fraction | +2 | .150 | .005 |
| cases | late_report_fraction | +3 | .090 | .004 |
| cases | late_report_fraction | +4 | .040 | .002 |
| cases | still_unreported_fraction | +1 | .350 | .018 |
| cases | still_unreported_fraction | +2 | .200 | .013 |
| cases | still_unreported_fraction | +3 | .110 | .009 |
| cases | still_unreported_fraction | +4 | .070 | .007 |
| deaths | unreported_this_week | 0 | .720 | .025 |
| deaths | late_report_fraction | +1 | .230 | .004 |
| deaths | late_report_fraction | +2 | .170 | .004 |
| deaths | late_report_fraction | +3 | .120 | .003 |
| deaths | late_report_fraction | +4 | .070 | .003 |
| deaths | still_unreported_fraction | +1 | .490 | .021 |
| deaths | still_unreported_fraction | +2 | .320 | .017 |
| deaths | still_unreported_fraction | +3 | .200 | .014 |
| deaths | still_unreported_fraction | +4 | .130 | .011 |

CSV columns `lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90` correspond to percentiles `5,10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,85,90,95`, hence ranks `−9,−8,−7,−6,−5,−4,−3,−2,−1,0,1,2,3,4,5,6,7,8,9`. Each row begins at b−9a and increases by a eighteen times to b+9a. This table and rule specify every fraction cell exactly at three decimals.

Hand examples: case U lo90 is `.600−9×.025=.375`; hi90 is `.600+.225=.825`. Death U endpoints are `.720−.225=.495` and `.720+.225=.945`. Case L1 starts `.250−.063=.187`, then `.194,.201,...,.313`. Death S2 lo70 is `.320−7×.017=.201`; death S1 hi40 is `.490+4×.021=.574`. Death R starts `.130−9×.011=.031` and ends `.130+.099=.229`.

Path conservation, by hand:

- Cases: `.250+.150+.090+.040+.070=.600`; slopes `.007+.005+.004+.002+.007=.025`. Thus U=L1+L2+L3+L4+R for every z. Subtraction gives S1=`.350+.018z`, S2=`.200+.013z`, S3=`.110+.009z`, S4=`.070+.007z`.
- Deaths: `.230+.170+.120+.070+.130=.720`; slopes `.004+.004+.003+.003+.011=.025`. S1=`(.720−.230)+(.025−.004)z=.490+.021z`; then S2=`.320+.017z`, S3=`.200+.014z`, S4=`.130+.011z`.
- Endpoint case late sums: `.180+.100+.050+.020+0=.350` and `.320+.200+.130+.060+.140=.850`. Death sums: `.190+.130+.090+.040+.020=.470` and `.270+.210+.150+.100+.240=.970`. Adding each same-week fraction gives one.

Quantiles generally do not add. They do in this particular shared-rank construction because all reported quantities increase with the same rank. Conservation therefore holds exactly at all listed quantiles and medians as well as every underlying path, not just approximately.

## Interpretation and implied counts for context

Cases have median initially missing **.600**, central 90% **[.375,.825]**. Incremental fractions in +1 to +4 are **.250,.150,.090,.040**; residuals are **.350,.200,.110,.070**. Among initially delayed reports, `(.250+.150)/.600=.400/.600≈66.7%` arrive within two weeks and `(.600−.070)/.600=.530/.600≈88.3%` within four.

Deaths have median initially missing **.720**, central 90% **[.495,.945]**. Incremental fractions are **.230,.170,.120,.070**; residuals are **.490,.320,.200,.130**. Among initially delayed death reports, `.400/.720≈55.6%` arrive within two weeks and `.590/.720≈81.9%` within four. By +4 the median paths are 93% and 87% reported, respectively; their residuals are very late reports, not never-reported events.

Let actual eventual cohort sizes be C and D, which these data do not identify. Median late counts would be `(.250C,.150C,.090C,.040C)` and `(.230D,.170D,.120D,.070D)`, with `.070C` and `.130D` after +4. For scale only, extend six-day report flows to seven days: `375×7/6=2,625/6=437.5` and `188×7/6=1,316/6≈219.333`. Round to hypothetical **C=438** and **D=219**. Assuming those report-flow scales equal eventual occurrence-cohort sizes is illustrative, not an estimated denominator or a count forecast.

| Hypothetical cohort | Initially missing | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
|---|---:|---:|---:|---:|---:|---:|
| C=438 | 438×.600=262.80 | 438×.250=109.50 | 438×.150=65.70 | 438×.090=39.42 | 438×.040=17.52 | 438×.070=30.66 |
| D=219 | 219×.720=157.68 | 219×.230=50.37 | 219×.170=37.23 | 219×.120=26.28 | 219×.070=15.33 | 219×.130=28.47 |

Checks: `109.50+65.70=175.20`, `+39.42=214.62`, `+17.52=232.14`, `+30.66=262.80`. Deaths: `50.37+37.23=87.60`, `+26.28=113.88`, `+15.33=129.21`, `+28.47=157.68`. These are fractional count illustrations conditional on hypothetical denominators. Dividing cumulative anchors or weekly report increments by same-week completeness would mix cohorts and is not done.

## Manual self-check and limitations

The CSV has the requested 27-column header, 18 data rows, nine per metric, and 19 fraction entries per row. All fractions are written to three decimals. Dates and horizon labels follow the frame above. All a values are positive, so each percentile sequence ascends and the central intervals nest. Endpoint scenarios lie in [0,1], and linear interpolation preserves that bound. Every Lk is nonnegative, so Sk is non-increasing with k and never exceeds U on any path or at any listed quantile.

Additional hand checks: case 5th percentile U is `.375=.187+.105+.054+.022+.007`, with residuals `.188,.083,.029,.007`. Death 95th percentile U is `.945=.266+.206+.147+.097+.229`, with residuals `.679,.473,.326,.229`. Death 5th percentile U is `.495=.194+.134+.093+.043+.031`, with residuals `.301,.167,.074,.031`. Median identities and endpoint identities above are exact.

The dominant limitation is identification: cumulative report totals and qualitative summaries cannot reveal this occurrence cohort's reporting-delay distribution. No empirical interval calibration is possible with the mounted evidence, and the single-rank dependence simplifies uncertainty in delay shape. The missing Sunday and intermediate blanks add uncertainty without proving reporting failure. Counts from other countries, operational biological or clinical material, and never-reported events have no role in this deliverable.
