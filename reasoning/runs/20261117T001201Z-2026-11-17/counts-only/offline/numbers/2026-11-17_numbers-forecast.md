DRC reported confirmed counts forecast — 2026-11-17

The forecast date is **2026-11-17**, with information cutoff **2026-11-17T00:37:04Z**, from the pipeline runtime contract and the read `run-context.json`. The read `bundle-metadata.json` records the same frozen-bundle availability time. The targets are the DRC national series' `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. Cases and deaths are modeled separately as reported confirmed counts. No suspected counts are included in either target. This forecast does not estimate infections, under-ascertainment, spillover, or a curve-shape event.

Evidence and availability

Directory discovery found the following relevant files, which were actually read:

- `data/processed/DRC_numerical_data_daily.csv`: read in full; the reference for all observed counts below, ending November 14.
- `data/processed/DRC_numerical_data_daily_metadata.json`: numerical provenance, latest coverage, fallback information, and extraction disagreements. Relevant end-of-file disagreement records were also read separately after the large initial display was truncated. No claim depends on undisplayed material.
- `data/processed/outdated_INSP_reports.csv`: report replacement history.
- `reasoning/2026-11-10_numbers-forecast.md`: the newest and only mounted prior reasoning file, used as a modeling prior rather than as a current surveillance source.
- `prior_forecasts/numbers/2026-11-10.csv`: the mounted previous predictions.
- `run-context.json` and `bundle-metadata.json`: issue date, cutoff, and frozen-bundle provenance.

The discovered data directory contains numerical surveillance files and provenance, but no narrative epidemiological or intervention-effect summary. Other-country files were not used. No internet, external URLs, operational biological material, or clinical instructions were used. The frozen-bundle availability establishes that the mounted data were available by the shared issue time. Individual row publication timestamps are absent; reference dates are not asserted to be publication dates. The metadata's old July `checked_at` timestamp does not establish November publication times. All reference dates used precede the cutoff, and no later information is introduced.

Metadata upstream coverage now ends November 14 at **11,376 cases and 5,568 deaths**, agreeing with the reference. Same-date extraction disagreements remain: November 6 parser cases **10,879**, versus reference **10,878**; October 30 parser deaths **5,372**, versus reference **5,058**; October 11 parser cases **9,065**, versus reference **9,066**. These alternatives are not substituted into the forecast. The replacement-history file also records an October 1 report replaced on October 4. This provenance supports allowing reporting uncertainty; it does not identify the amount or direction of future corrections.

Anchor and intervals

The anchor is **2026-11-14**, the latest date at or before cutoff on which either requested metric is reported. Both metrics are present on that date: **11,376 confirmed cases and 5,568 confirmed deaths**. No older value needs to be carried forward. The missing days between the anchor and issue are unobserved, not zero increments.

| Horizon | horizon_date | days_from_anchor | Dates included in new |
|---|---|---:|---|
| +1 | 2026-11-22 | 8 | November 15–22 inclusive |
| +2 | 2026-11-29 | 15 | November 23–29 inclusive |
| +3 | 2026-12-06 | 22 | November 30–December 6 inclusive |
| +4 | 2026-12-13 | 29 | December 7–13 inclusive |

These are the first four Sundays strictly after November 17. Calendar arithmetic is **22 − 14 = 8**, then **8 + 7 = 15**, **15 + 7 = 22**, **22 + 7 = 29** days. The first new count spans eight days from the anchor; all other new counts span seven days. Targets follow the national series' date convention, not inferred onset dates.

Recent dynamics and prior comparison

All observed case/death numbers in this section come from the reference CSV. Complete seven-day differences, with the start excluded, are:

| Endpoints | Cases | Deaths |
|---|---:|---:|
| October 17–24 | 9,964 − 9,455 = **509** | 4,841 − 4,561 = **280** |
| October 24–31 | 10,467 − 9,964 = **503** | 5,103 − 4,841 = **262** |
| October 31–November 7 | 10,920 − 10,467 = **453** | 5,323 − 5,103 = **220** |
| November 7–14 | 11,376 − 10,920 = **456** | 5,568 − 5,323 = **245** |

