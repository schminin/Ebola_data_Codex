# Turning-point forecast — 2026-09-08

## Scope and frame

This counts-only, population-level forecast estimates the probability that the **reported curve shape** at each future Sunday differs substantially from its anchor trajectory. It forecasts a regime classification, not reported case or death levels, under-ascertainment, spillover, or response operations. The four mutually exclusive endpoint regimes are `continued_trend`, `plateau`, `peak_decline`, and `reacceleration`; `any_substantial_change` is the sum of the latter three. Each horizon is a point-in-time endpoint comparison with the anchor state: a temporary departure that has returned by the endpoint is represented as `plateau`, not counted as a cumulative event. Consequently, probabilities are not constrained to be monotone from +1 through +4.

Forecast date: 2026-09-08 UTC. Frozen issue time: `2026-09-08T00:39:10Z`. Frozen source commit: `79d81d2ebb870673624d6aebb4733bad9988cfda`. Task: `turning-points`; mode: online; setting: counts-only. The artifact is `forecasts/turning_points/2026-09-08_full.csv`; it was generated and checked by `tmp/turning_points_generate_2026-09-08.py`.

Included countries are DRC and Uganda, as specified in the task frame: Uganda has a contained-but-not-formally-closed chain and is retained. France is excluded because the task frame identifies it as a single imported/recovered case, not an ongoing transmission chain. No other country is represented by an active-country time series in this frozen counts-only input.

The DRC series establishes Sunday as the reporting-week ending (for example, dated observations exist on 2026-08-16, 08-23, and 08-30). The next four Sundays on or after the Tuesday forecast date are 2026-09-13, 09-20, 09-27, and 10-04.

| Country | Metric | Anchor (value; date) | +1 | +2 | +3 | +4 |
|---|---|---:|---:|---:|---:|---:|
| DRC | Cases | 6,604; 2026-09-05 | 8 days | 15 days | 22 days | 29 days |
| DRC | Deaths | 3,175; 2026-09-05 | 8 days | 15 days | 22 days | 29 days |
| Uganda | Cases | 20; 2026-07-28 | 47 days | 54 days | 61 days | 68 days |
| Uganda | Deaths | 2; 2026-07-28 | 47 days | 54 days | 61 days | 68 days |

## Evidence, sources, and approach

All current-outbreak values and all arithmetic below are from the frozen repository, read on 2026-09-08; no web current-outbreak figure was used.

