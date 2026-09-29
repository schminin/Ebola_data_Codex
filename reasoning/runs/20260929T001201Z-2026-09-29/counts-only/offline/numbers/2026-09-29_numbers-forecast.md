# DRC reported confirmed counts forecast, 2026-09-29

## Scope, cutoff, and evidence

This forecast covers population-level reported confirmed cases and reported confirmed deaths in DRC, separately. It does not estimate infections, under-ascertainment, spillover, or a curve-shape event. All arithmetic and sorting below were done by hand. Shell tools were used only to discover/read files, create the output directory, and write/read literal artifacts; no calculation code was used.

Files actually read:

- `run-context.json`: forecast date 2026-09-29, shared issue time 2026-09-29T08:48:40Z, offline counts-only setting.
- `bundle-metadata.json`: bundle available at that same shared issue time.
- `data/processed/DRC_numerical_data_daily.csv`: authoritative national cumulative confirmed cases and deaths, through 2026-09-26. All observed outbreak counts used below come from these two columns.
- `data/processed/DRC_numerical_data_daily_metadata.json`: latest confirmed values agree with the series; source conflicts and provenance caveats described below. The initial long display was truncated; the opening confirmed-count metadata was also read separately, and the conflict section was visible.
- `data/processed/outdated_INSP_reports.csv`: identifies a superseded September 22 report, replaced on September 25. This is provenance evidence, not an alternative count series.
- `reasoning/2026-09-22_numbers-forecast.md`: latest mounted prior reasoning, used as a prior only.
- `prior_forecasts/numbers/2026-09-22.csv`: prior forecast used for the limited retrospective comparison below. Its Uganda rows are outside the present scope.

Directory discovery found only processed numerical/provenance files under `data/`; there were no mounted epidemiological narratives or intervention summaries. No internet or external sources were used. No operational biological or clinical material was needed or included.

The frozen bundle is the availability boundary. Its latest surveillance date precedes the cutoff. The metadata's top-level `checked_at` is July 17 even though its content extends into September: that field cannot establish publication timing for individual observations. I rely on the runtime's frozen-bundle availability contract, without claiming independently verified publication timestamps. No post-cutoff information is used.

The metadata records source disagreement on August 8: alternative confirmed counts 4,209 cases and 1,916 deaths versus the reference series' 4,294 and 1,960; it also records August 25 alternative deaths 2,755 versus reference 2,744. I retain the processed national series throughout. These historical conflicts and the superseded report support allowing reporting uncertainty; they do not justify changing the anchor.

## Anchor and intervals

The latest row reporting either requested metric is September 26, and both are present: **8,067 confirmed cases and 3,901 confirmed deaths**. Neither metric needs carrying forward from an earlier date.

| Horizon | Sunday | Days from anchor | Interval for new |
|---|---|---:|---|
| +1 | 2026-10-04 | 8 | September 27–October 4 inclusive |
| +2 | 2026-10-11 | 15 | October 5–11 inclusive |
| +3 | 2026-10-18 | 22 | October 12–18 inclusive |
| +4 | 2026-10-25 | 29 | October 19–25 inclusive |

The date arithmetic is four days from September 26 to September 30, plus four to October 4, giving 8; adding 7 successively gives 15, 22, 29. These are the first four Sundays strictly after September 29. Missing September 27–29 observations are included in the bridging forecast, not treated as zero reports.

## Recent dynamics and prior comparison

Weekly changes, calculated directly from the reference columns:

| Interval | Cases | Deaths |
|---|---:|---:|
| August 30–September 6 | 6,686 − 6,100 = 586 | 3,226 − 2,950 = 276 |
| September 6–13 | 7,258 − 6,686 = 572 | 3,510 − 3,226 = 284 |
| September 13–20 | 7,733 − 7,258 = 475 | 3,732 − 3,510 = 222 |
| September 5–12 | 7,200 − 6,604 = 596 | 3,475 − 3,175 = 300 |
| September 12–19 | 7,672 − 7,200 = 472 | 3,699 − 3,475 = 224 |
| September 19–26 | 8,067 − 7,672 = 395 | 3,901 − 3,699 = 202 |

The overlapping Sunday and Saturday windows are alternative views, not independent observations. Saturday-window case changes are `(472 − 596)/596 = −124/596`, approximately −20.8%, and `(395 − 472)/472 = −77/472`, approximately −16.3%. Death changes are `−76/300`, approximately −25.3%, and `−22/224`, approximately −9.8%. This supports lowering near-term increments, while moderating extrapolation of the recent decline.

