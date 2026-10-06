# DRC reporting-delay and backfill nowcast, 6 October 2026

## Target, dates and information boundary

The pipeline runtime contract fixes forecast_date at **2026-10-06** and the information cutoff at **2026-10-06T14:39:38Z**. The latest Sunday on or before that date is **2026-10-04**. The occurrence cohort is symptom onsets during **28 September–4 October**, or deaths occurring during those dates, conditional on eventually being reported as confirmed. The denominator excludes never-reported events. Country is DRC throughout.

The reference series ends on **2026-10-02**, the anchor_date, with **8,442 cumulative confirmed cases and 4,080 cumulative confirmed deaths**; both metrics are present. The current-week endpoint is two days after the anchor. Horizon 0 is reporting by 4 October, not by the 6 October issue time. The subsequent reporting weeks end **11 October, 18 October, 25 October and 1 November**. These are also the corresponding horizon dates. The +4 residual represents reports arriving after 1 November, not permanent underreporting.

Output: `forecasts/future_underreporting/2026-10-06.csv`. No same-date forecast or reasoning file was present when paths were checked, so no version suffix was required. All forecast arithmetic, intermediate quantities and quantile construction were done by hand. Tools were used for file discovery, text selection, writing and reading only; no calculation scripts, fitting, simulation, internet access or Git commands were used.

## Evidence actually inspected

Only population-health findings enter this estimate. Operational biological or clinical content is excluded from the analysis and deliverables. Source URLs inside the repository were not visited. In the list below, line numbers help locate selected passages in the frozen files; the paths are the authoritative citations.

1. **Reference counts:** `data/processed/DRC_numerical_data_daily.csv`, including the full cumulative series through 2 October; `data/processed/DRC_numerical_data_daily_metadata.json`, including its latest-date/latest-value entries. The metadata's top-level July checked_at conflicts with its October endpoints and is not treated as the information cutoff. The runtime contract and dated report histories determine admissibility.
2. **Revision record:** `data/processed/outdated_INSP_reports.csv`. It records replacement of the October 1 n140 report by the n141 filename, as well as earlier replacements. This is a document-supersession log, not a numerical revision triangle. It cannot establish the amount of occurrence-week backfill. `data/context-summaries/context_run_2026-09-26.json` says the two September 22 versions had identical extracted text; duplication alone is not reconciliation.
3. **Spread:** `data/spread-summaries/spread_summary.json`, national narrative at line 9, specifically historical backlog clearance and the July 26 reconciliation finding; `run_output_2026-09-28.json` and `screened_reports.json` in the same directory for report-day/publication-day distinctions and later screening records. The latter extends to October reports, beyond the latest dated run log. No representative paired onset-to-report series was identified in the selected evidence.
4. **Current context:** `data/context-summaries/context_summary.json`, especially line 11996 (October 2 response-team strike constraint), line 14560 (persistent community resistance), line 23660 (community-engagement reporting coverage), and lines 24096–24108 (October 2 confirmed deaths awaiting geographical allocation). The last record explicitly identifies publication on October 3. Selected recent findings are discussed below.
5. **Reporting-capacity interpretation:** `data/npi-summaries/npi_summary.json`, selected high-level findings at line 2293: historical expansion of reporting capacity, backlog clearance, delayed result reporting and weak data integration. Report histories include October 3 publications. These findings support the possibility of early catch-up but provide no measured current national delay distribution. No operational details or capacity-to-delay numerical conversion are used.
6. **Pharmaceutical summaries:** `data/pharma-summaries/pharma_summary.json`, dated histories around lines 5160–5184 and high-level coverage/status entries near the end; `run_output_2026-09-28.json` in that directory. The summary has October 3 publications despite the older run-log filename. The selected status/coverage material supplies no reporting-delay estimate; no pharmaceutical-effect adjustment is made.
7. **Acceptance and effectiveness:** `data/web_research/acceptance_summary.json`, the account around lines 2230–2278 of alleged hostility toward an awareness advocate, with September 30/October 1 follow-up publications. The motive remains unestablished; this is not a quantified change in acceptance. `data/web_research/effectiveness_summary.json`, around lines 2280–2340, records October 2–3 official improvement claims alongside Africa CDC's warning that insecurity and difficulty securing cooperation could contribute to declining reports. A decline does not identify either intervention effectiveness or faster reporting.
8. **Other and flexible findings:** `data/web_research/other_findings_summary.json`, around lines 1850–1913, describes the September 29 Kigonze transit-centre fire, reported October 2; attribution is unverified. Around lines 1920–1957 it describes an early-October Bunia wage protest involving surveillance staff, without establishing an exact protest date or a new stoppage from that gathering. This distinction is preserved: the separate INSP context record reports a strike constraint. `data/web_research/flexible_summary.json`, final record, distinguishes late-September financing commitments from actual disbursement; pledges are not assumed to have improved current reporting. Selected literature entries concern other modeling targets and do not establish this cohort's delay distribution. Web entries accessed October 6 are used only for underlying publications dated October 3 or earlier, with no reliance on an unknown October 6 publication time. Social reposts supply no independent weight.
9. **Mobility:** `data/processed/README_bdbv2026_mobility_data.md`; `data/raw/bdbv2026_mobility_data/manifest.json`; `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/README.md`; the header and initial rows of `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/raw/drc-bvd_ituri-cohort_subscriber-days-2026_06_08-v1.0-external.csv`. The inventory describes static roads, historical displacement, March/April relocations, May/June subscriber snapshots and partial border-passenger means. The raw subscriber values concern population presence, not reporting delays. None links October occurrences to later reporting. Mobility therefore provides no numerical delay adjustment; no spillover estimate is made here.
10. **Mounted prior:** `reasoning/2026-09-29_future-underreporting.md` and `prior_forecasts/future_underreporting/2026-09-29.csv`. These are a prior judgment and a record of the earlier forecast, not an independent observation. Only their directly checkable endpoints are used for comparison; historical sources mentioned solely in the prior are not treated as newly verified evidence.

