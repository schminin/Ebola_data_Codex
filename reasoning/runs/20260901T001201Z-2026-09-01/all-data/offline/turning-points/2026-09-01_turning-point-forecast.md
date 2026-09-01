# Turning-point forecast — 1 September 2026

## Scope and frame

This offline, population-level artifact estimates the probability that the *reported* cases or deaths curve has a different regime at each weekly endpoint than at its anchor. It estimates curve shape, not counts, burden, spillover, reporting completeness, or under-ascertainment. The forecast date is `2026-09-01`; the shared issue time is `2026-09-01T00:41:05Z`; the frozen source commit is `fea3e23421d22c399e9c3d8f8cdb382975fb66c0`.

The four Sunday endpoint snapshots are 6, 13, 20 and 27 September 2026. Sunday is consistent with the newest situation-report history in `data/context-summaries/context_summary.json`: the latest listed INSP report is for the reporting day 30 August 2026, with report date 31 August 2026. Each horizon is an endpoint comparison with the anchor; it is not a cumulative probability that a change has emerged. A path that rises and returns near the anchor is classified as `plateau` under the requested net-change rule.

Countries assessed are DRC and Uganda. DRC remains active in `data/spread-summaries/spread_summary.json`. Uganda is included because the task explicitly scopes the cross-border assessment to DRC and Uganda; its national episode was declared over on 28 July in the same summary and is therefore modelled as a contained/ended, quiescent surveillance chain rather than as ongoing national growth. France is excluded as a single imported case with no secondary transmission and an ended episode. Germany is excluded as a single imported case without an ongoing national chain. No other country is projected.

## Sources read and safe-use filter

