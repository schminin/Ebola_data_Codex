# Turning-point forecast — 2026-09-22

## Scope and frame

This counts-only, population-level artifact estimates the probability that the **reported curve shape** at each future Sunday differs substantially from the country/metric anchor. It forecasts an endpoint regime, not case or death levels, under-ascertainment, spillover, or operational response outcomes. The exclusive endpoint regimes are `continued_trend`, `plateau`, `peak_decline`, and `reacceleration`; `any_substantial_change` is the sum of the latter three. Thus a transient movement that has returned to the anchor regime by the endpoint is classified as `plateau`; probabilities are deliberately not forced to be monotone across horizons.

- Forecast date: **2026-09-22 UTC**; frozen issue time: `2026-09-22T00:29:23Z`; frozen source commit: `5d8c5f60beb980063a5fc21c652e4582461adfe0`.
- Task: `turning-points`; execution mode: online; data setting: counts-only.
- Included affected countries: **DRC** and **Uganda**, as specified in the task frame. Uganda remains included as a contained-but-not-formally-closed chain. No other active-country numerical series is supplied. Countries represented only by a single imported/recovered case are excluded rather than treated as transmission chains.
- The newer prior note, [`2026-09-15_turning-point-forecast-full.md`](/work/reasoning/2026-09-15_turning-point-forecast-full.md), was read as a prior calibration reference and not copied. The newer DRC series changes the anchor and the assessed trend.
- Reproducibility/generation and validation: [`reasoning/code/turning_points_generate_2026-09-22.py`](/work/reasoning/code/turning_points_generate_2026-09-22.py). It asserts the frozen source anchors, writes the CSV, and validates all requested probability identities and case/death ordering.

The DRC series contains regular Sunday observations (including 2026-08-16, 08-23, 08-30, 09-06, and 09-13), establishing the reporting week-ending convention. The next four Sunday endpoints on or after the Tuesday forecast date are:

| Horizon | Horizon date | DRC lead from anchor | Uganda lead from anchor |
|---|---|---:|---:|
| +1 | 2026-09-27 | 8 days | 61 days |
| +2 | 2026-10-04 | 15 days | 68 days |
| +3 | 2026-10-11 | 22 days | 75 days |
| +4 | 2026-10-18 | 29 days | 82 days |

## Sources and method

All current-outbreak values, country inclusion, and arithmetic below come from frozen repository files, not the web.