All current-outbreak counts used below are taken from the reference CSV. Historical reconciliation labels and qualitative explanations are supplied by the cited summaries. No alternative narrative total replaces the reference series. The usable latest records inspected were published before the shared cutoff; report filename, reporting day, publication day and screening day are distinct.

## Counts and hand arithmetic

These are report-date increments, not occurrence-week incidence.

| Endpoint | Cumulative cases | Cases since preceding listed endpoint | Cumulative deaths | Deaths since preceding listed endpoint |
|---|---:|---:|---:|---:|
| September 6 | 6,686 | baseline | 3,226 | baseline |
| September 13 | 7,258 | 7,258 − 6,686 = 572 | 3,510 | 3,510 − 3,226 = 284 |
| September 20 | 7,733 | 7,733 − 7,258 = 475 | 3,732 | 3,732 − 3,510 = 222 |
| September 27 | 8,116 | 8,116 − 7,733 = 383 | 3,924 | 3,924 − 3,732 = 192 |
| October 2 | 8,442 | 8,442 − 8,116 = 326, five days | 4,080 | 4,080 − 3,924 = 156, five days |

For September 28–October 2, successive case increments are `55, 53, 76, 76, 66`: `55+53=108`, `108+76=184`, `184+76=260`, `260+66=326`. Death increments are `30, 28, 36, 24, 38`: `30+28=58`, `58+36=94`, `94+24=118`, `118+38=156`. The October 2 steps are `8,442−8,376=66` and `4,080−4,042=38`. None is explicitly identified as a current retrospective dump.

The preceding Monday–Friday, September 21–25, added `7,989−7,733=256` cases and `3,852−3,732=120` deaths. The latest matched five-day totals are higher by `326−256=70` and `156−120=36`, or approximately `70/256=27.3%` and `36/120=30.0%`. A seven-day scaling, solely for context, is `326×7/5=2,282/5=456.4` case reports and `156×7/5=1,092/5=218.4` death reports. Neither the increased report flow nor this scaling separates incidence from delayed reports.

The older reconciliation episode shows that substantial backfill is possible. For July 19–26, reference increments were `3,262−2,423=839` cases and `1,437−967=470` deaths. The national spread summary attributes 272 cases and 174 deaths to retrospective reconciliation: `272/839≈0.324` and `174/470≈0.370`. These are shares of a historical report stream, not missing fractions of the October occurrence cohort. The higher historical death share supports distinguishing the metrics, but does not estimate their current lag difference.

