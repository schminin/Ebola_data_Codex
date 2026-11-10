# DRC reported confirmed counts: 10 November 2026

## Scope, cutoff, and sources

The runtime contract fixes forecast_date at **2026-11-10** and the information cutoff at **2026-11-10T06:09:12Z**. This forecast concerns only DRC reported confirmed cases and reported confirmed deaths, separately, using `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths` in `data/processed/DRC_numerical_data_daily.csv`. It does not estimate infections, under-ascertainment, spillover, or a date of curve-shape change. Suspected counts are excluded.

All forecast calculations, scenario sums, and checks were performed by hand. Tools only listed, searched, read, or wrote files. No scripts or numerical code computed forecast values or intermediate quantities; no internet or Git was used. Only population-level surveillance and response findings were used. Mixed-source biological or clinical implementation content was excluded.

Directory discovery identified the consolidated summaries as the newest substantive files: `context_summary.json` modified 9 November at 07:21, `spread_summary.json` at 07:10, `pharma_summary.json` at 07:04, and `npi_summary.json` at 06:56. Dated run-output alternatives are from September. Modification times select files; publication dates of the selected findings determine cutoff eligibility. The findings used below were published by 8 November, before the shared issue time. Screening inventories were not treated as epidemiological summaries.

Files actually read, and the safe evidence used:

- `data/processed/DRC_numerical_data_daily.csv`: read through its final row, 7 November. All observed national target counts and differences below come from this reference series.
- `data/processed/DRC_numerical_data_daily_metadata.json`: selected component metadata, latest fallback, and discrepancy records. The fallback for 7 November agrees with the CSV: **10,920 cases and 5,323 deaths**, INSP report 177. Component metadata ends on 6 November at **10,878 cases and 5,302 deaths**, also agreeing with the CSV. The old top-level `checked_at` is not publication evidence.
- `data/spread-summaries/spread_summary.json`: DRC national record, status active, last confirmed-case reporting date 7 November; the report history identifies `2026-11-07_INSP_report.pdf`, published **8 November**. Its latest national narrative records continuing notifications and no previously unaffected health zone newly reached that day. This supports continuing activity, not a national turning date. Other countries are not used.
- `data/context-summaries/context_summary.json`: the North Kivu security/access finding for the night of 5–6 November, published 7 November, describes an attack disrupting observation of contacts. The Tshopo surveillance-data-quality finding, published 7–8 November, identifies **544 unreconciled vaccination records** and declining vaccination-reporting completeness. This affects confidence in vaccination coverage; it is not evidence of the same numerical discrepancy in the national case series.
- `data/npi-summaries/npi_summary.json`: contact-follow-up findings for 7 November, with report history publication on 8 November. Ituri reports **8,630 of 10,416 contacts (82.9%)** followed; North Kivu reports **11,931 of 19,138 (62.3%)**, after **13,546 of 18,444 (73.4%)** on 6 November. These source-reported percentages are not newly computed. Follow-up is substantial but incomplete and geographically uneven. No local response figure is added to national case or death counts.
- `data/pharma-summaries/pharma_summary.json`: the final Tshopo vaccination-coverage entry for 7 November, published 8 November, describes a second vaccination wave across **six health zones**, generally higher daily coverage than the first wave but daily numbers rarely reaching the **400-person** target, with declining reporting completeness. It does not supply a wave-specific cumulative total or a national effectiveness estimate. Only this population-level coverage finding informs the forecast.
- `reasoning/2026-11-03_numbers-forecast.md` and `prior_forecasts/numbers/2026-11-03.csv`: the mounted prior method and forecasts. Earlier source files cited inside that reasoning were not independently read and are not adopted as fresh evidence.

Source disagreement is retained explicitly: metadata gives a parser alternative of **10,879** cases on 6 November versus reference **10,878**, and **5,372** deaths on 30 October versus reference **5,058**. Both records retain the reference series. I use 10,878 and 5,058, never average alternatives or add their differences. The prior reasoning called 30 October deaths missing; the current CSV now supplies 5,058. This is a change in available data, and does not alter the 31 October cumulative endpoint. The latest anchor is corroborated by the metadata and its report was published before cutoff.

## Anchor and horizon definitions

The latest eligible row with either target is **2026-11-07**; both targets are present. Fixed anchors are **10,920 cases** and **5,323 deaths**. Absence of 8–10 November rows is missing reporting, not observed zero additions.