The latest case change is **456 − 453 = 3**, or **3/453 ≈ 0.7%**, following **453 − 503 = −50**, approximately **−10%**. Deaths rose **245 − 220 = 25**, approximately **11%**, following **220 − 262 = −42**, approximately **−16%**. Cases have stabilized at a lower recent level, while deaths have rebounded somewhat. Neither series supports mechanically extending the previous decline. An overlapping Sunday check gives November 1–8 increases of **10,990 − 10,532 = 458 cases** and **5,354 − 5,126 = 228 deaths**. Overlapping windows are descriptive checks, not independent observations.

Daily November 8–14 case increments are **70, 52, 72, 83, 57, 62, 60**: **70 + 52 = 122; +72 = 194; +83 = 277; +57 = 334; +62 = 396; +60 = 456**. Death increments are **31, 33, 46, 38, 34, 27, 36**: **31 + 33 = 64; +46 = 110; +38 = 148; +34 = 182; +27 = 209; +36 = 245**. There is no comparably large confirmed-count dump in this latest week. That does not establish the absence of reporting delays.

Missing rows and older jumps caution against interpreting reports as incident occurrence. November 2 is absent; November 1–3 adds **10,668 − 10,532 = 136 cases** and **5,198 − 5,126 = 72 deaths** across two days. October 7–8 lack both target values; October 6–9 adds **8,914 − 8,728 = 186 cases** and **4,315 − 4,205 = 110 deaths** across three days. July 21–22 has a much larger one-day increase, **2,905 − 2,536 = 369 cases** and **1,269 − 1,033 = 236 deaths**. These patterns permit backlog or surveillance changes, but do not identify their causes or permit a numerical right-truncation correction.

The non-target `national_suspected_cases_in_isolation` series also fluctuates sharply: **966** on November 8, **651** on November 9, **981** on November 10, **1,676** on November 11, **1,538** on November 12, **1,055** on November 13, and **1,681** on November 14. These are a stock of suspected cases, not confirmed incidence or a measured conversion pipeline. Their instability is a reason not to narrow uncertainty on the strength of a smooth confirmed-count week. No fraction of this stock is added to the forecast.

The mounted November 10 forecast's first target was **November 15**. That horizon has passed, but the current reference ends November 14. Consequently no passed target has an observed endpoint; neither endpoint error nor interval coverage can be scored. The remaining prior targets, November 22, November 29, and December 6, are still future. November 14 is not substituted for November 15.

A partial comparison uses seven of the prior first interval's eight days. The old anchor was **10,920 cases / 5,323 deaths** on November 7. Observed increases through November 14 are **456 / 245**. Old eight-day new medians were **550 / 280**, and cumulative medians **11,470 / 5,603**. Reaching those medians on the missing final day would require **550 − 456 = 94 cases** and **280 − 245 = 35 deaths**, equivalently **11,470 − 11,376 = 94** and **5,603 − 5,568 = 35**. A uniform-rate allocation of the old case median to seven days gives **550 × 7/8 = 3,850/8 = 481.25**, exceeding 456 by **25.25**. For deaths, **280 × 7/8 = 1,960/8 = 245**, equal to the partial observed increase. These are rate comparisons, not quantiles or endpoint scores. They modestly support a lower case center and a broadly stable death center; they provide no evidence for tightening intervals.

Central forecasts and intervention judgment

Retain the prior's recency weights **1, 2, 3** on the latest three complete seven-day windows, oldest to newest, but recompute levels from the current observations. The exact weights and nearest-five rounding are judgment calls: they damp short-term reporting noise while giving greater weight to recent activity. Their use is supported by the reversal of the preceding decline and the partial prior comparison; they are not estimated biological parameters.

- Cases: **(503 + 2×453 + 3×456)/6 = (503 + 906 + 1,368)/6 = 2,777/6 = 462 5/6**, rounded to **465 per seven days**.
- Deaths separately: **(262 + 2×220 + 3×245)/6 = (262 + 440 + 735)/6 = 1,437/6 = 239.5**, rounded to **240 per seven days**.
- Eight-day case bridge: **465 × 8/7 = 3,720/7 = 531 3/7**, rounded to **530**.
- Eight-day death bridge: **240 × 8/7 = 1,920/7 = 274 2/7**, rounded to **275**.

Thus the weekly case median is lower than the previous forecast by **480 − 465 = 15**, and the weekly death median by **245 − 240 = 5**. Bridge medians are lower by **550 − 530 = 20 cases** and **280 − 275 = 5 deaths**. The death decrease in the smoothed forecast despite the latest observed rebound follows from dropping the older 280-death week and reweighting the remaining observations; it is not a forecast that the latest rebound must reverse. Full-week marginal medians remain at the smoothed levels throughout the horizon. No turning point is imposed.

