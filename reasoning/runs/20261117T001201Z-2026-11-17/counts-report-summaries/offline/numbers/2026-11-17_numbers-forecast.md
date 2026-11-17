# DRC reported confirmed counts forecast, 17 November 2026

## Scope, cutoff, and evidence

The runtime contract supplies forecast_date **2026-11-17** and information cutoff **2026-11-17T00:37:04Z**. Targets are DRC reported cumulative confirmed cases and reported cumulative confirmed deaths, separately, and their interval increases. The reference columns are `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths` in `data/processed/DRC_numerical_data_daily.csv`. Suspected counts are excluded. This artifact forecasts reported counts only; it does not estimate infections, under-ascertainment, spillover, or a curve-shape-change date.

All numerical work below was done by hand. Tools listed, searched, read, and wrote files; no scripts, calculators, or numerical code computed the forecast, intermediate quantities, or checks. No internet or Git was used. Only population-level surveillance and response findings were retained. Biological and clinical implementation material was excluded from the forecast and this document.

Directory discovery found the consolidated summaries to be newest: `context_summary.json` modified 16 November at 19:00; `spread_summary.json` at 18:56; `pharma_summary.json` at 18:54; and `npi_summary.json` at 18:52. Dated run-output alternatives were from September. Modification times select the files; publication dates of the findings, rather than modification times, establish cutoff eligibility. The numerical series ends on 14 November. All selected findings below were published no later than 15 November and are eligible. Files actually read and evidence used:

- `data/processed/DRC_numerical_data_daily.csv`: the full national series through 14 November. Every observed national case/death value and difference in this document comes from this file. Missing dates are not zero-count observations.
- `data/processed/DRC_numerical_data_daily_metadata.json`: the case and death component metadata both give latest date 14 November and values **11,376** and **5,568**, matching the series. The fallback identifies INSP report 184, `2026-11-14_INSP_report.pdf`. The old top-level `checked_at` is not used as publication evidence. Conflict records were also read.
- `data/spread-summaries/spread_summary.json`: the DRC country record has status **active**, with latest confirmed-case reporting date **14 November**; its report history dates `2026-11-14_INSP_report.pdf` to **15 November**. This supports the anchor's eligibility and continuing activity. Other countries are not inputs to this forecast.
- `data/context-summaries/context_summary.json`: the final North Ubangi funding/resources entry, sourced to the 14 November report published 15 November, says communication credit was insufficient for contact follow-up and active case finding. This supports reporting and response uncertainty, without quantifying a national count correction.
- `data/npi-summaries/npi_summary.json`: the contact-follow-up entry reports that Ituri followed **4,258 of 5,298 contacts (80.4%)** on 14 November; its history identifies publication on 15 November. The percentage is source-reported, not newly calculated. This is evidence of substantial but incomplete follow-up, not a national effectiveness estimate.
- `data/pharma-summaries/pharma_summary.json`: the Haut-Uele vaccination-coverage entry reports continued vaccination in Isiro, Wamba, Pawa, and Rungu, with expansion under way, for 11–12 November, published 12–13 November. It reports **1,809 vaccinated of 2,513 preregistered**, or source-reported **72%** of the active frontline-personnel target. This is coverage of a selected local target, not national effective coverage. The Mambasa entry reports the launch of a treatment centre for 12 November, published 13 November, without an exact opening date. The final entry reports ongoing pharmaceutical research in Ituri for 14 November, published 15 November, without a population-level outcome estimate. Only these high-level coverage, capacity, and evidence-availability findings are used; no implementation details are adopted.
- `reasoning/2026-11-10_numbers-forecast.md` and `prior_forecasts/numbers/2026-11-10.csv`: the mounted previous reasoning and forecast, used for the comparison below. Earlier source documents cited within the prior reasoning were not independently read and are not treated as fresh evidence.

