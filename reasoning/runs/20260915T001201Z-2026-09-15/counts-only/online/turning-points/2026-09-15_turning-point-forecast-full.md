# Turning-point forecast — 2026-09-15

## Scope and frame

This counts-only, population-level artifact estimates the probability that the **reported curve shape** at each future Sunday differs substantially from its country/metric anchor. It forecasts an endpoint regime, not case or death levels, under-ascertainment, spillover, or operational response outcomes. The mutually exclusive endpoint regimes are `continued_trend`, `plateau`, `peak_decline`, and `reacceleration`; `any_substantial_change` is the sum of the latter three. Each horizon is a point-in-time comparison with the anchor, so probabilities are not required to be monotone across horizons.

- Forecast date: **2026-09-15 UTC**.
- Frozen issue time: `2026-09-15T00:49:06Z`.
- Frozen source commit: `5f29e89228320ed3229b0a017fb1fe86389ee8e5`.
- Task: `turning-points`; execution mode: online; data setting: counts-only.
- Generation/inspection script: [`tmp/turning_points_generate_2026-09-15.py`](/work/tmp/turning_points_generate_2026-09-15.py).

The included affected countries are **DRC** and **Uganda**. Uganda is retained because the task frame treats its contained-but-not-formally-closed chain as affected. Single imported/recovered cases and countries without ongoing transmission are excluded; in particular, the prior frame’s single imported/recovered-country entry is not forecast as a transmission chain. No other country is represented in the included active-country series.

The reporting week-ending convention is Sunday, verified from the DRC series’ Sunday-dated observations. Because the forecast date is Tuesday, the next four Sunday endpoints are:

| Horizon | Horizon date | DRC days from anchor | Uganda days from anchor |
|---|---|---:|---:|
| +1 | 2026-09-20 | 8 | 54 |
| +2 | 2026-09-27 | 15 | 61 |
| +3 | 2026-10-04 | 22 | 68 |
| +4 | 2026-10-11 | 29 | 75 |

## Data and sources

All current-outbreak values and arithmetic are from the frozen repository; I did not use web sources for current outbreak counts.

