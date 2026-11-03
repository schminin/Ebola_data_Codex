# DRC reported confirmed counts forecast — 2026-11-03

## Target, cutoff, and evidence

This forecasts DRC reported confirmed cases and reported confirmed deaths, separately, as defined by `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths` in `data/processed/DRC_numerical_data_daily.csv`. It supplies new and cumulative count distributions, not estimates of infections, under-ascertainment, spillover, or a curve-shape event.

The runtime contract and the read `run-context.json` specify forecast date **2026-11-03** and information cutoff **2026-11-03T00:50:55Z**. The read `bundle-metadata.json` gives that same frozen-bundle availability time. All observations used are in that bundle and have reference dates before cutoff. Individual publication timestamps are not supplied for every row; I use the frozen-bundle availability as cutoff provenance. The metadata's old July `checked_at` field is not an October publication timestamp. No source linked in the metadata was fetched.

Files discovered and actually read:

- `data/processed/DRC_numerical_data_daily.csv`: the entire reference series, ending October 31. Every observed case/death count below comes from the two requested columns unless explicitly identified as a metadata disagreement or an earlier prediction.
- `data/processed/DRC_numerical_data_daily_metadata.json`: source coverage, combined-series and latest fallback records, and October extraction disagreements. Only numerical surveillance provenance was used.
- `data/processed/outdated_INSP_reports.csv`: report replacement history, including the October 1 report replaced on October 4.
- `reasoning/2026-10-27_numbers-forecast.md`: the newest and only mounted prior reasoning, read in full as a modeling prior. Its descriptions of other vintages are not newly verified evidence in this run.
- `prior_forecasts/numbers/2026-10-27.csv`: the mounted prior predictions used for the comparison below.
- `run-context.json` and `bundle-metadata.json`: dates and frozen-input provenance.

Directory discovery found numerical surveillance and provenance files, but no mounted narrative epidemiological or intervention-effect summary. Other-country data were not used. All calculations and ordering were done by hand; tools only listed, searched, read, and wrote literal files. No script or executed code computed forecast values, intermediate quantities, or numerical checks. No operational biological or clinical material was used.

The metadata's upstream coverage ends October 29 at **10,351 cases and 5,026 deaths**; its October 31 fallback gives **10,467 and 5,103**, matching the reference. This is a coverage difference rather than a same-date contradiction. Actual extraction disagreements include October 11 cases **9,065** in the parser versus **9,066** in the reference, and October 4 parser values **4 cases / 2 deaths** versus reference **8,603 / 4,148**. The reference series governs. The replacement history and extraction discrepancies support reporting uncertainty, not replacing reference counts with alternative extractions.

## Anchor and calendar

The latest date reporting either requested metric is **2026-10-31**. Both metrics are present: **10,467 confirmed cases** and **5,103 confirmed deaths**. Neither anchor requires carrying forward an older value. The missing death entry on October 30 is not zero deaths.

| Horizon | Sunday | days_from_anchor | Dates contributing to new |
|---|---|---:|---|
| +1 | 2026-11-08 | 8 | November 1–8 inclusive |
| +2 | 2026-11-15 | 15 | November 9–15 inclusive |
| +3 | 2026-11-22 | 22 | November 16–22 inclusive |
| +4 | 2026-11-29 | 29 | November 23–29 inclusive |

These are the first four Sundays strictly after November 3. October 31 to November 8 is **8 days**; then **8 + 7 = 15**, **15 + 7 = 22**, and **22 + 7 = 29**. The first interval includes the unreported days between anchor and issue as well as the remaining days to the first Sunday. Later increments each span seven days. These are report-date targets, not onset-date targets.

## Recent dynamics and comparison with the prior

Complete seven-day differences ending on Saturdays avoid treating a missing intermediate daily report as a zero:

| Endpoint pair (start excluded, end included) | Cases | Deaths |
|---|---:|---:|
| October 10–17 | 9,455 − 8,978 = **477** | 4,561 − 4,336 = **225** |
| October 17–24 | 9,964 − 9,455 = **509** | 4,841 − 4,561 = **280** |
| October 24–31 | 10,467 − 9,964 = **503** | 5,103 − 4,841 = **262** |

