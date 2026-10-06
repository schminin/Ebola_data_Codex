# DRC reported confirmed counts, issued 6 October 2026

## Scope, issue time, and evidence

The forecast targets the DRC national series' `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`, separately. It estimates reported counts only. It does not estimate infections, under-ascertainment, spillover, or probabilities of epidemic-curve changes. The pipeline runtime contract fixes forecast_date at **2026-10-06** and the information cutoff at **2026-10-06T14:39:38Z**. No internet was used. All forecast arithmetic, scenario sums, sorting, and numerical checks were performed by hand. Tools were used to list, search, read, and write literal files, not to calculate numerical results.

Directory discovery found the following current inputs. Consolidated summaries contain newer material than the dated September run logs; the newest publication dates found in the consolidated summaries were 3 October. Searches found no report-history publication dates from 4 October onward. Only population-level surveillance and high-level response findings were used; operational material was excluded from this reasoning and the forecast.

- `data/processed/DRC_numerical_data_daily.csv`: read the national series through its final row, 2 October. This file is the authority for all observed confirmed case/death figures below. Missing dates are not zeros.
- `data/processed/DRC_numerical_data_daily_metadata.json`: read the confirmed-count component records, which corroborate the 2 October endpoint and both anchor values, and the source-conflict records. The top-level `checked_at` still says July despite October component endpoints; it is stale and is not the cutoff. The metadata documents a 1 October parser disagreement resolved in favor of the national source series, as well as older source conflicts. I retain the processed series, including its 1 October values of 8,376 cases and 4,042 deaths, rather than substitute the conflicting parser fields. A report filename containing 1 October is also associated with findings for 2 October in the summaries; observation date, filename date, and publication date are kept distinct.
- `data/context-summaries/context_summary.json`: read selected recent population-level findings and their report histories. Relevant findings are the suspension of response activities in Nizi because of insecurity on 28 September, incomplete assignment of confirmed deaths to health zones in Ituri in the 2 October report, unavailable vaccination funding in Bas-Uele on 2 October, and persistent gaps in reporting. The last two findings have report histories published on 3 October. An incomplete geographic allocation is not an instruction to add deaths to the national total.
- `data/spread-summaries/spread_summary.json`: read selected DRC location, status, last-confirmation-date, and publication fields. The national entry is active with last confirmation on 2 October; report histories extend to publication on 3 October. `data/spread-summaries/run_output_2026-09-28.json` was also read: it covers older reports for 25–26 September, published 26–27 September, and is not the latest epidemiological endpoint.
- `data/npi-summaries/npi_summary.json`: read selected high-level contact-follow-up, community-engagement, response-capacity, and publication fields. On 2 October national contact follow-up reached 23,876 of 32,654 contacts; follow-up remained incomplete. The summary also records continuing community engagement and facility support. Construction reported under way in Tshopo does not establish an opening date or a measurable effect within the forecast window. Report histories include publication on 3 October.
- `data/pharma-summaries/pharma_summary.json`: read selected high-level rollout, coverage, supply, efficacy-status, and publication findings. It records continued vaccination in Buta and Aketi on 2 October, published 3 October, and ongoing activity in Ituri in late September. The Tshopo entry retains incomplete coverage and supply constraints; the context summary adds a financing constraint in Bas-Uele. The selected WHO finding as of 6 September states that no interim efficacy results had been reported for the therapeutic evaluation; that is dated evidence, not proof about all later results. No quantified national effectiveness estimate was present in the selected current evidence. `data/pharma-summaries/run_output_2026-09-28.json` was read to distinguish its older screening run from the subsequently updated consolidated summary.
- `reasoning/2026-09-29_numbers-forecast.md` and `prior_forecasts/numbers/2026-09-29.csv`: read the mounted prior's framing, evidence interpretation, arithmetic, scenario construction, and outputs. The forecast is a prior to assess, not current-outbreak evidence. It is not copied as the present numerical distribution.

All findings used are available within the frozen repository and precede the issue cutoff. The numerical endpoint is corroborated by summaries concerning 2 October with publication on 3 October. No alternative qualitative total replaces the national confirmed series. Apart from the metadata's parser/source conflicts, no like-for-like contradictory national confirmed total was used. Contacts, vaccination coverage, and geographic allocation are distinct quantities and are not substituted for cases or deaths.

