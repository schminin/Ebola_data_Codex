# DRC reported confirmed counts — issued 2026-11-10

This forecast concerns population-level reported confirmed cases and reported confirmed deaths, separately. All forecast arithmetic, scenario construction, sums, quantiles and checks below were done by hand. Shell tools and JSON field queries were used only to discover, search, read and write files; no code, scripts or calculators computed forecast values or intermediate quantities. No internet or Git was used. Source use is restricted to surveillance and high-level population-health findings; no operational biological or clinical methods inform these artifacts.

## Frame and authoritative anchor

The pipeline runtime contract supplies forecast_date **2026-11-10**, with shared information cutoff **2026-11-10T06:09:12Z**. Publication dates govern eligibility, not access dates. Selected dated public-health evidence runs through November 9, before the cutoff. Undated material is not used to adjust the forecast.

The reference is `data/processed/DRC_numerical_data_daily.csv`, specifically `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. The latest eligible reporting date is **2026-11-07**, with **10,920 confirmed cases and 5,323 confirmed deaths**. Both metrics are present, so no carry-forward is needed. Suspected counts, recoveries, patient census figures, and deaths from violence are not added to these targets.

The `insp_fallback` fields of `data/processed/DRC_numerical_data_daily_metadata.json` identify the November 7 INSP report and these anchor values. Its publication on November 8 is recorded in the current context, NPI and pharmaceutical report histories. Upstream metadata ends November 6 at 10,878 cases and 5,302 deaths; the combined reference adds November 7. The metadata also records a November 6 parser discrepancy: 10,879 cases versus the retained upstream/reference value 10,878. The prescribed reference wins. Its October 30 death discrepancy likewise retains the reference's 5,058 rather than the parser's 5,372. These are extraction disagreements, not extra incidence.

November 10 is Tuesday. The first four Sundays strictly afterward are November 15, November 22, November 29 and December 6. November 7 to November 15 is eight days; adding seven successively gives **8, 15, 22, 29** days from anchor.

| Horizon | horizon_date | days_from_anchor | Dates covered by new | Length |
|---|---|---:|---|---:|
| +1 | 2026-11-15 | 8 | November 8–15 | 8 days |
| +2 | 2026-11-22 | 15 | November 16–22 | 7 days |
| +3 | 2026-11-29 | 22 | November 23–29 | 7 days |
| +4 | 2026-12-06 | 29 | November 30–December 6 | 7 days |

The bridge includes days before issue that have no observation in the supplied national series. They are forecast, not filled in as observed. Country is DRC throughout; no other-country totals enter these calculations.

## Evidence discovery, findings and limitations

Directory listing identified the current aggregate summaries in all four summary directories, updated November 9, as newer than the named September run outputs. The web-research summaries were updated November 10 before issue. Searches of publication fields found November 9 web evidence and no November 10–12 publications in those summaries; the four surveillance-summary files have November 8 report histories. Selected relevant fields and passages were read, rather than all technical content of every record. The only mounted prior for this task is November 3. No same-date output exists, so no version suffix is necessary.

1. **Counts and reporting:** `data/processed/DRC_numerical_data_daily.csv` was read through its final row, with the metadata fields described above. All observed national counts and differences below derive from this series. Missing rows/cells are not zero. The metadata's old top-level check timestamp is not used as the issue date; the runtime contract and dated report histories define this run.
2. **Context:** `data/context-summaries/context_summary.json`, late entries concerning the November 5–6 North Kivu security disruption, Tshopo vaccination-data completeness and November 7 Musienene service-capacity assessments, published November 7–8. These describe access disruption and service gaps, and declining completeness in vaccination reporting. The latter is not assumed to measure completeness of case or death reporting. These findings support uncertainty rather than a measured national transmission coefficient.
3. **Domestic spread:** `data/spread-summaries/spread_summary.json`, updated Mahagi and Yakoma entries and recent publication-history fields. Mahagi has a November 4 notification reported November 5; the description explicitly preserves a disagreement between a claimed long silent period and its earlier October record. Yakoma has a November 6 notification reported November 7. These establish continued domestic activity, not a new national turning point. Local totals are not added to national counts. Other-country entries are excluded from the forecast calculation.
4. **NPI activity:** `data/npi-summaries/npi_summary.json`, late entries for Bas-Uele follow-up, Mangobo community engagement and North Kivu disruption, published November 7–8, plus November 5 outreach reported November 6. Evidence of ongoing activity makes near-term benefit plausible, while disrupted access makes effectiveness uneven. Activity and local coverage do not identify a national effect size or its timing. Lower scenarios allow benefit within the window; the median has no unsupported intervention multiplier.
5. **Pharmaceutical status:** `data/pharma-summaries/pharma_summary.json`, latest Tshopo entry for November 7, published November 8, describes a second vaccination wave, generally higher daily coverage than the first, incomplete reporting, and unspecified product and wave timing/totals. The selected pharmaceutical topic/direction fields in `data/web_research/effectiveness_summary.json` label the evidence `too_early`. Only these high-level status findings were used. The inspected evidence does not support a defensible national effectiveness, coverage, or lag coefficient. Possible benefit over four weeks is allowed; neither guaranteed benefit nor zero possible benefit is imposed.
6. **Acceptance:** `data/web_research/acceptance_summary.json`, recent topic/direction and provenance fields, and the Mbiyo volunteer-intimidation description published November 7. Opposition is locally documented, but its national prevalence and the effect of protection assurances are unknown. Undated social claims are not numerical evidence. Multiple retellings are not independent observations.
7. **Effectiveness:** `data/web_research/effectiveness_summary.json`, November violence and Beni capacity descriptions. Publications on November 8–9 relay one underlying account of suspended response work, with no established restart date. November 3–5 publications describe overcrowding and planned expansion, without establishing that new capacity was already available. Disruption can depress current notifications and lead to later catch-up; it does not mechanically raise reported counts immediately. These findings retain broad, asymmetric tails, especially for deaths, without prescribing clinical actions.
8. **Other findings:** `data/web_research/other_findings_summary.json`, newest November 7–9 security findings, prospective financing, and unreconciled tally-scope descriptions. Accounts differ slightly on the timing of an attempted attack; no precise national shock date is inferred. Reported violence-related deaths are not established Ebola deaths. Financing is prospective, subject to approval expected in December, and is not treated as an implemented response effect. Some published tallies mix countries and cutoff dates; this does not establish same-date disagreement with the DRC reference series. Such tallies are not pooled.
9. **Other forecasts and context:** `data/web_research/flexible_summary.json`, the October 31 Epistorm forecast description and October 26 FEWS NET rainfall description. The former targets eventual confirmed cases by symptom-onset week, rather than notification-week additions, and assumes unchanged reporting practice. Its approximately level central trajectory is contextual support only; its numbers and intervals are not observations or inputs to this forecast. The rainfall summary supplies no measured Ebola effect and causes no numerical adjustment. Undated dashboards and financing portals are not numerical inputs.
10. **Mobility:** `data/processed/README_bdbv2026_mobility_data.md`, opening provenance fields of `data/raw/bdbv2026_mobility_data/manifest.json`, and header/first rows of `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/raw/drc-bvd_ituri-cohort_subscriber-days-2026_06_08-v1.0-external.csv` were read. Directory discovery covered the available raw and processed mobility files. The latest short-trip window ends June 8; relocation estimates end April; displacement data end in 2025. Road routing is static and border means have an unspecified window. Subscriber presence days are not population flows. Missingness, repeated origin profiles and older direction-label ambiguity further limit use. There is no defensible November national-rate adjustment from these historical data.
11. **Prior:** `reasoning/2026-11-03_numbers-forecast.md` and `prior_forecasts/numbers/2026-11-03.csv` were read as prior predictions, not current evidence. Their comparison with the current series is below. Source claims inside the prior are not inherited without current-file support.

## Recent dynamics: hand calculations

Complete Saturday endpoints avoid assigning multi-day reports to a single day:

| Date | Confirmed cases | Confirmed deaths |
|---|---:|---:|
| 2026-10-10 | 8978 | 4336 |
| 2026-10-17 | 9455 | 4561 |
| 2026-10-24 | 9964 | 4841 |
| 2026-10-31 | 10467 | 5103 |
| 2026-11-07 | 10920 | 5323 |

Case weekly additions are **9455 − 8978 = 477**, **9964 − 9455 = 509**, **10467 − 9964 = 503**, and **10920 − 10467 = 453**. The latest relative change is (453 − 503)/503 = −50/503, approximately **−9.9%**. Two-week average = (503 + 453)/2 = 956/2 = **478/week**. Four-week average = (477 + 509 + 503 + 453)/4 = (986 + 956)/4 = 1942/4 = **485.5/week**.

Death weekly additions are **4561 − 4336 = 225**, **4841 − 4561 = 280**, **5103 − 4841 = 262**, and **5323 − 5103 = 220**. Latest relative change = (220 − 262)/262 = −42/262, approximately **−16.0%**. Two-week average = (262 + 220)/2 = 482/2 = **241/week**. Four-week average = (225 + 280 + 262 + 220)/4 = (505 + 482)/4 = 987/4 = **246.75/week**.

For November 1–7, the reported case differences are 10532 − 10467 = **65**, 10668 − 10532 = **136 over November 2–3**, then **73, 62, 75, 42**. Sum: 65 + 136 = 201; +73 = 274; +62 = 336; +75 = 411; +42 = **453**. Death differences are 5126 − 5103 = **23**, 5198 − 5126 = **72 over November 2–3**, then **32, 37, 35, 21**. Sum: 23 + 72 = 95; +32 = 127; +37 = 164; +35 = 199; +21 = **220**. November 2 is missing, so its two-day contribution is not a one-day spike. The final daily additions are relatively low; this could reflect ordinary variation, timing or incompleteness and is not sufficient to establish a continuing decline.

There are also missing case/death cells on October 7–8. The supplied series does not identify how much of each reported increase is new incidence, delayed confirmation, catch-up or revision. No quantitative testing-scale or delay adjustment is defensible from the inspected public-health evidence. Endpoint differences and broad reporting uncertainty are used instead. This is a forecast of the reported series, without an under-ascertainment correction.

**J1 — central case level.** Use the latest two-week mean to balance the recent decrease against daily variation: 478/7 = **68 2/7 per day**, rounded to **68/day**. The bridge median is 68 × 8 = **544**; each later weekly median is 68 × 7 = **476**.

**J2 — central death level.** Independently use 241/7 = **34 3/7 per day**, rounded to **34/day**. The bridge median is 34 × 8 = **272**; each later weekly median is 34 × 7 = **238**. Deaths are not computed from a contemporaneous case-fatality fraction. Outcome and reporting lags can differ from cases, and there is too little information to estimate a reliable lag model here.

**J3 — persistence.** Keep these marginal median rates level through the window. The lower recent levels justify updating the baseline, but neither the notification series nor the intervention evidence warrants mechanically extending the last week's percentage decrease or imposing a turning date. Alternative paths permit decreasing, approximately stable and increasing reported additions.

## Mounted prior comparison and changes

The November 3 forecast anchored October 31 at **10,467 cases and 5,103 deaths**. Its November 8 horizon has passed, but there is no November 8 observation in the present national series. Thus no completed-horizon error or interval-coverage score can be calculated. The other prior horizons, November 15, 22 and 29, remain future at issue. A Saturday endpoint is not substituted for Sunday.

For the observed seven-day portion November 1–7, the prior's central daily rates imply 72 × 7 = **504 cases** and 39 × 7 = **273 deaths**. Observed additions were 453 and 220, so partial observed-minus-central discrepancies are **453 − 504 = −51 cases** and **220 − 273 = −53 deaths**. This is a partial central-rate diagnostic only: the prior specified eight-day aggregate paths, not a daily predictive distribution. Its first-horizon medians, 576 cases and 312 deaths, and 90% intervals, 280–1360 and 120–920, cannot yet be scored against their actual Sunday target.

The central weekly forecast falls from 504 to **476 cases**, a decrease of 28/504 = 1/18, approximately **5.6%**, and from 273 to **238 deaths**, a decrease of 35/273, approximately **12.8%**. The first-interval medians fall by 576 − 544 = **32 cases** and 312 − 272 = **40 deaths**, with the same eight-day length. These changes follow the newly observed two-week levels and are consistent with the partial diagnostic; they are not a fitted bias correction. Fresh disruption evidence and lack of completed-horizon validation argue against tightening the distribution simply because the final Saturday is lower. Earlier comparisons recounted inside the prior are not counted as new validation.

## Joint distribution and elicitation judgments

**J4 — complete scenarios.** Select one of the **20 paths below with probability 5% each**, once for all four intervals and both metrics. N1 is the eight-day bridge; N2–N4 are seven-day increments. The same path number pairs cases and deaths. All N values are explicit forecast judgments, not observed outbreak figures. The ledger is the complete specification; no hidden simulation, formula fitting or interpolation is needed.

**J5 — uncertainty.** Probabilities and spacing are judgmentally calibrated to the recent reported level, partial prior comparison, reporting gaps, continued response activity and new disruption evidence. There are too few completed forecast outcomes to demonstrate empirical coverage at the nominal levels. These are exact quantiles of a subjective predictive distribution, not a claim of validated frequentist calibration.

For cases the first 5th/95th percentiles are **240/1320**, corresponding to 240/8 = **30/day** and 1320/8 = **165/day**, around the 68/day median. For deaths they are **96/880**, or **12/110 per day**, around 34/day. This deliberately allows much more uncertainty than recent weekly variation alone: some of the bridge is already elapsed but unreported, reports may be interrupted or released late, and local conditions are heterogeneous. The first case 90% width is unchanged from the prior, although its location is lower; the death width is only slightly smaller while uncertainty relative to its lower median remains large.

Later case 5th/95th endpoints are **180/1720, 100/2240, 50/2960**; death endpoints are **60/1240, 30/1740, 10/2400**. Lower paths permit response benefit, falling notifications or reporting interruption. Upper paths permit persistent adverse conditions and catch-up. They are stress possibilities, not measured intervention effects. The furthest upper path carries the final 5% mass beyond the reported 95th percentile. Interior spacing is denser near the central levels and progressively wider in the upper tail. Every individual noncentral N entry is an elicited integer in the ledger: no source supplies those exact probabilities or counts. The asymmetry and expanding spread are substantive judgments; their precision should not be mistaken for data precision.

**J6 — dependence.** Persistent national conditions imply strong positive dependence across intervals and between the two metrics. To allow some interval-specific reporting timing, N2 reverses ranks within pairs **5/6, 9/10 and 13/14**. For cases those reversals span **20, 16 and 50** reports; for deaths **10, 8 and 30**. N1 offsets are large enough to keep accumulated paths ordered. These perturbations are judgment calls, not covariance estimates. This remains close to perfect positive rank dependence, so cumulative uncertainty is large; weaker dependence would generally narrow accumulated uncertainty. The construction does not estimate an individual case-to-death relationship.

For each path, **S1 = N1; S2 = N1 + N2; S3 = S2 + N3; S4 = S3 + N4**. At every horizon, cumulative = its metric's anchor + Sh. The S columns are hand sums, not sums of marginal quantiles.

| Case path | N1 | N2 | N3 | N4 | S2 | S3 | S4 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 240 | 180 | 100 | 50 | 420 | 520 | 570 |
| 2 | 300 | 230 | 150 | 90 | 530 | 680 | 770 |
| 3 | 344 | 270 | 200 | 140 | 614 | 814 | 954 |
| 4 | 384 | 310 | 250 | 200 | 694 | 944 | 1144 |
| 5 | 424 | 360 | 290 | 240 | 784 | 1074 | 1314 |
| 6 | 456 | 340 | 330 | 290 | 796 | 1126 | 1416 |
| 7 | 480 | 400 | 370 | 340 | 880 | 1250 | 1590 |
| 8 | 504 | 430 | 410 | 390 | 934 | 1344 | 1734 |
| 9 | 520 | 476 | 450 | 440 | 996 | 1446 | 1886 |
| 10 | 544 | 460 | 476 | 476 | 1004 | 1480 | 1956 |
| 11 | 576 | 520 | 530 | 540 | 1096 | 1626 | 2166 |
| 12 | 608 | 570 | 600 | 630 | 1178 | 1778 | 2408 |
| 13 | 656 | 680 | 680 | 760 | 1336 | 2016 | 2776 |
| 14 | 720 | 630 | 790 | 910 | 1350 | 2140 | 3050 |
| 15 | 800 | 800 | 930 | 1110 | 1600 | 2530 | 3640 |
| 16 | 896 | 940 | 1110 | 1370 | 1836 | 2946 | 4316 |
| 17 | 1008 | 1120 | 1350 | 1720 | 2128 | 3478 | 5198 |
| 18 | 1152 | 1380 | 1710 | 2220 | 2532 | 4242 | 6462 |
| 19 | 1320 | 1720 | 2240 | 2960 | 3040 | 5280 | 8240 |
| 20 | 1680 | 2240 | 3000 | 4000 | 3920 | 6920 | 10920 |

| Death path | N1 | N2 | N3 | N4 | S2 | S3 | S4 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 96 | 60 | 30 | 10 | 156 | 186 | 196 |
| 2 | 128 | 80 | 50 | 25 | 208 | 258 | 283 |
| 3 | 152 | 105 | 75 | 40 | 257 | 332 | 372 |
| 4 | 176 | 130 | 100 | 65 | 306 | 406 | 471 |
| 5 | 200 | 165 | 130 | 95 | 365 | 495 | 590 |
| 6 | 216 | 155 | 160 | 130 | 371 | 531 | 661 |
| 7 | 232 | 190 | 185 | 165 | 422 | 607 | 772 |
| 8 | 248 | 210 | 210 | 195 | 458 | 668 | 863 |
| 9 | 256 | 238 | 230 | 220 | 494 | 724 | 944 |
| 10 | 272 | 230 | 238 | 238 | 502 | 740 | 978 |
| 11 | 288 | 260 | 270 | 280 | 548 | 818 | 1098 |
| 12 | 312 | 290 | 310 | 335 | 602 | 912 | 1247 |
| 13 | 344 | 360 | 370 | 420 | 704 | 1074 | 1494 |
| 14 | 384 | 330 | 450 | 540 | 714 | 1164 | 1704 |
| 15 | 440 | 440 | 570 | 710 | 880 | 1450 | 2160 |
| 16 | 512 | 550 | 730 | 930 | 1062 | 1792 | 2722 |
| 17 | 608 | 700 | 950 | 1250 | 1308 | 2258 | 3508 |
| 18 | 736 | 920 | 1270 | 1710 | 1656 | 2926 | 4636 |
| 19 | 880 | 1240 | 1740 | 2400 | 2120 | 3860 | 6260 |
| 20 | 1160 | 1680 | 2460 | 3400 | 2840 | 5300 | 8700 |

Example additions: case path 10 has 544 + 460 = **1004**, +476 = **1480**, +476 = **1956**; case path 19 has 1320 + 1720 = **3040**, +2240 = **5280**, +2960 = **8240**. Death path 10 has 272 + 230 = **502**, +238 = **740**, +238 = **978**; death path 19 has 880 + 1240 = **2120**, +1740 = **3860**, +2400 = **6260**. Every other row uses the same displayed successive additions.

## Exact ledger-to-CSV mapping

Use the generalized inverse quantile: Q(p) is the smallest value with cumulative probability at least p. With twenty equal 5% masses, percentiles 5, 10, ..., 95 select sorted ranks 1, 2, ..., 19. The median is rank 10, not an average of ranks 10 and 11. Discrete endpoints can make inclusive interval coverage exceed its nominal percentage; the required labels refer to quantile levels.

| CSV field | lo90 | lo80 | lo70 | lo60 | lo50 | lo40 | lo30 | lo20 | lo10 | median | hi10 | hi20 | hi30 | hi40 | hi50 | hi60 | hi70 | hi80 | hi90 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Percentile | 5 | 10 | 15 | 20 | 25 | 30 | 35 | 40 | 45 | 50 | 55 | 60 | 65 | 70 | 75 | 80 | 85 | 90 | 95 |
| Sorted rank | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |

For **new +1, +3 and +4**, the N1, N3 and N4 columns are already ordered: copy paths 1–19. For **new +2**, sort N2 in path order **1, 2, 3, 4, 6, 5, 7, 8, 10, 9, 11, 12, 14, 13, 15, 16, 17, 18, 19, 20**, then take ranks 1–19. This rule applies to both metrics.

For **cumulative**, all S columns, including S1=N1, are already ordered by path. At rank r and horizon h, add **10920** to the case Sh from path r, or **5323** to the death Sh. Take paths 1–19. The frame table provides every date, horizon and days_from_anchor; country and metric/type labels are fixed as specified. These rules and the two complete ledgers determine every CSV field without any further estimation or rounding.

Median anchor additions are:

- Cases: 10920 + 544 = **11464**; 10920 + 1004 = **11924**; 10920 + 1480 = **12400**; 10920 + 1956 = **12876**.
- Deaths: 5323 + 272 = **5595**; 5323 + 502 = **5825**; 5323 + 740 = **6063**; 5323 + 978 = **6301**.
- Summing marginal medians at +2 would give 10920 + 544 + 476 = **11940**, rather than 11924, and 5323 + 272 + 238 = **5833**, rather than 5825. The differences are **16 cases and 8 deaths**, reflecting the paired reporting-timing paths. Cumulative quantiles were not obtained by adding marginal quantiles.
- Interior checks: case +2 lo50 = 10920 + 784 = **11704**; case +3 hi30 = 10920 + 2016 = **12936**; death +2 hi40 = 5323 + 714 = **6037**; death +4 hi20 = 5323 + 1247 = **6570**.

Central 90% intervals provide further endpoint checks:

| Metric/type | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| Cases new | 240–1320 | 180–1720 | 100–2240 | 50–2960 |
| Cases cumulative | 11160–12240 | 11340–13960 | 11440–16200 | 11490–19160 |
| Deaths new | 96–880 | 60–1240 | 30–1740 | 10–2400 |
| Deaths cumulative | 5419–6203 | 5479–7443 | 5509–9183 | 5519–11583 |

Hand widths for new cases: 1320 − 240 = **1080**; 1720 − 180 = **1540**; 2240 − 100 = **2140**; 2960 − 50 = **2910**. New deaths: 880 − 96 = **784**; 1240 − 60 = **1180**; 1740 − 30 = **1710**; 2400 − 10 = **2390**.

Cumulative case widths: 12240 − 11160 = **1080**; 13960 − 11340 = **2620**; 16200 − 11440 = **4760**; 19160 − 11490 = **7670**. Cumulative death widths: 6203 − 5419 = **784**; 7443 − 5479 = **1964**; 9183 − 5509 = **3674**; 11583 − 5519 = **6064**. Increasing lead-time uncertainty outweighs the first interval's extra day. Strong positive dependence makes cumulative uncertainty accumulate instead of average away.

## Manual self-check and limits

The CSV contains **2 metrics × 2 types × 4 horizons = 16 rows**, with the exact requested header and 19 ordered quantile values per row. I checked the written rows against the ledgers by hand. All values are non-negative integers. N1, N3, N4 and every S column are ordered; N2 is ordered after the explicitly listed permutation. Thus lo90 ≤ lo80 ≤ ... ≤ lo10 ≤ median ≤ hi10 ≤ ... ≤ hi90.

Every path has non-negative increments, so cumulative counts are at least the anchor and non-decreasing across horizons; their marginal quantiles inherit these properties. At +1, every cumulative quantile is the matching new quantile plus its anchor. Dates and interval lengths match the frame table. Paired cumulative deaths remain below cumulative cases on all twenty paths. Downward retrospective revisions are excluded by the required non-negative increment construction.

Data are too thin to estimate empirical tail coverage, cross-horizon covariance, a modern mobility effect, national intervention coefficients, a reliable reporting-delay distribution or an ascertainment correction. The scenarios make those uncertainties explicit without pretending their exact probabilities are measured. The missing November 8 report prevents a completed-horizon prior score. Forecast targets are reported confirmed counts only, not curve-shape change, spillover or under-ascertainment.

Outputs: `forecasts/numbers/2026-11-10.csv` and `reasoning/2026-11-10_numbers-forecast.md`.