The numerical evidence is from `data/processed/DRC_numerical_data_daily.csv`, `data/processed/DRC_numerical_data_daily_metadata.json`, `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`. I also read the current `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, `data/pharma-summaries/pharma_summary.json`, and the safe population-health findings in `data/web_research/{acceptance,effectiveness,flexible,other_findings}_summary.json`. Only surveillance, transmission-context, response-capacity, mobility, and high-level intervention findings were used; protocol-like biological or clinical material was not used.

The mobility context comes from `data/processed/README_bdbv2026_mobility_data.md` and the local `data/raw/bdbv2026_mobility_data/` files. The cross-border extract covers 7 Uganda-side points of entry, with 4,357 mean daily passengers and 30,500 mean weekly passengers. It is a static mean with an unknown observation window, so it is only a background connectivity qualifier and not a time-varying forcing series.

The prior companion `reasoning/2026-08-25_turning-point-forecast.md` and `prior_forecasts/turning_points/2026-08-25.csv` were used only as calibration context. Current probabilities were independently reassigned from the current anchors and evidence.

## Anchors and weekly timing

### DRC

The DRC numerical metadata identifies 28 August 2026 as the latest reliable source-series date, with 5,945 cumulative confirmed cases and 2,862 cumulative confirmed deaths. The row for 28 August in `DRC_numerical_data_daily.csv` matches those values. I therefore use `anchor_date=2026-08-28` for both metrics. The subsequent rows are not a reliable extension of the series: the 29 August row reports 2,911 cases and 61 deaths, and the 30 August fallback row reports 39 cases, 44 deaths and 1 recovered case. The metadata explicitly records the 30 August fallback and its missing source-series columns. These are treated as data/reconciliation artifacts, not epidemic turns.

For cases, the recent cumulative additions are:

- 15–22 August: `5,514 - 4,945 = 569` over 7 days, or `569 / 7 = 81.3` reported cases/day.
- 22–28 August: `5,945 - 5,514 = 431` over 6 days, or `431 / 6 = 71.8` reported cases/day.
- Normalized recent-to-prior addition ratio: `71.8 / 81.3 = 0.88`.
- Fourteen-day cumulative ratio, 14–28 August: `5,945 / 4,105 = 1.448`.
- Growth-rate proxy: `r = ln(1.448) / 14 ≈ 0.026/day`.
- Doubling-time proxy: `ln(2) / 0.026 ≈ 26.7 days`.
- Fourteen-day-generation-time growth proxy: `exp(0.026 × 14) ≈ 1.45`.

The read is therefore **still increasing, but decelerating at the reliable-series edge**, with a positive-growth proxy and substantial reporting uncertainty. New active health-zone records, including Ganga with a most recent case date of 30 August, support ongoing transmission rather than a confirmed national plateau. The 30 August context also records treatment-capacity saturation in Ituri and North Kivu, while response access and surveillance remain uneven. These factors keep continued growth and reacceleration in the probability mass, but the falling normalized addition rate makes a plateau the leading change regime.

For deaths, the corresponding arithmetic is:

- 15–22 August: `2,642 - 2,325 = 317` over 7 days, or `317 / 7 = 45.3` reported deaths/day.
- 22–28 August: `2,862 - 2,642 = 220` over 6 days, or `220 / 6 = 36.7` reported deaths/day.
- Normalized recent-to-prior addition ratio: `36.7 / 45.3 = 0.81`.
- Fourteen-day cumulative ratio, 14–28 August: `2,862 / 1,791 = 1.597`.
- Growth-rate proxy: `r = ln(1.597) / 14 ≈ 0.033/day`.
- Doubling-time proxy: `ln(2) / 0.033 ≈ 21.0 days`.
- Fourteen-day-generation-time growth proxy: `exp(0.033 × 14) ≈ 1.59`.

Deaths are read as **increasing but lagged and more revision-sensitive**. Missing death values and the large cumulative revisions in the daily file make the apparent deceleration less secure than the cases read. The death `any_substantial_change` probabilities are consequently below the corresponding case probabilities at every horizon.

### Uganda

The latest Uganda numerical snapshot is 28 July 2026: 20 cumulative confirmed cases, 2 cumulative deaths, 0 active contacts under follow-up, and 18 recoveries. The Uganda metadata gives 28 July as the series end and 20 as the latest cumulative confirmed-case value; the numerical-values file supplies the matching 20/2 snapshot. I use `anchor_date=2026-07-28`, with anchor values of **20 cases** and **2 deaths**.

Cases are quiescent in the reported series:

- 21–28 July: `20 - 20 = 0` new reported cases over 7 days.
- 14–21 July: `20 - 20 = 0` new reported cases over 7 days.
- Cumulative ratio over either interval: `20 / 20 = 1.00`.
- Growth-rate proxy: `r = ln(1.00) / 7 = 0/day`.
- Doubling-time proxy: undefined/infinite for a flat series.
- Fourteen-day-generation-time growth proxy: `exp(0 × 14) = 1.00`.

Deaths are also flat in the available snapshot series: `2 - 2 = 0` between 17 and 28 July over 11 days, with ratio `2 / 2 = 1.00`, `r = ln(1.00) / 11 = 0/day`, and generation-time growth proxy `exp(0 × 14) = 1.00`. The national end declaration, completed contact follow-up, no active contacts, and unchanged reported totals strongly favour continued quiescence. The small reacceleration tail is retained because the anchor is stale and DRC transmission persists across a connected border; it is not a prediction that Uganda will report a new case or death.

## Confounders and balance of forces

The largest DRC confounder is series integrity. The numerical file contains implausible downward or placeholder-like cumulative values within the late-August block, missing death entries, and a 30 August metadata fallback that does not reconcile with the 28 August source series. The recent additions are therefore normalized across unequal intervals and interpreted as a directional signal, not as a clean incidence curve. A genuine turn requires a revision-stable sequence of weekly additions after the reporting backlog/reconciliation is resolved.

The upward/reacceleration forces are the positive 14-day growth proxies, active geographic extension, reported capacity saturation, weak or incomplete contact follow-up in several provinces, and continuing access constraints. On 30 August, the context summary reports national contact follow-up of 86.3% but lower values in Haut-Uele (68.5%), Bas-Uele (63.3%) and North Kivu (84.8%); Bas-Uele point-of-entry/control reporting completeness was 45% on 29 August and 55% on 30 August. The same report records North Kivu occupancy at 128.2% (282 patients for 220 beds), saturation at specified Ituri facilities, a non-functional Avakubi control point, and ambulance constraints in Ituri. The effectiveness and acceptance summaries also record a 29 August interruption of a response operation in Mambasa and ongoing community-acceptance/access concerns. These are high-level constraints that support a nonzero reacceleration tail, not direct estimates of transmission effect.

Counterforces are continued infection-prevention rings, decontamination and community sensitization in affected areas, including North Kivu, Bas-Uele and Tshopo, alongside the partial recovery of national contact follow-up on 30 August. Their effect on the national curve is not yet demonstrated in a revision-stable sequence, so they increase plateau/peak-decline mass only moderately. Static cross-border mobility data provide background connectivity but no current trend.

For Uganda, the upward force is principally uncertainty from the stale last observation and continued DRC transmission. The downward/quiescent forces are the zero additions through 28 July, zero active contacts under follow-up, completed follow-up, unchanged deaths, and the national end declaration. Thus almost all Uganda change mass is assigned to `reacceleration`; plateau and peak-decline are retained as small interior probabilities because a flat/ended curve makes those endpoint classifications possible but not substantively supported by the current data.

## Probability assignment

The following vectors are ordered `(continued_trend, any_substantial_change, plateau, peak_decline, reacceleration)` for horizons `+1, +2, +3, +4`, respectively. They are the values written to the CSV.

| country | metric | +1 | +2 | +3 | +4 |
|---|---|---|---|---|---|
| DRC | cases | (0.68, 0.32, 0.15, 0.08, 0.09) | (0.62, 0.38, 0.18, 0.10, 0.10) | (0.55, 0.45, 0.21, 0.13, 0.11) | (0.53, 0.47, 0.22, 0.15, 0.10) |
| DRC | deaths | (0.75, 0.25, 0.12, 0.06, 0.07) | (0.69, 0.31, 0.15, 0.08, 0.08) | (0.63, 0.37, 0.18, 0.10, 0.09) | (0.59, 0.41, 0.19, 0.12, 0.10) |
| Uganda | cases | (0.89, 0.11, 0.02, 0.01, 0.08) | (0.87, 0.13, 0.02, 0.01, 0.10) | (0.84, 0.16, 0.03, 0.01, 0.12) | (0.82, 0.18, 0.03, 0.02, 0.13) |
| Uganda | deaths | (0.93, 0.07, 0.01, 0.01, 0.05) | (0.92, 0.08, 0.01, 0.01, 0.06) | (0.90, 0.10, 0.02, 0.01, 0.07) | (0.88, 0.12, 0.02, 0.02, 0.08) |

The DRC endpoint regime is most often `continued_trend`, understood as continued positive growth with possible further deceleration; among change regimes, `plateau` is more likely than `peak_decline` or `reacceleration`. Uganda's modal endpoint regime is continued quiescence. Death-change probabilities are no higher than matched case-change probabilities, and no monotonicity across endpoint snapshots is assumed by the classification.

## Leading indicators and key uncertainties

- A revision-stable DRC weekly addition series after reconciliation of the late-August rows.
- Whether recently affected DRC health zones continue to add reported cases after reporting delay, versus one-off backlog or reclassification.
- Sustained declines in DRC weekly additions across a full reporting cycle, which would distinguish a true peak-decline from a reporting lull.
- Contact-list completeness, point-of-entry reporting, access conditions, and treatment-capacity strain in Bas-Uele, Haut-Uele, Ituri and North Kivu.
- Uganda's next dated surveillance update, especially any new case or active-contact signal; a delayed update alone would not demonstrate reacceleration.

## Output and self-check

Output: `forecasts/turning_points/2026-09-01.csv`.

- 80 data rows: 40 per country, with the requested header and 2 metrics × 5 events × 4 horizons.
- At every country/metric/horizon, `continued_trend + any_substantial_change = 1.00` and `any_substantial_change = plateau + peak_decline + reacceleration`.
- All probabilities are within `[0,1]` and displayed to two decimals.
- The death regime-change probability is no higher than the matched case regime-change probability.
- Each row is an endpoint regime comparison against its country/metric anchor, not a cumulative event probability and not a count forecast.