Deaths use their own reported series. Earlier case activity and delayed reporting of outcomes can affect the death series, but these aggregate counts do not identify a death-lag distribution or cohort fatality probability. No case-fatality multiplier is used.

There is no mounted population-level evidence quantifying the timing, coverage, or effect of pharmaceutical or other interventions during this window. Existing intervention effects may already be present in observed dynamics; future benefits or disruptions remain possible. Therefore no intervention-specific numerical adjustment or effect date is assigned. This is an evidence limitation, not an assumption of zero intervention effect.

Joint predictive distribution and quantiles

Use a hand-calculable distribution with twenty equiprobable scenarios. Choose integer **k uniformly from −9 through 10**, each with probability **1/20 = 5%**. Set **e = +1 for odd k and −1 for even k**, including negative k. Use the same k and e for all four intervals and both metrics. New counts are:

| Metric | N1 | N2 | N3 | N4 |
|---|---|---|---|---|
| Cases | 530 + 25k + 50e | 475 + 30k − 50e | 465 + 40k + 80e | 465 + 40k − 80e |
| Deaths | 275 + 12k + 24e | 244 + 12k − 20e | 240 + 20k + 40e | 240 + 20k − 40e |

The common k creates strong positive dependence across intervals: persistent high or low reported activity continues across weeks. Alternating e terms shift some reports between adjacent intervals, so ranks are not perfectly aligned. A common scenario index also creates positive cross-metric dependence as a convenient approximation, not an estimated causal relationship. The parity construction is a numerical device, not a claim of alternating-week biology or reporting behavior.

The uncertainty structure is retained from the prior after reassessment, while all central levels, anchors, and target dates are updated. Both runs have an eight-day bridge, extraction disagreements persist, the suspected stock is unstable, and no complete endpoint is available to validate narrower intervals. The case bridge coefficients **25,50** conservatively round seven-day reference scales **20×8/7 = 160/7 = 22 6/7** and **40×8/7 = 320/7 = 45 5/7** upward. Death coefficients **12,24** similarly round **10×8/7 = 80/7 = 11 3/7** and **20×8/7 = 160/7 = 22 6/7** upward. The seven-day reference scales and later coefficients are expert judgments inherited as priors, not fitted estimates. Later k coefficients **30,40,40** for cases and **12,20,20** for deaths allow greater uncertainty in the future level; timing amplitudes **50,80,80** and **20,40,40** allow irregular reported increments. Their absolute sizes are unchanged, so slightly lower central levels imply slightly greater relative uncertainty.

N2 constants account for the scenario ranking: the tenth sorted value occurs at **k = −2, e = −1**, giving **475 − 60 + 50 = 465 cases** and **244 − 24 + 20 = 240 deaths**. The tenth sorted k+2e and k−2e are both zero, giving the selected marginal medians for the other intervals. These are marginal medians, not necessarily a single path.

On each scenario, define **S_h = N1 + ... + N_h** and **C_h = anchor + S_h**. Sum within paths before taking marginal quantiles. Use the inverse-CDF convention: Q(p) is the smallest value with cumulative probability at least p. For twenty equally likely paths, percentiles **5,10,...,95** are sorted ranks **1,2,...,19**. Rank ten is the median; rank twenty specifies the uppermost scenario but is not exported. The nineteen ranks map in order to **lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90**. In particular lo10/hi10 are the 45th/55th percentiles and lo90/hi90 the 5th/95th. With discrete atoms, inclusive intervals can contain more probability than their nominal central percentage.

The following sorted ledgers were calculated by hand. Each contains all twenty scenario values. For each new CSV row take the first nineteen values of the corresponding N ledger. For each cumulative row take the first nineteen values of its S ledger and add **11,376** for cases or **5,568** for deaths. These rules trace every exported number without executing calculation code.

Cases, sorted new counts:

- N1: `280,330,355,380,405,430,455,480,505,530,555,580,605,630,655,680,705,730,755,805`
- N2: `155,215,275,285,335,345,395,405,455,465,515,525,575,585,635,645,695,705,765,825`
- N3: `65,145,185,225,265,305,345,385,425,465,505,545,585,625,665,705,745,785,825,905`
- N4: `25,105,185,225,265,305,345,385,425,465,505,545,585,625,665,705,745,785,865,945`

Deaths, sorted new counts:

- N1: `155,179,191,203,215,227,239,251,263,275,287,299,311,323,335,347,359,371,383,407`
- N2: `116,140,164,168,188,192,212,216,236,240,260,264,284,288,308,312,332,336,360,384`
- N3: `40,80,100,120,140,160,180,200,220,240,260,280,300,320,340,360,380,400,420,460`
- N4: `20,60,100,120,140,160,180,200,220,240,260,280,300,320,340,360,380,400,440,480`

Sorting arithmetic: sorted **k+2e** is `−10,−8,−7,−6,−5,−4,−3,−2,−1,0,1,2,3,4,5,6,7,8,9,11`; multiply by the k coefficient and add the constant for N1 and N3. Sorted **k−2e** is `−11,−9,−7,−6,−5,−4,−3,−2,−1,0,1,2,3,4,5,6,7,8,10,12`, giving N4. N2's sorted k order for both metrics is `−9,−7,−5,−8,−3,−6,−1,−4,1,−2,3,0,5,2,7,4,9,6,8,10`. For example its first four case counts are **475 − 270 − 50 = 155**, **475 − 210 − 50 = 215**, **475 − 150 − 50 = 275**, and **475 − 240 + 50 = 285**. Its first death count is **244 − 108 − 20 = 116**.

No clipping is needed. Case minima for N1–N4 are **530 − 200 − 50 = 280**, **475 − 270 − 50 = 155**, **465 − 320 − 80 = 65**, and **465 − 360 − 80 = 25**. Death minima are **275 − 96 − 24 = 155**, **244 − 108 − 20 = 116**, **240 − 160 − 40 = 40**, and **240 − 180 − 40 = 20**.

Adding within scenarios gives these sum formulas:

| Metric | S1 | S2 | S3 | S4 |
|---|---|---|---|---|
| Cases | N1 | 1,005 + 55k | 1,470 + 95k + 80e | 1,935 + 135k |
| Deaths | N1 | 519 + 24k + 4e | 759 + 44k + 44e | 999 + 64k + 4e |

Case constants: **530 + 475 = 1,005; +465 = 1,470; +465 = 1,935**. k coefficients: **25 + 30 = 55; +40 = 95; +40 = 135**. e coefficients: **50 − 50 = 0; +80 = 80; −80 = 0**. Death constants: **275 + 244 = 519; +240 = 759; +240 = 999**. k coefficients: **12 + 12 = 24; +20 = 44; +20 = 64**. e coefficients: **24 − 20 = 4; +40 = 44; −40 = 4**.

S2 and S4 increase with k for both metrics. S3 has sorted k order `−8,−9,−6,−7,−4,−5,−2,−3,0,−1,2,1,4,3,6,5,8,7,10,9`. Its first two case values are **1,470 − 760 − 80 = 630** and **1,470 − 855 + 80 = 695**; death values are **759 − 352 − 44 = 363** and **759 − 396 + 44 = 407**. The complete sorted sums are:

Cases:

- S1: case N1 above.
- S2: `510,565,620,675,730,785,840,895,950,1005,1060,1115,1170,1225,1280,1335,1390,1445,1500,1555`
- S3: `630,695,820,885,1010,1075,1200,1265,1390,1455,1580,1645,1770,1835,1960,2025,2150,2215,2340,2405`
- S4: `720,855,990,1125,1260,1395,1530,1665,1800,1935,2070,2205,2340,2475,2610,2745,2880,3015,3150,3285`

Deaths:

- S1: death N1 above.
- S2: `307,323,355,371,403,419,451,467,499,515,547,563,595,611,643,659,691,707,739,755`
- S3: `363,407,451,495,539,583,627,671,715,759,803,847,891,935,979,1023,1067,1111,1155,1199`
- S4: `427,483,555,611,683,739,811,867,939,995,1067,1123,1195,1251,1323,1379,1451,1507,1579,1635`

Anchor addition is the final hand operation for all cumulative CSV values. At +1 the case lo90, median, hi90 are **11,376 + 280 = 11,656**, **11,376 + 530 = 11,906**, **11,376 + 755 = 12,131**; deaths are **5,568 + 155 = 5,723**, **5,568 + 275 = 5,843**, **5,568 + 383 = 5,951**. Exactly the same rule applies to every intermediate percentile, so the +1 identity holds at all nineteen quantiles.