| Horizon | Sunday target | days_from_anchor | Inclusive dates for new | Interval length |
| --- | --- | ---: | --- | ---: |
| +1 | 2026-11-15 | 8 | 8–15 November | 8 days |
| +2 | 2026-11-22 | 15 | 16–22 November | 7 days |
| +3 | 2026-11-29 | 22 | 23–29 November | 7 days |
| +4 | 2026-12-06 | 29 | 30 November–6 December | 7 days |

These are the first four Sundays strictly after Tuesday 10 November. Hand date arithmetic: 15 - 7 = **8**; 8 + 7 = **15**; 15 + 7 = **22**; 22 + 7 = **29**. The bridge includes unreported days before issue as well as future days. Later days_from_anchor values are cumulative offsets, not the lengths of later new-count intervals.

## Recent dynamics and hand arithmetic

Relevant observations from the national CSV:

| Date | Cases | Deaths |
| --- | ---: | ---: |
| 2026-10-17 | 9455 | 4561 |
| 2026-10-24 | 9964 | 4841 |
| 2026-10-31 | 10467 | 5103 |
| 2026-11-01 | 10532 | 5126 |
| 2026-11-03 | 10668 | 5198 |
| 2026-11-04 | 10741 | 5230 |
| 2026-11-05 | 10803 | 5267 |
| 2026-11-06 | 10878 | 5302 |
| 2026-11-07 | 10920 | 5323 |

Complete Saturday-to-Saturday additions:

- Cases: 9,964 - 9,455 = **509**; 10,467 - 9,964 = **503**; 10,920 - 10,467 = **453**.
- Deaths: 4,841 - 4,561 = **280**; 5,103 - 4,841 = **262**; 5,323 - 5,103 = **220**.
- Latest case change: (453 - 503) / 503 = -50 / 503, about **-9.9%**. Prior change: -6 / 509, about **-1.2%**.
- Latest death change: (220 - 262) / 262 = -42 / 262, about **-16.0%**. Prior change: -18 / 280, about **-6.4%**.

Latest additions are lower for both metrics. To avoid treating one week's reporting decrease as a sustained exponential trend, I reduce the central reporting level through smoothing and retain divergent future paths. I do not impose a further turning point or a deterministic decline.

Case additions from successive available rows after 31 October are **65, 136, 73, 62, 75, 42**. Hand sum: 65 + 136 = 201; + 73 = 274; + 62 = 336; + 75 = 411; + 42 = **453**. The 136 is 10,668 - 10,532 across **2–3 November**, not a one-day surge. Death additions are **23, 72, 32, 37, 35, 21**: 23 + 72 = 95; + 32 = 127; + 37 = 164; + 35 = 199; + 21 = **220**. The 72 likewise spans two days. No allocation to the missing 2 November row is invented. The low final-day additions might reflect genuine variation or reporting timing; they do not alone establish a new rate.

No recent single addition dominates the complete week once the reporting gap is respected. Missing rows, access disruption, and possible later reconciliation warrant reporting uncertainty. The selected evidence gives no defensible current national backlog size, delay distribution, or quantitative increase in ascertainment. I add no fixed backlog or ascertainment correction, and do not treat right-truncated recent reporting as complete underlying incidence.

Deaths are modeled separately. The latest reported addition ratio is 220 / 453, about **48.6%**, versus 262 / 503, about **52.1%**, previously. These are reporting-period ratios, not cohort fatality probabilities; neither outcomes nor reporting delays are identified sufficiently to fit a lag model.

## Prior forecast comparison and resulting change

The mounted 3 November forecast has one calendar-passed target, **8 November**, but the reference series stops on **7 November**. Therefore no exact prior horizon is observable, and no completed-horizon coverage or forecast-error score is defensible. The later prior horizons have not passed.

The prior anchor was 31 October: **10,467 cases and 5,103 deaths**. Its eight-day +1 new medians were **580 cases and 310 deaths**, giving cumulative medians **11,047 and 5,413** for 8 November. Seven observed days now add **453 cases and 220 deaths**. Relative to those full-interval medians, 453 - 580 = **-127** and 220 - 310 = **-90**, with one day still unobserved; equivalently 10,920 - 11,047 = -127 and 5,323 - 5,413 = -90. These are partial comparisons, not endpoint errors.

A uniform-time level check prorates the prior bridge medians: 580 x 7 / 8 = 4,060 / 8 = **507.5 cases**; 310 x 7 / 8 = 2,170 / 8 = **271.25 deaths**. Observed differences are 453 - 507.5 = **-54.5** and 220 - 271.25 = **-51.25**. Proration is only a benchmark, not a scored quantile. It suggests the previous central levels were high relative to the available week, especially for deaths.

