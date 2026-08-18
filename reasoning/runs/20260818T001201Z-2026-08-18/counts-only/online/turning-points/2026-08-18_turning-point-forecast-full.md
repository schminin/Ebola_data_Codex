# Turning-point forecast — 2026-08-18

## Scope and output

This is a counts-only, population-level forecast of the probability that the *reported curve shape* has changed at each weekly endpoint from 2026-08-23 to 2026-09-13. It forecasts a regime classification, not case or death levels, under-ascertainment, or spillover. The mutually exclusive endpoint regimes are continued trend, plateau, peak-then-decline, and reacceleration; `any_substantial_change` is the sum of the last three. Each horizon is a point-in-time endpoint comparison with the trajectory at the anchor, so the probability sequence is not constrained to be monotone.

The CSV was generated and internally validated by [`tmp/turning_points_generate_2026-08-18.py`](/work/tmp/turning_points_generate_2026-08-18.py), and written to [`forecasts/turning_points/2026-08-18_full.csv`](/work/forecasts/turning_points/2026-08-18_full.csv). This run uses forecast date 2026-08-18, shared frozen-data issue time `2026-08-18T00:22:18Z`, source commit `f452e5bd3886c550a345dbefcae53b4c5e62c6cc`, execution mode online, and data setting counts-only.

## Countries

Included: DRC and Uganda, as specified for the current affected-country scope. DRC is the active main transmission setting. Uganda is retained as the cross-border affected setting because the repository snapshot records 20 confirmed cases, including 5 local cases, rather than a single imported/recovered case; its numerical series is nevertheless quiescent and stale. No additional country is added: countries represented only by a single imported/recovered case are excluded, and the repository contains no other country-level numerical series to support their inclusion.

The previous same-setting reasoning file, [`reasoning/2026-08-12_turning-point-forecast-full.md`](/work/reasoning/2026-08-12_turning-point-forecast-full.md), and the read-only prior forecast [`prior_forecasts/turning_points/2026-08-12_full.csv`](/work/prior_forecasts/turning_points/2026-08-12_full.csv), were read only as prior assessments for calibration; none of their probabilities were copied.

## Sources and methods

All outbreak counts and dates below come only from repository data:

* DRC daily cumulative case and death series: [`data/processed/DRC_numerical_data_daily.csv`](/work/data/processed/DRC_numerical_data_daily.csv). Its metadata records primary series through 2026-08-11: 4,566 confirmed cases and 2,128 confirmed deaths, with upstream URLs for cases (<https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv>) and deaths (<https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv>). See [`data/processed/DRC_numerical_data_daily_metadata.json`](/work/data/processed/DRC_numerical_data_daily_metadata.json). Read 2026-08-18.
* Uganda cases: [`data/processed/uganda/numerical_data_uganda_cases.csv`](/work/data/processed/uganda/numerical_data_uganda_cases.csv); Uganda deaths and surveillance snapshot: [`data/processed/uganda/numerical_data_uganda_numerical_values.csv`](/work/data/processed/uganda/numerical_data_uganda_numerical_values.csv). The associated metadata states that the dashboard snapshot is as of 2026-07-28: [`data/processed/uganda/numerical_data_uganda_metadata.json`](/work/data/processed/uganda/numerical_data_uganda_metadata.json). Read 2026-08-18.
* High-level context only, with no counts imported: WHO, [Ebola outbreak — DRC 2026](https://www.who.int/emergencies/situations/ebola-outbreak---drc-2026), accessed 2026-08-18. It identifies DRC and Uganda as the two outbreak settings and notes insecurity and population/trade movement as contextual uncertainty. Operational/clinical material on that page was not used.
* Method context only: Cori et al., [A new framework and software to estimate time-varying reproduction numbers during epidemics](https://pmc.ncbi.nlm.nih.gov/articles/PMC3816335/), 2013, accessed 2026-08-18. Following the general logic that short-window growth can be used to summarize changing transmissibility, this forecast reports transparent rolling log growth and an *indicative* `exp(14r)` proxy. It is not a formal reproduction-number estimate, and it imports no external outbreak counts or fitted parameters.

## Anchor and horizon convention

The latest complete Sunday in the DRC series is 2026-08-09; the latest reliable DRC update is two days later, 2026-08-11. Uganda's latest available data date is 2026-07-28 and its latest complete Sunday is 2026-07-26. Sunday is therefore used for the weekly endpoint convention. As 2026-08-16 is already before the 2026-08-18 forecast date, the next four Sundays are 2026-08-23, 2026-08-30, 2026-09-06, and 2026-09-13.

| Country | Metric | Anchor (value, date) | Lead days to +1, +2, +3, +4 |
|---|---|---|---|
| DRC | Cases | 4,566; 2026-08-11 | 12, 19, 26, 33 |
| DRC | Deaths | 2,128; 2026-08-11 | 12, 19, 26, 33 |
| Uganda | Cases | 20; 2026-07-28 | 26, 33, 40, 47 |
| Uganda | Deaths | 2; 2026-07-28 | 26, 33, 40, 47 |

## Evidence and regime assessment

### DRC cases

Complete Sunday cumulative case values are 1,963 (2026-07-12), 2,423 (07-19), 3,262 (07-26), 3,802 (08-02), and 4,381 (08-09). The associated weekly reported increments are 460, 839, 540, and 579; the latest week-over-week increment ratio is `579 / 540 = 1.07`. From 3,973 on 2026-08-04 to the 4,566 anchor on 2026-08-11, `r = ln(4566 / 3973) / 7 = 0.0199/day`, a doubling time of `ln(2) / r = 34.9 days`, and indicative 14-day proxy `exp(14r) = 1.32`. As a wider cross-check, `ln(4566 / 3262) / 16 = 0.0210/day`, with proxy 1.34.

Read: continuing positive growth, with a soft deceleration/near-stabilisation signal after the 839 weekly rise dropped to 540, then edged to 579. The latest positive short-window growth supports continued growth or reacceleration; the lower post-surge weekly increments support plateau and, at longer endpoints, peak-decline. Hence case `any_substantial_change` is 0.42, 0.51, 0.56, and 0.56 at +1 through +4. Continued trend is most likely at +1 (0.58); plateau is the largest individual change mode at +2/+3 (0.21/0.22), and plateau and peak-decline tie at +4 (0.21 each).

### DRC deaths

Complete Sunday cumulative death values are 719 (2026-07-12), 967 (07-19), 1,437 (07-26), 1,707 (08-02), and 2,011 (08-09), giving weekly reported increments 248, 470, 270, and 304 and a latest increment ratio `304 / 270 = 1.13`. From 1,801 on 2026-08-04 to the 2,128 anchor on 2026-08-11, `r = ln(2128 / 1801) / 7 = 0.0238/day`, doubling time 29.1 days, and proxy 1.40. The 16-day cross-check is `ln(2128 / 1437) / 16 = 0.0245/day`, proxy 1.41.

Read: deaths are still rising in the reported series, but are a lagged, less stable indication than cases. The high weekly count and positive `r` support continued reported rise; the fall from 470 to 270 and the revision pattern make a plateau/peak classification plausible but do not establish a transmission change. To respect lag and greater reporting uncertainty, death `any_substantial_change` is lower than the corresponding case probability at every endpoint: 0.33, 0.40, 0.47, and 0.50. Continued trend remains the largest individual regime through +3; at +4 continued trend and any change each have probability 0.50, with peak-decline the largest change component (0.22).

### Uganda cases

The anchor is 20 cumulative confirmed cases on 2026-07-28. Complete Sunday values are 19 (2026-07-12), 19 (07-19), and 20 (07-26), yielding weekly increments of 0, 1, and 0. The last reported new confirmed case is on 2026-06-21, 58 days before the forecast date. Over the available 14-day 2026-07-14 to 2026-07-28 comparison, `20 / 20 = 1.00`, so `r = 0.0000/day`; neither a finite doubling/halving time nor a meaningful growth-derived proxy exists (the proxy is 1.00).

Read: quiescent/flat, so `continued_trend` means continued zero reported incidence rather than continued cumulative growth. The long zero run strongly favours that outcome; the countervailing uncertainty is the 21-day gap between the frozen issue date and the last series date, which could conceal a later report. The small change mass is therefore primarily reacceleration: case `any_substantial_change` is 0.09, 0.12, 0.14, and 0.13, with reacceleration 0.07, 0.09, 0.10, and 0.09.

### Uganda deaths

The latest cumulative death anchor is 2 on 2026-07-28. Available snapshots show 2 on 2026-07-17, 07-20, 07-21, and 07-28. Thus `2 / 2 = 1.00` across the available 11-day comparison, `r = 0.0000/day`, and the growth proxy is 1.00; no finite doubling/halving time is defined.

Read: continued zero new reported deaths is overwhelmingly most likely. The same stale-snapshot uncertainty permits delayed reporting or, less likely, a reacceleration endpoint, but deaths are constrained below corresponding case change probabilities to account for their lag. Death `any_substantial_change` is 0.04, 0.06, 0.07, and 0.08, dominated by reacceleration (0.02, 0.04, 0.05, 0.05).

## Reporting-artifact assessment and probability balance

The DRC combined daily file is non-monotone near the end: cases change from 4,120 (2026-08-06) to 3,636 (08-07) and then 4,209 (08-08); deaths are missing on 08-06, then 1,551 on 08-07 and 1,916 on 08-08. Additionally, later fallback rows contain impossible cumulative values, including one reported case on 08-12–08-14 and a death-only 4,194 entry on 08-15. The metadata distinguishes the complete primary case/death series ending 08-11 from those fallback values. Accordingly, 08-11 is the reliable anchor and these reversals are treated as backlog/reconciliation/parser artifacts, not evidence of a biological peak, decline, or acceleration.

For DRC, the probability balance combines observed continued positive growth (upward force) with the post-surge lowering of weekly increments (plateau/peak force), while reserving interior reacceleration mass for changing spread/reporting conditions noted in the high-level WHO context. For Uganda, the zero run and zero active contacts in the final snapshot favour persistence; right-truncation is the reason to retain a modest, mostly reacceleration, change probability. No event probability is 0 or 1.

## Leading indicators and uncertainties

The leading indicators are the next Sunday-to-Sunday DRC case increment, whether the DRC cumulative revisions resolve and remain monotone, and whether death reports transition after the observed case trajectory with the expected 1–3 week delay. For Uganda, the key evidence would be a refreshed time series and any newly reported local case after the zero run. Major uncertainties are DRC backfill/reconciliation, right truncation at both country anchors, sparse Uganda death snapshots, and the endpoint rule: a temporary turn that returns to the present trajectory is classified by its net endpoint state, generally as plateau rather than a cumulative “change emerged.”

## Self-check

The output has 80 rows (40 per country), the requested header, five events for every country × metric × horizon, and probabilities rounded to two decimals in [0,1]. The generation script verifies that in every cell `continued_trend + any_substantial_change = 1.00`, `plateau + peak_decline + reacceleration = any_substantial_change`, all horizon dates and lead days match their anchors, and death `any_substantial_change` is no higher than its corresponding case probability. It intentionally applies no monotonicity rule across endpoint horizons.
