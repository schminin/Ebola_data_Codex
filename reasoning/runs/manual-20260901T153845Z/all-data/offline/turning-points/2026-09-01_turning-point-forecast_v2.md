# Turning-point forecast — 1 September 2026

## Scope and frame

This offline, population-level artifact estimates the probability that the *reported* cases or deaths curve has a different regime at each weekly endpoint than at its country/metric anchor. It forecasts curve shape, not counts, burden, spillover, reporting completeness, or under-ascertainment. The forecast date is `2026-09-01`; the shared issue time is `2026-09-01T16:01:42Z`; the frozen source commit is `db1d6c81512cfb49f3f95bc5558c64430c33bd41`.

The newest DRC situation-report history is the report published 31 August 2026 for the reporting day 30 August 2026. That reporting day is Sunday, consistent with the Sunday endpoint convention in the situation-report history. The four endpoint snapshots are 6, 13, 20 and 27 September 2026. Each is a point-in-time comparison with the anchor, not a cumulative probability that a change has emerged; a rise that returns near the anchor is `plateau` under the requested net-change rule.

Countries assessed are DRC and Uganda. DRC is active: the current spread summary retains active health-zone records, including Ganga with a most recent confirmed case on 30 August. Uganda is included because the task explicitly scopes the cross-border assessment to Uganda, but its high-level summary reports the national chain declared over on 28 July; it is therefore treated as a contained/ended, quiescent surveillance chain rather than ongoing national growth. France and Germany are excluded as single imported or medically evacuated cases without an ongoing national transmission chain. Recovered or isolated single cases are not counted as affected-country transmission.

## Sources read and safe-use filter

Numerical sources read were `data/processed/DRC_numerical_data_daily.csv`, its metadata JSON, `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and the Uganda metadata JSON. Qualitative sources read were `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, `data/pharma-summaries/pharma_summary.json`, and the high-level findings in `data/web_research/acceptance_summary.json`, `effectiveness_summary.json`, `flexible_summary.json`, and `other_findings_summary.json`. Mobility sources read were `data/processed/README_bdbv2026_mobility_data.md`, the cross-border README/metadata, and `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv`.

The seven mapped cross-border points of entry sum to `4,357` mean daily passengers and `30,500` mean weekly passengers in the static file. This is an unevenly observed background-connectivity measure, not a time-varying forcing series; it is used only to retain a nonzero cross-border reacceleration tail. The prior companion `reasoning/2026-09-01_turning-point-forecast.md` and prior CSV were read only for calibration context. They were not copied; the current anchor is updated to the latest current numerical row. Only surveillance, transmission context, response capacity, mobility, and high-level intervention findings were used. Protocol-like biological or clinical material was not used.

## Anchors, timing, and dynamics

### DRC

The DRC metadata identifies 30 August 2026 as the latest date for both target series, with 6,100 cumulative confirmed cases and 2,950 cumulative confirmed deaths. The 30 August row matches those values. The metadata says the latest report required a fallback because several non-target columns were absent; the cases and deaths values themselves are present. I therefore use `anchor_date=2026-08-30`, with anchor values of **6,100 reported cases** and **2,950 reported deaths**.

Case arithmetic from the current daily file:

- 9–16 August: `5,021 - 4,381 = 640` over 7 days, or `640 / 7 = 91.4/day`;
- 16–23 August: `5,584 - 5,021 = 563` over 7 days, or `563 / 7 = 80.4/day`;
- 23–30 August: `6,100 - 5,584 = 516` over 7 days, or `516 / 7 = 73.7/day`;
- latest/prior normalized addition ratio: `73.7 / 80.4 = 0.92`; prior-to-latest-week ratio: `80.4 / 91.4 = 0.88`;
- 14-day ratio: `6,100 / 5,021 = 1.215`;
- `r = ln(1.215) / 14 ≈ 0.0139/day`;
- doubling-time proxy: `ln(2) / 0.0139 ≈ 49.9 days`;
- 14-day-generation-time proxy: `exp(0.0139 × 14) ≈ 1.215`.

