# Turning-point forecast — 2026-08-12

## Scope and interpretation

This is an offline, population-level forecast of the probability that the reported curve's shape changes at each weekly endpoint. It forecasts regimes, not case or death levels. Each horizon is a point-in-time comparison with the 2026-08-10 anchor; probabilities are not cumulative across horizons.

The only country included is the Democratic Republic of the Congo (DRC), which remains active in the repository's spread summary. Uganda is excluded from the forecast rows because the latest repository context and spread summaries state that its Ministry of Health declared the outbreak over on 2026-07-28; its series is retained only as a historical closed-outbreak record. Germany and France are also excluded: the repository describes a single imported/recovered or medically evacuated case without ongoing local transmission. A contained chain would have been included if it were not formally closed.

## Sources read

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`: DRC cumulative confirmed case and death series and the latest available date/value.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`: Uganda's historical series and data cut-off used for the exclusion check.
- `data/context-summaries/context_summary.json`: latest context and surveillance-quality summaries, including the 2026-08-02 WHO weekly report, later INSP reports, and the 2026-08-09 Africa CDC brief.
- `data/spread-summaries/spread_summary.json`: active DRC spread records and the formal end status for Uganda.
- `data/npi-summaries/npi_summary.json`: high-level response measures relevant to the balance of forces, including the temporary movement restriction on the Niania–Wamba axis.
- `data/pharma-summaries/pharma_summary.json`: high-level response-capacity context only; operational biological and clinical details were not used.
- `prior_forecasts/turning_points/2026-08-03.csv`: prior forecast used only for calibration comparison, not copied.

The newest situation-report dates in the context summary include Sunday 2026-08-02 for the WHO weekly report and subsequent daily reports. Consistent with the prior forecast's Sunday cadence, the next reporting week-endings after the 2026-08-12 forecast date are 2026-08-16, 2026-08-23, 2026-08-30, and 2026-09-06.

## Anchors and arithmetic

### DRC

Anchor: 4,449 cumulative confirmed cases and 2,061 cumulative confirmed deaths on 2026-08-10, from `data/processed/DRC_numerical_data_daily.csv`.

The cumulative series shows a clear reporting discontinuity: cases fall from 4,120 on 2026-08-06 to 3,636 on 2026-08-07, and deaths fall from 1,801 on 2026-08-05 to 1,551 on 2026-08-07, followed by jumps to 4,209 cases and 1,916 deaths on 2026-08-08. Cumulative recoveries also fall from 810 on 2026-08-06 to 470 on 2026-08-07. These decreases are not plausible epidemic declines in cumulative series, so the 2026-08-07 row is treated as a reporting/backfill artifact, not as a turning point. The latest 2026-08-10 row is retained as the anchor, while multi-day ratios are used for the trend read.

Cases, with arithmetic shown from the repository values:

- 2026-07-20→2026-07-27: `3360/2473 = 1.358`, so `r = ln(1.358)/7 ≈ 0.0437/day`; doubling proxy `ln(2)/r ≈ 15.9 days`.
- 2026-07-27→2026-08-03: `3874/3360 = 1.153`, so `r = ln(1.153)/7 ≈ 0.0203/day`; doubling proxy ≈ `34.1 days`.
- 2026-08-03→2026-08-10: `4449/3874 = 1.148`, so `r = ln(1.148)/7 ≈ 0.0198/day`; doubling proxy ≈ `35.0 days`.
- As a check that avoids the discontinuity window, 2026-07-30→2026-08-05 is `4053/3605 = 1.124` over 6 days, giving `r ≈ 0.0195/day` and a doubling proxy ≈ `35.5 days`.
- A 14-day-generation-time growth proxy is `exp(14 × 0.0200) ≈ 1.32`. This is an incidence-reporting growth proxy, not a directly estimated transmission Rt.

Read: cases are still growing, but the late-July acceleration has decelerated to a fairly steady growth regime. The salient possible change is therefore a plateau or peak/decline, while a reacceleration remains plausible because the spread summaries report newly affected DRC health zones and the context summaries report weak alert escalation, incomplete contact listing, and intermittent surveillance in Tshopo.

Deaths, with arithmetic shown from the repository values:

- 2026-07-20→2026-07-27: `1487/999 = 1.489`, so `r = ln(1.489)/7 ≈ 0.0568/day`; doubling proxy ≈ `12.2 days`.
- 2026-07-27→2026-08-03: `1751/1487 = 1.178`, so `r = ln(1.178)/7 ≈ 0.0234/day`; doubling proxy ≈ `29.6 days`.
- 2026-08-03→2026-08-10: `2061/1751 = 1.177`, so `r = ln(1.177)/7 ≈ 0.0233/day`; doubling proxy ≈ `29.7 days`.
- A pre-discontinuity check, 2026-07-30→2026-08-05, is `1850/1587 = 1.166` over 6 days, giving `r ≈ 0.0256/day` and a doubling proxy ≈ `27.1 days`.
- A 14-day-generation-time growth proxy is `exp(14 × 0.0233) ≈ 1.39`, again only a reporting-growth proxy.

Read: reported deaths are growing and lag the case curve by roughly the requested 1–3 weeks in interpretation, but the apparent rate is also affected by death backfill. Deaths therefore have a lower probability of a regime change than cases at every same-date horizon.

## Confounders and directional balance

The 2026-08-07 negative cumulative revisions and 2026-08-08 rebound are the leading reporting artifact; they are not interpreted as a true peak or decline. The context summary also reports that Tshopo alert investigation, contact follow-up, laboratory reporting, and points-of-control reporting are intermittent, and Africa CDC identifies weak alert escalation, incomplete contact listing, and supply gaps as operational risks. Those factors can create both delayed case/death ascertainment and subsequent backlog release. Death backfill and the missing 2026-08-06 death value further weaken short-window death-shape inference.

Upward forces are continued transmission across the established DRC footprint, new affected zones in Tshopo and Haut-Uélé on 2026-08-05, mobility along the Niania axis, and incomplete surveillance that could reveal additional cases later. Downward forces are the observed slowing of cumulative growth after the late-July surge, high-level community outreach, added response capacity, and the temporary movement restriction and quarantine arrangement on the Niania–Wamba axis. The balance supports continued trend as the modal endpoint regime, with a widening plateau/peak-decline share at later endpoints and a persistent but smaller reacceleration tail.

## Probability assignment

For cases, the probabilities of `any_substantial_change` are 0.34, 0.42, 0.49, and 0.55 at +1 through +4. For deaths they are 0.28, 0.35, 0.41, and 0.47. At each endpoint, the complement is `continued_trend`; the aggregate is split among plateau, peak_decline, and reacceleration according to the balance above. Because these are endpoint snapshots, the sequence is not a claim that a change must accumulate monotonically.

The CSV contains one DRC country × metric × event × horizon row for 40 rows total. All probabilities are interior, rounded to two decimals, and the death aggregate change probability is below the corresponding case probability at every horizon.

## Leading indicators and key uncertainties

Leading indicators are consecutive weekly cumulative case increments after excluding the 2026-08-07 revision, confirmation activity in newly affected zones, the return of Tshopo alert/laboratory completeness, and whether death increments settle into a lagged plateau rather than a backfill-driven jump. Key uncertainties are the unresolved 2026-08-07/08 reporting reconciliation, right truncation in the latest reports, incomplete surveillance in Tshopo and Haut-Uélé, geographic expansion, and the unknown extent to which reported cumulative growth reflects ascertainment rather than transmission.