The final daily increments are September 25 cases `7,989 − 7,946 = 43` and deaths `3,852 − 3,833 = 19`, followed by September 26 cases `8,067 − 7,989 = 78` and deaths `3,901 − 3,852 = 49`. Earlier, July 22 added `2,905 − 2,536 = 369` cases and `1,269 − 1,033 = 236` deaths. Such uneven reporting motivates transient fluctuations; the numerical evidence cannot establish whether any particular jump was a backlog. The September 16 death field is blank, not zero; the weekly differences spanning it remain usable. No onset-date, reporting-delay, or surveillance-volume series is available to separate right-truncation, ascertainment changes, and actual incidence. Recent daily values therefore receive no mechanical nowcast correction.

The prior's first target, September 27, has passed, but the reference series stops September 26. No prior horizon has an observed exact endpoint, so interval coverage and exact forecast errors cannot be scored. The partial observation from the prior September 19 anchor is 395 cases and 202 deaths over seven of the eight days. Constant-pace eight-day equivalents are `395 × 8/7 = 3,160/7 = 451.43` cases and `202 × 8/7 = 1,616/7 = 230.86` deaths. These are pace comparisons, not imputed observations. The prior first-interval medians were 555 and 260, respectively: differences from those pace proxies are `555 − 451.43 = 103.57` and `260 − 230.86 = 29.14`. Thus the evidence favors lower central counts, without establishing a scored miss. Compared with the old forecast, I update to the new anchor, lower central increments, retain broad uncertainty, and replace its perfectly aligned quantile accumulation with explicit joint scenarios that permit reporting offsets.

## Central counts, interventions, and uncertainty judgments

For cases, the latest weekly rate gives `395 × 8/7 = 451.43` over the bridge. I choose a slightly higher rounded marginal median of **460**, allowing for uneven recent reports. Subsequent seven-day medians are **375, 350, 330**: `395 × 0.95 = 375.25`, rounded to 375; `375 × 0.94 = 352.5`, rounded to 350; `350 × 0.94 = 329`, rounded to 330. These are judgmental 5–6% central weekly reductions, gentler than the recent 16–21% reductions. There is no imposed future turning date.

Deaths are anchored and projected separately. The latest rate gives `202 × 8/7 = 230.86`, rounded to **230**. Subsequent marginal medians are **185, 175, 165**: `202 × 0.92 = 185.84`, rounded to 185; `185 × 0.95 = 175.75`, rounded to 175; `175 × 0.94 = 164.5`, rounded to 165. These projections smooth the observed slowdown rather than asserting a measured clinical delay. The recent death/case increment ratios are `224/472 ≈ 47.5%` and `202/395 ≈ 51.1%`; they are reporting ratios, not cohort fatality estimates. Future marginal median ratios of `230/460 = 50%`, `185/375 ≈ 49.3%`, `175/350 = 50%`, and `165/330 = 50%` are a consistency check, not a treatment-effect or individual-risk model.

The mounted evidence cannot support a separate numerical effect for pharmaceutical or other interventions within these four weeks. I therefore neither assert that interventions are absent nor add an assumed efficacy adjustment. Any effects already present in the reporting trend enter through that trend; unobserved future changes enter through broad scenario uncertainty. The evidence is too thin to attribute the decline, estimate a death lag, or empirically validate tail probabilities.

Interval calibration is judgmental, informed by the weekly changes, reporting irregularities, observation gap, and partial prior comparison. It is not an empirical coverage claim. The 20-scenario approximation below gives exact model quantiles at the requested percentile grid, but probability assignments are coarse. It allows much faster decline, continued reporting near the recent rate, or increasing weekly reports. Its finite outer support is a limitation for extraordinary backlog events.

## One joint predictive distribution, evaluated by hand

Choose one integer `k` uniformly from `−9, −8, ..., 10`; each of the 20 paths has probability 1/20 = 5%. Set `e = +1` for odd k and `e = −1` for even k. On that same path define the four interval counts as follows:

| Metric | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| Cases | 460 + 20k + 40e | 385 + 25k − 40e | 350 + 30k + 60e | 330 + 30k − 60e |
| Deaths | 230 + 10k + 20e | 189 + 12k − 20e | 175 + 15k + 30e | 165 + 15k − 30e |

