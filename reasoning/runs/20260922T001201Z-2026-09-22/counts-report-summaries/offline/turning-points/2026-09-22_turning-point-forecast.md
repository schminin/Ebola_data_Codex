# Turning-point forecast — 2026-09-22

## Scope and framing

This offline, population-level forecast estimates the probability that the *reported* case or death curve has a different regime at each future Sunday endpoint than at its anchor. It forecasts curve shape, not future count levels, under-ascertainment, or cross-border spillover. The mutually exclusive endpoint regimes are `continued_trend`, `reacceleration`, `plateau`, and `peak_decline`; `any_substantial_change` is the sum of the latter three. A path that turns but has reverted by the endpoint is treated as `plateau`, so the four horizons are point-in-time snapshots rather than cumulative chances and need not be monotonic.

The forecast date is 2026-09-22. The next four reporting Sundays are 2026-09-27, 2026-10-04, 2026-10-11, and 2026-10-18.

Countries assessed are **DRC** and **Uganda**, following the task scope. DRC has current active reported transmission. Uganda is retained because it had a multi-case, cross-border-linked outbreak rather than a single imported/recovered case and is explicitly in the requested country set. The frozen `data/spread-summaries/spread_summary.json` also says Uganda's Ministry of Health declared that episode over on 2026-07-28; that source status and the stale numerical feed mean its forecast is a low-probability quiescent/reacceleration assessment, not an assertion of ongoing Ugandan transmission. Germany and France are excluded because the same spread summary records single imported/medically evacuated cases without local ongoing chains.

Sources read:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json` (latest verified DRC confirmed case and death series, 19 September);
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json` (latest frozen Uganda dashboard snapshot, 28 July);
- `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`, used only for high-level transmission status, surveillance/reporting quality, and response context; and
- `reasoning/2026-09-15_turning-point-forecast.md` and `prior_forecasts/turning_points/2026-09-15.csv`, used only to compare the preceding forecast with newly available data. No preceding probability was copied.

The context and source histories include WHO weekly reports with Sunday data cut-offs; the 27 September onward horizon dates therefore follow the specified Sunday reporting rhythm.

## Anchors and reported dynamics

### DRC

Anchor: **7,672 cumulative reported confirmed cases and 3,699 cumulative reported confirmed deaths on 2026-09-19**. The DRC metadata identifies both as the latest values in the INSP-backed daily series. Only the confirmed-case and confirmed-death fields are used.

Cases remain positive but are **decelerating in reported additions**:

- 5–12 September: `7,200 − 6,604 = 596` cases, or `596 / 7 = 85.1` per day.
- 12–19 September: `7,672 − 7,200 = 472` cases, or `472 / 7 = 67.4` per day.
- The latest weekly addition therefore changed by `(67.4 / 85.1) − 1 = −0.208`, a **20.8% reduction** versus the preceding week.
- Over 14 days: `7,672 / 6,604 = 1.1617`; `r = ln(1.1617) / 14 = 0.0107/day`; doubling-time proxy `0.693 / 0.0107 = 64.8 days`; 14-day reporting-growth (Rt-style) proxy `exp(14 × 0.0107) = 1.16`.

Deaths remain positive and **roughly steady in reported additions**, consistent with their expected lag relative to cases:

- 5–12 September: `1,712 − 1,548 = 164` deaths, or `164 / 7 = 23.4` per day.
- 12–19 September: `1,879 − 1,712 = 167` deaths, or `167 / 7 = 23.9` per day.
- The weekly change is `(23.9 / 23.4) − 1 = 0.018`, a **1.8% increase**, not evidence of a death-curve turn.
- Over 14 days: `1,879 / 1,548 = 1.2141`; `r = ln(1.2141) / 14 = 0.0139/day`; doubling-time proxy `0.693 / 0.0139 = 50.0 days`; 14-day reporting-growth proxy `exp(14 × 0.0139) = 1.21`.

The baseline is therefore continued, but slowing, reported case growth and continued reported death growth. The slowing case additions shift probability towards plateau and then peak/decline with longer lead; deaths retain a lower matched change probability because their reported curve is still steady and can lag a case inflection by roughly one to three weeks.

The recent high-level summaries support both directions. They record active DRC health zones through 19 September, including a newly affected Dungu health zone on 18 September and active reporting in multiple provinces, alongside incomplete contact follow-up (79.9% nationally on 19 September, with weaker performance in several provinces), gaps in alert entry and surveillance completeness, response-worker constraints, access/security problems, and recent community resistance. These weigh against assigning a near-term peak as certain and leave a small reacceleration tail. Conversely, the NPI summaries document continuing IPC, WASH, community-engagement and safe-burial activity, supporting a near-term soft inflection path; those activities are not assumed to guarantee transmission decline.

