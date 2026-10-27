# DRC reported confirmed counts — 27 October 2026

## Scope, information cutoff, and evidence

The pipeline runtime contract fixes forecast_date at **2026-10-27** and the shared issue time at **2026-10-27T00:39:54Z**. This forecasts DRC reported confirmed cases and reported confirmed deaths separately, using only `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths` in the reference national CSV. Suspected counts are not part of either target. These are reported-count forecasts, not infection, under-ascertainment, spillover, or curve-shape-change forecasts.

All forecast arithmetic, scenario sums, quantile ranking, and checks were done by hand. Tools only listed, searched, read, and wrote files; no numerical code, calculation scripts, internet, or Git commands were used. Source use was restricted to population-level surveillance and response findings. Mixed-source biological or clinical implementation content was excluded and was not used to fill any evidence gap.

Directory discovery found the consolidated summary JSONs to be the newest summaries in all four directories, modified on 26 October; alternative dated run outputs are from September. Modification times identify files, not publication eligibility. The dated findings used below were published by 25 October. A search of the four consolidated summaries found no report-history publication dates on 26–31 October or in November. Undated publication claims were not needed or used.

Files actually read, and the selected evidence used:

- `data/processed/DRC_numerical_data_daily.csv`: read the complete national series, ending on 24 October. This is the authority for every observed national case/death number below.
- `data/processed/DRC_numerical_data_daily_metadata.json`: read the latest source metadata and fallback. The fallback identifies the 24 October INSP reporting day and agrees with the reference CSV at 9,964 confirmed cases and 4,841 confirmed deaths. The cached component-series metadata ends on 21 October at 9,765 and 4,727; those values agree with the corresponding reference CSV date and are not alternative latest anchors. The top-level checked_at field is stale relative to these entries and is not used as publication evidence.
- `data/context-summaries/context_summary.json`: selected recent entries. For 23 October, published 24 October, Bas-Uele response teams lacked mobility resources. For 24 October, published 25 October, the summary describes limited response facilities in North Ubangi, community resistance there, and suspended activities at Bole Bole in Haut-Uele. These support uncertain response reach and reporting continuity; none supplies extra national cases or deaths to add.
- `data/spread-summaries/spread_summary.json`: selected DRC geography records. The dated INSP record for 21 October, published 22 October, describes an active episode in Mahagi, Ituri. Wapinda/Nord Ubangi records describe active reporting on 19 October, published 20 October, and explicitly flag an unresolved September-versus-October introduction-date inconsistency. These support geographic heterogeneity without changing the national anchor. No local counts are summed with national counts, and no other country's counts enter this forecast. Undated WHO publication records were not used for forecast judgments.
- `data/npi-summaries/npi_summary.json`: selected contact-follow-up statement and its report history through publication on 25 October. For 24 October, 32,697 of 37,552 contacts were followed up, reported as 87.1%. Reported provincial coverage was 92.2% in Ituri, 82.4% in North Kivu, 88.9% in Haut-Uele, and 99.5% in Bas-Uele. These are published response coverage figures, not counts in the target series. Incomplete coverage and uneven reach leave room for persistence, while substantial follow-up supports plausible reductions within the forecast window.
- `data/pharma-summaries/pharma_summary.json`: selected recent coverage and availability findings. For 23 October, published 24 October, staff vaccination at St François d'Assise in Tshopo was reported at 14 of 16, or 87.5%, with product and vaccination dates unspecified. The 24 October findings, published 25 October, describe ongoing pharmaceutical support deployment in Yakoma and Wapinda at a high level. These records do not establish national effective coverage, an outbreak-specific effectiveness estimate, or a quantified mortality effect during the forecast window. No clinical implementation detail is used.
- `reasoning/2026-10-20_numbers-forecast.md` and `prior_forecasts/numbers/2026-10-20.csv`: read the mounted prior method, assumptions, and forecast values. Older sources and prior artifacts mentioned within that reasoning were not independently mounted/read and are not treated as new evidence.

