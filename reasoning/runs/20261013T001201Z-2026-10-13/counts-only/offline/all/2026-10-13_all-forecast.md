# DRC combined forecast, issued 2026-10-13

## Evidence, scope, and common frame

This is a population-level forecast using only the mounted repository. All forecast arithmetic, quantiles, scenario classifications, and checks were performed by hand. Tools listed/read files and wrote literal text; no calculation scripts, internet requests, or operational biological or clinical material were used.

Directory discovery found one current DRC series, two Uganda numerical CSVs, the October 6 prior reasoning, and five October 6 prior CSVs. The evidence read and reused across the five deliverables was:

- `run-context.json` and `bundle-metadata.json`: forecast date **2026-10-13**, shared information cutoff **2026-10-13T00:38:29Z**, offline counts-only bundle, available at that cutoff.
- `data/processed/DRC_numerical_data_daily.csv`: reference for all DRC observed counts. The two target columns are `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`; suspected counts are not added to them.
- `data/processed/DRC_numerical_data_daily_metadata.json`: source provenance, including the October 10 fallback and selected recent extraction conflicts. The initial metadata display was truncated; the pertinent October 4 and October 7–10 entries were subsequently read with targeted searches. No inference relies on an undisplayed portion.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and the associated Uganda metadata: May–July outbreak precedent, not October surveillance.
- `reasoning/2026-10-06_all-forecast.md` and all five `prior_forecasts/all/{numbers,turning_points,spread,underreporting,future_underreporting}/2026-10-06.csv`: prior judgments and predictions, not independent outbreak evidence.

The latest row with either target metric is **2026-10-10**, with **8,978 confirmed cases** and **4,336 confirmed deaths**. Both anchors are from that date. The series contains no October 11 or later observation. Metadata agrees with the October 10 fallback counts. It also contains implausible extracted cumulative values of 4 cases and 2 deaths for October 7–8, whereas the authoritative combined series leaves those entries blank. I retain the combined series: neither blanks nor the conflicting metadata values represent zero incident reports or a collapse in cumulative counts. Similar October 4 metadata conflicts are resolved in favour of the series' 8,603/4,148. The metadata's old top-level `checked_at` is not a publication timestamp for later rows; the frozen bundle contract supplies availability eligibility, with no independent row-level publication-time audit possible.

| Common field | Value |
|---|---|
| forecast_date | 2026-10-13 |
| anchor_date | 2026-10-10 |
| current_week_ending | 2026-10-11 |
| +1 horizon_date / horizon_week_ending; days_from_anchor | 2026-10-18; 8 |
| +2 horizon_date / horizon_week_ending; days_from_anchor | 2026-10-25; 15 |
| +3 horizon_date / horizon_week_ending; days_from_anchor | 2026-11-01; 22 |
| +4 horizon_date / horizon_week_ending; days_from_anchor | 2026-11-08; 29 |

October 18 is the first Sunday strictly after the forecast date. The offsets are 8, 8+7=15, 15+7=22, and 22+7=29. Numbers +1 covers October 11–18 inclusive; +2–+4 are seven-day increments. The late-report cohort covers October 5–11; its +1 arrivals cover October 12–18. Its horizon-0 week end is October 11. Thus one day of the Numbers bridge precedes the first late-arrival week. Spillover starts strictly after the issue cutoff, not at the anchor; its first window is approximately five days through October 18, despite the common anchor offset of eight days. Horizon dates denote the end of those calendar days.

Only DRC counts are forecast. The stipulated neighbour set is **Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, Zambia**. `ANY_NEIGHBOUR` is their event union, not an additional country. No same-date output existed, so unsuffixed October 13 output names are used.

## What changed since the mounted prior

