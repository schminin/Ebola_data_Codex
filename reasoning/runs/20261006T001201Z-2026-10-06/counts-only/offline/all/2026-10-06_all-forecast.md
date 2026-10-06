# DRC combined forecast — 2026-10-06

## Scope, evidence, and shared frame

This is a population-level forecast of reported confirmed counts, endpoint dynamics, neighbour reports, permanent missingness, and recoverable delay. All arithmetic was done by hand; tools were used only to read frozen repository files and write literal output files. No internet or operational biological/clinical material was used.

The runtime contract fixes `forecast_date` at **2026-10-06** and the information cutoff at **2026-10-06T14:39:38Z**. I read and reused:

- `data/processed/DRC_numerical_data_daily.csv`, the reference national cumulative confirmed-case and confirmed-death series;
- `data/processed/uganda/numerical_data_uganda_cases.csv` and `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, the available Uganda series/snapshot; and
- `reasoning/2026-09-29_all-forecast.md` plus all five `prior_forecasts/all/*/2026-09-29.csv` artifacts, the mounted prior.

The last DRC row at or before the cutoff is **2026-10-02**, with **8,442 confirmed cases** and **4,080 confirmed deaths**. It is the shared `anchor_date`; its counts are the separate anchors. The snapshot contains no row-level publication timestamps, so the frozen pipeline contract establishes cutoff eligibility. The current-week ending for delay is Sunday **2026-10-04**, and the forecast Sundays strictly after issue are October 11, October 18, October 25, and November 1.

| Horizon | Horizon date / week ending | Days from anchor |
|---|---|---:|
| +1 | 2026-10-11 | 9 |
| +2 | 2026-10-18 | 16 |
| +3 | 2026-10-25 | 23 |
| +4 | 2026-11-01 | 30 |

All CSVs carrying the shared-frame columns use exactly those dates and offsets. The only forecast country is `DRC`. The neighbour set is **Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia**; `ANY_NEIGHBOUR` is an aggregate rather than a tenth country.

The +1 Numbers bridge is October 3–11 inclusive (nine days). The delay +1 arrival week is October 5–11, while its horizon-0 cohort ends October 4; this distinction prevents treating the two unobserved October 3–4 days as late arrivals for that cohort. Spillover events start strictly after the October 6 issue cutoff, so its first window has approximately five calendar days although it carries the common anchor offset.

## Update against the mounted prior

The prior issue anchored on September 26 at 8,067 cases and 3,901 deaths. Observations now add **8,442 - 8,067 = 375 cases** and **4,080 - 3,901 = 179 deaths** through October 2, six days after that anchor. Its October 4 median endpoint was 8,467 cases and 4,101 deaths (400/200 new over an eight-day bridge). A constant-duration comparison to six eighths of that median is 300 cases and 150 deaths; the observed partial bridge is 75 cases and 29 deaths higher. The prior endpoint is not fully observed, so it cannot receive a formal error score, but matching it would require only 25 cases and 21 deaths over October 3–4. I therefore moved the central reported trajectory from declining to approximately plateauing and placed more mass on renewed report growth. No new independent ascertainment, delay-triangle, subnational-hotspot, or neighbour-surveillance evidence is present, so those components retain their deliberately broad judgment ranges rather than claiming a measured change.

## Current reported dynamics and response assumptions

Complete matched seven-day windows from the reference series are:

| End date | Cases calculation | Deaths calculation |
|---|---:|---:|
| 2026-09-19 | 7,672 - 7,200 = 472 | 3,699 - 3,475 = 224 |
| 2026-09-26 | 8,067 - 7,672 = 395 | 3,901 - 3,699 = 202 |
| 2026-10-02 | 8,442 - 7,989 = 453 | 4,080 - 3,852 = 228 |

Thus the current weekly report baseline is 453 cases and 228 deaths. The latest week is 453/395 = **1.147** for cases and 228/202 = **1.129** for deaths, after the earlier decline. These are report-growth proxies only: there is no onset curve or generation-time input with which to estimate Rt or a biological doubling time. Daily additions over September 27–October 2 are cases 49,55,53,76,76,66 and deaths 23,30,28,36,24,38, which are uneven enough to retain catch-up uncertainty.

No repository material identifies a new intervention, coverage, effect size, disruption, or change in response timing. I include no independently imposed pharmaceutical or programme effect. Any ongoing control effect is already in the observed curve; the lower paths represent stronger continued control/fast reporting and upper paths represent rebound/delayed recognition, without attributing either to a documented intervention.

## Reported numbers: joint paths, quantiles, and turning points

Five paired, equally weighted paths (A–E, each **0.20**) define the joint distribution. Entries are reported new confirmed counts: +1 is the nine-day anchor-to-Sunday bridge; subsequent entries are the seven-day ending increments.

| Path | Cases +1,+2,+3,+4 | Deaths +1,+2,+3,+4 | Interpretation |
|---|---|---|---|
| A | 430, 280, 180, 120 | 210, 130, 80, 50 | resumed decline |
| B | 520, 430, 350, 290 | 260, 215, 180, 150 | gradual decline |
| C | 590, 500, 460, 430 | 300, 250, 230, 210 | plateau / slow easing |
| D | 690, 650, 520, 390 | 350, 330, 270, 200 | catch-up or rebound, then easing |
| E | 800, 800, 950, 1,150 | 420, 440, 520, 650 | sustained reacceleration |

For scale, holding the current rate across the nine-day bridge gives 453 x 9/7 = **582.43** cases and 228 x 9/7 = **293.14** deaths. Path C's 590/300 is the central near-current-rate choice; A/B permit renewed decline and D/E protect against the observed rise becoming sustained. These integer paths were elicited against the current series, not fitted estimates. Uncertainty widens with horizon because the path totals diverge: case +4 new ranges 120–1,150 and death +4 50–650, while cumulative intervals are necessarily non-decreasing.

Adding the anchors pathwise produces:

| Path | Case cumulative +1,+2,+3,+4 (add 8,442) | Death cumulative +1,+2,+3,+4 (add 4,080) |
|---|---|---|
| A | 8,872, 9,152, 9,332, 9,452 | 4,290, 4,420, 4,500, 4,550 |
| B | 8,962, 9,392, 9,742, 10,032 | 4,340, 4,555, 4,735, 4,885 |
| C | 9,032, 9,532, 9,992, 10,422 | 4,380, 4,630, 4,860, 5,070 |
| D | 9,132, 9,782, 10,302, 10,692 | 4,430, 4,760, 5,030, 5,230 |
| E | 9,242, 10,042, 10,992, 12,142 | 4,500, 4,940, 5,460, 6,110 |

Every counts-cell is the applicable ordered atom from these tables. With five 0.20 atoms, the displayed .05,.10,.15,.20 quantiles are the lowest atom; .25–.40 the second; .45–.60 the third; .65–.80 the fourth; and .85–.95 the fifth. This 4,4,4,4,3 repetition supplies all 19 interval columns. For example, case +4 new values sort to 120,290,390,430,1,150, while case +4 cumulatives sort to 9,452,10,032,10,422,10,692,12,142. At +1, each cumulative atom is exactly anchor plus its same-path new atom; later cumulative quantiles intentionally are not constructed by adding marginal quantiles.

The reported death-to-case relationship is allowed to change by path and horizon, rather than enforcing an unsupported weekly fatality ratio. For example, C's new death/case ratios are 300/590 about .508, 250/500=.500, 230/460=.500 and 210/430 about .488. Death reductions can lag case reductions; all paths preserve cumulative deaths below cumulative cases.

Turning-point classifications are derived from those exact paths, using the endpoint new-report rate, never the cumulative series. The present regime is the moderate prior decline/recent rebound mixture. Against the current weekly baselines, classify an endpoint as peak/decline below 0.60, continued trend from 0.60 to below 0.90, plateau from 0.90 to 1.10 inclusive, and reacceleration above 1.10. The case cutoffs are 453 x .60 = **271.8**, x .90 = **407.7**, x 1.10 = **498.3**; death cutoffs are 136.8, 205.2, 250.8. For +1 I normalize bridge counts to a weekly rate by multiplying by 7/9.

| Metric / horizon | A | B | C | D | E |
|---|---|---|---|---|---|
| cases +1 | continued | continued | plateau | reacceleration | reacceleration |
| cases +2 | continued | plateau | reacceleration | reacceleration | reacceleration |
| cases +3 | peak/decline | continued | plateau | reacceleration | reacceleration |
| cases +4 | peak/decline | continued | plateau | continued | reacceleration |
| deaths +1 | continued | continued | plateau | reacceleration | reacceleration |
| deaths +2 | peak/decline | plateau | plateau | reacceleration | reacceleration |
| deaths +3 | peak/decline | continued | plateau | reacceleration | reacceleration |
| deaths +4 | peak/decline | continued | plateau | continued | reacceleration |

Summing the 0.20 path weights gives the CSV regimes. Cases are respectively (+1 through +4) continued **.40,.20,.20,.40**; plateau **.20,.20,.20,.20**; peak **.00,.00,.20,.20**; reacceleration **.40,.60,.40,.20**; any substantial change **.60,.80,.80,.60**. Deaths are continued **.40,.00,.20,.40**; plateau **.20,.40,.20,.20**; peak **.00,.20,.20,.20**; reacceleration **.40,.40,.40,.20**; any **.60,1.00,.80,.60**. Thus `continued_trend + any_substantial_change = 1` and the three components of `any` sum to it on every row. Non-monotonicity is expected from endpoint categories, not a cumulative-event probability.

## Permanent underreporting

`reporting_rate` is eventual confirmed reports divided by true events up to the anchor; pending reports are deliberately excluded from permanent underreporting. The observed cumulative death/case ratio is 4,080/8,442 about **.4833**. It is not a resolved-cohort CFR: outcomes/reports are delayed and cases/deaths are differently ascertained. There is no true-event denominator, expected-CFR estimate, community-death share, contact-follow-up gap, testing history, suspected-never-tested denominator, or care-seeking/access measurement in the files read. I therefore retain broad sensitivity judgments rather than present a derived measurement.

Use equal-weight reporting-rate atoms cases **.300,.460,.580,.690,.840** and deaths **.450,.600,.700,.800,.900**. Death reporting is judged higher because deaths are more visible in surveillance, but this is uncertain. At the central rates, the ascertainment-adjusted cumulative death/case ratio is .4833 x .580/.700 about **.401**; the paired extremes yield .4833 x .300/.450 about .322 through .4833 x .840/.900 about .451. This is only a plausibility check, not an estimator of a current-outbreak CFR.

For each atom, `underreporting_rate = 1 - reporting_rate` and `underreporting_factor = 1/reporting_rate`. Case complements sorted low-to-high are .160,.310,.420,.540,.700 and factors 1.19,1.45,1.72,2.17,3.33. Death complements are .100,.200,.300,.400,.550 and factors 1.11,1.25,1.43,1.67,2.22. The same 4,4,4,4,3 quantile rule generates all six rows, reversing ranks for the complement/reciprocal as required. Ascertainment is held stable over the four-week Numbers window: it informs interpretation, not a multiplier applied to reported-count forecasts.

## Recoverable late reporting

The cohort is events in the seven days ending October 4 that will eventually be reported as confirmed. The series ends October 2 and includes neither onset/death dates nor an onset/death-to-report revision triangle, a report-delay histogram, or a confirmed-backlog stock. Accordingly the following is a judgemental fast-to-slow reporting mixture, informed only by uneven daily reports; it does not claim observed delay measurement. Death reporting is modestly faster in the central/fast paths because deaths may be more visible, though the available data cannot test this.

Entries are U (unreported at week end), L1–L4 (incremental later fractions), and S1–S4 (residual fractions), again for equal-weight paths A–E:

| Metric/path | U | L1,L2,L3,L4 | S1,S2,S3,S4 |
|---|---:|---|---|
| cases A | .200 | .120,.050,.020,.005 | .080,.030,.010,.005 |
| cases B | .350 | .200,.090,.035,.015 | .150,.060,.025,.010 |
| cases C | .500 | .280,.120,.060,.020 | .220,.100,.040,.020 |
| cases D | .650 | .300,.160,.090,.050 | .350,.190,.100,.050 |
| cases E | .800 | .300,.200,.120,.080 | .500,.300,.180,.100 |
| deaths A | .150 | .100,.035,.010,.004 | .050,.015,.005,.001 |
| deaths B | .250 | .150,.060,.025,.010 | .100,.040,.015,.005 |
| deaths C | .400 | .220,.100,.045,.020 | .180,.080,.035,.015 |
| deaths D | .550 | .250,.140,.080,.040 | .300,.160,.080,.040 |
| deaths E | .700 | .250,.180,.120,.070 | .450,.270,.150,.080 |

By construction S1=U-L1, S2=S1-L2, S3=S2-L3, and S4=S3-L4. For example, case C is .500-.280=.220; -.120=.100; -.060=.040; -.020=.020. Each path also has U=L1+L2+L3+L4+S4. The CSV interval values are the sorted atom quantiles with the same 4,4,4,4,3 rule; residuals are non-increasing and no value exceeds U at the same quantile. S4 is recoverable reports arriving after four weeks, not permanent missingness.

To connect delay and counts without double counting, use illustrative median eventual cohort sizes of 450 cases and 225 deaths, near the latest weekly reported scale but not observed onset cohorts. Central-path late report allocations are cases 450 x (.280,.120,.060,.020) = **126,54,27,9** and deaths 225 x (.220,.100,.045,.020) = **49.5,22.5,10.125,4.5** expected reports. They fit beneath path C's reported increments 590,500,460,430 and 300,250,230,210 respectively; remaining reports arise from other cohorts/days. Fractional values are expected allocations, not fractional people. In every other path the analogous allocations are also below its count increment, so delayed reports are included in Numbers once, not added again.

## Spillover

Uganda's mounted aggregate snapshot dated July 28 records 20 confirmed cases, 2 deaths, 15 imported cases, 5 local cases, 18 recoveries, and zero active contacts under follow-up. Its case series shows the last new case on June 21 and zero additions through July 28. This is evidence of prior imported and local confirmed reporting during the outbreak and of some past containment context; it does not establish current zero risk, source attribution for every prior import, or current surveillance performance. There are no mounted current DRC subnational hotspots, border-distance data, mobility volumes, or contemporaneous preparedness/surveillance data for the nine destinations. I therefore do not invent a border-hotspot location.

The forecast defines `imported_case` exactly as any at-least-one newly officially confirmed BDBV case after cutoff, of any origin, by the horizon. `local_transmission` is at least one country-acquired confirmed case in the same window, hence a subset. Marginal cumulative probabilities (imported +1,+2,+3,+4; local +1,+2,+3,+4) are:

| Neighbour | Imported | Local transmission |
|---|---|---|
| Angola | .006,.012,.018,.024 | .001,.003,.005,.008 |
| Burundi | .015,.030,.045,.060 | .003,.007,.013,.020 |
| Central African Republic | .012,.024,.036,.048 | .003,.006,.010,.015 |
| Republic of the Congo | .010,.020,.030,.040 | .002,.005,.008,.012 |
| Rwanda | .020,.040,.060,.080 | .004,.010,.018,.028 |
| South Sudan | .025,.050,.075,.100 | .006,.014,.024,.035 |
| Tanzania | .010,.020,.030,.040 | .002,.005,.009,.014 |
| Uganda | .080,.160,.230,.300 | .020,.050,.080,.110 |
| Zambia | .008,.016,.024,.032 | .002,.004,.007,.010 |

Uganda is highest because of its documented outbreak precedent. The eastern/northeastern countries receive a weak structural connectivity prior; CAR/Republic of the Congo moderate-low values; Angola/Zambia lower nonzero values. These are judgmental rankings, explicitly limited by missing geography, movement, and preparedness evidence. They are conditional on the shared national trajectory: scenario source-pressure multipliers A–E are .75,.90,1.00,1.15,1.20. Their equal-weight mean is (.75+.90+1.00+1.15+1.20)/5 = **1.00**, so the table is the marginal result. It treats the observed late-week rebound as sufficient to avoid reducing the prior spillover frame, while the lower paths retain control/decline.

Dependence is unknown. I use a 50:50 mixture of valid nested common-shock events (`ANY=max_i p_i`) and mutually exclusive destination events (`ANY=sum_i p_i`). This is a transparent midpoint between bounds, not an independence claim. At each horizon, thresholds can be nested over time and local-event thresholds nested inside the corresponding imported-event threshold, preserving cumulative monotonicity and local <= imported. Thus `ANY=(max+sum)/2`: imported values are (.080+.186)/2=.133, (.160+.372)/2=.266, (.230+.548)/2=.389, (.300+.724)/2=.512; local values are (.020+.043)/2=.0315 rounded .032, (.050+.104)/2=.077, (.080+.174)/2=.127, (.110+.252)/2=.181. Each lies between max and sum and remains below one.

## Cross-deliverable reconciliation and checks

Numbers and turning points use the same five paths and weights; turning labels are path classifications of endpoint new reports, not the cumulative curve or just its median. Numbers forecast reported confirmations. Eventual ascertainment is stable, while the path and delay scenarios allow report timing/catch-up to vary; no underreporting factor is applied to reported counts. The late-week rise is therefore interpreted as evidence against declaring a continuing decline, but not as proof of transmission growth absent onset data.

Permanent missingness and delay partition missing true events. For a cohort with reporting rate r and residual recoverable delay S_k, the true-event share reported by +k is **r(1-S_k)**. Using central values, cases are .580 x (.780,.900,.960,.980) = **.4524,.5220,.5568,.5684**; deaths are .700 x (.820,.920,.965,.985) = **.5740,.6440,.6755,.6895**. At week end they are .580 x .500=.290 and .700 x .600=.420. These rise toward but do not exceed eventual reporting rates .580/.700, and the complementary true-event missing shares are `(1-r)+rS_k`. Delay allocations were checked to fit within the reported Numbers paths, so no delayed reports are double counted.

Spillover uses the same anchor and trajectory uncertainty: declining A/B reduce source pressure, C maintains it, and D/E raise it; only the probability-average is printed. No country-specific current DRC exposure is asserted without subnational evidence. Manual self-check: the five artifacts have 16, 40, 80, 6, and 18 data rows; headers match the requested schemas. All displayed intervals are ordered, count increments are non-negative integers, cumulative paths are non-decreasing and at least the anchor, and +1 cumulative values equal anchor plus +1 new values at every quantile. Spillover is cumulative by horizon, each local probability is no greater than imported, and each ANY value satisfies the stated bounds. Underreporting transforms are coherent (to displayed rounding); delay scenario identities hold exactly before quantiling and residual quantiles decrease. The five outputs are mutually coherent under the stated evidence limitations.

Outputs: `forecasts/all/numbers/2026-10-06.csv`, `forecasts/all/turning_points/2026-10-06.csv`, `forecasts/all/spread/2026-10-06.csv`, `forecasts/all/underreporting/2026-10-06.csv`, and `forecasts/all/future_underreporting/2026-10-06.csv`.
