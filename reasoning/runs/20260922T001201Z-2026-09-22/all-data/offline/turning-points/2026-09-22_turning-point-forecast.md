# Turning-point forecast — 22 September 2026

## Scope

This offline, population-level artifact estimates the probability that the **reported** case or death curve is in a different regime at each weekly endpoint than at its current anchor. It forecasts curve shape, not case/death counts, spillover, reporting completeness, or under-ascertainment. The forecast date is `2026-09-22`; frozen issue time is `2026-09-22T00:29:23Z`; source commit is `5d8c5f60beb980063a5fc21c652e4582461adfe0`; task identifier is `turning-points`.

Included countries are **DRC** (ongoing national transmission) and **Uganda** (the cross-border chain is contained but not formally closed). No other country is assessed: no other active/ongoing country appears in the repository evidence; isolated imported/recovered cases are outside scope. Uganda's flat snapshot is treated as a quiescent surveillance baseline, not evidence of zero risk.

The current situation-report material includes reporting days through 19 September, and the established weekly endpoint convention in the situation-report index is Sunday. The four snapshots are therefore 27 September, 4 October, 11 October, and 18 October 2026. They are endpoint comparisons with the anchor, not cumulative probabilities that a turn has appeared; no monotonicity rule was applied.

## Sources and safe-use filter