The case curve is **still increasing but decelerating**, not yet a confirmed plateau. The spread summary retains active zones and the latest current record includes a recent Ganga case. Response summaries document ongoing geographic extension, incomplete/uneven contact follow-up, access and security interruptions, strained treatment capacity, and incomplete infection-prevention implementation. NPI/pharma summaries document rings, decontamination, safe-burial work, sensitization, vaccination and supplies. The balance makes plateau the leading change regime while retaining continued-trend and reacceleration mass.

Death arithmetic:

- 9–16 August: `2,378 - 2,011 = 367` over 7 days, or `367 / 7 = 52.4/day`;
- 16–23 August: `2,680 - 2,378 = 302` over 7 days, or `302 / 7 = 43.1/day`;
- 23–30 August: `2,950 - 2,680 = 270` over 7 days, or `270 / 7 = 38.6/day`;
- latest/prior normalized addition ratio: `38.6 / 43.1 = 0.89`; prior-to-latest-week ratio: `43.1 / 52.4 = 0.82`;
- 14-day ratio: `2,950 / 2,378 = 1.241`;
- `r = ln(1.241) / 14 ≈ 0.0154/day`;
- doubling-time proxy: `ln(2) / 0.0154 ≈ 45.0 days`;
- 14-day-generation-time proxy: `exp(0.0154 × 14) ≈ 1.241`.

Deaths are **increasing but decelerating, with a reporting lag relative to cases**. Death backfill/revision risk is high; the target values are present, but the latest row's fallback and uneven surveillance warrant caution. DRC death `any_substantial_change` probabilities are therefore below matched case probabilities at every horizon.

DRC endpoint timing is: `+1=2026-09-06` (7 days from anchor), `+2=2026-09-13` (14 days), `+3=2026-09-20` (21 days), and `+4=2026-09-27` (28 days).

### Uganda

The Uganda metadata gives a series end of 28 July 2026 and latest cumulative confirmed cases of 20. The latest numerical-values snapshot gives 20 cumulative confirmed cases, 2 cumulative deaths, 0 active contacts under follow-up, 821 contacts completed 21-day follow-up, and 18 recoveries. I use `anchor_date=2026-07-28`, with anchor values of **20 reported cases** and **2 reported deaths**.

Case arithmetic:

- 14–28 July: `20 - 20 = 0` new reported cases over 14 days;
- ratio `20 / 20 = 1.00`;
- `r = ln(1.00) / 14 = 0/day`;
- doubling time is undefined/infinite for a flat series;
- 14-day-generation-time proxy: `exp(0 × 14) = 1.00`.

Death arithmetic from the available snapshot dates:

- 17–28 July: `2 - 2 = 0` reported deaths over 11 days;
- ratio `2 / 2 = 1.00`;
- `r = ln(1.00) / 11 = 0/day`;
- doubling time is undefined/infinite;
- 14-day-generation-time proxy: `exp(0 × 14) = 1.00`.

Uganda is **quiescent/flat**, not a growing epidemic. The effectiveness summary records the 28 July national end declaration, while the numerical file has no subsequent observations. Continuing DRC transmission and static border connectivity justify a small reacceleration tail; they do not demonstrate Uganda reacceleration. At a near-zero baseline, `reacceleration` is the only substantively meaningful upward-change regime, while small interior tails are retained for the other endpoint classifications. Death-change probabilities are below case-change probabilities.

Uganda endpoint timing is: `+1=2026-09-06` (40 days from anchor), `+2=2026-09-13` (47 days), `+3=2026-09-20` (54 days), and `+4=2026-09-27` (61 days).

## Confounders and probability balance

The main DRC confounders are right-edge reconciliation, uneven case/death backfill, incomplete surveillance in affected provinces, and changing detection as the response expands geographically. The latest row is authoritative for the target series but required a fallback for other fields, so it is not proof of a biological turn. Historical summaries also document backlog clearance and conflicting contact-follow-up denominators; either can mimic a curve change. The 9–30 August monotone block is used as a directional signal, not as a clean latent-incidence series.