**Numbers.** The prior anchor was October 2, 8,442 cases and 4,080 deaths. Through October 10 the observed additions are 8,978−8,442=**536 cases** and 4,336−4,080=**256 deaths**, over eight of its nine bridge days. Its October 11 medians were 9,032/4,380, or 590/300 new. A purely duration-adjusted partial comparison is 590×8/9=**524.44** and 300×8/9=**266.67**; observations are **11.56 higher** and **10.67 lower**, respectively. This rough comparison assumes even reporting and is not an endpoint score. Reaching the prior medians would require October 11 additions of 9,032−8,978=**54 cases** and 4,380−4,336=**44 deaths**, neither observed yet. The new October 18 medians, 9,478/4,591, are **54/39 below** the prior predictions for that same date, 9,532/4,630. Recent case easing and a slightly lower death baseline support that modest downward revision, not a sharp collapse.

**Turning points.** No prior Sunday target has a complete outcome yet. The newest seven-day rates, 434 cases and 222 deaths, divided by the prior baselines 453/228 are approximately **.958/.974**. Under the prior classification these are provisionally plateau-like; prior +1 plateau probabilities were .20/.20. This neither scores the unobserved October 11 endpoint nor validates those probabilities. Current case and death regimes are re-derived separately below. In particular, deaths show weak positive growth; the old declining-regime thresholds are not reused for them.

**Spillover.** There are no post-prior neighbour observations in the bundle. Uganda's latest observation is still July 28. No-event outcomes cannot be inferred from missing surveillance. I retain the prior marginal risk scale and rankings: the small national revision and slightly longer first issue-to-Sunday window do not justify a precise change without geographic evidence. The source-pressure mixture is made symmetric under the new scenario weights.

**Permanent underreporting.** The confirmed cumulative death/case ratio remains about .483: prior 4,080/8,442≈.4833; now 4,336/8,978≈.4830. No independent true-event denominator has arrived. Reporting-rate support and medians are retained as broad judgments, not newly validated measurements. I correct a quantile-boundary problem in the prior: for example, its case reporting-rate lo20 was .460, but underreporting-rate hi20 was .420 rather than 1−.460=.540. The symmetric weights and quantile convention below preserve every requested bound swap.

**Late reporting.** There is still no cohort revision triangle or event-date series, so the prior delay fractions cannot be scored. Missing October 7–8 combined-series entries are demonstrably entangled with extraction conflicts and do not identify an actual reporting-delay change. Retain the broad fast-to-slow fraction scenarios, move the cohort week forward, and update illustrative cohort sizes from 450/225 to 440/220 to match the latest reported scale. None of those sizes is an observed onset/death cohort count.

## Current dynamics and intervention assessment

Matched, non-overlapping seven-day report increments are calculated directly from the national series:

| Week ending | Cases | Deaths |
|---|---:|---:|
| September 26 | 8,067−7,672=395 | 3,901−3,699=202 |
| October 3 | 8,544−8,067=477 | 4,114−3,901=213 |
| October 10 | 8,978−8,544=434 | 4,336−4,114=222 |

Case ratios are 477/395≈**1.208** followed by 434/477≈**.910**, a rebound followed by **9.0% easing**. Death ratios are 213/202≈**1.054** and 222/213≈**1.042**, weak positive growth rather than a case-like decline. Current weekly baselines are therefore **434 cases** and **222 deaths**. The case daily log-growth approximation is ln(.910)/7≈−.0943/7≈**−.0135**; if that continued, a reporting-rate halving time would be .693/.0135≈**51 days**. Deaths give ln(1.042)/7≈.0411/7≈**.0059**, or a report doubling time about .693/.0059≈**117 days**. These hand-rounded diagnostics are unstable descriptive quantities, not transmission forecasts or biological doubling times. The report-growth ratios are the available Rt-like directional proxy; an actual Rt cannot be identified without an onset curve and timing assumptions absent here.

October 6–9 adds 8,914−8,728=**186 cases** and 4,315−4,205=**110 deaths** over three days, not all on October 9. October 10 then adds **64/21**. This supports caution about assigning meaning to daily spikes and gaps. The October 10 suspected-isolation stock is **945**, compared with **896** on October 4, but it is neither a confirmed backlog stock nor a denominator of suspected events never confirmed. It cannot identify completeness or delay fractions.

