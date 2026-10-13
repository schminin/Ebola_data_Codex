# DRC reported confirmed counts: 13 October 2026

## Scope and frozen information

The pipeline runtime contract supplies forecast_date **2026-10-13** and the shared information cutoff **2026-10-13T00:38:29Z**. These override filesystem modification times and the wall-clock time of this work. Targets are DRC reported confirmed cases and reported confirmed deaths, separately, using `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. This is a population-level count forecast, without an infection multiplier or forecasts of spillover or curve-shape change.

All numerical arithmetic, scenario construction, sorting, and checks were performed by hand. Tools only listed, searched, read, and wrote literal files; no scripts or computational forecasting tools were used. Only surveillance and high-level population-health findings inform this artifact. Operational biological and clinical portions of mixed sources were excluded from the analysis and are not reproduced here.

Directory discovery found consolidated summary files with October material, alongside older September run-output files. The selected consolidated summaries have report histories through publication on 11 October; searches found no report-history dates from 12 October onward. Findings used below are explicitly dated before the cutoff. No undated later claim is assumed to have been available at issue time.

Sources actually read:

- `data/processed/DRC_numerical_data_daily.csv`: the entire national surveillance series, ending on 10 October. This is the authority for every observed national case/death count below. Missing target fields on 7 and 8 October are not zero reports.
- `data/processed/DRC_numerical_data_daily_metadata.json`: component endpoints, the latest fallback, and source-conflict records. The component source endpoints are 9 October, while the combined series includes the 10 October INSP fallback. Its values are 8,978 cases and 4,336 deaths. The top-level `checked_at` is stale July metadata and does not define this run's cutoff. October parser/source disagreements are recorded below.
- `data/context-summaries/context_summary.json`: selected high-level access, reporting-quality, funding, and health-system findings and publication histories. These include the 6 October attack on response personnel in Kabondo, continued resource constraints, absent South Ubangi alert data on 8–9 October and absent contact-follow-up data on 9 October. The 10 October entry says Bas-Uele submitted no current continuity-of-care data. These indicate uneven visibility and response reach, rather than known numerical additions to the anchor.
- `data/spread-summaries/spread_summary.json`: selected DRC status, geography, recent confirmation, and publication records. The Dakwa record identifies a newly affected DRC health zone on 8 October, published 9 October. Its surveillance finding is used qualitatively; it does not fill missing national target fields or generate an extra national count. Recent DRC records also remain active. No other country's counts enter this forecast.
- `data/npi-summaries/npi_summary.json`: selected high-level follow-up and coverage findings and recent report dates. National contact follow-up on 9 October was 26,170 of 31,476 contacts. For 10 October the summary instead reports 15,672 of 19,346 in reporting provinces and explicitly says Ituri and Sud Ubangi submitted no updated follow-up data. The smaller denominator is therefore not treated as a sudden national improvement or reduction in contacts. These are coverage figures, not case counts.
- `data/pharma-summaries/pharma_summary.json`: selected population-level rollout, coverage, and efficacy-status findings and report dates. Vaccination continued in Poko on 6 October, published 7 October. The Haut-Uele campaign began on 8 October, with the 10 October report, published 11 October, recording 399 frontline personnel vaccinated out of 858 preregistered. Coverage in selected Tshopo facilities is uneven. The dated WHO statement as of 6 September says no interim efficacy results had been reported for the therapeutic evaluation; this old statement does not establish the absence of any subsequent result. The selected available evidence supplies no quantified national effectiveness estimate for this forecast window.
- `reasoning/2026-10-06_numbers-forecast.md` and `prior_forecasts/numbers/2026-10-06.csv`: read the mounted previous reasoning and all forecast rows. These are a prior for comparison, not primary evidence for current surveillance counts. No older prior mentioned inside that reasoning was mounted here or assumed to have been read.

The latest numerical endpoint concerns 10 October and is consistent with summary report histories published on 11 October, before the cutoff. Metadata documents parser values of 4 cases and 2 deaths conflicting with the retained national totals on 1, 4, 5, and 6 October. The series retains, respectively, cases 8,376 / 8,603 / 8,665 / 8,728 and deaths 4,042 / 4,148 / 4,178 / 4,205. I use those retained series values. The context summary also flags a 9 October health-worker section whose daily case denominator differs from the main epidemiological table; that denominator is not used. Its 2 October finding about deaths not yet allocated to a health zone is not evidence that they are missing from the national total. No alternative summary total overrides the reference series.

## Anchor and interval definitions

The latest eligible series date with either target is **2026-10-10**. Both targets are present: **8,978 confirmed cases and 4,336 confirmed deaths**. Each anchor is fixed across the predictive paths.

| Horizon | Sunday | days_from_anchor | Dates covered by new | Days in new interval |
| --- | --- | ---: | --- | ---: |
| +1 | 2026-10-18 | 8 | 11–18 October | 8 |
| +2 | 2026-10-25 | 15 | 19–25 October | 7 |
| +3 | 2026-11-01 | 22 | 26 October–1 November | 7 |
| +4 | 2026-11-08 | 29 | 2–8 November | 7 |

These are the first four Sundays strictly after Tuesday 13 October. Date arithmetic: 18 - 10 = 8; 25 - 10 = 15; (31 - 10) + 1 = 22; (31 - 10) + 8 = 29. The bridge includes all unobserved days following the anchor, including days preceding forecast_date. Later `days_from_anchor` values are cumulative offsets, while later new-count intervals each last seven days.

## Reporting dynamics: hand arithmetic

All observed national counts in this section come from the reference CSV.

| Saturday | Confirmed cases | Confirmed deaths |
| --- | ---: | ---: |
| 2026-09-12 | 7,200 | 3,475 |
| 2026-09-19 | 7,672 | 3,699 |
| 2026-09-26 | 8,067 | 3,901 |
| 2026-10-03 | 8,544 | 4,114 |
| 2026-10-10 | 8,978 | 4,336 |

Seven-day case additions are 7,672 - 7,200 = **472**; 8,067 - 7,672 = **395**; 8,544 - 8,067 = **477**; 8,978 - 8,544 = **434**. Corresponding deaths are 3,699 - 3,475 = **224**; 3,901 - 3,699 = **202**; 4,114 - 3,901 = **213**; 4,336 - 4,114 = **222**.

The latest case week is 434 / 477, approximately **0.91**, after 477 / 395, approximately **1.21**. Deaths rose slightly: 213 / 202 is approximately **1.05**, and 222 / 213 approximately **1.04**. These modest, mixed movements support smoothing the central reporting pace; they do not establish sustained proportional growth or decline.

The most recent seven days can be reconciled without inventing missing daily observations:

- Cases: 8,603 - 8,544 = 59 on 4 October; 8,665 - 8,603 = 62 on 5 October; 8,728 - 8,665 = 63 on 6 October; 8,914 - 8,728 = 186 across 7–9 October; 8,978 - 8,914 = 64 on 10 October. Sum: 59 + 62 + 63 = 184; 184 + 186 + 64 = **434**.
- Deaths: 4,148 - 4,114 = 34; 4,178 - 4,148 = 30; 4,205 - 4,178 = 27; 4,315 - 4,205 = 110 across 7–9 October; 4,336 - 4,315 = 21. Sum: 34 + 30 + 27 = 91; 91 + 110 + 21 = **222**.
- Over 7–10 October, cases increased by 8,978 - 8,728 = **250**, a weekly-equivalent pace of 250 x 7 / 4 = 1,750 / 4 = **437.5**. Deaths increased by 4,336 - 4,205 = **131**, equivalent to 131 x 7 / 4 = 917 / 4 = **229.25** per week. These four-day figures overlap the latest week and are not independent evidence.

In particular, the 186 cases and 110 deaths are three-day differences, not one-day jumps on 9 October. The series does not reveal how much missingness represents delayed publication, extraction, or underlying reporting. The older 21–22 July step was 2,905 - 2,536 = **369 cases** and 1,269 - 1,033 = **236 deaths**; its cause is not identified here. It demonstrates that report changes can be irregular. Neither that step nor parser disagreements justify adding an assumed backlog to today's anchor.

Recent death-to-case increment ratios are 202 / 395 approximately **51.1%**, 213 / 477 approximately **44.7%**, and 222 / 434 approximately **51.2%**. These are ratios of reported additions with different timing, not cohort fatality estimates. Death counts are projected separately, without multiplying future case counts by a fixed fatality ratio.

## Mounted prior: comparison and changes

The 6 October prior's first horizon is 11 October. It has passed, but the reference series stops on 10 October. There is **no fully observed prior Sunday endpoint to score**. The later prior horizons have not passed. In particular, the 10 October total is not substituted for 11 October, and summary fragments are not used to extend the reference series.

The prior anchor was 2 October: 8,442 cases and 4,080 deaths. Across eight observed days, additions are 8,978 - 8,442 = **536 cases** and 4,336 - 4,080 = **256 deaths**. A diagnostic uniform proration of its nine-day medians gives 600 x 8 / 9 = 4,800 / 9 = **533.33 cases** and 300 x 8 / 9 = 2,400 / 9 = **266.67 deaths**. Observed minus prorated median is therefore approximately **+2.67 cases** and **-10.67 deaths**. Uniform daily reporting was not part of the prior's endpoint distribution, so this is a pace diagnostic, not an endpoint error or coverage score.

Reaching the previous 11 October cumulative medians would require one further day with 9,042 - 8,978 = **64 cases** and 4,380 - 4,336 = **44 deaths**. Neither is an observation. The partial comparison supports the prior's approximate central scale and does not justify a major recalibration or narrower tails based on claimed coverage. I reduce the case weekly center from 470 to 450 using the latest complete week, keep deaths near the prior weekly scale, and use an eight-day rather than nine-day bridge. The distribution is newly elicited below; it is not the old CSV shifted by a new anchor.

## Centers and intervention judgments

Cases: weight the latest complete week twice the preceding week: (2 x 434 + 477) / 3 = (868 + 477) / 3 = 1,345 / 3 = **448.33/week**, rounded to **450/week**. The overlapping four-day equivalent, 437.5/week, corroborates this order of magnitude. The eight-day bridge is 450 x 8 / 7 = 3,600 / 7 = **514.29**, rounded to **515**. Subsequent marginal new medians are **450, 450, 450**. Holding the rate steady is a judgment that the mixed recent week-to-week movements do not warrant extrapolating either movement.

Deaths: the latest full-week rate is 222 and the overlapping four-day equivalent is 229.25. Their equal-weight smoothing gives (222 + 229.25) / 2 = 451.25 / 2 = **225.625/week**, rounded to **225** to the nearest five. This is smoothing, not an independence assumption. The bridge is 225 x 8 / 7 = 1,800 / 7 = **257.14**, rounded to **260** to the nearest ten. For later weeks use **230, 230, 230**, a five-count allowance over the smoothed rate for the recent upward death-reporting pace and possible delayed outcomes/reports. The four-day equivalent supports that small allowance. Linked outcomes and reporting delays are too sparse to fit a defensible lag distribution; no further compounded death growth is imposed.

Continuing follow-up, community engagement, and pharmaceutical rollout allow lower future reported additions within this window. Uneven coverage, missing provincial updates, access constraints, and continued DRC geographic spread also support persistence and higher-reporting scenarios. The available rollout evidence establishes activity and partial coverage, not a measured national effect size or a specific date when it changes national counts. Accordingly, possible incremental benefits enter lower paths; limited reach and reporting catch-up enter upper paths. Effects already embedded in observed reporting are not added again as a separate assumed reduction. No sharp intervention-driven turning point or quantified mortality benefit is imposed.

No quantified current backlog, ascertainment expansion, or reliable national reporting-delay distribution is available. Missing reports can suppress observed increments and later catch-up can increase them. The forecast represents those uncertainties in reported counts; it does not estimate unreported infections or mechanically increase observed counts.

## Predictive distribution and calibration limits

This is an explicitly **judgmentally calibrated discrete distribution**. The observed rates, reporting irregularities, qualitative constraints, and partial prior comparison determine its scale and asymmetric uncertainty. There is insufficient scored history to establish empirical coverage of nominal 10%–90% intervals. These are exact marginal quantiles of the approximation below, not demonstrated repeated-sample calibration.

The main elicited marginal anchors are:

| Metric / interval | Q5 | Q25 | Q50 | Q75 | Q95 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Cases +1 | 260 | 410 | 515 | 665 | 980 |
| Cases +2 | 160 | 325 | 450 | 650 | 1100 |
| Cases +3 | 110 | 285 | 450 | 715 | 1250 |
| Cases +4 | 70 | 245 | 450 | 795 | 1490 |
| Deaths +1 | 120 | 205 | 260 | 365 | 610 |
| Deaths +2 | 75 | 160 | 230 | 355 | 680 |
| Deaths +3 | 50 | 140 | 230 | 380 | 820 |
| Deaths +4 | 30 | 125 | 230 | 445 | 990 |

The eight-day bridge lower tail is roughly half the center, with upper tails roughly twice the case center and somewhat more than twice the death center. This allows report timing and incomplete coverage to dominate simple independent daily count noise. The shorter bridge and slightly lower case pace reduce the first-interval absolute spread compared with the previous nine-day forecast; this is a change in target duration and scale, not evidence of improved calibration. Later lower tails permit fewer reports or sustained delay, while upper tails grow with lead time to accommodate persistent higher reporting and catch-up. Death intervals are relatively wider because death/outcome reporting has additional timing uncertainty. Exact tail probabilities and within-tail spacing cannot be estimated defensibly from the available data.

All other percentile values are explicit elicited integer inputs in the N columns below. Dense spacing near the center and progressively larger upper-tail gaps express a right-skewed distribution. Each value between the main anchors is a judgmental resolution of that grid, not the output of an unstated fit. The final twentieth scenario supplies the remaining upper 5% mass. Its finite support, coarse probabilities, and limited reporting-timing variation are modeling limitations.

Select one scenario r uniformly from 1 through 20, each with probability **1/20 = 5%**, for both metrics and all four intervals. Let Nh be the interval addition. Let S1 = N1, S2 = N1 + N2, S3 = S2 + N3, S4 = S3 + N4. Every path's cumulative count is **anchor + Sh**.

Dependence across intervals is deliberately strongly positive: a common reporting and outbreak environment persists. Cases and deaths also share the scenario rank, but not a fixed ratio. Relative to sorted marginal increments, exchange ranks 9 and 10 in N2 and ranks 14 and 15 in N3 for each metric. This permits modest reporting-timing shifts between intervals. N1 and N4 remain in rank order. These exchanges are a hand-computable approximation to timing variation, not a claim about particular future reporting days. The correlation strength and the exchanges are judgment calls; independence would unrealistically average away persistent uncertainty. No empirical correlation coefficient is claimed.

## Complete paths and hand-calculated running sums

The N columns are the full elicited numerical inputs; the S columns are their hand-calculated sums. S1 equals N1. All S columns remain non-decreasing in scenario order, including ties at S2. Therefore cumulative quantiles need no reordering beyond this table. Cases and deaths remain coherent jointly; total cumulative deaths stay below total cumulative cases on every path.

| r | Cases N1 | N2 | N3 | N4 | S2 | S3 | S4 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 260 | 160 | 110 | 70 | 420 | 530 | 600 |
| 2 | 315 | 220 | 165 | 120 | 535 | 700 | 820 |
| 3 | 350 | 265 | 210 | 165 | 615 | 825 | 990 |
| 4 | 385 | 300 | 250 | 205 | 685 | 935 | 1140 |
| 5 | 410 | 325 | 285 | 245 | 735 | 1020 | 1265 |
| 6 | 435 | 350 | 315 | 285 | 785 | 1100 | 1385 |
| 7 | 455 | 375 | 345 | 325 | 830 | 1175 | 1500 |
| 8 | 475 | 400 | 380 | 365 | 875 | 1255 | 1620 |
| 9 | 495 | 450 | 415 | 405 | 945 | 1360 | 1765 |
| 10 | 515 | 430 | 450 | 450 | 945 | 1395 | 1845 |
| 11 | 535 | 475 | 490 | 495 | 1010 | 1500 | 1995 |
| 12 | 560 | 505 | 535 | 550 | 1065 | 1600 | 2150 |
| 13 | 590 | 545 | 585 | 615 | 1135 | 1720 | 2335 |
| 14 | 625 | 590 | 715 | 695 | 1215 | 1930 | 2625 |
| 15 | 665 | 650 | 645 | 795 | 1315 | 1960 | 2755 |
| 16 | 715 | 725 | 805 | 915 | 1440 | 2245 | 3160 |
| 17 | 775 | 815 | 920 | 1060 | 1590 | 2510 | 3570 |
| 18 | 855 | 925 | 1050 | 1240 | 1780 | 2830 | 4070 |
| 19 | 980 | 1100 | 1250 | 1490 | 2080 | 3330 | 4820 |
| 20 | 1220 | 1390 | 1580 | 1910 | 2610 | 4190 | 6100 |

| r | Deaths N1 | N2 | N3 | N4 | S2 | S3 | S4 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 120 | 75 | 50 | 30 | 195 | 245 | 275 |
| 2 | 145 | 100 | 75 | 50 | 245 | 320 | 370 |
| 3 | 165 | 125 | 100 | 75 | 290 | 390 | 465 |
| 4 | 185 | 145 | 120 | 100 | 330 | 450 | 550 |
| 5 | 205 | 160 | 140 | 125 | 365 | 505 | 630 |
| 6 | 220 | 175 | 160 | 150 | 395 | 555 | 705 |
| 7 | 230 | 190 | 175 | 170 | 420 | 595 | 765 |
| 8 | 240 | 205 | 190 | 190 | 445 | 635 | 825 |
| 9 | 250 | 230 | 210 | 210 | 480 | 690 | 900 |
| 10 | 260 | 220 | 230 | 230 | 480 | 710 | 940 |
| 11 | 275 | 245 | 255 | 260 | 520 | 775 | 1035 |
| 12 | 290 | 265 | 280 | 295 | 555 | 835 | 1130 |
| 13 | 310 | 290 | 310 | 335 | 600 | 910 | 1245 |
| 14 | 335 | 320 | 380 | 385 | 655 | 1035 | 1420 |
| 15 | 365 | 355 | 345 | 445 | 720 | 1065 | 1510 |
| 16 | 405 | 400 | 450 | 525 | 805 | 1255 | 1780 |
| 17 | 455 | 465 | 535 | 630 | 920 | 1455 | 2085 |
| 18 | 520 | 550 | 650 | 770 | 1070 | 1720 | 2490 |
| 19 | 610 | 680 | 820 | 990 | 1290 | 2110 | 3100 |
| 20 | 770 | 880 | 1070 | 1300 | 1650 | 2720 | 4020 |

## Mapping every CSV value

Use the lower inverse CDF: Q(p) is the smallest count whose cumulative probability is at least p. Thus the requested percentiles are sorted positions 1–19 of the twenty equally weighted values; the median is position 10, not the average of positions 10 and 11. Inclusive central intervals can exceed their nominal probability because of discreteness and ties.

| CSV field | lo90 | lo80 | lo70 | lo60 | lo50 | lo40 | lo30 | lo20 | lo10 | median | hi10 | hi20 | hi30 | hi40 | hi50 | hi60 | hi70 | hi80 | hi90 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Percentile | 5 | 10 | 15 | 20 | 25 | 30 | 35 | 40 | 45 | 50 | 55 | 60 | 65 | 70 | 75 | 80 | 85 | 90 | 95 |
| Sorted position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |

For each new-count row, take the corresponding N column sorted. N1 and N4 already follow row order; N2 is sorted by reversing the exchange of rows 9/10, and N3 by reversing 14/15. For each cumulative row, use S1 = N1 or the displayed S column in its existing row order, and add **8,978 for cases** or **4,336 for deaths** to positions 1–19. These literal inputs, running sums, sorting instructions, and anchor additions specify all **16 x 19 = 304** quantile values. The interval table and fixed issue date specify the remaining CSV fields. There is no hidden interpolation or numerical fitting step.

Worked arithmetic and non-additivity:

- Case scenario 10: 515 + 430 = **945**; + 450 = **1,395**; + 450 = **1,845**. Cumulative medians: 8,978 + 515 = **9,493**; + 945 = **9,923**; + 1,395 = **10,373**; + 1,845 = **10,823**. Adding marginal new medians through +2 instead gives 515 + 450 = 965, which is not the median total addition of 945.
- Death scenario 10: 260 + 220 = **480**; + 230 = **710**; + 230 = **940**. Cumulative medians: 4,336 + 260 = **4,596**; + 480 = **4,816**; + 710 = **5,046**; + 940 = **5,276**. The sum of four marginal medians is 260 + 230 + 230 + 230 = 950, rather than the median total addition of 940.
- Case scenario 14: 625 + 590 = 1,215; + 715 = **1,930**; + 695 = **2,625**. Cumulative +3 hi40 is 8,978 + 1,930 = **10,908**, although marginal new +3 hi40 is 645, from scenario 15 after sorting. Death scenario 14 gives 335 + 320 = 655; + 380 = **1,035**; + 385 = **1,420**. Cumulative +3 hi40 is 4,336 + 1,035 = **5,371**, while the new hi40 is 345.
- Case +4 Q5: 260 + 160 + 110 + 70 = **600**; 8,978 + 600 = **9,578**. Q95: 980 + 1,100 = 2,080; + 1,250 = 3,330; + 1,490 = **4,820**; 8,978 + 4,820 = **13,798**.
- Death +4 Q5: 120 + 75 + 50 + 30 = **275**; 4,336 + 275 = **4,611**. Q95: 610 + 680 = 1,290; + 820 = 2,110; + 990 = **3,100**; 4,336 + 3,100 = **7,436**.
- At +1, adding the anchor to each N1 entry gives every cumulative quantile exactly. Examples: case lo50 8,978 + 410 = **9,388**, case hi90 8,978 + 980 = **9,958**; death lo50 4,336 + 205 = **4,541**, death hi90 4,336 + 610 = **4,946**. The same operation applies at each of the other positions. Some later quantiles also happen to add because extreme ranks persist, but general quantile addition is not assumed.

New-count central 90% widths are, by hand, cases **980 - 260 = 720; 1,100 - 160 = 940; 1,250 - 110 = 1,140; 1,490 - 70 = 1,420**; deaths **610 - 120 = 490; 680 - 75 = 605; 820 - 50 = 770; 990 - 30 = 960**. The later intervals are wider despite being seven days rather than eight because lead-time uncertainty grows.

Cumulative central 90% widths are the differences of the scenario-19 and scenario-1 running additions, since the anchor cancels. Cases: **720; 2,080 - 420 = 1,660; 3,330 - 530 = 2,800; 4,820 - 600 = 4,220**. Deaths: **490; 1,290 - 195 = 1,095; 2,110 - 245 = 1,865; 3,100 - 275 = 2,825**. Strong positive dependence preserves and accumulates uncertainty about persistent conditions.

## Manual self-check

Files: `forecasts/numbers/2026-10-13.csv` and `reasoning/2026-10-13_numbers-forecast.md`. Discovery found no same-date files, so no version suffix was required.

The exact requested header is used. There are **2 metrics x 2 types x 4 horizons = 16 data rows**, each with 19 ordered non-negative integer quantiles. The first new interval spans eight days and the following intervals span seven days. Every path satisfies cumulative = anchor + running sum, and each cumulative quantile is at least the anchor and non-decreasing across horizons because path increments are non-negative. At +1 all nineteen cumulative quantiles for each metric equal anchor plus matching new quantiles. Later CSV cumulative values were checked by hand against the displayed sums and anchor additions; new values were checked against the sorted N columns, including the two rank exchanges. No numerical validation script was run. Calibration, tail probabilities, intervention-specific effects, and reporting-delay mechanisms remain too weakly identified for stronger claims than this transparent judgmental forecast.
