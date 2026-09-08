# Turning-point forecast — 2026-09-08

## Scope and interpretation

This is a non-actionable, population-level forecast of the probability that the *shape* of reported incident cases or deaths changes at each weekly endpoint over the next four weeks. It forecasts regime probabilities, not count levels, spillover, or under-ascertainment. Each horizon is a point-in-time comparison with the current country-specific trajectory; it is not the probability that a change has emerged at any time by that horizon, so monotonicity across horizons is not imposed.

The countries assessed are **DRC** and **Uganda**. DRC is active in the repository spread summary. Uganda is retained as the cross-border chain named in the task and treated as a contained/quiescent surveillance series, even though the repository context describes the national chain as ended and the latest dashboard has zero active contacts. This is a deliberate scope choice, not a claim that an unchanged dashboard proves absence of transmission. France and Germany, as well as single imported/recovered or locally ended chains, are excluded because they do not meet the requested active/ongoing-transmission criterion.

The repository situation-report history confirms the current INSP report with data through 2026-09-05 and publication/report-history date 2026-09-06. The outbreak reporting cadence used for forecast endpoints is Sunday. With forecast date 2026-09-08, the four endpoints are 2026-09-13, 2026-09-20, 2026-09-27, and 2026-10-04.

## Sources and provenance

Outbreak figures were taken only from the frozen repository inputs:

* DRC: `data/processed/DRC_numerical_data_daily.csv`; provenance and official source links are in `data/processed/DRC_numerical_data_daily_metadata.json`. The latest case/death values trace to INSP SitRep 114, data dated 2026-09-05, report history dated 2026-09-06: [INSP report page](https://insp.cd/sitrep-n114-mvebdb-06-09-2026/) and [official PDF](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_114_05_09_2026.pdf).
* Uganda cases: `data/processed/uganda/numerical_data_uganda_cases.csv`. Uganda cases, deaths, and dashboard metadata: `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json`, dashboard as of 2026-07-28. The frozen Uganda metadata does not preserve a public dashboard URL; no web figure was substituted.
* High-level qualitative surveillance/context: `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, and `data/npi-summaries/npi_summary.json`, whose latest report histories reach the INSP report dated 2026-09-05 / repository report-history date 2026-09-06. Used findings were limited to transmission status, reporting completeness/delay, geographic spread, mobility, contact follow-up, and high-level response continuity. Operational biological or clinical material was not used. `data/pharma-summaries/pharma_summary.json` was inspected for recency but did not contribute to the forecast.
* Calibration reference only: `reasoning/2026-09-01_turning-point-forecast-full.md` and `prior_forecasts/turning_points/2026-09-01_full.csv`. These were not copied as current outputs.
* Calculation and validation script: [`tmp/turning_points_calc.py`](/work/tmp/turning_points_calc.py). The script reads the repository series, computes growth diagnostics, assigns the endpoint vectors below, checks all constraints, and writes the labelled CSV.

## Anchors and horizon lead times

| Country | Metric | Anchor date | Anchor value | Horizon lead times (days) |
|---|---|---:|---:|---:|
| DRC | cases | 2026-09-05 | 6,604 cumulative confirmed | 8, 15, 22, 29 |
| DRC | deaths | 2026-09-05 | 3,175 cumulative confirmed deaths | 8, 15, 22, 29 |
| Uganda | cases | 2026-07-28 | 20 cumulative confirmed | 47, 54, 61, 68 |
| Uganda | deaths | 2026-07-28 | 2 cumulative deaths | 47, 54, 61, 68 |

The CSV repeats each country/metric anchor and the corresponding `days_from_anchor` on every horizon row.

## Recent dynamics

### DRC cases

The latest same-weekday 7-day cumulative differences are:

* 2026-08-15 to 2026-08-22: `5514 - 4945 = 569` reported additions.
* 2026-08-22 to 2026-08-29: `6041 - 5514 = 527`, ratio `527/569 = 0.926`.
* 2026-08-29 to 2026-09-05: `6604 - 6041 = 563`, ratio `563/527 = 1.068`.

Thus the incident proxy is high and broadly steady, with a shallow dip followed by a modest rebound rather than a clean continuing decline. Cumulative-growth diagnostics are positive but slow: over 7 days, `6604/6041 = 1.0932`, `r = ln(1.0932)/7 = 0.01273/day`, doubling-time proxy `ln(2)/r = 54.45 days`, and 14-day-generation-time proxy `exp(14r) = 1.195`; over 14 days, `6604/5514 = 1.1977`, `r = 0.01288/day`, doubling-time proxy `53.80 days`, and proxy `Rt14 = 1.198`; over 21 days, `6604/4945 = 1.3355`, `r = 0.01378/day`, doubling-time proxy `50.32 days`, and proxy `Rt14 = 1.213`. These are reported-cumulative diagnostics, not biological estimates of Rt.

Read: **steady to mildly accelerating reported incidence**, with a plausible near-term plateau/peak but no established peak. The latest upward step is small relative to the preceding weekly additions and may partly reflect reporting/reconciliation timing.

### DRC deaths

The corresponding 7-day cumulative death additions are:

* 2026-08-15 to 2026-08-22: `2642 - 2325 = 317`.
* 2026-08-22 to 2026-08-29: `2911 - 2642 = 269`, ratio `269/317 = 0.849`.
* 2026-08-29 to 2026-09-05: `3175 - 2911 = 264`, ratio `264/269 = 0.981`.

Deaths therefore decelerated and are now approximately flat at a high level. Cumulative-growth diagnostics are: 7-day `3175/2911 = 1.0907`, `r = 0.01240/day`, doubling-time proxy `55.89 days`, `Rt14 = 1.190`; 14-day `3175/2642 = 1.2017`, `r = 0.01313/day`, doubling-time proxy `52.81 days`, `Rt14 = 1.202`; and 21-day `3175/2325 = 1.3656`, `r = 0.01484/day`, doubling-time proxy `46.72 days`, `Rt14 = 1.231`.

Read: **decelerating toward a plateau**, but not yet a confirmed decline. Death probabilities are lower than case probabilities at every matching horizon and give more weight to continued trend/plateau than to an immediate peak-decline, allowing for a 1–3 week lag and death backfill.

### Uganda cases and deaths

The Uganda case series records its last new confirmed case as `1` on 2026-06-21 and zero new confirmed cases thereafter through the 2026-07-28 anchor; the cumulative total is `20`. The dashboard has cumulative deaths of `2` on 2026-07-17, 2026-07-20, 2026-07-21, and 2026-07-28. For the last available 7-day interval, cases are `20/20 = 1.00`, so `r = ln(1.00)/7 = 0`; deaths are `2/2 = 1.00`, so `r = 0`. Doubling/halving and Rt proxies are not substantively estimable for these zero-addition intervals.

Read: **quiescent/contained in the reported series**. For a quiescent chain, the salient substantial-change event is reacceleration, so the Uganda change probability is dominated by that regime. The dashboard is 42 days old on the forecast date and the horizons are 47–68 days after its anchor; this materially raises uncertainty about an unseen update, delayed reporting, or a new cross-border introduction. The apparent plateau is therefore not treated as definitive transmission extinction.

## Confounders and probability balance

For DRC, forces toward a turn are the reduced death additions and the generally level case additions after the preceding rise, along with ongoing high-level surveillance and response activity recorded in the latest qualitative summaries. Forces against a durable turn are continued transmission and geographic extension in the spread summary, high population mobility, incomplete contact follow-up in several provinces, incomplete point-of-entry/control coverage, insecurity/access constraints, community resistance, and documented reporting delays, carry-forward values, retrospective reconciliation, and internal inconsistencies. The context summary specifically cautions that a recent national decline can be influenced by reporting delay and retrospective reconciliation. Consequently, DRC cases receive a moderate rather than high probability of plateau/peak/reacceleration; deaths receive less near-term change probability because they lag cases and can be backfilled.

For Uganda, the strong down/continued-trend force is the long run of zero new reported cases, no active contacts in the latest dashboard, and unchanged deaths. The upward-change force is not a current observed rise; it is uncertainty from the stale dashboard and continued cross-border mobility exposure described in the repository context. Because the chain is quiescent, the small nonzero peak-decline and plateau components represent classification/reporting uncertainty, while most aggregate change probability is assigned to possible reacceleration. The long lead time causes the aggregate case change probability to rise from 0.23 to 0.35 across the endpoint snapshots, without implying a cumulative probability.

The primary apparent-turn artifact risks are: (1) DRC’s small latest case rebound after a dip, which could reflect reporting timing or reconciliation rather than a change in transmission; (2) DRC death backfill and lag, which can make a peak appear later than the case trajectory; and (3) Uganda’s apparent zero-incidence plateau, which may partly be a stale-data/right-truncation artifact. These risks are represented by interior probabilities rather than 0.00 or 1.00 assignments.

## Endpoint probability vectors

Each vector is `(continued_trend, any_substantial_change, plateau, peak_decline, reacceleration)` and refers to net curve shape at that endpoint versus the anchor trajectory.

| Country | Metric | +1 | +2 | +3 | +4 |
|---|---|---|---|---|---|
| DRC | cases | (0.50, 0.50, 0.22, 0.18, 0.10) | (0.45, 0.55, 0.24, 0.20, 0.11) | (0.42, 0.58, 0.24, 0.23, 0.11) | (0.40, 0.60, 0.25, 0.24, 0.11) |
| DRC | deaths | (0.62, 0.38, 0.13, 0.17, 0.08) | (0.57, 0.43, 0.15, 0.20, 0.08) | (0.53, 0.47, 0.16, 0.22, 0.09) | (0.50, 0.50, 0.18, 0.22, 0.10) |
| Uganda | cases | (0.77, 0.23, 0.04, 0.02, 0.17) | (0.73, 0.27, 0.05, 0.02, 0.20) | (0.69, 0.31, 0.05, 0.02, 0.24) | (0.65, 0.35, 0.06, 0.02, 0.27) |
| Uganda | deaths | (0.90, 0.10, 0.03, 0.01, 0.06) | (0.88, 0.12, 0.03, 0.01, 0.08) | (0.85, 0.15, 0.04, 0.02, 0.09) | (0.82, 0.18, 0.05, 0.02, 0.11) |

All vectors are rounded to two decimals. At each endpoint, `continued_trend + any_substantial_change = 1` and `any_substantial_change = plateau + peak_decline + reacceleration`. Death `any_substantial_change` is no higher than the corresponding case value at every country/horizon.

## Leading indicators and key uncertainties

The most informative next observations are the next one to three comparable weekly cumulative increments, whether the DRC case additions remain near the 527–569 range or turn consistently down/up, and whether deaths continue flattening after the case trajectory. Revisions, delayed provincial reports, alert/contact-follow-up completeness, and cross-province consistency should be checked before treating a one-week dip or rebound as a genuine turn. For Uganda, the leading indicator is a refreshed surveillance/dashboard observation: any newly reported case, active-contact signal, or sustained alert trend would shift probability from continued trend toward reacceleration; continued verified zero additions would support the current quiescent regime. The dominant uncertainties are DRC reporting completeness/reconciliation and Uganda’s long data gap, not the count levels themselves.
