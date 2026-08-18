# Turning-point forecast — 2026-08-18

## Scope and interpretation

This is an offline, population-level forecast of the probability that the *reported* curve's shape changes at each weekly endpoint. It forecasts regimes, not case or death levels, spillover, or reporting completeness. Each horizon is a point-in-time comparison with the anchor trajectory; the probabilities are not cumulative and do not assert that a change must persist between endpoints.

The Democratic Republic of the Congo (DRC) is included. Uganda is excluded from forecast rows: `data/spread-summaries/spread_summary.json` records its Ministry of Health declaration that the Ugandan outbreak ended on 2026-07-28, with no active contacts or admissions and unchanged historical totals in the processed series through 2026-07-28 (20 confirmed cases and 2 confirmed deaths). It is therefore formally closed, rather than a contained-but-not-closed chain. France (one imported, recovered case without local transmission) and Germany (one medically evacuated case without reported local transmission) are also excluded, per the scope rule for single imported/recovered cases.

## Sources and reporting cadence

Read sources were:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json` for the DRC cumulative confirmed case/death series and its data-quality metadata.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json` for the Ugandan closure check.
- `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json` for high-level epidemiological, surveillance, geographic-spread, response, and capacity context. Only population-level findings were used.
- `reasoning/2026-08-12_turning-point-forecast.md` and `prior_forecasts/turning_points/2026-08-12.csv` as prior forecasts for calibration only; neither was copied.

The newest situation-report history includes a WHO weekly report dated Sunday 2026-08-02 and daily INSP reports through 2026-08-16. Thus the next Sunday reporting week-endings on or after the 2026-08-18 forecast date are 2026-08-23, 2026-08-30, 2026-09-06, and 2026-09-13.

## DRC anchor and growth read

Anchor: **4,566 cumulative confirmed cases and 2,128 cumulative confirmed deaths on 2026-08-11**, from `data/processed/DRC_numerical_data_daily.csv`. This is the latest reliable paired numerical row. The metadata independently identifies 2026-08-11/4,566 as the latest confirmed-case series value and 2026-08-11/2,128 as the latest confirmed-death series value.

Later rows are not usable as numerical anchors: 2026-08-12 through 2026-08-15 show cumulative cases as `1` while the other numeric field rises from 3,979 to 4,194. The metadata labels those as a fallback with `national_cumulative_confirmed_cases: "1"`, which is inconsistent with the immediately preceding cumulative total. This is a field-extraction/reporting failure, not a plausible epidemic change. The earlier 2026-08-07 downward revisions (cases 4,120 to 3,636; deaths 1,801 to 1,551) and the 2026-08-08 rebound (4,209 and 1,916) likewise preclude treating one-day movements as incidence turns.

### Cases

- 2026-07-20 to 2026-07-27: `3360 / 2473 = 1.358`; `r = ln(1.358) / 7 = 0.0437/day`; doubling proxy `ln(2) / 0.0437 = 15.9 days`.
- 2026-07-27 to 2026-08-03: `3874 / 3360 = 1.153`; `r = ln(1.153) / 7 = 0.0203/day`; doubling proxy `0.6931 / 0.0203 = 34.1 days`.
- 2026-08-04 to 2026-08-11 (the clean, paired seven-day comparison): `4566 / 3973 = 1.149`; `r = ln(1.149) / 7 = 0.0199/day`; doubling proxy `0.6931 / 0.0199 = 34.8 days`.
- A 14-day generation-time growth proxy at the latest rate is `exp(14 × 0.0199) = 1.32`. This is a reporting-growth proxy, not a directly estimated transmission Rt.

Read: reported cases are still growing at a moderately steady, slower-than-late-July rate, rather than showing a confirmed plateau or decline. The relevant change regimes are plateau/peak-decline, with a material reacceleration tail because geographic extension and incomplete ascertainment remain unresolved.

### Deaths

