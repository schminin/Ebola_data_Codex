# DRC reported confirmed counts forecast, 2026-10-27

## Scope, cutoff, and sources actually read

Forecast date: **2026-10-27**. Shared information cutoff: **2026-10-27T00:39:54Z**, from the pipeline contract and `run-context.json`. `bundle-metadata.json` gives the same frozen-bundle availability time. The target is DRC reported confirmed cases and reported confirmed deaths, separately. This artifact does not estimate infections, under-ascertainment, spillover, or a curve-shape event.

Repository discovery and reads used:

- `data/processed/DRC_numerical_data_daily.csv`: the complete mounted national reference series, through October 24. Every observed case/death count below comes from its `national_cumulative_confirmed_cases` or `national_cumulative_confirmed_deaths` column unless explicitly described as a conflicting metadata extraction or a prior forecast.
- `data/processed/DRC_numerical_data_daily_metadata.json`: the opening source-coverage fields, combined-series/fallback section, October 22–24 fallback records, and final October extraction-conflict records. Only surveillance provenance was used; linked sources were not fetched.
- `data/processed/outdated_INSP_reports.csv`: replacement history, including an October 1 report replaced on October 4.
- `reasoning/2026-10-20_numbers-forecast.md`: the newest and only mounted prior reasoning, read in full as a modeling prior, not treated as a newly verified source for older external findings.
- `prior_forecasts/numbers/2026-10-20.csv`: the mounted prior forecast, read for the comparison below.
- `run-context.json` and `bundle-metadata.json`: runtime and frozen-input availability.

Discovery found numerical/provenance data only, with no mounted epidemiological narrative or intervention-effect summary. Other-country data were not used. No internet, biological-methods material, diagnostic or clinical instructions, or external background outbreak counts were used. All calculations, sorting, and checks were performed by hand. Tools only discovered, read, and wrote literal files; no script or code calculated forecast values or intermediate quantities.

All observations used are dated before the issue time and are in the frozen bundle. Separate publication timestamps are unavailable for some rows; bundle availability supplies the cutoff provenance. The metadata's stale July `checked_at` timestamp is not interpreted as the publication time of October data. No October 25–27 count is inferred to be an observed count.

The metadata's upstream national-series coverage ends October 21 at **9,765 cases / 4,727 deaths**. Its fallbacks extend the reference to October 22 (**9,816 / 4,757**), October 23 (**9,876 / 4,803**), and October 24 (**9,964 / 4,841**). This is a coverage difference, not a same-date disagreement. Actual conflicts in the read metadata include October 11 cases **9,065** versus the reference **9,066**, and October 4, 5, and 6 parser counts of **4 cases / 2 deaths** versus reference values **8,603/4,148**, **8,665/4,178**, and **8,728/4,205**, respectively. The reference CSV governs throughout. These conflicts and the replacement history support retaining reporting uncertainty; they do not justify substituting the parser values.

## Anchor and interval calendar

The latest date on or before cutoff reporting either requested cumulative metric is **2026-10-24**. Both are present, so the anchors are **9,964 confirmed cases** and **4,841 confirmed deaths**, with no older-value carry-forward.

| Horizon | Sunday | Days from anchor | Dates included in new reports |
|---|---|---:|---|
| +1 | 2026-11-01 | 8 | October 25–November 1 |
| +2 | 2026-11-08 | 15 | November 2–8 |
| +3 | 2026-11-15 | 22 | November 9–15 |
| +4 | 2026-11-22 | 29 | November 16–22 |

Calendar arithmetic: October 24 to October 31 is **7** days, then one more to November 1 gives **8**; successive Sundays give 8 + 7 = **15**, 15 + 7 = **22**, and 22 + 7 = **29**. These are the first four Sundays strictly after October 27. The first new-count interval bridges eight days after the anchor, including unreported days before issue; it is not merely the five days after forecast_date. Later increments are each seven days. Targets concern report dates, not onset dates.

## Dynamics and the prior forecast comparison

Use complete seven-day windows ending on the latest available weekday, Saturday:

| Interval | Cases | Deaths |
|---|---:|---:|
| October 3–10 | 8,978 − 8,544 = **434** | 4,336 − 4,114 = **222** |
| October 10–17 | 9,455 − 8,978 = **477** | 4,561 − 4,336 = **225** |
| October 17–24 | 9,964 − 9,455 = **509** | 4,841 − 4,561 = **280** |