Every formula gives nonnegative integer increments on this finite support. The common k represents persistent uncertainty in reporting level/trend, increasingly influential at later horizons. The e terms represent short-lived reporting timing differences that reverse in the next interval. The choices 20,25,30,30 and 10,12,15,15 are hand-selected spreads, not fitted coefficients. The transient magnitudes are 40 and 60 cases, and 20 and 30 deaths: roughly of the order of one day's recent reported counts, increasing farther into the future. Together these choices give broad uncertainty relative to the observed weekly decline. Different slopes for cases and deaths at +2 allow their recent reporting ratios to differ, while the shared scenario assumes strong aggregate co-movement; it does not model a causal death lag.

This is strong positive persistence with incomplete rank alignment between intervals. Exact cancellation of paired transient terms is a simplifying reporting assumption, not an observed fact. Persistent delay uncertainty is represented by k. The median-adjusting constants 385 and 189 make the *sorted* +2 marginal medians 375 and 185. The other constants already equal the requested marginal medians. There is no assumption that the vector of marginal medians itself is a realizable path.

For example, k = 0 gives e = −1 and case increments `(420,425,290,390)`, with sum `420 + 425 + 290 + 390 = 1,525`; death increments are `(210,209,145,195)`, with sum `210 + 209 + 145 + 195 = 759`. Its final cumulative counts are `8,067 + 1,525 = 9,592` and `3,901 + 759 = 4,660`. The same addition is performed on every path before taking cumulative quantiles.

For a sorted 20-value vector use the inverse-CDF quantile `Q(p) = smallest x with F(x) ≥ p`. At p = 5%,10%,...,95%, this selects ranks 1,2,...,19. Rank 20 is retained in the model but is above the largest requested percentile. Discreteness means inclusive interval coverage can exceed its nominal central percentage by one atom; the percentile definitions are exact for this distribution.

### Sorted marginal new counts

These complete vectors, obtained by substituting each k and sorting by hand, specify every new-count CSV entry. Take their first 19 values, in the displayed order, for `lo90,lo80,...,lo10,median,hi10,...,hi80,hi90`.

Cases:

- +1: `260,300,320,340,360,380,400,420,440,460,480,500,520,540,560,580,600,620,640,680`
- +2: `120,170,220,225,270,275,320,325,370,375,420,425,470,475,520,525,570,575,625,675`
- +3: `50,110,140,170,200,230,260,290,320,350,380,410,440,470,500,530,560,590,620,680`
- +4: `0,60,120,150,180,210,240,270,300,330,360,390,420,450,480,510,540,570,630,690`

Deaths:

- +1: `130,150,160,170,180,190,200,210,220,230,240,250,260,270,280,290,300,310,320,340`
- +2: `61,85,109,113,133,137,157,161,181,185,205,209,229,233,253,257,277,281,305,329`
- +3: `25,55,70,85,100,115,130,145,160,175,190,205,220,235,250,265,280,295,310,340`
- +4: `0,30,60,75,90,105,120,135,150,165,180,195,210,225,240,255,270,285,315,345`

As a substitution check, k = −9, e = +1 gives case +2 `385 − 225 − 40 = 120` and death +2 `189 − 108 − 20 = 61`. At k = 10, e = −1 those become `385 + 250 + 40 = 675` and `189 + 120 + 20 = 329`. Later lower-tail zero reports arise at +4 on the lowest scenario: `330 − 270 − 60 = 0` and `165 − 135 − 30 = 0`. They represent a possible interval with no additional reports, not a claim that transmission has ended.

### Cumulative calculation and sorted totals

Write S_h for the sum of the first h new increments on a path. Algebraic addition gives:

| Metric | S1 | S2 | S3 | S4 |
|---|---|---|---|---|
| Cases | same as new +1 | 845 + 45k | 1,195 + 75k + 60e | 1,525 + 105k |
| Deaths | same as new +1 | 419 + 22k | 594 + 37k + 30e | 759 + 52k |

For example, case S2 has constant `460 + 385 = 845`, slope `20 + 25 = 45`, and transient `40e − 40e = 0`. Adding +3 gives constant `845 + 350 = 1,195`, slope `45 + 30 = 75`, transient `60e`; adding +4 gives `1,195 + 330 = 1,525` and `75 + 30 = 105`, with zero transient. Death constants similarly are `230 + 189 = 419`, `419 + 175 = 594`, `594 + 165 = 759`; slopes are `10 + 12 = 22`, `22 + 15 = 37`, `37 + 15 = 52`.

