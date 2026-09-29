# DRC combined forecast, 2026-09-29

## Scope, sources, and frozen frame

Population-level forecasts of reported confirmed counts, endpoint regimes, neighbour reports, permanent missingness, and recoverable reporting delay. All arithmetic below was performed by hand; tools only listed/read files and wrote literal artifacts. No internet, executable calculation, or operational biological or clinical material was used.

The runtime contract supplies forecast_date **2026-09-29** and information cutoff **2026-09-29T08:48:40Z**. The evidence inventory contains only processed numerical surveillance files, metadata, and an outdated-report index; it contains no current geographical or intervention narrative. Inputs actually read and reused across the five deliverables:

- `data/processed/DRC_numerical_data_daily.csv`: authoritative national confirmed counts, plus aggregate surveillance context.
- `data/processed/DRC_numerical_data_daily_metadata.json`: provenance and latest-date/conflict fields. Its top-level checked_at is older than its September latest-date fields; use the frozen runtime contract and actual series endpoint, not that inconsistent ingestion timestamp. The long metadata display was truncated; no inference relies on its omitted middle portion.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`: latest available Uganda series and aggregate snapshot, ending 2026-07-28.
- `reasoning/2026-09-22_all-forecast.md`: latest prior reasoning found.
- All five `prior_forecasts/all/{numbers,turning_points,spread,underreporting,future_underreporting}/2026-09-22.csv` files: actual prior forecasts, read in full.

There is no newer DRC observation than **2026-09-26**, when both confirmed columns are populated: **8,067 cases and 3,901 deaths**. These are the anchors, separately retained. September 16 has a missing death value, not a zero. No information dated after the cutoff was used. The snapshot has no row-level publication timestamps: eligibility relies on the contract's frozen pre-issue repository, not independent publication-time verification.

The metadata's visible conflict records identify alternative August 8 inputs of 4,209 cases/1,916 deaths versus the reference series' 4,294/1,960, and an August 25 alternative of 2,755 deaths versus the reference's 2,744. The processed series values are retained throughout; those conflicts are not silently blended into it. No competing September 26 confirmed total was present in the evidence read.

| Horizon | Sunday horizon_date / horizon_week_ending | days_from_anchor |
|---|---|---:|
| +1 | 2026-10-04 | 8 |
| +2 | 2026-10-11 | 15 |
| +3 | 2026-10-18 | 22 |
| +4 | 2026-10-25 | 29 |

The latest Sunday on/before issue date is **2026-09-27**. The delay cohort is September 21–27 inclusive; horizon 0 describes its status at the end of September 27, even though the last observed count is September 26. The +1 count interval is September 27–October 4 inclusive (8 days). The +1 delay-arrival interval is September 28–October 4 (7 days), a subset of that bridge. Spillover starts strictly after the issue cutoff, not at the anchor or at the start of the count bridge; its first exposure window is approximately five days.

Only DRC receives country-level forecasts. The nine neighbours are **Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, Zambia**. Uganda is a destination even though it has had cases before. Kenya is excluded because it is not a DRC land-border neighbour. All files are newly named 2026-09-29.csv; no same-date output existed, so no version suffix was needed.

## What changed since the prior forecast

Numbers: the prior anchor was September 19, 7,672 cases/3,699 deaths. New observations through September 26 add **8,067 - 7,672 = 395 cases** and **3,901 - 3,699 = 202 deaths**, over seven of the prior +1 bridge's eight days. The prior September 27 medians were 560 new cases/255 deaths and 8,232/3,954 cumulative. That endpoint is not observed: formal forecast error, coverage, or a proper score cannot yet be computed. A constant-rate partial-window benchmark would predict 560 x 7/8 = 490 cases and 255 x 7/8 = 223.125 deaths by September 26; observations are 95 and 21.125 below those benchmarks. Reaching the prior endpoint medians would require another 8,232 - 8,067 = 165 cases and 3,954 - 3,901 = 53 deaths on September 27. These are diagnostic differences, not imputed observations. At the common October 4 endpoint the new median is 8,467/4,101, versus the prior 8,782/4,209, reductions of 315/108.

Turning points: the newer complete seven-day comparison supports a declining reported regime for both metrics more clearly than the prior short late-week dip. Prior regime probabilities were not derived from explicit count paths and referred in places to cumulative growth; that is corrected with the path classification below. Prior +1 outcomes remain unscorable without September 27. New data inform an update, not a claim of successful retrospective calibration.

Spillover: no new neighbour observations after the prior issue are present. Uganda's endpoint remains July 28; its absence of later rows cannot establish zero September cases. The prior DRC;Uganda source set and inclusion of Kenya are replaced with the requested DRC-only source and correct DRC neighbour set. Thus its prior four-week ANY probabilities, 0.592/0.249, are not directly comparable with the new 0.512/0.181: the windows, destinations, source definition, and dependence assumption changed. Their outcomes cannot be scored from this snapshot.

Underreporting: no independent true-case/death denominator or ascertainment audit has arrived. The prior DRC median reporting rates 0.580/0.700 and broad outer endpoints are retained as judgments, not as newly measured estimates. All 19 percentile columns now come from explicit distributions and transforms.

Late reporting: no onset-to-report or death-to-report revision triangle is available to assess the prior cohort. The prior four-week residual medians of 0.470/0.390 were justified partly by comparison with permanent underreporting. That comparison has no mathematical basis because the denominators differ. The new delay scenarios instead put most recoverable reports within four weeks, with a slower-delay tail. This is a methodological correction, not evidence of observed improvement in delay. The prior practice of summing marginal count quantiles and combining unrelated delay endpoints is also replaced by actual joint paths.

## Current dynamics and supported response assumptions

All observed counts here come from the DRC reference series. Sunday increments for cases were 6,686 - 6,100 = **586** (August 30–September 6), 7,258 - 6,686 = **572** (September 6–13), and 7,733 - 7,258 = **475** (September 13–20). Death increments were 3,226 - 2,950 = **276**, 3,510 - 3,226 = **284**, and 3,732 - 3,510 = **222**. The final Sunday is missing, so use complete matched Saturday windows for the current baseline:

| Seven-day endpoint | Cases: cumulative subtraction | Deaths: cumulative subtraction |
|---|---|---|
| September 12 | 7,200 - 6,604 = 596 | 3,475 - 3,175 = 300 |
| September 19 | 7,672 - 7,200 = 472 | 3,699 - 3,475 = 224 |
| September 26 | 8,067 - 7,672 = 395 | 3,901 - 3,699 = 202 |

Cases: 472/596 is approximately 0.792 and 395/472 approximately 0.837, successive declines of 20.8% and 16.3%. Deaths: 224/300 is approximately 0.747 and 202/224 approximately 0.902, declines of 25.3% and 9.8%. Current daily report averages are 395/7 = **56.43 cases** and 202/7 = **28.86 deaths**. These weekly report ratios are transmission-direction proxies, not estimates of biological Rt: no generation-time distribution or onset curve is provided. Ratios below one imply no positive doubling time. A constant-ratio halving diagnostic gives about four weeks for cases (0.84 x 0.84 x 0.84 x 0.84 is approximately 0.50) and seven for deaths (0.90 to the seventh is approximately 0.48), with substantial reporting confounding.

September 26 alone adds 8,067 - 7,989 = **78 cases** and 3,901 - 3,852 = **49 deaths**, after September 25 adds **43/19**. This unevenness supports catch-up uncertainty, not an automatic interpretation of every fluctuation as transmission. The suspected-in-isolation stock falls from **923 on September 12** to **886 on September 19** to **773 on September 26**, but this is not a denominator of true disease, a cohort of unreported confirmations, or a cumulative count of untested people. The old investigation field is not interpretable as current backfill. No testing capacity or backlog size is inferred from it.

No repository evidence identifies current pharmaceutical coverage, effectiveness, rollout timing, or a new response change. No additional pharmaceutical effect is imposed during these four weeks. Any ongoing pharmaceutical or nonpharmaceutical effect already contributing to observed decline remains embedded in the baseline. Scenario A allows stronger transmission reduction and faster reporting; E allows renewed spread or delayed recognition; neither is attributed to a documented intervention. Reporting improvement here means timeliness, with eventual ascertainment held stable. Response continuation, improvement, and disruption are uncertainty assumptions, not verified programme events.

## Joint reported-number distribution and all quantiles

Use five explicit paired case/death paths, with weights **A=0.21, B=0.21, C=0.16, D=0.21, E=0.21**. Their sum is 0.84 + 0.16 = 1.00. Equal weights on the four alternative trajectories keep recovery and rebound uncertainty visible; C is the middle trajectory, not the most likely single scenario. These weights and integer path counts are elicited judgments constrained by the observed decline and reporting variation. They are not fitted parameters. A represents rapid decline with fast reporting, B continued decline, C a moderate decline then near-stability, D a temporary catch-up/rebound followed by decline, and E sustained rebound with slower recognition.

Each row lists +1,+2,+3,+4 increments. +1 is eight days; later entries are seven days. Cases and deaths are jointly paired by scenario; every path retains fewer cumulative confirmed deaths than cases.

| Path | Weight | Case new counts | Death new counts |
|---|---:|---|---|
| A | 0.21 | 240,120,80,40 | 120,70,40,20 |
| B | 0.21 | 320,240,180,140 | 160,120,90,70 |
| C | 0.16 | 400,350,350,330 | 200,175,170,160 |
| D | 0.21 | 560,500,360,250 | 280,260,210,140 |
| E | 0.21 | 480,550,650,800 | 240,240,300,380 |

For scale, stable extrapolation of the current reported weekly baseline over the bridge would be 395 x 8/7 = 451.43 cases and 202 x 8/7 = 230.86 deaths. C's 400/200 bridges discount those by approximately 11%/13%, allowing continued decline; D/E allow a catch-up or rebound. The later 350 case and 175 death levels are approximately 0.89/0.87 of the current weekly baseline. Case/death alternatives progressively separate as future direction becomes less certain.

Cumulative = anchor + the running sum **on each path**. The complete hand additions, enabling reconstruction of every cumulative cell, are:

| Path | Case running sums | Case cumulatives (add 8,067) | Death running sums | Death cumulatives (add 3,901) |
|---|---|---|---|---|
| A | 240,360,440,480 | 8307,8427,8507,8547 | 120,190,230,250 | 4021,4091,4131,4151 |
| B | 320,560,740,880 | 8387,8627,8807,8947 | 160,280,370,440 | 4061,4181,4271,4341 |
| C | 400,750,1100,1430 | 8467,8817,9167,9497 | 200,375,545,705 | 4101,4276,4446,4606 |
| D | 560,1060,1420,1670 | 8627,9127,9487,9737 | 280,540,750,890 | 4181,4441,4651,4791 |
| E | 480,1030,1680,2480 | 8547,9097,9747,10547 | 240,480,780,1160 | 4141,4381,4681,5061 |

Use the left inverse CDF: Q(p) is the smallest value with cumulative weight at least p. The CSV columns correspond to **p = .05,.10,.15,.20,.25,.30,.35,.40,.45,.50,.55,.60,.65,.70,.75,.80,.85,.90,.95**. This is the exact lo90-to-hi90 order requested, with the median between .45 and .55.

Whenever C is the middle ordered value, the ordered weights are .21,.21,.16,.21,.21, with cumulative weights .21,.42,.58,.79,1.00. Thus repeat the five sorted values **4,4,3,4,4 times** across the 19 columns. This rule supplies every number, underreporting and delay quantile except the two +4 new-count rows. At +4 new counts, order is A,B,D,C,E with cumulative weights .21,.42,.63,.79,1.00, so repeat values **4,4,4,3,4 times**. At earlier horizons D/E can swap but have equal weights, so the ordinary rule still holds. Tied delay values simply merge probability mass.

For explicit sorting checks: case +1 new values are 240,320,400,480,560; +2 120,240,350,500,550; +3 80,180,350,360,650; +4 40,140,250,330,800. Death +1 is 120,160,200,240,280; +2 70,120,175,240,260; +3 40,90,170,210,300; +4 20,70,140,160,380. The cumulative table is sorted separately at each horizon.

Quantiles do not generally add: case +2 upper increment sum would be 560 + 550 = 1,110, but the actual upper cumulative increment is 1,060 because those maxima belong to different paths. Likewise marginal case medians sum to 400 + 350 + 350 + 250 = 1,350, while the +4 cumulative median increment is 1,430. At +1, by contrast, every cumulative quantile equals its new quantile plus the anchor.

The case 90% new-count widths are 560-240=320, 550-120=430, 650-80=570, 800-40=760. Cumulative widths are 320,700,1240,2000. Death widths are 160,190,260,360 for new and 160,350,550,910 for cumulative. Persistent trajectory uncertainty makes cumulative bands widen faster than weekly bands; individual quantiles of cumulative counts never decrease.

Calibration limitation: these are coarse, discrete expert predictive distributions. Historical report variation and the prior partial-window overprediction guide their locations and widths; there are insufficient matured outcomes to establish empirical coverage. In particular, several central intervals coincide, and the nominal 90% interval spans all five atoms (100% of this finite distribution). This is conservative discrete coverage within the stated model, not demonstrated 90% real-world calibration. No unsupported claim of fitted or validated calibration is made. Unmodelled tails remain a material limitation of this hand-calculated forecast.

## Turning points from those same paths

Classify endpoint **new reported rates**, separately for each metric, against current seven-day baselines **395 cases** and **202 deaths**. For +1 use new x 7/8 to remove the extra bridge day; assume a constant report rate within that bridge for this endpoint proxy, since daily future profiles are unidentified. Later horizons use their actual seven-day new counts. This does not classify cumulative totals or the maximum reached earlier on a path.

The current regime is moderate decline. Define endpoint ratio r against the metric's current baseline: **peak_decline if r<0.60**, **continued_trend if 0.60<=r<0.90**, **plateau if 0.90<=r<=1.10**, **reacceleration if r>1.10**. These are judgment thresholds: substantial renewed decline means more than 40% below the current weekly rate; continuation means a moderately lower endpoint; plateau means within 10% of now. The continued category is an endpoint band, not a claim that a fixed weekly decay parameter persists indefinitely. The low paths that enter peak_decline also decline along their trajectories, satisfying the sustained-decline interpretation. An up-then-down path ending near now is plateau.

Case boundaries are 395 x .60 = 237, x .90 = 355.5, x 1.10 = 434.5; death boundaries are 121.2,181.8,222.2. The +1 equivalent weekly rates A,B,C,D,E are cases **210,280,350,490,420**, deaths **105,140,175,245,210**. For example, case A's 210/395 is about .532, while C's 350/395 is .886. Death C's 175/202 is .866. These classify A as peak, B/C as continued, D as reacceleration and E as plateau.

| Metric/horizon | A | B | C | D | E |
|---|---|---|---|---|---|
| cases +1 | peak | continued | continued | reacceleration | plateau |
| cases +2 | peak | continued | continued | reacceleration | reacceleration |
| cases +3 | peak | peak | continued | plateau | reacceleration |
| cases +4 | peak | peak | continued | continued | reacceleration |
| deaths +1 | peak | continued | continued | reacceleration | plateau |
| deaths +2 | peak | peak | continued | reacceleration | reacceleration |
| deaths +3 | peak | peak | continued | plateau | reacceleration |
| deaths +4 | peak | peak | continued | continued | reacceleration |

Sum the listed path weights, never just classify the median. Cases +1 continued=.21+.16=.37; plateau=peak=reacceleration=.21; any=.21+.21+.21=.63. At +2 reacceleration=.21+.21=.42, peak=.21, plateau=0, continued=.37, any=.63. At +3 continued=.16, plateau=.21, peak=.42, rebound=.21, any=.84. At +4 continued=.16+.21=.37, plateau=0, peak=.42, rebound=.21, any=.63. Deaths have the same totals except +2: B's 120 lies below 121.2, so peak=.42, continued=.16, rebound=.42, plateau=0, any=.84. These arithmetic sums generate all 40 probability rows. Zero plateau entries reflect coarse scenario support, not certainty that a real plateau is impossible. Nonmonotonic any-change probabilities reflect endpoint transitions, particularly D returning from rebound to plateau/continued decline.

## Permanent underreporting and the reported death-to-case relationship

Reporting_rate means eventual confirmation divided by true onset/death events up to the anchor. Pending reports are counted in eventual confirmation. Current cumulative reported deaths/cases = 3,901/8,067 approximately **0.484**; 8,067 x .484 = 3,904.428, so the ratio is slightly below .484. It is neither a resolved-cohort CFR nor an estimate of eventual mortality. Recent deaths can refer to earlier cases, and recent cases can have unresolved outcomes.

Use one five-atom reporting-rate distribution per metric, with weights .21,.21,.16,.21,.21 in ascending-rate order. Values are cases **.300,.460,.580,.690,.840**, deaths **.450,.600,.700,.800,.900**. Pair ascending ranks across the metrics, so death ascertainment is higher throughout; this is a severity/visibility judgment, with broad uncertainty, not a measured fact. Reporting-rate rank is independent of the incidence/delay scenario label. It is fixed over the forecast window; there is no systematic increase in eventual ascertainment and no multiplication of the reported Numbers forecast by an undercount factor.

Independent expected CFR, resolved-cohort CFR, community-death share, DRC contact-follow-up completeness, suspected cases never confirmed, and care-seeking/access denominators cannot be assessed from the available files. A high observed death-to-case ratio is compatible with differential ascertainment and outcome/reporting lag, but cannot identify their magnitudes. As a general sensitivity judgment, a true cumulative death-to-case ratio of roughly .3–.5 would be plausible for this uncertainty exercise; it is not a current-outbreak published measurement. With median reporting rates, the adjusted ratio is .484 x .580/.700 approximately **.401**. Across paired ascertainment extremes it is .484 x .300/.450 approximately .323 through .484 x .840/.900 approximately .452. Unresolved outcomes can subsequently change these ratios. This compatibility check supports broad differential ascertainment, not a numerical CFR-based estimator.

Transform each rate atom: missing=1-rate, factor=1/rate. Sorted transformed atoms, with the same symmetric weights, are:

| Metric | reporting_rate, ascending | underreporting_rate, ascending | underreporting_factor, ascending (rounded) |
|---|---|---|---|
| cases | .300,.460,.580,.690,.840 | .160,.310,.420,.540,.700 | 1.19,1.45,1.72,2.17,3.33 |
| deaths | .450,.600,.700,.800,.900 | .100,.200,.300,.400,.550 | 1.11,1.25,1.43,1.67,2.22 |

All reciprocal arithmetic: 1/.840=1.1905, 1/.690=1.4493, 1/.580=1.7241, 1/.460=2.1739, 1/.300=3.3333; 1/.900=1.1111, 1/.800=1.25, 1/.700=1.4286, 1/.600=1.6667, 1/.450=2.2222. Reverse rate ranks before taking complements/reciprocals. For example case lo90 missing=1-.840=.160 and hi90 factor=1/.300=3.33; median missing=.420 and factor=1.72. Repeat each sorted row 4,4,3,4,4 times as specified above. Rounding is applied only to the displayed transform. These six rows are therefore coherent at every requested percentile.

Count path C has new death/case ratios 200/400=.50,175/350=.50,170/350 approximately .486,160/330 approximately .485. The final marginal medians 140/250=.56 involve path D and should not be mistaken for C's trajectory. A lagged reported ratio around .5 is compatible with median ascertainment .70/.58 approximately 1.21 and the adjusted cumulative ratio near .40. The paired paths allow death declines to lag case declines. No fixed weekly CFR is imposed.

## Recent-week recoverable delay, with exact scenario accounting

The cohort consists only of September 21–27 onset cases/deaths that will eventually be confirmed. No onset/death dates, revision triangle, report-delay histogram, or confirmed backlog size is available. The last observed report is one day before the cohort ends, not proof that every cohort member is unreported. High-level surveillance cadence and uneven daily increments support a mixture of fast catch-up and slower backlog; the exact shares below are explicitly judgmental. Deaths are assigned somewhat faster recognition than cases because severe events may be more visible; the data do not directly establish that ordering.

Delay paths share A–E weights and labels with Numbers: more persistent recognition delay accompanies the higher-risk alternatives. U is unreported at September 27; L1–L4 are incremental later arrivals; S1–S4 are residuals. The complete paths below generate all 18 CSV rows by the ordinary 4,4,3,4,4 quantile rule; all listed quantities are ordered A through E, allowing ties.

| Metric/path | U | L1 | L2 | L3 | L4 | S1 | S2 | S3 | S4 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| cases A | .200 | .120 | .050 | .020 | .005 | .080 | .030 | .010 | .005 |
| cases B | .350 | .200 | .090 | .035 | .015 | .150 | .060 | .025 | .010 |
| cases C | .500 | .280 | .120 | .060 | .020 | .220 | .100 | .040 | .020 |
| cases D | .650 | .300 | .160 | .090 | .050 | .350 | .190 | .100 | .050 |
| cases E | .800 | .300 | .200 | .120 | .080 | .500 | .300 | .180 | .100 |
| deaths A | .150 | .100 | .035 | .010 | .004 | .050 | .015 | .005 | .001 |
| deaths B | .250 | .150 | .060 | .025 | .010 | .100 | .040 | .015 | .005 |
| deaths C | .400 | .220 | .100 | .045 | .020 | .180 | .080 | .035 | .015 |
| deaths D | .550 | .250 | .140 | .080 | .040 | .300 | .160 | .080 | .040 |
| deaths E | .700 | .250 | .180 | .120 | .070 | .450 | .270 | .150 | .080 |

Every row is constructed by S1=U-L1, S2=S1-L2, S3=S2-L3, S4=S3-L4. Examples: case D .650-.300=.350; -.160=.190; -.090=.100; -.050=.050. Death C .400-.220=.180; -.100=.080; -.045=.035; -.020=.015. The full sums are cases .200=.120+.050+.020+.005+.005; .350=.200+.090+.035+.015+.010; .500=.280+.120+.060+.020+.020; .650=.300+.160+.090+.050+.050; .800=.300+.200+.120+.080+.100. Deaths .150=.100+.035+.010+.004+.001; .250=.150+.060+.025+.010+.005; .400=.220+.100+.045+.020+.015; .550=.250+.140+.080+.040+.040; .700=.250+.180+.120+.070+.080. Residuals after +4 arrive later; they never become permanent missingness in this construction.

The identities happen to hold for medians and matching percentiles here because the delay atoms are comonotone. This is a property of these scenarios, not a general quantile-addition rule. Still-unreported is non-increasing at every percentile and never exceeds U; every fraction lies in [0,1].

For the count link, use illustrative eventual cohort sizes of 400 confirmed cases and 200 confirmed deaths at the median, consistent in scale with the observed weekly reports; these are latent accounting assumptions, not observed onset totals. C's later reports are 400 x (.28,.12,.06,.02) = **112,48,24,8 cases** and 200 x (.22,.10,.045,.02) = **44,20,9,4 deaths**. These are already inside C's count totals. Subtracting gives other-cohort/other-day reports of **288,302,326,322 cases** and **156,155,161,156 deaths**. The +1 remainder also contains September 27 reports, which are in the count bridge but outside the late-arrival week.

For a feasibility check using the same cohort scales on each alternative, case later-report vectors A=(48,20,8,2), B=(80,36,14,6), D=(120,64,36,20), E=(120,80,48,32) are all below their corresponding Numbers increments. Death expected contributions A=(20,7,2,.8), B=(30,12,5,2), D=(50,28,16,8), E=(50,36,24,14) likewise fit. Fractional .8 is an expected cohort allocation, not a fractional reported person; integer allocations of zero or one are feasible without changing the integer count totals. Cohort sizes are not identified, so this establishes consistency rather than a uniquely estimated decomposition. Recoverable delay is not added to Numbers a second time.

## Spillover judgments and dependence arithmetic

The Uganda aggregate snapshot records **20 confirmed cases, 2 deaths, 15 imported cases, 5 local cases, 18 recoveries, and zero active contacts under follow-up** on July 28. Its case series last increases by **1 on June 21**, then has zero increments through July 28. This establishes past imported and local reporting in this outbreak; it does not identify the source of every import, establish current containment, or supply September surveillance sensitivity. The 15/5 split and completed/zero-active follow-up context support Uganda having both credible recurrence risk and evidence of earlier containment capacity.

No current DRC subnational incidence, hotspot-to-border distance, mobility volume, destination preparedness, or comparable surveillance data for the other eight neighbours are mounted. Therefore do not invent a current hotspot near any border. Historical Uganda reporting is the strongest directional exposure evidence. General geography makes eastern/northeastern connectivity a weak structural prior for South Sudan, Rwanda, Burundi, and Tanzania, but this is not observed current transmission near those borders. CAR and Republic of the Congo retain moderate low risks; Angola and Zambia retain lower nonzero risks. Exact ranking and magnitudes outside Uganda are weak judgments and should be revisited with geographical data. No country is assumed to have no risk because its surveillance is absent.

Define imported_case exactly as requested: at least one newly officially confirmed case of any origin after cutoff and by the endpoint. It includes locally acquired cases, so local_transmission is a subset. These are cumulative event probabilities, not expected case counts. The following probability vectors are the elicited inputs; they are not derived from a fitted mobility model. Initial risk accommodates only approximately five days after issue; later increments are similar or smaller despite longer exposure because the central DRC trajectory declines. Uganda has a larger first increment and subsequent persistent exposure, tempered by its earlier containment evidence.

| Neighbour | imported_case +1,+2,+3,+4 | local_transmission +1,+2,+3,+4 |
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

Link to Numbers: conditional on DRC path A,B,C,D,E, multiply each vector by exposure multipliers **.70,.85,1.00,1.15,1.30**. These damped pressure multipliers allow residual exposure even under decline and larger exposure under rebound; they represent longer-term source pressure rather than exact proportionality to any single weekly report count. D's early report surge includes backlog, explaining why it need not have the largest transmission-pressure multiplier. They apply to every border in the absence of subnational incidence; only the baseline country vectors differ. Weighted multiplier is .21 x .70 + .21 x .85 + .16 x 1 + .21 x 1.15 + .21 x 1.30 = **.147 + .1785 + .160 + .2415 + .273 = 1.000**. Thus marginal country probabilities are exactly the displayed vectors. Stable eventual ascertainment is implicit; reports already pending abroad can also qualify after cutoff.

Neighbour dependence is unidentified. Use an explicit 50:50 mixture of two valid joint structures: (i) nested events driven by a common uniform shock, giving ANY=max p_i; (ii) mutually exclusive destination events, giving ANY=sum p_i. This represents uncertainty between a common regional exposure/reporting driver and isolated destination episodes, rather than asserting conditional independence. It is a transparent midpoint-of-bounds judgment, not an estimated correlation model. In each component, use nested time thresholds and local-event subsets of the corresponding any-origin event, preserving monotonicity and local<=imported on all outcomes. For the exclusive component, reserve a separate interval for each country's +4 any-origin probability and nest its earlier/local events within it. Even in E the largest any-origin sum is 1.30 x .724 = **.9412**, below 1, so the joint construction is feasible across all dates and both event types.

Both max and sum scale linearly with the scenario multiplier; its weighted mean is one. Therefore **ANY = (max p_i + sum p_i)/2**, before rounding. These are the complete aggregate calculations:

| Event/horizon | max (Uganda) | Sum of nine | Half of max+sum | CSV |
|---|---:|---:|---:|---:|
| imported +1 | .080 | .186 | .266/2=.133 | .133 |
| imported +2 | .160 | .372 | .532/2=.266 | .266 |
| imported +3 | .230 | .548 | .778/2=.389 | .389 |
| imported +4 | .300 | .724 | 1.024/2=.512 | .512 |
| local +1 | .020 | .043 | .063/2=.0315 | .032 |
| local +2 | .050 | .104 | .154/2=.077 | .077 |
| local +3 | .080 | .174 | .254/2=.127 | .127 |
| local +4 | .110 | .252 | .362/2=.181 | .181 |

For example imported +4 sum=.024+.060+.048+.040+.080+.100+.040+.300+.032=.724; local +4 sum=.008+.020+.015+.012+.028+.035+.014+.110+.010=.252. The table explicitly checks max<=ANY<=sum at all horizons, as well as the large uncertainty that alternative dependence assumptions alone would permit. Round half upward to three decimals. These tables and rules trace all 80 spread rows.

## Cross-deliverable coherence and manual self-check

Numbers and turning points use exactly the same weighted case/death paths, including bridge-rate normalization. Regime probabilities refer to new confirmed reports and sum path weights; cumulative growth plays no role in classification. Continued+any=1.00 and plateau+peak+reacceleration=any in every block. Deaths need not have lower change probabilities than cases: their own observed regime and path thresholds determine them.

Numbers remain reported counts. Eventual ascertainment is stable during the window; reporting-delay/catch-up changes can still alter the report curve. Reporting rates are used for the missingness interpretation and death-to-case compatibility check, without mechanically inflating future reported totals. The recent dip is treated as evidence of decline with reporting uncertainty, not proof of a transmission peak.

Permanent underreporting and delay partition true-event missingness. For a cohort with reporting rate r and recoverable residual S_k, true share reported by +k is **r(1-S_k)**, and true share still missing is **(1-r)+rS_k**. At median parameters, cases by +1..+4 are .58 x (.78,.90,.96,.98) = **.4524,.5220,.5568,.5684**; deaths are .70 x (.82,.92,.965,.985) = **.5740,.6440,.6755,.6895**. At cohort week end the corresponding shares are .58 x .50=.290 and .70 x .60=.420. These are plug-in central scenarios, not claimed marginal product medians. They rise towards, and never exceed, eventual .580/.700. At +4, case missingness=.420+.580 x .020=.4316; death missingness=.300+.700 x .015=.3105, which complement the reported shares exactly. The independent ascertainment-rank/delay-scenario combination also preserves these identities for every joint state.

Delay arrivals are already included in Numbers, demonstrated by nonnegative remainder allocations above; the extra bridge day is explicitly separated. Spillover uses the same anchor, the same uncertainty about decline/rebound, and explicit path-pressure multipliers. No unsupported border hotspot is introduced to reconcile country differences. Events begin after issue despite carrying days_from_anchor for the common schema.

Manual artifact checks: Numbers has **16 rows** (eight new, eight cumulative), turning points **40**, spread **80** (nine countries plus ANY, each eight rows), underreporting **6**, and delay **18** (nine per metric). Every interval uses the requested percentile order; repeated values follow discrete mass rather than missing percentiles. All count values are nonnegative integers, cumulative values are at least their anchors and non-decreasing at every displayed percentile, and +1 cumulative equals anchor+new at every percentile. The explicit path additions establish the stronger pathwise identity. The delay tables establish all subtraction identities and non-increasing residuals; the underreporting table establishes reversed-bound transforms to rounding. Country and event labels, decimal precision, and headers match the requested schemas. Dates are 2026-09-29/2026-09-26 throughout; shared horizon dates and days 8,15,22,29 match in all schemas carrying them. Delay horizon-week dates match those horizon dates and horizon 0 is September 27. The five deliverables are mutually coherent under the stated assumptions, with calibration, current geography, ascertainment and delay evidence limitations explicitly retained.

Outputs: `forecasts/all/numbers/2026-09-29.csv`, `forecasts/all/turning_points/2026-09-29.csv`, `forecasts/all/spread/2026-09-29.csv`, `forecasts/all/underreporting/2026-09-29.csv`, and `forecasts/all/future_underreporting/2026-09-29.csv`.