Disagreement is explicit: the metadata records a parser alternative of **10,879 cases** for 6 November versus reference **10,878**, and **5,372 deaths** for 30 October versus reference **5,058**. The conflict resolution retains the reference figures. I use the CSV, never average the alternatives or add the discrepancies as a backlog. Its anchor agrees with the metadata. Local response counts above are not added to national case/death totals. Source-reported vaccination coverage is not assumed to imply protection against this outbreak or a measurable national mortality effect.

## Anchor and dates

The latest eligible date with either target is **2026-11-14**, with both targets present: **11,376 confirmed cases** and **5,568 confirmed deaths**. These are fixed reporting anchors, not estimates of true infections or eventual outcomes. No rows for 15–17 November are available.

| Horizon | Sunday | days_from_anchor | Dates included in new | Length |
| --- | --- | ---: | --- | ---: |
| +1 | 2026-11-22 | 8 | 15–22 November | 8 days |
| +2 | 2026-11-29 | 15 | 23–29 November | 7 days |
| +3 | 2026-12-06 | 22 | 30 November–6 December | 7 days |
| +4 | 2026-12-13 | 29 | 7–13 December | 7 days |

These are the first four Sundays strictly after Tuesday 17 November. Hand date arithmetic: 22 - 14 = **8**; 8 + 7 = **15**; 15 + 7 = **22**; 22 + 7 = **29**. The bridge includes unreported pre-issue days. Later days_from_anchor fields are cumulative offsets; later new-count intervals remain seven days each.

## Recent counts and hand arithmetic

| Date | Confirmed cases | Confirmed deaths |
| --- | ---: | ---: |
| 2026-10-24 | 9964 | 4841 |
| 2026-10-31 | 10467 | 5103 |
| 2026-11-07 | 10920 | 5323 |
| 2026-11-08 | 10990 | 5354 |
| 2026-11-09 | 11042 | 5387 |
| 2026-11-10 | 11114 | 5433 |
| 2026-11-11 | 11197 | 5471 |
| 2026-11-12 | 11254 | 5505 |
| 2026-11-13 | 11316 | 5532 |
| 2026-11-14 | 11376 | 5568 |

Complete Saturday-to-Saturday additions:

- Cases: 10,467 - 9,964 = **503**; 10,920 - 10,467 = **453**; 11,376 - 10,920 = **456**. The latest week changes by (456 - 453) / 453 = 3 / 453, approximately **+0.7%**, after -50 / 503, approximately **-9.9%**. Two recent weeks are nearly level, rather than supporting continued extrapolation of the earlier decrease.
- Deaths: 5,103 - 4,841 = **262**; 5,323 - 5,103 = **220**; 5,568 - 5,323 = **245**. The latest change is 25 / 220, approximately **+11.4%**, following -42 / 262, approximately **-16.0%**. This calls for a modest upward level update, not a sustained acceleration assumption.

Daily case additions for 8–14 November are **70, 52, 72, 83, 57, 62, 60**. Hand sum: 70 + 52 = 122; + 72 = 194; + 83 = 277; + 57 = 334; + 62 = 396; + 60 = **456**. Death additions are **31, 33, 46, 38, 34, 27, 36**: 31 + 33 = 64; + 46 = 110; + 38 = 148; + 34 = 182; + 27 = 209; + 36 = **245**. No single latest-week increment dominates the total.

Reporting timing remains important. The reference series omits 2 November: 10,668 - 10,532 = **136 cases** and 5,198 - 5,126 = **72 deaths** span 2–3 November, not one day. I do not redistribute those counts to invented daily observations. The unreported days after the anchor are likewise not interpreted as cessation. Reconciliation, access limitations, and right-truncation can distort recent reports. The selected evidence does not identify a current national backlog, a national change in ascertainment, or a delay distribution; therefore no fixed backlog, testing-scale correction, or imputed infection count is added.

Deaths are projected independently of any fixed case fraction. The recent reporting-period ratios are 220 / 453, approximately **48.6%**, and 245 / 456, approximately **53.7%**. These are not cohort fatality risks. Outcome and reporting lags are not identified well enough to fit a defensible lag model.

## Prior comparison and changes