Later cumulative case medians are **11,376 + 1,005 = 12,381**, **11,376 + 1,455 = 12,831**, **11,376 + 1,935 = 13,311**. Death medians are **5,568 + 515 = 6,083**, **5,568 + 759 = 6,327**, **5,568 + 995 = 6,563**. Final central 90% endpoints are cases **11,376 + 720 = 12,096** and **11,376 + 3,150 = 14,526**, deaths **5,568 + 427 = 5,995** and **5,568 + 1,579 = 7,147**. The sum ledgers and anchor rule also specify every other cumulative endpoint.

For a full path example, **k = 0, e = −1** gives case increments **(480,525,385,545)**. Sums are **480**, **480 + 525 = 1,005**, **1,005 + 385 = 1,390**, **1,390 + 545 = 1,935**; cumulative cases are **11,856,12,381,12,766,13,311**. Death increments are **(251,264,200,280)**, giving sums **251**, **251 + 264 = 515**, **515 + 200 = 715**, **715 + 280 = 995**, and cumulative deaths **5,819,6,083,6,283,6,563**. This verifies pathwise accounting and illustrates why a sequence of marginal medians need not itself be a scenario.

Quantiles do not generally add. Case new medians **530 + 465 = 995** differ from median S2 **1,005**. Case fifth percentiles **280 + 155 = 435** differ from S2's **510**. Death fifth percentiles **155 + 116 = 271** differ from S2's **307**. The different rankings before and after summing generate these differences.

Uncertainty and limits

Central 90% new-count widths across the horizons are cases **755 − 280 = 475**, **765 − 155 = 610**, **825 − 65 = 760**, **865 − 25 = 840**; deaths **383 − 155 = 228**, **360 − 116 = 244**, **420 − 40 = 380**, **440 − 20 = 420**. The first spread incorporates the eight-day bridge and the unreported dates before issue. Later intervals are shorter, but uncertainty about future activity and reporting timing is larger.

Cumulative 90% widths are cases **475**, **1,500 − 510 = 990**, **2,340 − 630 = 1,710**, **3,150 − 720 = 2,430**; deaths **228**, **739 − 307 = 432**, **1,155 − 363 = 792**, **1,579 − 427 = 1,152**. Persistent level uncertainty accumulates under positive dependence, while timing shifts partly cancel.

The intervals are judgmentally calibrated using recent reported variability, provenance uncertainty, and the partial prior comparison. There are too few scored forecasts to establish empirical coverage at the nine nominal levels; here there are no fully observed endpoints from the mounted forecast. The stated probabilities are exact for this approximate distribution, not proven repeated-sample calibration. Twenty atoms and finite support make hand calculation possible but give coarse tails; more extreme outcomes remain a model limitation. Nonnegative increments exclude downward revisions to cumulative totals, consistent with the required output constraints. Available evidence is too thin for a defensible intervention-effect estimate, lag-specific death model, or quantitative delay adjustment.

Manual self-check

- The CSV has **4 metrics/types combinations × 4 horizons = 16 rows**, with the requested header: eight identifier fields and nineteen quantile fields. Each metric/type has +1 through +4 exactly once.
- All exported values are nonnegative integers, ordered lo90 through median to hi90. The smallest increment in the complete distribution is **20 deaths**.
- Every scenario starts from the correct anchor and adds nonnegative increments. Therefore all cumulative marginal quantiles are at least the anchor and non-decreasing across horizons. The CSV cumulative columns were also manually compared across rows.
- At +1 every cumulative quantile is its matching new quantile plus **11,376** for cases or **5,568** for deaths. Later cumulative rows use path-sum quantiles, not sums of marginal quantiles.
- Sundays are **November 22, November 29, December 6, December 13**. days_from_anchor is **8,15,22,29**; the new intervals are eight days then seven days each.
- Every forecast number follows from the explicit scenario formulas, sorting orders, complete ledgers, inverse-CDF rule, and anchor additions. All observed outbreak figures trace to files actually read; alternative extractions and previous predictions are explicitly distinguished.
- The previous forecast has no observed passed endpoint. Its partial comparison informed the updated center without an invented coverage score. Reporting uncertainty remains broad.

Outputs: `forecasts/numbers/2026-11-17.csv` and `reasoning/2026-11-17_numbers-forecast.md`. Discovery found no same-date output, so no version suffix was required. Tools only discovered and read files, created the output directory, and wrote or displayed literal text. All arithmetic, sorting, calendar calculations, and checks were performed by hand; no script or executed code computed forecast values or intermediate quantities.
