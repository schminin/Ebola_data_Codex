# Turning-point forecast — 2026-09-15

## Scope and interpretation

This is a non-actionable, population-level forecast of the probability that the *shape* of reported incident cases or deaths changes at each future weekly endpoint. It forecasts regime probabilities, not count levels, transmission risk, spillover, or under-ascertainment. Each `+k` result is a snapshot of the **net** regime at that endpoint relative to the anchor trajectory; it is not the probability that a change has occurred at any time by then. Probabilities therefore are not constrained to be monotonic.

The assessed countries are **DRC** and **Uganda**. DRC has ongoing transmission in the repository spread records, including multiple active health zones with confirmations through 12 September. Uganda is included as the cross-border, contained-but-not-formally-closed chain specified for this task; it is handled as a quiescent surveillance series rather than assumed extinct. France and Germany, and any other country represented only by an imported/recovered or locally ended episode, are excluded because they do not meet the active/ongoing-transmission scope.

The latest INSP report histories in the summaries are dated 13 September for reporting day 12 September. The summary history also contains WHO weekly records with Sunday data cut-offs (including 6 September); accordingly the requested Sunday week-ending convention is used. With issue date 15 September 2026, endpoints are 20 September, 27 September, 4 October, and 11 October.

## Sources and provenance

### Frozen repository data (all outbreak figures)

