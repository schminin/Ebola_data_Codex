# Turning-point forecast — 2026-09-15

## Scope, frame, and sources

This offline population-level forecast estimates the probability that the *reported* case or death curve has a different regime at each future Sunday endpoint than at its present anchor. It forecasts curve shape, not future counts, spillover, ascertainment, or clinical outcomes. The endpoint regimes are mutually exclusive and exhaustive: `continued_trend`, `reacceleration`, `plateau`, and `peak_decline`; `any_substantial_change` is the sum of the last three. A temporary turn that has reversed by the endpoint is classified as `plateau`. The endpoint probabilities are therefore not cumulative and are not constrained to rise across horizons.

Countries assessed are **DRC** and **Uganda**. DRC has ongoing reported transmission. Uganda is retained because the frozen source describes a contained chain in an end-of-outbreak process but does not formally close the country record. Germany and France are excluded: `data/spread-summaries/spread_summary.json` describes them as single imported/medically evacuated or recovered cases rather than local ongoing chains.

Sources read were:

- `data/processed/DRC_numerical_data_daily.csv` and its metadata, including the INSP fallback row for 12 September;
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and Uganda metadata;
- `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`, used only for high-level surveillance, transmission-status, response-coverage, and reporting context; and
- `reasoning/2026-09-08_turning-point-forecast.md` and `prior_forecasts/turning_points/2026-09-08.csv` as calibration context only. No prior forecast value was copied.

The newest INSP situation-report material is for reporting day **2026-09-12**, published 2026-09-13; the context history’s WHO weekly entries use Sunday endpoints. Thus the next four Sunday reporting week endings after the forecast date are 2026-09-20, 2026-09-27, 2026-10-04, and 2026-10-11. These correspond to DRC leads of 8, 15, 22, and 29 days; Uganda’s stale 2026-07-28 anchor gives leads of 54, 61, 68, and 75 days.

## Anchors and reported dynamics

### DRC

Anchor: **7,200 cumulative reported confirmed cases and 3,475 cumulative reported confirmed deaths on 2026-09-12**. This is the latest numerical row, whose values trace to the INSP fallback specified in `DRC_numerical_data_daily_metadata.json`. Only the confirmed case and death fields are used.

Cases are still growing, with a modest increase in the reported daily increment:

- 29 August–5 September: `6,604 / 6,041 = 1.0932`; mean increase `(6,604 − 6,041) / 7 = 80.4` cases/day.
- 5–12 September: `7,200 / 6,604 = 1.0902`; mean increase `(7,200 − 6,604) / 7 = 85.1` cases/day.
- Latest 10 days, 2–12 September: `7,200 / 6,342 = 1.1353`; `r = ln(1.1353) / 10 = 0.0127/day`; doubling-time proxy `0.693 / 0.0127 = 54.6 days`.
- Latest 14 days, 29 August–12 September: `7,200 / 6,041 = 1.1919`; `r14 = ln(1.1919) / 14 = 0.0125/day`; 14-day reporting-growth (Rt-style) proxy `exp(14 × 0.0125) = 1.19`.

The case curve is **growing with a modest latest acceleration in reported daily additions**, not a demonstrated plateau or peak.

Deaths are likewise still growing and their latest reported daily addition has increased:

- 29 August–5 September: `3,175 / 2,911 = 1.0907`; mean increase `(3,175 − 2,911) / 7 = 37.7` deaths/day.
- 5–12 September: `3,475 / 3,175 = 1.0945`; mean increase `(3,475 − 3,175) / 7 = 42.9` deaths/day.
- Latest 10 days, 2–12 September: `3,475 / 3,072 = 1.1312`; `r = ln(1.1312) / 10 = 0.0123/day`; doubling-time proxy `0.693 / 0.0123 = 56.2 days`.
- Latest 14 days, 29 August–12 September: `3,475 / 2,911 = 1.1937`; `r14 = ln(1.1937) / 14 = 0.0127/day`; reporting-growth proxy `exp(14 × 0.0127) = 1.19`.

Deaths are **growing and recently accelerating in reported additions**. The death probabilities still move more slowly than the corresponding case probabilities because reported deaths generally lag cases by about one to three weeks.