Case weekly changes are **509 − 477 = 32**, then **503 − 509 = −6**. Death changes are **280 − 225 = 55**, then **262 − 280 = −18**. This supports updating the level of both reported series upward from the prior's smoothed levels, but not extrapolating sustained exponential growth or imposing a turning point. Window alignment matters: October 11–18 gives **9,552 − 9,066 = 486 cases** and **4,602 − 4,381 = 221 deaths**; October 18–25 gives **10,060 − 9,552 = 508 cases** and **4,887 − 4,602 = 285 deaths**. These overlapping comparisons are descriptive, not independent observations.

Reporting artifacts remain material. October 7–8 lack both target counts; October 6–9 changes of **8,914 − 8,728 = 186 cases** and **4,315 − 4,205 = 110 deaths** cover three days. October 30 lacks deaths, so **5,103 − 5,026 = 77 deaths** from October 29–31 covers two days. A historical one-day jump on July 21–22 was **2,905 − 2,536 = 369 cases** and **1,269 − 1,033 = 236 deaths**. These are evidence of irregular reporting increments, not proof of any particular backlog or surveillance expansion mechanism. The bundle cannot identify reporting-delay or right-truncation distributions, or quantify changes in ascertainment; no numerical correction for them is defensible here.

The mounted October 27 forecast's first target, **November 1**, has passed, but the reference ends **October 31**. Therefore no completed prior target has an observed endpoint for scoring. The remaining prior targets, November 8, 15, and 22, are future at issue. I neither substitute October 31 for November 1 nor treat the missing endpoint as zero.

A partial comparison is possible. The prior anchor was **9,964 / 4,841** on October 24. Seven of its eight first-interval days have now added **503 cases / 262 deaths**, against its eight-day new medians **545 / 280** and cumulative medians **10,509 / 5,121**. The observed partial increments are **545 − 503 = 42 cases** and **280 − 262 = 18 deaths** short of those endpoint medians. A rate-only comparison allocates the old case median across seven days as **545 × 7/8 = 3,815/8 = 476 7/8**, below 503 by **26 1/8**. For deaths, **280 × 7/8 = 245**, below 262 by **17**. These prorated medians are not seven-day quantiles, and provide neither endpoint errors nor coverage scores.

The partial comparison supports a modest level increase. The new complete-window calculation below raises full-week medians by **495 − 475 = 20 cases** and **255 − 245 = 10 deaths**. I retain the prior's broad dependence and uncertainty structure because there is still no scored endpoint to justify narrowing it. The prior is used as a modeling prior; its output counts are not substituted for current observations, and the levels and anchors are recalculated from this vintage.

## Central forecast and explicit judgments

Use the last three complete weekly increments with equal weights, a smoothing judgment that limits overreaction to one elevated week:

- Cases: **(477 + 509 + 503)/3 = (986 + 503)/3 = 1,489/3 = 496 1/3**, rounded to the nearest five gives **495 per seven days**.
- Deaths independently: **(225 + 280 + 262)/3 = (505 + 262)/3 = 767/3 = 255 2/3**, rounded to the nearest five gives **255 per seven days**.
- Eight-day case bridge: **495 × 8/7 = 3,960/7 = 565 5/7**, rounded to the nearest five gives **565**.
- Eight-day death bridge: **255 × 8/7 = 2,040/7 = 291 3/7**, rounded to the nearest five gives **290**.

Later marginal new medians remain **495 cases / 255 deaths**. The first interval is larger because it lasts eight days. A flat weekly median represents weakly identified trend after recent increases and reversals, not a claim that transmission is constant. Rising and falling reported activity remain in the predictive distribution. Rounding to five avoids implying precision unsupported by the evidence.

Deaths are modeled from their own series. Reporting delays and earlier case activity may contribute to the observed death totals, but the data do not establish a cohort fatality probability or a case-to-death lag distribution. I do not multiply case forecasts by a fatality fraction.

There is no mounted evidence quantifying the timing, coverage, or population effect of pharmaceutical or other interventions over this forecast window. Existing effects can already be reflected in observed counts; future benefits or response disruptions are among the reasons counts could be lower or higher. I make no intervention-specific adjustment and do not assume interventions are ineffective. Counts alone are too thin to attribute the recent movements to any intervention.