No available repository source describes current response coverage, new pharmaceutical availability/effectiveness, implementation dates, movement restrictions, access disruptions, or other intervention changes. Consequently no separately quantified new intervention effect is supported within this four-week window. Existing effects are embedded in the observed series. Declining paths allow stronger effective control and faster ascertainment of existing events; upper paths allow persistent transmission, renewed growth, or delayed recognition. This does not assert that pharmaceutical or nonpharmaceutical effects are absent; it leaves their unmeasured aggregate effects inside trajectory uncertainty without inventing efficacy or timing.

## One predictive path distribution for Numbers and turning points

Five paired case/death paths A–E have probabilities **.21,.20,.18,.20,.21**, summing .21+.20+.18+.20+.21=**1.00**. A is faster decline, B gradual decline, C approximately stable then gentle easing, D rebound/catch-up followed by easing, and E sustained growth. Weights are elicited, with broadly balanced lower and upper risks and no strong concentration on a central path. This is a deliberately coarse, transparent distribution, not a fitted mechanistic model.

| Path; weight | Cases new +1,+2,+3,+4 | Deaths new +1,+2,+3,+4 | October 11 portion, cases/deaths | Seven-day endpoint at +1, cases/deaths |
|---|---|---|---|---|
| A; .21 | 400,280,180,100 | 200,120,70,40 | 50/25 | 350/175 |
| B; .20 | 450,380,320,260 | 240,200,165,140 | 56/30 | 394/210 |
| C; .18 | 500,440,420,400 | 255,225,220,215 | 62/32 | 438/223 |
| D; .20 | 600,580,460,350 | 300,300,260,190 | 75/38 | 525/262 |
| E; .21 | 800,800,1000,1200 | 400,450,530,650 | 100/50 | 700/350 |

The eight-day bridge at unchanged weekly rates would be 434×8/7=**496 cases** and 222×8/7=1,776/7≈**253.71 deaths**. C's **500/255** is a rounded central scale. A/B permit sustained easing; D/E preserve appreciable upper risk after the preceding rebound and reporting gaps. For turning points the +1 endpoint is genuinely the last seven days: subtract the explicitly allocated October 11 counts, for example 500−62=438 and 255−32=223. The allocations approximate uniform rates but retain integer counts. They are forecast assumptions, not October 11 observations. Later endpoint counts are exactly the corresponding seven-day Numbers increments. No bridging average is mistaken for an endpoint week.

For each path, cumulative equals its metric's anchor plus the running sum of increments:

| Path | Cases cumulative +1,+2,+3,+4 | Deaths cumulative +1,+2,+3,+4 |
|---|---|---|
| A | 9,378; 9,658; 9,838; 9,938 | 4,536; 4,656; 4,726; 4,766 |
| B | 9,428; 9,808; 10,128; 10,388 | 4,576; 4,776; 4,941; 5,081 |
| C | 9,478; 9,918; 10,338; 10,738 | 4,591; 4,816; 5,036; 5,251 |
| D | 9,578; 10,158; 10,618; 10,968 | 4,636; 4,936; 5,196; 5,386 |
| E | 9,778; 10,578; 11,578; 12,778 | 4,736; 5,186; 5,716; 6,366 |

Examples: case C is 8,978+500=9,478; +440=9,918; +420=10,338; +400=10,738. Death B is 4,336+240=4,576; +200=4,776; +165=4,941; +140=5,081. These tables specify every count atom and its probability.