Cases rose by 477 − 434 = **43**, then 509 − 477 = **32**. Deaths rose by 225 − 222 = **3**, then 280 − 225 = **55**. The death increase warrants raising its reporting level independently of cases. The case rise is modest and depends on window alignment: the three most recent complete Sunday windows were September 27–October 4, October 4–11, and October 11–18, with cases 8,603 − 8,116 = **487**, 9,066 − 8,603 = **463**, and 9,552 − 9,066 = **486**; deaths were 4,148 − 3,924 = **224**, 4,381 − 4,148 = **233**, and 4,602 − 4,381 = **221**. Overlapping windows are not independent observations.

The latest six-day changes, October 18–24, are 9,964 − 9,552 = **412 cases** and 4,841 − 4,602 = **239 deaths**. Cases average 412/6 = **68 2/3 per day**, consistent with a broadly stable recent reporting level. Deaths average 239/6 = **39 5/6 per day**, above the previous weekly level. This supports an upward death-level update, but there is only one elevated complete week, insufficient to establish persistent exponential growth. The forecast shrinks that latest week toward the two preceding weeks; persistence of the higher level remains well within the forecast intervals.

Short report-to-report variability is substantial: October 16–17 adds 9,455 − 9,415 = **40 cases**, followed by October 17–18 adding 9,552 − 9,455 = **97**. October 7–8 are blank for both target metrics; October 6–9 adds 8,914 − 8,728 = **186 cases** and 4,315 − 4,205 = **110 deaths** over three days, not one. A historical large reporting jump, July 21–22, is 2,905 − 2,536 = **369 cases** and 1,269 − 1,033 = **236 deaths**. These gaps, jumps, and extraction conflicts show why daily changes cannot be read literally as changes in transmission. They do not establish which reports represent backlog releases or surveillance expansion. The bundle cannot identify reporting-delay distributions, right-truncation, or changes in ascertainment, so no numerical correction is applied.

The mounted October 20 forecast's first horizon, **October 25**, has elapsed in calendar time, but the reference stops on **October 24**. Therefore **no prior horizon can be scored against an observed endpoint**. The other prior horizons, November 1, 8, and 15, are still future at this issue time. Missing October 25 data are not zero reports, and October 24 is not substituted as the Sunday observation.

A partial comparison is nevertheless informative. The prior October 18 anchors were **9,552 / 4,602**, and its seven-day +1 new medians were **480 / 225**, giving cumulative medians **10,032 / 4,827**. By October 24, six of those seven days had added **412 / 239**. Cases remain 480 − 412 = **68** below the prior seven-day median; deaths already exceed theirs by 239 − 225 = **14**. As a rate-only diagnostic, the prior case median allocates 480 × 6/7 = 2,880/7 = **411 3/7** reports to six days, close to 412. The analogous death amount is 225 × 6/7 = 1,350/7 = **192 6/7**, below 239 by **46 1/7**. These prorated figures are not prior six-day quantiles and are not used to claim coverage or a forecast score.

Accordingly, I retain the prior's broad uncertainty and persistent-scenario structure, update the anchor and eight-day bridge, keep the case level close to the prior, and raise the independent death level. I do not narrow intervals on the basis of an unobserved endpoint. The prior reasoning's earlier validation refers to another vintage; it is not an additional independently scored outcome in this run.

## Central levels, interventions, and judgmental calibration

The three complete Saturday windows give cases (434 + 477 + 509)/3 = (911 + 509)/3 = **1,420/3 = 473 1/3 per week**, rounded to the nearest five, **475**. Deaths separately give (222 + 225 + 280)/3 = (447 + 280)/3 = **727/3 = 242 1/3 per week**, rounded upward to **245**. Upward rather than nearest-five rounding for deaths is a small judgmental adjustment toward the latest elevated week. Multiples of five limit spurious precision. Relative to the prior full-week medians, cases change by 475 − 480 = **−5**, while deaths change by 245 − 225 = **+20**. The small case difference is a smoothing-window effect, not a projected turning point.

The first bridge has case median 475 × 8/7 = **3,800/7 = 542 6/7**, rounded to **545**; its death median is 245 × 8/7 = **1,960/7 = 280**. Later new-count marginal medians are **475 cases** and **245 deaths** each week. The higher first medians reflect the eight-day duration, not an imposed decline afterward. A constant future median level is a conservative smoothing judgment given the recent reversals and weak trend identification. No new turning point or compounding growth rate is imposed.

