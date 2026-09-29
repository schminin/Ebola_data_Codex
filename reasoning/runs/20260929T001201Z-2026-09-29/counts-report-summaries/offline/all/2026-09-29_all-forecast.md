# DRC Bundibugyo outbreak: reconciled population-level forecast

Run date: `2026-09-29`; shared issue time: `2026-09-29T08:48:40Z`. This is an offline, non-actionable forecast of national reported confirmed surveillance counts and population-level reporting and spread probabilities. It contains no operational biological, diagnostic, clinical, or response instructions.

## Evidence used and cutoff discipline

I read `data/processed/DRC_numerical_data_daily.csv` and its metadata, both Uganda processed files and their metadata, the newest available summaries in `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`, and the previous combined reasoning at `reasoning/2026-09-22_all-forecast.md`. I also compared the mounted 22 September forecast CSVs under `prior_forecasts/all/`. All figures current to this forecast come from those repository files and were published no later than the issue time; the DRC numerical series is the count authority.

The national series reaches 26 September with 8,067 confirmed cases and 3,901 confirmed deaths. The accompanying metadata identifies those fields as the latest values of the processed national series. The Uganda snapshot is much older (28 July): 20 confirmed cases, 2 confirmed deaths, 15 recorded imported cases and 5 recorded local cases; it is used only as an importation precedent, not as a DRC count input. The qualitative material records ongoing active transmission in North Kivu through 26 September, mobility/corridor concerns, and a prior DRC-to-Uganda cross-border episode. The late-September context also records weak community-engagement reporting in Ituri (9 of 28 health zones on 22 and 24 September), weak ambulance-movement reporting, access/logistics constraints, and some continued response and follow-up activity. These are reasons for wide reporting and spread uncertainty, not additions to the national confirmed totals.

The response summaries show local control, follow-up, and service-support activity, but do not provide a quantitative, in-window population-level effectiveness estimate that can be applied to this national series. I therefore allow a decline/plateau in the predictive scenarios from the reported trend and response context, but do not impose a pharmaceutical-effect parameter. I excluded any operational or clinical detail contained in the source material.

## Shared frame

- `forecast_date`: `2026-09-29`.
- DRC `anchor_date`: `2026-09-26`; anchor cases `8,067`; anchor deaths `3,901`.
- The first four Sundays strictly after the forecast date are 4, 11, 18, and 25 October 2026. Their `days_from_anchor` values are 8, 15, 22, and 29, respectively.
- The latest Sunday on or before forecast date is `2026-09-27`; it is the late-reporting cohort week-ending date.
- Neighbour set: Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia. No non-land-border country is included.

All CSV rows that carry the shared fields use precisely those dates and values.

## Current dynamics and reported-count scenarios

Using Sunday-to-Saturday-like comparable windows in the series, the manual differences are:

| Window ending Saturday | Cases | Deaths |
|---|---:|---:|
| 5 Sep | `6,604 - 6,100 = 504` | `3,175 - 2,950 = 225` |
| 12 Sep | `7,200 - 6,686 = 514` | `3,475 - 3,226 = 249` |
| 19 Sep | `7,672 - 7,258 = 414` | `3,699 - 3,510 = 189` |
| 26 Sep | `8,067 - 7,733 = 334` | `3,901 - 3,732 = 169` |

Four-window totals are `504+514+414+334 = 1,766` cases and `225+249+189+169 = 832` deaths, or 441.5 and 208 weekly, respectively. The latest week / preceding week ratios are `334/414 = 0.807` for cases and `169/189 = 0.894` for deaths. The corresponding log weekly rates are about `ln(0.807) = -0.214` and `ln(0.894) = -0.112`, implying crude reported-series halving times of `0.693/0.214 = 3.2` and `0.693/0.112 = 6.2` weeks if maintained. There is no serial-interval estimate in the repository, so I do not label a numerical Rt; the week-on-week renewal proxy is below one for both metrics. The latest cumulative reported death/case ratio is `3,901/8,067 = 0.484`, and the four-window increment ratio is `832/1,766 = 0.471`.

I constructed one hand-set, weighted predictive scenario ensemble for each metric. It retains a declining reported trend but includes plateau, rebound, and delayed/backlog paths; reporting ascertainment is held broadly stable during four weeks, while recoverable backlog is allowed in the near term. The output's 19 displayed percentile values are the ordered marginal summaries of that ensemble. The four central weekly increment paths are cases `360, 315, 275, 240` and deaths `182, 152, 128, 112`; +1 is an eight-day bridge and later values are seven-day increments. The modestly high +1 death/case ratio, `182/360 = 0.506`, admits near-term death-report catch-up; the later ratios `152/315 = 0.483`, `128/275 = 0.465`, and `112/240 = 0.467` return to the observed range.