The mounted 10 November forecast's first Sunday, **15 November**, has passed, but the current reference series stops on **14 November**. There is no observed exact endpoint for any mounted prior horizon. Thus completed-horizon error, interval coverage, and a calibration score cannot be calculated. I do not substitute 14 November for 15 November.

The prior anchor was 7 November, **10,920 cases and 5,323 deaths**. Its eight-day +1 medians were **540 new cases and 260 new deaths**, giving **11,460 and 5,583 cumulative** for 15 November. Seven observed days now add **456 and 245**. Against the full-interval medians the partial differences are 456 - 540 = **-84** and 245 - 260 = **-15**, equivalently 11,376 - 11,460 = -84 and 5,568 - 5,583 = -15. One day is still missing from that comparison.

For a level check only, prorate the old bridge uniformly: 540 x 7 / 8 = 3,780 / 8 = **472.5 cases**; 260 x 7 / 8 = 1,820 / 8 = **227.5 deaths**. Observations differ by 456 - 472.5 = **-16.5** and 245 - 227.5 = **+17.5**. A prorated median is a heuristic benchmark, not a scored predictive quantile.

The new central seven-day levels become **460 cases and 240 deaths**, versus prior **470 and 230**. The bridge medians become **530 and 270**, versus **540 and 260**. I replace the prior's separately elicited later-interval grids with a transparent linear scenario-slope construction below. Case upper-tail growth is somewhat moderated because the two latest case weeks are nearly equal; death uncertainty remains relatively large given the rebound and lag ambiguity. These are judgmental changes, not evidence that nominal coverage has been verified. The small central rank reversal in interval 2 is retained as a reporting-timing approximation, not fitted to the partial comparison.

## Central levels, intervention assessment, and uncertainty choices

Use a two-to-one weight on the latest complete week relative to the preceding week, then round to tens. Both the weight and rounding are explicit smoothing judgments:

- Cases: (2 x 456 + 453) / 3 = (912 + 453) / 3 = 1,365 / 3 = **455**, rounded to **460 per seven days**.
- Deaths: (2 x 245 + 220) / 3 = (490 + 220) / 3 = 710 / 3 = **236.67**, approximately, rounded to **240 per seven days**.
- Case bridge: 460 x 8 / 7 = 3,680 / 7 = **525.71**, approximately, rounded to **530**.
- Death bridge: 240 x 8 / 7 = 1,920 / 7 = **274.29**, approximately, rounded to **270**.

The central reporting level is held approximately steady over the window. The evidence supports neither imposing an additional national turning point nor maintaining a fixed exponential decline or increase. Contact follow-up and greater response capacity could lower future reported additions; incomplete reach and communication constraints could limit those effects or delay reporting. Vaccination activity is documented, but the selected coverage evidence supplies neither a national effectiveness estimate nor a basis to assign a specific decline during this window. Ongoing pharmaceutical research supplies no demonstrated national count effect. Potential benefits enter the lower paths, while sustained activity and reporting catch-up enter upper paths. Effects already present in the observed reporting level are not subtracted again. Separate intervention coefficients, death lags, and scheduled effect dates would be unsupported.

Calibration here is a judgmental attempt informed by recent reporting variation, the partial prior comparison, and qualitative uncertainty. Empirical repeated-sample calibration cannot be established from the available exact endpoints. The distributions are deliberately wider than independent daily-count noise and asymmetric to the upside. Every off-centre number in the input tables is an explicit elicitation, not a hidden fitted estimate.

For cases, bridge Q25/Q75 = **430/700** and Q5/Q95 = **280/1,100**, around median 530. The seven-day baseline Q25/Q75 = **360/660** and Q5/Q95 = **210/1,180**, around median 460. The upper baseline range allows both a higher persistent reporting rate and catch-up; the lower range permits weaker reporting or response-associated reductions. The eight-day bridge has more exposure than one week but less uncertainty about the future rate than later intervals.

For deaths, corresponding bridge values are **205/425** and **110/800**, around 270; seven-day baseline values are **165/410** and **70/850**, around 240. Wider relative death tails reflect the latest rebound and unmeasured outcome/reporting lags. The intermediate elicited ranks use closer spacing centrally and larger spacing in the upper tail. Integer precision provides reproducibility, not certainty at single-count resolution.

