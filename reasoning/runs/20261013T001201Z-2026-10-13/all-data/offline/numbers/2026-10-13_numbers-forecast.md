# DRC reported confirmed counts — 2026-10-13

This artifact forecasts population-level reported confirmed cases and reported confirmed deaths separately. All arithmetic, scenario construction, ordering and checks were performed by hand. Tools were used only to discover, search, read and write repository files; no calculation code, simulations, calculators, internet retrieval or Git commands were used. Source use is limited to surveillance, population-level epidemiology and high-level response status. No operational biological or clinical details are included or used.

## Frame and information cutoff

The pipeline runtime contract fixes forecast_date at **2026-10-13**, with shared issue time **2026-10-13T00:38:29Z**. The latest eligible date in `data/processed/DRC_numerical_data_daily.csv` reporting either target is **2026-10-10**. Both target values are present: **8,978 confirmed cases** and **4,336 confirmed deaths**. These are the anchors for `national_cumulative_confirmed_cases` and `national_cumulative_confirmed_deaths`. No suspected or recovered counts enter either target.

The metadata identifies the October 10 observation as an INSP fallback; the summaries identify the October 10 report as published October 11, before issue. The metadata's stale top-level July check timestamp is not used as the information cutoff. October 7 and 8 target cells are blank; October 11 onward has no target observation. None is interpreted as zero new reports or carried forward as an observed cumulative value.

October 13 is Tuesday. The first four Sundays strictly after it are October 18, October 25, November 1 and November 8. Hand date differences: 18 − 10 = 8; 25 − 10 = 15; 31 − 10 + 1 = 22; 31 − 10 + 8 = 29.

| Horizon | Horizon date | Days from anchor | New interval, inclusive | Interval length |
|---|---|---:|---|---:|
| +1 | 2026-10-18 | 8 | October 11–18 | 8 days |
| +2 | 2026-10-25 | 15 | October 19–25 | 7 days |
| +3 | 2026-11-01 | 22 | October 26–November 1 | 7 days |
| +4 | 2026-11-08 | 29 | November 2–8 | 7 days |

The bridge includes all dates after the anchor through the first Sunday, including the unobserved dates before issue; it is not a five-day forecast or a standard seven-day interval.

## Evidence actually read

Directory listing found the aggregate context, spread, NPI and pharma summaries, older named September 26/28 run outputs, four web-research summaries, the mobility mirror and its review, and the October 6 prior artifacts. The aggregates contain later entries and were selected over the older run outputs. Relevant report entries extend through October 10 observations published October 11; relevant web accounts extend through October 12. Access dates of October 13 are not treated as publication dates. No item known to be published after the shared cutoff is used. Undated allegations receive no weight. These are frozen repository sources, not independently verified live reports.