Fresh smoothing below lowers the seven-day case median from the prior **510 to 470**, and deaths from **270 to 230**. The bridge medians fall from **580 to 540** and **310 to 260**. The new quantile grid is elicited around these lower levels; no exact-horizon evidence supports narrowing the broad uncertainty. For transparent hand calculation, this distribution allows a rank reversal around the center in interval 2, rather than the prior's reversals throughout the distribution. That is a simplifying dependence judgment, not an empirically inferred improvement in reporting timing.

## Central levels, intervention assessment, and calibration limits

Use a two-to-one weight on the latest complete week versus the preceding week. The weight and rounding to tens are smoothing judgments:

- Cases: (2 x 453 + 503) / 3 = (906 + 503) / 3 = 1,409 / 3 = **469.67**, approximately; rounded to **470 per seven days**.
- Deaths: (2 x 220 + 262) / 3 = (440 + 262) / 3 = 702 / 3 = **234**; rounded to **230 per seven days**.
- Eight-day case bridge: 470 x 8 / 7 = 3,760 / 7 = **537.14**, approximately; rounded to **540**.
- Eight-day death bridge: 230 x 8 / 7 = 1,840 / 7 = **262.86**, approximately; rounded to **260**.
- Later seven-day new marginal medians remain **470 cases and 230 deaths**. Their reporting ratio 230 / 470 = 23 / 47, about **48.9%**, is a consistency check, not the mechanism for predicting deaths.

Contact follow-up and ongoing vaccination could reduce future reported additions within this window. Their uneven reach, disrupted access, and uncertain vaccination reporting prevent assigning a guaranteed national effect or a specific percentage reduction. The selected pharmaceutical evidence does not establish national effective coverage or a measurable national mortality effect. Benefits are allowed in lower paths; continuing activity and reporting catch-up are allowed in upper paths. Existing response effects already present in the observed level are not subtracted a second time. Evidence is too thin for separate quantitative intervention coefficients, a death lag, or a specific future change date.

Calibration is judgmental, informed by recent variation, the partial prior comparison, and reporting limitations. Empirical calibration cannot be established from the available exact endpoints. The input grids below deliberately exceed independent daily-count noise, allow sustained decreases and increases, and widen with lead time. Deaths have relatively larger tails because outcome and reporting timing add uncertainty. No claim of verified repeated-sample coverage is made.

All N-column values below are explicit elicited inputs, not outputs of an undisclosed fitted calculation. The medians come from the arithmetic above; the remaining ranks are judgment calls. For cases, bridge Q25/Q75 = **430/730** and Q5/Q95 = **270/1,080**, versus median 540. For deaths these are **200/400** and **100/720**, versus 260. At +4 the corresponding case values are **250/940** and **70/1,860**, versus 470; deaths **100/555** and **15/1,390**, versus 230. These choices express asymmetric upside risk and the possibility of much lower reports. Intermediate ranks use close spacing centrally and progressively larger right-tail spacing. They are not estimated to single-count precision; integers make the artifact reproducible.

## Joint predictive distribution and hand sums

Choose one scenario r from **1–20**, each with probability **1/20 = 5%**, jointly for both metrics and all four intervals. N1–N4 are additions for the defined intervals. On every path, S1 = N1; **S2 = N1 + N2; S3 = S2 + N3; S4 = S3 + N4**, and cumulative equals the relevant fixed anchor plus S. These equations and the hand-computed S columns show every cumulative calculation.

The same scenario rank persists across horizons and metrics, representing strong positive dependence from uncertain reporting levels and sustained response conditions. Only N2 reverses the ninth and tenth marginal ranks: case scenario 9 has N2 = 470 and scenario 10 has 450; deaths have 230 and 220. This permits a small central shift in report timing between the bridge and the next week. Most tail ranks remain aligned, deliberately retaining broad cumulative uncertainty. This is a coarse approximation: independent week-specific shocks, detailed lags, and measured correlations are unavailable. Cross-metric association is imposed by pairing the scenarios; deaths are not a fixed percentage of cases. Cumulative deaths remain below cumulative cases on every paired path.

