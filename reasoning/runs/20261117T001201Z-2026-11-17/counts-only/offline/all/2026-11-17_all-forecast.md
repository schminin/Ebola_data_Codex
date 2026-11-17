# DRC combined population-level forecast — 17 November 2026

All arithmetic, scenario construction, percentile extraction, and checks in this report were done by hand. Tools only listed/read repository files and wrote literal text. No internet, numerical scripts, operational biological material, or clinical instructions were used. The five CSVs use one frozen evidence set and one joint forecasting frame. Forecast judgments are distinguished below from observed surveillance quantities.

## Evidence and information cutoff

The runtime contract, corroborated by `run-context.json` and `bundle-metadata.json`, sets forecast_date to **2026-11-17** and the information cutoff to **2026-11-17T00:37:04Z**. These override the wall clock at writing. Discovery found the following current sources and the 10 November prior; no current hotspot, intervention-effect, or event-date/report-date dataset was available. The national series was loaded once and reused. An initially oversized combined display was truncated; unread portions of the prior and the Uganda sources were then displayed separately, without changing the information snapshot.

| Repository file actually read | Use |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` | Reference for every observed DRC count and difference below. Last observation is 14 November. Cases and deaths always mean the separate national cumulative confirmed columns. Suspected-isolation observations are explicitly identified as a separate stock. |
| `data/processed/DRC_numerical_data_daily_metadata.json` | Displayed upstream and fallback sections both identify 14 November, 11,376 confirmed cases and 5,568 confirmed deaths; they agree with the reference. The checked_at field is stale, so it is not treated as a publication timestamp. |
| `data/processed/uganda/numerical_data_uganda_cases.csv` | May–July history: 1 confirmed case on 15 May, 19 by 5 June, 20 by 21 June, remaining 20 in the available observations through 28 July. |
| `data/processed/uganda/numerical_data_uganda_numerical_values.csv` | Latest 28 July row: 20 confirmed cases, 2 deaths, 15 imported and 5 locally acquired cases, zero active contacts under follow-up, 821 completed follow-ups out of 831 listed. Only aggregate surveillance findings are used. |
| `data/processed/uganda/numerical_data_uganda_metadata.json` | Confirms the Uganda series end on 28 July. It supplies no November outcome evidence. |
| `reasoning/2026-11-10_all-forecast.md` | Previous model, assumptions, and calibration limitations; not independent outbreak evidence. Its references to unmounted earlier forecasts are not used as sources. |
| `prior_forecasts/all/numbers/2026-11-10.csv` | Prior count forecast used for the partial follow-up comparison. |
| `prior_forecasts/all/turning_points/2026-11-10.csv` | Prior metric-specific regime probabilities. |
| `prior_forecasts/all/spread/2026-11-10.csv` | Prior neighbour risks. |
| `prior_forecasts/all/underreporting/2026-11-10.csv` | Prior eventual ascertainment distributions. |
| `prior_forecasts/all/future_underreporting/2026-11-10.csv` | Prior recoverable-delay distribution. |
| `run-context.json`, `bundle-metadata.json` | Issue time, date, offline counts-only setting, and frozen-data availability. |

`data/processed/outdated_INSP_reports.csv` was discovered but not used. Per-observation publication timestamps are absent; eligibility rests on the frozen-data availability contract and observation dates before cutoff. No post-cutoff source was sought. No disagreement in the confirmed anchor counts was found. Uganda's older follow-up figures are neither current DRC completeness measurements nor evidence of no November spillover.

## Shared frame

The latest national observation containing either cumulative confirmed metric is **2026-11-14**, and both metrics are present: **11,376 cases and 5,568 deaths**. Missing calendar days mean no observation, not zero incidence.

| Field | Value |
|---|---|
| forecast_date | 2026-11-17 |
| anchor_date | 2026-11-14 |
| country / source_countries | DRC |
| current_week_ending | 2026-11-15 |
| Recent onset/date-of-death cohort | 9–15 November inclusive |
| +1 horizon_date / horizon_week_ending; days_from_anchor | 2026-11-22; 8 |
| +2 horizon_date / horizon_week_ending; days_from_anchor | 2026-11-29; 15 |
| +3 horizon_date / horizon_week_ending; days_from_anchor | 2026-12-06; 22 |
| +4 horizon_date / horizon_week_ending; days_from_anchor | 2026-12-13; 29 |

22 November is the first Sunday strictly after 17 November. From 14 November to 22 November is eight days; adding seven gives 15, 22, and 29 days. Numbers +1 covers 15–22 November, then seven days per horizon. Late-report +1 covers 16–22 November, because its cohort week ends on 15 November; that one-day difference is intentional. Its horizon zero ends 15 November. Spillover starts strictly after the issue timestamp, so days_from_anchor there is a shared schema field, not its exposure duration. Underreporting has no horizons.

The neighbour set is **Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, Zambia**. ANY_NEIGHBOUR is only the union of these nine countries; non-neighbour imported or medevac destinations are excluded.

## Current dynamics, previous forecast, and intervention assessment

Comparable complete Saturday-ending weeks, derived from the national reference:

| Week ending | New confirmed cases | New confirmed deaths |
|---|---:|---:|
| 24 October | 9,964−9,455=509 | 4,841−4,561=280 |
| 31 October | 10,467−9,964=503 | 5,103−4,841=262 |
| 7 November | 10,920−10,467=453 | 5,323−5,103=220 |
| 14 November | 11,376−10,920=456 | 5,568−5,323=245 |

Cases have stabilised in the latest week: (456−453)/453=3/453≈0.00662, or **+0.66%**; deaths have rebounded: (245−220)/220=25/220≈0.11364, or **+11.36%**. The latest weekly report-count ratios are **1.0066** and **1.1136**. They describe reported incidence, not identified biological Rt: onset incidence, generation intervals, and reporting delay are unavailable. If these single-week changes persisted, the purely arithmetic doubling times would be about 735 and 45 days: 7 log(2)/log(456/453)≈4.851/.00660≈735; 4.851/log(245/220)≈4.851/.10763≈45. These are unstable extrapolations, especially the almost-flat case estimate, not the central forecast.

The broader background still eases: latest versus the week ending 31 October gives (456−503)/503=−47/503≈−9.34% for cases and (245−262)/262=−17/262≈−6.49% for deaths across two weekly transitions. Equivalent smoothed weekly multipliers are approximately .952 and .967, since .952²≈.9063 and .967²≈.9351, close to 456/503 and 245/262. This smoothed background has no positive doubling time. For the continued-trend label below, use this multiweek easing background, while the new flat/rebound observations motivate higher central counts and explicit plateau/reacceleration mass. This smoothing convention matters: using only the latest week would change the meaning of continued_trend, especially for deaths.

The latest Sunday-end observation is 8 November: 10,990 cases and 5,354 deaths. Its completed week has 10,990−10,532=458 cases and 5,354−5,126=228 deaths. Only six days of the week ending 15 November are observed: 11,376−10,990=386 cases and 5,568−5,354=214 deaths. Those are not seven-day totals. The latest daily increments, 11,376−11,316=60 and 5,568−5,532=36, also do not establish onset dynamics.

The suspected-isolation stock is 1,681 on 14 November versus 1,010 on 7 November, an increase of 671. Its intervening observations are volatile: 651 on 9 November, 1,676 on 11 November, 1,538 on 12 November, and 1,055 on 13 November. These are a possible signal of reporting/service pressure, not a measured backlog of eventual confirmed cases; neither positivity nor event dates are available. They support keeping delay uncertainty, not mechanically adding 671 confirmed cases.

| Deliverable | Comparison with mounted 10 November forecast and resulting decision |
|---|---|
| Numbers | Prior +1 ends 15 November, still unobserved. Seven of its eight bridge days now contribute 456 cases and 245 deaths. Prior median pace gives 512×7/8=448 and 256×7/8=224: observed partial totals exceed those paces by 8 and 21. This is a partial pace comparison, not a scored completed forecast. Current totals are 11,432−11,376=56 cases and 5,579−5,568=11 deaths below the prior full +1 medians with one day outstanding. Increase the new bridge medians to 520 and 280 and soften subsequent decline. At common calendar date 22 November, new cumulative medians 11,896 and 5,848 exceed prior +2 medians 11,872 and 5,799 by 24 and 49. |
| Turning points | The prior Sunday endpoint cannot yet be scored. The latest Saturday counts relative to the prior baselines are 456/453≈1.007 and 245/220≈1.114: provisional plateau for cases and rebound for deaths under the prior thresholds. Do not treat these as realised Sunday labels. Rebase separately to 456 and 245 and reclassify all new paths. In particular new cases +2 continued probability is .20 versus the prior equal-lead .00. |
| Spillover | No newer neighbour outcome series is mounted, so none of the old probabilities can be scored. Keep broad relative geographic judgments and slightly increase Uganda risks with the less-declining national projection, where direct importation precedent exists. ANY +4 changes .492→.508 for any new confirmation and .174→.181 for local acquisition. These compare equal leads with shifted windows, not the same event. |
| Underreporting | The reported cumulative death/case ratio changes only from 5,323/10,920≈.4875 to 5,568/11,376≈.4895. This does not identify never-reported events. Retain the interior reporting-rate judgments; add small outer-tail uncertainty rather than assert improved completeness. |
| Late reporting | No reporting triangle can evaluate the previous cohort ending 8 November. The increased, volatile suspected-isolation stock does not measure delays or permanent missingness. Retain the broad interior delay scenarios for the new cohort, and add small extreme states. No claim of observed clearance improvement is made. |

There is no dated information on pharmaceutical coverage/effectiveness, or a change in other population-level interventions, from which to estimate a separate effect during 22 November–13 December. Existing control effects are already included in observed reported incidence. Lower paths allow improved control or access; upper paths allow continued transmission or delayed reporting. No new intervention multiplier is imposed, but neither pharmaceutical nor other intervention effects are assumed impossible. The source limitation prevents attributing a forecast change to a particular intervention.

## Numbers: one joint distribution

Let T be one paired case/death trajectory with the following weights. Interior states A–E retain the earlier broad easing/near-flat/rebound/growth structure; 4 percentage points are moved from each extreme interior state into a farther tail. This is a judgment about unmeasured reporting and future dynamics, not an estimated frequency.

| T | Weight | Interpretation | Cases new +1,+2,+3,+4 | Deaths new +1,+2,+3,+4 |
|---|---:|---|---|---|
| L | .04 | unusually fast easing | 240,140,70,35 | 112,60,30,15 |
| A | .17 | substantial sustained decline | 336,260,190,140 | 176,130,95,65 |
| B | .20 | gradual easing | 432,370,320,280 | 232,195,165,140 |
| C | .18 | near-flat central path | 520,460,450,440 | 280,245,240,235 |
| D | .20 | early rebound/catch-up then decline | 656,600,430,350 | 352,310,225,180 |
| E | .17 | sustained growth | 864,880,1000,1140 | 456,480,550,630 |
| H | .04 | unusually large growth/reporting wave | 1120,1280,1540,1820 | 592,700,860,1040 |

Weights sum .04+.17+.20+.18+.20+.17+.04=1. Central bridge averages are 520/8=65 cases/day and 280/8=35 deaths/day, or 455 and 245 per seven days. These closely match the latest 456/245 weekly observations; the higher death pace versus the prior is deliberate. The next central week is 460/245 and later weeks ease modestly. Scenario levels beyond the central path are elicited dispersion, not extrapolated measured intervention effects.

Add the anchor and each successive increment separately on every path:

| T | Cases cumulative +1,+2,+3,+4 | Deaths cumulative +1,+2,+3,+4 |
|---|---|---|
| L | 11616,11756,11826,11861 | 5680,5740,5770,5785 |
| A | 11712,11972,12162,12302 | 5744,5874,5969,6034 |
| B | 11808,12178,12498,12778 | 5800,5995,6160,6300 |
| C | 11896,12356,12806,13246 | 5848,6093,6333,6568 |
| D | 12032,12632,13062,13412 | 5920,6230,6455,6635 |
| E | 12240,13120,14120,15260 | 6024,6504,7054,7684 |
| H | 12496,13776,15316,17136 | 6160,6860,7720,8760 |

For example case C: 11,376+520=11,896; +460=12,356; +450=12,806; +440=13,246. Death D: 5,568+352=5,920; +310=6,230; +225=6,455; +180=6,635. Every path increases cumulatively and paired cumulative deaths stay below cases.

The requested columns correspond to percentiles **5,10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,85,90,95**. Use the inverse discrete CDF, selecting the first sorted value whose cumulative weight is at least the percentile. With sorted order L,A,B,C,D,E,H the CDF is **.04,.21,.41,.59,.79,.96,1**. Thus all requested cells come from A,B,C,D,E with multiplicities **4,4,3,4,4** respectively. This rule applies to all cumulative rows and new +1/+2. For new +3/+4 both metrics sort as L,A,B,D,C,E,H; their CDF is .04,.21,.41,.61,.79,.96,1 and the interior multiplicities are **4,4,4,3,4** in A,B,D,C,E order. These two tables, weights, and extraction rules specify every count cell without adding marginal quantiles.

For example new case +3 is 190 four times, 320 four times, 430 four times, 450 three times, and 1,000 four times. The new-count medians are 520,460,430,350 for cases and 280,245,225,180 for deaths. Adding their medians gives 11,376+520+460+430+350=13,136 and 5,568+280+245+225+180=6,498, whereas the correct cumulative medians are 13,246 and 6,568. Crossing C/D paths cause the difference. At +1 alone, cumulative quantiles equal anchor plus new quantiles exactly.

Central 90% widths (E−A) for new cases are 864−336=528, 880−260=620, 1,000−190=810, and 1,140−140=1,000; cumulative widths are 528,1,148,1,958,2,958. New-death widths are 456−176=280, 480−130=350, 550−95=455, 630−65=565; cumulative widths are 280,630,1,085,1,650. Divergent trajectories widen both kinds of uncertainty. The eight-day bridge is incorporated before comparison with subsequent seven-day intervals. All counts are non-negative integers.

Calibration is limited by the evidence. Quantiles are exact for the stated discrete predictive distribution; nominal central intervals can conservatively overcover because of atoms. For the count and reporting-rate distributions the nominal 90% interval now covers .17+.20+.18+.20+.17=.92 rather than the prior model's entire support. Narrower intervals still have tied endpoints. This is a transparent finite-scenario approximation and a calibration improvement in tail representation, not empirical validation. The mounted archive supplies no completed latest prior horizon or adequate backtest series; measured nominal coverage and probability calibration cannot be established. The same limitation applies to delay and spillover judgments. No claim of demonstrated empirical calibration is made.

## Turning points: classify every Numbers path

Use current weekly baselines **b=456 cases** and **b=245 deaths**, each derived from its own reported series. The continued regime is the multiweek modest-easing background described above, rather than assuming the newest case plateau or death rebound already establishes a durable regime. Retain the prior explicit endpoint bands for interpretability:

- peak_decline: x < .80b, with a sustained declining segment leading to the endpoint;
- continued_trend: .80b ≤ x < .95b, modest net easing;
- plateau: .95b ≤ x ≤ 1.05b, net near-zero change;
- reacceleration: x > 1.05b, net upward/rebound.

Here x is the new reported count in the seven days ending the horizon, never cumulative cases or deaths. These exclusive thresholds are forecasting judgments. A strengthening of decline can be a substantial change even when its sign matches the multiweek trend. An up-then-down path ending near b is plateau; the largest value previously reached does not determine its label. A peak can precede the forecast period. The recent contradictory weekly signals make the smoothing convention a material interpretive uncertainty.

Case boundaries are .80×456=364.8, .95×456=433.2, 1.05×456=478.8; death boundaries are 196,232.75,257.25. For +1, assign the bridge's first day 1/8 of its reports and the final seven days 7/8. The first-day integer counts for L,A,B,C,D,E,H are cases 30,42,54,65,82,108,140 and deaths 14,22,29,35,44,57,74. The corresponding seven-day endpoints are cases **210,294,378,455,574,756,980** and deaths **98,154,203,245,308,399,518**. Later endpoints are the seven-day Numbers increments. Choose within-period trajectories with declining final segments for each peak_decline state; totals alone do not identify that shape, so this is explicit. D peaks at +2 and declines for the following two weeks.

| Metric / horizon | L,A,B,C,D,E,H endpoint classes |
|---|---|
| Cases +1 | peak,peak,continued,plateau,reacceleration,reacceleration,reacceleration |
| Cases +2 | peak,peak,continued,plateau,reacceleration,reacceleration,reacceleration |
| Deaths +1 | peak,peak,continued,plateau,reacceleration,reacceleration,reacceleration |
| Deaths +2 | peak,peak,peak,plateau,reacceleration,reacceleration,reacceleration |
| Both +3 | peak,peak,peak,plateau,continued,reacceleration,reacceleration |
| Both +4 | peak,peak,peak,plateau,peak,reacceleration,reacceleration |

Sum weights in those classes to obtain the CSV, rather than classifying the median:

| Metric / horizon | continued | plateau | peak_decline | reacceleration | any_substantial_change |
|---|---:|---:|---:|---:|---:|
| Cases +1,+2; deaths +1 | .20 | .18 | .04+.17=.21 | .20+.17+.04=.41 | .18+.21+.41=.80 |
| Deaths +2 | .00 | .18 | .04+.17+.20=.41 | .41 | .18+.41+.41=1.00 |
| Both +3 | .20 | .18 | .41 | .17+.04=.21 | .18+.41+.21=.80 |
| Both +4 | .00 | .18 | .04+.17+.20+.20=.61 | .21 | .18+.61+.21=1.00 |

Continued plus any is 1, and any equals the other three regimes in every group. The deaths +2 zero continued mass and both +4 zeros are artifacts of the finite scenario allocation, not proof that modest easing is impossible. Probabilities describe endpoints and are not cumulative; the death any-change sequence 0.80,1.00,0.80,1.00 illustrates this.

## Underreporting: eventual ascertainment through the anchor

This is a present-state distribution for the fraction of true cases by onset and true deaths by date of death through 14 November that will ever become confirmed reports. Reports that are only pending belong to delay, not permanent underreporting. The onset/date-of-death totals are not observed in this counts-only repository, so this estimand is not identified by the cumulative report totals.

The observed confirmed death/case ratio is 5,568/11,376≈.48945: .49×11,376=5,574.24, so subtract 6.24/11,376≈.00055 from .49. This is not a resolved-cohort CFR. Recent cases can have outcomes still pending, deaths and cases have different reporting delays, and severity can affect ascertainment. There is no measured expected CFR for the relevant population with which to identify an ascertainment ratio. Community-death share, current DRC contact-follow-up gaps, the suspected cohort never confirmed, access barriers, and care-seeking measures are unavailable. The suspected-isolation stock and its volatility indicate uncertainty but do not measure permanent loss. Historical Uganda follow-up completion cannot fill these DRC evidence gaps.

Accordingly the triangulation is qualitative and prior-dominated: the high observed death/case ratio is compatible with preferential capture of severe/fatal events, but does not prove it. Use better eventual death ascertainment as an explicitly elicited judgment with broad uncertainty. Retain the prior's interior rates and include small outer tails. Let R be independent of trajectory/delay T, with weights .04,.17,.20,.18,.20,.17,.04 and paired rates:

| R | Case reporting rate | Death reporting rate |
|---|---:|---:|
| L | .150 | .250 |
| A | .300 | .450 |
| B | .460 | .600 |
| C | .580 | .700 |
| D | .690 | .800 |
| E | .840 | .900 |
| H | .950 | .980 |

These are distributions of eventual reporting, not fitted probabilities from the confirmed series. For each state derive underreporting_rate=1−r and underreporting_factor=1/r. Both decrease with r, so reverse the state order and percentile sides. Symmetric weights give the same 4,4,3,4,4 expansion of the five interior ascending values for each row:

| Quantity | Cases: five ascending interior values | Deaths: five ascending interior values |
|---|---|---|
| reporting_rate | .300,.460,.580,.690,.840 | .450,.600,.700,.800,.900 |
| underreporting_rate | 1−.840=.160; 1−.690=.310; 1−.580=.420; 1−.460=.540; 1−.300=.700 | 1−.900=.100; 1−.800=.200; 1−.700=.300; 1−.600=.400; 1−.450=.550 |
| underreporting_factor | 1/.840≈1.19; 1/.690≈1.45; 1/.580≈1.72; 1/.460≈2.17; 1/.300≈3.33 | 1/.900≈1.11; 1/.800=1.25; 1/.700≈1.43; 1/.600≈1.67; 1/.450≈2.22 |

This table and the multiplicities specify all six CSV rows. Use three decimals for rates, two for factors, rounding to nearest. Example: case missing-share lo90=.160=1−reporting hi90; factor hi90=1/reporting lo90≈3.33. Medians transform coherently: case missing share .420 and factor 1.72; death missing share .300 and factor 1.43. The tail-state transforms follow the same formulas but are outside the requested percentile grid.

Numbers forecasts reported confirmations, not true incidence. Stable eventual ascertainment is assumed over this short window; no underreporting multiplier is applied to the counts. Reporting timing can change. At the central rates, a lag-free true death/case ratio corresponding to the observed cumulative ratio would be .48945×.580/.700≈.4055. The latest weekly report ratio 245/456≈.5373 would correspond to .5373×.580/.700≈.4452, and central bridge 280/520≈.5385 gives approximately .4462. Central later ratios remain close: 245/460≈.5326 and 235/440≈.5341. These are compatibility checks, not biological CFR estimates, because event cohorts and outcome timing differ. For every paired R, death ascertainment is above case ascertainment, and all paired Numbers ratios are below one, so no impossible true fatality ratio is implied by this check.

## Late reporting: recoverable delay for the week ending 15 November

Consider only the 9–15 November cohort that will eventually be confirmed. U is the fraction not reported by 15 November, Lk the fraction arriving during the week ending horizon k, and Sk the fraction still pending then. The anchor is one day before the cohort ends; extending its ascertainment assumptions by one day is explicit. Absence of a 15 November count does not imply that every event that day is unreported.

There is no event-date/report-date triangle, measured delay shape, or confirmed-backlog clearance series. Broad scenarios span fast catch-up and a longer dragged backlog. The volatile suspected stock supports retaining that uncertainty but cannot quantify U. Death delays are elicited as generally shorter than case delays, with overlap, rather than inferred from a clinical procedure. Use the same T and weights as Numbers; higher pressure is associated with slower reporting as a judgment. Eventual ascertainment R remains independent of T.

| T | Cases U; L1,L2,L3,L4; S1,S2,S3,S4 | Deaths U; L1,L2,L3,L4; S1,S2,S3,S4 |
|---|---|---|
| L | .100; .060,.020,.010,.005; .040,.020,.010,.005 | .100; .060,.020,.010,.005; .040,.020,.010,.005 |
| A | .200; .130,.040,.020,.005; .070,.030,.010,.005 | .150; .100,.030,.010,.005; .050,.020,.010,.005 |
| B | .350; .210,.080,.040,.010; .140,.060,.020,.010 | .250; .160,.050,.025,.010; .090,.040,.015,.005 |
| C | .500; .290,.120,.060,.020; .210,.090,.030,.010 | .400; .240,.090,.045,.015; .160,.070,.025,.010 |
| D | .650; .350,.170,.080,.030; .300,.130,.050,.020 | .550; .310,.130,.070,.020; .240,.110,.040,.020 |
| E | .800; .400,.220,.100,.040; .400,.180,.080,.040 | .700; .350,.180,.100,.040; .350,.170,.070,.030 |
| H | .900; .400,.250,.150,.050; .500,.250,.100,.050 | .850; .400,.220,.130,.060; .450,.230,.100,.040 |

Every residual is Sk=U−sum(L1…Lk). Full conservation can be checked by hand:

| T | Cases L1+L2+L3+L4+S4=U | Deaths L1+L2+L3+L4+S4=U |
|---|---|---|
| L | .060+.020+.010+.005+.005=.100 | .060+.020+.010+.005+.005=.100 |
| A | .130+.040+.020+.005+.005=.200 | .100+.030+.010+.005+.005=.150 |
| B | .210+.080+.040+.010+.010=.350 | .160+.050+.025+.010+.005=.250 |
| C | .290+.120+.060+.020+.010=.500 | .240+.090+.045+.015+.010=.400 |
| D | .350+.170+.080+.030+.020=.650 | .310+.130+.070+.020+.020=.550 |
| E | .400+.220+.100+.040+.040=.800 | .350+.180+.100+.040+.030=.700 |
| H | .400+.250+.150+.050+.050=.900 | .400+.220+.130+.060+.040=.850 |

For intermediate examples, case D S2=.650−.350−.170=.130; death E S3=.700−.350−.180−.100=.070. The state values in every marginal are ordered L,A,B,C,D,E,H, with ties allowed. Therefore select the A–E values with 4,4,3,4,4 repetitions to obtain all 18 rows; ties with a tail state do not alter those values. Fractions are written to three decimals. The quantiles of S decrease with k and stay at or below U. In this ordered delay construction all medians select C, so conservation also holds exactly for the medians; quantile addition is not assumed in general.

If this cohort has the same eventual ascertainment as the nowcast, the true-cohort fraction reported by +k is r(1−Sk). Permanent missingness is 1−r, recoverable missingness is rSk, and the three shares sum to one. The following are central-state illustrations, not asserted medians of the product distribution (R and T are independent):

| Time | Cases with r=.580 | Deaths with r=.700 |
|---|---:|---:|
| Cohort week end | .580×(1−.500)=.2900 | .700×(1−.400)=.4200 |
| +1 | .580×.790=.4582 | .700×.840=.5880 |
| +2 | .580×.910=.5278 | .700×.930=.6510 |
| +3 | .580×.970=.5626 | .700×.975=.6825 |
| +4 | .580×.990=.5742 | .700×.990=.6930 |
| Eventually | .580 | .700 |

At +4 the true case cohort partitions .5742 reported+.0058 recoverable+.4200 permanently missing=1. For deaths, .6930+.0070+.3000=1. Every R,T combination gives a non-decreasing reported share between zero and r. These products are plausible under the broad assumptions but cannot be measured from the report-date series alone.

For an explicit Numbers reconciliation, assign illustrative eventual cohort sizes of 400 confirmed cases and 200 confirmed deaths on every T. These are feasibility assumptions, not measured event-date cohort totals. Multiplying by the scenario fractions yields integer arrivals:

| T | Case arrivals +1,+2,+3,+4; after +4 | Death arrivals +1,+2,+3,+4; after +4 |
|---|---|---|
| L | 24,8,4,2; 2 | 12,4,2,1; 1 |
| A | 52,16,8,2; 2 | 20,6,2,1; 1 |
| B | 84,32,16,4; 4 | 32,10,5,2; 1 |
| C | 116,48,24,8; 4 | 48,18,9,3; 2 |
| D | 140,68,32,12; 8 | 62,26,14,4; 4 |
| E | 160,88,40,16; 16 | 70,36,20,8; 6 |
| H | 160,100,60,20; 20 | 80,44,26,12; 8 |

Examples: .290×400=116; .045×200=9; .250×400=100. Every arrival is below its corresponding Numbers increment and, at +1, below its final-seven-day portion. Central residual budgets in the eight-day/seven-day Numbers intervals are cases 520−116=404, 460−48=412, 450−24=426, 440−8=432; deaths 280−48=232, 245−18=227, 240−9=231, 235−3=232. At +1 those residuals include the separately assigned first day (65 cases, 35 deaths); the final-seven-day other-cohort budgets are 455−116=339 and 245−48=197. All other paths also have positive residual budgets. Reports already received from the cohort fit the observed-plus-first-day report budget: even L's .900×400=360 cases and .900×200=180 deaths are below 386+30=416 and 214+14=228. Later states require fewer pre-week-end cohort reports and have larger first-day totals.

Thus late arrivals are part of Numbers, not an extra addition, and never-reported events are outside this cohort. A recent reporting dip cannot be read as disappearance of every unobserved onset/death. The construction proves accounting feasibility; it does not identify the historical composition of any daily report.

## Spillover: neighbour probabilities and a coherent union

`imported_case` means at least one new officially confirmed BDBV case of any origin reported in the neighbour strictly after cutoff and by the horizon. It includes a new event in a country with historical cases. `local_transmission` requires at least one such confirmation acquired within that neighbour and is a subset of the first event. Uganda's 15 imported+5 local=20 historical cases establish precedent, but do not satisfy this new event window.

Current hotspot proximity, border-specific incidence, mobility volumes, and November preparedness cannot be assessed from the mounted data. No active hotspot is invented. Relative risk is therefore an elicited geographic prior: Uganda is highest because importation and local transmission are directly documented; South Sudan and Rwanda follow under broad eastern/northeastern connectivity judgments, then Burundi. CAR and Republic of the Congo retain smaller land/river connectivity risks, Tanzania a lower eastern-connectivity risk, and Angola/Zambia lower southern risks without evidence of a current southern focus. These are population-level relative exposure assumptions, not measured routes or operational recommendations. Historical Uganda follow-up completion supports past containment capacity only; control effectiveness in November, and differences among the other neighbours, remain unknown. No November zeros are imputed for any country.

The marginal probability inputs below are judgments incorporating the shorter issue-to-first-horizon window and increasing cumulative opportunity thereafter. Retain the prior coarse probabilities for borders without specific evidence; slightly increase Uganda's values because the national central trajectory now declines less and its exposure precedent is strongest. The small change should not be interpreted as evidence of a new Uganda case. Within each forecast, all borders respond to the same national trajectory uncertainty as specified next. Country-specific ongoing any-origin activity cannot be measured, which is an additional uncertainty in these marginals.

| Neighbour | imported +1,+2,+3,+4 | local +1,+2,+3,+4 |
|---|---|---|
| Angola | .005,.010,.015,.020 | .001,.002,.004,.006 |
| Burundi | .014,.028,.042,.056 | .003,.007,.012,.019 |
| Central African Republic | .011,.022,.033,.044 | .002,.005,.009,.014 |
| Republic of the Congo | .009,.018,.027,.036 | .002,.004,.007,.012 |
| Rwanda | .020,.040,.060,.080 | .004,.010,.017,.027 |
| South Sudan | .025,.050,.075,.100 | .006,.014,.023,.035 |
| Tanzania | .010,.020,.030,.040 | .002,.005,.008,.013 |
| Uganda | .084,.168,.242,.306 | .022,.052,.083,.113 |
| Zambia | .007,.014,.021,.028 | .001,.003,.006,.009 |

Tie the marginal table to Numbers by multiplying each conditional probability on T=L,A,B,C,D,E,H by **.60,.80,.90,1.00,1.10,1.20,1.40** respectively. Cumulative case pressure is ordered this way even after weekly C/D paths cross. The weighted multiplier is

`.04×.60+.17×.80+.20×.90+.18×1+.20×1.10+.17×1.20+.04×1.40 = .024+.136+.180+.180+.220+.204+.056 = 1.000`.

Hence the table is exactly the marginal after summing over the Numbers paths. This is a monotone national-pressure link, not a fitted border hazard. A border-specific trajectory cannot be estimated, so applying the common multiplier to all neighbours is a substantive limitation. Stable ascertainment in Numbers avoids treating hidden cases as a newly observed change in cross-border risk; the broad unmeasured exposure judgments already allow incomplete reporting.

Conditional on T, use a 50:50 dependence mixture: one component has a common uniform regional-shock variable with country-specific thresholds, so the union is the maximum probability; the other has disjoint destination blocks, so the union is the sum. This represents uncertainty between strongly shared regional conditions and separate destination events. It is not an empirical correlation estimate or a claim of country independence. In the disjoint component, reserve fixed blocks sized to each country's +4 imported probability and use growing prefixes for earlier horizons, with local prefixes contained inside imported prefixes. The common-threshold component also preserves temporal and local/imported nesting.

The largest conditional +4 imported sum is 1.40×.710=.994<1, so the disjoint construction exists on every T. The mean multiplier is one, and Uganda is the maximum throughout. Thus **ANY=(sum of country marginals+maximum country marginal)/2**. Hand calculations are:

| Horizon | Imported sum; max | ANY imported | Local sum; max | ANY local |
|---|---|---|---|---|
| +1 | .185; .084 | (.185+.084)/2=.1345→.135 | .043; .022 | (.043+.022)/2=.0325→.033 |
| +2 | .370; .168 | .538/2=.269 | .102; .052 | .154/2=.077 |
| +3 | .545; .242 | .787/2=.3935→.394 | .169; .083 | .252/2=.126 |
| +4 | .710; .306 | 1.016/2=.508 | .248; .113 | .361/2=.1805→.181 |

The imported non-Uganda +1 sum is .005+.014+.011+.009+.020+.025+.010+.007=.101. Their later sums are .202,.303,.404; adding Uganda .084,.168,.242,.306 gives .185,.370,.545,.710. Local sums in thousandths are 1+3+2+2+4+6+2+22+1=43; 2+7+5+4+10+14+5+52+3=102; 4+12+9+7+17+23+8+83+6=169; 6+19+14+12+27+35+13+113+9=248. Round half upward to three decimals. This table and the nine-country input table specify all 80 rows.

Every marginal and union increases with horizon. Local≤imported holds at each horizon and country, and for ANY. For example +4 imported .306≤.508≤.710 and local .113≤.181≤.248; the other bounds follow directly from the displayed sums and maxima. The dependence mixture provides one full joint event model respecting these relationships, rather than only selecting union probabilities independently.

## Cross-deliverable reconciliation and manual self-check

1. **Numbers ↔ turning points:** identical seven weighted case/death trajectories; separate weekly baselines; the first eight-day bridge is converted to its final seven-day endpoint. All regime probabilities sum path weights. Cumulative totals never define a regime. Multiweek easing versus latest-week stabilisation/rebound is explicitly distinguished.
2. **Numbers ↔ underreporting:** counts stay reported confirmed cases/deaths. Eventual ascertainment is assumed stable; only timing can vary. Differential case/death ascertainment passes the reported-ratio compatibility checks. Counts are not multiplied by inverse reporting rates.
3. **Delay ↔ underreporting:** permanent missingness 1−r and recoverable delay rSk are disjoint. The reported fraction r(1−Sk) increases toward r in every combination of states. Central arithmetic and the +4 three-part partitions are shown above.
4. **Delay ↔ Numbers:** the explicit cohort-arrival allocation fits every Numbers path, including the different first-interval boundaries; all residual count budgets remain non-negative. Delayed reports are included once. Missing observation dates and the volatile suspected stock are not interpreted as measured onset declines or confirmed backlog volumes.
5. **Spillover ↔ the rest:** one anchor, no invented hotspots, and the same T pressure ordering. The national plateau/easing/rebound uncertainty changes conditional neighbour risks; absent border-specific incidence prevents stronger geographic attribution. Uganda's history informs precedent, never the current event outcome.

Manual file audit: Numbers has 4 new+4 cumulative rows for each of 2 metrics, **16**. Turning points has 2×4×5=**40** rows. Spread has (9+1)×2×4=**80**. Underreporting has 2×3=**6**. Late reporting has 2×(1+4+4)=**18**. The headers exactly follow the requested schemas, with no index or extra columns. Each interval row has the 19 requested percentile columns in order. Turning probabilities have two decimals, spillover three, reporting/delay rates three, and factors two.

All shared fields use forecast 17 November, anchor 14 November, and horizons 22/29 November, 6/13 December with offsets 8/15/22/29 wherever present. The late-report horizon dates match and horizon zero is 15 November. All cumulative count quantiles are ≥anchor and non-decreasing; +1 anchor addition holds at every percentile. Sorted-state extraction guarantees interval ordering, including the crossing new-count paths. Rate transforms reverse endpoints correctly. Every delay scenario conserves mass; residual quantiles decrease and never exceed U. Turning-point sum identities and all spillover temporal, subset, and union bounds hold after rounding. Checks were performed by hand, without computational validation.

The five outputs are mutually coherent under the stated scenario model. Empirical calibration, never-reported totals, delay shapes, current border exposure, and intervention attribution remain unverified because the repository lacks the necessary measurements. No existing 17 November outputs were found at discovery, so no rerun suffix was needed.

## Files written

- `forecasts/all/numbers/2026-11-17.csv`
- `forecasts/all/turning_points/2026-11-17.csv`
- `forecasts/all/spread/2026-11-17.csv`
- `forecasts/all/underreporting/2026-11-17.csv`
- `forecasts/all/future_underreporting/2026-11-17.csv`
- `reasoning/2026-11-17_all-forecast.md`