Death forecasts use their own reported series, not a fixed proportion of projected cases. The latest death increase may reflect earlier case activity or reporting timing, but the bundle cannot distinguish them. A cohort fatality estimate or explicit case-to-death lag model is not defensible from these aggregate data alone.

No mounted source quantifies the reach, timing, or population-level effect of pharmaceutical or other interventions during this forecast window. Existing effects may already contribute to the observed reporting levels. Future intervention benefits or disruptions remain among the possible causes of lower or higher scenario counts. Neither an intervention-specific benefit nor an assumption that interventions have no effect is imposed without evidence.

The requested interval probabilities are quantiles of the explicit predictive distribution below. Their calibration is **judgmental**, informed by recent window variability, reporting gaps, extraction disagreements, historical jumps, and the prior's partial comparison. Empirical coverage at nine levels cannot be established from this bundle; nominal probabilities must not be mistaken for demonstrated repeated-sample calibration. The broader prior scenario scale is retained rather than estimated from just three relatively smooth weekly totals. Increasing later spread allows sustained changes in reported activity and response effects. The first bridge's spread is enlarged for its extra day and the unreported interval before issue.

## One joint predictive distribution

Select integer **k** uniformly from **−9,−8,...,10**, twenty scenarios with probability **1/20 = 5%** each. Let **e = +1 for odd k, −1 for even k**. Share k and e across all four intervals and both metrics. Define new counts by:

| Metric | N1 | N2 | N3 | N4 |
|---|---|---|---|---|
| Cases | 545 + 25k + 50e | 485 + 30k − 50e | 475 + 40k + 80e | 475 + 40k − 80e |
| Deaths | 280 + 12k + 24e | 249 + 12k − 20e | 245 + 20k + 40e | 245 + 20k − 40e |

All coefficients are explicit modeling judgments, not fitted epidemiological parameters. Common k represents persistent differences in reporting level and future trend, giving strong positive dependence across intervals. Alternating e terms allow reports to shift between adjacent intervals and change marginal ranks. Shared k also allows cases and deaths to move together without deriving either count from the other. The exact alternation is an approximation, not an identified reporting-delay process.

For the eight-day bridge, the prior's case coefficients 20 and 40 are duration-scaled: 20 × 8/7 = **160/7**, approximately **22.9**, rounded upward to **25**; 40 × 8/7 = **320/7**, approximately **45.7**, rounded upward to **50**. Death coefficients similarly use 10 × 8/7 = **80/7**, approximately **11.4**, rounded up to **12**, and 20 × 8/7 = **160/7**, approximately **22.9**, rounded up to **24**. Upward rounding preserves simple hand arithmetic and adds caution about the reporting gap. Later coefficients retain the prior's broad spread because neither a completed validation endpoint nor new evidence supports narrowing it. Larger later persistent coefficients represent increasing uncertainty about sustained changes. Timing terms are on the scale of roughly a fraction of a day to somewhat more than a day of recent reports.

N2 constants compensate for the rank rearrangement caused by e. Its tenth sorted scenario is k = −2, e = −1: cases 485 − 60 + 50 = **475**, deaths 249 − 24 + 20 = **245**. Thus 485 and 249 do not impose extra median growth. N1 has tenth-ranked k + 2e = 0, giving medians **545 / 280**; N3 and N4 give **475 / 245**. No path needs clipping to ensure nonnegative increments.

For every scenario, S_h = N1 + ... + N_h, and C_h = anchor + S_h. Sum within scenarios before sorting; do not add marginal quantiles. Define Q(p) as the smallest value with CDF at least p. Percentiles **5,10,...,95** select sorted ranks **1,2,...,19** out of twenty; rank 10 is the median. Rank 20 completes the finite upper tail and is not exported. Because of discrete atoms, inclusive coverage can exceed the nominal central percentage.

The CSV quantile order is **lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90**. These are exactly percentiles 5 through 95 in steps of five. Consequently lo10/hi10 are 45/55, lo20/hi20 are 40/60, through lo90/hi90 at 5/95.

### Full sorted new-count ledgers, calculated by hand

Each line contains all twenty sorted scenario values. Its first nineteen entries are the corresponding new-count CSV row.

Cases:

- N1: `295,345,370,395,420,445,470,495,520,545,570,595,620,645,670,695,720,745,770,820`
- N2: `165,225,285,295,345,355,405,415,465,475,525,535,585,595,645,655,705,715,775,835`
- N3: `75,155,195,235,275,315,355,395,435,475,515,555,595,635,675,715,755,795,835,915`
- N4: `35,115,195,235,275,315,355,395,435,475,515,555,595,635,675,715,755,795,875,955`

Deaths:

- N1: `160,184,196,208,220,232,244,256,268,280,292,304,316,328,340,352,364,376,388,412`
- N2: `121,145,169,173,193,197,217,221,241,245,265,269,289,293,313,317,337,341,365,389`
- N3: `45,85,105,125,145,165,185,205,225,245,265,285,305,325,345,365,385,405,425,465`
- N4: `25,65,105,125,145,165,185,205,225,245,265,285,305,325,345,365,385,405,445,485`

For N1, sorted k + 2e is **−10,−8,−7,−6,−5,−4,−3,−2,−1,0,1,2,3,4,5,6,7,8,9,11**; multiply by 25 and add 545 for cases, or multiply by 12 and add 280 for deaths. For example, the minimum at k = −8 is 545 − 200 − 50 = **295 cases**, and 280 − 96 − 24 = **160 deaths**. The maximum at k = 9 is 545 + 225 + 50 = **820**, and 280 + 108 + 24 = **412**.

Other minimum checks: N2 at k = −9 gives 485 − 270 − 50 = **165 cases**, 249 − 108 − 20 = **121 deaths**. N3 at k = −8 gives 475 − 320 − 80 = **75**, 245 − 160 − 40 = **45**. N4 at k = −9 gives 475 − 360 − 80 = **35**, 245 − 180 − 40 = **25**. These substitutions also show that every scenario increment is nonnegative.

### Running sums and cumulative quantile arithmetic

Adding the increment formulas within each scenario gives:

| Metric | S1 | S2 | S3 | S4 |
|---|---|---|---|---|
| Cases | N1 | 1,030 + 55k | 1,505 + 95k + 80e | 1,980 + 135k |
| Deaths | N1 | 529 + 24k + 4e | 774 + 44k + 44e | 1,019 + 64k + 4e |

Case constants: 545 + 485 = **1,030**, +475 = **1,505**, +475 = **1,980**. Case k coefficients: 25 + 30 = **55**, +40 = **95**, +40 = **135**. Case e coefficients: 50 − 50 = **0**, +80 = **80**, −80 = **0**. Death constants: 280 + 249 = **529**, +245 = **774**, +245 = **1,019**. Death k coefficients: 12 + 12 = **24**, +20 = **44**, +20 = **64**. Death e coefficients: 24 − 20 = **4**, +40 = **44**, −40 = **4**.

S2 and S4 are increasing in k for both metrics. For S3, both metrics have sorted k order **−8,−9,−6,−7,−4,−5,−2,−3,0,−1,2,1,4,3,6,5,8,7,10,9**. For example, case S3 at −8 is 1,505 − 760 − 80 = **665**, then at −9 it is 1,505 − 855 + 80 = **730**. Death S3 at −8 is 774 − 352 − 44 = **378**, then at −9 it is 774 − 396 + 44 = **422**. Substitution and sorting give all twenty running-sum values:

Cases:

- S2: `535,590,645,700,755,810,865,920,975,1030,1085,1140,1195,1250,1305,1360,1415,1470,1525,1580`
- S3: `665,730,855,920,1045,1110,1235,1300,1425,1490,1615,1680,1805,1870,1995,2060,2185,2250,2375,2440`
- S4: `765,900,1035,1170,1305,1440,1575,1710,1845,1980,2115,2250,2385,2520,2655,2790,2925,3060,3195,3330`

Deaths:

- S2: `317,333,365,381,413,429,461,477,509,525,557,573,605,621,653,669,701,717,749,765`
- S3: `378,422,466,510,554,598,642,686,730,774,818,862,906,950,994,1038,1082,1126,1170,1214`
- S4: `447,503,575,631,703,759,831,887,959,1015,1087,1143,1215,1271,1343,1399,1471,1527,1599,1655`

For S1, use the corresponding N1 ledger. **Every cumulative CSV value equals the corresponding first-nineteen S entry plus 9,964 for cases or 4,841 for deaths.** Together with the new-count ledgers and fixed rank mapping, this supplies the calculation for every exported value.