The interval calibration is judgmental: recent reporting variation, missing entries, historical large increments, extraction conflicts, and the partial prior comparison inform it. Nine nominal interval levels cannot be empirically calibrated from this small validation record. The probabilities below are exact for the stated approximate predictive distribution, not demonstrated repeated-sample coverage. Later uncertainty grows to allow persistent departures from the recent reporting level.

## Joint predictive distribution and quantile convention

Choose integer **k uniformly from −9, −8, …, 10**, giving twenty scenarios of **1/20 = 5%** each. Set **e = +1 for odd k and −1 for even k**. Use the same k and e for both metrics and all four intervals. The new-count formulas are:

| Metric | N1 | N2 | N3 | N4 |
|---|---|---|---|---|
| Cases | 565 + 25k + 50e | 505 + 30k − 50e | 495 + 40k + 80e | 495 + 40k − 80e |
| Deaths | 290 + 12k + 24e | 259 + 12k − 20e | 255 + 20k + 40e | 255 + 20k − 40e |

These coefficients are modeling judgments, not estimated biological parameters. Shared k gives strong positive dependence: persistent differences in reported activity affect successive weeks together. Alternating e terms represent some movement of reports between adjacent intervals and make marginal scenario ranks differ. Cases and deaths can move together without one being computed from the other. Exact alternation and common ranks across metrics are tractable approximations, not an identified reporting process.

The uncertainty coefficients retain the prior's scale. With the same eight-day bridge, neither duration nor the incomplete validation supports reducing its uncertainty. The bridge's case coefficients **25 and 50** correspond to conservatively rounding seven-day scales **20 × 8/7 = 160/7 = 22 6/7** and **40 × 8/7 = 320/7 = 45 5/7** upward. Death coefficients **12 and 24** similarly round **10 × 8/7 = 80/7 = 11 3/7** and **20 × 8/7 = 160/7 = 22 6/7** upward. The later case k coefficients **30,40,40**, death k coefficients **12,20,20**, and timing amplitudes **50,80,80** and **20,40,40** retain broad longer-horizon uncertainty. They allow sustained changes and reporting shifts not measurable from three smooth weekly totals. This continuation of the prior scale is explicit judgment, not newly fitted calibration.

N2's constants compensate for its marginal rank rearrangement. Its tenth sorted value occurs at **k = −2, e = −1**: **505 − 60 + 50 = 495 cases**, and **259 − 24 + 20 = 255 deaths**. Thus its constants do not increase its median above the selected weekly level. For N1, the tenth sorted k + 2e is zero, giving medians **565 / 290**; N3 and N4 have medians **495 / 255**.

For every path define **S_h = N1 + … + N_h**, and **C_h = anchor + S_h**. Sum within a path before sorting. The quantile convention is **Q(p) = the smallest value whose CDF is at least p**. Percentiles **5,10,…,95** select sorted ranks **1,2,…,19** of the twenty equal-weight scenarios. Rank 10 is the median; rank 20 is included in the model but not exported. Discrete atoms can make inclusive interval coverage exceed its nominal central percentage.

The CSV order **lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90** is exactly that ascending percentile sequence. Thus lo10/hi10 are 45th/55th percentiles, lo50/hi50 are 25th/75th, and lo90/hi90 are 5th/95th.

## Hand-calculated ledgers for every exported quantile

Each line below has all twenty sorted scenario values. For a new-count row, take the first nineteen entries of its N ledger. For a cumulative row, take the first nineteen entries of its S ledger and add the metric's anchor. This rule supplies the arithmetic for every CSV value, including the intermediate interval levels.

Cases, new:

- N1: `315,365,390,415,440,465,490,515,540,565,590,615,640,665,690,715,740,765,790,840`
- N2: `185,245,305,315,365,375,425,435,485,495,545,555,605,615,665,675,725,735,795,855`
- N3: `95,175,215,255,295,335,375,415,455,495,535,575,615,655,695,735,775,815,855,935`
- N4: `55,135,215,255,295,335,375,415,455,495,535,575,615,655,695,735,775,815,895,975`

Deaths, new:

- N1: `170,194,206,218,230,242,254,266,278,290,302,314,326,338,350,362,374,386,398,422`
- N2: `131,155,179,183,203,207,227,231,251,255,275,279,299,303,323,327,347,351,375,399`
- N3: `55,95,115,135,155,175,195,215,235,255,275,295,315,335,355,375,395,415,435,475`
- N4: `35,75,115,135,155,175,195,215,235,255,275,295,315,335,355,375,395,415,455,495`

Hand sorting details: for N1 and N3, sorted **k + 2e** is `−10,−8,−7,−6,−5,−4,−3,−2,−1,0,1,2,3,4,5,6,7,8,9,11`. Multiply by the corresponding k coefficient and add the constant. For N4, sorted **k − 2e** is `−11,−9,−7,−6,−5,−4,−3,−2,−1,0,1,2,3,4,5,6,7,8,10,12`. N2 has sorted k order `−9,−7,−5,−8,−3,−6,−1,−4,1,−2,3,0,5,2,7,4,9,6,8,10` for both metrics. Substitution gives its listed values; for example its first four case values are **505 − 270 − 50 = 185**, **505 − 210 − 50 = 245**, **505 − 150 − 50 = 305**, and **505 − 240 + 50 = 315**.

Minimum checks: N1 at k = −8 gives **565 − 200 − 50 = 315 cases**, **290 − 96 − 24 = 170 deaths**. N2 at k = −9 gives **505 − 270 − 50 = 185**, **259 − 108 − 20 = 131**. N3 at k = −8 gives **495 − 320 − 80 = 95**, **255 − 160 − 40 = 55**. N4 at k = −9 gives **495 − 360 − 80 = 55**, **255 − 180 − 40 = 35**. No path requires clipping.

Adding formulas along each path gives:

| Metric | S1 | S2 | S3 | S4 |
|---|---|---|---|---|
| Cases | N1 | 1,070 + 55k | 1,565 + 95k + 80e | 2,060 + 135k |
| Deaths | N1 | 549 + 24k + 4e | 804 + 44k + 44e | 1,059 + 64k + 4e |

Case constants: **565 + 505 = 1,070**, **1,070 + 495 = 1,565**, **1,565 + 495 = 2,060**. Its k coefficients add as **25 + 30 = 55**, **55 + 40 = 95**, **95 + 40 = 135**; e coefficients as **50 − 50 = 0**, **0 + 80 = 80**, **80 − 80 = 0**. Death constants: **290 + 259 = 549**, **549 + 255 = 804**, **804 + 255 = 1,059**. Its k coefficients are **12 + 12 = 24**, **24 + 20 = 44**, **44 + 20 = 64**; e coefficients are **24 − 20 = 4**, **4 + 40 = 44**, **44 − 40 = 4**.

S2 and S4 increase in k for both metrics. S3 has sorted k order `−8,−9,−6,−7,−4,−5,−2,−3,0,−1,2,1,4,3,6,5,8,7,10,9`. For example the first two case S3 values are **1,565 − 760 − 80 = 725** and **1,565 − 855 + 80 = 790**; deaths are **804 − 352 − 44 = 408** and **804 − 396 + 44 = 452**. The complete sorted sums are:

Cases:

- S1: use case N1 above.
- S2: `575,630,685,740,795,850,905,960,1015,1070,1125,1180,1235,1290,1345,1400,1455,1510,1565,1620`
- S3: `725,790,915,980,1105,1170,1295,1360,1485,1550,1675,1740,1865,1930,2055,2120,2245,2310,2435,2500`
- S4: `845,980,1115,1250,1385,1520,1655,1790,1925,2060,2195,2330,2465,2600,2735,2870,3005,3140,3275,3410`

Deaths:

- S1: use death N1 above.
- S2: `337,353,385,401,433,449,481,497,529,545,577,593,625,641,673,689,721,737,769,785`
- S3: `408,452,496,540,584,628,672,716,760,804,848,892,936,980,1024,1068,1112,1156,1200,1244`
- S4: `487,543,615,671,743,799,871,927,999,1055,1127,1183,1255,1311,1383,1439,1511,1567,1639,1695`