## Anchor and forecast intervals

The latest series date on or before the cutoff with either target is **2026-10-02**. Both targets are present: **8,442 confirmed cases and 4,080 confirmed deaths**. These reported anchors are fixed in the predictive distribution.

| Horizon | Sunday horizon_date | days_from_anchor | Inclusive dates for new counts | Interval length |
| --- | --- | ---: | --- | ---: |
| +1 | 2026-10-11 | 9 | 3–11 October | 9 days |
| +2 | 2026-10-18 | 16 | 12–18 October | 7 days |
| +3 | 2026-10-25 | 23 | 19–25 October | 7 days |
| +4 | 2026-11-01 | 30 | 26 October–1 November | 7 days |

These are the first four Sundays strictly after Tuesday 6 October. Hand date arithmetic: 11 - 2 = 9; 9 + 7 = 16; 16 + 7 = 23; October has 31 days, so (31 - 2) + 1 = 30 to 1 November. The first interval includes all unobserved days after the anchor, including those preceding issue day. `days_from_anchor` remains the cumulative offset for later rows, not their new-count interval length.

## Observed dynamics and arithmetic

All observed case/death endpoints in this section are from the national CSV.

| Friday | Confirmed cases | Confirmed deaths |
| --- | ---: | ---: |
| 2026-09-04 | 6,522 | 3,134 |
| 2026-09-11 | 7,113 | 3,437 |
| 2026-09-18 | 7,614 | 3,676 |
| 2026-09-25 | 7,989 | 3,852 |
| 2026-10-02 | 8,442 | 4,080 |

Matched seven-day additions:

- Cases: 7,113 - 6,522 = **591**; 7,614 - 7,113 = **501**; 7,989 - 7,614 = **375**; 8,442 - 7,989 = **453**.
- Deaths: 3,437 - 3,134 = **303**; 3,676 - 3,437 = **239**; 3,852 - 3,676 = **176**; 4,080 - 3,852 = **228**.
- Case changes: 501 / 591 is approximately 0.85; 375 / 501 approximately 0.75; 453 / 375 = **1.208**. Death changes: 239 / 303 approximately 0.79; 176 / 239 approximately 0.74; 228 / 176 approximately **1.30**. The latest week increased after two weekly decreases. Neither a continuing proportional decline nor sustained acceleration is established.
- Daily case additions for 26 September–2 October are **78, 49, 55, 53, 76, 76, 66**. Hand sum: 78 + 49 = 127; + 55 = 182; + 53 = 235; + 76 = 311; + 76 = 387; + 66 = **453**.
- Corresponding daily deaths are **49, 23, 30, 28, 36, 24, 38**. Sum: 49 + 23 = 72; + 30 = 102; + 28 = 130; + 36 = 166; + 24 = 190; + 38 = **228**.
- Last three days: cases 76 + 76 + 66 = **218**, also 8,442 - 8,224 = 218 from 29 September to 2 October. Equivalent weekly pace is 218 x 7 / 3 = 1,526 / 3 = **508.67**, approximately 509. Deaths 36 + 24 + 38 = **98**, also 4,080 - 3,982 = 98; 98 x 7 / 3 = 686 / 3 = **228.67**, approximately 229.
- Recent death/case increment ratios are 303 / 591 approximately **51.3%**, 239 / 501 approximately **47.7%**, 176 / 375 approximately **46.9%**, and 228 / 453 approximately **50.3%**. These are ratios of separately reported increments, not cohort fatality estimates. The anchor ratio 4,080 / 8,442 is approximately **48.3%**.

The older 21–22 July discontinuity is 2,905 - 2,536 = **369 cases** and 1,269 - 1,033 = **236 deaths**. The series does not identify its cause; it illustrates the potential for reported counts to jump. The present incomplete reporting, access constraints, and source parsing conflicts justify caution about treating reported additions as smooth incidence. A parser conflict is a data-processing issue, not evidence by itself of a real backlog. No quantified current backlog or ascertainment expansion is available, so neither is added mechanically to the anchor or median. The upper scenarios allow reporting catch-up and higher future reporting, and the lower scenarios allow both reduced additions and delayed reporting. No infection multiplier is applied.

