# Turning-point forecast — 2026-08-25

## Scope and interpretation

This is an offline, population-level forecast of the probability that the *reported* cases or deaths curve changes shape at a weekly endpoint. It forecasts regimes, not future count levels, spillover probabilities, or under-ascertainment. Each horizon is a point-in-time comparison with the anchor trajectory; probabilities are not cumulative and are not forced to move monotonically.

The included countries are DRC and Uganda, following the task scope. The source summary records Uganda's Ministry of Health declaration that its outbreak ended on 2026-07-28; Uganda is nevertheless retained because the task explicitly requests the cross-border country. Its rows therefore describe a quiescent/closed-chain baseline in which the meaningful upward change is `reacceleration`, not a new plateau. France and Germany are excluded as single imported/medically evacuated cases without reported local transmission; they do not meet the included-country rule.

## Sources and reporting cadence

Sources read:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json` for DRC cumulative confirmed cases and deaths, including the metadata's fallback and latest-date flags.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json` for Uganda's daily case series and latest numerical snapshot.
- `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json` for high-level surveillance, geographic, response, and care-capacity context. Only population-health findings were used.
- `reasoning/2026-08-18_turning-point-forecast.md` and `prior_forecasts/turning_points/2026-08-18.csv` for comparison/calibration only; their forecast values were not copied.

The newest report histories include a WHO/AfroWHO weekly report dated 2026-08-16 (a Sunday) and INSP reports through 2026-08-22. I therefore use Sunday week-endings after the 2026-08-25 forecast date: 2026-08-30, 2026-09-06, 2026-09-13, and 2026-09-20. Days from each anchor are recorded in the CSV.

## Anchors and dynamics

### DRC

Anchor: **5,375 cumulative confirmed cases and 2,557 cumulative confirmed deaths on 2026-08-20**. This is the latest reliable paired row and is also the latest paired value identified by the DRC metadata. The 2026-08-21 row has cases but no deaths; the 2026-08-22 fallback has `2,642` cases and `2,065` deaths, which reverses the immediately preceding cumulative values and is not a credible endpoint. Those rows are excluded from the anchor and growth arithmetic.

Cases, using clean paired cumulative rows:

- 2026-07-27 to 2026-08-03: `3874 / 3360 = 1.153`; `r = ln(1.153) / 7 = 0.0203/day`; doubling proxy `0.6931 / 0.0203 = 34.1 days`.
- 2026-08-04 to 2026-08-11: `4566 / 3973 = 1.149`; `r = ln(1.149) / 7 = 0.0199/day`; doubling proxy `0.6931 / 0.0199 = 34.8 days`.
- Latest usable span, 2026-08-11 to 2026-08-20: `5375 / 4566 = 1.177`; `r = ln(1.177) / 9 = 0.0181/day`; doubling proxy `0.6931 / 0.0181 = 38.3 days`.
- Using the 14-day reporting-growth proxy convention in the prior reasoning: `exp(14 × 0.0181) = 1.29`. This is not a directly estimated transmission Rt.

Read: reported cases are still increasing, with a positive but slightly slower logarithmic growth rate than in late July. The current case curve is best described as steady moderate growth/slight rate deceleration, not a confirmed plateau or decline. The largest case-change mass is therefore allocated to future plateau or peak-decline, with a substantial reacceleration tail because active locations continued to expand.

Deaths:

- 2026-07-27 to 2026-08-03: `1751 / 1487 = 1.178`; `r = ln(1.178) / 7 = 0.0234/day`; doubling proxy `0.6931 / 0.0234 = 29.6 days`.
- 2026-08-04 to 2026-08-11: `2128 / 1801 = 1.182`; `r = ln(1.182) / 7 = 0.0239/day`; doubling proxy `0.6931 / 0.0239 = 29.0 days`.
- Latest usable span, 2026-08-11 to 2026-08-20: `2557 / 2128 = 1.202`; `r = ln(1.202) / 9 = 0.0205/day`; doubling proxy `0.6931 / 0.0205 = 33.8 days`.
- The corresponding 14-day reporting-growth proxy is `exp(14 × 0.0205) = 1.33`, not a directly estimated transmission Rt.

Reported deaths also continue to grow, with a modestly slower latest rate and no reliable reversal. Deaths are assigned a lower same-horizon change probability than cases because of the case-to-death lag specified for this task, missing death fields, and likely backfill. Their later change mass shifts toward lagged plateau/decline rather than an early death reacceleration.

### Uganda

Anchor: **20 cumulative confirmed cases and 2 cumulative confirmed deaths on 2026-07-28**, the latest date in the Uganda processed snapshot and case series. The case series reports zero new confirmed cases on every listed date from 2026-06-22 through 2026-07-28; the numerical snapshot remains at 20 cases and 2 deaths on 2026-07-28.

For the last complete seven-day comparison in the snapshot, 2026-07-21 to 2026-07-28:

- Cases: `20 / 20 = 1.000`; `r = ln(1.000) / 7 = 0/day`; neither doubling nor halving time is applicable.
- Deaths: `2 / 2 = 1.000`; `r = ln(1.000) / 7 = 0/day`; neither doubling nor halving time is applicable.

Read: Uganda is quiescent in the reported series and the spread summary records the national end-of-outbreak declaration on 2026-07-28. `continued_trend` therefore means continued zero-incidence reporting. The small interior probability mass assigned to `plateau` and `peak_decline` preserves the exhaustive endpoint classification without treating those regimes as the salient change for a near-zero chain. The remaining change mass is `reacceleration`, reflecting the uncertainty of surveillance around a cross-border outbreak context, not a forecast of a specific spillover event.

## Confounders and directional balance

The main DRC reporting confounders are field-level corruption and revision: the processed series reports a case value of `1` on 2026-08-12 through 2026-08-14 despite the other cumulative fields rising, a further case value of `1` on 2026-08-16, a large downward revision on 2026-08-07, and a rebound on 2026-08-08. Death values are missing on several recent rows, including 2026-08-06, 2026-08-18, and 2026-08-21. These artifacts, right truncation, and death backfill can mimic a plateau, peak, or acceleration; an apparent immediate turn in the malformed rows should be treated as a reporting artifact until reconciled.

Upward forces for DRC are the continuing active-country status and further geographic extension in the spread summary: recent records include new or active locations in Bas-Uélé, Tshopo, Ituri, and North Kivu through 2026-08-21, including Gombari through 2026-08-20 and Mutwanga on 2026-08-21. The context summaries also describe surveillance, access, and health-system gaps that can delay detection and generate later reporting increases. These support the reacceleration tail, especially for cases.

Downward or stabilizing forces are the positive-but-slower latest growth rate, the absence of a clean numerical acceleration after the late-July surge, and high-level response activity documented in the NPI and pharmaceutical summaries. With more lead time, these forces move probability toward plateau or peak-decline, but the geographic and reporting uncertainty prevents a high-confidence turn.

For Uganda, the strongest downward/stabilizing evidence is the unchanged 20-case/2-death snapshot, the run of zero new cases through 2026-07-28, and the end-of-outbreak declaration. The principal upward uncertainty is that the country is connected to an active cross-border outbreak and surveillance summaries continue to identify border mobility as a risk context. This supports only a low reacceleration probability; deaths remain lower than cases at every horizon.

## Probability assignment

The aggregate probabilities below are the CSV's `any_substantial_change` values; component probabilities are the mutually exclusive `plateau`, `peak_decline`, and `reacceleration` rows in the same file.

| Country / metric | +1 (30 Aug) | +2 (6 Sep) | +3 (13 Sep) | +4 (20 Sep) |
| --- | ---: | ---: | ---: | ---: |
| DRC cases | 0.42 | 0.49 | 0.55 | 0.60 |
| DRC deaths | 0.33 | 0.39 | 0.44 | 0.49 |
| Uganda cases | 0.08 | 0.10 | 0.12 | 0.15 |
| Uganda deaths | 0.04 | 0.05 | 0.06 | 0.07 |

For DRC cases, early change mass retains a 0.21 reacceleration tail because the outbreak remains geographically active; by +4, plateau and peak-decline together are 0.42 versus 0.18 reacceleration, reflecting the slower clean growth rate. For DRC deaths, the corresponding totals are lower at every endpoint and the components place more weight on lagged plateau/decline. For Uganda, the change mass is intentionally small and dominated by reacceleration because a quiescent series does not have a meaningful upward-to-plateau transition.

## Leading indicators and key uncertainties

Leading indicators are: reconciled DRC weekly case increments after the malformed fallback is corrected; consecutive paired death increments; whether newly active health zones continue to report; completeness and timeliness of alert and contact data; and whether the current geographic extension persists or stops. For Uganda, the leading indicators are any new confirmed case after the 2026-07-28 zero-incidence run and whether the end-of-outbreak status is maintained in subsequent surveillance summaries.

Key uncertainties are the DRC field-extraction failure, downward revisions, missing recent death fields, right truncation and backlog release, incomplete surveillance in some affected areas, reporting delay between cases and deaths, and the distinction between continued spread and delayed detection. The apparent DRC turn in the malformed 2026-08-12–16 fields is most likely a reporting artifact, not evidence of a true peak or decline.

## Self-check

- The CSV has 80 rows: 40 for DRC and 40 for Uganda, each country × metric × event × horizon.
- The header matches the requested schema; all probabilities are between 0 and 1 and are written to two decimals.
- At every country/metric/horizon, `continued_trend + any_substantial_change = 1.00` and `any_substantial_change = plateau + peak_decline + reacceleration`.
- Death `any_substantial_change` is no higher than case `any_substantial_change` at the same horizon for both countries.
- Regimes are endpoint classifications versus the anchor; no monotonicity across horizons is imposed.