1. **Reference counts:** `data/processed/DRC_numerical_data_daily.csv`, read through its final October 10 row. Every observed national case and death value in the dynamics and prior comparison below comes from this file. The latest complete weekly comparisons avoid dependence on missing daily cells.
2. **Provenance and disagreements:** `data/processed/DRC_numerical_data_daily_metadata.json`, especially its latest-value/fallback fields and October parser conflicts. The upstream cache ends October 9 at 8,914 cases and 4,315 deaths; the October 10 fallback supplies 8,978 and 4,336. This is a difference in coverage date, not competing same-date totals. For October 1, 4, 5 and 6 the parser supplies 4 cases and 2 deaths, while the retained national pairs are respectively 8,376/4,042; 8,603/4,148; 8,665/4,178; and 8,728/4,205. These parser values are not substituted for national cumulative counts. The processed series is authoritative throughout.
3. **Context:** selected recent entries in `data/context-summaries/context_summary.json`. October 8–10 findings, published October 9–11, describe resource and geographic-access constraints, continued health-worker infections, and missing service-continuity reporting in Bas-Uele. A North Kivu section has a different daily denominator from its main epidemiological table; it informs uncertainty only. These findings do not supply a national numerical adjustment. Some facility assessments also indicate functioning response capacity, so uniformly worsening access is not assumed.
4. **Spread within DRC:** selected current entries in `data/spread-summaries/spread_summary.json`. The October 8 Dakwa entry, published October 9, identifies a newly affected health zone. Other October 10 entries show continued activity in existing DRC zones. These support heterogeneous persistence even where some zones improve. No source's local counts are added to the national series, and no introduction mechanism is inferred. Other countries' counts and spillover are outside this artifact.
5. **Non-pharmaceutical response:** selected recent, high-level activity/status entries in `data/npi-summaries/npi_summary.json`, including October 9 outreach in Bunia and October 10 community dialogue in Katwa, published by October 11. Continuing engagement and response capacity can contribute to lower future reported counts, but activity totals are not evidence of an identified national effect size. No implementation instructions were retained.
6. **Pharmaceutical response:** selected late entries in `data/pharma-summaries/pharma_summary.json`, published October 9–11. These document a newly launched frontline-personnel vaccination campaign in Haut-Uele and continuing but uneven staff vaccination elsewhere. Unspecified vaccination is not automatically treated as Ebola-specific protection. Only high-level status findings are used. In `data/web_research/effectiveness_summary.json`, the pharmaceutical topic/direction fields remain `too_early`; mixed technical descriptions are not used. Rollout could contribute to lower counts within the four-week window, but these sources do not establish a national coverage-to-effect relationship or measured effectiveness sufficient for a numerical vaccine or therapeutic discount. Benefits are allowed in lower scenarios, not assigned a fixed percentage or ruled out.
7. **Acceptance:** recent selected entries in `data/web_research/acceptance_summary.json`. October 8 reporting describes the Beni coordinator denying closure rumours, without measuring attendance changes. October 9 reporting on Watalinga describes leaders encouraging cooperation, without measured adherence changes. October 7–8 accounts describe fear affecting families, without establishing a national acceptance trend. These are mixed qualitative signals, not a usable uptake proportion. Later regional-only material was inspected by topic and is not used for DRC numbers.
8. **Effectiveness:** selected population-level entries in `data/web_research/effectiveness_summary.json`. The national-downtrend topic, updated with October 9 reports, juxtaposes official improvement claims with insecurity, resistance and surveillance gaps; it explicitly does not establish causal intervention effects. The October 8 Beni service-continuity claim has no independent utilisation or transmission-effect estimate. Thus qualitative improvement claims do not override the reference series' near-steady recent additions.
9. **Other findings:** selected dated entries in `data/web_research/other_findings_summary.json`. October 9 coverage describes alleged attacks on responders in Biakato; allegations are not treated as confirmed national disruption. October 8 reporting describes additional French support announced but not established as disbursed. The October 12 humanitarian-funding appeal is an appeal, not evidence of funds already diverted. These support uncertainty about continuity without incident-specific multipliers. An undated older Toutou repost is explicitly not treated as a new October incident.
10. **Other context:** selected recent entries in `data/web_research/flexible_summary.json`. The financing entry updated October 8 distinguishes commitments, disbursements and differing accounting scopes. Its government-disbursement claim provides some evidence of available resources, but not a measured change in outcomes. The CDC deployment-footprint entry identifies an October 9 page update despite an older initial publication field; it reports coordination capacity without a national effect estimate. No pledge is mechanically converted into prevented cases or deaths.
11. **Mobility:** `data/processed/README_bdbv2026_mobility_data.md`, provenance in `data/raw/bdbv2026_mobility_data/manifest.json`, and the header/initial records of `data/raw/bdbv2026_mobility_data/data/flowminder_short_trips/raw/drc-bvd_ituri-cohort_subscriber-days-2026_06_08-v1.0-external.csv` were read. The inventory shows that the latest cohort windows end June 8, relocation estimates end April, displacement observations end in 2025, road routing is static, and border means have no specified averaging window. Subscriber presence days are not person flows; repeated cohort-origin profiles, missingness and a March direction ambiguity further limit interpretation. These data give no defensible October national-count multiplier. They support structural uncertainty only, not a spillover forecast.
12. **Prior:** `reasoning/2026-10-06_numbers-forecast.md` and `prior_forecasts/numbers/2026-10-06.csv`, both read. Their assumptions are reassessed below, not accepted as current evidence. The historical counts used to evaluate them are reread from the current national series.

All outbreak figures outside explicitly labelled metadata conflicts use the reference series. No claims about under-ascertainment are converted into additional reported cases or deaths.

## Recent dynamics and central values: hand calculations

Comparable Saturday endpoints give four complete seven-day intervals:

| Date | Confirmed cases | Confirmed deaths |
|---|---:|---:|
| 2026-09-12 | 7200 | 3475 |
| 2026-09-19 | 7672 | 3699 |
| 2026-09-26 | 8067 | 3901 |
| 2026-10-03 | 8544 | 4114 |
| 2026-10-10 | 8978 | 4336 |

Case additions are 7672 − 7200 = **472**; 8067 − 7672 = **395**; 8544 − 8067 = **477**; 8978 − 8544 = **434**. Latest relative change: (434 − 477)/477 = −43/477, approximately **−9.0%**. The preceding change was (477 − 395)/395 = 82/395, approximately **+20.8%**. The alternating changes do not justify extrapolating a new sustained decline.

Two-week average: (477 + 434)/2 = 911/2 = **455.5 cases/week**. Four-week average: (472 + 395 + 477 + 434)/4 = 1778/4 = **444.5 cases/week**. The latest week gives 434/7 = **62 cases/day**; the two-week average gives 455.5/7 = **65 1/14 cases/day**.

Death additions are 3699 − 3475 = **224**; 3901 − 3699 = **202**; 4114 − 3901 = **213**; 4336 − 4114 = **222**. Latest change: (222 − 213)/213 = 9/213, approximately **+4.2%**. Two-week average: (213 + 222)/2 = 435/2 = **217.5 deaths/week**. Four-week average: (224 + 202 + 213 + 222)/4 = 861/4 = **215.25 deaths/week**. Latest daily rate: 222/7 = **31 5/7**.

Reporting check: October 3 adds 8544 − 8442 = **102 cases**, followed by **59, 62 and 63** on October 4–6. October 9's increase over the last nonmissing October 6 count is 8914 − 8728 = **186 cases over three days**, or 186/3 = **62/day**. It is not a one-day incidence jump. October 10 adds 8978 − 8914 = **64**. The latest full week sums as 59 + 62 + 63 + 186 + 64 = 121 + 63 + 186 + 64 = 184 + 186 + 64 = **434**.

For deaths, October 4–6 add **34, 30 and 27**. October 9 minus October 6 is 4315 − 4205 = **110 over three days**, or **36 2/3/day**; October 10 adds 4336 − 4315 = **21**. Weekly sum: 34 + 30 + 27 + 110 + 21 = 64 + 27 + 110 + 21 = 91 + 110 + 21 = **222**. There is no need to impute individual missing daily values to obtain either weekly total.

The larger October 3 case report may include reporting variation, but there is no evidence sufficient to label a particular backlog or subtract it. No current report-delay distribution or comparable surveillance-volume denominator is available in the evidence used. Right-truncation, changing reporting completeness and catch-up reports widen predictive uncertainty; they are not corrected with an invented delay or ascertainment model.

**Judgment J1 — central case level:** take the midpoint of the latest daily rate and the recent two-week daily average, then round to a whole daily count. (62 + 65 1/14)/2 = **63 15/28**, approximately **63.54**, rounded to **64/day**. This shrinks the latest modest dip toward recent persistence. The implied weekly median is 64 × 7 = **448**. It also lies close to the four-week average of 444.5. No turning date or intervention coefficient is imposed.

**Judgment J2 — central death level:** use the latest complete week, rounded to a daily count: 31 5/7 rounds to **32/day**, so 32 × 7 = **224/week**. Deaths have not followed the latest case dip and are estimated from their own series. A contemporaneous case-fatality multiplier is not used. Outcome and reporting lags allow the two metrics to move differently. The equality 224/448 = one half is incidental to these separate rate choices, not the model.

**Judgment J3 — bridge and persistence:** first-interval medians are 64 × 8 = **512 cases** and 32 × 8 = **256 deaths**. Later marginal medians stay at **448 cases** and **224 deaths** per seven-day interval. The weekly series and mixed qualitative evidence support this central level, while both sustained decreases and increases remain in the distribution.

## Prior forecast comparison

The mounted October 6 forecast anchored on October 2 at **8,442 cases and 4,080 deaths**. Its October 11 nine-day new medians were **585 cases and 288 deaths**, with cumulative medians **9,027 and 4,368**. October 11 has passed, but there is still no October 11 observation in the reference series. Therefore **no completed prior horizon can be scored**. The remaining prior Sundays are still future at issue. October 10 is not substituted for October 11, and no prior interval-coverage claim is made.