One numerical source disagreement is retained explicitly. The spread narrative labels May 28 and 29 increases as 84 and 54; the reference series gives `210−125=85` and `263−210=53`. Both total 138 across the two days. Only the reference increments are used. Historical geographical reallocation and the current unallocated Ituri deaths are not counted as new national reports: geographical completeness can improve without any change to national totals.

## Truncation, delay shape and missing information

The snapshot lacks October 3 and 4 rows. That is incomplete observation of the report stream, not evidence that all events on those dates went unreported. I do not add two-sevenths to the missing fraction or substitute October 2 for the requested Sunday endpoint. The lack of an explicit current epi-week incompleteness flag in the selected evidence is distinct from the observable two-day endpoint gap. Events occurring late in an occurrence week have less time to be reported by Sunday; that general right-truncation principle motivates a sizable missing share even without a current measured delay histogram.

The context summary reports community-engagement submissions from 8 of 28 Ituri zones on September 30 and 9 of 28 on October 1: `8/28=2/7≈28.6%`, `9/28≈32.1%`. This is a particular response-reporting channel, not case-report completeness, and is not inserted into the forecast as an ascertainment fraction. Together with persistent resistance, response-worker disruption and the reported fire, it argues against assuming rapid uniform improvement. These findings do not quantify the fraction delayed nationally. Confirmed deaths still awaiting health-zone assignment on October 2 indicate unresolved data integration, but are already confirmed reports; they are not evidence of additional national death backfill.

Historical capacity expansion and backlog clearance support a substantial first- and second-week catch-up component. Weak data integration and uneven access support a longer tail. Death reporting is elicited as slower because retrospective attribution can add delay beyond the date of death; this is a general epidemiological judgment, consistent with historical reconciliation, not a measured October death-delay estimate. Capacity expansion can simultaneously shorten future delays and reveal older reports. Changes in incidence, reporting capacity, cooperation and reconciliation are confounded in the cumulative series.

The inspected permitted evidence does not identify: a current national backlog size; a representative onset-to-report or death-to-report lag histogram; a current quantitative turnaround distribution; the September 28–October 4 backlog-dump fraction; the number of eventual reports belonging to this occurrence cohort; or numerical revisions by occurrence week across successive vintages. No such quantities are invented. Suspected-event stocks and geographical allocation gaps are not treated as the denominator or as delayed confirmed events. The distribution below is expert elicitation with broad uncertainty, not a statistically identified delay estimate or calibrated confidence interval.

## Prior comparison and changes

The mounted forecast targeted September 21–27, anchored on September 26 at 8,067 cases and 3,901 deaths. Those anchors and its September 20 values match the current series; no revision to these quoted historical endpoints is demonstrated. The now-visible September 27 row adds `8,116−8,067=49` cases and `3,924−3,901=23` deaths. Its six-day report totals of 334 and 169 therefore become `334+49=383` and `169+23=192`. Against its descriptive full-week scalings of 389.667 and 197.167, differences are `383−389.667=−6.667` and `192−197.167=−5.167`. This is an endpoint-scaling check only.

The next five days add 326 cases and 156 deaths, but the occurrence dates are unknown and the prior +1 reporting week ends October 4, beyond the current anchor. Consequently the prior predicted +1 late fractions of 0.260 cases and 0.240 deaths cannot be scored. There is no basis to treat all these new reports as prior-cohort fill-in or to claim validation of its missing fractions.

I increase the case median missing fraction from 0.580 to 0.600 and deaths from 0.680 to 0.700: a judgmental `0.020` increase for each. Recent disruption and persistently patchy reporting weaken the prior's modest improvement assumption; the missing weekend itself supplies no deterministic increase. The broad headline uncertainty is retained. Cases shift from median late bins `(0.260,0.140,0.080,0.040)` and tail 0.060 to `(0.250,0.150,0.090,0.040)` and tail 0.070. Deaths shift from `(0.240,0.170,0.110,0.060)` and tail 0.100 to `(0.230,0.170,0.120,0.070)` and tail 0.110. These small slower-reporting adjustments are elicited sensitivity to new context, not estimates extracted from the report increments. The method is retained for transparency, while the bin medians and uncertainty slopes are re-elicited.

## Joint scenarios and exact mapping to every CSV fraction