- DRC cases and deaths: [`data/processed/DRC_numerical_data_daily.csv`](/work/data/processed/DRC_numerical_data_daily.csv:108), including the latest row at line 115. Its metadata [`data/processed/DRC_numerical_data_daily_metadata.json`](/work/data/processed/DRC_numerical_data_daily_metadata.json:98) records the 2026-09-12 INSP fallback and links to the official [INSP situation-report PDF](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_121_12_09_2026.pdf). The same metadata records the upstream INRB-UMIE [case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv) as provenance for the local series.
- Uganda cases: [`data/processed/uganda/numerical_data_uganda_cases.csv`](/work/data/processed/uganda/numerical_data_uganda_cases.csv:67). Uganda deaths: [`data/processed/uganda/numerical_data_uganda_numerical_values.csv`](/work/data/processed/uganda/numerical_data_uganda_numerical_values.csv:5). The frozen Uganda metadata [`data/processed/uganda/numerical_data_uganda_metadata.json`](/work/data/processed/uganda/numerical_data_uganda_metadata.json:2) gives the dashboard-as-of date as 2026-07-28 and does not provide an upstream public URL; these local frozen files are therefore the traceable numeric sources.
- Method context only, accessed 2026-09-15: Gostic et al., [“Practical considerations for measuring the effective reproductive number, Rt”](https://journals.plos.org/ploscompbiol/article?id=10.1371%2Fjournal.pcbi.1008409), published 2020-12-10. The paper highlights near-real-time difficulty from observation delays and reconstructing infection timing. I use that only to temper interpretation of the reported series; this is not a fitted Rt analysis.

No operational biological or clinical material was used.

## Calculation convention

For a cumulative series, I calculate the observed endpoint log-growth rate as:

`r = ln(value at anchor / value at comparison date) / elapsed days`.

When finite, the descriptive doubling/halving time is `ln(2)/r`, and `exp(14r)` is reported as a rough 14-day generation-time growth proxy, not as a fitted Rt. Weekly increments use matched Sunday endpoints where available; the final DRC 7-day comparison uses the latest Saturday anchor because the frozen series ends on Saturday. The probability distributions are calibrated endpoint judgments informed by the direction/consistency of increments, right-truncation and reporting uncertainty, the stale Uganda snapshot, and the specified case-to-death lag of roughly 1–3 weeks.

## Evidence and current read

### DRC cases

Anchor: **7,200 reported cumulative confirmed cases on 2026-09-12**. Sunday cumulative points were 5,021 (2026-08-16), 5,584 (08-23), 6,100 (08-30), and 6,686 (09-06), giving weekly increments **563, 516, and 586**. The increment ratios were `516/563 = 0.92` and `586/516 = 1.14`. The final seven-day Saturday-aligned increment was `7200 - 6604 = 596`, and `596/563 = 1.06` against the preceding 7-day increment.

The arithmetic from the generator script is:

- 2026-09-05 → 09-12: `6604 → 7200`, ratio `1.0902`, `r = 0.01234/day`, doubling time `56.2 days`, 14-day proxy `1.189`.
- 2026-08-29 → 09-12: `6041 → 7200`, ratio `1.1919`, `r = 0.01254/day`, doubling time `55.3 days`, proxy `1.192`.
- 2026-08-22 → 09-12: `5514 → 7200`, ratio `1.3058`, `r = 0.01270/day`, doubling time `54.6 days`, proxy `1.195`.
- 2026-08-15 → 09-12: `4945 → 7200`, ratio `1.4560`, `r = 0.01342/day`, doubling time `51.7 days`, proxy `1.207`.

The case curve is still increasing. Absolute weekly increments are broadly stable, while the shorter-window proportional growth is a little lower than the 28-day rate; the best read is **steady growth with mild proportional deceleration**, plus a small late increment rebound. That rebound is not large or persistent enough to call a marked re-acceleration.

### DRC deaths

Anchor: **3,475 reported cumulative confirmed deaths on 2026-09-12**. Sunday cumulative points were 2,378 (2026-08-16), 2,680 (08-23), 2,950 (08-30), and 3,226 (09-06), giving weekly increments **302, 270, and 276**. The increment ratios were `270/302 = 0.89` and `276/270 = 1.02`. The final seven-day Saturday-aligned increment was `3475 - 3175 = 300`, or `300/276 = 1.09` versus the preceding Sunday-aligned increment.

The arithmetic from the generator script is:

- 2026-09-05 → 09-12: `3175 → 3475`, ratio `1.0945`, `r = 0.01290/day`, doubling time `53.7 days`, 14-day proxy `1.198`.
- 2026-08-29 → 09-12: `2911 → 3475`, ratio `1.1937`, `r = 0.01265/day`, doubling time `54.8 days`, proxy `1.194`.
- 2026-08-22 → 09-12: `2642 → 3475`, ratio `1.3153`, `r = 0.01305/day`, doubling time `53.1 days`, proxy `1.200`.
- 2026-08-15 → 09-12: `2325 → 3475`, ratio `1.4946`, `r = 0.01435/day`, doubling time `48.3 days`, proxy `1.223`.

Deaths are still increasing, with a prior deceleration followed by a latest-week rebound. The death read is **steady growth / possible mild deceleration**, with more uncertainty from reporting delay and backfill. The case-to-death lag makes a same-horizon death turn less likely than a case turn.

### Uganda cases

Anchor: **20 reported cumulative confirmed cases on 2026-07-28**. The frozen case series has no positive `new_confirmed_cases` after the single case dated 2026-06-21; cumulative cases remain 20 through the final dated observation. From 2026-07-13 to 2026-07-28, `20 → 20`, ratio `1.0000`, `r = 0.00000/day`; doubling/halving time is not finite and the 14-day proxy is `1.000`.

The reported curve is **quiescent/flat**, but the anchor is 49 days before the forecast date and 54 days before +1. `continued_trend` therefore means continued zero reported incidence. A substantial change is chiefly `reacceleration`; the small plateau/peak components preserve endpoint ambiguity without implying a count forecast.

### Uganda deaths

Anchor: **2 reported cumulative deaths on 2026-07-28**. The only dated death snapshots are 2 on 2026-07-17, 07-20, 07-21, and 07-28. From 2026-07-17 to 07-28, `2 → 2`, ratio `1.0000`, `r = 0.00000/day`; doubling/halving time is not finite and the 14-day proxy is `1.000`.

The reported death curve is **flat/quiescent**, with the same stale-snapshot limitation. Death reacceleration remains possible but is assigned less probability than case reacceleration at each same-horizon endpoint.

## Probability balance

The following are the endpoint distributions used in the CSV. `continued_trend = 1 - any_substantial_change`; each row’s `any_substantial_change` equals the sum of plateau, peak/decline, and reacceleration. Values are rounded to two decimals in the CSV.

| Country | Metric | Horizon | Continued | Any change | Plateau | Peak/decline | Reacceleration |
|---|---|---:|---:|---:|---:|---:|---:|
| DRC | cases | +1 / +2 / +3 / +4 | 0.71 / 0.65 / 0.58 / 0.52 | 0.29 / 0.35 / 0.42 / 0.48 | 0.12 / 0.15 / 0.20 / 0.23 | 0.05 / 0.07 / 0.10 / 0.15 | 0.12 / 0.13 / 0.12 / 0.10 |
| DRC | deaths | +1 / +2 / +3 / +4 | 0.77 / 0.71 / 0.65 / 0.58 | 0.23 / 0.29 / 0.35 / 0.42 | 0.10 / 0.13 / 0.17 / 0.20 | 0.04 / 0.06 / 0.09 / 0.14 | 0.09 / 0.10 / 0.09 / 0.08 |
| Uganda | cases | +1 / +2 / +3 / +4 | 0.82 / 0.78 / 0.75 / 0.78 | 0.18 / 0.22 / 0.25 / 0.22 | 0.03 / 0.04 / 0.05 / 0.04 | 0.02 / 0.02 / 0.03 / 0.03 | 0.13 / 0.16 / 0.17 / 0.15 |
| Uganda | deaths | +1 / +2 / +3 / +4 | 0.91 / 0.88 / 0.86 / 0.88 | 0.09 / 0.12 / 0.14 / 0.12 | 0.02 / 0.03 / 0.04 / 0.03 | 0.01 / 0.02 / 0.02 / 0.02 | 0.06 / 0.07 / 0.08 / 0.07 |

For DRC, the upward force is continuing positive growth and the latest modest increment rebound; downward/turning forces are stable absolute increments, lower short-window proportional growth than the longer-window baseline, and the possibility that late reports are consolidated. This keeps continued growth as the modal case and death regime at +1, while increasing plateau/peak probability at longer endpoints. For Uganda, the strong upward force is only the possibility that a stale flat snapshot misses renewed transmission; the observed zero/flat run is the dominant downward force, so continued quiescence remains modal. The death distributions are no higher than the corresponding case-change distributions at every horizon.

## Reporting artifacts, leading indicators, and uncertainties

The DRC cumulative series is monotone through 2026-09-12; there is no direct numerical evidence of a peak or decline. The latest partial-week increment rebound (cases 596 after 563; deaths 300 after 276) could reflect reporting timing or retrospective consolidation, so an apparent near-term turn based only on it should be treated as a likely reporting artifact until it persists across date-complete Sunday endpoints. Right truncation at the DRC anchor also limits interpretation of +1.

Uganda’s primary confounder is the stale 2026-07-28 endpoint. The flat curve may reflect genuine quiescence, delayed reporting, or an unrefreshed dashboard; I express this as a modest reacceleration tail, not as an estimate of hidden cases or deaths. Sparse Uganda death snapshots further limit the death-shape read.

Leading indicators are a refreshed Uganda surveillance snapshot; date-complete DRC Sunday increments; persistence or reversal of DRC case growth; whether the latest DRC death increment remains elevated after the case-to-death lag; and whether any apparent change survives later reporting reconciliation. Key uncertainties are right truncation, backfill/reporting delay, the short DRC increment sequence, the stale Uganda data, and the distinction between endpoint regime probability and the probability that a transient turn occurred at any earlier time.

## Self-check

The generated [`forecasts/turning_points/2026-09-15_full.csv`](/work/forecasts/turning_points/2026-09-15_full.csv) has the exact required header and 80 data rows: 40 for DRC and 40 for Uganda. A separate validation pass checks that every country × metric × horizon has all five events, all probabilities are in `[0,1]`, `continued_trend + any_substantial_change = 1.00`, `any_substantial_change = plateau + peak_decline + reacceleration` within 0.01, the death change probability is no higher than the same-horizon case change probability, and all `days_from_anchor` values match the recorded horizon dates. No cross-horizon monotonicity is imposed.