Central cumulative arithmetic is pathwise:

- Cases: `8,067+360=8,427`; `+315=8,809`; `+275=9,084`; `+240=9,324`.
- Deaths: `3,901+182=4,083`; `+152=4,235`; `+128=4,363`; `+112=4,475`.

The +1 cumulative quantiles equal anchor plus their same-quantile new-count values exactly (for example case 5th percentile `8,067+190=8,257`; death 95th percentile `3,901+350=4,251`). Later cumulative quantiles are taken directly from the same joint paths, rather than created by adding marginal weekly quantiles; hence they remain non-decreasing and at least the anchor but do not mechanically equal sums of row quantiles. The case new-count 5th–95th range evolves from 190–670 (+1) to 45–615 (+4), and deaths from 90–350 to 10–305: accumulated cumulative uncertainty widens with horizon even as the decline scenarios place increasing mass at low weekly incidence.

These values are written to `forecasts/all/numbers/2026-09-29.csv`.

## Turning points, derived from the same scenarios

The baseline reported regime is decline: the latest weekly cases and deaths are below the preceding week. Each manual scenario path was classified from the endpoint at each horizon against that current reported regime: continued decline, net rebound, near-zero net change, or a peak followed by sustained decline. The following are the scenario probability masses in the order `continued_trend, plateau, peak_decline, reacceleration`; each vector sums to 1 by hand.

| Metric | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| Cases | `.55,.22,.07,.16` | `.50,.25,.08,.17` | `.46,.26,.10,.18` | `.43,.27,.12,.18` |
| Deaths | `.56,.23,.05,.16` | `.52,.25,.06,.17` | `.49,.26,.08,.17` | `.46,.27,.10,.17` |

For example, case +1 `any_substantial_change = .22+.07+.16 = .45`, and `continued_trend + any_substantial_change = .55+.45 = 1.00`. At case +4, `.27+.12+.18=.57` and `.43+.57=1.00`. The death calculations are analogous: +2 `.25+.06+.17=.48`, and `.52+.48=1.00`. This is a classification of every weighted count path, not a classification of the median alone; it is why plateau/rebound uncertainty rises even though the median reported increment falls. The 40 values appear in `forecasts/all/turning_points/2026-09-29.csv`.

## Cross-border spillover

The probability means at least one new officially confirmed BDBV case after the issue cutoff, whether imported or locally acquired, by each horizon. Uganda has the largest importation probability because the repository documents the realised earlier DRC-linked episode (including 15 imported and 5 local recorded cases in the Uganda numerical snapshot) and sustained movement concerns. South Sudan, Rwanda, Burundi, Tanzania, Central African Republic, and Republic of the Congo receive differing intermediate values according to their land-border connection, the active DRC border-proximate foci/corridors, including northern/eastern and river-connected risks, and the available evidence of response constraints. Angola and Zambia are low because the repository does not document an equivalent active proximal corridor signal. Current neighbour-specific surveillance capacity, exact current volumes of informal movement, and country-specific readiness were not available in the repository, so these are deliberately broad structured probability judgments rather than estimates of observed traffic.

The reported national decline enters these probabilities by restraining their four-week rise; the upper values still reflect active North Kivu and newly documented western/northern DRC concerns and incomplete visibility. For each country, local transmission is no more likely than an imported confirmation and both sequences are cumulative.

`ANY_NEIGHBOUR` uses a positively dependent shared-exposure assumption: regional movement and shared source-side reporting conditions make country events more correlated than independent. The manual aggregate values and country sums are:

| Event | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|
| Imported country sum | .331 | .633 | .992 | 1.385 |
| Imported ANY | .260 | .450 | .620 | .760 |
| Local country sum | .083 | .170 | .282 | .421 |
| Local ANY | .075 | .145 | .225 | .315 |

At every horizon each ANY value is no smaller than the largest country probability (Uganda: .100, .185, .270, .355 for importation; .030, .060, .095, .135 for local transmission) and no larger than the displayed sum. The 80 values are in `forecasts/all/spread/2026-09-29.csv`.

## Present-state underreporting

This is permanent non-confirmation up to the anchor date, not a backlog estimate. The evidence supports lower case ascertainment than death ascertainment: late detection and weak community-data submission mean cases can be missed before confirmation, while the high observed reported death/case ratio must not be treated as a complete outcome CFR because deaths among recent cases can still be pending. No repository line gives linked onset-to-confirmation delay distributions, current community-death share, true symptom-onset totals, or a measured never-tested suspected-case fraction, so those signals could not be separately quantified. I therefore use broad coherent reporting-rate distributions, informed by the cited access, community reporting, and follow-up gaps:

- Cases reporting-rate median `.460`, 5th–95th `.280–.700`; deaths `.580`, `.380–.780`.
- Cases underreporting median is `1-.460=.540`; factor is `1/.460=2.17` (rounded).
- Death underreporting median is `1-.580=.420`; factor is `1/.580=1.72` (rounded).

All other values are monotone transformations of the same 19-point reporting-rate distributions. For example, case reporting 50% interval `.360–.570` maps to underreporting `.430–.640` after endpoint reversal and to factor `1/.570=1.75` through `1/.360=2.78`; case 90% factor bounds are `1/.700=1.43` and `1/.280=3.57`. The equivalent death 50% factor range is `1/.680=1.47` to `1/.480=2.08`. The six rows are in `forecasts/all/underreporting/2026-09-29.csv`.

## Recent-week late reporting

This is the separate recoverable delay among reports that will eventually be confirmed. The cohort is symptom onsets/date of death in the week ending 27 September, for which the numerical series has reports through 26 September but not the Sunday; the source has no linked onset/death-date backfill table. I consequently use broad, fast-initial-catch-up distributions that retain a tail for the documented incomplete submissions, poor field access, and weak reporting. I could not assess an empirical delay shape, a daily current backlog, or metric-specific matching of reports to onset/death dates.

Case median scenario partition is exactly `.340 = .100 + .057 + .036 + .022 + .125`; its residuals are `.240, .183, .147, .125`. Death median partition is `.310 = .092 + .052 + .032 + .021 + .113`; residuals are `.218, .166, .134, .113`. The complete scenario ensemble satisfies that identity path by path; because CSV rows are percentile summaries of different scenario components, only the displayed medians are expected to add exactly. At every displayed percentile, residual fractions are non-increasing over +1 to +4 and do not exceed `unreported_this_week`.

These are reconciled with permanent ascertainment rather than added to it. At the medians, the implied share of the cohort's true cases reported by +1 is `.460 x (1-.240)=.350`, rising to `.460 x (1-.125)=.403` by +4; deaths are `.580 x (1-.218)=.454`, rising to `.580 x (1-.113)=.514`. Those values are below their eventual reporting rates, as required, and compatible with recoverable delay plus permanent non-reporting. The 18 rows are in `forecasts/all/future_underreporting/2026-09-29.csv`.

## Cross-deliverable reconciliation and prior comparison

Numbers forecast reported counts only. Stable permanent ascertainment is assumed over the four weeks; delayed reports are permitted and contribute to the near-term reported-count paths, which is why the +1 bands are not interpreted as pure incidence. The late-reporting partition makes the recent apparent decline less definitive, while the latest two observed weekly declines, not a claimed intervention effect, move the median trajectories downward. Death paths remain consistent with the reported death/case relationship while allowing a small initial catch-up premium. The turning-point probabilities are the same count-path weights, and the spillover trajectories use the same declining-but-active DRC source picture; their border differences add only corridor/precedent and preparedness uncertainty.

The previous 22 September forecast was anchored at 7,672 cases and 3,699 deaths and had a 27 September median of 8,172 and 3,939. It cannot be fully scored because the current national series ends on 26 September, but by then it had reached 8,067 and 3,901: one day before the prior target and below its central path. The newly observed 334 cases and 169 deaths in the most recent comparable week, versus the prior 414 and 189, support lowering the current central weekly paths and raising endpoint plateau/rebound uncertainty rather than asserting a resolved peak. The wider late-reporting and underreporting intervals retain the documented reporting constraints.

## Self-check

- Numbers: 16 rows; ordered integer intervals; all cumulative rows are at least anchors and non-decreasing by horizon; +1 cumulative equals anchor plus +1 new at every displayed percentile.
- Turning points: 40 rows; the two required probability identities hold at every metric-horizon, and each regime is based on its own new-count paths.
- Spread: 80 rows; all country probabilities are cumulative, local is no greater than imported, and every ANY value meets the maximum/sum bounds above.
- Underreporting: 6 rows; rate complements and reciprocals are coherent, including bound reversal.
- Late reporting: 18 rows; fractions are bounded, median partitions add exactly, and residual sequences decline at every percentile.

Together the five outputs are one mutually coherent frame: declining reported median counts, appreciable reporting-driven and endpoint uncertainty, permanently incomplete ascertainment separate from recoverable delay, and cumulative neighbour risks governed by the same still-active but slowing DRC source trajectory.