Write L1–L4 for the incremental fractions arriving in subsequent weeks, R for the fraction arriving after week +4, U for the fraction unreported at week 0, and Sk for the residual after week k. For each metric separately, choose a rank `z` uniformly distributed over `[-10,10]` and interpolate linearly between the following endpoint scenarios. The median is at z=0. This describes a continuous mixture of coherent paths, not equally weighted discrete points. It requires no sampling or numerical computation.

| Metric and rank | Reported by week 0 | L1 | L2 | L3 | L4 | R | U |
|---|---:|---:|---:|---:|---:|---:|---:|
| Cases, −10 | .650 | .180 | .100 | .050 | .020 | .000 | .350 |
| Cases, 0 | .400 | .250 | .150 | .090 | .040 | .070 | .600 |
| Cases, +10 | .150 | .320 | .200 | .130 | .060 | .140 | .850 |
| Deaths, −10 | .550 | .190 | .130 | .090 | .040 | .000 | .450 |
| Deaths, 0 | .300 | .230 | .170 | .120 | .070 | .110 | .700 |
| Deaths, +10 | .050 | .270 | .210 | .150 | .100 | .220 | .950 |

The exact median same-week proportions, 0.400 cases and 0.300 deaths, are judgment calls based on finite week-end follow-up, historical catch-up and current access constraints. The optimistic endpoints allow no tail after four weeks; the pessimistic endpoints allow 0.140 cases and 0.220 deaths beyond four weeks. Those bounds deliberately span markedly different reporting conditions. The uniform rank is an elicitation convention, not evidence for a uniform biological or reporting process. R can be assigned across later finite weeks; no mass is assigned to never reporting, and no precise timing after +4 is asserted.

All five late components increase with the same rank within a metric. This assumes strong positive dependence: poorer reporting leaves more missing initially and more arriving in every later bin. The tail grows proportionally more, allowing a slower catch-up profile as friction increases. This excludes some real possibilities, such as a delay shifting mass out of +1 while holding U fixed, so week-specific uncertainty may be understated. Separate independent ranks for cases and deaths define a full joint distribution if needed; cross-metric dependence is not identified or required for the requested marginals.

For any row, `Q(p)=b+a(20p−10)`. The constants and slopes below specify every numerical CSV entry, including the derived residuals.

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
| deaths | unreported_this_week | 0 | .700 | .025 |
| deaths | late_report_fraction | +1 | .230 | .004 |
| deaths | late_report_fraction | +2 | .170 | .004 |
| deaths | late_report_fraction | +3 | .120 | .003 |
| deaths | late_report_fraction | +4 | .070 | .003 |
| deaths | still_unreported_fraction | +1 | .470 | .021 |
| deaths | still_unreported_fraction | +2 | .300 | .017 |
| deaths | still_unreported_fraction | +3 | .180 | .014 |
| deaths | still_unreported_fraction | +4 | .110 | .011 |

The CSV columns `lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90` correspond respectively to percentiles `5,10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,85,90,95` and ranks `−9,−8,−7,−6,−5,−4,−3,−2,−1,0,1,2,3,4,5,6,7,8,9`. Thus each row starts at `b−9a` and advances in eighteen steps of size a to `b+9a`. Every value is exactly representable at three decimals; no rounding interpolation is hidden.

Hand examples: case U lo90 is `.600−9×.025=.375`, hi90 is `.600+.225=.825`. Death U bounds are `.700−.225=.475` and `.700+.225=.925`. Case L1 starts at `.250−9×.007=.187`, followed by `.194,.201,...,.313`. Case S2 lo70 is `.200−7×.013=.109`; death S1 hi40 is `.470+4×.021=.554`. This row table and rank mapping trace all `18×19=342` fraction cells.

Coherence by hand for every rank:

- Cases: constants `.250+.150+.090+.040+.070=.600`; slopes `.007+.005+.004+.002+.007=.025`. Therefore `U=L1+L2+L3+L4+R` identically. Subtracting L1 gives `S1=(.600−.250)+(.025−.007)z=.350+.018z`; subtracting L2 gives `.200+.013z`; then `.110+.009z`; then `.070+.007z=R`.
- Deaths: constants `.230+.170+.120+.070+.110=.700`; slopes `.004+.004+.003+.003+.011=.025`. Successive residuals are `.470+.021z`, `.300+.017z`, `.180+.014z`, `.110+.011z=R`.
- Endpoint case sums: `.180+.100+.050+.020+0=.350`; `.320+.200+.130+.060+.140=.850`. Endpoint death sums: `.190+.130+.090+.040+0=.450`; `.270+.210+.150+.100+.220=.950`. Together with the same-week fractions in the scenario table, each path sums to one.