No conflicting national confirmed total was found in the selected current summary excerpts. The reference CSV remains authoritative regardless of publication or geography ambiguities in contextual sources. Its anchor reporting day is supported by summary publication histories dated 25 October, before the shared cutoff. The frozen series contains no target observation after 24 October.

## Anchor and Sunday intervals

The latest eligible date reporting either target is **2026-10-24**. Both targets are present: **9,964 cases** and **4,841 deaths**. These anchors are fixed on every predictive path.

| Horizon | Sunday | days_from_anchor | New-count interval, inclusive | Duration |
| --- | --- | ---: | --- | ---: |
| +1 | 2026-11-01 | 8 | 25 October–1 November | 8 days |
| +2 | 2026-11-08 | 15 | 2–8 November | 7 days |
| +3 | 2026-11-15 | 22 | 9–15 November | 7 days |
| +4 | 2026-11-22 | 29 | 16–22 November | 7 days |

Hand date arithmetic: October has 31 days, so (31 - 24) + 1 = **8**, then 8 + 7 = **15**, 15 + 7 = **22**, 22 + 7 = **29**. These are the first four Sundays strictly after Tuesday 27 October. The first interval includes unreported days between anchor and issue; it is not just the five days between issue date and first Sunday. Later days_from_anchor entries are cumulative offsets, not lengths of the new-count intervals.

## Recent dynamics and hand calculations

All observed national totals in this section come from the reference CSV.

| Reporting date | Confirmed cases | Confirmed deaths |
| --- | ---: | ---: |
| 2026-10-03 | 8544 | 4114 |
| 2026-10-10 | 8978 | 4336 |
| 2026-10-17 | 9455 | 4561 |
| 2026-10-18 | 9552 | 4602 |
| 2026-10-19 | 9637 | 4646 |
| 2026-10-20 | 9704 | 4687 |
| 2026-10-21 | 9765 | 4727 |
| 2026-10-22 | 9816 | 4757 |
| 2026-10-23 | 9876 | 4803 |
| 2026-10-24 | 9964 | 4841 |

Use Saturday-to-Saturday windows to include the latest observation without inventing the missing 25 October Sunday total. Seven-day case additions: 8,978 - 8,544 = **434**; 9,455 - 8,978 = **477**; 9,964 - 9,455 = **509**. Seven-day death additions: 4,336 - 4,114 = **222**; 4,561 - 4,336 = **225**; 4,841 - 4,561 = **280**.

Case weekly growth: (477 - 434) / 434 = 43 / 434, approximately **9.9%**, followed by (509 - 477) / 477 = 32 / 477, approximately **6.7%**. Death changes: (225 - 222) / 222 = 3 / 222, approximately **1.4%**, followed by (280 - 225) / 225 = 55 / 225, approximately **24.4%**. Cases have increased modestly over these windows; the much larger last death increase deserves an upward level revision but is too short a record to compound as a sustained death-growth rate.

Daily additions for 18–24 October reconcile to the latest week:

- Cases: 9,552 - 9,455 = 97; 9,637 - 9,552 = 85; 9,704 - 9,637 = 67; 9,765 - 9,704 = 61; 9,816 - 9,765 = 51; 9,876 - 9,816 = 60; 9,964 - 9,876 = 88. Sum: 97 + 85 = 182; + 67 = 249; + 61 = 310; + 51 = 361; + 60 = 421; + 88 = **509**.
- Deaths: 4,602 - 4,561 = 41; 4,646 - 4,602 = 44; 4,687 - 4,646 = 41; 4,727 - 4,687 = 40; 4,757 - 4,727 = 30; 4,803 - 4,757 = 46; 4,841 - 4,803 = 38. Sum: 41 + 44 = 85; + 41 = 126; + 40 = 166; + 30 = 196; + 46 = 242; + 38 = **280**.

The death increase is distributed across reporting days, rather than concentrated in one visible dump. This does not establish when the deaths occurred or exclude delayed reporting. The last six days after 18 October added 9,964 - 9,552 = **412 cases** and 4,841 - 4,602 = **239 deaths**. Case rate 412 / 6 = **68.67 per day**, or 412 x 7 / 6 = 2,884 / 6 = **480.67 per seven days**, is below the latest complete-week rate of 509. Death rate 239 x 7 / 6 = 1,673 / 6 = **278.83 per seven days** remains elevated. Thus the daily evidence is not a clean case-acceleration signal.

