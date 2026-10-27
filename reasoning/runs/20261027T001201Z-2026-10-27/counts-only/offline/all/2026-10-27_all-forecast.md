# DRC combined forecast, issued 2026-10-27

## Scope, evidence, and shared frame

This is a non-actionable, population-level forecast. I used only the repository's high-level surveillance series and metadata, did all arithmetic, scenario construction, percentile expansion, and checks by hand, and did not use operational biological or clinical material.

Files read once and reused for all five artifacts were `data/processed/DRC_numerical_data_daily.csv` (the required reference for reported confirmed counts), its metadata JSON, `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and Uganda's metadata JSON. I also read the existing `reasoning/2026-10-20_all-forecast.md` and each of the five mounted 2026-10-20 CSVs in `prior_forecasts/all/`. `outdated_INSP_reports.csv` was not needed for a current count. The information cutoff is 2026-10-27T00:39:54Z.

The DRC reference series has its latest target-count row on **2026-10-24**, within the cutoff: 9,964 cumulative confirmed cases and 4,841 cumulative confirmed deaths. The metadata's INSP fallback block agrees with that 24 October row. This is the anchor even though the metadata's individual upstream-cache entries stop earlier; per instruction the combined series is the count reference.

| Field | Value |
|---|---|
| forecast date | 2026-10-27 |
| anchor date | 2026-10-24 |
| cases / deaths anchor | 9,964 / 4,841 |
| current week ending | 2026-10-25 |
| +1 | 2026-11-01, 8 days from anchor |
| +2 | 2026-11-08, 15 days from anchor |
| +3 | 2026-11-15, 22 days from anchor |
| +4 | 2026-11-22, 29 days from anchor |

The four horizon dates are the first four Sundays strictly after 27 October. The spillover neighbour set is Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia; `ANY_NEIGHBOUR` is their union.

## Evidence update, prior comparison, and current dynamics

Matched recent report increments in the DRC reference series are: 8,603−8,116 = **487 cases** and 4,148−3,924 = **224 deaths** by 4 October; 9,066−8,603 = **463** and 4,381−4,148 = **233** by 11 October; 9,552−9,066 = **486** and 4,602−4,381 = **221** by 18 October. The latest six-day bridge is 9,964−9,552 = **412 cases** and 4,841−4,602 = **239 deaths**. The last complete seven-day difference available from the daily reference values is 9,964−9,455 = **509 cases** and 4,841−4,561 = **280 deaths** (17–24 October). Thus case reporting is broadly near the previous 463–487 weekly band but has recently risen to 509; death reporting has moved above the previous 221–233 band. Ratios are descriptive reported-count/Rt-like proxies only: cases 463/487≈0.951, 486/463≈1.050, 509/486≈1.047; deaths 233/224≈1.040, 221/233≈0.949, 280/221≈1.267. The data do not identify an onset curve, delay-adjusted growth rate, or true Rt.

The 20 October prior anchored at 9,552 cases and 4,602 deaths. Its +1 median was 500 cases and 240 deaths for the 7-day period ending 25 October. Through the observable first six days, the realised bridge is 412 cases and 239 deaths: the case total is consistent with, though slightly below, the prior central daily pace, while deaths have essentially reached the prior one-week median early. I therefore set the new central case path at 520 per 8-day bridge (a modestly lower daily pace than its old central path) and retain a broader death upper tail. There is no post-prior country-level neighbour surveillance observation in the mounted files; Uganda remains frozen at 20 cumulative confirmed cases through 28 July. No repository evidence quantifies a new intervention effect within the forecast window, so existing control, access, and reporting effects remain embedded in trajectory uncertainty rather than being assumed absent or assigned a numerical effect.

## Numbers: one joint distribution of reported counts

I use five ordered paths A–E with weights .21, .20, .18, .20, .21. They represent faster easing, moderate easing, near-stability, renewed growth/catch-up, and sustained growth. They forecast reported confirmed counts only; ascertainment is held stable in level over four weeks. The joint paths are:

| path / weight | cases, new +1,+2,+3,+4 | deaths, new +1,+2,+3,+4 |
|---|---|---|
| A / .21 | 380, 280, 200, 140 | 190, 150, 100, 70 |
| B / .20 | 440, 390, 320, 260 | 230, 210, 180, 160 |
| C / .18 | 520, 500, 480, 450 | 270, 260, 250, 235 |
| D / .20 | 650, 640, 580, 520 | 310, 320, 300, 280 |
| E / .21 | 850, 880, 960, 1,050 | 390, 440, 500, 580 |

`new +1` is the 8-day bridge; later `new` entries are seven-day increments. Adding the anchor on every path gives cases cumulative A 10,344, 10,624, 10,824, 10,964; B 10,404, 10,794, 11,114, 11,374; C 10,484, 10,984, 11,464, 11,914; D 10,614, 11,254, 11,834, 12,354; E 10,814, 11,694, 12,654, 13,704. Deaths cumulative A are 5,031, 5,181, 5,281, 5,351; B 5,071, 5,281, 5,461, 5,621; C 5,111, 5,371, 5,621, 5,856; D 5,151, 5,471, 5,771, 6,051; E 5,231, 5,671, 6,171, 6,751. For example, case C at +2 is 9,964+520+500=10,984 and death E at +4 is 4,841+390+440+500+580=6,751.

For each ordered five-atom variable, requested percentiles are expanded manually as A at 5th–20th (four columns), B at 25th–40th (four), C at 45th–55th (three), D at 60th–75th (four), and E at 80th–95th (four). This produces every cell in `numbers/2026-10-27.csv`. At +1, cumulative equals the relevant anchor plus every corresponding `new` quantile; later cumulative quantiles are independently read from the joint cumulative paths, not added from marginal quantiles. Case new 90% widths are 470, 600, 760, and 910; death new widths are 200, 290, 400, and 510. Cumulative uncertainty widens with accumulated path divergence. All values are non-negative integers, and cumulative values are above anchor and non-decreasing by horizon.

## Turning points: same paths, endpoint new reports

Turning-point classifications use each path's new reported counts, never its cumulative counts. The current case level is 509. I define peak/decline as below .75×509=381.75; continued trend as 381.75 through below .95×509=483.55; plateau as 483.55 through 1.05×509=534.45; and reacceleration above 534.45. Cases classify A/B/C/D/E as peak/continued/plateau/reacceleration/reacceleration at +1; peak/continued/plateau/reacceleration/reacceleration at +2; peak/peak/continued/reacceleration/reacceleration at +3; and peak/peak/continued/plateau/reacceleration at +4.

The current death level is 280. To avoid calling small near-current moves a change, I define peak/decline below .85×280=238; plateau from .95×280=266 through 1.05×280=294; continued trend from 238 through below 266 and above 294 through 1.15×280=322; and reacceleration above 322. Death paths A/B/C/D/E are peak/peak/plateau/continued/reacceleration at +1; peak/peak/continued/continued/reacceleration at +2 and +3; and peak/peak/peak/plateau/reacceleration at +4. These transparent bands are elicited report-series definitions, not fitted parameters.

Summing exactly the same weights gives, respectively by +1 to +4, case `(continued, plateau, peak, reacceleration)` probabilities `(.20,.18,.21,.41)`, `(.20,.18,.21,.41)`, `(.18,.00,.41,.41)`, `(.18,.20,.41,.21)`; deaths are `(.20,.18,.41,.21)`, `(.38,.00,.41,.21)`, `(.38,.00,.41,.21)`, `(.00,.20,.59,.21)`. `any_substantial_change` is plateau+peak+reacceleration in each instance. Thus all 40 rows are path-weighted results from Numbers, with non-monotonicity allowed because they are endpoint regimes.

## Present underreporting

The estimand is eventual confirmed reports divided by true onset cases or true deaths through 24 October; reports still pending are excluded and appear only in late reporting. The observed reported death/case ratio is 4,841/9,964≈**.4858**, but it is not a resolved-cohort CFR and cannot identify either reporting rate because of outcome timing and different case/death ascertainment. The repository supplies no expected-CFR benchmark, community-death share, contact-follow-up denominator, suspected-never-tested cohort, or access/care-seeking series. I retain the deliberately broad prior elicitation because this update adds counts, not an independent completeness signal.

| atom / weight | case reporting rate | death reporting rate |
|---|---:|---:|
| A / .21 | .300 | .450 |
| B / .20 | .460 | .600 |
| C / .18 | .580 | .700 |
| D / .20 | .690 | .800 |
| E / .21 | .840 | .900 |

The CSV uses the same 4,4,3,4,4 percentile expansion. Underreporting rate is 1−r, with sides swapped (case hi90 r=.840 maps to lo90=.160); factor is 1/r with sides swapped (case .840 maps to 1.19). Case factor atoms ordered low-to-high are 1.19, 1.45, 1.72, 2.17, 3.33, and death atoms are 1.11, 1.25, 1.43, 1.67, 2.22. This makes all three quantities exact monotone transforms before displayed rounding. Death eventual reporting is judged higher than case reporting, but neither distribution is applied as a multiplier to the reported-count forecast.

## Late reporting: recoverable delay only

`current_week_ending` is 25 October, despite the 24 October latest DRC count. The cohort is therefore right-truncated at issue: the mounted data do not contain an onset/date-of-death reporting triangle, and the one-day observation gap does not tell how many cohort events will ultimately be confirmed. I consequently widened the week-end missing fraction modestly relative to the prior. Fast catch-up versus dragged backlog and metric-specific delay shape cannot be separately assessed; the scenarios retain both.

| path | cases: U; L1,L2,L3,L4; S1,S2,S3,S4 | deaths: U; L1,L2,L3,L4; S1,S2,S3,S4 |
|---|---|---|
| A | .220; .140,.045,.020,.008; .080,.035,.015,.007 | .150; .095,.032,.014,.005; .055,.023,.009,.004 |
| B | .350; .205,.085,.040,.015; .145,.060,.020,.005 | .250; .150,.060,.025,.009; .100,.040,.015,.006 |
| C | .500; .290,.125,.055,.020; .210,.085,.030,.010 | .420; .245,.100,.045,.018; .175,.075,.030,.012 |
| D | .650; .350,.180,.080,.030; .300,.120,.040,.010 | .550; .300,.140,.070,.025; .250,.110,.040,.015 |
| E | .780; .370,.240,.120,.040; .410,.170,.050,.010 | .700; .320,.220,.110,.035; .380,.160,.050,.015 |

Here U is `unreported_this_week`, L is incremental `late_report_fraction`, and S is `still_unreported_fraction`. Every scenario satisfies U=L1+L2+L3+L4+S4 and Sk=U−sum(L1…Lk): for case C, .500=.290+.125+.055+.020+.010 and S1=.500−.290=.210. Quantiles use the stated weights after sorting each marginal. The sole non-ordered path label at case S4 (.005 for B, .007 for A, then .010) is sorted before its percentile expansion, yielding .005 in the first four requested percentile columns, .007 in the next four, and .010 thereafter. This preserves interval ordering; the scenario identities, rather than identities among independently marginalised medians, are the governing constraint.

The median illustration of the permanent/delay partition uses r=.580 and C residuals for cases, and r=.700 and C residuals for deaths. Share of the cohort's true events reported is r(1−S): cases by week end .580×(1−.500)=.290, then .4582, .5307, .5626, .5742 by +1 to +4, tending to .580; deaths .700×(1−.420)=.406, then .5775, .6475, .6790, .6916, tending to .700. Thus permanent missingness is 1−r and recoverable missingness at +k is rS; they do not overlap. Reports that arrive within Numbers' future intervals are already part of those reported-count paths, not added a second time.

## Spillover

The Uganda case series records 20 cumulative confirmed cases by 28 July, including 6 reports on 2 June and 1 on 21 June, with no further additions in its mounted rows through 28 July. The Uganda snapshot/metadata agrees on 20. This is importation and local-transmission precedent in this outbreak, not current October evidence. There is no current border-specific DRC transmission map, movement-volume series, or neighbour preparedness series in the repository. Uganda consequently has the highest risk because of the documented precedent; South Sudan, Rwanda, and Burundi are next as weak connectivity/proximity judgments, followed by CAR/Republic of the Congo/Tanzania and Angola/Zambia. This ordering is uncertain precisely because the unassessed border drivers could change it.

Spillover shares the national source-pressure scenarios with Numbers: conditional multipliers A=.80, B=.90, C=1.00, D=1.10, E=1.20. Their weighted mean is .21×.80+.20×.90+.18×1.00+.20×1.10+.21×1.20=.168+.180+.180+.220+.252=**1.000**, so the displayed marginals are source-path-weighted risks. The slightly higher levels than the 20 October forecast reflect the renewed national report pressure and recent high death reporting, not a claimed border event.

For `ANY_NEIGHBOUR`, I use an equal mixture of a nested common-shock union (max marginal) and a disjoint-destination union (sum marginals): union=(max+sum)/2. This encodes shared source pressure plus destination-specific travel without an unjustified independence product. For imported cases, sums/maxima by +1..+4 are .220/.095, .440/.190, .645/.270, .840/.340, giving .1575→**.158**, .315, .4575→**.458**, .590. For local transmission they are .054/.025, .126/.060, .208/.095, .300/.130, giving .0395→**.040**, .093, .1515→**.152**, .215. All union values lie between maximum and sum; all local-transmission probabilities are no larger than their imported-case counterparts; all are cumulative. No particular active DRC border hotspot is claimed.

## Reconciliation and manual checks

1. **Numbers ↔ turning points:** turning-point rows are direct path-weight sums from the exact joint Numbers distribution, separately for cases and deaths. They do not classify a median or cumulative curve.
2. **Numbers ↔ underreporting:** the count forecast remains reported confirmed cases/deaths. Stable ascertainment is the short-window assumption; different case and death reporting-rate distributions preserve separate reported death-to-case behaviour rather than applying one correction.
3. **Late reporting ↔ underreporting:** permanent non-reporting is 1−r and report-time delay is rS. The displayed central products above rise toward, never beyond, eventual r.
4. **Late reporting ↔ numbers:** all late arrivals are included once in the reported-count paths. The latest report sequence is not treated as direct onset incidence, particularly given the 25 October cohort truncation.
5. **Spillover ↔ rest:** all spillover rows use this anchor and the same path-weighted source pressure. The absence of border-resolved evidence is explicitly carried as uncertainty rather than fabricated hotspot detail.

Manual structural check: Numbers has 16 rows, Turning points 40, Spread 80, Underreporting 6, and Future underreporting 18. Headers exactly match the requested schemas. Shared forecast date, anchor date, days-from-anchor, and horizon dates are identical wherever those fields occur. Numbers intervals are ascending; cumulative paths are non-decreasing and +1 cumulative equals anchor plus +1 new in every percentile. Turning-point `continued+any=1` and `any=plateau+peak+reacceleration` in all rows. Spread is cumulative, local≤imported, and each union obeys its bounds. Underreporting rows are transform-coherent. Each late-report S row is non-increasing across horizons at every quantile and no greater than U; scenario-level partition identities hold.

## Outputs

- `forecasts/all/numbers/2026-10-27.csv`
- `forecasts/all/turning_points/2026-10-27.csv`
- `forecasts/all/spread/2026-10-27.csv`
- `forecasts/all/underreporting/2026-10-27.csv`
- `forecasts/all/future_underreporting/2026-10-27.csv`

The forecast anchors DRC at 9,964 confirmed cases and 4,841 confirmed deaths on 24 October. Case reporting is near the previous weekly level with a recent increase, while the latest death week is higher than the preceding two, so the forecast maintains wide report-time uncertainty. Uganda has the largest neighbour risk because the mounted series documents 20 cases there earlier in this outbreak, but no current border-specific signal is available. Permanent ascertainment is kept distinct from recent recoverable reporting delay, which is wider for the right-truncated 25 October cohort. The five outputs are mutually coherent through their shared count scenarios, delay partition, and source-pressure construction.
