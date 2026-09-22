# Turning-point forecast — 2026-09-22

## Scope and interpretation

This is a non-actionable, population-level forecast of the probability that the **shape of the reported curve** changes at a future weekly endpoint. It forecasts a regime classification, not case or death counts, spillover probability, transmission risk, or under-ascertainment. Every `+k` value is the net regime at that Sunday endpoint relative to the anchor trajectory; it is not the probability that a change has happened at any point before then. Endpoint probabilities are therefore not required to be monotone.

The request explicitly names **DRC** and cross-border **Uganda**, and both are assessed. There is a scope/data-status discrepancy that matters for interpretation: the newest Uganda entry in `data/spread-summaries/spread_summary.json` (Africa CDC report date 7 August) says Uganda's Ministry of Health declared its episode over on 28 July. I retain Uganda because the task explicitly specifies it as the cross-border country; its forecast is consequently for a quiescent post-containment *reported* curve, where `reacceleration` means a newly sustained reported chain. This is not a forecast of an importation or of spillover. France, Germany, and other locations represented only by a recovered/imported or ended episode are excluded.

The frozen issue time is 2026-09-22T00:29:23Z and the forecast date is **2026-09-22**. The newest in-repository DRC situation-report history has report date 20 September for reporting day 19 September; the qualitative records also include WHO weekly reports with Sunday cut-offs. I therefore use the next four Sunday week-endings: 27 September, 4 October, 11 October, and 18 October.

## Sources and provenance

### Frozen repository data (all outbreak figures)