- 2026-07-20 to 2026-07-27: `1487 / 999 = 1.489`; `r = ln(1.489) / 7 = 0.0568/day`; doubling proxy `0.6931 / 0.0568 = 12.2 days`.
- 2026-07-27 to 2026-08-03: `1751 / 1487 = 1.178`; `r = ln(1.178) / 7 = 0.0234/day`; doubling proxy `0.6931 / 0.0234 = 29.6 days`.
- 2026-08-04 to 2026-08-11: `2128 / 1801 = 1.182`; `r = ln(1.182) / 7 = 0.0239/day`; doubling proxy `0.6931 / 0.0239 = 29.0 days`.
- The associated 14-day reporting-growth proxy is `exp(14 × 0.0239) = 1.40`, not a directly estimated transmission Rt.

Read: reported deaths continue to grow and do not yet show a reliable reversal. They are interpreted with an approximately 1–3-week lag after case changes; missing 2026-08-06 death data, the 2026-08-07 revision, and likely death backfill make near-term death-shape inference weaker. Accordingly, the death `any_substantial_change` probability is below the corresponding case probability at every horizon.

## Confounders and directional balance

The malformed 12–15 August fields, the 7 August downward cumulative revisions, and the 8 August rebound are leading reporting artifacts. They must not be read as a peak, a decline, or a new acceleration. Context records also identify weak alert escalation and incomplete contact listing/follow-up; reported 15 August contact follow-up was 85.3% but Haut-Uélé was 61.8% and four health zones were missing from its consolidated report. These gaps can delay notification and create subsequent backlog effects. Death backfill is an additional concern.

For reacceleration, the spread summary documents further active locations through 12–15 August, including a new Bas-Uélé province record on 12 August and a new Tshopo health-zone record on 13 August; the context records security/access, capacity, and community-adherence constraints in several affected provinces. Against that, the numerical growth rate has remained well below the late-July pace, the NPI summary documents sustained high-level community engagement and case-ring activities, and the temporary Niania–Wamba movement restriction was introduced after linked expansion. The balance leaves continued growth as the single most likely endpoint regime initially, but increases plateau/peak-decline probability with lead time and retains an early reacceleration tail due to geographic and surveillance uncertainty.

## Probability assignment

All events are mutually exclusive and exhaustive at each endpoint. `any_substantial_change = plateau + peak_decline + reacceleration`; `continued_trend` is its complement.

| Metric | +1 (23 Aug) | +2 (30 Aug) | +3 (6 Sep) | +4 (13 Sep) |
| --- | --- | --- | --- | --- |
| Cases: any substantial change | 0.40 | 0.47 | 0.52 | 0.56 |
| Deaths: any substantial change | 0.31 | 0.37 | 0.42 | 0.47 |

For cases, the initially larger reacceleration component reflects ongoing geographic extension and incomplete detection; with longer lead time the balance shifts toward plateau or a clear peak followed by decline if the observed slower growth and response measures dominate. For deaths, lag and data revisions hold the total change probability lower; reacceleration remains possible but later endpoints allocate more of the change mass to lagged plateau/decline. The tabulated forecasts are endpoint classifications, not a projected sequence of count levels.

## Leading indicators and uncertainties

Leading indicators are: clean weekly case increments after the malformed fallback is resolved; whether recent active health zones continue to report cases; consecutive, reconciled death increments; completeness of contact listing and alert data, especially in Haut-Uélé; and whether reported capacity and access constraints ease or persist. Key uncertainties are the unreconciled 12–15 August numerical-field error, right truncation and backlog release, incomplete surveillance, death-reporting lags, and continuing geographic spread. An apparent turn in the immediate reported curve is particularly likely to be a reporting artifact until the national series is reconciled.

## Self-check

- CSV has 40 rows: one included country × 2 metrics × 5 events × 4 horizons.
- Every probability is in `[0,1]`, rounded to two decimals.
- At each country/metric/horizon, `continued_trend + any_substantial_change = 1.00` and `any_substantial_change = plateau + peak_decline + reacceleration`.
- The death aggregate change probability is no higher than the corresponding case probability at every horizon.
