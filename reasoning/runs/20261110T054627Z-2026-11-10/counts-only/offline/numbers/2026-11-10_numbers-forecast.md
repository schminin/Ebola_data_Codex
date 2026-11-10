DRC reported confirmed counts forecast, issued 2026-11-10

The forecast date is **2026-11-10** and the information cutoff is **2026-11-10T06:09:12Z**, from the pipeline runtime contract, confirmed by the read `run-context.json`. The read `bundle-metadata.json` gives the same frozen-bundle availability time. Targets are the DRC national series' `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`, modeled separately as reported counts. No suspected counts are added to either target. This artifact does not estimate infections, under-ascertainment, spillover, or a curve-shape event.

Directory discovery found one reference DRC series, one mounted prior reasoning file, and one mounted prior forecast CSV. Files actually read and used:

- `data/processed/DRC_numerical_data_daily.csv`, read in full, ending November 7. All observed case and death figures below come from its two requested columns unless expressly identified as an alternative metadata extraction or a previous prediction.
- `data/processed/DRC_numerical_data_daily_metadata.json`, particularly upstream coverage, the latest fallback, and extraction disagreement records. Only numerical surveillance provenance was used.
- `data/processed/outdated_INSP_reports.csv`, showing report replacement history, including an October 1 report superseded on October 4.
- `reasoning/2026-11-03_numbers-forecast.md`, read in full as the latest modeling prior. Its descriptions of older vintages are not treated as newly observed counts.
- `prior_forecasts/numbers/2026-11-03.csv`, the mounted prior predictions.
- `run-context.json` and `bundle-metadata.json`, for issue and availability provenance.

The repository contains numerical data and provenance, but no mounted narrative epidemiological or intervention-effect summary. No internet, external links, other-country series, or operational biological or clinical material was used. Individual row publication timestamps are absent; the frozen-bundle availability at the shared cutoff is the evidence of availability, rather than an assumption that reference date equals publication date. The metadata's old July `checked_at` field cannot establish November publication times. All used reference dates precede cutoff, and no later information was introduced.

The metadata's upstream series ends November 6 at **10,878 cases / 5,302 deaths**; its November 7 fallback gives **10,920 / 5,323**, matching the reference. That is a coverage difference. Same-date extraction disagreements include November 6 cases **10,879** in the parser versus **10,878** in the reference, and October 30 deaths **5,372** in the parser versus **5,058** in the reference. October 11 cases are **9,065** in the parser versus **9,066** in the reference. The reference governs in every case. These discrepancies and replacement records support reporting uncertainty, not substituting alternative counts. The prior reasoning described October 30 deaths as missing in its vintage; the current series now reports **5,058**. No old missing value is carried into this run.

The anchor is **2026-11-07**, the latest date on or before cutoff with either requested metric. Both are present: **10,920 confirmed cases and 5,323 confirmed deaths**. No metric needs an older carried-forward anchor. The three calendar days from this report date to issue are unobserved, not zero increases.

| Horizon | Sunday strictly after issue date | days_from_anchor | Dates included in new |
|---|---|---:|---|
| +1 | 2026-11-15 | 8 | November 8–15 inclusive |
| +2 | 2026-11-22 | 15 | November 16–22 inclusive |
| +3 | 2026-11-29 | 22 | November 23–29 inclusive |
| +4 | 2026-12-06 | 29 | November 30–December 6 inclusive |

Calendar arithmetic: November 15 minus November 7 is **8 days**; then **8 + 7 = 15**, **15 + 7 = 22**, **22 + 7 = 29**. The first new interval bridges eight days from the anchor; all later new intervals span seven days. Counts are indexed by the national surveillance series' dates, not inferred onset dates.

Recent complete seven-day differences, with the start excluded:

| Endpoints | Cases | Deaths |
|---|---:|---:|
| October 17–24 | 9,964 − 9,455 = **509** | 4,841 − 4,561 = **280** |
| October 24–31 | 10,467 − 9,964 = **503** | 5,103 − 4,841 = **262** |
| October 31–November 7 | 10,920 − 10,467 = **453** | 5,323 − 5,103 = **220** |