Use the weighted inverse CDF: the smallest value whose cumulative mass is at least p. The 19 columns correspond to p=.05,.10,.15,.20,.25,.30,.35,.40,.45,.50,.55,.60,.65,.70,.75,.80,.85,.90,.95. When A–E are ordered, cumulative weights are **.21,.41,.59,.79,1.00**: repeat their values **4,4,3,4,4** times. This supplies every interval cell for cumulative counts, +1–+3 new counts, reporting rates and their transforms, and late-report fractions. Ties are harmless. At +4 new counts the order is **A,B,D,C,E**, with cumulative weights **.21,.41,.61,.79,1.00**, so repeat values **4,4,4,3,4** times instead. Cases then sort 100,260,350,400,1200 and deaths 40,140,190,215,650. This explains why +4 marginal medians are **350/190**, while the median cumulative path C adds **400/215** in that interval. Adding marginal medians would give cases 8,978+500+440+420+350=10,688, not the correct cumulative median 10,738. At +1 every cumulative quantile is exactly its new quantile plus the anchor.

Case 90% new-interval widths are 800−400=**400**, 800−280=**520**, 1000−180=**820**, and 1200−100=**1100**. Cumulative widths are **400,920,1740,2840**. Death new widths are **200,330,460,610**, cumulative **200,530,990,1600**. Divergent trajectory persistence widens uncertainty even though later increments cover only seven days. All counts are nonnegative integers, cumulative values exceed their anchors and increase, and deaths stay below cases on every paired path.

These are nominal central quantiles of a discrete judgment distribution. Repeated bounds and conservative coverage are expected: with only five atoms some nominal intervals contain more probability than their label. There are too few observed forecast outcomes to demonstrate empirical calibration or estimate interval coverage. The prior partial count comparison supports keeping broad support, but does not establish calibration. Zero regime probabilities below mean no atom in this coarse distribution, not proof that the event is impossible.

## Turning-point classification and weight sums

Classify endpoint **new reports**, never cumulative totals, separately for each metric. Definitions are judgment thresholds chosen around the observed regimes; they are not estimated change-point parameters. They stay fixed across this issue's horizons.

For **cases**, the current regime is mild easing. Against baseline 434, continued trend is an endpoint ratio from **.75 inclusive to .95 exclusive**; plateau is **.95–1.05 inclusive**; reacceleration is **above 1.05**; peak/decline is **below .75**, with declining path support. Boundaries are 434×.75=**325.5**, ×.95=**412.3**, ×1.05=**455.7**. The 25% boundary distinguishes a substantial sustained decline from continued modest easing. A/B are decreasing throughout; D's temporary rebound does not permanently classify later endpoints as reacceleration.

For **deaths**, the current regime is weak positive report growth, approximately +4.2% per week. Define continued trend as an endpoint ratio **above 1.02 through 1.20 inclusive**; plateau as **.95–1.02 inclusive**; reacceleration **above 1.20**; peak/decline **below .95**, with sustained decline in that path. The boundaries are 222×.95=**210.9**, ×1.02=**226.44**, and ×1.20=**266.4**. The near-zero band is intentionally asymmetric (−5% to +2%): small positive movement up to 2% is treated as plateau, while the presently observed +4.2% lies in continued weak growth. These subjective thresholds keep plateau and persistence mutually exclusive instead of counting the same nearly flat deaths twice. Death A/B decrease throughout; D ends with 300→260→190, so its +4 decline is sustained. Threshold sensitivity is material, especially B's first endpoint of 210 versus the 210.9 boundary.

| Metric / horizon | A | B | C | D | E |
|---|---|---|---|---|---|
| cases +1 | continued | continued | plateau | reacceleration | reacceleration |
| cases +2 | peak_decline | continued | plateau | reacceleration | reacceleration |
| cases +3 | peak_decline | peak_decline | plateau | reacceleration | reacceleration |
| cases +4 | peak_decline | peak_decline | continued | continued | reacceleration |
| deaths +1 | peak_decline | peak_decline | plateau | continued | reacceleration |
| deaths +2 | peak_decline | peak_decline | plateau | reacceleration | reacceleration |
| deaths +3 | peak_decline | peak_decline | plateau | continued | reacceleration |
| deaths +4 | peak_decline | peak_decline | plateau | peak_decline | reacceleration |