### Uganda

Anchor: **20 cumulative reported confirmed cases and 2 cumulative reported confirmed deaths on 2026-07-28**. The Uganda metadata calls this the dashboard's latest snapshot; the paired numerical-values file supplies the two confirmed deaths. The specified case series is flat through that date and its final snapshot lists zero active contacts and zero current admissions. Qualitative summaries also document the formal 28 July end-of-outbreak declaration, but they do not update the frozen numerical series.

- Cases, 14–28 July: `20 / 20 = 1.000`; `r = ln(1.000) / 14 = 0/day`; reporting-growth proxy `exp(14 × 0) = 1.00`; no doubling or halving time is defined.
- Deaths, 17–28 July paired snapshots: `2 / 2 = 1.000`; `r = ln(1.000) / 11 = 0/day`; no doubling or halving time is defined. A 14-day death sequence is not available.

Uganda is consequently **quiescent/flat** on its frozen anchor. For that state, the substantive endpoint change is renewed sustained reporting (`reacceleration`); tiny plateau and peak/decline components preserve classification and reporting uncertainty. The long-lived frozen feed is uncertainty, not evidence that a new signal has occurred. The case reacceleration tail is deliberately small and the death tail lower at every matched horizon, without treating it as a numerical forecast of spillover or importation.

## Reporting artifacts, probability balance, and indicators

For DRC, reported cumulative increments can contain delayed confirmation, backfill, reclassification/harmonisation, missing provincial submissions, and right truncation; the context summaries specifically describe incomplete contact and point-of-entry reporting and low alert entry in parts of the system. Thus the apparent case deceleration may be a reporting artifact rather than a true transmission inflection, while apparent death persistence may include delayed death reporting. This is why continued trend remains substantial and no endpoint receives an extreme probability.

The balance behind the DRC probabilities is: (1) observed week-on-week slowing and continuing high-level response work favor `plateau`, then `peak_decline`, with increasing lead time; (2) active geographic transmission, under-complete follow-up/reporting, operational constraints, and resistance favor `continued_trend` or a smaller `reacceleration` component; and (3) death probabilities change more slowly because the current death curve has not yet softened and lags cases. For Uganda, the flat numerical series, no active contacts/admissions in the snapshot, and formal closure favor continued quiescence; the small interior reacceleration component reflects only stale reporting and endpoint uncertainty.

Leading indicators are: reconciled weekly DRC additions; whether the case slowdown persists after late reports settle; death additions after the expected lag; completeness of contact follow-up, alerts, and point-of-entry reports; active/newly reporting health zones; and for Uganda, a current numerical snapshot or changed national status. Key uncertainties are the difference between reported confirmation timing and transmission timing, uneven DRC surveillance coverage, and the stale Uganda data feed.

## Endpoint probabilities

`any_substantial_change` is:

| Country / metric | +1 | +2 | +3 | +4 |
| --- | ---: | ---: | ---: | ---: |
| DRC cases | 0.40 | 0.49 | 0.51 | 0.52 |
| DRC deaths | 0.27 | 0.36 | 0.43 | 0.47 |
| Uganda cases | 0.05 | 0.06 | 0.07 | 0.08 |
| Uganda deaths | 0.03 | 0.04 | 0.05 | 0.06 |

For DRC cases, continued but decelerating reported growth remains the most likely single regime at every endpoint, while the aggregate probability of a material shape change becomes marginally larger from +3 because a plateau/peak becomes more plausible if the observed slowdown persists. For DRC deaths, continued growth is more likely throughout. Uganda's most likely endpoint is continued quiescence throughout.

## Self-check

- The CSV has 80 data rows: 40 for each country (2 metrics × 5 events × 4 horizons), with the requested header and 2-decimal probabilities.
- For every country/metric/horizon, `continued_trend + any_substantial_change = 1.00`, and `any_substantial_change = plateau + peak_decline + reacceleration` (to two decimal places).
- All probabilities are within `[0,1]`; they are endpoint regime probabilities, not cumulative event probabilities.
- Matched death change probabilities do not exceed case change probabilities: DRC `0.27≤0.40`, `0.36≤0.49`, `0.43≤0.51`, `0.47≤0.52`; Uganda `0.03≤0.05`, `0.04≤0.06`, `0.05≤0.07`, `0.06≤0.08`.