* DRC cases and deaths: `data/processed/DRC_numerical_data_daily.csv`, with provenance in `data/processed/DRC_numerical_data_daily_metadata.json`. The anchor is the fallback extracted from INSP SitRep 121, reporting day 12 September 2026: [INSP report page](https://insp.cd/sitrep-n121-mvebdb-12-09-2026/) and [official PDF](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_121_12_09_2026.pdf), published 13 September 2026. No web current-outbreak figure was substituted for repository data.
* Uganda: `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`. The preserved dashboard snapshot is dated 28 July 2026 (20 cumulative confirmed cases; 2 cumulative deaths); it does not preserve a public URL.
* Population-level qualitative context: `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, and `data/npi-summaries/npi_summary.json`, using report histories through 12 September / publication histories through 13 September. Findings used were limited to status, geographic spread, reporting completeness, access, and high-level response continuity. The pharma summary was excluded from the analysis because it may mix in operational clinical material outside this task's safety boundary.
* Prior calibration only, not copied: `reasoning/2026-09-08_turning-point-forecast-full.md` and `prior_forecasts/turning_points/2026-09-08_full.csv`.

### Method context (not outbreak counts)

The calculation uses observed cumulative increments to make transparent growth diagnostics, not a fitted transmission model and not a clinical estimate. The use of growth rate, doubling time, and an explicitly labelled reproduction-number *proxy* is consistent with the high-level outputs described in [EpiNow2](https://epiforecasts.io/EpiNow2/) (accessed 15 September 2026). Its [model-features documentation](https://epiforecasts.io/EpiNow2/articles/model_features.html) notes that recent observations can be incomplete because of reporting delay/right truncation; this is why a one-week change in reported totals is not treated as proof of a regime turn. Those external sources provide method context only; all outbreak figures above remain repository-derived.

The transparent formatter and validator is [`tmp/turning_points_calc.py`](/work/tmp/turning_points_calc.py). It writes the labelled CSV and checks bounds, coherence, death-vs-case constraints, and row counts; it does not project case or death counts.

## Anchors and lead times

| Country | Metric | Anchor date | Anchor value | `+1`, `+2`, `+3`, `+4` lead time (days) |
|---|---|---:|---:|---:|
| DRC | cases | 2026-09-12 | 7,200 cumulative confirmed | 8, 15, 22, 29 |
| DRC | deaths | 2026-09-12 | 3,475 cumulative confirmed | 8, 15, 22, 29 |
| Uganda | cases | 2026-07-28 | 20 cumulative confirmed | 54, 61, 68, 75 |
| Uganda | deaths | 2026-07-28 | 2 cumulative deaths | 54, 61, 68, 75 |

## Recent dynamics and arithmetic

### DRC cases

Comparable Saturday-to-Saturday additions were `5,514 − 4,945 = 569` (15–22 Aug), `6,041 − 5,514 = 527` (22–29 Aug), `6,604 − 6,041 = 563` (29 Aug–5 Sep), and `7,200 − 6,604 = 596` (5–12 Sep). The latest two week-over-week increment ratios are `563/527 = 1.068` and `596/563 = 1.059`: reported incidence is **steadily, mildly accelerating**, not yet at a demonstrated plateau.

Using cumulative totals only as a descriptive reported-growth proxy: over 7 days, `7,200/6,604 = 1.0902`, `r = ln(1.0902)/7 = 0.01234/day`, doubling-time proxy `ln(2)/r = 56.15 days`, and `exp(14r) = 1.189`; over 14 days, `7,200/6,041 = 1.1919`, `r = 0.01254/day`, doubling proxy `55.29 days`, `exp(14r) = 1.192`; over 21 days, `7,200/5,514 = 1.3058`, `r = 0.01270/day`, doubling proxy `54.56 days`, `exp(14r) = 1.195`. The last quantity is a 14-day growth-based `Rt` proxy only, not a biological Rt estimate.

### DRC deaths

Comparable additions were `2,642 − 2,325 = 317` (15–22 Aug), `2,911 − 2,642 = 269` (22–29 Aug), `3,175 − 2,911 = 264` (29 Aug–5 Sep), and `3,475 − 3,175 = 300` (5–12 Sep). Thus deaths decelerated and then rose, leaving the series **broadly steady to mildly accelerating**, without confirmation of a death peak.

The 7-day diagnostic is `3,475/3,175 = 1.0945`, `r = 0.01290/day`, doubling proxy `53.74 days`, `exp(14r) = 1.198`; the 14-day diagnostic is `3,475/2,911 = 1.1937`, `r = 0.01265/day`, doubling proxy `54.79 days`, `exp(14r) = 1.194`; the 21-day diagnostic is `3,475/2,642 = 1.3153`, `r = 0.01305/day`, doubling proxy `53.11 days`, `exp(14r) = 1.200`. Death probabilities remain below their corresponding case-change probabilities at every horizon, reflecting the required 1–3-week case-to-death lag and potential death backfill.

### Uganda cases and deaths

Uganda's last reported new confirmed case was one on 21 June; all subsequent entries through the 28 July anchor are zero, leaving `20` cumulative cases. The preserved dashboard rows give `2` deaths and zero active contacts from 17 through 28 July. Thus the most recent 7-day cumulative ratios are `20/20 = 1.00` for cases and `2/2 = 1.00` for deaths, so `r = 0`; doubling/halving and `Rt` proxies are not meaningful in a zero-addition interval.

Read: **reported quiescence/containment**. For this starting state, renewed sustained transmission is the salient substantial-change category, so Uganda's small change probability is predominantly `reacceleration`. The anchor is 49 days old at forecast issue and 54–75 days old at the endpoints; this is material stale-data/right-truncation uncertainty rather than evidence of zero transmission.

## Confounders and probability balance

For DRC, forces against an immediate plateau include the modestly rising comparable weekly increments, active confirmations in several areas through the anchor, and spread summary records of recent cases in multiple provinces, including the newly affected Sud Ubangi Province on 10 September. Forces toward a future plateau/decline are continued high-level response and community engagement documented in the NPI/context summaries. The balance is deliberately moderate because the same qualitative records describe incomplete surveillance/access: insecurity kept an Ituri control point non-functional through 10 September, a Tshopo community health worker was threatened after reporting a community death on 12 September, and community resistance impeded some response activity. These factors can both sustain transmission and distort the report curve.

The main apparent-turn artifacts are delayed or reconciled notifications, right truncation at the newest dates, and death backfill. Consequently the latest DRC increase is treated as a mild reported acceleration, not a confirmed marked re-acceleration, and no one-week decline would alone establish a peak. Uganda's long unchanged record is especially likely to be a data-freshness artifact if interpreted as proof of absence; it is therefore not assigned near-certain continued quiescence.

## Endpoint probability vectors

Each vector is `(continued_trend, any_substantial_change, plateau, peak_decline, reacceleration)`, rounded to two decimals. All are endpoint classifications relative to the anchor state.

| Country | Metric | +1 (20 Sep) | +2 (27 Sep) | +3 (4 Oct) | +4 (11 Oct) |
|---|---|---|---|---|---|
| DRC | cases | (0.59, 0.41, 0.14, 0.11, 0.16) | (0.53, 0.47, 0.16, 0.14, 0.17) | (0.48, 0.52, 0.18, 0.17, 0.17) | (0.45, 0.55, 0.20, 0.19, 0.16) |
| DRC | deaths | (0.70, 0.30, 0.10, 0.09, 0.11) | (0.64, 0.36, 0.12, 0.11, 0.13) | (0.59, 0.41, 0.14, 0.13, 0.14) | (0.55, 0.45, 0.16, 0.15, 0.14) |
| Uganda | cases | (0.82, 0.18, 0.02, 0.01, 0.15) | (0.79, 0.21, 0.03, 0.01, 0.17) | (0.75, 0.25, 0.03, 0.02, 0.20) | (0.72, 0.28, 0.04, 0.02, 0.22) |
| Uganda | deaths | (0.91, 0.09, 0.02, 0.01, 0.06) | (0.89, 0.11, 0.02, 0.01, 0.08) | (0.87, 0.13, 0.03, 0.01, 0.09) | (0.84, 0.16, 0.03, 0.02, 0.11) |

For every country/metric/horizon, `continued_trend + any_substantial_change = 1.00` and `any_substantial_change = plateau + peak_decline + reacceleration`. Death change probability is no higher than the matching case change probability. The non-monotonicity rule was respected; the small increases here are a judgment about longer endpoint lead time, not a cumulative-event interpretation.

## Leading indicators and uncertainties

For DRC, the decisive next observations are two to three comparable weekly increments, evidence that new reports come from sustained chains rather than reconciliation, the direction of death additions after the expected lag, and any further active-area expansion or contraction in the summary records. A persistent fall across several comparable weeks would move probability to `peak_decline`; a larger sustained rise than the current 527–596 weekly range would move it to `reacceleration`.

For Uganda, a refreshed surveillance snapshot is the key uncertainty reducer. Verified continued zero additions and no active contacts would reinforce `continued_trend`; newly reported cases or sustained alert activity would move probability chiefly to `reacceleration`. These are regime probabilities for the reported curve only, not forecasts of the number of cases or deaths.