On 7–8 October, confirmed target fields are blank. From 6 to 9 October, the series rises from 8,728 to 8,914 cases and from 4,205 to 4,315 deaths: **186 cases** and **110 deaths over three days**, not one-day increments and not zero observations on the missing days. Missing latest dates, reporting fluctuations, and heterogeneous response access justify allowance for delayed reports and catch-up. The selected sources do not quantify a current backlog, reporting-delay distribution, or nationwide ascertainment expansion. None is added as a fixed correction to the anchor.

Reported death-to-case increment ratios are 225 / 477, approximately **47.2%**, and 280 / 509, approximately **55.0%**. These compare reports with potentially different delays and are not cohort fatality estimates. Separate death forecasting is necessary; the chosen central rates give 260 / 500 = **52%**, a scale check only.

## What the mounted prior can and cannot tell us

The 20 October forecast's +1 target, 25 October, has passed in calendar time, but the reference series stops on 24 October. No passed prior target has an exact reported endpoint in the frozen data; therefore a valid completed-horizon error or interval-coverage score cannot be calculated. Later prior targets have not yet passed. The missing 25 October total is not filled by extrapolation or carried forward from 24 October.

The prior anchor was 18 October at 9,552 cases and 4,602 deaths. Its +1 seven-day new medians were **480 cases** and **225 deaths**, corresponding to cumulative medians **10,032** and **4,827**. Through six of those seven days, observed additions are **412** and **239**. Cases are 480 - 412 = **68 below** the prior full-interval median with one day unobserved; deaths are 239 - 225 = **14 above** it already. Equivalently, 9,964 - 10,032 = **-68** and 4,841 - 4,827 = **+14**, but these are partial-interval comparisons, not forecast errors. The death comparison motivates an upward rate update; it does not justify an empirical calibration claim.

The weekly case median moves from the prior **480** to **500**, and the weekly death median from **225** to **260**, following the fresh arithmetic below. The bridge changes from seven to eight days, further raising +1 counts. Broad, asymmetric tails are retained because there is no new fully scored endpoint to justify narrowing. The scenario approach is retained as a prior methodological choice, but the grid is re-elicited for the new rates and horizon lengths; the prior CSV is not shifted by the anchor change.

## Central forecast and uncertainty judgments

Give the latest complete week twice the weight of its predecessor. This is a recency/smoothing judgment, not a fitted parameter:

- Cases: (2 x 509 + 477) / 3 = (1,018 + 477) / 3 = 1,495 / 3 = **498.33**, rounded to **500 per week**.
- Deaths: (2 x 280 + 225) / 3 = (560 + 225) / 3 = 785 / 3 = **261.67**, rounded to **260 per week**.
- Eight-day bridge: 500 x 8 / 7 = 4,000 / 7 = **571.43**, rounded to **570 cases**; 260 x 8 / 7 = 2,080 / 7 = **297.14**, rounded to **300 deaths**. These are the +1 marginal medians. Later marginal medians are 500 and 260 for seven-day intervals.

A locally stable reporting rate is the central extrapolation, with trend uncertainty carried by divergent paths. This is a judgment: modest weekly case increases favor persistence or some growth, whereas the last six-day case rate, substantial response activity, and reporting noise weaken the case for mechanical compounding. The recent death increase raises the level and upper tail; one elevated week does not identify a sustained mortality trend. No deterministic turning date or forced decline is imposed.

Non-pharmaceutical response coverage is substantial enough that reductions within the coming weeks are plausible, but uneven follow-up, access constraints, and geographic activity preclude a guaranteed national reduction. More complete surveillance could also increase reported counts. Pharmaceutical coverage and availability findings are considered, but unspecified products, timing, and national effective coverage do not support a quantified national case or death reduction. No extra reduction is applied on top of effects already reflected in observed reports. Lower scenarios allow response benefits and lower reporting; upper scenarios allow persistence, growth, and catch-up. These are uncertainty interpretations, not separately estimated causal effects.