The complete sorted cumulative *increases* are below. For +1 use the new +1 vectors above. For +2 and +4, k runs in ascending order. For +3, the sorted k order is `−8,−9,−6,−7,−4,−5,−2,−3,0,−1,2,1,4,3,6,5,8,7,10,9`, for both metrics. For example, case +3 at k = −8 is `1,195 − 600 − 60 = 535`, and at k = −9 is `1,195 − 675 + 60 = 580`.

Cases:

- S2: `440,485,530,575,620,665,710,755,800,845,890,935,980,1025,1070,1115,1160,1205,1250,1295`
- S3: `535,580,685,730,835,880,985,1030,1135,1180,1285,1330,1435,1480,1585,1630,1735,1780,1885,1930`
- S4: `580,685,790,895,1000,1105,1210,1315,1420,1525,1630,1735,1840,1945,2050,2155,2260,2365,2470,2575`

Deaths:

- S2: `221,243,265,287,309,331,353,375,397,419,441,463,485,507,529,551,573,595,617,639`
- S3: `268,291,342,365,416,439,490,513,564,587,638,661,712,735,786,809,860,883,934,957`
- S4: `291,343,395,447,499,551,603,655,707,759,811,863,915,967,1019,1071,1123,1175,1227,1279`

Take ranks 1–19 and add **8,067 to each case value**, or **3,901 to each death value**, to obtain every cumulative CSV entry. For example, +1 case lo90 is `8,067 + 260 = 8,327`; +2 case median is `8,067 + 845 = 8,912`; +3 death lo50 is `3,901 + 416 = 4,317`; +4 death hi90 is `3,901 + 1,227 = 5,128`. These sorted vectors, anchor additions, and quantile-rank rule are the full hand calculation ledger for the CSV.

Quantiles do not add across intervals: at +2 the case cumulative median increase is 845, whereas the new medians sum to `460 + 375 = 835`. At +4 the cumulative median increase is 1,525 versus `460 + 375 + 350 + 330 = 1,515`. Deaths give 759 versus `230 + 185 + 175 + 165 = 755`. At +1, where there is only one interval, anchor plus each new quantile equals its cumulative counterpart exactly.

## Widths and final manual checks

Case new 90% widths are `640 − 260 = 380`, `625 − 120 = 505`, `620 − 50 = 570`, and `630 − 0 = 630`. Death widths are `320 − 130 = 190`, `305 − 61 = 244`, `310 − 25 = 285`, and `315 − 0 = 315`. The bridge covers eight days; subsequent intervals cover seven, but additional future uncertainty makes their bands wider. Later bands are wider relative to falling central increments. The lower tail allows strong decline or interrupted reporting, and the upper tail allows renewed increases.

Cumulative case 90% widths are 380, `1,250 − 440 = 810`, `1,885 − 535 = 1,350`, and `2,470 − 580 = 1,890`. Death widths are 190, `617 − 221 = 396`, `934 − 268 = 666`, and `1,227 − 291 = 936`. Persistent scenario differences accumulate despite transient offsets.

Manual checks against the written CSV:

- Exactly 16 data rows: two metrics × two types × four horizons. The header matches the requested 27-field schema and has all 19 quantiles in the specified order.
- All selected vectors are ordered and all values are nonnegative integers.
- All pathwise increments are nonnegative, so every path's cumulative count is at least its anchor and non-decreasing. Its marginal quantiles inherit those properties; the displayed vectors and CSV also confirm them directly.
- +1 cumulative quantiles are exactly anchor plus matching +1 new quantiles. Later cumulative quantiles come from sorted path sums, not summed marginal quantiles.
- Dates and interval lengths use the bridge and three subsequent seven-day intervals exactly as specified.
- Every CSV value is determined by the explicit joint formulas, sorted ledgers, anchor additions, and percentile rule above. Observed outbreak figures are traceable to the reference CSV or explicitly identified metadata disagreement; scenario values are forecast judgments, not additional observations.
- Output is DRC only. No exact past-horizon score, intervention effect, or empirical calibration claim is made where the mounted evidence cannot support it.

Output: `forecasts/numbers/2026-09-29.csv`.