Weekly case changes are **503 − 509 = −6**, then **453 − 503 = −50**. Death changes are **262 − 280 = −18**, then **220 − 262 = −42**. The latest case decrease relative to the preceding week is approximately **50/503 ≈ 10%**, and the death decrease approximately **42/262 ≈ 16%**. This supports a lower central level. The record is too short, and reporting too uncertain, to project these percentage decreases through four weeks or to impose a future turning point. Overlapping seven-day checks also depend on endpoints: October 25–November 1 adds **10,532 − 10,060 = 472 cases** and **5,126 − 4,887 = 239 deaths**. These checks are descriptive, not independent training observations.

Missing intermediate entries must not be read as zeros. November 2 has no row: November 1–3 increases of **10,668 − 10,532 = 136 cases** and **5,198 − 5,126 = 72 deaths** span two days. October 7–8 lack both target counts; October 6–9 adds **8,914 − 8,728 = 186 cases** and **4,315 − 4,205 = 110 deaths** over three days. An older one-day jump on July 21–22 is **2,905 − 2,536 = 369 cases** and **1,269 − 1,033 = 236 deaths**. These illustrate irregular reported increments. They do not establish which changes were backlogs, surveillance expansion, or changing occurrence. There is no defensible numerical estimate here of reporting-delay distributions, right-truncation, or ascertainment changes. Those possibilities inform uncertainty rather than an invented correction.

The prior forecast issued November 3 had its first target on **November 8**. That date has passed, but the current reference ends November 7. Thus no passed target from the mounted forecast has an observed endpoint, and endpoint error or interval coverage cannot yet be scored. The other prior targets, November 15, 22, and 29, are future at this issue. November 7 is not substituted for November 8.

A partial comparison is still useful. The prior anchor was **10,467 / 5,103** on October 31; seven of its first eight days have added **453 cases / 220 deaths**. Its eight-day new medians were **565 / 290**, and cumulative medians **11,032 / 5,393**. The remaining differences to those medians are **565 − 453 = 112 cases** and **290 − 220 = 70 deaths**, equivalently **11,032 − 10,920 = 112** and **5,393 − 5,323 = 70**. A uniform-rate, seven-day allocation of the old median would be **565 × 7/8 = 3,955/8 = 494 3/8 cases**, exceeding 453 by **41 3/8**; for deaths it is **290 × 7/8 = 2,030/8 = 253 3/4**, exceeding 220 by **33 3/4**. These allocations are not seven-day quantiles or endpoint scores. They suggest that the old central rates are now somewhat high, but provide no evidence for narrowing predictive intervals.

The central-level judgment for this issue gives the last three complete weeks weights **1, 2, 3**, oldest to newest. This replaces the prior's equal weights, so the new decline receives more weight without assuming it will continue at the same rate. The direction of this change is supported by both the recent complete weeks and the partial prior comparison; the precise weights are judgmental, not fitted or validated. For comparison, equal weights would give cases **(509 + 503 + 453)/3 = 1,465/3 = 488 1/3**, and deaths **(280 + 262 + 220)/3 = 762/3 = 254**.

The chosen weighted arithmetic is:

- Cases: **(509 + 2×503 + 3×453)/6 = (509 + 1,006 + 1,359)/6 = 2,874/6 = 479**, rounded to the nearest five gives **480 per seven days**.
- Deaths separately: **(280 + 2×262 + 3×220)/6 = (280 + 524 + 660)/6 = 1,464/6 = 244**, rounded to the nearest five gives **245 per seven days**.
- Eight-day cases: **480 × 8/7 = 3,840/7 = 548 4/7**, rounded to the nearest five gives **550**.
- Eight-day deaths: **245 × 8/7 = 1,960/7 = 280**.

Full-week marginal medians are therefore lower than the prior by **495 − 480 = 15 cases** and **255 − 245 = 10 deaths**. Eight-day medians fall by **565 − 550 = 15 cases** and **290 − 280 = 10 deaths**. Later median increments stay at the smoothed level. This is a forecast of reports with uncertain future trend, not an assertion of constant transmission. Deaths are forecast from their own reported series; there is no multiplication by a case fatality fraction. Earlier case activity and delayed outcome reporting can affect deaths, but neither a cohort fatality estimate nor a lag distribution is identified by these aggregate data.

