# DRC reported confirmed counts: 2026-10-20

This is a population-level forecast of reported confirmed cases and reported confirmed deaths, kept as separate targets. All forecast arithmetic, date differences, path sums, quantile sorting and checks were done by hand. Tools only listed, searched, read or wrote files; no calculation scripts, calculators, simulations, internet access or Git commands were used. Evidence use is confined to surveillance and high-level public-health findings. Operational biological and clinical material is excluded from the reasoning and artifacts.

## Runtime frame and anchor

The runtime contract supplies forecast_date **2026-10-20** and information cutoff **2026-10-20T00:35:36Z**. Repository access dates are not publication dates. All findings used below were published by October 19; material with uncertain publication eligibility is not needed for this forecast.

The reference is `data/processed/DRC_numerical_data_daily.csv`, specifically `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. Its last eligible reporting date is **2026-10-18**, with both targets present: **9,552 cases and 4,602 deaths**. These are the respective anchors. Suspected cases, suspected deaths and recovered counts are not added to either target. The metadata identifies this observation as an INSP fallback; the summary report histories identify the October 18 report as published October 19, before cutoff. There is no October 19 target observation in the supplied series.

October 20 is Tuesday. The first four Sundays strictly after it are October 25, November 1, November 8 and November 15. Hand date differences from October 18: 25 - 18 = **7**; 31 - 18 + 1 = **14**; 31 - 18 + 8 = **21**; 31 - 18 + 15 = **28**.

| Horizon | horizon_date | days_from_anchor | Dates covered by new, inclusive | Length |
|---|---|---:|---|---:|
| +1 | 2026-10-25 | 7 | October 19-25 | 7 days |
| +2 | 2026-11-01 | 14 | October 26-November 1 | 7 days |
| +3 | 2026-11-08 | 21 | November 2-8 | 7 days |
| +4 | 2026-11-15 | 28 | November 9-15 | 7 days |

The first interval is the anchor-to-Sunday bridge, including the unreported time before issue. Its length happens to be seven days; it is not the five days from issue to Sunday.

## Evidence read and interpretation

Directory discovery covered the requested processed data, context, spread, NPI, pharma, web-research and mobility directories, plus reasoning and prior_forecasts. The aggregate summaries contain October updates and supersede the named September run outputs for this purpose. The only mounted prior is October 13. No same-date output existed, so no rerun suffix is needed. Sources are frozen repository evidence, not independently verified live reports.

1. **National numerical series:** `data/processed/DRC_numerical_data_daily.csv`, including the final September-October rows and header. Every observed national confirmed count used in the calculations below comes from this file. Missing October 7 and 8 target cells are not zeros. Complete endpoint differences avoid imputing them.
2. **Provenance and disagreement:** `data/processed/DRC_numerical_data_daily_metadata.json`, latest-value fields, current fallback and selected conflict records. The upstream latest-value fields stop October 16 at 9,415 cases and 4,536 deaths, whereas the combined reference continues through October 18 at 9,552 and 4,602. That is a coverage-date difference. A recorded October 1 parser conflict gives 4 cases and 2 deaths against retained national totals of 8,376 and 4,042. These competing parser values are not used. The processed national series governs every target count.
3. **Context:** recent entries in `data/context-summaries/context_summary.json`, with reporting days October 16-18 and publication dates October 17-19. They describe continuing resource constraints, community resistance in Wamba, refusal of team access in Isiro, a demonstration affecting movement in Ituri, and weaknesses in health-service capacity. One October 18 location is internally inconsistent between Tshopo and Beni; it supplies no location-specific adjustment. These findings support uncertainty about sustained response and reporting, without providing a numerical national effect.
4. **Within-DRC spread:** recent DRC entries in `data/spread-summaries/spread_summary.json`. The October 16 report, published October 17, presents Wapinda/Nord Ubangi as newly affected, while another part dates the event to September. The introduction date is therefore unresolved. This qualitative evidence of geographic persistence argues against assuming uniform national improvement. Local counts are not added to national totals, and other-country entries are not used.
5. **NPI status:** recent high-level activity findings in `data/npi-summaries/npi_summary.json`, including October outreach in Bas-Uele, October 15 outreach in Oicha displacement settings, and October 18 response-capacity status published October 19. Continued community engagement and functioning capacity in some locations allow improvement within the forecast window. Activity reports do not identify a national causal reduction or demonstrate that improvement is uniform.
6. **Pharmaceutical status:** selected October 14-18 entries in `data/pharma-summaries/pharma_summary.json`, published October 15-19. They describe uneven staff vaccination, continuing capacity/resource constraints, and a project still in preparation on October 18. Unspecified vaccination is not automatically classified as Ebola-specific. Only high-level status is used, with technical material excluded. The pharmaceutical topic/direction fields in `data/web_research/effectiveness_summary.json` remain `too_early`. These findings neither establish a national coverage-effect relationship nor justify excluding all benefit during the next four weeks. Possible improvement enters lower paths; no fixed vaccine or therapeutic discount is imposed.
7. **Acceptance:** `data/web_research/acceptance_summary.json`, selected latest DRC entries. October 15 Tchomia reporting describes low service use and perceived complacency without measuring Ebola-specific avoidance; October 16 Kisangani reporting records an appeal for cooperation, not demonstrated improvement; October 19 Bunia reporting describes stigma without estimating its prevalence or trend. These mixed qualitative observations are not a national uptake proportion.
8. **Effectiveness:** the latest DRC population-level entry in `data/web_research/effectiveness_summary.json`, published October 15, reports local improvement in Tchomia, attributed by local authorities to combined efforts. It is not an evaluation of a particular intervention and does not establish that all transmission has ended. This allows lower-count scenarios but does not override continued national additions. Pharmaceutical topic/status fields were read separately from mixed technical descriptions.
9. **Other findings:** the latest selected entries in `data/web_research/other_findings_summary.json`, published October 16-19, distinguish financing announcements from verified expenditure and financial-transparency concerns from proven loss of funds. They support uncertain implementation capacity, not a deterministic disruption multiplier. No funding allegation is treated as an established loss of resources.
10. **Flexible research:** selected latest entries in `data/web_research/flexible_summary.json`. The October 13 World Bank account describes coordination support; it provides no measured effect on reported counts. The October 16 author-hosted forecasting manuscript summary emphasizes dependence of uncertainty on weakly informed reporting assumptions and target-specific forecast performance. It does not validate this forecast or supply a transferable correction to reported counts. Undated material and estimates of unreported outbreak size are not incorporated.
11. **Mobility:** `data/processed/README_bdbv2026_mobility_data.md`, the manifest header in `data/raw/bdbv2026_mobility_data/manifest.json`, and the header/initial rows of `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/raw/drc-bvd_ituri-cohort_subscriber-days-2026_06_08-v1.0-external.csv`. The inventory identifies the latest short-trip cohort window as ending June 8, relocations as ending April, displacement observations as ending in 2025, road routing as static, and border means as lacking a specified averaging window. The raw cohort values are subscriber presence days, not population flows. The review also documents missingness, repeated origin profiles and a direction ambiguity in older relocation matrices. There is no defensible October national-count multiplier; mobility contributes structural uncertainty only. No spillover forecast is made.
12. **Prior artifacts:** `reasoning/2026-10-13_numbers-forecast.md` and `prior_forecasts/numbers/2026-10-13.csv`. Their assumptions are reassessed against the current series below; their earlier source claims are not substituted for current source readings.

The principal disagreements are provenance/parser conflicts, the unresolved timing of the newly affected province, and qualitative improvement claims that do not describe the national series' recent near-level additions. None changes the authoritative count series. No local summary totals, rumours or under-ascertainment assumptions are used to increase the anchor.

## Recent dynamics and central forecast: hand arithmetic

Comparable Sunday endpoints give four complete weekly intervals:

| Date | Confirmed cases | Confirmed deaths |
|---|---:|---:|
| 2026-09-20 | 7733 | 3732 |
| 2026-09-27 | 8116 | 3924 |
| 2026-10-04 | 8603 | 4148 |
| 2026-10-11 | 9066 | 4381 |
| 2026-10-18 | 9552 | 4602 |

Case additions: 8116 - 7733 = **383**; 8603 - 8116 = **487**; 9066 - 8603 = **463**; 9552 - 9066 = **486**. Latest weekly change: (486 - 463)/463 = 23/463, approximately **+5.0%**. The preceding change was (463 - 487)/487 = -24/487, approximately **-4.9%**. Alternating small changes do not establish a sustained growth or decline rate.

Two-week case average: (463 + 486)/2 = 949/2 = **474.5/week**. Four-week average: (383 + 487 + 463 + 486)/4 = 1819/4 = **454.75/week**. The recent two-week daily average is 474.5/7 = **67 11/14**, approximately **67.79/day**.

Death additions: 3924 - 3732 = **192**; 4148 - 3924 = **224**; 4381 - 4148 = **233**; 4602 - 4381 = **221**. Latest weekly change: (221 - 233)/233 = -12/233, approximately **-5.2%**. Two-week average: (233 + 221)/2 = 454/2 = **227/week**, or 227/7 = **32 3/7/day**. Four-week average: (192 + 224 + 233 + 221)/4 = 870/4 = **217.5/week**. The small recent dip is not sufficient evidence for a sustained decrease in deaths.

Recent daily reporting check, from October 11 through October 18 endpoints: case differences are **78, 68, 65, 71, 67, 40, 97**. Sum by hand: 78 + 68 = 146; +65 = 211; +71 = 282; +67 = 349; +40 = 389; +97 = **486**. The last two days give 40 + 97 = **137**, so the high final day is not taken alone as a new daily rate. Death differences are **29, 31, 37, 32, 26, 25, 41**: 29 + 31 = 60; +37 = 97; +32 = 129; +26 = 155; +25 = 180; +41 = **221**.

Earlier missing-day check: October 9 minus October 6 is 8914 - 8728 = **186 cases over three days**, and 4315 - 4205 = **110 deaths over three days**. These are not single-day increases. There is insufficient evidence to identify a specific backlog component, estimate reporting delays, or quantify changes in ascertainment. The final report may still be revised; no invented correction is applied. Backlogs, surveillance changes and right-truncation enter predictive uncertainty rather than reconstructed incidence.

**Judgment J1, central case level:** emphasize the recent two-week average and round 67 11/14/day to **68/day**. Thus 68 x 7 = **476 cases** for each interval's marginal median. This places the forecast close to the two latest weekly additions and modestly above the four-week average. No turning date or fitted intervention coefficient is imposed.

**Judgment J2, central death level:** independently round the two-week death rate, 32 3/7/day, to **32/day**. Thus 32 x 7 = **224 deaths** for each interval's marginal median. Deaths are forecast from their own reported series; there is no contemporaneous case-fatality multiplier. Different timing of outcomes and reporting permits the metrics to move differently.

**Judgment J3, level persistence:** hold these marginal medians over four weeks. Response activity and local improvement could lower future counts, while geographic persistence, resistance and resource uncertainty could raise them. The evidence supports uncertainty around a level central forecast better than a predetermined national turning point.

## Prior comparison and update

The October 13 forecast anchored October 10 at **8,978 cases and 4,336 deaths**. Its October 18 horizon has now passed and has an exact observation in the current reference series. The other three prior horizon dates are still future at this issue and are not scored.

Observed eight-day bridge additions: 9552 - 8978 = **574 cases** and 4602 - 4336 = **266 deaths**. Prior new medians were **512** and **256**, giving observed-minus-predicted errors of 574 - 512 = **+62 cases** and 266 - 256 = **+10 deaths**. Relative to prediction: 62/512 = 31/256, approximately **12.1%**, and 10/256 = 5/128, approximately **3.9%**. Prior cumulative medians were **9,490** and **4,592**, with the same absolute errors.

Cases were above the prior 60th percentile of **560** but below its 65th percentile of **600**: outside the central 20% interval, inside the central 30%. Deaths were above the median **256** but below the 55th percentile **270**: inside the central 10%. Both were inside all broader central intervals. For example, prior central 90% new intervals were **240-1140 cases** and **100-665 deaths**. This is one paired outcome, not enough to establish empirical interval calibration.

The case median is updated upward from the prior seven-day **448** to **476**: 476 - 448 = **28**, and 28/448 = **6.25%**. The prior case underprediction and new two-week level support this modest increase; the full 12.1% bridge error is not extrapolated. Deaths remain at **224/week**. The bridge is now seven days instead of eight, so the prior first-interval medians of 512 and 256 should not be compared directly with the new first-interval medians without accounting for duration. The first-interval death tails are correspondingly smaller, while later tails remain broad. One covered outcome does not justify aggressively tightening uncertainty.

## Joint predictive distribution

**Judgment J4, probability construction:** use **20 equally probable complete scenarios**, each with probability **5%**. Select a scenario once, and use its four case increments and four death increments. The tables below fully specify this finite joint predictive distribution. The probabilities and the N entries are explicitly elicited forecast assumptions, not fitted or observed quantiles. There is no hidden interpolation or computational estimation.

**Judgment J5, calibration and uncertainty:** scenario spacing is judgmentally calibrated to the recent weekly level, short-term reporting variation, the prior observed error, and persistent uncertainty in response and reporting. The data do not support a claim of empirically demonstrated coverage. The first-interval case 5th/95th endpoints **220/1120** correspond to 220/7 = **31 3/7/day** and 1120/7 = **160/day**, around the central 68/day. Death endpoints **90/610** correspond to **12 6/7/day** and **87 1/7/day**, around 32/day. These are deliberately much broader than the variation across the few observed recent weeks, because those weeks cannot identify future structural or reporting shocks.

Later lower scenarios allow sustained improvement and/or fewer reports arriving by the horizon; upper scenarios allow growth and reporting catch-up. Lower response scenarios include potential benefits from ongoing NPI and pharmaceutical activity, without assuming a measured effect size. Non-negativity limits the lower side, so the upper side is longer. Later weekly intervals widen as uncertainty about continued reporting and the national trajectory accumulates. The exact interior nodes in the tables are smooth elicited gradations between these possibilities, with local rank reversals specified next; their fine spacing is not asserted to be empirically precise.

**Judgment J6, dependence:** the shared scenario imposes strong positive dependence between intervals and between metrics. Persistent response/reporting conditions dominate, but small rank reversals in interval 2 allow week-specific reporting variation. Dependence is assumed, not estimated. For cases the central scenario's second increment is **466**, while the marginal second-interval median is **476**; the difference is **10**. For deaths the corresponding values are **219** and **224**, a difference of **5**. These modest judgmental perturbations prevent treating cumulative marginal quantiles as sums of matching increment quantiles. Other adjacent reversals follow the same principle. All complete paths have non-negative increments and paired death totals below paired case totals.

For each scenario, S1 = N1; S2 = N1 + N2; S3 = S2 + N3; S4 = S3 + N4. Cumulative count at horizon h is the metric's anchor + Sh. The S columns below are the hand-addition ledger.

| Case scenario | N1 | N2 | N3 | N4 | S2 | S3 | S4 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 220 | 160 | 100 | 50 | 380 | 480 | 530 |
| 2 | 270 | 200 | 140 | 80 | 470 | 610 | 690 |
| 3 | 310 | 250 | 180 | 120 | 560 | 740 | 860 |
| 4 | 345 | 240 | 220 | 170 | 585 | 805 | 975 |
| 5 | 375 | 310 | 260 | 220 | 685 | 945 | 1165 |
| 6 | 400 | 300 | 300 | 260 | 700 | 1000 | 1260 |
| 7 | 425 | 380 | 350 | 320 | 805 | 1155 | 1475 |
| 8 | 445 | 370 | 390 | 380 | 815 | 1205 | 1585 |
| 9 | 460 | 476 | 440 | 430 | 936 | 1376 | 1806 |
| 10 | 476 | 466 | 476 | 476 | 942 | 1418 | 1894 |
| 11 | 495 | 540 | 500 | 520 | 1035 | 1535 | 2055 |
| 12 | 520 | 530 | 570 | 600 | 1050 | 1620 | 2220 |
| 13 | 555 | 630 | 650 | 720 | 1185 | 1835 | 2555 |
| 14 | 600 | 620 | 760 | 860 | 1220 | 1980 | 2840 |
| 15 | 650 | 720 | 880 | 1030 | 1370 | 2250 | 3280 |
| 16 | 720 | 820 | 1040 | 1240 | 1540 | 2580 | 3820 |
| 17 | 810 | 970 | 1260 | 1530 | 1780 | 3040 | 4570 |
| 18 | 940 | 1170 | 1560 | 1940 | 2110 | 3670 | 5610 |
| 19 | 1120 | 1460 | 1990 | 2560 | 2580 | 4570 | 7130 |
| 20 | 1400 | 1900 | 2650 | 3520 | 3300 | 5950 | 9470 |

| Death scenario | N1 | N2 | N3 | N4 | S2 | S3 | S4 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 90 | 60 | 25 | 10 | 150 | 175 | 185 |
| 2 | 115 | 80 | 45 | 20 | 195 | 240 | 260 |
| 3 | 140 | 110 | 65 | 35 | 250 | 315 | 350 |
| 4 | 160 | 100 | 90 | 55 | 260 | 350 | 405 |
| 5 | 180 | 145 | 115 | 80 | 325 | 440 | 520 |
| 6 | 193 | 140 | 140 | 105 | 333 | 473 | 578 |
| 7 | 205 | 185 | 165 | 135 | 390 | 555 | 690 |
| 8 | 214 | 180 | 190 | 165 | 394 | 584 | 749 |
| 9 | 218 | 224 | 210 | 195 | 442 | 652 | 847 |
| 10 | 224 | 219 | 224 | 224 | 443 | 667 | 891 |
| 11 | 237 | 260 | 240 | 245 | 497 | 737 | 982 |
| 12 | 250 | 255 | 285 | 310 | 505 | 790 | 1100 |
| 13 | 270 | 310 | 340 | 385 | 580 | 920 | 1305 |
| 14 | 295 | 300 | 410 | 480 | 595 | 1005 | 1485 |
| 15 | 330 | 370 | 500 | 600 | 700 | 1200 | 1800 |
| 16 | 375 | 440 | 610 | 750 | 815 | 1425 | 2175 |
| 17 | 430 | 535 | 760 | 950 | 965 | 1725 | 2675 |
| 18 | 505 | 670 | 960 | 1240 | 1175 | 2135 | 3375 |
| 19 | 610 | 880 | 1260 | 1660 | 1490 | 2750 | 4410 |
| 20 | 780 | 1180 | 1710 | 2300 | 1960 | 3670 | 5970 |

Examples of the ledger arithmetic: case scenario 10 gives 476 + 466 = **942**; 942 + 476 = **1418**; 1418 + 476 = **1894**. Case scenario 19 gives 1120 + 1460 = **2580**; +1990 = **4570**; +2560 = **7130**. Death scenario 10 gives 224 + 219 = **443**; +224 = **667**; +224 = **891**. Death scenario 19 gives 610 + 880 = **1490**; +1260 = **2750**; +1660 = **4410**. All other S cells use these same visible successive additions.

## Traceability of every CSV value

Use the generalized inverse quantile Q(p): the smallest integer with cumulative probability at least p. For 20 equal-probability scenarios, the requested percentiles are sorted observations 1 through 19. The median is observation 10, not the average of observations 10 and 11. Scenario 20 supplies the highest 5% probability mass but is beyond the requested 95th percentile. Discrete closed intervals can have coverage above their nominal central percentage because endpoint atoms are included.

| Field | lo90 | lo80 | lo70 | lo60 | lo50 | lo40 | lo30 | lo20 | lo10 | median | hi10 | hi20 | hi30 | hi40 | hi50 | hi60 | hi70 | hi80 | hi90 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Percentile | 5 | 10 | 15 | 20 | 25 | 30 | 35 | 40 | 45 | 50 | 55 | 60 | 65 | 70 | 75 | 80 | 85 | 90 | 95 |
| Sorted rank | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |

For either metric's **new** rows, N1, N3 and N4 are already sorted by scenario number. Copy their first 19 values to the respective CSV quantile fields. N2 sorts in scenario order **1, 2, 4, 3, 6, 5, 8, 7, 10, 9, 12, 11, 14, 13, 15, 16, 17, 18, 19, 20**; retain the first 19. This specifies the source of every new quantile.

For **cumulative** rows, S1=N1 and S2, S3, S4 are already sorted by scenario number. For quantile rank r, use Sh in scenario r and add **9552 for cases** or **4602 for deaths**. This maps every cumulative quantile to a particular hand-calculated scenario sum plus the observed anchor. No marginal-quantile addition or further rounding is performed. The dates, DRC label, metric/type labels and horizon indices follow the frame table; these rules account for every CSV cell.

Hand median additions:

- Cases: 9552 + 476 = **10028**; 9552 + 942 = **10494**; 9552 + 1418 = **10970**; 9552 + 1894 = **11446**.
- Deaths: 4602 + 224 = **4826**; 4602 + 443 = **5045**; 4602 + 667 = **5269**; 4602 + 891 = **5493**.
- Summing case marginal medians at +2 would give 9552 + 476 + 476 = **10504**, which is **10** above the actual cumulative median. For deaths, 4602 + 224 + 224 = **5050**, which is **5** above the actual cumulative median. This demonstrates the effect of the specified joint dependence.
- Interior checks: case +2 lo10 = 9552 + 936 = **10488**; case +4 hi10 = 9552 + 2055 = **11607**; death +3 lo30 = 4602 + 555 = **5157**; death +4 hi20 = 4602 + 1100 = **5702**.

Central 90% endpoints and widths:

| Metric/type | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| Cases new | 220-1120 | 160-1460 | 100-1990 | 50-2560 |
| Cases cumulative | 9772-10672 | 9932-12132 | 10032-14122 | 10082-16682 |
| Deaths new | 90-610 | 60-880 | 25-1260 | 10-1660 |
| Deaths cumulative | 4692-5212 | 4752-6092 | 4777-7352 | 4787-9012 |

Case new widths: 1120 - 220 = **900**; 1460 - 160 = **1300**; 1990 - 100 = **1890**; 2560 - 50 = **2510**. Death new widths: 610 - 90 = **520**; 880 - 60 = **820**; 1260 - 25 = **1235**; 1660 - 10 = **1650**.

Case cumulative widths: 10672 - 9772 = **900**; 12132 - 9932 = **2200**; 14122 - 10032 = **3890**; 16682 - 10082 = **6600**. Death cumulative widths: 5212 - 4692 = **520**; 6092 - 4752 = **1340**; 7352 - 4777 = **2575**; 9012 - 4787 = **4225**. Persistent common uncertainty accumulates; it is not reduced as though interval errors were independent.

## Manual self-check and limitations

The CSV has **2 metrics x 2 types x 4 horizons = 16 data rows**, with the exact requested header and 19 ordered quantile fields per row. The forecast and anchor dates, four Sundays, days_from_anchor and new-interval definitions match the runtime frame. Every quantile is a non-negative integer. First-horizon cumulative values are exactly anchor + the corresponding first-horizon new values. Later cumulative values come from path sums; their columns are at least the anchor and non-decreasing across horizons. These properties also follow directly from non-negative complete-path increments. The N2 rank mapping, sum ledgers and anchor additions were checked by hand against the written CSV.

Evidence is too thin to estimate a causal intervention effect, a contemporary national mobility coefficient, a reporting-delay distribution, time-varying ascertainment, an empirical covariance matrix, or demonstrated interval coverage. The scenario probabilities are transparent judgmental approximations, with only one newly evaluable prior horizon. Sparse evidence does permit a cautious national forecast of reported counts, but not claims of calibrated tail accuracy established from data. Revision-driven negative net cumulative changes are not modelled; paths assume non-negative reported additions as required here.

Outputs: `forecasts/numbers/2026-10-20.csv` and `reasoning/2026-10-20_numbers-forecast.md`. This forecasts reported confirmed counts only, not curve-shape-change probabilities, spillover, or under-ascertainment.
