# DRC combined forecast, 10 November 2026

## Scope, evidence, and cutoff

This is a population-level forecast of reported confirmed counts, changes in reported incidence, neighbour confirmation events, permanent non-reporting, and recoverable delay. All numerical derivation, arithmetic, quantile selection, and checks were performed by hand. Tools only discovered/read repository files and wrote literal text; no scripts or numerical calculations were run. No internet or operational biological or clinical material was used.

The pipeline contract fixes forecast_date **2026-11-10** and the shared information cutoff **2026-11-10T06:09:12Z**. The wall clock at writing does not replace either. The same evidence set was reused for all five outputs. Some source text had to be retrieved in smaller sections after a combined display was truncated; this did not introduce another information snapshot.

| File actually read | Evidence used and limits |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` | National reference series through 7 November. All observed DRC counts and differences in this document come from its confirmed cases and confirmed deaths columns unless a different surveillance column is expressly identified. |
| `data/processed/DRC_numerical_data_daily_metadata.json` | The displayed upstream and combined/fallback sections identify upstream data through 6 November (10,878 cases, 5,302 deaths) and a 7 November INSP fallback (10,920, 5,323). The fallback agrees with the reference series. Its checked_at timestamp is stale relative to these contents; it cannot establish publication timing. |
| `data/processed/uganda/numerical_data_uganda_cases.csv` | May–July history: cumulative 1 on 15 May, 19 by 5 June, 20 by 21 June, and 20 in available rows through 28 July. |
| `data/processed/uganda/numerical_data_uganda_numerical_values.csv` | Latest row, 28 July: 20 confirmed cases, 2 deaths, 15 imported cases, 5 local cases, zero active contacts under follow-up, 821 completed follow-ups and 831 contacts listed. Only these aggregate surveillance findings are used. |
| `data/processed/uganda/numerical_data_uganda_metadata.json` | Confirms that both Uganda files end on 28 July. No November zero-case inference is warranted. |
| `reasoning/2026-11-03_all-forecast.md` | Latest mounted prior reasoning; read as an earlier model, not as independent outbreak evidence. Its references to earlier, unmounted forecasts are not treated as sources for this run. |
| `prior_forecasts/all/numbers/2026-11-03.csv` | Prior count quantiles and anchor. |
| `prior_forecasts/all/turning_points/2026-11-03.csv` | Prior regime probabilities. |
| `prior_forecasts/all/spread/2026-11-03.csv` | Prior neighbour risks and union probabilities. |
| `prior_forecasts/all/underreporting/2026-11-03.csv` | Prior eventual reporting-rate distribution and transforms. |
| `prior_forecasts/all/future_underreporting/2026-11-03.csv` | Prior recent-cohort delay distribution. |

Directory discovery found only processed surveillance inputs; no current hotspot map, border incidence, intervention-effect summary, or reporting triangle was mounted. `data/processed/outdated_INSP_reports.csv` was listed but not used. Per-observation publication timestamps are absent, so eligibility rests on the pipeline's frozen-data contract and the fact that all used observation dates precede the cutoff. No later information was sought. The upstream/combined difference is a freshness difference, and the combined national CSV governs counts. The prior reasoning called 30 October deaths missing; the current reference supplies 5,058 for that date. This newly available intermediate value does not change the prior 31 October anchor, and it is not treated as evidence of new deaths on the date the value was filled.

## Shared frame

The latest row containing either target cumulative metric is **7 November 2026**, with both present: **10,920 confirmed cases and 5,323 confirmed deaths**. Missing calendar dates are unobserved, not zero-incidence days.

| Field | Value |
|---|---|
| forecast_date | 2026-11-10 |
| anchor_date | 2026-11-07 |
| country / source_countries | DRC |
| current_week_ending | 2026-11-08 |
| Recent onset/date-of-death cohort | 2026-11-02 through 2026-11-08 inclusive |
| +1 horizon_date and days_from_anchor | 2026-11-15, 8 |
| +2 horizon_date and days_from_anchor | 2026-11-22, 15 |
| +3 horizon_date and days_from_anchor | 2026-11-29, 22 |
| +4 horizon_date and days_from_anchor | 2026-12-06, 29 |

The four horizons are the first four Sundays strictly after the forecast date: 7 November to 15 November is 8 days, then add 7 successively to obtain 15, 22, and 29. Numbers +1 includes reports on 8–15 November; later new counts cover seven days. Late-report +1 covers 9–15 November, after its cohort week ends on 8 November; the one-day difference is intentional. Spillover events occur strictly after the issue timestamp through each horizon, a shorter first exposure window than the Numbers bridge. Its days_from_anchor is a common schema descriptor, not the spillover exposure duration. Underreporting has no horizon fields.

The complete land-border neighbour set is **Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, Zambia**. ANY_NEIGHBOUR represents their union only.

## Current dynamics, prior comparison, and interventions

Sunday differences provide context:

| Week ending | Cases | Deaths |
|---|---:|---:|
| 11 October | 9,066−8,603=463 | 4,381−4,148=233 |
| 18 October | 9,552−9,066=486 | 4,602−4,381=221 |
| 25 October | 10,060−9,552=508 | 4,887−4,602=285 |
| 1 November | 10,532−10,060=472 | 5,126−4,887=239 |

The most recent comparable complete seven-day windows end on Saturdays. Cases are 9,964−9,455=509 through 24 October, 10,467−9,964=503 through 31 October, and **10,920−10,467=453** through 7 November. Deaths are 4,841−4,561=280, 5,103−4,841=262, and **5,323−5,103=220**, respectively. Thus latest weekly growth is (453−503)/503=−50/503≈**−9.94%** for cases and (220−262)/262=−42/262≈**−16.03%** for deaths. Report-count ratios are **453/503≈.901** and **220/262≈.840**. They are direction-of-growth proxies, not identified biological Rt estimates: onset incidence, a generation-interval distribution, and reporting delays are unavailable. Neither series has a positive current doubling time. A precise halving-time extrapolation would overinterpret these short noisy sequences.

The six observed days after 1 November contribute 10,920−10,532=388 cases and 5,323−5,126=197 deaths. Comparing these directly with a seven-day week would exaggerate the dip. The final daily increases are 10,920−10,878=42 and 5,323−5,302=21; a low final day may reflect report timing. The 1 November–3 November increase, 136 cases and 72 deaths, spans two days because 2 November is absent. These checks support easing in the reported series without proving a similarly sized decline in onset incidence.

| Deliverable | New evidence against the mounted prior; decision |
|---|---|
| Numbers | Prior +1 ended 8 November, whose totals are still absent. Seven of its eight bridge days now contain 453 cases and 220 deaths. Uniformly pacing prior medians gives 560×7/8=490 and 300×7/8=262.5: observed partial totals are 37 and 42.5 lower. This is a pace comparison, not a completed forecast score. The observed anchor is 11,027−10,920=107 cases and 5,403−5,323=80 deaths below the prior full-horizon medians. Reduce the new eight-day medians to 512 and 256, retaining broad catch-up/growth tails. At the shared calendar date 15 November, new cumulative medians 11,432/5,579 are 95/84 below the prior +2 medians 11,527/5,663. |
| Turning points | The prior 8 November endpoint cannot yet be scored. Relative to its baselines 503/262, the latest Saturday totals 453/220 fall in its modest-easing band; this is partial supporting evidence, not the realised Sunday regime. Rebase separately to 453 and 220 and classify every new scenario. The case/death classifications now differ at +3. |
| Spillover | No new neighbour outcome observations are mounted, so none of the prior event probabilities can be scored. Lower equal-lead risks with the reduced national report-pressure trajectories, retaining Uganda as highest risk. ANY imported +4 changes .556→.492 and local .199→.174; the windows themselves also move forward a week. |
| Underreporting | The cumulative death/case ratio is essentially unchanged: 5,103/10,467≈.4875 previously and 5,323/10,920≈.4875 now. Added report totals do not identify never-reported events. Retain the broad rate distribution after reassessment. |
| Late reporting | There is no event-date/report-date triangle to evaluate the prior cohort ending 1 November. The new cohort again ends one day after the latest count observation. Retain the broad delay distribution; do not infer faster clearance from falling reported counts or equate a missing observation day with missing event reports. |

The source set does not identify current pharmaceutical coverage/effectiveness or a dated change in non-pharmaceutical measures. No separate intervention effect is imposed within 15 November–6 December. Existing effects of control, access, and reporting are already reflected in the observed pace. Declining paths allow improving control and upper paths allow weaker control or catch-up; these are alternative population-level outcomes, not assumptions that interventions are either absent or certain to work. No protocol or treatment advice is used.

## Numbers: joint scenarios and exact percentile extraction

Use paired case/death paths T=A,B,C,D,E with weights **.21,.20,.18,.20,.21**; .21+.20+.18+.20+.21=1. These are judgmental scenario weights, retained to avoid spurious precision from one new week. A is rapid easing, B gradual easing, C near-stability with later modest easing, D an early reporting/transmission rebound followed by decline, and E sustained growth. Lower path levels reflect the newly observed decline; substantial upper mass reflects unmeasured delay and the possibility that a report dip reverses. Eventual ascertainment is stable over this short window; report timing can change.

| Path | Cases new +1,+2,+3,+4 | Deaths new +1,+2,+3,+4 |
|---|---|---|
| A | 320,240,170,120 | 144,110,75,50 |
| B | 416,350,290,240 | 208,170,140,110 |
| C | 512,440,420,400 | 256,220,210,200 |
| D | 640,560,400,320 | 320,280,190,150 |
| E | 840,840,940,1060 | 416,440,500,570 |

The central eight-day levels are 512/8=64 cases/day and 256/8=32 deaths/day, equivalent to 448 and 224 per seven days. Current observed averages are 453/7≈64.71 and 220/7≈31.43; the central path therefore does not assume a sharp rebound. Its death pace allows modest catch-up. Subsequent weekly central-path rates ease, but marginal medians differ when paths cross.

For every path, add the anchor and successive increments. The complete hand-calculated cumulative table is:

| Path | Cases cumulative +1,+2,+3,+4 | Deaths cumulative +1,+2,+3,+4 |
|---|---|---|
| A | 11240,11480,11650,11770 | 5467,5577,5652,5702 |
| B | 11336,11686,11976,12216 | 5531,5701,5841,5951 |
| C | 11432,11872,12292,12692 | 5579,5799,6009,6209 |
| D | 11560,12120,12520,12840 | 5643,5923,6113,6263 |
| E | 11760,12600,13540,14600 | 5739,6179,6679,7249 |

Examples: case C is 10,920+512=11,432; +440=11,872; +420=12,292; +400=12,692. Death D is 5,323+320=5,643; +280=5,923; +190=6,113; +150=6,263. Every cumulative path increases and stays above its anchor. Death counts stay below case counts on every paired path, without forcing simultaneous deaths to be a fixed fraction of same-week cases.

All quantile columns are percentiles **5,10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,85,90,95**, corresponding exactly to lo90 through hi90 in the requested order. Use the inverse discrete CDF: select the first sorted value with cumulative weight at least the requested percentile. For sorted A,B,C,D,E the cumulative weights are .21,.41,.59,.79,1, so write each successive value **4,4,3,4,4 times**. This expands every cumulative row and new +1/+2 row into all 19 CSV cells. For new +3/+4 in both metrics, the sorted order is A,B,D,C,E; cumulative weights .21,.41,.61,.79,1 give multiplicities **4,4,4,3,4**. This rule plus the two tables specifies every Numbers value, including all tied interval bounds.

For example case new +3 is 170 four times, 290 four times, 400 four times, 420 three times, and 940 four times. The marginal medians of new cases are 512,440,400,320; 10,920+512+440+400+320=12,592, which is NOT the correct cumulative median 12,692. For deaths, 5,323+256+220+190+150=6,139 versus the correct 6,209. Quantiles need not add because paths cross; at +1 only, each cumulative quantile is exactly its new quantile plus the anchor.

Central 90% new-count widths are cases 840−320=520, 840−240=600, 940−170=770, 1060−120=940; deaths 416−144=272, 440−110=330, 500−75=425, 570−50=520. Cumulative widths are cases 520,1120,1890,2830 and deaths 272,602,1027,1547, obtained by subtracting cumulative A from E. Divergent paths widen uncertainty with horizon; first-bridge duration is already included. All counts are non-negative integers.

Calibration limitation: these are exact quantiles of a coarse elicited distribution, with conservative discrete coverage and repeated bounds. In particular the nominal 90% interval covers the five-path support, so its internal probability is 100%, not exactly 90%. The repository has neither a completed latest prior horizon nor a backtest archive sufficient to establish empirical calibration. Pace-based location adjustment, broad tails, and explicit model uncertainty are calibration judgments, not demonstrated coverage. This limitation also applies to the completeness and delay intervals and event probabilities. The outputs must not be represented as empirically calibrated estimates.

## Turning points: endpoint classes on the same paths

Each metric uses its own current weekly baseline b: **453 cases** and **220 deaths**. Both currently ease. Retain the prior's explicit exclusive definitions to make regime probabilities comparable in meaning:

- peak_decline: endpoint weekly new reports x < .80b, with a declining segment leading to that endpoint;
- continued_trend: .80b ≤ x < .95b, modest net easing in the current direction;
- plateau: .95b ≤ x ≤ 1.05b, net near-zero change;
- reacceleration: x > 1.05b, net upward change/rebound.

These are judgmental reporting-series thresholds. A decline exceeding 20% is labelled a substantial strengthening of decline even though its sign agrees with the current trend. Plateau has priority within ±5%. Endpoint change is measured against now, not against the highest point touched; an up-then-down path ending near b would be plateau. The current peak can precede forecast issue. These choices resolve overlap in the requested labels, rather than claim a biological discontinuity at a threshold.

Case boundaries: .80×453=362.4; .95×453=430.35; 1.05×453=475.65. Death boundaries: .80×220=176; .95×220=209; 1.05×220=231. For the first bridge assign its first day 1/8 of the total and the final seven days 7/8, giving endpoint weekly case levels **280,364,448,560,735** and death levels **126,182,224,280,364**. This is an explicit within-bridge reporting assumption; all first-day counts (40,52,64,80,105 cases and 18,26,32,40,52 deaths) are integers. Declining segments within the bridge can have these seven-day totals; the allocation does not require every day to be equal. Later endpoint values are the seven-day increments in the Numbers table. All peak-decline paths have a sustained falling segment, including D after its +2 high.

| Horizon | Case classes A,B,C,D,E | Death classes A,B,C,D,E |
|---|---|---|
| +1 | peak,continued,plateau,reacceleration,reacceleration | peak,continued,plateau,reacceleration,reacceleration |
| +2 | peak,peak,plateau,reacceleration,reacceleration | peak,peak,plateau,reacceleration,reacceleration |
| +3 | peak,peak,continued,continued,reacceleration | peak,peak,plateau,continued,reacceleration |
| +4 | peak,peak,continued,peak,reacceleration | peak,peak,continued,peak,reacceleration |

Sum the Numbers weights, not median classes:

| Metric/horizon | continued | plateau | peak_decline | reacceleration | any_substantial_change |
|---|---:|---:|---:|---:|---:|
| Both +1 | .20 | .18 | .21 | .20+.21=.41 | .18+.21+.41=.80 |
| Both +2 | .00 | .18 | .21+.20=.41 | .41 | .18+.41+.41=1.00 |
| Cases +3 | .18+.20=.38 | .00 | .41 | .21 | .00+.41+.21=.62 |
| Deaths +3 | .20 | .18 | .41 | .21 | .18+.41+.21=.80 |
| Both +4 | .18 | .00 | .21+.20+.20=.61 | .21 | .00+.61+.21=.82 |

These table entries generate the 40 probability rows. Continued plus any equals 1 in every row group. Point-in-time probabilities need not increase. The exact zero continued probability at +2 is a limitation of the five-path discretization, not proof that real-world modest easing is impossible. Death labels are never inferred from cumulative cases.

## Underreporting: one eventual reporting-rate distribution per metric

The estimand is the eventual share confirmed among true cases with onset, or true deaths with date of death, through 7 November. Still-pending reports count in the eventual numerator and are not permanently unreported. Recent unresolved case outcomes also prevent reading the cumulative death/case ratio as a resolved-cohort CFR.

The observed ratio is 5,323/10,920≈.4875. An independently measured expected CFR, adjustment for pending deaths among recent cases, community-death share, DRC contact-follow-up denominator, suspected-never-confirmed cohort, and current access/care-seeking measures are unavailable. Thus numerical triangulation cannot identify reporting rates. A high death/case ratio is consistent with differential ascertainment but also with outcome timing and severity; it is not proof of missed cases. The reference's 1,010 suspected persons in isolation on 7 November is a stock, not a permanently unreported cohort. Historical suspected columns change definitions/levels and are not added to confirmed cumulative totals. Uganda's historical follow-up aggregates cannot measure present DRC reporting completeness.

Retain an explicitly prior-dominated, broad rate distribution after this evidence check. Let R be independent of trajectory/delay state T, with the same symmetric weights .21,.20,.18,.20,.21. Pair case/death rates within R as follows; better death ascertainment is an elicited surveillance judgment, not an observed fact.

| R | Case eventual rate | Death eventual rate |
|---|---:|---:|
| A | .300 | .450 |
| B | .460 | .600 |
| C | .580 | .700 |
| D | .690 | .800 |
| E | .840 | .900 |

For each atom use underreporting_rate=1−r and underreporting_factor=1/r. The full ascending transformed-atom table is:

| Quantity | Cases: five ascending atoms | Deaths: five ascending atoms |
|---|---|---|
| reporting_rate | .300,.460,.580,.690,.840 | .450,.600,.700,.800,.900 |
| underreporting_rate | 1−.840=.160; 1−.690=.310; 1−.580=.420; 1−.460=.540; 1−.300=.700 | 1−.900=.100; 1−.800=.200; 1−.700=.300; 1−.600=.400; 1−.450=.550 |
| underreporting_factor | 1/.840≈1.19; 1/.690≈1.45; 1/.580≈1.72; 1/.460≈2.17; 1/.300≈3.33 | 1/.900≈1.11; 1/.800=1.25; 1/.700≈1.43; 1/.600≈1.67; 1/.450≈2.22 |

Both transforms decrease with r, so they reverse state order. Symmetric weights preserve the 4,4,3,4,4 percentile multiplicities; expand each row accordingly to obtain every CSV cell. Rates use three decimals and factors two, with ordinary rounding. For example case underreporting lo90=.160=1−reporting hi90, and factor hi90=1/reporting lo90≈3.33. The central case missing share is .420 and central death share .300. These are distributions of never-reported events, not fractions currently missing because of delay.

Numbers forecasts observed reports and is never multiplied by a factor. Stable eventual ascertainment is assumed over the forecast window; only timing varies. At central rates, a lag-free true death/case ratio corresponding to the cumulative reported ratio would be .4875×.580/.700≈.404. Central path later report ratios are 220/440=210/420=200/400=.500, corresponding to .500×.580/.700≈.414. These checks are plausible ratios below one, not estimated biological CFRs. Pending outcomes, different cohort dates, and reporting delay remain important. They demonstrate that the reported death-to-case relationship is consistent with the assumed differential ascertainment.

## Late reporting: recoverable delay and conservation

The target cohort has onset/death dates 2–8 November and will eventually be confirmed. U is its fraction not reported by the end of 8 November, Lk the fraction reported during the week ending horizon k, and Sk the fraction still pending then. A report arriving after +4 remains recoverable. No event-date/report-date triangle, delay-shape measurement, or recent backlog-clearance series is available. The missing final observation day does not identify U. The model therefore spans prompt catch-up and a longer administrative/confirmation backlog without assigning an observed cause to either. Death delays are elicited as generally shorter than case delays, with substantial overlap.

Use the Numbers state T and weights for the following complete delay scenarios. Greater reporting pressure is coupled to slower clearance as an uncertainty judgment; eventual reporting rates R remain independent.

| T | Cases U; L1,L2,L3,L4; S1,S2,S3,S4 | Deaths U; L1,L2,L3,L4; S1,S2,S3,S4 |
|---|---|---|
| A | .200; .130,.040,.020,.005; .070,.030,.010,.005 | .150; .100,.030,.010,.005; .050,.020,.010,.005 |
| B | .350; .210,.080,.040,.010; .140,.060,.020,.010 | .250; .160,.050,.025,.010; .090,.040,.015,.005 |
| C | .500; .290,.120,.060,.020; .210,.090,.030,.010 | .400; .240,.090,.045,.015; .160,.070,.025,.010 |
| D | .650; .350,.170,.080,.030; .300,.130,.050,.020 | .550; .310,.130,.070,.020; .240,.110,.040,.020 |
| E | .800; .400,.220,.100,.040; .400,.180,.080,.040 | .700; .350,.180,.100,.040; .350,.170,.070,.030 |

All residuals use Sk=U−sum(L1…Lk). The complete conservation sums, including the remaining after-four-week fraction, are:

| T | Cases sum L1+L2+L3+L4+S4 | Deaths sum L1+L2+L3+L4+S4 |
|---|---|---|
| A | .130+.040+.020+.005+.005=.200 | .100+.030+.010+.005+.005=.150 |
| B | .210+.080+.040+.010+.010=.350 | .160+.050+.025+.010+.005=.250 |
| C | .290+.120+.060+.020+.010=.500 | .240+.090+.045+.015+.010=.400 |
| D | .350+.170+.080+.030+.020=.650 | .310+.130+.070+.020+.020=.550 |
| E | .400+.220+.100+.040+.040=.800 | .350+.180+.100+.040+.030=.700 |

For example case D S2=.650−.350−.170=.130 and death E S3=.700−.350−.180−.100=.070. Every marginal is ordered A through E, with allowed ties. The 4,4,3,4,4 expansion gives all 18 CSV rows. Residuals are non-increasing in horizon and no larger than U at every percentile. Conservation is exact on each scenario. It also happens to hold for the medians here because all marginal medians select C; this is not a general rule for adding quantiles.

Assuming the cohort's ascertainment matches the nowcast, the share of true cohort events reported by k is r(1−Sk); permanent missingness is 1−r and recoverable missingness rSk. Central-state examples, not claims about quantiles of these products, are:

| Time | Cases, r=.580 | Deaths, r=.700 |
|---|---:|---:|
| Cohort week end | .580×(1−.500)=.2900 | .700×(1−.400)=.4200 |
| +1 | .580×.790=.4582 | .700×.840=.5880 |
| +2 | .580×.910=.5278 | .700×.930=.6510 |
| +3 | .580×.970=.5626 | .700×.975=.6825 |
| +4 | .580×.990=.5742 | .700×.990=.6930 |
| Eventually | .580 | .700 |

At +4, true cases partition as .5742 reported+.0058 recoverable+.4200 never reported=1; deaths as .6930+.0070+.3000=1. For every R,T combination, reported shares increase and never exceed eventual r. These modest early shares and near-eventual four-week shares are plausible under the stated delay/completeness priors but not directly measured.

To demonstrate compatibility with Numbers, assign an illustrative cohort size of 400 eventually confirmed cases and 200 eventually confirmed deaths on every T path. These sizes are feasibility assumptions, not observed onset/death totals. Multiply the delay fractions by the cohort size:

| T | Case arrivals +1,+2,+3,+4; after +4 | Death arrivals +1,+2,+3,+4; after +4 |
|---|---|---|
| A | 52,16,8,2; 2 | 20,6,2,1; 1 |
| B | 84,32,16,4; 4 | 32,10,5,2; 1 |
| C | 116,48,24,8; 4 | 48,18,9,3; 2 |
| D | 140,68,32,12; 8 | 62,26,14,4; 4 |
| E | 160,88,40,16; 16 | 70,36,20,8; 6 |

For example .290×400=116 and .045×200=9. All arrivals fit inside their corresponding Numbers increments. Central remaining count budgets are cases 512−116=396, 440−48=392, 420−24=396, 400−8=392; deaths 256−48=208, 220−18=202, 210−9=201, 200−3=197. All other paths also leave positive remainders. These remainders accommodate other cohorts and, at +1, the additional 8 November report day. Late reports are included in the Numbers totals, never added to them a second time. Actual backlog sizes cannot be identified from cumulative report dates; the allocation proves consistency, not historical attribution. The latest dip therefore supports lower reported-count forecasts with a catch-up tail, rather than a claim that all missing recent events have disappeared.

## Spillover: neighbour risks and dependence

The event `imported_case` means at least one new officially confirmed BDBV case of any origin in that neighbour, reported strictly after the issue time and by the horizon. It includes new cases in Uganda despite earlier cases there. `local_transmission` requires a new confirmation acquired within the neighbour in the same window and is a subset of the first event. Historical Uganda's 15 imported+5 local=20 confirms precedent but does not satisfy the new event window.

Active DRC incidence near each border, current mobility volumes, and current neighbour preparedness cannot be assessed from the mounted sources. No active hotspot is invented. Uganda receives the highest risk because the repository documents importation and local transmission. South Sudan and Rwanda follow on broad eastern/northeastern connectivity judgments, then Burundi. CAR and Republic of the Congo retain lower risks for potential land/river movement; Tanzania retains a lower nonzero risk for eastern movement; Angola and Zambia are low without evidence of an active southern focus. These are coarse geographic priors, not measured corridors or claims of current border exposure. Historical Uganda follow-up completion supports past containment capacity, not verified November readiness. Relative control effectiveness among the other neighbours is unknown.

Lower national count trajectories reduce elicited equal-lead risks from the prior. The following table is the complete set of marginal judgment inputs; each number is a probability, not an observed rate. It incorporates issue-to-horizon time, uncertain reporting, and the same easing/catch-up/growth uncertainty as Numbers. Longer horizons permit additional confirmations and local acquisition. Other-country ongoing activity cannot be quantified, so the any-origin interpretation adds uncertainty that is included qualitatively rather than being assumed impossible.

| Neighbour | imported +1,+2,+3,+4 | local +1,+2,+3,+4 |
|---|---|---|
| Angola | .005,.010,.015,.020 | .001,.002,.004,.006 |
| Burundi | .014,.028,.042,.056 | .003,.007,.012,.019 |
| Central African Republic | .011,.022,.033,.044 | .002,.005,.009,.014 |
| Republic of the Congo | .009,.018,.027,.036 | .002,.004,.007,.012 |
| Rwanda | .020,.040,.060,.080 | .004,.010,.017,.027 |
| South Sudan | .025,.050,.075,.100 | .006,.014,.023,.035 |
| Tanzania | .010,.020,.030,.040 | .002,.005,.008,.013 |
| Uganda | .080,.160,.230,.290 | .021,.049,.078,.106 |
| Zambia | .007,.014,.021,.028 | .001,.003,.006,.009 |

Tie these risks to Numbers by multiplying every conditional neighbour probability on T=A…E by **.80,.90,1.00,1.10,1.20**. Cumulative case pressure is ordered A…E even after D's weekly increments cross C's. The weighted multiplier is .21×.80+.20×.90+.18×1+.20×1.10+.21×1.20=.168+.180+.180+.220+.252=**1.000**. Consequently the table is exactly the marginal distribution after integrating over the Numbers paths. Border-specific multipliers cannot be estimated, so all borders share this national-pressure adjustment; that is a material limitation.

For ANY_NEIGHBOUR, conditional on T use a 50:50 mixture of (a) a common uniform variable with country-specific thresholds, giving union=max, and (b) disjoint destination blocks, giving union=sum. This represents uncertainty between strongly shared regional shocks and separate destination-specific events. It is not an estimated correlation or independence claim. Fixed blocks sized to each country's +4 imported probability admit growing prefixes for earlier horizons; local prefixes are contained in their country's imported prefixes. Common-threshold events also preserve both temporal nesting and the local subset. The largest conditional imported sum is 1.20×.694=.8328<1, so the disjoint-block construction exists on every T. Linear scaling and mean multiplier one give marginal ANY=(sum+max)/2.

Hand sums and unions are:

| Horizon | imported sum / maximum | ANY imported | local sum / maximum | ANY local |
|---|---|---|---|---|
| +1 | .181 / .080 | (.181+.080)/2=.1305→.131 | .042 / .021 | (.042+.021)/2=.0315→.032 |
| +2 | .362 / .160 | .522/2=.261 | .099 / .049 | .148/2=.074 |
| +3 | .533 / .230 | .763/2=.3815→.382 | .164 / .078 | .242/2=.121 |
| +4 | .694 / .290 | .984/2=.492 | .241 / .106 | .347/2=.1735→.174 |

Imported non-Uganda +1 sums .005+.014+.011+.009+.020+.025+.010+.007=.101; doubling/tripling/quadrupling gives .202,.303,.404. Adding Uganda .080,.160,.230,.290 gives .181,.362,.533,.694. Local sums in thousandths are 1+3+2+2+4+6+2+21+1=42; 2+7+5+4+10+14+5+49+3=99; 4+12+9+7+17+23+8+78+6=164; 6+19+14+12+27+35+13+106+9=241. Round half upward to three decimals. The nine-country input table and four union calculations specify every one of the 80 CSV probabilities. All sequences increase, local≤imported holds country by country and for ANY, and every union lies between max and min(1,sum).

## Cross-deliverable reconciliation and manual audit

1. **Numbers and turning points:** both use the identical five joint case/death paths and weights. Separate reported-new baselines and duration-adjusted first endpoints determine every class. The +3 case/death difference and crossing quantiles are retained.
2. **Numbers and underreporting:** counts remain reported confirmed counts. Stable eventual ascertainment is assumed, without multiplying counts by inverse reporting rates. Differential ascertainment is compatible with the reported death/case relationship; timing prevents interpreting that relationship as a cohort CFR.
3. **Late reporting and underreporting:** permanent missingness 1−r and recoverable delay rS are disjoint. The central products above and the all-state inequality 0≤r(1−S)≤r establish plausible increasing completeness. The new cohort extends one day beyond anchor; applying anchor ascertainment to it is explicit.
4. **Late reporting and Numbers:** the integer cohort-arrival construction fits every report path, including the different first-interval boundaries. Recent low report counts are interpreted with both incomplete calendar coverage and recoverable delays in mind. No backlog is added twice.
5. **Spillover and the rest:** one national anchor and the same count scenarios determine conditional pressure. Geography determines only the elicited relative country risks; no unobserved hotspot or current preparedness effect is asserted. Historical Uganda events inform precedent, not current event outcomes.

Manual row audit: Numbers has 4 new cases+4 cumulative cases+4 new deaths+4 cumulative deaths=**16** rows. Turning points has 2 metrics×4 horizons×5 events=**40**. Spread has (9 neighbours+ANY)×2 events×4 horizons=**80**. Underreporting has 2 metrics×3 quantities=**6**. Late reporting has 2×(1 U+4 L+4 S)=**18**. Each header follows the requested spelling and order; no index or extra columns were added. Quantile schemas contain the same 19 percentile columns. Probability rows use two decimals for turning points and three for spillover; rate/delay rows use three and factors two.

All shared date fields use forecast 10 November and anchor 7 November, with horizon dates 15/22/29 November and 6 December and offsets 8/15/22/29 wherever present. Late-report +k dates match those horizons, with current_week_ending and horizon zero both 8 November. Every cumulative quantile is at least the anchor and non-decreasing in horizon; +1 anchor addition holds for all five atoms and thus all 19 quantiles. Sorted atom expansions ensure interval ordering, including the crossed new-count paths. The turning probability sums are .20+.80, .00+1.00, .38+.62, or .18+.82, with event decompositions shown above. Union bounds and temporal/subset inequalities hold before and after rounding. Underreporting reverses bounds under its decreasing transforms. All delay fractions are in [0,1], the scenario partitions are exact, and residual quantiles decline over time. These were manual checks, without computational validation.

The five outputs are mutually coherent under the stated assumptions. Unidentified completeness, delay, border exposure, and intervention effects remain substantive uncertainties; mathematical consistency does not establish empirical calibration. No existing output for 10 November was found, so no rerun suffix was needed.

## Output files

- `forecasts/all/numbers/2026-11-10.csv`
- `forecasts/all/turning_points/2026-11-10.csv`
- `forecasts/all/spread/2026-11-10.csv`
- `forecasts/all/underreporting/2026-11-10.csv`
- `forecasts/all/future_underreporting/2026-11-10.csv`
- `reasoning/2026-11-10_all-forecast.md`