| r | Cases N1 | N2 | N3 | N4 | S2 | S3 | S4 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 270 | 190 | 130 | 70 | 460 | 590 | 660 |
| 2 | 330 | 240 | 180 | 120 | 570 | 750 | 870 |
| 3 | 370 | 280 | 220 | 170 | 650 | 870 | 1040 |
| 4 | 400 | 320 | 260 | 210 | 720 | 980 | 1190 |
| 5 | 430 | 350 | 300 | 250 | 780 | 1080 | 1330 |
| 6 | 460 | 380 | 330 | 290 | 840 | 1170 | 1460 |
| 7 | 480 | 405 | 360 | 330 | 885 | 1245 | 1575 |
| 8 | 500 | 425 | 400 | 380 | 925 | 1325 | 1705 |
| 9 | 520 | 470 | 440 | 430 | 990 | 1430 | 1860 |
| 10 | 540 | 450 | 470 | 470 | 990 | 1460 | 1930 |
| 11 | 570 | 505 | 520 | 530 | 1075 | 1595 | 2125 |
| 12 | 600 | 540 | 580 | 610 | 1140 | 1720 | 2330 |
| 13 | 640 | 590 | 650 | 700 | 1230 | 1880 | 2580 |
| 14 | 680 | 640 | 730 | 810 | 1320 | 2050 | 2860 |
| 15 | 730 | 710 | 820 | 940 | 1440 | 2260 | 3200 |
| 16 | 790 | 780 | 930 | 1090 | 1570 | 2500 | 3590 |
| 17 | 860 | 880 | 1070 | 1280 | 1740 | 2810 | 4090 |
| 18 | 950 | 990 | 1250 | 1520 | 1940 | 3190 | 4710 |
| 19 | 1080 | 1190 | 1490 | 1860 | 2270 | 3760 | 5620 |
| 20 | 1380 | 1480 | 1900 | 2400 | 2860 | 4760 | 7160 |

| r | Deaths N1 | N2 | N3 | N4 | S2 | S3 | S4 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 100 | 60 | 35 | 15 | 160 | 195 | 210 |
| 2 | 130 | 90 | 55 | 30 | 220 | 275 | 305 |
| 3 | 155 | 115 | 75 | 50 | 270 | 345 | 395 |
| 4 | 180 | 140 | 100 | 75 | 320 | 420 | 495 |
| 5 | 200 | 160 | 125 | 100 | 360 | 485 | 585 |
| 6 | 215 | 180 | 150 | 125 | 395 | 545 | 670 |
| 7 | 230 | 195 | 175 | 150 | 425 | 600 | 750 |
| 8 | 240 | 210 | 200 | 180 | 450 | 650 | 830 |
| 9 | 250 | 230 | 215 | 210 | 480 | 695 | 905 |
| 10 | 260 | 220 | 230 | 230 | 480 | 710 | 940 |
| 11 | 280 | 255 | 260 | 275 | 535 | 795 | 1070 |
| 12 | 300 | 275 | 295 | 325 | 575 | 870 | 1195 |
| 13 | 330 | 305 | 340 | 385 | 635 | 975 | 1360 |
| 14 | 365 | 340 | 395 | 460 | 705 | 1100 | 1560 |
| 15 | 400 | 385 | 465 | 555 | 785 | 1250 | 1805 |
| 16 | 450 | 435 | 555 | 680 | 885 | 1440 | 2120 |
| 17 | 510 | 510 | 675 | 845 | 1020 | 1695 | 2540 |
| 18 | 600 | 600 | 835 | 1070 | 1200 | 2035 | 3105 |
| 19 | 720 | 760 | 1060 | 1390 | 1480 | 2540 | 3930 |
| 20 | 1000 | 1040 | 1460 | 1930 | 2040 | 3500 | 5430 |

## Mapping every CSV value and worked additions

Use the lower inverse CDF, Q(p) = the smallest value with cumulative probability at least p. For twenty equiprobable scenarios, percentiles 5, 10, ..., 95 are sorted positions **1, 2, ..., 19**. Median is position 10, not the average of positions 10 and 11. The unreported twentieth position completes the distribution's upper 5%. Discreteness and ties can make inclusive interval coverage larger than the nominal label.

| Column | lo90 | lo80 | lo70 | lo60 | lo50 | lo40 | lo30 | lo20 | lo10 | median | hi10 | hi20 | hi30 | hi40 | hi50 | hi60 | hi70 | hi80 | hi90 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Percentile | 5 | 10 | 15 | 20 | 25 | 30 | 35 | 40 | 45 | 50 | 55 | 60 | 65 | 70 | 75 | 80 | 85 | 90 | 95 |
| Sorted position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |

For new +1, +3, and +4, use rows 1–19 of the corresponding N column. For new +2, sort N2 by exchanging rows 9 and 10 back. For cumulative +1, add **10,920** or **5,323** to each corresponding N1. For cumulative +2/+3/+4, add that anchor to rows 1–19 of S2/S3/S4. Those S columns are already sorted, including the tie at rows 9–10 in S2. These instructions and tables trace all **16 x 19 = 304** numerical quantile fields without any further interpolation or rounding. The horizon table supplies all date labels and offsets.

Worked hand additions:

- Case scenario 10: 540 + 450 = **990**; + 470 = **1,460**; + 470 = **1,930**. Adding 10,920 gives cumulative medians **11,460; 11,910; 12,380; 12,850**. Summing new marginal medians would give 540 + 470 + 470 + 470 = **1,950**, not 1,930.
- Death scenario 10: 260 + 220 = **480**; + 230 = **710**; + 230 = **940**. Adding 5,323 gives cumulative medians **5,583; 5,803; 6,033; 6,263**. The new marginal medians sum to 260 + 230 + 230 + 230 = **950**, not 940.
- Case scenario 7: 480 + 405 = **885**; + 360 = **1,245**; + 330 = **1,575**. Thus cumulative lo30 for +2/+3/+4 is 10,920 + 885 = **11,805**; 10,920 + 1,245 = **12,165**; 10,920 + 1,575 = **12,495**.
- Death scenario 14: 365 + 340 = **705**; + 395 = **1,100**; + 460 = **1,560**. Cumulative hi40 for +2/+3/+4 is 5,323 + 705 = **6,028**; + 1,100 = **6,423**; + 1,560 = **6,883**, with each sum taken from the fixed anchor.
- Case +4 Q5: 270 + 190 + 130 + 70 = **660**; 10,920 + 660 = **11,580**. Q95: 1,080 + 1,190 = 2,270; + 1,490 = 3,760; + 1,860 = **5,620**; 10,920 + 5,620 = **16,540**.
- Death +4 Q5: 100 + 60 + 35 + 15 = **210**; 5,323 + 210 = **5,533**. Q95: 720 + 760 = 1,480; + 1,060 = 2,540; + 1,390 = **3,930**; 5,323 + 3,930 = **9,253**.
- At +1 every matching quantile differs by exactly its anchor. Examples: case lo50 = 10,920 + 430 = **11,350**, hi90 = 10,920 + 1,080 = **12,000**; death lo50 = 5,323 + 200 = **5,523**, hi90 = 5,323 + 720 = **6,043**. The identical addition rule applies to all other +1 columns.

Cumulative quantiles were obtained from sorted path sums. Many tail sums equal sums of matching marginal quantiles because those ranks are aligned in this deliberately strong-dependence approximation; that equality was not assumed as a general quantile rule. The central reversal demonstrates the distinction beyond +1.

## Uncertainty widths and manual self-check

Central 90% new widths increase with lead time despite the first interval being longer:

- Cases: 1,080 - 270 = **810**; 1,190 - 190 = **1,000**; 1,490 - 130 = **1,360**; 1,860 - 70 = **1,790**.
- Deaths: 720 - 100 = **620**; 760 - 60 = **700**; 1,060 - 35 = **1,025**; 1,390 - 15 = **1,375**.

The eight-day bridge incorporates more reporting exposure than a seven-day interval. Later intervals have increasing uncertainty about the sustained rate, which outweighs their shorter length. Shared scenario uncertainty accumulates rather than averaging away. Cumulative 90% widths are:

- Cases: **810**; 2,270 - 460 = **1,810**; 3,760 - 590 = **3,170**; 5,620 - 660 = **4,960**.
- Deaths: **620**; 1,480 - 160 = **1,320**; 2,540 - 195 = **2,345**; 3,930 - 210 = **3,720**.

Manual checks cover **2 metrics x 2 types x 4 horizons = 16 rows**, nineteen ordered non-negative integer quantiles per row, and the exact requested header. New +1 covers eight days; subsequent new rows each cover seven days. Every cumulative +1 entry equals its anchor plus the matching new entry. All cumulative entries are at least the anchor, and quantiles are non-decreasing across horizons: every path has non-negative increments. Tables and fixed-anchor additions were manually checked against the CSV; no computational validation was used.

Output is `forecasts/numbers/2026-11-10.csv`; supporting reasoning is `reasoning/2026-11-10_numbers-forecast.md`. No same-date output existed at discovery, so no suffix was needed; mounted prior artifacts are unchanged. Principal limitations are absent exact prior endpoints, uncertain reporting delays and reconciliation, unmeasured national intervention effects, finite scenario support, and strongly assumed dependence. The intervals are transparent judgmental predictive intervals, not empirically verified coverage guarantees.