A partial-window diagnostic uses the eight observed days October 3–10. Actual additions: 8978 − 8442 = **536 cases** and 4336 − 4080 = **256 deaths**. Uniformly prorating the prior bridge medians gives 585 × 8/9 = 65 × 8 = **520 cases**, and 288 × 8/9 = 32 × 8 = **256 deaths**. Differences: 536 − 520 = **+16 cases**, or 16/520 = 2/65, approximately **+3.1%**; deaths **256 − 256 = 0**. This is only a rough accrual diagnostic, not a forecast score, because the prior did not supply daily paths.

The partial comparison supports a similar central level. Updated complete weeks motivate reducing the daily case base from 65 to 64, hence the weekly median from 455 to 448: 448 − 455 = **−7**, or −7/455, approximately **−1.5%**. The death base remains 32/day and 224/week. The first interval shortens from nine to eight days. No aggressive uncertainty reduction is inferred from one partial comparison; later-horizon trend uncertainty remains broad.

## Joint predictive distribution and dependence

**Judgment J4 — scenario probabilities and calibration:** use twenty complete, equally likely paths, each with **5% probability**. The tables below specify the entire discrete joint distribution over four case increments and four death increments. Pick a scenario once and use its whole path. These are elicited predictive scenarios constrained by the empirical rate calculations, not observations or fitted parameter estimates. Equal probabilities and the exact interior spacings are judgment calls. The intervals are nominal, judgmentally calibrated against recent variation, reporting gaps and the prior partial diagnostic; there is insufficient completed-horizon evidence to claim demonstrated empirical coverage.

**Judgment J5 — spread and asymmetry:** lower paths allow improved response and/or fewer reports arriving within the window. Upper paths allow continued activity, renewed growth, reporting catch-up and access disruption. New pharmaceutical rollout and continuing community work support possible improvement but not a fixed reduction. Geographic persistence and reporting/acceptance constraints keep the upper tails long. No scenario estimates unreported infections. The eight-day bridge receives broad uncertainty because the reporting anchor lags issue. Later seven-day intervals are wider as uncertainty about growth and reporting accumulates.

For cases, the elicited 5th/95th bridge endpoints are **240/1140**, or **30/142.5 per day** (240/8 and 1140/8), around the 64/day central estimate. Subsequent 5th/95th endpoints are **160/1300**, **90/1660**, **40/2120**. For deaths they are **100/665** in the bridge and **60/780**, **25/1090**, **10/1440** later. These tail levels are precautionary predictive judgments, not empirical percentiles of four weekly observations. Their long upper sides reflect the non-negative lower bound and the possibility of persistent growth or delayed reports. The remaining N values in each table are the explicit elicited interior probability nodes; no hidden interpolation or coefficient is used.

**Judgment J6 — dependence:** a persistent common scenario gives strong positive association across horizons and between metrics, reflecting shared response and reporting conditions. Small rank reversals in the second interval represent week-specific reporting variation. Dependence is not estimated from data and is not perfect rank preservation for increments. The central path's second increment is **438 cases and 219 deaths**, versus marginal medians of **448 and 224**; the differences, **10 and 5**, are deliberately modest reporting perturbations. They make cumulative marginal quantiles differ from sums of matching increment quantiles. The scenario distribution includes separate death spreads and trajectories, rather than a fixed fraction of cases. No numerical correlation coefficient is claimed.

Let N1 be the eight-day bridge and N2–N4 the following seven-day increments. Set S1 = N1; S2 = N1 + N2; S3 = S2 + N3; S4 = S3 + N4. For every path and horizon, cumulative = its metric's anchor + S. The following S values are hand additions.

