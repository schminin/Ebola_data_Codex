# DRC reported confirmed count forecast — 20 October 2026

## Scope, cutoff, and sources

The runtime contract fixes forecast_date at **2026-10-20** and the information cutoff at **2026-10-20T00:35:36Z**. The targets are DRC reported confirmed cases and reported confirmed deaths, separately, using `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. No suspected counts enter either target. This artifact forecasts reported counts only; it does not estimate infections, under-ascertainment, spillover, or a curve-shape-change probability.

All arithmetic, scenario construction, ranking, and checking were done by hand. Tools were used only to discover, search, read, and write files. No calculation scripts, numerical code, internet access, or Git commands were used. Only population-health findings were retained from the summary sources; biological and clinical implementation material was excluded.

Directory listings identified the consolidated summaries as the newest files in all four summary directories, with October content; the alternative run-output files are from September. Selected report histories reach publication on 19 October. A search for report-history dates on 20–31 October found none. Filesystem modification times were used for discovery, not as evidence that an undated claim was published before the cutoff. Every finding used below has a dated surveillance record or publication before the cutoff.

Sources actually read:

- `data/processed/DRC_numerical_data_daily.csv`: the complete national series, ending on 18 October. This is the authority for all observed national case/death figures in this reasoning.
- `data/processed/DRC_numerical_data_daily_metadata.json`: selected latest fallback entries and the 11 October source conflict. The 18 October fallback records the same 9,552 cases and 4,602 deaths as the reference CSV. For 11 October, the metadata records a parser case total of 9,065 versus the retained series total of 9,066. I use 9,066. The disagreement is not an extra case to add to the latest anchor.
- `data/context-summaries/context_summary.json`: selected high-level access, community-resistance, funding, and dated publication records. The 16 October findings, published 17 October, describe continuing funding shortfalls in affected Haut-Uele health zones and refused response access in Isiro. The 18 October finding, published 19 October, describes disruption to traveller movement in Ituri. These support uncertain response reach and reporting conditions; they do not quantify additional national cases or deaths.
- `data/spread-summaries/spread_summary.json`: the selected Ituri surveillance finding in SitRep 157, published 19 October, records new confirmed cases on 18 October and an active episode. No country other than DRC contributes counts to this forecast. The selected geography record provides no alternative national total to substitute for the series.
- `data/npi-summaries/npi_summary.json`: selected contact-follow-up coverage and report histories. On 18 October, published 19 October, follow-up reached 25,164 of 32,744 contacts (reported 76.9%) across seven reporting provinces. Reported coverage was 69.9% in Ituri and 78.6% in North Kivu, with 936 of 3,599 contacts followed in Bunia (reported 26.0%). These are coverage measures, not case counts, and demonstrate substantial heterogeneity.
- `data/pharma-summaries/pharma_summary.json`: selected population-level rollout and coverage findings. The 17 October finding, published 18 October, reports 589 frontline personnel vaccinated in Haut-Uele. The 18 October finding, published 19 October, reports two of 16 staff vaccinated at Neema Health Centre (reported 12.5%). Another 18 October finding describes a project still in preparation without a stated start date. Rollout and preparations do not establish effectiveness against Bundibugyo or a national impact within this forecast window. The selected records provide no quantified national effectiveness or mortality reduction to apply.
- `reasoning/2026-10-13_numbers-forecast.md` and `prior_forecasts/numbers/2026-10-13.csv`: the mounted prior reasoning and forecast, including its scenario method and all forecast rows. Older prior files mentioned inside that reasoning were not mounted and are not treated as independently read sources.

The summary publication history for the 18 October reporting day reaches 19 October, before the cutoff. There are no later target observations in the national series. Aside from the explicitly documented 11 October parser disagreement, no alternative national count from the selected summaries is used. Some summary entries contain local coverage or rollout inconsistencies; these are not national confirmed counts and cannot alter the reference series.

## Anchor and target intervals

The latest eligible date with either target is **2026-10-18**. Both metrics are present: **9,552 confirmed cases and 4,602 confirmed deaths**. Each anchor is fixed across all paths.

| Horizon | Horizon date (Sunday) | days_from_anchor | Dates covered by new | Length |
| --- | --- | ---: | --- | ---: |
| +1 | 2026-10-25 | 7 | 19–25 October | 7 days |
| +2 | 2026-11-01 | 14 | 26 October–1 November | 7 days |
| +3 | 2026-11-08 | 21 | 2–8 November | 7 days |
| +4 | 2026-11-15 | 28 | 9–15 November | 7 days |

These are the first four Sundays strictly after Tuesday 20 October. Hand date arithmetic: 25 - 18 = 7; (31 - 18) + 1 = 14; (31 - 18) + 8 = 21; (31 - 18) + 15 = 28. The first target is the entire bridge from the anchor, including unobserved days before issue, not just the five calendar days from issue date to Sunday. Here the bridge happens to be seven days. Later days_from_anchor entries are cumulative offsets, while each later new interval lasts seven days.

## Recent dynamics and reporting artifacts: hand arithmetic

All observed national numbers in this section come from the reference CSV.

| Sunday | Confirmed cases | Confirmed deaths |
| --- | ---: | ---: |
| 2026-09-20 | 7733 | 3732 |
| 2026-09-27 | 8116 | 3924 |
| 2026-10-04 | 8603 | 4148 |
| 2026-10-11 | 9066 | 4381 |
| 2026-10-18 | 9552 | 4602 |

Weekly case additions: 8,116 - 7,733 = **383**; 8,603 - 8,116 = **487**; 9,066 - 8,603 = **463**; 9,552 - 9,066 = **486**. Weekly death additions: 3,924 - 3,732 = **192**; 4,148 - 3,924 = **224**; 4,381 - 4,148 = **233**; 4,602 - 4,381 = **221**.

The latest case change is 486 - 463 = 23, or 23 / 463 approximately **5.0%**. It follows 463 - 487 = -24, or -24 / 487 approximately **-4.9%**. Deaths changed by 221 - 233 = -12, or -12 / 233 approximately **-5.2%**, after 233 - 224 = 9, or 9 / 224 approximately **4.0%**. These alternating modest movements support smoothing the level rather than compounding the last weekly change.

The daily additions from 12 through 18 October reconcile as follows:

- Cases: 9,144 - 9,066 = 78; 9,212 - 9,144 = 68; 9,277 - 9,212 = 65; 9,348 - 9,277 = 71; 9,415 - 9,348 = 67; 9,455 - 9,415 = 40; 9,552 - 9,455 = 97. Sum: 78 + 68 = 146; + 65 = 211; + 71 = 282; + 67 = 349; + 40 = 389; + 97 = **486**.
- Deaths: 4,410 - 4,381 = 29; 4,441 - 4,410 = 31; 4,478 - 4,441 = 37; 4,510 - 4,478 = 32; 4,536 - 4,510 = 26; 4,561 - 4,536 = 25; 4,602 - 4,561 = 41. Sum: 29 + 31 = 60; + 37 = 97; + 32 = 129; + 26 = 155; + 25 = 180; + 41 = **221**.

The 40 then 97 case additions illustrate why the final daily change should not be extrapolated alone. Their cause is not established. On 7–8 October the target fields are blank; the difference from 6 to 9 October is 8,914 - 8,728 = **186 cases** and 4,315 - 4,205 = **110 deaths** across three days, not a one-day increase on 9 October and not zero reports on the missing dates. Weekly differences avoid assigning these additions to invented daily observations.

The older 21–22 July change was 2,905 - 2,536 = **369 cases** and 1,269 - 1,033 = **236 deaths**. It illustrates irregular report increments, but its cause is not identified here and no current backlog size follows from it. Recent follow-up coverage is incomplete and heterogeneous, and the series contains missing fields and source conflicts. Reporting delays, right-truncation and catch-up therefore remain plausible. The data do not quantify their current magnitude or demonstrate a current national ascertainment expansion. I do not add an assumed backlog or an infection multiplier to the anchor.

Recent death-to-case increment ratios are 224 / 487 approximately **46.0%**, 233 / 463 approximately **50.3%**, and 221 / 486 approximately **45.5%**. These are ratios of reported additions with potentially different delays, not cohort fatality estimates. Death counts are modeled separately; the ratios serve only as a scale check.

## Comparison with the mounted prior

The prior's +1 horizon, 18 October, has passed and is now observed exactly in the reference series. Its later horizons have not yet passed. Its anchor was 10 October, with 8,978 cases and 4,336 deaths. Actual additions over that prior eight-day bridge were 9,552 - 8,978 = **574 cases** and 4,602 - 4,336 = **266 deaths**.

The prior new medians were 515 and 260, so observed minus median was **574 - 515 = +59 cases** and **266 - 260 = +6 deaths**. Equivalently, the cumulative errors were 9,552 - 9,493 = +59 and 4,602 - 4,596 = +6. Cases were between the prior Q60 of 560 and Q65 of 590: outside the central 20% interval [475, 560] but inside the central 30% interval [455, 590]. Deaths were inside the central 10% interval [250, 275]. Both were inside the prior central 90% intervals, [260, 980] for new cases and [120, 610] for new deaths.

This is one scored endpoint per metric, with new and cumulative being the same outcome shifted by the anchor, not independent validation examples. It supports the prior's approximate scale but cannot establish empirical coverage or justify narrow tails. The revised weekly case median increases from the prior 450 to 480 in response to the latest complete weeks and the case underprediction. The revised death median is 225 rather than the prior later-week 230, following the latest complete-week smoothing below. The bridge is now seven days instead of eight, so its median count is lower than the prior bridge despite the higher case rate. Dependence assumptions remain broadly persistent; every numerical scenario has been newly specified rather than shifting the old CSV by an anchor difference.

## Central rates, interventions, and uncertainty judgments

Cases: give the latest complete week twice the weight of the preceding week. (2 x 486 + 463) / 3 = (972 + 463) / 3 = 1,435 / 3 = **478.33 per week**, rounded to **480**. Deaths: (2 x 221 + 233) / 3 = (442 + 233) / 3 = 675 / 3 = **225 per week**. These weights are a judgment favoring recency while smoothing daily reporting. The first bridge uses 480 x 7 / 7 = **480 cases** and 225 x 7 / 7 = **225 deaths**. Use these marginal medians for each of the later seven-day intervals too.

The recent series supports an approximately stable central reporting pace. No turning point or sustained proportional growth is imposed. Ongoing community engagement and contact follow-up could reduce future reported additions through prevention; improved surveillance could also raise reported additions through more complete reporting. Uneven reach and access constraints allow persistence. Pharmaceutical activity is considered, but a rollout count or preparation announcement alone does not establish a product's effectiveness against the outbreak strain, national coverage, or a dated national effect. Consequently no numerical vaccination effect or treatment-related mortality reduction is imposed. Possible response benefits and lower reporting enter lower paths; persistent transmission, better reporting and catch-up enter upper paths. Effects already present in observed reporting are not applied a second time as a separate reduction.

The data are too thin to fit a defensible death-reporting lag distribution, intervention effect size, current backlog, national reporting-delay distribution, or empirical tail probabilities. The forecast is **judgmentally calibrated**, not a claim of demonstrated repeated-sample coverage. It uses recent observed rates, the scored prior endpoint, and reporting/access evidence to elicit a right-skewed predictive distribution. Relative death uncertainty is wider because reported outcomes can have additional delay uncertainty. Death paths are not fixed multiples of case paths.

The main elicited marginal quantile anchors are:

| Metric / interval | Q5 | Q25 | Q50 | Q75 | Q95 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Cases +1 | 280 | 410 | 480 | 610 | 940 |
| Cases +2 | 220 | 370 | 480 | 695 | 1170 |
| Cases +3 | 160 | 325 | 480 | 780 | 1370 |
| Cases +4 | 100 | 280 | 480 | 850 | 1600 |
| Deaths +1 | 115 | 185 | 225 | 305 | 540 |
| Deaths +2 | 85 | 165 | 225 | 350 | 660 |
| Deaths +3 | 60 | 150 | 225 | 380 | 790 |
| Deaths +4 | 35 | 130 | 225 | 435 | 1000 |

For +1, case Q5 is roughly three fifths of the center and Q95 roughly twice the center; death Q5 is roughly half the center and Q95 is 540 / 225 = **2.4** times the center. These spreads deliberately exceed ordinary independent daily count noise because uncertainty includes reporting and persistent conditions. The shorter bridge accounts for part of the reduction in absolute first-interval uncertainty from the prior; a single covered endpoint is not evidence of improved calibration. Later lower tails allow sustained decreases or reporting suppression, while later upper tails allow persistent higher counts and catch-up. The exact tail probabilities and spacing are judgment calls, not fitted estimates. All remaining grid values are explicit elicited inputs below, with dense central spacing and larger upper-tail gaps; there is no hidden interpolation formula.

## One joint distribution for all four intervals

Choose scenario r from 1 through 20, each with probability **1/20 = 5%**, jointly for both metrics and all four intervals. Let Nh denote the interval addition, S1 = N1, S2 = N1 + N2, S3 = S2 + N3, and S4 = S3 + N4. On every path cumulative count at horizon h is **anchor + Sh**.

A common scenario rank induces strong positive dependence across intervals and between case and death reporting. This represents persistent outbreak and reporting conditions. It is a judgmental approximation, not an estimated correlation. To allow some timing variation, exchange marginal ranks 9 and 10 in N2, and ranks 14 and 15 in N3, for each metric. N1 and N4 stay sorted. These limited exchanges avoid assuming that all marginal quantiles always add; independence would remove too much persistent uncertainty. The construction is coarse and has finite support, and its modest timing variation is a limitation.

The following tables are the complete numerical specification of the distribution. N columns are elicited inputs; S columns are hand-calculated running sums. All S columns are non-decreasing in row order, including the tie at S2 rows 9–10. Thus cumulative quantiles can be read directly in this order. All increments are non-negative, and cumulative deaths stay below cumulative cases on every paired path.

| r | Cases N1 | N2 | N3 | N4 | S2 | S3 | S4 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 280 | 220 | 160 | 100 | 500 | 660 | 760 |
| 2 | 330 | 270 | 210 | 150 | 600 | 810 | 960 |
| 3 | 360 | 310 | 250 | 195 | 670 | 920 | 1115 |
| 4 | 390 | 345 | 290 | 240 | 735 | 1025 | 1265 |
| 5 | 410 | 370 | 325 | 280 | 780 | 1105 | 1385 |
| 6 | 425 | 395 | 355 | 320 | 820 | 1175 | 1495 |
| 7 | 440 | 415 | 385 | 355 | 855 | 1240 | 1595 |
| 8 | 455 | 435 | 415 | 395 | 890 | 1305 | 1700 |
| 9 | 460 | 480 | 445 | 435 | 940 | 1385 | 1820 |
| 10 | 480 | 460 | 480 | 480 | 940 | 1420 | 1900 |
| 11 | 495 | 510 | 520 | 530 | 1005 | 1525 | 2055 |
| 12 | 515 | 545 | 570 | 590 | 1060 | 1630 | 2220 |
| 13 | 540 | 585 | 630 | 665 | 1125 | 1755 | 2420 |
| 14 | 570 | 635 | 780 | 750 | 1205 | 1985 | 2735 |
| 15 | 610 | 695 | 700 | 850 | 1305 | 2005 | 2855 |
| 16 | 660 | 770 | 875 | 975 | 1430 | 2305 | 3280 |
| 17 | 725 | 860 | 995 | 1130 | 1585 | 2580 | 3710 |
| 18 | 810 | 990 | 1150 | 1330 | 1800 | 2950 | 4280 |
| 19 | 940 | 1170 | 1370 | 1600 | 2110 | 3480 | 5080 |
| 20 | 1180 | 1450 | 1730 | 2040 | 2630 | 4360 | 6400 |

| r | Deaths N1 | N2 | N3 | N4 | S2 | S3 | S4 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 115 | 85 | 60 | 35 | 200 | 260 | 295 |
| 2 | 140 | 110 | 85 | 60 | 250 | 335 | 395 |
| 3 | 160 | 130 | 110 | 85 | 290 | 400 | 485 |
| 4 | 175 | 150 | 130 | 110 | 325 | 455 | 565 |
| 5 | 185 | 165 | 150 | 130 | 350 | 500 | 630 |
| 6 | 195 | 180 | 165 | 150 | 375 | 540 | 690 |
| 7 | 205 | 190 | 180 | 165 | 395 | 575 | 740 |
| 8 | 210 | 200 | 195 | 185 | 410 | 605 | 790 |
| 9 | 215 | 225 | 210 | 205 | 440 | 650 | 855 |
| 10 | 225 | 215 | 225 | 225 | 440 | 665 | 890 |
| 11 | 235 | 240 | 245 | 250 | 475 | 720 | 970 |
| 12 | 245 | 260 | 270 | 280 | 505 | 775 | 1055 |
| 13 | 260 | 285 | 300 | 320 | 545 | 845 | 1165 |
| 14 | 280 | 315 | 380 | 370 | 595 | 975 | 1345 |
| 15 | 305 | 350 | 335 | 435 | 655 | 990 | 1425 |
| 16 | 340 | 395 | 440 | 520 | 735 | 1175 | 1695 |
| 17 | 385 | 455 | 520 | 630 | 840 | 1360 | 1990 |
| 18 | 450 | 540 | 630 | 780 | 990 | 1620 | 2400 |
| 19 | 540 | 660 | 790 | 1000 | 1200 | 1990 | 2990 |
| 20 | 700 | 850 | 1040 | 1340 | 1550 | 2590 | 3930 |

## Mapping the paths to every CSV value

Use the lower inverse CDF: Q(p) is the smallest count with cumulative probability at least p. For twenty equally likely paths, requested percentiles 5, 10, ..., 95 are sorted positions 1, 2, ..., 19. The median is position 10, not an average of positions 10 and 11. Discreteness and ties mean inclusive central intervals may contain more than their nominal probability.

| CSV field | lo90 | lo80 | lo70 | lo60 | lo50 | lo40 | lo30 | lo20 | lo10 | median | hi10 | hi20 | hi30 | hi40 | hi50 | hi60 | hi70 | hi80 | hi90 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Percentile | 5 | 10 | 15 | 20 | 25 | 30 | 35 | 40 | 45 | 50 | 55 | 60 | 65 | 70 | 75 | 80 | 85 | 90 | 95 |
| Sorted position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |

For each new row, sort the corresponding N column and use its first nineteen values. N1 and N4 already follow row order; reverse the 9/10 exchange for N2 and the 14/15 exchange for N3. For cumulative rows, use S1 = N1 or the displayed S column in its existing row order and add **9,552 for cases** or **4,602 for deaths**. The tables therefore specify all 16 x 19 = **304** output quantile values, including intermediate interval bounds. The fixed issue date and interval table specify all remaining fields. There is no unstated fitting or rounding step after the explicit integer inputs.

Worked hand arithmetic:

- Case scenario 10: 480 + 460 = **940**; + 480 = **1,420**; + 480 = **1,900**. Cumulative medians are 9,552 + 480 = **10,032**; 9,552 + 940 = **10,492**; 9,552 + 1,420 = **10,972**; 9,552 + 1,900 = **11,452**. Adding the four marginal new medians would give 480 + 480 + 480 + 480 = 1,920, not the median sum 1,900.
- Death scenario 10: 225 + 215 = **440**; + 225 = **665**; + 225 = **890**. Cumulative medians are 4,602 + 225 = **4,827**; 4,602 + 440 = **5,042**; 4,602 + 665 = **5,267**; 4,602 + 890 = **5,492**. The sum of marginal medians is 225 + 225 + 225 + 225 = 900, not 890.
- Case scenario 14: 570 + 635 = 1,205; + 780 = **1,985**; + 750 = **2,735**. Hence cumulative +3 hi40 is 9,552 + 1,985 = **11,537**, while marginal new +3 hi40 is 700, from scenario 15 after sorting. For deaths, 280 + 315 = 595; + 380 = **975**; + 370 = **1,345**. Cumulative +3 hi40 is 4,602 + 975 = **5,577**, while new +3 hi40 is 335.
- Case +4 Q5: 280 + 220 = 500; + 160 = 660; + 100 = **760**; 9,552 + 760 = **10,312**. Q95: 940 + 1,170 = 2,110; + 1,370 = 3,480; + 1,600 = **5,080**; 9,552 + 5,080 = **14,632**.
- Death +4 Q5: 115 + 85 = 200; + 60 = 260; + 35 = **295**; 4,602 + 295 = **4,897**. Q95: 540 + 660 = 1,200; + 790 = 1,990; + 1,000 = **2,990**; 4,602 + 2,990 = **7,592**.
- At +1, every cumulative quantile is exactly anchor plus matching new quantile. Examples: cases lo50 9,552 + 410 = **9,962**, cases hi90 9,552 + 940 = **10,492**; deaths lo50 4,602 + 185 = **4,787**, deaths hi90 4,602 + 540 = **5,142**. The identical anchor-addition operation applies to all nineteen entries. Some later tail quantiles also happen to add because those ranks persist, but general quantile addition is not assumed.

New-count central 90% widths increase with lead time: cases **940 - 280 = 660; 1,170 - 220 = 950; 1,370 - 160 = 1,210; 1,600 - 100 = 1,500**; deaths **540 - 115 = 425; 660 - 85 = 575; 790 - 60 = 730; 1,000 - 35 = 965**. All intervals now have the same duration, so the widening reflects lead-time uncertainty rather than different interval lengths.

Cumulative central 90% widths are scenario-19 sums minus scenario-1 sums, since the anchor cancels. Cases: **660; 2,110 - 500 = 1,610; 3,480 - 660 = 2,820; 5,080 - 760 = 4,320**. Deaths: **425; 1,200 - 200 = 1,000; 1,990 - 260 = 1,730; 2,990 - 295 = 2,695**. Positive dependence accumulates uncertainty about persistent conditions instead of averaging it away.

## Manual self-check and limitations

Output files are `forecasts/numbers/2026-10-20.csv` and `reasoning/2026-10-20_numbers-forecast.md`. Discovery found no same-date files, so no version suffix was needed. The prior mounted files are preserved.

The CSV header matches the requested header exactly. It contains **2 metrics x 2 types x 4 horizons = 16 data rows**, each with nineteen ordered, non-negative integer quantiles. The +1 new row covers the entire seven-day anchor bridge, and +2 through +4 each cover seven days. The path tables, their running sums, and anchor additions were checked by hand against the CSV, including the rank exchanges. Every cumulative quantile is at least its anchor and is non-decreasing across horizons because each path has non-negative increments. All nineteen +1 cumulative quantiles for each metric equal anchor plus matching new quantiles. No numerical validation code was run.

These nominal central 10% through 90% intervals are exact marginal quantiles of the stated approximation. One scored prior horizon cannot establish empirical calibration. The finite scenario grid, elicited tails, strongly persistent dependence, uncertain reporting delays, and unavailable intervention effect estimates remain material limitations. None is resolved by adding unobserved counts to the anchor or making a clinical or biological implementation assumption.