The evidence is too thin to estimate a defensible death-reporting lag distribution, intervention coefficient, backlog size, or empirical tail probabilities. Calibration here is judgmental, informed by recent rates, reporting gaps, and the partial prior comparison; repeated-sample coverage is not demonstrated.

The elicited marginal anchors are:

| Metric / interval | Q5 | Q25 | Q50 | Q75 | Q95 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Cases +1 | 320 | 470 | 570 | 740 | 1080 |
| Cases +2 | 240 | 390 | 500 | 750 | 1250 |
| Cases +3 | 170 | 330 | 500 | 850 | 1510 |
| Cases +4 | 110 | 290 | 500 | 960 | 1820 |
| Deaths +1 | 150 | 240 | 300 | 425 | 720 |
| Deaths +2 | 100 | 195 | 260 | 420 | 810 |
| Deaths +3 | 70 | 170 | 260 | 485 | 1030 |
| Deaths +4 | 40 | 140 | 260 | 555 | 1280 |

The bridge case Q5 is 320 / 570, approximately **56%** of its median, and Q95 is 1,080 / 570, approximately **1.89 times** its median. Death Q5 is 150 / 300 = **50%**, and Q95 is 720 / 300 = **2.4 times** its median. These are broad relative to ordinary independent daily count noise, intentionally retaining reporting and persistent-trend uncertainty. Death tails are relatively broader because delayed outcome reporting adds uncertainty. Later ranges allow progressively stronger deviations in either direction. The precise tail probabilities and intermediate grid spacings are elicited judgments: close spacing near the center and increasingly large gaps in the right tail. They are specified completely below, not presented as estimates from a hidden statistical fit.

## Joint predictive distribution and hand running sums

Choose one scenario r from 1 through 20, each with probability **1/20 = 5%**, jointly for all horizons and both metrics. N1–N4 are non-negative interval additions. Define S1 = N1, S2 = N1 + N2, S3 = S2 + N3, and S4 = S3 + N4. Every cumulative path equals its fixed metric anchor plus Sh.

Common scenario rank represents strongly persistent outbreak and reporting conditions across horizons and positively associated case/death reports. It is not an estimated correlation. To permit limited timing variation, exchange marginal ranks 9 and 10 in N2 for each metric; other N columns remain in rank order. This makes marginal-quantile addition invalid in general while keeping all cumulative sums ordered. The very strong dependence and modest timing variation are explicit approximations, not claims that shocks are perfectly shared in reality. Paired cumulative deaths remain below paired cumulative cases throughout.

N columns below are the complete elicited numerical inputs; S columns are their hand-calculated running sums. Row 20 supplies the uppermost 5% scenario even though the CSV stops at Q95.

| r | Cases N1 | N2 | N3 | N4 | S2 | S3 | S4 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 320 | 240 | 170 | 110 | 560 | 730 | 840 |
| 2 | 370 | 290 | 220 | 160 | 660 | 880 | 1040 |
| 3 | 410 | 330 | 260 | 210 | 740 | 1000 | 1210 |
| 4 | 440 | 360 | 300 | 250 | 800 | 1100 | 1350 |
| 5 | 470 | 390 | 330 | 290 | 860 | 1190 | 1480 |
| 6 | 490 | 410 | 360 | 330 | 900 | 1260 | 1590 |
| 7 | 510 | 430 | 390 | 370 | 940 | 1330 | 1700 |
| 8 | 530 | 450 | 420 | 410 | 980 | 1400 | 1810 |
| 9 | 550 | 500 | 460 | 455 | 1050 | 1510 | 1965 |
| 10 | 570 | 480 | 500 | 500 | 1050 | 1550 | 2050 |
| 11 | 590 | 530 | 550 | 560 | 1120 | 1670 | 2230 |
| 12 | 620 | 570 | 610 | 640 | 1190 | 1800 | 2440 |
| 13 | 650 | 620 | 680 | 730 | 1270 | 1950 | 2680 |
| 14 | 690 | 680 | 760 | 840 | 1370 | 2130 | 2970 |
| 15 | 740 | 750 | 850 | 960 | 1490 | 2340 | 3300 |
| 16 | 800 | 840 | 960 | 1100 | 1640 | 2600 | 3700 |
| 17 | 870 | 950 | 1100 | 1280 | 1820 | 2920 | 4200 |
| 18 | 960 | 1080 | 1280 | 1510 | 2040 | 3320 | 4830 |
| 19 | 1080 | 1250 | 1510 | 1820 | 2330 | 3840 | 5660 |
| 20 | 1350 | 1600 | 1950 | 2400 | 2950 | 4900 | 7300 |