No mounted evidence quantifies the timing, coverage, or population effect of pharmaceutical or other interventions during the forecast window. Existing effects may already contribute to the observed series, and future benefits or disruptions are possible. No intervention-specific adjustment is defensible from this bundle. The forecast does not assume interventions have no effect; it declines to assign unsupported effect sizes or dates.

For a joint predictive distribution that can be calculated by hand, choose integer **k uniformly from −9 through 10**, twenty scenarios each with probability **1/20 = 5%**. Let **e = +1 for odd k, −1 for even k**, including negative integers. Use the same k and e for all four intervals and both metrics. Define new counts as follows:

| Metric | N1 | N2 | N3 | N4 |
|---|---|---|---|---|
| Cases | 550 + 25k + 50e | 490 + 30k − 50e | 480 + 40k + 80e | 480 + 40k − 80e |
| Deaths | 280 + 12k + 24e | 249 + 12k − 20e | 245 + 20k + 40e | 245 + 20k − 40e |

The shared k gives strong positive dependence between weekly increments: persistent higher or lower reporting levels propagate across horizons. The e terms move some reports between adjacent intervals, preventing perfect rank alignment. Cross-metric dependence is also positive under this convenient common-scenario approximation; it is not an estimated biological relationship. The exact parity pattern is a tractable approximation, not a claim about the actual reporting process.

The prior's uncertainty coefficients are retained after reassessment, while all levels and anchors are updated. The bridge is again eight days, there is still no scored endpoint, and reporting gaps and extraction conflicts persist. The case bridge scales **25,50** conservatively round seven-day reference scales **20×8/7 = 160/7 = 22 6/7** and **40×8/7 = 320/7 = 45 5/7** upward. Death scales **12,24** likewise round **10×8/7 = 80/7 = 11 3/7** and **20×8/7 = 160/7 = 22 6/7** upward. These seven-day reference scales and the later coefficients are expert judgments inherited as a prior, not parameters inferred from biology. Later k coefficients of **30,40,40** for cases and **12,20,20** for deaths, with timing amplitudes **50,80,80** and **20,40,40**, allow increasing uncertainty in future reported activity. Retaining their absolute sizes as central levels decrease modestly increases relative uncertainty. The latest smooth weekly totals alone would not justify claiming precise tails.

N2's constants ensure its marginal median equals the chosen weekly level after sorting: its tenth sorted value is at **k = −2, e = −1**, giving cases **490 − 60 + 50 = 480** and deaths **249 − 24 + 20 = 245**. The tenth sorted k + 2e is zero for N1 and N3; the tenth sorted k − 2e is zero for N4. Those facts give the other selected new-count medians.

For every path, let **S_h = N1 + ... + N_h** and **C_h = anchor + S_h**. Sort only after forming path sums. The quantile rule is the inverse CDF: **Q(p) is the smallest value with CDF at least p**. With twenty equal-probability paths, percentiles **5,10,...,95** are sorted ranks **1,2,...,19**; rank ten is the median and rank twenty remains in the distribution but is not exported. In CSV order these are **lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90**. Thus lo10/hi10 are the 45th/55th percentiles and lo90/hi90 the 5th/95th. Discrete inclusive intervals may contain more mass than their nominal central percentages.

The following complete hand-calculated sorted ledgers make every exported quantile reproducible. Each line contains twenty numbers. Take the first nineteen from an N line for its new row; take the first nineteen from its S line and add **10,920** for cases or **5,323** for deaths for its cumulative row. The twentieth number is retained here to specify the whole distribution. No script or executed code calculated any value, intermediate quantity, ordering, or numerical check.

Cases, new:

- N1: `300,350,375,400,425,450,475,500,525,550,575,600,625,650,675,700,725,750,775,825`
- N2: `170,230,290,300,350,360,410,420,470,480,530,540,590,600,650,660,710,720,780,840`
- N3: `80,160,200,240,280,320,360,400,440,480,520,560,600,640,680,720,760,800,840,920`
- N4: `40,120,200,240,280,320,360,400,440,480,520,560,600,640,680,720,760,800,880,960`

Deaths, new:

- N1: `160,184,196,208,220,232,244,256,268,280,292,304,316,328,340,352,364,376,388,412`
- N2: `121,145,169,173,193,197,217,221,241,245,265,269,289,293,313,317,337,341,365,389`
- N3: `45,85,105,125,145,165,185,205,225,245,265,285,305,325,345,365,385,405,425,465`
- N4: `25,65,105,125,145,165,185,205,225,245,265,285,305,325,345,365,385,405,445,485`