Worked +1 case additions: 9,964 + 295 = **10,259** (lo90), +545 = **10,509** (median), +770 = **10,734** (hi90). Death additions: 4,841 + 160 = **5,001**, +280 = **5,121**, +388 = **5,229**. The same anchor addition applies at all nineteen percentiles, as required for +1.

Later cumulative case medians: 9,964 + 1,030 = **10,994**; +1,490 = **11,454**; +1,980 = **11,944**. Later death medians: 4,841 + 525 = **5,366**; +774 = **5,615**; +1,015 = **5,856**. Final central 90% endpoints: cases 9,964 + 765 = **10,729** and 9,964 + 3,195 = **13,159**; deaths 4,841 + 447 = **5,288** and 4,841 + 1,599 = **6,440**.

A complete scenario illustrates coherence: k = 0, e = −1 gives case increments **(495,535,395,555)**, with sums 495, 495 + 535 = **1,030**, +395 = **1,425**, +555 = **1,980**. Death increments are **(256,269,205,285)**, with sums 256, 256 + 269 = **525**, +205 = **730**, +285 = **1,015**. Adding anchors gives final path counts **11,944 / 5,856**. Other scenarios are calculated in exactly the same way before sorting.

Marginal quantiles do not generally add: case +1 and +2 medians sum to 545 + 475 = **1,020**, but median S2 is **1,030**. Their 5th percentiles sum to 295 + 165 = **460**, but S2's 5th percentile is **535**. Death 5th percentiles sum to 160 + 121 = **281**, while S2's 5th percentile is **317**. Some sums can coincide accidentally; only +1 guarantees equality of every matching new and anchor-adjusted cumulative quantile.

## Widths, limitations, and manual self-check

New-count central 90% widths by horizon are cases 770 − 295 = **475**, 775 − 165 = **610**, 835 − 75 = **760**, and 875 − 35 = **840**; deaths 388 − 160 = **228**, 365 − 121 = **244**, 425 − 45 = **380**, and 445 − 25 = **420**. The first interval is eight days, the rest seven. Despite the shorter later intervals, uncertainty grows with forecast distance. The +1 spread is wider than the prior seven-day bridge. The latest weekly death increase of 280 lies inside the central 50% and 90% intervals for each future full-week increment, so smoothing does not rule out persistence of that level.

Cumulative central 90% widths are cases **475**, 1,525 − 535 = **990**, 2,375 − 665 = **1,710**, and 3,195 − 765 = **2,430**; deaths **228**, 749 − 317 = **432**, 1,170 − 378 = **792**, and 1,599 − 447 = **1,152**. Strong positive dependence causes cumulative uncertainty to accumulate substantially despite partial cancellation of reporting-timing terms.

Finite support and 5% scenario masses are manual approximations. Extreme reporting interruptions or dumps outside that support remain possible. Future downward revisions of cumulative totals are not modeled; nonnegative future increments are imposed for this artifact. Shared scenario ranks across metrics and exact timing cancellations are simplifications. The available data are too thin for empirical calibration of nine interval levels, intervention attribution, ascertainment corrections, or a validated death-delay model. These limitations affect probability confidence, not the identity of the reported-count targets.

Manual checks against the formulas and literal output:

- **16 data rows**: four horizons for each of cases/new, cases/cumulative, deaths/new, and deaths/cumulative. The exact requested header has eight identifier fields and nineteen quantile fields.
- All nineteen quantiles in every row are nonnegative integers and ordered from lo90 through median to hi90. The smallest full-path increment is **25 deaths**; no clipping is used.
- On each path, cumulative is the anchor plus the running sum of increments. All paths increase, implying non-decreasing cumulative marginal quantiles across horizons, each at least its anchor. The exported cumulative rows were also compared directly across horizons.
- All +1 cumulative entries equal the corresponding new entry plus the metric's anchor. Later cumulative entries use sorted S ledgers rather than sums of marginal quantiles.
- Horizon dates are November 1, 8, 15, and 22, with days_from_anchor **8,15,22,29**. The bridge and later seven-day intervals match the calendar table.
- Every numeric forecast value follows from the declared formulas, sorted ledgers, rank rule, and anchor addition. Every observed outbreak count comes from a source read in this run; model constants are labeled as judgments.
- The prior October 25 horizon is elapsed but unobserved. Only a clearly labeled partial comparison is made; no endpoint error or coverage score is fabricated.

Outputs: `forecasts/numbers/2026-10-27.csv` and `reasoning/2026-10-27_numbers-forecast.md`. No same-date artifact was present, so no version suffix was needed.