* DRC cases and deaths: `data/processed/DRC_numerical_data_daily.csv`. Its metadata, `data/processed/DRC_numerical_data_daily_metadata.json`, identifies the upstream public series as the INRB-UMIE daily [confirmed-case CSV](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed-death CSV](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), both with frozen local latest date 2026-09-05. The links are provenance only.
* Uganda cases: `data/processed/uganda/numerical_data_uganda_cases.csv`; deaths: `data/processed/uganda/numerical_data_uganda_numerical_values.csv`. The frozen `data/processed/uganda/numerical_data_uganda_metadata.json` records both at 2026-07-28. It contains no upstream public URL, so these local frozen files are the traceable outbreak-data sources.
* Method context only, accessed 2026-09-08: Gostic et al., [Practical considerations for measuring the effective reproductive number, Rt](https://journals.plos.org/ploscompbiol/article?id=10.1371%2Fjournal.pcbi.1008409), published 2020-12-10. It cautions that observation delays, right truncation, incomplete observation, and smoothing can bias near-real-time trend interpretation. Its findings are used only to temper the endpoint interpretation, not to produce an Rt estimate.
* Reporting-context only, accessed 2026-09-08: WHO, [Alert and Response](https://www.who.int/emergencies/alert-and-response). The page notes that government situation-report counts can be retrospectively revised. This is used solely as a general reporting caveat; no values were taken from it.

I calculate an observed endpoint log-growth rate as `r = ln(C_t/C_0) / n`, with `n` elapsed days, and a descriptive doubling/halving time as `ln(2)/r` when finite. `exp(14r)` is shown only as a rough 14-day generation-time proxy, not a fitted Rt. Weekly increments use matched seven-day endpoints. The regime probabilities are calibrated elicited distributions informed by the direction and consistency of these reported increments, data quality, the endpoint definition, and the specified 1–3 week case-to-death lag. They are not count predictions.

## Recent dynamics and probability balance

### DRC cases

Matched Saturday cumulative values were 4,945 (2026-08-15), 5,514 (08-22), 6,041 (08-29), and 6,604 (09-05). Their weekly reported increments were 569, 527, and 563. The increment ratios were `527/569 = 0.93` and `563/527 = 1.07`: the latest increment rebounded modestly but has not shown a marked acceleration. Across 21 days, `r = ln(6604/4945)/21 = 0.01378/day`, giving a 50.3-day doubling time and proxy `exp(14r) = 1.21`; the final 14 and 7 days give `r = 0.01288/day` (53.8 days; 1.20) and `0.01273/day` (54.5 days; 1.20), respectively. The reported case curve is therefore growing and broadly steady, with mild proportional deceleration rather than a demonstrated turning point.

The high, persistent positive growth supports `continued_trend` in the near term and leaves a non-trivial re-acceleration tail because the most recent absolute weekly increment increased. The progressively lower proportional growth and slowing death curve support a rising longer-horizon plateau/peak probability, but are insufficient to assert a peak. Thus case `any_substantial_change` is 0.32, 0.42, 0.50, and 0.54 at +1 through +4; within it, endpoint plateau is most likely, followed by peak/decline at longer horizons.

### DRC deaths

The corresponding death values were 2,325, 2,642, 2,911, and 3,175, producing seven-day increments of 317, 269, and 264 and ratios `269/317 = 0.85` and `264/269 = 0.98`. Over 21 days, `r = ln(3175/2325)/21 = 0.01484/day` (46.7-day doubling time; proxy 1.23); it falls to `0.01313/day` over 14 days (52.8 days; 1.20) and `0.01240/day` over 7 days (55.9 days; 1.19). Reported deaths are still increasing, but their pace is more consistently decelerating than cases.

The case-to-death lag warrants more near-term mass on continued death growth despite the observed slowdown. A death plateau or peak/decline becomes more plausible later if the case curve slows, while an apparent late re-acceleration can also reflect delayed consolidation. The resulting death `any_substantial_change` probabilities are 0.25, 0.34, 0.43, and 0.48; each is no greater than the same-horizon case probability.

### Uganda cases

The case anchor is 20 on 2026-07-28. Complete Sunday observations on 2026-07-12, 07-19, and 07-26 were all 20; the last non-zero new case in the frozen series is dated 2026-06-21. The available 14-day comparison from 2026-07-14 through 07-28 is `20/20`, so `r = 0.00000/day`, the doubling/halving time is not finite, and the simple proxy is 1.00. The reported curve is quiescent/flat; `continued_trend` here means continued zero reported incidence, and a substantive net change is chiefly `reacceleration`.

The extended observed zero run favours continued quiescence. In the opposite direction, the dated data are 42 days old at issue and can neither confirm ongoing quiescence nor separate later delayed notification from renewed transmission. This produces modest, predominantly re-acceleration, case-change probabilities of 0.16, 0.18, 0.20, and 0.18. The low plateau/peak components preserve ambiguity about reporting/reclassification without claiming that a zero-incidence cumulative curve is actively peaking.

### Uganda deaths

Deaths are 2 in every available dated snapshot (2026-07-17, 07-20, 07-21, and 07-28). Over the available 11-day comparison, `2/2` gives `r = 0.00000/day`, no finite doubling/halving time, and proxy 1.00. Continued zero reported new deaths remains the central read. Sparse snapshots and the stale endpoint leave a small delayed-report/re-acceleration component, but the lag constraint holds death `any_substantial_change` below cases: 0.09, 0.12, 0.14, and 0.12.

## Reporting artifacts, leading indicators, and uncertainty

The DRC primary cumulative path is monotone through 2026-09-05, so there is no direct data evidence of a numerical reversal. However, the latest week ends three days before issue time and the small difference between the latest two weekly increments can readily reflect reporting timing or later reconciliation. It should not be read as a confirmed re-acceleration or as a peak; an apparent near-term turn based on this incomplete endpoint would likely be a reporting artifact.

Uganda's principal uncertainty is the stale dated snapshot, rather than a visible inflection. The flat frozen curve may represent genuine quiescence, delayed reporting, or a lack of refresh. That uncertainty is expressed as a modest `reacceleration` probability, not as an estimate of hidden case or death numbers.

The leading indicators are: a refreshed, date-complete DRC weekly cumulative series; persistence versus reversal of the current DRC case growth rate; whether the slower death increments continue after the expected lag; and a newly dated Uganda surveillance update. Key uncertainties are DRC right truncation and retrospective reconciliation, the short and mixed case-increment pattern, the death reporting lag, Uganda's 42-day data gap at issuance, and the fact that every probability is an endpoint state rather than the probability that a transient event happened at any earlier time.

## Self-check

`tmp/turning_points_generate_2026-09-08.py` wrote 80 rows, 40 for each country, with the exact required header and the required country, metric, event, horizon, and date labels. For every country × metric × horizon it asserts probabilities are in [0,1], all five event rows exist, `continued_trend + any_substantial_change = 1.00`, and `any_substantial_change = plateau + peak_decline + reacceleration` within 0.01. It also asserts the death-change probability is no higher than the corresponding case-change probability. No cross-horizon monotonicity assertion is applied.