The spread summary records continuing active confirmed cases in multiple DRC health zones through 12 September, including repeated recent confirmations in North Kivu, Haut-Uélé, and Tshopo. High-level response summaries also record continuing response activity, which supports a plateau/decline path over the longer horizons, but incomplete contact follow-up and uneven response coverage support persistence or a further acceleration.

### Uganda

Anchor: **20 cumulative reported confirmed cases and 2 cumulative reported deaths on 2026-07-28**. The Uganda metadata identifies this as the frozen dashboard’s latest snapshot; its paired numerical snapshot gives the two deaths. The case series shows zero new cases from 22 June through 28 July and the final snapshot reports zero active contacts and zero current admissions. Qualitative history contains a differing total of 21 in some external summaries, but the specified frozen numerical series is used for the anchor and totals are not mixed.

- Cases, 14–28 July: `20 / 20 = 1.000`; `r = ln(1.000) / 14 = 0/day`; reporting-growth proxy `exp(14 × 0) = 1.00`; no doubling or halving time applies.
- Deaths, paired 17–28 July snapshots: `2 / 2 = 1.000`; `r = ln(1.000) / 11 = 0/day`; no doubling or halving time applies. A complete 14-day death series is unavailable.

Uganda is **quiescent/flat** on the reported anchor. In this state, a substantial change is primarily renewed sustained reported transmission (`reacceleration`), while the very small plateau/decline components retain endpoint-classification and reporting uncertainty. The long reporting staleness increases uncertainty but is not itself evidence of a new case signal.

## Confounders, probability balance, and indicators

For DRC, current nationwide growth, active geographic spread, incomplete contact follow-up, low point-of-entry/control reporting completeness in several provinces, and limited coverage of some infection-prevention activities place meaningful probability on continued growth or reacceleration. Ongoing high-level response activities, including community engagement, safe-burial activity, and infection-prevention support, place increasing probability on plateau or peak-then-decline at the longer endpoints. However, the apparent recent acceleration may partly be a surveillance artifact: cumulative confirmation and death additions can reflect delayed reporting, backlog clearance, revisions, variable alert entry, and right truncation. It is not treated as proof of a true transmission-rate change; incomplete death-alert documentation also makes a reported death turn particularly uncertain.

For Uganda, the long flat series and absence of active contacts/admissions favor continued quiescence. The reacceleration tail is retained because the chain is not formally closed in the frozen material and its numerical feed is stale; it is not a cross-border-spillover forecast. At every matched horizon, the death `any_substantial_change` probability is below the case probability to respect the reporting lag.

Leading indicators are reconciled DRC weekly increments, the persistence of newly reporting health zones, contact-follow-up and alert-reporting completeness, and whether death additions are subsequently backfilled. For Uganda they are an updated national numerical snapshot, any reported confirmed case, and a formal country-status update. The principal uncertainty is surveillance completeness and timing, especially the stale Uganda anchor and variable DRC provincial reporting.

## Endpoint probabilities

`any_substantial_change` probabilities are:

| Country / metric | +1 | +2 | +3 | +4 |
| --- | ---: | ---: | ---: | ---: |
| DRC cases | 0.36 | 0.42 | 0.47 | 0.50 |
| DRC deaths | 0.26 | 0.31 | 0.37 | 0.42 |
| Uganda cases | 0.08 | 0.10 | 0.12 | 0.14 |
| Uganda deaths | 0.04 | 0.05 | 0.06 | 0.08 |

For DRC, continued reported growth remains the largest single endpoint regime through +3; at +4 it is tied with all substantial changes combined, whose largest components are plateau and peak-decline. For Uganda, continued quiescence is the most likely endpoint throughout.

## Self-check

- The CSV has 80 data rows: 40 per country (2 metrics × 5 events × 4 horizons), with the required header.
- At every country/metric/horizon, `continued_trend + any_substantial_change = 1.00`, and `any_substantial_change = plateau + peak_decline + reacceleration`, to two decimal places.
- All probabilities are in `[0,1]`; they describe the net regime at each endpoint rather than the chance a change has occurred by then.
- Death change probabilities do not exceed matched case probabilities: DRC `0.26≤0.36`, `0.31≤0.42`, `0.37≤0.47`, `0.42≤0.50`; Uganda `0.04≤0.08`, `0.05≤0.10`, `0.06≤0.12`, `0.08≤0.14`.