## One joint predictive distribution

Choose one scenario r from **1–20**, each with probability **1/20 = 5%**, for both metrics and all four intervals. Each metric has three elicited inputs: bridge addition N1, seven-day baseline B, and change D between later weekly additions. Ordinarily **N2 = B**, **N3 = B + D**, and **N4 = B + 2D**. The only exception is to exchange the N2 values of scenarios 9 and 10 within each metric, permitting a small timing shift between the bridge and next week while preserving the N2 marginal distribution.

Negative D in lower scenarios permits falling reports; positive D in upper scenarios permits continuing growth/catch-up. Their magnitudes increase toward the tails because sustained rate uncertainty matters more there. This linear construction is deliberately less aggressive than indefinite compound growth. D is an elicited reporting-path slope, not an estimated biological parameter. All four additions are non-negative. The medians of N2, N3, and N4 are the smoothed levels above.

Strong positive dependence across weeks reflects a shared uncertain reporting level and response environment. Pairing the same r across metrics adds positive case/death association without making deaths a fixed fraction of cases. Dependence is assumed, not measured; the construction omits independent weekly shocks and detailed delays. It is a coarse finite-support approximation with a deliberately broad unreported top scenario. Cumulative deaths remain below cumulative cases on all paired paths.

On every path, **S1 = N1; S2 = N1 + N2; S3 = S2 + N3; S4 = S3 + N4**. Cumulative counts equal the relevant anchor plus S. The following tables contain the complete elicited inputs and hand-computed additions and sums.

| r | Cases N1 | B | D | N2 | N3 | N4 | S2 | S3 | S4 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 280 | 210 | -60 | 210 | 150 | 90 | 490 | 640 | 730 |
| 2 | 330 | 260 | -50 | 260 | 210 | 160 | 590 | 800 | 960 |
| 3 | 370 | 300 | -40 | 300 | 260 | 220 | 670 | 930 | 1150 |
| 4 | 400 | 330 | -35 | 330 | 295 | 260 | 730 | 1025 | 1285 |
| 5 | 430 | 360 | -30 | 360 | 330 | 300 | 790 | 1120 | 1420 |
| 6 | 450 | 380 | -25 | 380 | 355 | 330 | 830 | 1185 | 1515 |
| 7 | 470 | 400 | -20 | 400 | 380 | 360 | 870 | 1250 | 1610 |
| 8 | 490 | 420 | -15 | 420 | 405 | 390 | 910 | 1315 | 1705 |
| 9 | 510 | 440 | -10 | 460 | 430 | 420 | 970 | 1400 | 1820 |
| 10 | 530 | 460 | 0 | 440 | 460 | 460 | 970 | 1430 | 1890 |
| 11 | 550 | 485 | 10 | 485 | 495 | 505 | 1035 | 1530 | 2035 |
| 12 | 580 | 515 | 20 | 515 | 535 | 555 | 1095 | 1630 | 2185 |
| 13 | 610 | 550 | 35 | 550 | 585 | 620 | 1160 | 1745 | 2365 |
| 14 | 650 | 600 | 50 | 600 | 650 | 700 | 1250 | 1900 | 2600 |
| 15 | 700 | 660 | 70 | 660 | 730 | 800 | 1360 | 2090 | 2890 |
| 16 | 760 | 740 | 90 | 740 | 830 | 920 | 1500 | 2330 | 3250 |
| 17 | 840 | 840 | 120 | 840 | 960 | 1080 | 1680 | 2640 | 3720 |
| 18 | 950 | 980 | 160 | 980 | 1140 | 1300 | 1930 | 3070 | 4370 |
| 19 | 1100 | 1180 | 220 | 1180 | 1400 | 1620 | 2280 | 3680 | 5300 |
| 20 | 1400 | 1500 | 300 | 1500 | 1800 | 2100 | 2900 | 4700 | 6800 |