* DRC reported cumulative confirmed cases and deaths: `data/processed/DRC_numerical_data_daily.csv`, with provenance in `data/processed/DRC_numerical_data_daily_metadata.json`. The 19 September anchor is linked there to INSP SitRep 128, reporting day 19 September: [INSP report page](https://insp.cd/sitrep-n128-mvebdb-19-09-2026/) and [official PDF](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_128_19_09_2026.pdf). The metadata also identifies the source columns and their latest values. No web outbreak figure was substituted for the repository figure.
* Uganda: `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`. The last preserved dashboard snapshot is 28 July (20 confirmed cases, 2 deaths), with all recent retained case-series entries at zero.
* Qualitative status and confounders: `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, and `data/npi-summaries/npi_summary.json`, read through their newest report histories (including INSP reporting days through 19 September and summary report dates through 20 September). I used only high-level findings about ongoing geographic activity, response continuity, access, and reporting quality.
* `data/pharma-summaries/pharma_summary.json` was inspected for its report-status fields, but no content from it is used: it can mix operational clinical material outside this task's safety boundary.
* Prior calibration only, not copied: `reasoning/2026-09-15_turning-point-forecast-full.md` and `prior_forecasts/turning_points/2026-09-15_full.csv`. The newer DRC week has decelerated relative to that prior anchor, so the current DRC plateau/peak mass is higher; the old Uganda anchor remains an important freshness limitation.

### Method context (not outbreak counts)

The transparent calculations use observed cumulative increments only to describe reported growth, not to fit a transmission model. The [EpiNow2 overview](https://epiforecasts.io/EpiNow2/) (accessed 22 September 2026) describes growth rate, doubling time and time-varying reproduction-number outputs, while its [model-features documentation](https://epiforecasts.io/EpiNow2/articles/model_features.html) explains that recent observations are commonly incomplete because of reporting delay/right truncation and supports a secondary-observation model for deaths. That high-level methodological context is why a one-week drop is not taken as proof of a real peak and why the death-change probabilities remain below case-change probabilities at matching horizons.

The persistent formatter and validator is [`reasoning/code/turning_points_2026-09-22.py`](/work/reasoning/code/turning_points_2026-09-22.py). It writes no count forecast; it emits the labelled probability rows and validates bounds, identities, 40 rows per assessed country, and the death-versus-case constraint.

## Anchors and horizons

| Country | Metric | Anchor date | Anchor value | `+1`, `+2`, `+3`, `+4` lead days |
|---|---|---:|---:|---:|
| DRC | cases | 2026-09-19 | 7,672 cumulative confirmed | 8, 15, 22, 29 |
| DRC | deaths | 2026-09-19 | 3,699 cumulative confirmed | 8, 15, 22, 29 |
| Uganda | cases | 2026-07-28 | 20 cumulative confirmed | 61, 68, 75, 82 |
| Uganda | deaths | 2026-07-28 | 2 cumulative confirmed | 61, 68, 75, 82 |

The endpoints are, respectively, 2026-09-27, 2026-10-04, 2026-10-11, and 2026-10-18.

## Recent dynamics and arithmetic

### DRC cases

Comparable Saturday-to-Saturday reported additions were `5,514 − 4,945 = 569` (15–22 August), `6,041 − 5,514 = 527` (22–29 August), `6,604 − 6,041 = 563` (29 August–5 September), `7,200 − 6,604 = 596` (5–12 September), and `7,672 − 7,200 = 472` (12–19 September). The latest weekly increment is 20.8% below the preceding one (`472/596 = 0.792`), after three weeks in the 527–596 range. The reported case curve is therefore **still growing but decelerating**; the evidence is not yet a demonstrated plateau.

For transparency, treating cumulative reported totals as a descriptive growth proxy: over 7 days, `7,672/7,200 = 1.0656`, `r = ln(1.0656)/7 = 0.00907/day`, doubling-time proxy `ln(2)/r = 76.41 days`, and 14-day growth-based Rt proxy `exp(14r) = 1.135`. The corresponding 14-day quantities are `7,672/6,604 = 1.1617`, `r = 0.01071/day`, doubling `64.74 days`, proxy `1.162`; over 21 days they are `7,672/6,041 = 1.2700`, `r = 0.01138/day`, doubling `60.90 days`, proxy `1.173`. These are reported-growth diagnostics only, not biological Rt estimates.

### DRC deaths

Comparable reported additions were `2,642 − 2,325 = 317`, `2,911 − 2,642 = 269`, `3,175 − 2,911 = 264`, `3,475 − 3,175 = 300`, and `3,699 − 3,475 = 224` over the same consecutive weeks. The latest increment is 25.3% below the preceding one (`224/300 = 0.747`). Death reporting is **growing but decelerating**, consistent with the expected lagged response to the case curve, but it does not yet establish a sustained death decline.

The 7-day diagnostic is `3,699/3,475 = 1.0645`, `r = 0.00892/day`, doubling proxy `77.67 days`, and 14-day growth-based proxy `1.133`; the 14-day diagnostic is `3,699/3,175 = 1.1650`, `r = 0.01091/day`, doubling `63.53 days`, proxy `1.165`; the 21-day diagnostic is `3,699/2,911 = 1.2707`, `r = 0.01141/day`, doubling `60.76 days`, proxy `1.173`. The blank 16 September death entry is treated as missing, not as zero deaths.

### Uganda cases and deaths

The preserved Uganda case series records its last new confirmed case on 21 June and zero additions through its 28 July snapshot, leaving 20 cumulative confirmed cases. The numerical snapshot has 2 deaths, no active contacts, and no new cases in the retained late-July entries. The recent 7-day ratios are thus `20/20 = 1.00` for cases and `2/2 = 1.00` for deaths (`r = 0`); doubling/halving and 14-day proxies are not meaningful in a zero-addition interval.

Read: **quiescent/closed reported curve**. The 61–82-day-old anchor is stale relative to issue date. It is neither evidence of ongoing zero reporting nor a basis to manufacture newer figures. For the task-required Uganda rows, a changed curve is predominantly `reacceleration`, with a small residual probability assigned to a transient plateau or peak/decline classification rather than zeroing them out.

## Confounders and balance of forces

For DRC, the last comparable weekly drops pull probability toward a plateau or peak-then-decline. High-level response and community-engagement activities continue in the newest NPI/context records, which also supports an eventual downward turn. However, the spread summaries continue to record recent confirmations in multiple areas through 19 September, while the context summaries describe incomplete surveillance, access/security problems, and intermittent reporting in several affected provinces. Those forces can sustain growth and can make reported additions move because of reconciliation rather than a genuine transmission regime shift. Consequently the deceleration moves more probability to plateau/peak than it does to `peak_decline`, and retains interior reacceleration probability.

The leading DRC artifacts are right truncation in the newest reporting days, delayed/reconciled notifications, and death backfill; the missing 16 September death cumulative value is an explicit example of why daily differences must be handled cautiously. An apparent one-week dip is therefore more likely a reporting artifact than a confirmed peak unless it persists across comparable weekly snapshots and is corroborated by the lagged death series.

For Uganda, retained status records describe a closed episode with no active contacts, whereas the task retains it for cross-border assessment and DRC remains substantially active. The long interval since the last Uganda snapshot increases uncertainty about the *reported* curve; it does not support a near-certain zero probability. That is why reacceleration probability rises modestly with endpoint lead time, while death change stays lower because deaths would generally follow any change in reported cases. This is a classification uncertainty, not a spillover estimate.

## Endpoint probability vectors

Each vector is `(continued_trend, any_substantial_change, plateau, peak_decline, reacceleration)`, rounded to two decimals. Regimes are the net endpoint state compared with the anchor trend.

| Country | Metric | +1 (27 Sep) | +2 (4 Oct) | +3 (11 Oct) | +4 (18 Oct) |
|---|---|---|---|---|---|
| DRC | cases | (0.51, 0.49, 0.19, 0.17, 0.13) | (0.45, 0.55, 0.22, 0.20, 0.13) | (0.43, 0.57, 0.22, 0.23, 0.12) | (0.43, 0.57, 0.22, 0.24, 0.11) |
| DRC | deaths | (0.63, 0.37, 0.15, 0.13, 0.09) | (0.57, 0.43, 0.18, 0.16, 0.09) | (0.52, 0.48, 0.19, 0.20, 0.09) | (0.49, 0.51, 0.20, 0.23, 0.08) |
| Uganda | cases | (0.80, 0.20, 0.03, 0.02, 0.15) | (0.76, 0.24, 0.04, 0.02, 0.18) | (0.73, 0.27, 0.04, 0.02, 0.21) | (0.71, 0.29, 0.05, 0.02, 0.22) |
| Uganda | deaths | (0.90, 0.10, 0.02, 0.01, 0.07) | (0.87, 0.13, 0.02, 0.01, 0.10) | (0.85, 0.15, 0.03, 0.01, 0.11) | (0.83, 0.17, 0.03, 0.02, 0.12) |

The highest-probability endpoint classification is continued trend for DRC cases at +1, then peak/decline narrowly exceeds the individual alternative categories at +2 to +4; the aggregate probability of **any** substantial case-curve change is nevertheless 0.49, 0.55, 0.57, and 0.57. For DRC deaths, continued trend remains the most likely individual state at every horizon, with aggregate change probability 0.37, 0.43, 0.48, and 0.51. Uganda's most likely individual state is continued quiescence at every endpoint; its change mass is dominated by reacceleration because it starts near zero.

## Self-check and leading indicators

The validator writes 80 rows: 40 for each assessed country. At every country/metric/horizon it verifies `continued_trend + any_substantial_change = 1.00` and `any_substantial_change = plateau + peak_decline + reacceleration`, with every probability in `[0,1]`; it also verifies that each death `any_substantial_change` probability is no higher than the matching case probability. No monotonicity constraint is imposed, although the endpoint judgments here increase modestly with lead time.

For DRC, the most informative next observations are two or three comparable weekly additions, whether reported reductions persist after reconciliation, the lagged direction of deaths, and evidence of contraction or further expansion in active areas. For Uganda, a refreshed official surveillance snapshot and any confirmed renewal of reported cases are the key uncertainty reducers. These indicators would revise curve-shape classification; none of them is used here to project a count level.