| r | Deaths N1 | N2 | N3 | N4 | S2 | S3 | S4 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 150 | 100 | 70 | 40 | 250 | 320 | 360 |
| 2 | 180 | 125 | 95 | 65 | 305 | 400 | 465 |
| 3 | 205 | 150 | 120 | 90 | 355 | 475 | 565 |
| 4 | 225 | 175 | 145 | 115 | 400 | 545 | 660 |
| 5 | 240 | 195 | 170 | 140 | 435 | 605 | 745 |
| 6 | 255 | 210 | 190 | 165 | 465 | 655 | 820 |
| 7 | 270 | 225 | 210 | 190 | 495 | 705 | 895 |
| 8 | 280 | 240 | 230 | 215 | 520 | 750 | 965 |
| 9 | 290 | 260 | 245 | 240 | 550 | 795 | 1035 |
| 10 | 300 | 250 | 260 | 260 | 550 | 810 | 1070 |
| 11 | 315 | 280 | 290 | 300 | 595 | 885 | 1185 |
| 12 | 335 | 305 | 325 | 345 | 640 | 965 | 1310 |
| 13 | 360 | 335 | 365 | 400 | 695 | 1060 | 1460 |
| 14 | 390 | 375 | 420 | 470 | 765 | 1185 | 1655 |
| 15 | 425 | 420 | 485 | 555 | 845 | 1330 | 1885 |
| 16 | 470 | 480 | 570 | 665 | 950 | 1520 | 2185 |
| 17 | 530 | 560 | 680 | 810 | 1090 | 1770 | 2580 |
| 18 | 610 | 665 | 830 | 1010 | 1275 | 2105 | 3115 |
| 19 | 720 | 810 | 1030 | 1280 | 1530 | 2560 | 3840 |
| 20 | 950 | 1100 | 1420 | 1800 | 2050 | 3470 | 5270 |

## Mapping every CSV value to the method

Use the lower inverse CDF: Q(p) is the smallest value whose cumulative probability is at least p. With twenty equal-probability scenarios, percentiles 5, 10, ..., 95 are sorted positions 1, 2, ..., 19. The median is position 10, not the average of positions 10 and 11. Inclusive intervals can contain more than their nominal probability because the distribution is discrete.

| CSV field | lo90 | lo80 | lo70 | lo60 | lo50 | lo40 | lo30 | lo20 | lo10 | median | hi10 | hi20 | hi30 | hi40 | hi50 | hi60 | hi70 | hi80 | hi90 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Percentile | 5 | 10 | 15 | 20 | 25 | 30 | 35 | 40 | 45 | 50 | 55 | 60 | 65 | 70 | 75 | 80 | 85 | 90 | 95 |
| Sorted position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |

For every new row, sort the relevant N column and take its first nineteen entries. Only N2 needs reordering: exchange rows 9 and 10 back to increasing order. For cumulative +1, add **9,964** or **4,841** to each N1 value. For cumulative +2–+4, add that metric's anchor to each S2, S3, or S4 value in its displayed row order; those columns are already ordered, including the tie at rows 9–10 of S2. These rules specify every one of the **16 x 19 = 304** numerical quantile fields. The date/interval table specifies all remaining labels and offsets. No further interpolation or rounding is used.

Worked hand additions illustrate the mapping and the failure of general quantile addition:

- Case scenario 10: 570 + 480 = **1,050**; + 500 = **1,550**; + 500 = **2,050**. Cumulative medians are 9,964 + 570 = **10,534**; 9,964 + 1,050 = **11,014**; 9,964 + 1,550 = **11,514**; 9,964 + 2,050 = **12,014**. Summing marginal new medians gives 570 + 500 + 500 + 500 = **2,070**, which is not the median sum 2,050.
- Death scenario 10: 300 + 250 = **550**; + 260 = **810**; + 260 = **1,070**. Add 4,841 to obtain cumulative medians **5,141**, **5,391**, **5,651**, and **5,911**. Marginal new medians sum to 300 + 260 + 260 + 260 = **1,080**, not 1,070.
- Case scenario 9: 550 + 500 = **1,050**; + 460 = **1,510**; + 455 = **1,965**. Thus cumulative +4 lo10 is 9,964 + 1,965 = **11,929**. Death scenario 9 sums to 290 + 260 = **550**; + 245 = **795**; + 240 = **1,035**. Cumulative +4 lo10 is 4,841 + 1,035 = **5,876**.
- Case +4 Q5: 320 + 240 = 560; + 170 = 730; + 110 = **840**; 9,964 + 840 = **10,804**. Q95: 1,080 + 1,250 = 2,330; + 1,510 = 3,840; + 1,820 = **5,660**; 9,964 + 5,660 = **15,624**.
- Death +4 Q5: 150 + 100 = 250; + 70 = 320; + 40 = **360**; 4,841 + 360 = **5,201**. Q95: 720 + 810 = 1,530; + 1,030 = 2,560; + 1,280 = **3,840**; 4,841 + 3,840 = **8,681**.
- For all +1 quantiles, cumulative equals anchor plus matching new quantile exactly. Examples: case lo50 = 9,964 + 470 = **10,434**, case hi90 = 9,964 + 1,080 = **11,044**; death lo50 = 4,841 + 240 = **5,081**, death hi90 = 4,841 + 720 = **5,561**. The same single addition applies to the other seventeen entries of each +1 row.

Central 90% new-count widths, by horizon, are cases **1,080 - 320 = 760; 1,250 - 240 = 1,010; 1,510 - 170 = 1,340; 1,820 - 110 = 1,710**, and deaths **720 - 150 = 570; 810 - 100 = 710; 1,030 - 70 = 960; 1,280 - 40 = 1,240**. The eight-day bridge raises +1 counts and absolute uncertainty relative to a seven-day bridge at the same rate. Later intervals are shorter but have wider uncertainty because lead time increases.

Cumulative 90% widths are case **760; 2,330 - 560 = 1,770; 3,840 - 730 = 3,110; 5,660 - 840 = 4,820**, and death **570; 1,530 - 250 = 1,280; 2,560 - 320 = 2,240; 3,840 - 360 = 3,480**. Persistent positive dependence means uncertainty about future reporting levels accumulates instead of averaging away.

## Manual self-check and limitations

Outputs are `forecasts/numbers/2026-10-27.csv` and `reasoning/2026-10-27_numbers-forecast.md`. Directory checks found no same-date output, so no rerun suffix is required; the mounted prior is preserved.

The CSV header is the requested header. There are **2 metrics x 2 types x 4 horizons = 16 rows**, with nineteen non-negative integer quantiles per row, ordered from Q5 through Q95. New +1 covers eight days; new +2–+4 each cover seven days. Scenario running sums, sorted ranks, and anchor additions were checked by hand against the CSV. Every cumulative quantile is at least its anchor, and non-negative increments make cumulative quantiles non-decreasing across horizons. Every +1 cumulative quantile equals anchor plus matching +1 new quantile. No calculation or validation code was run.

The intervals are exact marginal quantiles of this explicit finite scenario approximation, with judgmentally chosen probabilities and support. They are not empirically validated coverage guarantees. Missing exact prior endpoints prevent a new completed-horizon score; uncertain reporting delays, unavailable national intervention-effect estimates, finite support, and strong dependence remain material limitations. No unobserved case/death count is inserted into the reference anchor to compensate for those limitations.