**Every cumulative CSV entry is its S-ledger entry plus 10,467 for cases or 5,103 for deaths.** For +1, examples are cases **10,467 + 315 = 10,782**, **+565 = 11,032**, **+790 = 11,257**, and deaths **5,103 + 170 = 5,273**, **+290 = 5,393**, **+398 = 5,501**, for lo90, median, and hi90 respectively. The same addition applies to all nineteen quantiles, guaranteeing the required +1 identity.

Later case cumulative medians are **10,467 + 1,070 = 11,537**, **+1,550 = 12,017**, and **+2,060 = 12,527**. Death medians are **5,103 + 545 = 5,648**, **+804 = 5,907**, and **+1,055 = 6,158**. Final central 90% endpoints are cases **10,467 + 845 = 11,312** and **10,467 + 3,275 = 13,742**; deaths **5,103 + 487 = 5,590** and **5,103 + 1,639 = 6,742**.

For a full coherence example, k = 0, e = −1 produces case increments **(515,555,415,575)** with running sums **515**, **515 + 555 = 1,070**, **1,070 + 415 = 1,485**, **1,485 + 575 = 2,060**. Death increments are **(266,279,215,295)**, with sums **266**, **266 + 279 = 545**, **545 + 215 = 760**, **760 + 295 = 1,055**. Adding the anchors gives the cumulative path at every horizon.

Marginal quantiles do not generally add: case new medians **565 + 495 = 1,060**, whereas median S2 is **1,070**. Case 5th percentiles **315 + 185 = 500**, whereas S2's 5th percentile is **575**. Death 5th percentiles **170 + 131 = 301**, whereas S2's is **337**. These differences arise from sorting after pathwise summation.

## Uncertainty and manual checks

Central 90% new-count widths by horizon are cases **790 − 315 = 475**, **795 − 185 = 610**, **855 − 95 = 760**, **895 − 55 = 840**; deaths **398 − 170 = 228**, **375 − 131 = 244**, **435 − 55 = 380**, **455 − 35 = 420**. The first interval's spread incorporates an eight-day bridge and missing reports before issue. Later intervals last seven days but have increasing absolute uncertainty about sustained changes. Their bounds need not each move monotonically because the duration and timing effects differ.

Cumulative 90% widths are cases **475**, **1,565 − 575 = 990**, **2,435 − 725 = 1,710**, **3,275 − 845 = 2,430**; deaths **228**, **769 − 337 = 432**, **1,200 − 408 = 792**, **1,639 − 487 = 1,152**. Shared persistent scenario variation makes cumulative uncertainty accumulate, while timing effects partly cancel.

Finite support and 5% atoms are hand-calculation approximations. More extreme interruptions, dumps, or revisions can occur outside the modeled support. Nonnegative increments are imposed, so future downward revisions are not represented. The evidence is insufficient for validated tail probabilities, empirical calibration at all nine levels, intervention attribution, reporting-delay estimation, or a mechanistic death-lag model. The provided distributions remain judgmental reported-count forecasts.

Manual self-check of the formulas, ledgers, and written CSV:

- **16 rows**: four horizons for each of cases/new, cases/cumulative, deaths/new, and deaths/cumulative. The header matches the requested eight identifier fields and nineteen quantile fields.
- Every exported quantile is a nonnegative integer, ascending from lo90 through median to hi90. The smallest scenario increment is **35 deaths**.
- Every path adds its nonnegative increments to its anchor, so cumulative quantiles are at least the anchor and non-decreasing across horizons. The exported cumulative rows also satisfy this ordering at each percentile.
- All +1 cumulative entries equal their matching new entries plus the anchor; later cumulative entries use the S ledgers, not sums of marginal quantiles.
- Dates are November 8, 15, 22, and 29, with days_from_anchor **8,15,22,29**. New spans eight days at +1 and seven days thereafter.
- Every forecast number follows from the displayed formulas, sorting orders, ledgers, rank rule, and anchor addition. Observed outbreak figures trace to the read reference CSV, with metadata discrepancies and prior predictions clearly distinguished.
- The prior November 1 endpoint remains unobserved. Only a partial rate comparison is made; no endpoint score or coverage claim is fabricated.

Outputs: `forecasts/numbers/2026-11-03.csv` and `reasoning/2026-11-03_numbers-forecast.md`. Discovery found no same-date artifact, so no version suffix was required.