## Prior comparison and update

The mounted 29 September forecast's first Sunday is 4 October. That date has passed, but the present series ends on 2 October. **There is still no fully observed prior Sunday horizon to score.** In particular, 2 October is not treated as 4 October, and absent days are not zeros. No interval-coverage conclusion can be drawn from this incomplete horizon.

Its anchor was 26 September, 8,067 cases and 3,901 deaths. Across the six now-observed days, 27 September–2 October, the additions are **8,442 - 8,067 = 375 cases** and **4,080 - 3,901 = 179 deaths**. As an approximate pace diagnostic only, the prior eight-day new medians of 450 and 230 imply six-day values of 450 x 6 / 8 = 2,700 / 8 = **337.5** and 230 x 6 / 8 = 1,380 / 8 = **172.5**. Observed minus these prorated diagnostics is **+37.5 cases and +6.5 deaths**. This uniform-within-interval assumption was not part of a scored endpoint forecast.

To reach the old 4 October cumulative medians would require 8,517 - 8,442 = **75 cases** and 4,131 - 4,080 = **51 deaths** over the two missing days, or 75 / 2 = **37.5 cases/day** and 51 / 2 = **25.5 deaths/day**. The recent observed case pace is higher, while the death comparison is less decisive. Thus I raise the central reporting pace relative to the previous forecast and remove its gentle downward continuation. The new nine-day bridge differs from the prior eight-day bridge, so comparing their raw increments as identical targets would be misleading. The incomplete comparison does not justify reducing uncertainty. The prior reasoning also described a missing 16 September death value; the current series contains 3,605 on that date, so the current snapshot supersedes that old missingness statement.

## Central path and intervention judgments

Case central pace is a judgmental blend that gives the complete recent week twice the weight of the noisier last three days: (2 x 453 + 509) / 3 = (906 + 509) / 3 = 1,415 / 3 = **471.67**, rounded to **470/week**. The three-day pace overlaps the week, so this is smoothing, not three independent observations. For the nine-day bridge, 470 x 9 / 7 = 4,230 / 7 = **604.29**, rounded to a median of **600**. Later seven-day new medians are **470, 470, 470**. Holding the central pace steady avoids extrapolating one week's increase or asserting another decline.

Deaths are forecast separately. The equivalent blend is (2 x 228 + 229) / 3 = (456 + 229) / 3 = 685 / 3 = **228.33**, rounded to **230/week**. The bridge gives 230 x 9 / 7 = 2,070 / 7 = **295.71**, rounded to **300**. Later medians are **235, 235, 235**: a small judgmental increase of 235 - 230 = **5/week** allows delayed deaths or delayed death reporting after the recent case increase. There are insufficient linked outcomes to estimate a delay distribution. Central increment ratios happen to be 300 / 600 = 50% and 235 / 470 = 50%; the death distribution is not obtained by halving the case distribution.

Continuing contact follow-up, community engagement, and vaccination activity support the possibility of lower future additions during these horizons. Incomplete reach, disrupted access, funding and supply constraints, and uncertainty about national effectiveness prevent assigning a defensible intervention-specific multiplier or a sharp intervention date. Benefits already reflected in observed counts should not be counted twice. Lower scenarios admit additional response benefits; upper scenarios admit limited reach, persistent reporting delays, and higher additions. Pharmaceutical benefits are possible within the window, but the available evidence does not quantify a national reduction in cases or deaths. Construction and evaluation activity alone are not outcome effects. No new turning point is imposed.

## Predictive distribution and judgmental calibration

This is a **subjective discrete predictive distribution**, calibrated by judgment to the observed reporting pace, recent variability, partial prior comparison, and the qualitative constraints above. The data and incomplete prior horizon cannot establish nominal repeated-sample interval coverage. The intervals below are exact marginal quantiles of the stated approximation, not empirically validated coverage guarantees.

The following are explicit judgmental new-count anchors at the 5th, 25th, 50th, 75th, and 95th percentiles, respectively:

| Metric / horizon | 5th | 25th | 50th | 75th | 95th |
| --- | ---: | ---: | ---: | ---: | ---: |
| Cases +1 | 300 | 475 | 600 | 755 | 1150 |
| Cases +2 | 180 | 355 | 470 | 660 | 1200 |
| Cases +3 | 130 | 315 | 470 | 715 | 1375 |
| Cases +4 | 90 | 275 | 470 | 805 | 1650 |
| Deaths +1 | 140 | 235 | 300 | 400 | 600 |
| Deaths +2 | 85 | 170 | 235 | 340 | 640 |
| Deaths +3 | 60 | 155 | 235 | 380 | 770 |
| Deaths +4 | 40 | 140 | 235 | 420 | 910 |

For +1 the lower tail is about half the central bridge addition, while the upper tail is about twice it. This reflects nine unobserved days, timing uncertainty, and possible reporting catch-up. Later lower tails permit substantially fewer reports; later upper tails grow to allow persistent higher reporting. The latest weekly rises and partial prior underprediction favor retaining substantial upper uncertainty. Death tails are somewhat wider relative to the center because outcome timing and death ascertainment add uncertainty. These choices are wider than a model attributing all variability to independent daily count noise.

Intermediate 5-percentage-point levels and the final upper scenario are all specified explicitly below. They are elicited integer inputs, with dense spacing near the center and larger upper-tail gaps, rather than estimates from a hidden fitted model. Their exact spacing is a judgment call; data are too thin to distinguish nearby tail probabilities reliably. This limitation is preferable to claiming unsupported precision. Tail probabilities, growth persistence, intervention effect sizes, and reporting delays are not separately identifiable here.

Choose one scenario r uniformly from **1 through 20**, each with probability **1/20 = 5%**, for both metrics and all horizons. N1–N4 are actual interval increments on that scenario. Define S1 = N1, S2 = N1 + N2, S3 = S2 + N3, S4 = S3 + N4. Cumulative at each horizon is **the metric's anchor + Sh**.

Dependence is deliberately **strongly positive**: a common high or low reporting environment persists across the four intervals and across cases and deaths. This is a judgment, not an estimated correlation. It prevents uncertainty about persistent conditions from averaging away as if weeks were independent. To admit modest timing variation, relative to each metric's sorted marginal new lists, N2 exchanges ranks 9 and 10, N3 exchanges ranks 14 and 15, and N4 exchanges ranks 6 and 7. These choices allow rank crossings without changing any new-count marginal. They are a coarse approximation to timing uncertainty, not a forecast of particular reporting days. Cumulative totals are calculated on paths before taking quantiles. The construction has only 20 support paths, and its strong dependence and bounded far tail are limitations.

## Hand-calculated paths

The N columns are the complete numerical inputs. The S columns show their hand-calculated running sums. All cumulative columns S1 through S4 happen to remain sorted in scenario order despite the modest increment rank exchanges. Deaths remain below cases cumulatively on every scenario, although no fixed death/case ratio is imposed.

| r | Cases N1 | N2 | N3 | N4 | S2 | S3 | S4 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 300 | 180 | 130 | 90 | 480 | 610 | 700 |
| 2 | 360 | 240 | 190 | 140 | 600 | 790 | 930 |
| 3 | 400 | 285 | 235 | 190 | 685 | 920 | 1110 |
| 4 | 440 | 325 | 280 | 235 | 765 | 1045 | 1280 |
| 5 | 475 | 355 | 315 | 275 | 830 | 1145 | 1420 |
| 6 | 505 | 380 | 345 | 350 | 885 | 1230 | 1580 |
| 7 | 530 | 405 | 375 | 310 | 935 | 1310 | 1620 |
| 8 | 555 | 425 | 405 | 390 | 980 | 1385 | 1775 |
| 9 | 580 | 470 | 435 | 430 | 1050 | 1485 | 1915 |
| 10 | 600 | 450 | 470 | 470 | 1050 | 1520 | 1990 |
| 11 | 625 | 495 | 505 | 515 | 1120 | 1625 | 2140 |
| 12 | 650 | 525 | 545 | 570 | 1175 | 1720 | 2290 |
| 13 | 680 | 560 | 590 | 635 | 1240 | 1830 | 2465 |
| 14 | 715 | 605 | 715 | 710 | 1320 | 2035 | 2745 |
| 15 | 755 | 660 | 645 | 805 | 1415 | 2060 | 2865 |
| 16 | 805 | 735 | 805 | 920 | 1540 | 2345 | 3265 |
| 17 | 870 | 830 | 920 | 1080 | 1700 | 2620 | 3700 |
| 18 | 975 | 970 | 1100 | 1300 | 1945 | 3045 | 4345 |
| 19 | 1150 | 1200 | 1375 | 1650 | 2350 | 3725 | 5375 |
| 20 | 1400 | 1500 | 1750 | 2150 | 2900 | 4650 | 6800 |