Quantiles generally do not add. Here they do, because every output quantity is increasing in the same rank within a metric. Thus the conservation identities hold exactly at all scenarios, all listed quantiles and the medians, as a consequence of the explicit dependence assumption.

## Interpretation and implied counts for context

Cases: median U **.600**, central 90% **[.375,.825]**. Median incremental late fractions are **.250,.150,.090,.040**; residuals are **.350,.200,.110,.070**. Of initially delayed cases, `(.250+.150)/.600=.400/.600=66.7%` arrive within two weeks, and `(.600−.070)/.600=.530/.600≈88.3%` within four.

Deaths: median U **.700**, central 90% **[.475,.925]**. Median late fractions are **.230,.170,.120,.070**; residuals are **.470,.300,.180,.110**. Of initially delayed deaths, `.400/.700≈57.1%` arrive within two weeks, and `.590/.700≈84.3%` within four. The eventual cohorts are therefore 93% and 89% reported by +4 on the median paths, with the rest arriving later.

Absolute occurrence-cohort sizes cannot be inferred from these report-date totals. If eventual sizes are C cases and D deaths, implied median late counts are `(.250C,.150C,.090C,.040C)` and `(.230D,.170D,.120D,.070D)`, plus `.070C` and `.110D` after four weeks. For a concrete scale illustration only, take **C=456** and **D=218**, the rounded five-day-to-seven-day report-flow scalings above. Equating report-flow scale with eventual cohort size is an illustrative assumption, not a cohort-size estimate or four-week count forecast.

| Illustrative cohort | Initially missing | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
|---|---:|---:|---:|---:|---:|---:|
| C=456 | 456×.600=273.60 | 456×.250=114.00 | 456×.150=68.40 | 456×.090=41.04 | 456×.040=18.24 | 456×.070=31.92 |
| D=218 | 218×.700=152.60 | 218×.230=50.14 | 218×.170=37.06 | 218×.120=26.16 | 218×.070=15.26 | 218×.110=23.98 |

Checks: `114+68.40=182.40`, `182.40+41.04=223.44`, `223.44+18.24=241.68`, `241.68+31.92=273.60`; `50.14+37.06=87.20`, `87.20+26.16=113.36`, `113.36+15.26=128.62`, `128.62+23.98=152.60`. These are fractional expected-count illustrations conditional on the hypothetical denominators. Dividing the observed report increments by the same-week reporting fraction would wrongly treat a mixture of occurrence cohorts as on-time reporting from this cohort, and is not done.

## Manual self-check and limitations

The CSV contains the exact requested 27-column header and 18 data rows, nine for each metric: one U, four L and four S. Each row contains 19 fractions, with three decimal places, and the prescribed dates and horizon labels. All slopes are positive, proving ascending percentile values and nested central intervals. Scenario endpoints lie in [0,1]; convex interpolation preserves that bound. Every Lk is nonnegative, so residuals decrease with k and remain at or below U on every path and, under the shared-rank construction, at every reported quantile.

For an additional check, case 5th-percentile U is `.375=.187+.105+.054+.022+.007`, with residuals `.188,.083,.029,.007`; death 95th-percentile U is `.925=.266+.206+.147+.097+.209`, with residuals `.659,.453,.306,.209`. These agree with the CSV. The median identities and all scenario identities hold exactly, exceeding the requested approximate median conservation.

The main limitation is identification: a single cumulative report-date series and qualitative summaries do not reveal an occurrence-cohort delay distribution. No current measured turnaround, current backlog fraction or occurrence-week revision triangle was available in the selected permitted evidence. The exact medians, endpoints, uniform rank and dependence are judgment calls, and the intervals express those judgments rather than empirical calibration. The unobserved final weekend adds uncertainty without proving a reporting failure. No fraction or residual includes never-reported cases or deaths.