| r | Deaths N1 | B | D | N2 | N3 | N4 | S2 | S3 | S4 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 110 | 70 | -20 | 70 | 50 | 30 | 180 | 230 | 260 |
| 2 | 140 | 100 | -20 | 100 | 80 | 60 | 240 | 320 | 380 |
| 3 | 165 | 125 | -20 | 125 | 105 | 85 | 290 | 395 | 480 |
| 4 | 185 | 145 | -20 | 145 | 125 | 105 | 330 | 455 | 560 |
| 5 | 205 | 165 | -20 | 165 | 145 | 125 | 370 | 515 | 640 |
| 6 | 220 | 185 | -15 | 185 | 170 | 155 | 405 | 575 | 730 |
| 7 | 235 | 200 | -10 | 200 | 190 | 180 | 435 | 625 | 805 |
| 8 | 245 | 215 | -10 | 215 | 205 | 195 | 460 | 665 | 860 |
| 9 | 255 | 230 | -5 | 240 | 225 | 220 | 495 | 720 | 940 |
| 10 | 270 | 240 | 0 | 230 | 240 | 240 | 500 | 740 | 980 |
| 11 | 290 | 260 | 10 | 260 | 270 | 280 | 550 | 820 | 1100 |
| 12 | 315 | 285 | 20 | 285 | 305 | 325 | 600 | 905 | 1230 |
| 13 | 345 | 320 | 30 | 320 | 350 | 380 | 665 | 1015 | 1395 |
| 14 | 380 | 360 | 45 | 360 | 405 | 450 | 740 | 1145 | 1595 |
| 15 | 425 | 410 | 65 | 410 | 475 | 540 | 835 | 1310 | 1850 |
| 16 | 480 | 470 | 90 | 470 | 560 | 650 | 950 | 1510 | 2160 |
| 17 | 550 | 550 | 120 | 550 | 670 | 790 | 1100 | 1770 | 2560 |
| 18 | 650 | 670 | 160 | 670 | 830 | 990 | 1320 | 2150 | 3140 |
| 19 | 800 | 850 | 230 | 850 | 1080 | 1310 | 1650 | 2730 | 4040 |
| 20 | 1100 | 1150 | 300 | 1150 | 1450 | 1750 | 2250 | 3700 | 5450 |

## Quantile extraction and trace of every CSV value

Use the lower inverse CDF: Q(p) is the smallest value whose cumulative probability is at least p. With twenty equally probable scenarios, Q5, Q10, ..., Q95 are sorted positions **1, 2, ..., 19**. The median is position 10, not the average of positions 10 and 11. Position 20 completes the distribution's upper 5%. Discreteness and ties mean inclusive interval coverage can exceed the nominal label.

| CSV field | lo90 | lo80 | lo70 | lo60 | lo50 | lo40 | lo30 | lo20 | lo10 | median | hi10 | hi20 | hi30 | hi40 | hi50 | hi60 | hi70 | hi80 | hi90 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Percentile | 5 | 10 | 15 | 20 | 25 | 30 | 35 | 40 | 45 | 50 | 55 | 60 | 65 | 70 | 75 | 80 | 85 | 90 | 95 |
| Sorted position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |

For new +1/+3/+4, take rows 1–19 of N1/N3/N4. For new +2, take B, which is the sorted N2 column. For cumulative +1, add **11,376** or **5,568** to rows 1–19 of N1. For cumulative +2/+3/+4, add that metric's anchor to rows 1–19 of S2/S3/S4. All S columns are already sorted, including the case S2 tie. These rules trace all **16 x 19 = 304** quantile fields to explicit inputs and hand additions; the date table supplies the remaining row labels. No interpolation or further rounding is applied.

Worked arithmetic illustrating the construction and anchor additions:

- Case scenario 4: N3 = 330 - 35 = **295**; N4 = 330 - 70 = **260**. S2 = 400 + 330 = **730**; S3 = 730 + 295 = **1,025**; S4 = 1,025 + 260 = **1,285**. Cumulative lo60 values are 11,376 + 400 = **11,776**; + 730 = **12,106**; + 1,025 = **12,401**; + 1,285 = **12,661**, each added to the fixed anchor.
- Case scenario 10: 530 + 440 = **970**; + 460 = **1,430**; + 460 = **1,890**. Cumulative medians are **11,906; 12,346; 12,806; 13,266**. Summing marginal new medians gives 530 + 460 + 460 + 460 = **1,910**, which is not 1,890.
- Case scenario 19: N3 = 1,180 + 220 = **1,400**; N4 = 1,180 + 440 = **1,620**. S2 = 1,100 + 1,180 = **2,280**; + 1,400 = **3,680**; + 1,620 = **5,300**. Cumulative hi90 values are **12,476; 13,656; 15,056; 16,676** after adding 11,376.
- Death scenario 6: N3 = 185 - 15 = **170**; N4 = 185 - 30 = **155**. 220 + 185 = **405**; + 170 = **575**; + 155 = **730**. Adding 5,568 gives cumulative lo40 values **5,788; 5,973; 6,143; 6,298**.
- Death scenario 10: 270 + 230 = **500**; + 240 = **740**; + 240 = **980**. Cumulative medians are **5,838; 6,068; 6,308; 6,548**. Marginal new medians sum to 270 + 240 + 240 + 240 = **990**, not 980.
- Death scenario 19: 850 + 230 = **1,080**; 850 + 460 = **1,310**. 800 + 850 = **1,650**; + 1,080 = **2,730**; + 1,310 = **4,040**. Adding 5,568 gives cumulative hi90 values **6,368; 7,218; 8,298; 9,608**.
- At +1 every cumulative quantile equals anchor plus its matching new quantile. For example case lo50 is 11,376 + 430 = **11,806**; death hi50 is 5,568 + 425 = **5,993**. The same rule applies to all nineteen +1 columns.

Cumulative quantiles come from sorted path sums, not addition of marginal quantiles. Many tail values happen to add because ranks are aligned under the strong-dependence approximation. The central reversal demonstrates why that is not a general quantile identity beyond +1.

## Widths, checks, and limitations

Hand-computed central 90% new widths:

- Cases: 1,100 - 280 = **820**; 1,180 - 210 = **970**; 1,400 - 150 = **1,250**; 1,620 - 90 = **1,530**.
- Deaths: 800 - 110 = **690**; 850 - 70 = **780**; 1,080 - 50 = **1,030**; 1,310 - 30 = **1,280**.

The first interval covers eight days. Later intervals cover seven but carry more uncertainty about the reporting rate and its direction. That uncertainty outweighs the shorter exposure. Shared scenario effects accumulate, so cumulative uncertainty does not average away. Cumulative 90% widths equal upper minus lower S:

- Cases: **820**; 2,280 - 490 = **1,790**; 3,680 - 640 = **3,040**; 5,300 - 730 = **4,570**.
- Deaths: **690**; 1,650 - 180 = **1,470**; 2,730 - 230 = **2,500**; 4,040 - 260 = **3,780**.

Manual self-check: **2 metrics x 2 types x 4 horizons = 16 rows**. The header matches the requested schema. Each row has nineteen non-negative integer quantiles in the requested ascending order. N2 is sorted before extraction. All path additions are non-negative; therefore all cumulative quantiles are at least their anchor and non-decreasing across horizons. Every +1 cumulative entry equals its anchor plus the corresponding new entry. The bridge and subsequent seven-day intervals match the date table. Scenario sums and fixed-anchor additions were checked by hand against the written CSV. No computational validation was used.

Outputs: `forecasts/numbers/2026-11-17.csv` and `reasoning/2026-11-17_numbers-forecast.md`. No same-date files were present at discovery, so no suffix was needed. Mounted prior artifacts were left unchanged. Principal limitations are unavailable exact prior endpoints, uncertain reporting delays and reconciliation, unmeasured national intervention effects, finite scenario support, and assumed dependence. These are transparent judgmental predictive intervals; their nominal coverage is not an empirically verified guarantee.