Sum .21/.20/.18/.20/.21 in each column's assigned regime. For example, case +1 continued=.21+.20=**.41**, plateau=.18, reacceleration=.20+.21=**.41**, peak=0; any=.18+0+.41=**.59**. Death +4 peak=.21+.20+.20=**.61**, plateau=.18, reacceleration=.21; continued=0 and any=1.00. The complete vectors in horizon order are:

| Metric | Continued | Plateau | Peak_decline | Reacceleration | Any substantial change |
|---|---|---|---|---|---|
| cases | .41,.20,.00,.38 | .18,.18,.18,.00 | .00,.21,.41,.41 | .41,.41,.41,.21 | .59,.80,1.00,.62 |
| deaths | .20,.00,.20,.00 | .18,.18,.18,.18 | .41,.41,.41,.61 | .21,.41,.21,.21 | .80,1.00,.80,1.00 |

These are endpoint probabilities, so neither any-change nor individual regime probabilities must be monotone. The definitions concern net endpoint change: a rebound that returns to the plateau band would be plateau regardless of its intervening maximum. Regime thresholds differ from the prior because the observed metric-specific current regimes differ, limiting direct comparison of raw regime probabilities between issues.

## Permanent underreporting: one rate distribution and its transforms

The estimand is eventual confirmed reports divided by true onset events or true deaths up to October 10. Events whose reports will arrive later remain in the eventually reported numerator. Do not infer that 8,978 or 4,336 already includes all those eventual reports.

The observed cumulative confirmed death/case ratio is 4,336/8,978≈**.48296**: .48×8,978=4,309.44, leaving 26.56; 26.56/8,978≈.00296. This is not a resolved-cohort CFR. Pending deaths among recent cases and unequal report timing make any direct inversion into completeness invalid. There is no repository expected-CFR estimate, community-death proportion, DRC contact-follow-up denominator, suspected-never-confirmed cohort, current care-seeking/access measure, or true-case denominator. Thus the available triangulation is limited to this ratio, persistent report volume, and a non-identifying suspected stock; no quantitative access or community-mortality claim is made.

Retain the following broad rate judgments. Greater eventual death ascertainment is a weak visibility prior rather than a measured fact. The two metrics' rate atoms are paired in the same rank, while this ascertainment draw can be independent of trajectory/delay A–E. Rates are stable throughout the forecast window; a different true-event trajectory accommodates each rate without multiplying reported-count predictions.

| Ascertainment rank; weight | Cases reporting_rate | Deaths reporting_rate |
|---|---:|---:|
| 1; .21 | .300 | .450 |
| 2; .20 | .460 | .600 |
| 3; .18 | .580 | .700 |
| 4; .20 | .690 | .800 |
| 5; .21 | .840 | .900 |

Each metric has ONE rate distribution. Define underreporting_rate=1−r and underreporting_factor=1/r before taking quantiles. Sorted transformed atoms are:

| Metric | Underreporting-rate atoms, increasing | Factor atoms, increasing, rounded to two decimals |
|---|---|---|
| cases | .160,.310,.420,.540,.700 | 1.19,1.45,1.72,2.17,3.33 |
| deaths | .100,.200,.300,.400,.550 | 1.11,1.25,1.43,1.67,2.22 |

Hand reciprocal calculations are 1/.84≈1.1905, 1/.69≈1.4493, 1/.58≈1.7241, 1/.46≈2.1739, 1/.30≈3.3333; and 1/.90≈1.1111, 1/.80=1.25, 1/.70≈1.4286, 1/.60≈1.6667, 1/.45≈2.2222. All these rows use the 4,4,3,4,4 quantile repetition. Symmetric weights and no requested probability exactly on a CDF jump ensure exact bound reversal before displayed rounding: case underreporting lo20=1−reporting hi20=1−.690=.310; hi20=1−reporting lo20=1−.460=.540. Medians are .580/.700 reported, .420/.300 never reported, and factors 1.72/1.43.