Upward/reacceleration forces in DRC are positive growth proxies, new cases in several active zones, treatment-capacity strain (the context summary's latest North Kivu figure is 282 patients for 220 beds), incomplete contact and point-of-entry reporting, access/security disruptions, community resistance, and cross-border connectivity. Downward forces are case-linked rings, decontamination, safe and dignified burial, sensitization, vaccination/supply activity, and response build-up. Declining weekly additions raise plateau probability; active geographic extension and operational gaps preserve continued-trend/reacceleration mass. Clear peak-decline is less likely than plateau because growth remains positive at the anchor and sustained negative additions are not yet observed.

For Uganda, zero additions, no active contacts, completed follow-up, recoveries and the end declaration support continued quiescence. The upward force is uncertainty from the stale last observation plus ongoing DRC transmission; it is not evidence of a new Ugandan wave.

## Probability assignment

Vectors are ordered `(continued_trend, any_substantial_change, plateau, peak_decline, reacceleration)` for `+1` through `+4`. They are the values in `forecasts/turning_points/2026-09-01.csv`; each is a net endpoint comparison with the anchor and no monotonicity is imposed.

| country | metric | +1 | +2 | +3 | +4 |
|---|---|---|---|---|---|
| DRC | cases | (0.69, 0.31, 0.14, 0.07, 0.10) | (0.62, 0.38, 0.18, 0.10, 0.10) | (0.57, 0.43, 0.20, 0.12, 0.11) | (0.55, 0.45, 0.21, 0.14, 0.10) |
| DRC | deaths | (0.77, 0.23, 0.10, 0.05, 0.08) | (0.71, 0.29, 0.13, 0.07, 0.09) | (0.65, 0.35, 0.16, 0.09, 0.10) | (0.61, 0.39, 0.18, 0.11, 0.10) |
| Uganda | cases | (0.88, 0.12, 0.02, 0.01, 0.09) | (0.85, 0.15, 0.02, 0.01, 0.12) | (0.82, 0.18, 0.03, 0.01, 0.14) | (0.80, 0.20, 0.03, 0.02, 0.15) |
| Uganda | deaths | (0.93, 0.07, 0.01, 0.01, 0.05) | (0.91, 0.09, 0.01, 0.01, 0.07) | (0.89, 0.11, 0.02, 0.01, 0.08) | (0.87, 0.13, 0.02, 0.02, 0.09) |

## Leading indicators and key uncertainties

- A revision-stable DRC weekly addition series after late-August reconciliation.
- Whether recent DRC active zones continue adding cases after reporting delay versus a one-off reporting pulse.
- Sustained weekly declines that distinguish a true peak-decline from a reporting lull.
- Contact-list completeness, point-of-entry reporting, access, community cooperation and treatment-capacity strain in Ituri, North Kivu, Haut-Uele, Bas-Uele and Tshopo.
- Uganda's next dated surveillance update, especially a new case or active-contact signal; delayed reporting alone would not demonstrate reacceleration.

## Output and self-check

Output: `forecasts/turning_points/2026-09-01.csv`.

- 80 data rows: 40 per country, with the requested header and 2 metrics × 5 events × 4 horizons.
- Every country/metric/horizon satisfies `continued_trend + any_substantial_change = 1.00` and `any_substantial_change = plateau + peak_decline + reacceleration`.
- All probabilities lie in `[0,1]` and are displayed to two decimals.
- Death `any_substantial_change` is no higher than matched case `any_substantial_change` at every horizon.
- DRC uses anchor 2026-08-30; Uganda uses 2026-07-28; all lead times and Sunday endpoints are recorded.
- The late-series apparent turn is flagged as potentially a reporting/reconciliation artifact. This is a regime-classification forecast, not a count, spillover, or under-ascertainment forecast.