- DRC reported cumulative cases and deaths: [`data/processed/DRC_numerical_data_daily.csv`](/work/data/processed/DRC_numerical_data_daily.csv:122); source metadata documents the 19 September endpoint and upstream case/death series ([metadata](/work/data/processed/DRC_numerical_data_daily_metadata.json:8)). It records the official INSP 19 September 2026 [situation report](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_128_19_09_2026.pdf), and the source series URLs are the INRB-UMIE [cases CSV](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [deaths CSV](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), all as recorded in the local metadata. The local DRC fallback record is dated 2026-09-19.
- Uganda reported cases: [`data/processed/uganda/numerical_data_uganda_cases.csv`](/work/data/processed/uganda/numerical_data_uganda_cases.csv:67). Uganda deaths: [`data/processed/uganda/numerical_data_uganda_numerical_values.csv`](/work/data/processed/uganda/numerical_data_uganda_numerical_values.csv:5). Local metadata records a dashboard-as-of date of 2026-07-28 and its frozen extraction details ([metadata](/work/data/processed/uganda/numerical_data_uganda_metadata.json:2)); no upstream public URL is retained in this input.
- High-level method context only, accessed 2026-09-22: Gostic et al., published 2020-12-10, [*Practical considerations for measuring the effective reproductive number, Rt*](https://journals.plos.org/ploscompbiol/article?id=10.1371%2Fjournal.pcbi.1008409). It supports caution about observation delays, right truncation, and overinterpreting near-real-time changes. It supplies no current-outbreak figures. No operational biological or clinical material was used.

For a cumulative series, `r = ln(anchor / comparison) / elapsed days`; descriptive doubling/halving time is `ln(2)/r`, and `exp(14r)` is an instruction-specified rough 14-day growth proxy, **not** a fitted Rt. Weekly increments use date-matched Sunday points where available; the final seven-day DRC comparison is Saturday-to-Saturday because the last reported DRC date is Saturday. The resulting probabilities are calibrated endpoint judgments informed by trend consistency and reporting limitations, not a fitted count model.

## Anchors and dynamics

### DRC — cases

Anchor: **7,672 reported cumulative confirmed cases on 2026-09-19**. Sunday increments were 563 (08-16→08-23), 516 (08-23→08-30), 586 (08-30→09-06), and 572 (09-06→09-13); their consecutive ratios were 0.92, 1.14, and 0.98. The final Saturday-aligned increment was `7,672 − 7,200 = 472` (09-12→09-19), 0.83 of the 572 preceding Sunday increment.

| Comparison | Cumulative ratio | r/day | Doubling time | 14-day proxy |
|---|---:|---:|---:|---:|
| 09-12: 7,200 → 7,672 | 1.0656 | 0.00907 | 76.4 d | 1.135 |
| 09-05: 6,604 → 7,672 | 1.1617 | 0.01071 | 64.7 d | 1.162 |
| 08-29: 6,041 → 7,672 | 1.2700 | 0.01138 | 60.9 d | 1.173 |
| 08-22: 5,514 → 7,672 | 1.3914 | 0.01180 | 58.8 d | 1.180 |

The reported case curve is **still growing but proportionally decelerating**. The stable-to-lower absolute weekly increments and progressively lower recent growth proxy tilt the longer endpoints toward plateau/peak, while continued positive growth and the short history retain `continued_trend` as the near-term modal regime.

### DRC — deaths

Anchor: **3,699 reported cumulative confirmed deaths on 2026-09-19**. Sunday increments were 302, 270, 276, and 284 across the same successive weeks (ratios 0.89, 1.02, 1.03); the final Saturday-aligned increment was `3,699 − 3,475 = 224`, 0.79 of 284.

| Comparison | Cumulative ratio | r/day | Doubling time | 14-day proxy |
|---|---:|---:|---:|---:|
| 09-12: 3,475 → 3,699 | 1.0645 | 0.00892 | 77.7 d | 1.133 |
| 09-05: 3,175 → 3,699 | 1.1650 | 0.01091 | 63.5 d | 1.165 |
| 08-29: 2,911 → 3,699 | 1.2707 | 0.01141 | 60.8 d | 1.173 |
| 08-22: 2,642 → 3,699 | 1.4001 | 0.01202 | 57.7 d | 1.183 |

Deaths are also **still growing but decelerating**, consistent with a later reported manifestation of the case pattern. The death distribution is deliberately more conservative than the case distribution at every matched horizon, given the stipulated roughly 1–3 week lag and greater vulnerability to delayed death reporting/backfill.

### Uganda — cases and deaths

Anchors: **20 cumulative cases and 2 cumulative deaths on 2026-07-28**. Cases remained 20 with zero new reported cases from 2026-07-13 through the anchor; `20 → 20` in 15 days gives ratio 1.0000, `r = 0.00000/day`, no finite doubling/halving time, and 14-day proxy 1.000. Deaths are 2 at each available 07-17, 07-20, 07-21, and 07-28 snapshot; `2 → 2` in 11 days yields the same zero-growth calculation.

Both reported curves are **quiescent/flat**, but the anchor predates the forecast by 56 days. Here `continued_trend` means continued zero reported incidence; the meaningful substantial change is principally `reacceleration`. Staleness increases that tail probability but is not evidence of unobserved cases or deaths. Death-change probability remains below case-change probability at every endpoint.

## Probability balance

Each entry is a net endpoint regime, with components ordered `plateau / peak_decline / reacceleration`; `continued_trend` is the residual. Values are exactly those emitted to the CSV.

| Country / metric | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| DRC cases | 0.61 / 0.18 / 0.10 / 0.11 | 0.54 / 0.22 / 0.14 / 0.10 | 0.49 / 0.23 / 0.20 / 0.08 | 0.48 / 0.22 / 0.24 / 0.06 |
| DRC deaths | 0.71 / 0.14 / 0.07 / 0.08 | 0.64 / 0.18 / 0.10 / 0.08 | 0.58 / 0.20 / 0.16 / 0.06 | 0.56 / 0.19 / 0.20 / 0.05 |
| Uganda cases | 0.73 / 0.05 / 0.02 / 0.20 | 0.70 / 0.05 / 0.03 / 0.22 | 0.70 / 0.05 / 0.03 / 0.22 | 0.73 / 0.05 / 0.03 / 0.19 |
| Uganda deaths | 0.85 / 0.03 / 0.01 / 0.11 | 0.82 / 0.04 / 0.01 / 0.13 | 0.82 / 0.04 / 0.02 / 0.12 | 0.85 / 0.03 / 0.02 / 0.10 |

For DRC, the balance toward plateau/peak is the sustained decline in proportional growth and the latest lower increment; the balance against it is that cumulative counts continue to rise. The small reacceleration tails allow for reversal of the weak recent signal, but decline across multiple windows makes reacceleration less likely at later endpoints. For Uganda, a long run of zero reported cases/deaths favours continued quiescence; the counterweight is an outdated snapshot, which makes a moderate case-reacceleration tail more appropriate than certainty in a flat endpoint.

## Artifacts, leading indicators, and uncertainty

The DRC anchor is at the right edge of the series; the missing death value on 2026-09-16 and the Saturday final endpoint make the last-week reduction especially susceptible to reporting timing or retrospective reconciliation. Therefore an apparent near-term plateau/turn is a **likely reporting artifact unless it persists in date-complete Sunday observations**. The series does not provide numerical evidence of an already completed peak or sustained decline.

Uganda’s dominant uncertainty is the 56-day-old dashboard snapshot. Its flat curve can represent quiescence, delayed reporting, or no refresh; this forecast does not resolve that uncertainty into a count estimate. Leading indicators are refreshed Uganda cumulative data, DRC date-complete Sunday increments, persistence of the DRC case deceleration, and whether the death increment follows the case direction after its lag. Other uncertainties are backfill, right truncation, few DRC weeks, sparse Uganda death dates, and the distinction between an endpoint regime and a transient event earlier in the horizon.

## Self-check

[`forecasts/turning_points/2026-09-22_full.csv`](/work/forecasts/turning_points/2026-09-22_full.csv) has the required header and **80 data rows**: 40 each for DRC and Uganda. The generation script verifies all probabilities are in `[0,1]`, exactly five events occur in each country × metric × horizon cell, `continued_trend + any_substantial_change = 1.00`, `any_substantial_change = plateau + peak_decline + reacceleration` within 0.01, correct anchor-to-horizon lead times, and no death change probability exceeds the matched case change probability. No cross-horizon monotonicity test is applied.