For plausibility, the crude ascertainment-adjusted cumulative ratio at central rates is .48296×.580/.700≈**.4002**. Paired extremes give .48296×.300/.450≈**.3220** and .48296×.840/.900≈**.4508**. These are sensitivity calculations, not a current-outbreak true CFR estimate, because pending events remain unresolved. C's forecast weekly reported death/case ratios are 255/500=.510, 225/440≈.511, 220/420≈.524, and 215/400=.5375. Their increase is consistent with deaths easing more slowly than cases. At central relative ascertainment, .510×.580/.700≈.423 and .5375×.580/.700≈.445; no implausible ratio is forced by the rate judgments, and no same-week ratio is interpreted as a cohort fatality probability.

## Recoverable recent-week delay

The cohort comprises events dated October 5–11 that will eventually be confirmed. Missing counts after October 10 create observation truncation but do not measure onset-to-report delay. No delay histogram, event-date curve, revision triangle, or confirmed backlog stock is available. Use the following elicited fast-to-slow distribution, preserving uncertainty from the prior. C allows half of eventual case reports and .40 of eventual death reports to be outstanding at week end. A/B represent faster catch-up; D/E retain a prolonged tail. Deaths have modestly faster central reporting as an uncertain visibility assumption, not an observed fact. Extraction gaps are not used to manufacture a measured delay estimate.

Use the same A–E probabilities as Numbers. U is unreported at the cohort's week end; L1–L4 are incremental arrival fractions; S1–S4 are residual fractions.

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

On every row, S1=U−L1; S2=S1−L2; S3=S2−L3; S4=S3−L4. Case C gives .500−.280=.220; −.120=.100; −.060=.040; −.020=.020. Death C gives .400−.220=.180; −.100=.080; −.045=.035; −.020=.015. Equivalently, C case U=.280+.120+.060+.020+.020=.500; C death U=.220+.100+.045+.020+.015=.400. The same identities are directly verifiable in each row of the table. All S values decrease with horizon and never exceed U. All columns are ordered A–E, with some ties, so the ordinary 4,4,3,4,4 quantile rule produces every CSV fraction. Medians happen to obey the identities exactly because their rank stays C; the construction only requires identities on paths. S4 represents reports arriving after four weeks, not permanent underreporting.

To exhibit compatibility with Numbers, take illustrative eventual confirmed cohort totals of **440 cases and 220 deaths** on each path, close to 434/222 observed weekly reports. Multiplying these sizes by L gives expected report allocations within the forecast increments:

| Path | Case allocations +1,+2,+3,+4 | Death allocations +1,+2,+3,+4 |
|---|---|---|
| A | 52.8,22,8.8,2.2 | 22,7.7,2.2,.88 |
| B | 88,39.6,15.4,6.6 | 33,13.2,5.5,2.2 |
| C | 123.2,52.8,26.4,8.8 | 48.4,22,9.9,4.4 |
| D | 132,70.4,39.6,22 | 55,30.8,17.6,8.8 |
| E | 132,88,52.8,35.2 | 55,39.6,26.4,15.4 |

For example, 440×.280=123.2 and 220×.220=48.4. Fractional allocations are expectations, not fractional persons. All +1 allocations fit even within the seven-day endpoints 350–700 cases/175–350 deaths, so October 11's separate bridge portion is not needed to contain them. All later allocations fit within their same-path reported increments. The remainder comes from other event cohorts. These cohort reports are included once in Numbers, never added on top of the forecast. The construction establishes compatibility, not an identified decomposition of national reports.

If this cohort shares the present ascertainment distribution, its true-event share reported by +k is r(1−S_k), while its permanently missing share is 1−r. At central rates this is:

| Metric | At week end | By +1 | By +2 | By +3 | By +4 | Eventually |
|---|---:|---:|---:|---:|---:|---:|
| cases | .580×.500=.2900 | .580×.780=.4524 | .580×.900=.5220 | .580×.960=.5568 | .580×.980=.5684 | .5800 |
| deaths | .700×.600=.4200 | .700×.820=.5740 | .700×.920=.6440 | .700×.965=.6755 | .700×.985=.6895 | .7000 |

These central scenario products are illustrative, not necessarily quantiles of the product distribution. They rise toward, and remain below, eventual ascertainment. For every combination of rate and delay scenarios, (1−r)+rS_k is the still-missing share of true events, partitioning permanent and recoverable missingness without overlap. This also explains why a recent report dip need not imply the same reduction in current onset incidence.

## Spillover marginals and a joint dependence construction

Uganda's July 28 aggregate records **20 confirmed cases, 2 deaths, 15 imported and 5 local cases, 18 recoveries, and zero active contacts under follow-up**. Its case series increases by one on **June 21**, reaching 20, and records no further additions through July 28. These files establish importation and local-transmission precedent in this outbreak and historical containment context, not current absence of cases or present control performance. They do not identify the origin of every prior import.

No current DRC subnational hotspot map, distance of active transmission to borders, movement volumes, or contemporary neighbour preparedness data is mounted. Border-specific exposure therefore cannot be measured. Uganda receives the highest probability because of its documented precedent. The relative ordering among other neighbours is a weak general geographic/connectivity judgment: South Sudan/Rwanda/Burundi above CAR/Republic of the Congo/Tanzania and then Angola/Zambia. It is not a claim of an observed active hotspot near any particular border. Unobserved mobility and surveillance performance could substantially reorder these risks.

`imported_case` follows the requested broad definition: at least one new officially confirmed BDBV case of **any origin** after cutoff by the horizon. `local_transmission` requires at least one case acquired within that country and newly officially confirmed in the same reporting window, hence its event is contained in the first. Acquisition may precede the cutoff; the new official confirmation must follow it. Previously confirmed cases do not satisfy a new-window event. The elicited marginal probabilities, carried forward on the new dates for the reasons given in the prior comparison, are:

| Neighbour | Imported +1,+2,+3,+4 | Local +1,+2,+3,+4 |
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

This table specifies all 72 individual-neighbour CSV probabilities; values are judgments rather than fitted hazards. The same national scenario influences all borders through conditional multipliers A–E of **.80,.90,1.00,1.10,1.20**. Their weighted mean is .21×.80+.20×.90+.18×1+.20×1.10+.21×1.20 = .168+.180+.180+.220+.252=**1.000**. Thus the table is exactly the weighted marginal of conditional probabilities m_s×p. Lower paths reduce source pressure, higher paths raise it. The multipliers are deliberately damped relative to count differences because report timing is not identical to transmission pressure, and near-border incidence is unobserved. A delayed report is not treated as a newly infectious event. Stable ascertainment also avoids an independent underreporting multiplier on spillover.

For dependence, conditional on each national path use a **50:50 mixture** of a nested common-shock construction and a disjoint-destination construction. In the first, one shared uniform draw gives each destination an event below its probability threshold, so ANY=max p. In the second, assign each destination a fixed disjoint interval sized to its +4 imported probability and nest its earlier and local events inside it, so ANY=sum p. Even on the highest multiplier, the total +4 imported interval length is .724×1.20=**.8688<1**, so the construction is feasible simultaneously over horizons and both event types. This midpoint between the dependence bounds acknowledges shared source pressure and distinct destination opportunities; it is not an independence assumption or a measured correlation.

The marginal ANY formula is therefore (max+sum)/2; the mean multiplier of one preserves it. Manual totals and calculations are:

| Event | +1 sum; max; ANY | +2 sum; max; ANY | +3 sum; max; ANY | +4 sum; max; ANY |
|---|---|---|---|---|
| imported | .186; .080; .133 | .372; .160; .266 | .548; .230; .389 | .724; .300; .512 |
| local | .043; .020; .0315→.032 | .104; .050; .077 | .174; .080; .127 | .252; .110; .181 |