I read the newest available numerical series in `data/processed/DRC_numerical_data_daily.csv` (and its metadata) and `data/processed/uganda/numerical_data_uganda_cases.csv` plus `numerical_data_uganda_numerical_values.csv` (and metadata). I also read the latest material in `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, `data/pharma-summaries/pharma_summary.json`, and the four `data/web_research/*_summary.json` files; `data/processed/README_bdbv2026_mobility_data.md` and the cross-border-movement README; and the 15 September companion reasoning/forecast only for calibration comparison.

Only population-level surveillance, curve shape, active-location status, high-level response continuity, community acceptance, reporting-quality, and static border-mobility context were used. Any operational biological, diagnostic, clinical, laboratory, or protocol-like content in mixed sources was not used.

## Anchors and hand-derived dynamics

### DRC

The reliable anchor is **19 September 2026: 7,672 cumulative reported confirmed cases and 3,699 cumulative reported confirmed deaths**. These are the final row of `DRC_numerical_data_daily.csv`; its metadata independently identifies the same latest date and values from INSP report 128. The metadata records missing non-target columns in that fallback, but both target anchor fields are present.

Matching seven-day reported additions for cases are: 22–29 August `6,041 - 5,514 = 527`; 29 August–5 September `6,604 - 6,041 = 563`; 5–12 September `7,200 - 6,604 = 596`; and 12–19 September `7,672 - 7,200 = 472`. The successive addition ratios are `563/527 = 1.07`, `596/563 = 1.06`, and `472/596 = 0.79`. Thus reported case additions slowed sharply in the newest week but remained positive. Over the matching 14 days, `7,672/6,604 = 1.16`; `r = ln(1.16)/14 = 0.0107/day`; doubling-time proxy `ln(2)/0.0107 = 65 days`; and the task-specified 14-day Rt proxy `exp(0.0107*14) = 1.16`. The present case read is **decelerating positive growth**, not a verified plateau or decline.

Matching death additions are: 22–29 August `2,911 - 2,642 = 269`; 29 August–5 September `3,175 - 2,911 = 264`; 5–12 September `3,475 - 3,175 = 300`; and 12–19 September `3,699 - 3,475 = 224`. Addition ratios are `264/269 = 0.98`, `300/264 = 1.14`, and `224/300 = 0.75`. Over 14 days, `3,699/3,175 = 1.17`; `r = ln(1.17)/14 = 0.0109/day`; doubling-time proxy `ln(2)/0.0109 = 64 days`; and 14-day Rt proxy `exp(0.0109*14) = 1.17`. Deaths are also **decelerating but still increasing**; their usual 1–3-week lag means this is not evidence of an immediate transmission turn.

DRC leads from 19 September are `+1=8`, `+2=15`, `+3=22`, and `+4=29` days.

### Uganda

The most recent Uganda snapshot is **28 July 2026: 20 cumulative reported confirmed cases and 2 cumulative reported deaths**, in both Uganda processed series/metadata. For cases, the series has `20 - 20 = 0` additions over 14–28 July, hence ratio `20/20 = 1.00`, `r = ln(1.00)/14 = 0/day`, no finite doubling/halving time, and 14-day proxy `1.00`. For deaths, `2 - 2 = 0` over the available 17–28 July snapshots, again `r=0/day`. The observed reported curve is **quiescent/flat**; its nearly eight-week gap to the forecast date is the principal uncertainty.

Uganda leads from 28 July are `+1=61`, `+2=68`, `+3=75`, and `+4=82` days. For this near-zero chain, the material substantial-change subtype is reacceleration; continued quiescence is `continued_trend`, not a new plateau.

## Evidence balance, confounders, and probability assignment

For DRC, the newest 21% fall in weekly case additions (`472/596`) and 25% fall in weekly death additions (`224/300`) increase the probability of a soft inflection or peak-decline relative to the 15 September forecast. High-level summaries also describe ongoing response and community-engagement activity. However, DRC remains positive-growth nationally, while the spread summary records newly active Dungu health zone on 18 September and other recent active zones; context summaries record incomplete alert entry/reporting, low community-alert visibility in Bas-Uele, contact/referral gaps, security/access constraints, and resistance in several locations. These support a sizeable continued-growth and reacceleration component.

The chief DRC artifact risk is that the one-week slowing represents reporting cadence, delayed confirmation, reconciliation, or death backfill rather than a true transmission change. Uneven surveillance makes both a reported plateau and a reported reacceleration partly observational. Consequently, `plateau` is the leading change subtype, `peak_decline` is material but smaller, and no endpoint is assigned a high-certainty decline. Death change probabilities are below corresponding case probabilities at every horizon to respect lag and higher backfill vulnerability.

Uganda has no newer numeric evidence of local growth or deaths. The cross-border dataset supplies only static, sparse mean passenger movement — seven mapped points of entry, 4,357 mean daily passengers and 30,500 mean weekly passengers — and its README says it is not a time series or complete crossing inventory. Together with ongoing DRC transmission, it warrants a non-zero reacceleration tail but does not evidence current Ugandan transmission. The long Uganda reporting gap is a reporting limitation, so `continued_trend` retains the largest mass and reacceleration dominates the small change mass.

Each vector is `(continued_trend, any_substantial_change, plateau, peak_decline, reacceleration)`:

| country | metric | +1 | +2 | +3 | +4 |
|---|---|---|---|---|---|
| DRC | cases | (0.65, 0.35, 0.16, 0.10, 0.09) | (0.59, 0.41, 0.18, 0.13, 0.10) | (0.56, 0.44, 0.19, 0.15, 0.10) | (0.53, 0.47, 0.20, 0.17, 0.10) |
| DRC | deaths | (0.73, 0.27, 0.12, 0.08, 0.07) | (0.66, 0.34, 0.15, 0.11, 0.08) | (0.61, 0.39, 0.17, 0.13, 0.09) | (0.57, 0.43, 0.18, 0.15, 0.10) |
| Uganda | cases | (0.80, 0.20, 0.02, 0.01, 0.17) | (0.77, 0.23, 0.03, 0.01, 0.19) | (0.74, 0.26, 0.03, 0.02, 0.21) | (0.71, 0.29, 0.04, 0.02, 0.23) |
| Uganda | deaths | (0.90, 0.10, 0.01, 0.01, 0.08) | (0.87, 0.13, 0.01, 0.01, 0.11) | (0.84, 0.16, 0.02, 0.01, 0.13) | (0.81, 0.19, 0.02, 0.02, 0.15) |

Leading indicators are a revision-stable DRC weekly addition series; persistence of the lower addition rate over several matched weeks; new active-zone reports; surveillance and contact/referral completeness; response access and acceptance; and any newly dated Ugandan surveillance release. Key uncertainty remains the distinction between an actual DRC turn and reporting artifacts, plus Uganda's stale last numerical update.

## Self-check

`forecasts/turning_points/2026-09-22.csv` has 80 data rows (40 per country), the requested header, five events, two metrics, and four horizons. At every country/metric/horizon, `continued_trend + any_substantial_change = 1.00` and `any_substantial_change = plateau + peak_decline + reacceleration`; all values are interior probabilities in `[0,1]`, rounded to two decimals. Matched death change probability never exceeds the case change probability.
