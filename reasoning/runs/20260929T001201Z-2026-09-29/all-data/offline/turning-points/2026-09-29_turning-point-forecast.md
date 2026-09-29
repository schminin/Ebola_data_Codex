# Turning-point forecast — 29 September 2026

## Scope and frame

This is an offline, population-level forecast of the **reported** DRC confirmed-case and confirmed-death incidence curves.  It estimates the probability that the curve at each endpoint has a different net regime from the current trajectory; it does not forecast count totals, individual risk, or operational actions.  `forecast_date` is `2026-09-29` and the frozen information cutoff is `2026-09-29T08:48:40Z`.  DRC is the sole forecast country.

The first four Sundays strictly after the forecast date are 4, 11, 18, and 25 October.  With the 26 September anchor, the leads are respectively `8`, `15`, `22`, and `29` days.  Each is a point-in-time classification, not the probability that a turn has occurred at any earlier time.

## Sources and safe-use filter

I read the newest numerical series, `data/processed/DRC_numerical_data_daily.csv`, and its metadata, `data/processed/DRC_numerical_data_daily_metadata.json`.  The metadata identifies the newest target values as 26 September (INSP report 135), with both confirmed-case and confirmed-death fields present.  I also read the newest qualitative material in `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, `data/pharma-summaries/pharma_summary.json`, and the four `data/web_research/*_summary.json` files; the latest spread and pharmaceutical screening run outputs are dated 28 September.  I read `data/processed/README_bdbv2026_mobility_data.md`, `data/raw/bdbv2026_mobility_data/data/cross-border-movements/README.md`, and its seven-row static passenger vector.  Finally, I used `reasoning/2026-09-22_turning-point-forecast.md` and `prior_forecasts/turning_points/2026-09-22.csv` only as prior forecast/calibration material.

Only high-level surveillance, response continuity, acceptance/access, reporting-quality, location-status, and static-mobility findings informed this forecast.  Mixed-source operational biological, diagnostic, laboratory, and clinical material was excluded.  I did not use non-DRC numerical series or use mobility as a time-varying transmission input.  The cross-border vector is static, covers only seven mapped points of entry, represents passengers entering Uganda rather than a complete DRC movement series, and therefore adds no quantitative DRC trend signal.

## Anchor and hand-derived reported dynamics

The latest date on or before the cutoff with either target cumulative field is **26 September 2026**.  The anchors are **8,067 cumulative reported confirmed cases** and **3,901 cumulative reported confirmed deaths**, both from that row of `DRC_numerical_data_daily.csv` (also recorded in the metadata).  These are anchor values only; the forecast probabilities concern differences in their reported new additions.

### Cases

For matched seven-day Saturday-to-Saturday intervals, the reported additions are:

| interval end | hand calculation | new reported confirmed cases | ratio to preceding interval |
|---|---:|---:|---:|
| 5 Sep | `6,604 - 6,041` | 563 | — |
| 12 Sep | `7,200 - 6,604` | 596 | `596 / 563 = 1.06` |
| 19 Sep | `7,672 - 7,200` | 472 | `472 / 596 = 0.79` |
| 26 Sep | `8,067 - 7,672` | 395 | `395 / 472 = 0.84` |

Thus additions have fallen for two consecutive matched weeks: from 596 to 472 to 395.  The newest weekly total is `395 / 596 = 0.66` of that two-week-old total.  Cumulative growth over the latest 14 days is `8,067 / 7,200 = 1.12`; using the log-growth summary, `r = ln(1.12) / 14 = 0.0081/day`, giving a doubling-time proxy `ln(2) / 0.0081 = about 86 days`.  The current read is **decelerating positive reported growth**, not a confirmed plateau or decline.  I did not derive an Rt proxy: a national confirmation-date series does not identify an onset-to-onset generation interval, and no such interval is needed for this shape forecast.

### Deaths

For the same matched intervals, the reported additions are:

| interval end | hand calculation | new reported confirmed deaths | ratio to preceding interval |
|---|---:|---:|---:|
| 5 Sep | `3,175 - 2,911` | 264 | — |
| 12 Sep | `3,475 - 3,175` | 300 | `300 / 264 = 1.14` |
| 19 Sep | `3,699 - 3,475` | 224 | `224 / 300 = 0.75` |
| 26 Sep | `3,901 - 3,699` | 202 | `202 / 224 = 0.90` |

The newest weekly death addition is `202 / 300 = 0.67` of that two-week-old total.  Latest-14-day cumulative growth is `3,901 / 3,475 = 1.12`; `r = ln(1.12) / 14 = 0.0083/day`, and `ln(2) / 0.0083 = about 84 days`.  Death reporting is likewise **decelerating but still positive**.  It is given more near-term inertia than cases because its reported timing can lag the case curve and is particularly vulnerable to later attribution/reconciliation; the death regime is nevertheless determined only from the death series above.

## Evidence balance and calibration

The short-term downward evidence is stronger than at the prior forecast: two consecutive declines in matched weekly additions occur for both series.  The latest spread-screening run says that the 25 and 26 September reports contained new confirmations in existing open health-zone episodes but **no newly affected health zone**.  This supports a higher plateau/decline probability than on 22 September, though ongoing reports in several existing areas preclude calling a national endpoint peak now.

There are countervailing forces.  The contextual material through 26 September describes incomplete reporting/alert entry and uneven community-engagement reporting, access/security constraints, and acceptance/referral barriers.  These can sustain transmission and can also produce delayed confirmations or deaths.  The NPI and pharmaceutical summaries show continuing response activities and high-level vaccination/health-service support, but their coverage and effectiveness are not demonstrated nationally; funding announcements and discrete activities are not assumed to change a national curve within four weeks.  Hence they modestly support a turn but do not justify a deterministic decline.

The chief confounder is **reported-data timing**.  A declining weekly total may be a true transmission change, but can also reflect delayed confirmation, incomplete alert entry, geographic reporting gaps, or later death reconciliation.  The same issues make a later reported reacceleration plausible even if underlying transmission has not sharply changed.  I therefore retain a 0.09–0.10 reacceleration component at every endpoint and make near-term death change less likely than case change.  No current-outbreak numeric figure from qualitative sources is mixed with the DRC daily series.

The 22 September DRC prior used a 19 September anchor and assigned `continued_trend` 0.65 (cases) and 0.73 (deaths) at its +1 endpoint, 27 September.  Its scheduled endpoint is not yet observable: the present numerical series stops on 26 September.  The available seven-day interim is nevertheless informative: additions fell from 472 to 395 for cases and from 224 to 202 for deaths.  I therefore reduced near-term continued-trend mass and increased plateau/peak-decline mass; I did not treat the interim as a completed backtest or claim the forecast was wrong.

## Probability method and CSV traceability

`continued_trend` means the current decelerating-but-positive reported regime persists.  `plateau`, `peak_decline`, and `reacceleration` are mutually exclusive endpoint outcomes; `any_substantial_change` is their hand-summed aggregate.  The following table is the direct source for every CSV probability.  Parentheses give `(continued_trend; any_substantial_change = plateau + peak_decline + reacceleration)`.

| metric | +1: 4 Oct | +2: 11 Oct | +3: 18 Oct | +4: 25 Oct |
|---|---|---|---|---|
| cases | `(0.45; 0.55 = 0.29 + 0.16 + 0.10)` | `(0.40; 0.60 = 0.30 + 0.20 + 0.10)` | `(0.39; 0.61 = 0.29 + 0.22 + 0.10)` | `(0.38; 0.62 = 0.27 + 0.25 + 0.10)` |
| deaths | `(0.56; 0.44 = 0.22 + 0.13 + 0.09)` | `(0.48; 0.52 = 0.25 + 0.18 + 0.09)` | `(0.44; 0.56 = 0.25 + 0.21 + 0.10)` | `(0.42; 0.58 = 0.24 + 0.24 + 0.10)` |

Judgment calls behind the allocations are: (1) two falling weekly additions and no newly affected zone shift probability to plateau/peak decline; (2) both series remain positive, existing-area reports continue, and limitations in coverage/effectiveness constrain the decline allocation; (3) the single-week confirmation cadence and reporting incompleteness keep plateau ahead of a clear decline at +1; (4) an additional 1–3 weeks permits a clear peak/decline to become visible, raising that subtype at later endpoints; and (5) deaths retain greater `continued_trend` mass at +1 because of timing and reconciliation uncertainty.  Small declines in later plateau mass do not force a monotone event path: a peak followed by decline may be clearer at a later endpoint.

Leading indicators for an update are: revision-stable matched weekly additions in the DRC series; whether the lower additions persist across two more matched weeks; new affected health-zone reports versus continued existing-zone-only activity; reporting completeness and reconciliation notices; response access/acceptance; and evidence that interventions achieved broad, sustained coverage.  Key uncertainty is whether the observed slowing is a transmission turn or a reporting artifact, especially for deaths.

## Self-check

The CSV has the exact requested header and 40 data rows: 2 metrics × 4 horizons × 5 events.  For each of the eight metric-horizon cells, the probability calculations printed in the table show both identities: `continued_trend + any_substantial_change = 1.00` and `any_substantial_change = plateau + peak_decline + reacceleration`, exactly to two decimals.  All values lie in `[0,1]`; all horizon dates are the required Sundays; and all values are endpoint, not cumulative-emergence, probabilities.
