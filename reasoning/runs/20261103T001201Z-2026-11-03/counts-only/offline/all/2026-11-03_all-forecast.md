# DRC combined forecast — 2026-11-03

## Scope, source ledger, and information cutoff

This is a population-level forecast of reported confirmed counts, report-series regimes, cross-border confirmation events, permanent non-reporting, and recoverable reporting delay. All arithmetic, percentile selection, and consistency checks below were done by hand. Tools were used only to discover/read files and write literal artifacts; no forecast calculation or intermediate calculation was executed as code. No internet, operational biological material, or clinical implementation material was used.

The runtime contract fixes forecast_date **2026-11-03** and information cutoff **2026-11-03T00:50:55Z**. These override the wall-clock time of artifact creation. Inputs were loaded once and reused across deliverables:

| Repository file actually read | Use and limitations |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` | Full national reference series, including the two required confirmed-count columns; all DRC observed counts below come from this file. |
| `data/processed/DRC_numerical_data_daily_metadata.json` | Read the combined-series/upstream/fallback portions returned with the series. Its fallback identifies the 31 October report and agrees on 10,467 cases and 5,103 deaths. Individual upstream entries end on 29 October at 10,351 and 5,026; they do not override the combined CSV. The metadata checked_at field is stale relative to its contents. |
| `data/processed/uganda/numerical_data_uganda_cases.csv` | May–July report history: 1 on 15 May, cumulative 19 by 5 June, 20 by 21 June, unchanged in available rows through 28 July. |
| `data/processed/uganda/numerical_data_uganda_numerical_values.csv` | Latest row 28 July: 20 confirmed cases, 2 deaths, 15 imported and 5 local cases, 0 active contacts under follow-up, 821 completed follow-ups out of 831 contacts listed. These are historical aggregate surveillance signals. |
| `data/processed/uganda/numerical_data_uganda_metadata.json` | Confirms snapshot and case-series end on 28 July. No inference of zero August–November cases is made. |
| `reasoning/2026-10-27_all-forecast.md` | Previous reasoning for this exact task, used as a prior to reassess. Earlier files mentioned inside it were not mounted/read and are not treated as fresh evidence. |
| `prior_forecasts/all/numbers/2026-10-27.csv`, `prior_forecasts/all/turning_points/2026-10-27.csv`, `prior_forecasts/all/spread/2026-10-27.csv`, `prior_forecasts/all/underreporting/2026-10-27.csv`, `prior_forecasts/all/future_underreporting/2026-10-27.csv` | All five prior artifacts read and compared below. |

Directory discovery found only processed surveillance inputs, not current geographically resolved summaries, intervention-effect summaries, or reporting triangles. `outdated_INSP_reports.csv` was listed but not used. Per-row publication timestamps are unavailable; eligibility relies on the contract's frozen repository snapshot, with all used observation dates preceding the issue time. The upstream-versus-combined metadata difference is a freshness difference, not a reason to replace the mandated reference counts. No information dated after the cutoff is used.

## One shared frame

The last DRC row reporting either target cumulative metric is **2026-10-31**, and both targets are present on that date. Anchors are **10,467 confirmed cases** and **5,103 confirmed deaths**. The blank death entry on 30 October is missing, not zero.

| Field | Value |
|---|---|
| forecast_date | 2026-11-03 |
| anchor_date | 2026-10-31 |
| country / source_countries | DRC |
| current_week_ending | 2026-11-01 |
| recent onset/date-of-death cohort | 2026-10-26 through 2026-11-01, inclusive |
| +1 horizon_date / days_from_anchor | 2026-11-08 / 8 |
| +2 horizon_date / days_from_anchor | 2026-11-15 / 15 |
| +3 horizon_date / days_from_anchor | 2026-11-22 / 22 |
| +4 horizon_date / days_from_anchor | 2026-11-29 / 29 |

The horizon dates are the first four Sundays strictly after 3 November. Numbers +1 covers 1–8 November inclusive; +2 through +4 cover seven days each. Late-report +1 covers 2–8 November, with its cohort's missing fraction defined at the end of 1 November; this one-day distinction is intentional. Spillover events start strictly after the issue time, not after the anchor, so their risk window is shorter than the first Numbers bridge. Its days_from_anchor column is nevertheless the common frame descriptor required by the schema.

Neighbours are Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia. ANY_NEIGHBOUR is their union, not another country.

## Current dynamics and reassessment of all five priors

Recent Sunday differences calculated from the DRC reference are:

| Week ending | New reported confirmed cases | New reported confirmed deaths |
|---|---:|---:|
| 4 October | 8,603−8,116 = 487 | 4,148−3,924 = 224 |
| 11 October | 9,066−8,603 = 463 | 4,381−4,148 = 233 |
| 18 October | 9,552−9,066 = 486 | 4,602−4,381 = 221 |
| 25 October | 10,060−9,552 = 508 | 4,887−4,602 = 285 |

For directly comparable complete seven-day windows ending on Saturdays, cases are 9,964−9,455 = **509** on 24 October and 10,467−9,964 = **503** on 31 October; deaths are 4,841−4,561 = **280** and 5,103−4,841 = **262**. Cases have (503−509)/509 = −6/509 ≈ **−1.18%** weekly growth; deaths have (262−280)/280 = −18/280 ≈ **−6.43%**. Report-ratio proxies are 503/509 ≈ **0.988** and 262/280 ≈ **0.936**. They are not estimates of biological Rt: onset timing, generation intervals, and report delays are not identified here. There is no positive doubling time under these latest negative growth estimates, and extrapolating a precise halving time from one noisy comparison would be misleading.

The six days after the latest Sunday contribute 10,467−10,060 = **407 cases** and 5,103−4,887 = **216 deaths**. Comparing those six-day totals directly with complete weekly totals would exaggerate the dip. The 29–31 October death increase is 5,103−5,026 = **77 over two days**; the intervening blank does not establish a one-day spike. Both metrics currently show weak easing after higher reporting, with cases especially close to stationary. No sustained onset-incidence decline is established.

| Deliverable | Comparison with prior and resulting change |
|---|---|
| Numbers | Prior +1 ended 1 November, which is not observed in the current reference. Through 31 October, seven of its eight bridge days have accumulated 503 cases and 262 deaths. Uniformly pacing its bridge medians gives 520×7/8 = 455 cases and 270×7/8 = 236.25 deaths; realised partial totals are 48 and 25.75 higher. These are pace checks, not completed-horizon errors. Only 10,484−10,467 = 17 cases and 5,111−5,103 = 8 deaths separate the observed cumulative totals from the prior full-bridge medians. I increase the new bridge medians to 560 and 300 while retaining later easing and a growth tail. At the shared calendar date 8 November, the new cumulative medians 11,027/5,403 exceed the old +2 medians 10,984/5,371 by 43/32. |
| Turning points | The prior 1 November endpoint is not yet observable. The latest rolling case level 503 is near its prior baseline 509; deaths 262 are below its baseline 280. These support continued uncertainty between easing and plateau, not a scored realised regime. I now normalize the first bridge to a seven-day equivalent before classifying, and use separately updated baselines. The prior raw-bridge classification was not duration-comparable. |
| Spillover | No newer neighbour outcome series is mounted. Uganda's historical totals cannot score the prior October–November event forecasts. I modestly reduce the equal-lead risk elicitation in response to the latest national easing, retaining Uganda's dominant precedent and broad dependence uncertainty. ANY imported +4 changes from .590 to .556 and local +4 from .215 to .199; their calendar windows differ, so this is a model update rather than an outcome comparison. |
| Underreporting | Added confirmed counts do not identify never-reported events. The cumulative reported death/case ratio moves only slightly, from 4,841/9,964 ≈ .4858 to 5,103/10,467 ≈ .4875. I retain the broad reporting-rate prior, explicitly as an assumption rather than measured completeness. |
| Late reporting | There is no onset/death-date reporting triangle to evaluate the prior 25 October cohort. The new 1 November cohort again ends one day beyond the last observation. I retain broadly similar missing-fraction uncertainty, round the central death fraction from .420 to .400 as elicitation, and broaden the after-four-week tail to avoid the prior's near-certain clearance. The change is a modeling judgment, not evidence that delays improved. |

No current repository summary measures pharmaceutical coverage/effectiveness or a new non-pharmaceutical intervention's timing and effect. Existing intervention, access, and surveillance effects are embedded in the observed report pace. Improving control is allowed in easing paths and disrupted control/report catch-up in upper paths. I neither impose a scheduled pharmaceutical benefit within November nor assume interventions have no effect; no separate numerical effect is identifiable from these inputs.

## Numbers: explicitly joint reported-count scenarios

Use five paired case/death trajectories with weights **A=.21, B=.20, C=.18, D=.20, E=.21**, summing to .21+.20+.18+.20+.21 = 1.00. These represent rapid easing, gradual easing, near-stability followed by modest easing, early rebound/catch-up followed by a decline, and sustained growth. The weights and paths are judgmental, informed by recent approximately 500-case/260-death weeks, uncertain reporting, and the prior pace miss. They are not fitted likelihood estimates. Eventual ascertainment is stable over the forecast window; variability in report timing remains allowed.

| Path | Cases new +1,+2,+3,+4 | Deaths new +1,+2,+3,+4 |
|---|---|---|
| A | 360, 280, 200, 140 | 180, 140, 100, 70 |
| B | 480, 420, 360, 300 | 240, 210, 180, 150 |
| C | 560, 500, 480, 460 | 300, 260, 250, 240 |
| D | 700, 600, 430, 350 | 360, 310, 230, 190 |
| E | 900, 900, 1,000, 1,120 | 460, 470, 530, 600 |

The first interval is eight days, so central 560/8 = 70 cases/day and 300/8 = 37.5 deaths/day, equivalent to 490 and 262.5 per seven days. Thus the larger bridge total does not imply a central resurgence. Upper paths combine persistence of transmission and possible reporting catch-up, not a biological estimate of increased transmission alone.

Add each metric's anchor to successive path increments, by hand:

| Path | Cases cumulative +1,+2,+3,+4 | Deaths cumulative +1,+2,+3,+4 |
|---|---|---|
| A | 10,827; 11,107; 11,307; 11,447 | 5,283; 5,423; 5,523; 5,593 |
| B | 10,947; 11,367; 11,727; 12,027 | 5,343; 5,553; 5,733; 5,883 |
| C | 11,027; 11,527; 12,007; 12,467 | 5,403; 5,663; 5,913; 6,153 |
| D | 11,167; 11,767; 12,197; 12,547 | 5,463; 5,773; 6,003; 6,193 |
| E | 11,367; 12,267; 13,267; 14,387 | 5,563; 6,033; 6,563; 7,163 |

Examples: case C +4 = 10,467+560+500+480+460 = 12,467. Death D +4 = 5,103+360+310+230+190 = 6,193. All path cumulative totals are non-decreasing and deaths remain below cases.

For every quantile CSV, columns after identifiers are percentiles **5,10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,85,90,95**. Use the inverse empirical CDF: the first value whose cumulative weight reaches the requested percentile. For an A,B,C,D,E ordered variable, cumulative weights are .21,.41,.59,.79,1.00. Therefore expand values with multiplicities **4,4,3,4,4** in column order. This rule gives all Numbers cumulative rows and new +1/+2 rows.

For new +3 and +4, D crosses below C in both metrics. Sorted labels are **A,B,D,C,E**, with cumulative weights .21,.41,.61,.79,1.00. Their multiplicities are **4,4,4,3,4**. For example, cases new +3 is 200 four times, 360 four times, 430 four times, 480 three times, 1,000 four times. This is why the cumulative median is not the anchor plus marginal medians: 10,467+560+500+430+350 = 12,307, whereas the correct joint-path +4 cumulative median is 12,467. Similarly deaths give 5,103+300+260+230+190 = 6,083 versus the correct 6,153. At +1 alone every cumulative quantile is exactly its new quantile plus the anchor.

New 90% interval widths by horizon are cases 900−360=540, 900−280=620, 1,000−200=800, 1,120−140=980; deaths 460−180=280, 470−140=330, 530−100=430, 600−70=530. Cumulative widths are cases 540,1,160,1,960,2,940 and deaths 280,610,1,040,1,570. Widening reflects cumulative divergence and uncertainty about catch-up versus persistence. All counts are non-negative integers.

These are exact quantiles of a coarse elicited distribution, not empirically validated calibration. The five atoms cause ties and conservative discrete interval coverage (including full scenario support within the nominal 90% interval). The mounted prior has no completed observed Sunday forecast outcome and supplies no long backtest; frequentist calibration cannot honestly be certified. Wide tails and the pace adjustment are calibration judgments, not proof of coverage. The same limitation applies to reporting-rate/delay intervals and spillover probabilities.

## Turning points: classification on each reported-new path

Current reference weekly levels are **503 cases** and **262 deaths**, each from its own complete seven-day window. Current weak easing is treated as a directional regime; its proximity to stationary, especially for cases, makes the division between continued trend and plateau inherently judgmental. To make the four labels exclusive, define endpoint seven-day-equivalent level x relative to current b as follows:

- peak_decline: x < .80b, with a declining segment leading to the endpoint;
- continued_trend: .80b ≤ x < .95b, a modest net fall in the currently easing direction;
- plateau: .95b ≤ x ≤ 1.05b, net near-zero change;
- reacceleration: x > 1.05b, a net upward endpoint/rebound.

These are declared operational definitions of forecast labels, not clinical definitions or fitted thresholds. Plateau has priority over calling near-zero easing a continuation, even though the observed case growth is near zero. A large fall is distinguished from a modest continuation. This semantic choice is needed to satisfy the requested disjoint labels and is a substantial uncertainty in interpreting their probabilities.

Case boundaries are .80×503=402.4, .95×503=477.85, 1.05×503=528.15. Death boundaries are .80×262=209.6, .95×262=248.9, 1.05×262=275.1. For +1 use 7/8 of the bridge count as the endpoint weekly-intensity approximation; assume roughly balanced reporting inside that bridge, allowing integer rounding without changing any label. Case A–E levels are **315,420,490,612.5,787.5**; death levels are **157.5,210,262.5,315,402.5**. Subsequent levels are the actual seven-day increments in the scenario table. Easing paths are assumed to decline within the initial bridge, so the earliest peak_decline label includes an already attained recent peak.

| Horizon | Cases A,B,C,D,E | Deaths A,B,C,D,E |
|---|---|---|
| +1 | peak, continued, plateau, reacceleration, reacceleration | peak, continued, plateau, reacceleration, reacceleration |
| +2 | peak, continued, plateau, reacceleration, reacceleration | peak, continued, plateau, reacceleration, reacceleration |
| +3 | peak, peak, plateau, continued, reacceleration | peak, peak, plateau, continued, reacceleration |
| +4 | peak, peak, continued, peak, reacceleration | peak, peak, continued, peak, reacceleration |

The two metrics happen to give identical labels after independent baseline checks; no death regime is inferred from case cumulative counts. D is not permanently classified as a rebound because it once rose: by +3 it has modestly eased below current levels, and by +4 it has sustained a substantial decline. Endpoint classes would assign a return to within ±5% of baseline to plateau, whatever earlier maximum occurred.

Sum the original Numbers weights, rather than classifying a median. For both metrics:

| Horizon | continued_trend | plateau | peak_decline | reacceleration | any_substantial_change |
|---|---:|---:|---:|---:|---:|
| +1 | .20 | .18 | .21 | .20+.21=.41 | .18+.21+.41=.80 |
| +2 | .20 | .18 | .21 | .41 | .80 |
| +3 | .20 | .18 | .21+.20=.41 | .21 | .18+.41+.21=.80 |
| +4 | .18 | .00 | .21+.20+.20=.61 | .21 | .00+.61+.21=.82 |

Each row has continued+any=1. These are point-in-time regime probabilities; monotonicity is not imposed.

## Underreporting: one eventual reporting-rate distribution per metric

The estimand is eventual confirmed reporting among true onset cases or true deaths dated through 31 October, including reports that have yet to arrive in the numerator's eventual total. Hence permanent non-reporting excludes delay.

The reported cumulative ratio 5,103/10,467 ≈ **.4875** is not a resolved-cohort CFR. Deaths may still occur/be reported among recent cases, and case/death ascertainment may differ. No independent expected-CFR benchmark, community-death share, DRC contact-follow-up denominator, suspected-never-confirmed cohort, or care-seeking/access-barrier measure is available in the read files. The 980 suspected persons in isolation on 31 October is a stock, not a count of permanently missed cases; historical suspected columns also change and cannot be added to confirmed cumulative totals. Uganda's historic follow-up data cannot identify DRC completeness. Thus a quantitative multi-signal triangulation is not identifiable; I retain a broad prior and state its limitations.

Let a separate reporting-rate state R have the same five symmetric weights .21,.20,.18,.20,.21, independent of trajectory/delay state T. Within R, pair case/death rates as below; the labels do not assert that a growth path causes better ascertainment.

| R state | Case reporting rate | Death reporting rate |
|---|---:|---:|
| A | .300 | .450 |
| B | .460 | .600 |
| C | .580 | .700 |
| D | .690 | .800 |
| E | .840 | .900 |

Higher eventual death reporting is an explicit surveillance judgment, not a measurement. Apply the 4,4,3,4,4 percentile expansion. Transform the same distribution: underreporting_rate=1−r and factor=1/r. Reverse atom order for both decreasing transformations; symmetric weights preserve the same expansion. The following complete atom table generates every transformed cell:

| Metric / ascending transformed quantity | Five ordered values |
|---|---|
| Cases underreporting rate | 1−.840=.160; 1−.690=.310; 1−.580=.420; 1−.460=.540; 1−.300=.700 |
| Cases factor | 1/.840≈1.19; 1/.690≈1.45; 1/.580≈1.72; 1/.460≈2.17; 1/.300≈3.33 |
| Deaths underreporting rate | .100,.200,.300,.400,.550 |
| Deaths factor | 1/.900≈1.11; 1/.800=1.25; 1/.700≈1.43; 1/.600≈1.67; 1/.450≈2.22 |

Bounds swap sides: case lo90 underreporting is 1−reporting hi90=.160, and factor lo90 is 1/.840≈1.19. Medians transform similarly. Factors are coherent before rounding to two decimals. The reported-count forecast is not multiplied by these factors.

As a relationship check only, at central reporting rates a lag-free true death/case ratio corresponding to the observed cumulative ratio would be .4875×.580/.700 ≈ **.404**. The C path's later reported ratios 260/500=.520 and 240/460≈.522 similarly correspond to about .431–.432. Outcome timing and reporting delays prevent treating these as estimated CFRs, but they demonstrate that separate death/case ascertainment does not force an implausible count identity or a death total exceeding cases. Stable r over the short horizon is assumed; improved ascertainment has not been silently used as a true-incidence multiplier.

## Late reporting: complete delay scenarios and quantiles

The cohort is true events dated 26 October–1 November that will eventually be confirmed. U is unreported by the end of 1 November, Lk is the incremental fraction reported in the week ending horizon k, and Sk is the residual after that week. The data stop on 31 October and contain no onset/death-date-by-report-date triangle. A missing final observation day does not itself estimate U. The scenarios therefore span prompt catch-up and a longer backlog; they cannot distinguish the separate administrative or confirmation-delay components.

Use trajectory state T and its Numbers weights. Larger T here couples heavier reporting pressure with slower clearance; this is a conservative judgment, not an estimated relationship. Death delay is usually shorter than case delay in these elicited paths, but substantial late deaths remain possible.

| Path | Cases U; L1,L2,L3,L4; S1,S2,S3,S4 | Deaths U; L1,L2,L3,L4; S1,S2,S3,S4 |
|---|---|---|
| A | .200; .130,.040,.020,.005; .070,.030,.010,.005 | .150; .100,.030,.010,.005; .050,.020,.010,.005 |
| B | .350; .210,.080,.040,.010; .140,.060,.020,.010 | .250; .160,.050,.025,.010; .090,.040,.015,.005 |
| C | .500; .290,.120,.060,.020; .210,.090,.030,.010 | .400; .240,.090,.045,.015; .160,.070,.025,.010 |
| D | .650; .350,.170,.080,.030; .300,.130,.050,.020 | .550; .310,.130,.070,.020; .240,.110,.040,.020 |
| E | .800; .400,.220,.100,.040; .400,.180,.080,.040 | .700; .350,.180,.100,.040; .350,.170,.070,.030 |

For each path, Sk=U−sum(L1…Lk). Full partition sums for cases A–E are .130+.040+.020+.005+.005=.200; .210+.080+.040+.010+.010=.350; .290+.120+.060+.020+.010=.500; .350+.170+.080+.030+.020=.650; .400+.220+.100+.040+.040=.800. Death sums are .100+.030+.010+.005+.005=.150; .160+.050+.025+.010+.005=.250; .240+.090+.045+.015+.010=.400; .310+.130+.070+.020+.020=.550; .350+.180+.100+.040+.030=.700. For example, death D S2=.550−.310−.130=.110 and case E S3=.800−.400−.220−.100=.080.

Every marginal is ordered A–E, with allowed ties; apply 4,4,3,4,4 expansion to obtain all 18 CSV rows. Every residual row declines across horizons at each percentile and is below the corresponding U percentile. Scenario conservation is exact. Medians also conserve here because their common ordering selects path C; this equality is a feature of these scenarios, not a general quantile-addition rule. The +4 residual remains recoverable after four weeks, not permanently missing.

With ascertainment matching the nowcast, the share of true cohort events reported by k is r(1−Sk), permanent missingness is 1−r, and recoverable missingness is rSk. Illustrative central-state products, not independently derived quantiles of the product, are:

| Time | Cases r=.580 | Deaths r=.700 |
|---|---:|---:|
| Cohort week end | .580×.500=.2900 | .700×.600=.4200 |
| +1 | .580×.790=.4582 | .700×.840=.5880 |
| +2 | .580×.910=.5278 | .700×.930=.6510 |
| +3 | .580×.970=.5626 | .700×.975=.6825 |
| +4 | .580×.990=.5742 | .700×.990=.6930 |
| Eventually | .580 | .700 |

For example, case +4 partitions 1 into .5742 reported + .0058 recoverable + .4200 never reported. Death +4 gives .6930+.0070+.3000=1. Across all R,T combinations the products remain in [0,r] and rise monotonically. This prevents counting pending confirmations as permanent underreporting.

To verify compatibility with Numbers construct an illustrative feasible cohort allocation, not a measured cohort size: let 400 case-cohort members and 200 death-cohort members eventually be reported on each T path. Multiplying L by these sizes gives:

| Path | Case arrivals +1,+2,+3,+4; after +4 | Death arrivals +1,+2,+3,+4; after +4 |
|---|---|---|
| A | 52,16,8,2; 2 | 20,6,2,1; 1 |
| B | 84,32,16,4; 4 | 32,10,5,2; 1 |
| C | 116,48,24,8; 4 | 48,18,9,3; 2 |
| D | 140,68,32,12; 8 | 62,26,14,4; 4 |
| E | 160,88,40,16; 16 | 70,36,20,8; 6 |

These are all non-negative integers and each within-horizon arrival is smaller than its corresponding Numbers increment. For central cases the remaining report budget is 560−116=444, 500−48=452, 480−24=456, 460−8=452; central deaths leave 300−48=252, 260−18=242, 250−9=241, 240−3=237. These remainders accommodate other cohorts and, at +1, 1 November reports. Other paths also leave positive remainders. Thus the delay assumptions can coexist with the complete count paths without adding late reports twice. The allocation proves feasibility; actual cohort sizes and contributions of older backlogs cannot be identified from cumulative report dates.

## Spillover: elicited marginal risks and a coherent union

The event named imported_case means at least one new officially confirmed BDBV case of **any origin** reported strictly after the issue time and by the horizon. local_transmission means at least one such confirmation acquired in that neighbour. Historical Uganda confirmations do not satisfy the new window, but establish cross-border and local-transmission precedent: 15 imported+5 local=20 in its latest mounted snapshot. Historical zero active follow-up and many completed follow-ups indicate past containment activity, not verified November readiness.

No current DRC border-resolved incidence, active hotspot map, movement-volume series, or neighbour readiness assessment is available. I therefore cannot assert active transmission next to a particular border. Uganda receives the highest elicited risk from direct precedent; South Sudan and Rwanda next, then Burundi, reflect broad eastern/northeastern connectivity judgments. CAR, Republic of the Congo, and Tanzania retain lower nonzero risks for potential overland/river/lake connections; Angola and Zambia are low but nonzero in the absence of a documented southern focus. These are geographic judgments, not observed movement flows or measured control effectiveness. No preparedness ranking is invented. National source-pressure uncertainty is projected to every border with fixed relative weights, a major limitation.

The following base marginal probabilities are the complete judgment inputs. They include the issue-time-to-horizon exposure, uncertain detection, and current source pressure. Increasing local/imported ratios allow time for a local confirmation. Risk is cumulative within this new window, including in Uganda despite its earlier outbreak.

| Neighbour | imported +1,+2,+3,+4 | local +1,+2,+3,+4 |
|---|---|---|
| Angola | .006,.012,.018,.024 | .001,.003,.005,.008 |
| Burundi | .016,.032,.048,.064 | .003,.008,.014,.022 |
| Central African Republic | .013,.026,.039,.052 | .003,.006,.011,.017 |
| Republic of the Congo | .011,.022,.033,.044 | .002,.005,.009,.014 |
| Rwanda | .023,.046,.069,.092 | .005,.011,.020,.031 |
| South Sudan | .029,.058,.087,.116 | .007,.016,.027,.040 |
| Tanzania | .012,.024,.036,.048 | .003,.006,.010,.015 |
| Uganda | .090,.180,.255,.320 | .024,.056,.088,.120 |
| Zambia | .008,.016,.024,.032 | .002,.004,.007,.011 |

Conditional on Numbers path A–E multiply every marginal by **.80,.90,1.00,1.10,1.20** respectively. Cumulative source pressure remains ordered A–E even when D's late weekly rate falls below C's. The weighted multiplier is .21×.80+.20×.90+.18×1.00+.20×1.10+.21×1.20 = .168+.180+.180+.220+.252 = **1.000**, so marginalizing gives exactly the displayed table. This ties spillover uncertainty to the same easing/catch-up/growth paths. It does not pretend the national trajectory identifies border-specific hazard coefficients.

For the union, use an equal mixture of two explicit dependence structures conditional on the source path: common uniform thresholds (events nested across neighbours, union=max), and disjoint destination blocks (union=sum). Fixed blocks sized to each country's +4 imported probability permit monotone prefixes across earlier horizons; local prefixes fit inside imported prefixes because local≤imported everywhere. Shared uniform thresholds likewise preserve local-event containment. The greatest conditional imported sum is 1.20×.792=.9504<1, so the disjoint construction is valid on every path. This explicit construction makes the time sequence and the local/imported subset relation coherent jointly, not merely at separate horizons. The 50:50 dependence mixture is a judgment about shared regional shocks versus destination-specific events, not an inferred correlation.

Manual marginal sums/maxima and union calculations:

| Horizon | Imported sum / maximum | ANY imported=(sum+max)/2 | Local sum / maximum | ANY local=(sum+max)/2 |
|---|---|---:|---|---:|
| +1 | .208 / .090 | .298/2=.149 | .050 / .024 | .074/2=.037 |
| +2 | .416 / .180 | .596/2=.298 | .115 / .056 | .171/2=.0855 → .086 |
| +3 | .609 / .255 | .864/2=.432 | .191 / .088 | .279/2=.1395 → .140 |
| +4 | .792 / .320 | 1.112/2=.556 | .278 / .120 | .398/2=.199 |

For example imported +1 sum=.006+.016+.013+.011+.023+.029+.012+.090+.008=.208. Imported non-Uganda +4 sum=.024+.064+.052+.044+.092+.116+.048+.032=.472; adding .320 gives .792. Local +4 sum=.008+.022+.017+.014+.031+.040+.015+.120+.011=.278. Linear scaling and the mean-one source multiplier preserve these mixture unions after marginalizing over Numbers. Round half upward to three decimals. Every union lies between the largest marginal and the smaller of 1 or the sum, every local probability is below its imported counterpart, and all cumulative probabilities increase with horizon.

## Cross-deliverable reconciliation and manual self-check

1. **Numbers ↔ turning points:** use exactly the same five weighted joint paths. Classification uses each metric's new reports, with first-bridge duration normalization, explicit endpoint thresholds, and path-weight sums. Crossings are retained in quantile extraction.
2. **Numbers ↔ underreporting:** Numbers remain reported confirmed counts. Eventual reporting rates are held stable, not used as count multipliers. Separate case/death rates and outcome/reporting lags explain why the two reported series need not share a fatality fraction.
3. **Late reporting ↔ underreporting:** missing true events partition into permanent 1−r and pending rS. Central products and all-scenario bounds are given above. No pending report is classified as permanently unreported.
4. **Late reporting ↔ numbers:** the explicit integer cohort allocation fits within every Numbers path. First-bridge and first-delay-week boundaries differ by one day and are reconciled in the remaining report budget. The latest incomplete-week dip is not interpreted directly as onset incidence.
5. **Spillover ↔ rest:** same national anchor and case-pressure paths, conditional mean-one source multiplier, and explicit absence of a border hotspot claim. Mildly lower risks reflect the latest weak easing and uncertainty; historical Uganda evidence informs relative ranking, not a new observed event.

Manual schema/row audit: Numbers has 4 case-new + 4 case-cumulative + 4 death-new + 4 death-cumulative = **16** rows. Turning points has 2 metrics×4 horizons×5 events = **40**. Spread has 9 named neighbours plus ANY, each 2 events×4 horizons = **80**. Underreporting has 2×3 = **6**. Late reporting has 2×(1+4+4) = **18**. Headers match the requested schemas; no extra index columns are present. Each row has the stated identifiers followed by 19 quantile fields or its single probability. Forecast/anchor dates and 8,15,22,29 day offsets are shared everywhere they occur, and late-report horizon dates match the other deliverables.

Interval ordering follows the explicit sorted weighted distributions, including the D/C crossing for Numbers new +3/+4. All cumulative quantiles are above their metric anchors and non-decreasing. +1 anchor-addition was checked for all five atoms, which covers all 19 percentile columns. Turning sums are .20+.80=1 or .18+.82=1 with event decompositions above. Spread bounds, monotonicity, and local containment hold before and after rounding. Underreporting transforms reverse endpoints correctly. Late-report scenario partitions, [0,1] bounds, and quantilewise decreasing residuals hold. These are manual checks, not automated tests.

The five artifacts are mutually coherent under the stated assumptions. Numerical precision is for machine-readable consistency; the repository does not establish empirical calibration, current border-specific risks, or identified completeness/delay distributions.

## Output paths

- `forecasts/all/numbers/2026-11-03.csv`
- `forecasts/all/turning_points/2026-11-03.csv`
- `forecasts/all/spread/2026-11-03.csv`
- `forecasts/all/underreporting/2026-11-03.csv`
- `forecasts/all/future_underreporting/2026-11-03.csv`
- `reasoning/2026-11-03_all-forecast.md`

No existing 3 November output was present, so no rerun suffix was needed.