| Case scenario | N1 | N2 | N3 | N4 | S2 | S3 | S4 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 240 | 160 | 90 | 40 | 400 | 490 | 530 |
| 2 | 290 | 190 | 120 | 70 | 480 | 600 | 670 |
| 3 | 330 | 230 | 150 | 100 | 560 | 710 | 810 |
| 4 | 370 | 220 | 180 | 140 | 590 | 770 | 910 |
| 5 | 400 | 290 | 220 | 180 | 690 | 910 | 1090 |
| 6 | 425 | 280 | 250 | 210 | 705 | 955 | 1165 |
| 7 | 450 | 350 | 300 | 260 | 800 | 1100 | 1360 |
| 8 | 475 | 340 | 330 | 300 | 815 | 1145 | 1445 |
| 9 | 495 | 448 | 400 | 390 | 943 | 1343 | 1733 |
| 10 | 512 | 438 | 448 | 448 | 950 | 1398 | 1846 |
| 11 | 535 | 490 | 448 | 448 | 1025 | 1473 | 1921 |
| 12 | 560 | 480 | 530 | 560 | 1040 | 1570 | 2130 |
| 13 | 600 | 580 | 600 | 650 | 1180 | 1780 | 2430 |
| 14 | 640 | 570 | 680 | 780 | 1210 | 1890 | 2670 |
| 15 | 690 | 680 | 790 | 920 | 1370 | 2160 | 3080 |
| 16 | 755 | 760 | 930 | 1100 | 1515 | 2445 | 3545 |
| 17 | 840 | 900 | 1100 | 1330 | 1740 | 2840 | 4170 |
| 18 | 960 | 1060 | 1330 | 1660 | 2020 | 3350 | 5010 |
| 19 | 1140 | 1300 | 1660 | 2120 | 2440 | 4100 | 6220 |
| 20 | 1380 | 1660 | 2140 | 2790 | 3040 | 5180 | 7970 |

| Death scenario | N1 | N2 | N3 | N4 | S2 | S3 | S4 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 100 | 60 | 25 | 10 | 160 | 185 | 195 |
| 2 | 130 | 80 | 40 | 20 | 210 | 250 | 270 |
| 3 | 155 | 110 | 60 | 35 | 265 | 325 | 360 |
| 4 | 180 | 100 | 80 | 55 | 280 | 360 | 415 |
| 5 | 200 | 140 | 100 | 75 | 340 | 440 | 515 |
| 6 | 215 | 135 | 120 | 95 | 350 | 470 | 565 |
| 7 | 228 | 175 | 145 | 125 | 403 | 548 | 673 |
| 8 | 240 | 165 | 170 | 155 | 405 | 575 | 730 |
| 9 | 250 | 224 | 205 | 195 | 474 | 679 | 874 |
| 10 | 256 | 219 | 224 | 224 | 475 | 699 | 923 |
| 11 | 270 | 250 | 224 | 224 | 520 | 744 | 968 |
| 12 | 285 | 245 | 275 | 290 | 530 | 805 | 1095 |
| 13 | 305 | 295 | 310 | 345 | 600 | 910 | 1255 |
| 14 | 330 | 290 | 365 | 420 | 620 | 985 | 1405 |
| 15 | 365 | 350 | 435 | 510 | 715 | 1150 | 1660 |
| 16 | 410 | 400 | 520 | 640 | 810 | 1330 | 1970 |
| 17 | 465 | 490 | 650 | 810 | 955 | 1605 | 2415 |
| 18 | 550 | 600 | 830 | 1070 | 1150 | 1980 | 3050 |
| 19 | 665 | 780 | 1090 | 1440 | 1445 | 2535 | 3975 |
| 20 | 850 | 1020 | 1480 | 2010 | 1870 | 3350 | 5360 |

Examples: case scenario 10 gives 512 + 438 = **950**; 950 + 448 = **1398**; 1398 + 448 = **1846**. Death scenario 19 gives 665 + 780 = **1445**; 1445 + 1090 = **2535**; 2535 + 1440 = **3975**. All other S cells use the same visible successive additions. Row 20 defines the uppermost 5% mass even though the requested output stops at the 95th percentile.

## Reproducing every CSV value

Use the generalized inverse: Q(p) is the smallest integer whose cumulative probability is at least p. With twenty equal-probability paths, the requested percentiles are ordered observations 1 through 19. The median is ordered observation 10, not the average of observations 10 and 11. Atoms and ties can give closed intervals coverage above their nominal central probability; this discrete approximation does not imply empirically measured precision.

| Field | lo90 | lo80 | lo70 | lo60 | lo50 | lo40 | lo30 | lo20 | lo10 | median | hi10 | hi20 | hi30 | hi40 | hi50 | hi60 | hi70 | hi80 | hi90 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Percentile | 5 | 10 | 15 | 20 | 25 | 30 | 35 | 40 | 45 | 50 | 55 | 60 | 65 | 70 | 75 | 80 | 85 | 90 | 95 |
| Sorted rank | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |

For either metric's **new** rows, N1, N3 and N4 are already sorted by scenario number. Their first nineteen entries are the corresponding CSV fields. For N2, sort using scenario order **1, 2, 4, 3, 6, 5, 8, 7, 10, 9, 12, 11, 14, 13, 15, 16, 17, 18, 19, 20**; retain the first nineteen. This explicitly maps every new-count CSV cell to one table cell.

For **cumulative** rows, S1=N1, S2, S3 and S4 are each already sorted by scenario number. For field rank r, take the relevant S in row r and add **8978 for cases** or **4336 for deaths**. This rule, the full hand-addition ledgers and the rank mapping specify every cumulative cell without adding marginal new quantiles. No interpolation, rounding or additional adjustment follows these additions.

Hand median additions:

- Cases: 8978 + 512 = **9490**; 8978 + 950 = **9928**; 8978 + 1398 = **10376**; 8978 + 1846 = **10824**.
- Deaths: 4336 + 256 = **4592**; 4336 + 475 = **4811**; 4336 + 699 = **5035**; 4336 + 923 = **5259**.
- Adding marginal medians at +2 would give 8978 + 512 + 448 = **9938**, which is 10 above the actual cumulative median; for deaths, 4336 + 256 + 224 = **4816**, which is 5 above. This difference follows from the joint distribution's rank crossings.
- Interior checks: case +2 lo10 = 8978 + 943 = **9921**; case +4 hi10 = 8978 + 1921 = **10899**; death +3 lo30 = 4336 + 548 = **4884**; death +4 hi20 = 4336 + 1095 = **5431**.

Central 90% endpoints and widths, all by hand:

| Metric/type | +1 endpoints | +2 endpoints | +3 endpoints | +4 endpoints |
|---|---|---|---|---|
| Cases new | 240–1140 | 160–1300 | 90–1660 | 40–2120 |
| Cases cumulative | 9218–10118 | 9378–11418 | 9468–13078 | 9508–15198 |
| Deaths new | 100–665 | 60–780 | 25–1090 | 10–1440 |
| Deaths cumulative | 4436–5001 | 4496–5781 | 4521–6871 | 4531–8311 |

Case new widths: 1140 − 240 = **900**; 1300 − 160 = **1140**; 1660 − 90 = **1570**; 2120 − 40 = **2080**. Death new widths: 665 − 100 = **565**; 780 − 60 = **720**; 1090 − 25 = **1065**; 1440 − 10 = **1430**. Later intervals widen despite being one day shorter than the bridge because trend and reporting uncertainty grow.

Case cumulative widths: 10118 − 9218 = **900**; 11418 − 9378 = **2040**; 13078 − 9468 = **3610**; 15198 − 9508 = **5690**. Death cumulative widths: 5001 − 4436 = **565**; 5781 − 4496 = **1285**; 6871 − 4521 = **2350**; 8311 − 4531 = **3780**. Persistent scenario uncertainty accumulates; it is not reduced as though weekly errors were independent.

## Manual self-check and limits

The CSV has **2 metrics × 2 types × 4 horizons = 16 data rows**, DRC only, with the exact requested header and nineteen quantile fields. The dates and interval lengths were checked against the runtime contract. Each row's quantiles are ordered, integer and non-negative. Every first-horizon cumulative value is the anchor plus the matching new value by construction and manual inspection. For later horizons the cumulative values use path sums. All path increments are non-negative, so cumulative marginal quantiles are at least the anchor and non-decreasing across horizons; the output columns also satisfy this on manual inspection. Paired death totals remain below paired case totals on all twenty paths. Sorted N2 columns and anchor additions were checked against the written CSV.

The evidence is sufficient for a judgmental national reported-count forecast, but too thin for demonstrated interval calibration, causal intervention coefficients, contemporary national mobility effects, an estimated covariance, a fitted reporting-delay correction, or separate delay-adjusted fatality modelling. No causal benefit is attributed to a particular response activity. The finite distribution provides an auditable approximation rather than verified tail probabilities; even the narrow central intervals should be interpreted with that limitation.

Output: `forecasts/numbers/2026-10-13.csv`. Reasoning: `reasoning/2026-10-13_numbers-forecast.md`. No same-date artifact was found at discovery, so no rerun suffix was required. This forecasts reported counts only; it does not estimate curve-shape-change probabilities, spillover or under-ascertainment.