Sorting arithmetic: for N1 and N3 the sorted **k + 2e** values are `−10,−8,−7,−6,−5,−4,−3,−2,−1,0,1,2,3,4,5,6,7,8,9,11`. Multiplying by each k coefficient and adding its constant gives the ledgers. For N4, sorted **k − 2e** is `−11,−9,−7,−6,−5,−4,−3,−2,−1,0,1,2,3,4,5,6,7,8,10,12`. N2's sorted k order for both metrics is `−9,−7,−5,−8,−3,−6,−1,−4,1,−2,3,0,5,2,7,4,9,6,8,10`. For example its first four case values are **490 − 270 − 50 = 170**, **490 − 210 − 50 = 230**, **490 − 150 − 50 = 290**, and **490 − 240 + 50 = 300**. Its first death value is **249 − 108 − 20 = 121**. No clipping is needed: minimum N1 is **550 − 200 − 50 = 300 cases**, **280 − 96 − 24 = 160 deaths**; minimum N3 is **480 − 320 − 80 = 80**, **245 − 160 − 40 = 45**; minimum N4 is **480 − 360 − 80 = 40**, **245 − 180 − 40 = 25**.

Adding coefficients within paths produces:

| Metric | S1 | S2 | S3 | S4 |
|---|---|---|---|---|
| Cases | N1 | 1,040 + 55k | 1,520 + 95k + 80e | 2,000 + 135k |
| Deaths | N1 | 529 + 24k + 4e | 774 + 44k + 44e | 1,019 + 64k + 4e |

Case constants add **550 + 490 = 1,040**, **1,040 + 480 = 1,520**, **1,520 + 480 = 2,000**; k coefficients **25 + 30 = 55**, **55 + 40 = 95**, **95 + 40 = 135**; e coefficients **50 − 50 = 0**, **0 + 80 = 80**, **80 − 80 = 0**. Death constants add **280 + 249 = 529**, **529 + 245 = 774**, **774 + 245 = 1,019**; k coefficients **12 + 12 = 24**, **24 + 20 = 44**, **44 + 20 = 64**; e coefficients **24 − 20 = 4**, **4 + 40 = 44**, **44 − 40 = 4**.

S2 and S4 increase in k for each metric. S3 has sorted k order `−8,−9,−6,−7,−4,−5,−2,−3,0,−1,2,1,4,3,6,5,8,7,10,9`. Its first two case sums are **1,520 − 760 − 80 = 680**, **1,520 − 855 + 80 = 745**; deaths are **774 − 352 − 44 = 378**, **774 − 396 + 44 = 422**. The full sorted sums are:

Cases:

- S1: case N1 above.
- S2: `545,600,655,710,765,820,875,930,985,1040,1095,1150,1205,1260,1315,1370,1425,1480,1535,1590`
- S3: `680,745,870,935,1060,1125,1250,1315,1440,1505,1630,1695,1820,1885,2010,2075,2200,2265,2390,2455`
- S4: `785,920,1055,1190,1325,1460,1595,1730,1865,2000,2135,2270,2405,2540,2675,2810,2945,3080,3215,3350`

Deaths:

- S1: death N1 above.
- S2: `317,333,365,381,413,429,461,477,509,525,557,573,605,621,653,669,701,717,749,765`
- S3: `378,422,466,510,554,598,642,686,730,774,818,862,906,950,994,1038,1082,1126,1170,1214`
- S4: `447,503,575,631,703,759,831,887,959,1015,1087,1143,1215,1271,1343,1399,1471,1527,1599,1655`

Anchor addition is the final hand operation for every cumulative value. At +1, case lo90, median, hi90 are **10,920 + 300 = 11,220**, **10,920 + 550 = 11,470**, **10,920 + 775 = 11,695**; deaths are **5,323 + 160 = 5,483**, **5,323 + 280 = 5,603**, **5,323 + 388 = 5,711**. Every other +1 quantile uses exactly the same anchor addition, so the required identity holds at all nineteen percentiles.