For example imported +1 sum=.006+.015+.012+.010+.020+.025+.010+.080+.008=.186, giving (.186+.080)/2=.133. Imported +4 sum=.024+.060+.048+.040+.080+.100+.040+.300+.032=.724, giving (.724+.300)/2=.512. Local +4 sum=.008+.020+.015+.012+.028+.035+.014+.110+.010=.252, giving (.252+.110)/2=.181. The other columns use the same displayed sums. All marginal and conditional probabilities increase with horizon; local is no larger than imported; all ANY probabilities lie between the largest marginal and the sum, also below one. Three-decimal rounding preserves these checks.

## Cross-deliverable reconciliation and manual audit

1. **Numbers ↔ turning points:** the five paired count paths and their exact weights generate both artifacts. Classify seven-day endpoint reports on each path, including the separate first-bridge day, and sum weights. Do not classify the cumulative curve or just the median. The +4 rank crossing demonstrates why cumulative quantiles cannot generally be sums of marginal increment quantiles.
2. **Numbers ↔ permanent underreporting:** Numbers remain reported confirmed counts. Eventual ascertainment is stable by assumption, with uncertainty in its level. No factor is applied to observed anchors or future reported increments. Deaths have their own observed trend and generally greater eventual reporting; the reported death/case relationship and sensitivity calculations are compatible with that difference and outcome lag.
3. **Delay ↔ permanent underreporting:** the delay distribution conditions on eventual confirmation. Never-confirmed events belong only to 1−r. The formulas r(1−S_k) and (1−r)+rS_k partition true events; displayed central products remain plausible and bounded by eventual ascertainment.
4. **Delay ↔ Numbers:** all illustrated late-arrival allocations fit inside the same-path count increments, including the narrower +1 endpoint week. Reporting catch-up is already inside the Numbers distribution. The observed case easing is not treated as a measured onset decline, and extraction blanks are not zero reports.
5. **Spillover ↔ all others:** one anchor and one national path draw supply source pressure. Current national easing does not imply that an unobserved border hotspot has ended. Uganda precedent is retained; all other border rankings remain judgments. Conditional pressure multipliers preserve the same path uncertainty without equating delayed confirmations with new transmission or double-counting permanent underreporting.

The manual schema and numerical audit covers **16 Numbers rows**, **40 turning-point rows**, **80 spillover rows**, **6 underreporting rows**, and **18 late-report rows**. These are respectively 2×2×4, 2×5×4, (9+1)×2×4, 2×3, and 2×(1+4+4). Headers use the requested spelling and order. Forecast/anchor dates and the four horizon/date/offset pairs agree everywhere they occur. Late-report horizon 0 uses October 11, while its positive horizon dates match the other outputs; underreporting correctly omits horizon and offset columns.

All 19-column intervals are ordered by the stated weighted quantile rule. Counts are nonnegative integers; cumulative paths and quantiles never decrease and exceed the anchors; every +1 cumulative quantile equals anchor plus its corresponding increment quantile. Each turning-point row set satisfies continued+any=1 and any=plateau+peak_decline+reacceleration. Spillover is cumulative, satisfies local≤imported and the union bounds, and uses exactly the nine neighbours plus the aggregate. Underreporting complements/reciprocals reverse every interval bound correctly to displayed precision. Delay identities hold on every scenario and residual quantiles decrease with horizon and stay below U.

The five artifacts are mutually coherent under the explicit scenario model. Evidence remains weakest for underreporting, delays, and border risks; empirical calibration is unverified, and coherence does not remove those identification limits.

Outputs:

- `forecasts/all/numbers/2026-10-13.csv`
- `forecasts/all/turning_points/2026-10-13.csv`
- `forecasts/all/spread/2026-10-13.csv`
- `forecasts/all/underreporting/2026-10-13.csv`
- `forecasts/all/future_underreporting/2026-10-13.csv`