| r | Deaths N1 | N2 | N3 | N4 | S2 | S3 | S4 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 140 | 85 | 60 | 40 | 225 | 285 | 325 |
| 2 | 170 | 110 | 85 | 65 | 280 | 365 | 430 |
| 3 | 195 | 135 | 110 | 90 | 330 | 440 | 530 |
| 4 | 215 | 155 | 135 | 115 | 370 | 505 | 620 |
| 5 | 235 | 170 | 155 | 140 | 405 | 560 | 700 |
| 6 | 250 | 185 | 175 | 180 | 435 | 610 | 790 |
| 7 | 265 | 200 | 190 | 160 | 465 | 655 | 815 |
| 8 | 275 | 210 | 205 | 195 | 485 | 690 | 885 |
| 9 | 290 | 235 | 220 | 215 | 525 | 745 | 960 |
| 10 | 300 | 225 | 235 | 235 | 525 | 760 | 995 |
| 11 | 315 | 250 | 255 | 260 | 565 | 820 | 1080 |
| 12 | 330 | 265 | 280 | 290 | 595 | 875 | 1165 |
| 13 | 350 | 285 | 305 | 325 | 635 | 940 | 1265 |
| 14 | 375 | 310 | 380 | 370 | 685 | 1065 | 1435 |
| 15 | 400 | 340 | 340 | 420 | 740 | 1080 | 1500 |
| 16 | 435 | 380 | 435 | 490 | 815 | 1250 | 1740 |
| 17 | 475 | 430 | 510 | 580 | 905 | 1415 | 1995 |
| 18 | 520 | 510 | 610 | 710 | 1030 | 1640 | 2350 |
| 19 | 600 | 640 | 770 | 910 | 1240 | 2010 | 2920 |
| 20 | 740 | 810 | 990 | 1200 | 1550 | 2540 | 3740 |

## Mapping every output value to the distribution

Use the lower inverse CDF: Q(p) is the smallest value whose cumulative probability is at least p. The requested percentiles are sorted positions 1 through 19 of the 20 equally weighted paths. Position 20 supplies the remaining upper 5% of the distribution. Q(50%) is position 10, not an average of positions 10 and 11. Inclusive intervals can have conservative coverage because the distribution is discrete and includes ties.

| CSV column | lo90 | lo80 | lo70 | lo60 | lo50 | lo40 | lo30 | lo20 | lo10 | median | hi10 | hi20 | hi30 | hi40 | hi50 | hi60 | hi70 | hi80 | hi90 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Percentile | 5 | 10 | 15 | 20 | 25 | 30 | 35 | 40 | 45 | 50 | 55 | 60 | 65 | 70 | 75 | 80 | 85 | 90 | 95 |
| Sorted position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |

For every `new` row, sort the appropriate N column and take positions 1–19. To reproduce that sorting by hand, N1 already follows row order; for N2 undo the exchange of rows 9/10, for N3 undo 14/15, and for N4 undo 6/7. This applies separately to each metric. For every `cumulative` row, the S column is already sorted, so add **8,442 for cases** or **4,080 for deaths** to its rows 1–19, with S1 = N1. The scenario inputs, displayed running sums, sorting rules, and these fixed-anchor additions specify all **16 x 19 = 304** CSV quantile values without further fitting or interpolation. The frame table specifies every date, offset, and interval label; all rows have country DRC.

Worked arithmetic, including the non-additivity of marginal quantiles:

- Case scenario 10: 600 + 450 = **1,050**; 1,050 + 470 = **1,520**; 1,520 + 470 = **1,990**. Thus cumulative medians are 8,442 + 600 = **9,042**; 8,442 + 1,050 = **9,492**; 8,442 + 1,520 = **9,962**; 8,442 + 1,990 = **10,432**. Summing the marginal new medians at +2 would give 600 + 470 = 1,070, which is not the median sum of 1,050.
- Death scenario 10: 300 + 225 = **525**; + 235 = **760**; + 235 = **995**. Cumulative medians are 4,080 + 300 = **4,380**; + 525 = **4,605**; + 760 = **4,840**; + 995 = **5,075**. Summing all marginal medians would instead give 300 + 235 + 235 + 235 = 1,005, not the median four-interval addition of 995.
- Case scenario 14: 715 + 605 = 1,320; + 715 = **2,035**; + 710 = **2,745**. Consequently +3 cumulative hi40 is 8,442 + 2,035 = **10,477**, although +3 new hi40 is 645, from scenario 15 after sorting N3. Death scenario 14 similarly gives 375 + 310 = 685; + 380 = **1,065**; 4,080 + 1,065 = **5,145** for cumulative +3 hi40, while new hi40 is 340.
- Case scenario 6: 505 + 380 = 885; + 345 = 1,230; + 350 = **1,580**. Hence cumulative +4 lo40 is 8,442 + 1,580 = **10,022**, while sorted new +4 lo40 is 310. Death scenario 6 gives 250 + 185 = 435; + 175 = 610; + 180 = **790**; 4,080 + 790 = **4,870** for cumulative +4 lo40, while new lo40 is 160.
- Case +4 lower and upper 90% endpoints: 300 + 180 + 130 + 90 = **700**, and 1,150 + 1,200 + 1,375 + 1,650 = **5,375**; adding 8,442 gives **9,142 and 13,817**. Death equivalents are 140 + 85 + 60 + 40 = **325** and 600 + 640 + 770 + 910 = **2,920**; adding 4,080 gives **4,405 and 7,000**.
- At +1 all quantiles equal anchor plus matching new quantile: for example case lo50 is 8,442 + 475 = **8,917**, case hi90 is 8,442 + 1,150 = **9,592**; death lo50 is 4,080 + 235 = **4,315**, and death hi90 is 4,080 + 600 = **4,680**. The identical operation applies to the other 17 positions for each metric. At later horizons some tail quantiles still happen to add because ranks there persist, but no general quantile-addition assumption is used.

New-count 90% widths, by hand, are cases **1,150 - 300 = 850; 1,200 - 180 = 1,020; 1,375 - 130 = 1,245; 1,650 - 90 = 1,560**; deaths **600 - 140 = 460; 640 - 85 = 555; 770 - 60 = 710; 910 - 40 = 870**. Later seven-day intervals are more uncertain despite being shorter than the bridge because persistent reporting and trend uncertainty grows with lead time.

Cumulative 90% widths are cases **9,592 - 8,742 = 850; 10,792 - 8,922 = 1,870; 12,167 - 9,052 = 3,115; 13,817 - 9,142 = 4,675**; deaths **4,680 - 4,220 = 460; 5,320 - 4,305 = 1,015; 6,090 - 4,365 = 1,725; 7,000 - 4,405 = 2,595**. Accumulation and strong positive dependence explain this widening. The widening represents uncertainty in reported counts, not an adjustment for unreported infections.

## Manual self-check and files

Output: `forecasts/numbers/2026-10-06.csv`; reasoning: `reasoning/2026-10-06_numbers-forecast.md`. Directory discovery found no same-date artifacts, so no version suffix was needed.

The CSV has the exact requested header, **2 metrics x 2 types x 4 horizons = 16 data rows**, and 19 quantile columns per row. All quantiles are non-negative integers and ordered lo90 through hi90, with equality allowed. Every path has cumulative equal to the anchor plus its running interval sum. Because all increments are non-negative, all cumulative paths and therefore every cumulative marginal quantile are non-decreasing across horizons and at least the anchor. The +1 cumulative values were checked against the matching anchor-plus-new values at all 19 positions for both metrics; the later cumulative values were checked against the S columns and anchor additions. The first new rows cover nine days; subsequent new rows cover seven days. The dates, offsets, rank exchanges, ties, literal CSV values, and arithmetic were reviewed by hand, without numerical scripts or computed validation.