Later cumulative case medians are **10,920 + 1,040 = 11,960**, **10,920 + 1,505 = 12,425**, **10,920 + 2,000 = 12,920**. Death medians are **5,323 + 525 = 5,848**, **5,323 + 774 = 6,097**, **5,323 + 1,015 = 6,338**. Final central 90% endpoints are cases **10,920 + 785 = 11,705** and **10,920 + 3,215 = 14,135**, deaths **5,323 + 447 = 5,770** and **5,323 + 1,599 = 6,922**. The explicit S ledgers and anchor rule similarly trace all intermediate interval endpoints in the CSV.

One full path, **k = 0, e = −1**, has case increments **(500,540,400,560)** and sums **500**, **500 + 540 = 1,040**, **1,040 + 400 = 1,440**, **1,440 + 560 = 2,000**. Its cumulative cases are **11,420,11,960,12,360,12,920**. Death increments are **(256,269,205,285)**, sums **256**, **256 + 269 = 525**, **525 + 205 = 730**, **730 + 285 = 1,015**, and cumulative deaths **5,579,5,848,6,053,6,338**. This path demonstrates the accounting identity; it is not a path formed by stitching marginal medians together.

Quantiles do not generally add. Case new medians **550 + 480 = 1,030** differ from median S2 **1,040**. Case 5th percentiles **300 + 170 = 470** differ from S2's 5th percentile **545**. Death 5th percentiles **160 + 121 = 281** differ from S2's **317**. This comes from the different scenario rankings before and after pathwise summation.

Central 90% new-count widths across horizons are cases **775 − 300 = 475**, **780 − 170 = 610**, **840 − 80 = 760**, **880 − 40 = 840**; deaths **388 − 160 = 228**, **365 − 121 = 244**, **425 − 45 = 380**, **445 − 25 = 420**. The first spread includes the eight-day bridge and missing reports before issue. Later weeks are shorter but their level and reporting timing are less certain. Cumulative 90% widths are cases **475**, **1,535 − 545 = 990**, **2,390 − 680 = 1,710**, **3,215 − 785 = 2,430**; deaths **228**, **749 − 317 = 432**, **1,170 − 378 = 792**, **1,599 − 447 = 1,152**. Positive dependence accumulates persistent uncertainty; alternating reporting terms partly cancel.

The intervals are judgmentally calibrated to reported-count variability, reporting provenance, and the incomplete prior comparison. There is insufficient validation to demonstrate empirical coverage at nine nominal levels. The probabilities are exact for the stated approximate scenario distribution, not a claim of proven repeated-sample calibration. Five-percent atoms and finite support make hand calculation possible but give coarse tails. More extreme changes could fall outside this approximation. Nonnegative increments exclude downward revisions, as required by the output constraints. Counts alone are also too thin for intervention attribution, a death-lag model, or a quantitative right-truncation adjustment.

Manual self-check of the formulas, ledgers, and CSV:

- Four rows in each of cases/new, cases/cumulative, deaths/new, deaths/cumulative give **4 × 4 = 16 rows**. The header is exactly the requested eight identifier fields followed by nineteen quantile fields.
- All exported values are nonnegative integers and ascend from lo90 to hi90. The smallest increment anywhere in the twenty scenarios is **25 deaths**.
- Every path adds only nonnegative increments to its anchor. Consequently each cumulative marginal quantile is at least its anchor and non-decreasing across horizons; the displayed cumulative rows were also inspected percentile by percentile.
- Every +1 cumulative quantile is the matching +1 new quantile plus **10,920** or **5,323**. Later cumulative values use the S ledgers, not sums of marginal quantiles.
- The four Sundays are **November 15, November 22, November 29, December 6**, with days_from_anchor **8,15,22,29**. The new intervals are eight days, then seven days each.
- Every forecast value is specified by the scenario formulas, sorting orders, complete ledgers, quantile convention, and anchor addition. Every observed outbreak count traces to a read repository file; alternative extractions and prior predictions are explicitly labeled.
- No passed prior endpoint is available for scoring. The partial comparison supports lower central rates and retention of uncertainty, without inventing a coverage result.

Outputs are `forecasts/numbers/2026-11-10.csv` and `reasoning/2026-11-10_numbers-forecast.md`. Discovery found no same-date output, so no version suffix was necessary. Tools only listed, searched, read, created the output directory, and wrote literal text; all arithmetic and checks were by hand.
