# DRC 2026 Bundibugyo outbreak: complete forecast set

This is a non-actionable, population-level forecast of reported confirmed
counts, turning-point probabilities, cross-border spillover, present-state
ascertainment, and recoverable reporting delay. It contains no operational
biological or clinical implementation detail.

## Run, evidence, and reproducibility

- Forecast date: **2026-10-06**.
- Shared issue time / information cutoff: **2026-10-06T14:39:38Z**.
- Forecast country: **DRC**. Other countries appear only as spillover destinations.
- Current DRC figures come only from [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv), loaded once by [`reasoning/code/generate_2026-10-06_all_forecast.py`](code/generate_2026-10-06_all_forecast.py). Its companion metadata is [`data/processed/DRC_numerical_data_daily_metadata.json`](../data/processed/DRC_numerical_data_daily_metadata.json). No current DRC count was taken from the web.
- Uganda’s May–July precedent was read only from [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv) and [`numerical_data_uganda_numerical_values.csv`](../data/processed/uganda/numerical_data_uganda_numerical_values.csv): the frozen repository snapshot ends 2026-07-28 at 20 confirmed cases, 2 confirmed deaths, 15 imported cases, and 5 local cases.
- The newest repository qualitative evidence was searched and reused from [`data/context-summaries/context_summary.json`](../data/context-summaries/context_summary.json), [`data/npi-summaries/npi_summary.json`](../data/npi-summaries/npi_summary.json), [`data/pharma-summaries/pharma_summary.json`](../data/pharma-summaries/pharma_summary.json), and [`data/spread-summaries/spread_summary.json`](../data/spread-summaries/spread_summary.json). Their latest indexed evidence is dated 2026-10-03. The prior forecast is [`reasoning/2026-09-29_all-forecast-full_v5.md`](2026-09-29_all-forecast-full_v5.md), with prior CSVs under `prior_forecasts/`.
- External sources supplied methods or high-level context only: [Soci et al., reporting-delay adjustment and effective-reproduction-number monitoring](https://www.sciencedirect.com/science/article/pii/S175543651830166X) (published 2019; accessed 2026-10-06); [Gomes et al., mobility-informed international spreading risk](https://pubmed.ncbi.nlm.nih.gov/25642360/) (accessed 2026-10-06); [Grant et al., human-movement modelling for emerging-disease spread](https://pubmed.ncbi.nlm.nih.gov/30914669/) (accessed 2026-10-06); and the [WHO DRC 2026 outbreak overview](https://www.who.int/emergencies/situations/ebola-outbreak---drc-2026) (accessed 2026-10-06). These sources were not used to replace repository counts.
- The accepted same-date rerun is the `_v2` set. The generator is [`reasoning/code/generate_2026-10-06_all_forecast.py`](code/generate_2026-10-06_all_forecast.py); validation is [`reasoning/code/validate_2026-10-06_all_forecast.py`](code/validate_2026-10-06_all_forecast.py), which returned `all checks passed for 2026-10-06_full_v2.csv`.

## Shared frame

The processed DRC series ends on 2026-10-02, which is the latest date on or
before the issue cutoff with both required cumulative metrics. Therefore:

| item | value |
|---|---:|
| anchor date | 2026-10-02 |
| confirmed cases at anchor | 8,442 |
| confirmed deaths at anchor | 4,080 |
| current week ending | 2026-10-04 |

The first four Sundays strictly after the forecast date are:

| horizon | horizon date | days from anchor |
|---|---:|---:|
| +1 | 2026-10-11 | 9 |
| +2 | 2026-10-18 | 16 |
| +3 | 2026-10-25 | 23 |
| +4 | 2026-11-01 | 30 |

The +1 Numbers interval is the nine-day bridge from 2026-10-03 through
2026-10-11. Later new-count intervals are seven days. The land-border
neighbours are **Angola, Burundi, Central African Republic, Republic of the
Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia**.

## Observed dynamics and intervention assessment

The latest complete Sunday-to-Sunday reported increments from the repository
are:

| week ending | cases | deaths |
|---|---:|---:|
| 2026-09-06 | 586 | 276 |
| 2026-09-13 | 572 | 284 |
| 2026-09-20 | 475 | 222 |
| 2026-09-27 | 383 | 192 |

The latest complete-week case ratio is `383/475 = 0.81`; the corresponding
death ratio is `192/222 = 0.86`. These are report-date growth proxies, not
estimates of biological Rt. They correspond to approximate halving times of
3.2 and 4.8 weeks respectively if treated as constant weekly ratios. From
2026-09-27 to the 2026-10-02 anchor, the series adds 326 cases and 156 deaths
in five observed days, equivalent to 456.4 and 218.4 per seven days. The
partial week is therefore higher than the last complete week and is treated
as right-truncated rather than as a clean reversal.

The repository supports a mixed intervention interpretation: contact follow-up,
points-of-entry screening, community engagement, vaccination activity, and
response support plausibly suppress reported growth, but the same summaries
document uneven surveillance, insecurity, access constraints, community
resistance, logistics gaps, and incomplete reporting. I therefore include a
modest downward mean slope plus wide rebound and peak-decline mixtures. There
is no population-level pharmaceutical effect estimate in the allowed evidence
that can be separated from the broader response, so no standalone drug effect
is added; this avoids turning protocol-level material into a forecast input.

## Common reported-count ensemble

The generator uses 60,000 seeded paths (`SEED = 20261006`). It computes the
recent seven-day-equivalent rate as `observed increment × 7 / observed days`,
then draws a shared backlog multiplier and correlated metric-specific shocks.
The named judgement parameters are in the generator at lines 176–232:

- `backlog_median = 1.08`, `backlog_log_sd = 0.12`: near-term report catch-up
  applied to the partial-week report-date signal;
- case and death log-rate slopes `-0.045` and `-0.040` per later week;
- common log shock SD `0.095`, metric-specific SDs `0.115` and `0.105`;
- gamma-Poisson dispersions 38 for cases and 48 for deaths;
- scenario weights 0.66 continued trend, 0.20 rebound, and 0.14 peak-decline.

Cases and deaths share the common shock and use the observed recent report-date
death/case ratio `156/326 = 0.479` as the ratio anchor. This keeps the reported
death-to-case relationship coherent without converting reported counts into
true incidence. Each path generates new counts first and then constructs
`cumulative = anchor + cumulative pathwise sum`; quantiles are taken only
after that construction. The exact requested percentile mapping is defined by
`INTERVAL_COLS` and `QUANTILES` in the generator.

The central paths are:

| metric | +1 new | +2 new | +3 new | +4 new | +4 cumulative |
|---|---:|---:|---:|---:|---:|
| cases | 635 | 471 | 445 | 424 | 10,444 |
| deaths | 304 | 226 | 216 | 206 | 5,045 |

The Numbers file has 16 rows: [`numbers/2026-10-06_full_v2.csv`](../forecasts/all/numbers/2026-10-06_full_v2.csv). Its central cumulative paths are 9,077, 9,558, 10,014, and 10,444 cases, and 4,384, 4,615, 4,836, and 5,045 deaths. At +1, every cumulative percentile equals the anchor plus the corresponding new-count percentile. Later cumulative percentiles come from joint path sums, not sums of displayed quantiles. The cumulative 90% intervals widen from 8,854–9,406 to 9,926–11,149 cases and from 4,282–4,530 to 4,801–5,363 deaths. New-count intervals narrow in absolute size at first as the central rate declines, then stabilise; cumulative uncertainty widens because future count uncertainty accumulates.

## 1. Numbers

The complete output is [`forecasts/all/numbers/2026-10-06_full_v2.csv`](../forecasts/all/numbers/2026-10-06_full_v2.csv). It contains separately reported confirmed cases and confirmed deaths, with `new` and `cumulative` types. All output counts are non-negative integers, the cumulative paths are above the anchor and non-decreasing, and all 19 interval columns are ordered.

## 2. Turning points

The output is [`forecasts/all/turning_points/2026-10-06_full_v2.csv`](../forecasts/all/turning_points/2026-10-06_full_v2.csv). Turning points are classified from the same new-count paths as Numbers, after converting each interval to a seven-day-equivalent count. The current comparison levels are the central backlog-adjusted current rates: `456.4 × 1.08 = 492.9` cases and `218.4 × 1.08 = 235.9` deaths per seven days.

The named endpoint rules in the generator are: reacceleration when endpoint/current exceeds 1.10; plateau when it is within ±10%; peak-decline when it is below 0.90, a prior path point exceeded 1.10, and the subsequent path declined at every step; otherwise continued trend. Thus the classification uses the net endpoint and treats an up-then-down path ending near current as plateau, rather than classifying it from the largest value touched. At +1, peak-decline is zero because there is no earlier forecast point to establish a preceding peak.

Displayed regime probabilities are:

| metric / event | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|
| cases continued trend | 0.34 | 0.30 | 0.32 | 0.38 |
| cases plateau | 0.30 | 0.30 | 0.27 | 0.24 |
| cases peak decline | 0.00 | 0.11 | 0.18 | 0.18 |
| cases reacceleration | 0.36 | 0.29 | 0.23 | 0.20 |
| cases any substantial change | 0.66 | 0.70 | 0.68 | 0.62 |
| deaths continued trend | 0.33 | 0.31 | 0.31 | 0.38 |
| deaths plateau | 0.32 | 0.31 | 0.29 | 0.25 |
| deaths peak decline | 0.00 | 0.09 | 0.16 | 0.17 |
| deaths reacceleration | 0.35 | 0.29 | 0.24 | 0.20 |
| deaths any substantial change | 0.67 | 0.69 | 0.69 | 0.62 |

The probabilities are point-in-time endpoint probabilities and therefore need
not be monotone. In the CSV, `continued_trend + any_substantial_change = 1`
and `any_substantial_change = plateau + peak_decline + reacceleration` after
the required two-decimal display construction.

## 3. Spillover

The output is [`forecasts/all/spread/2026-10-06_full_v2.csv`](../forecasts/all/spread/2026-10-06_full_v2.csv). For each path and destination, the future cumulative case increment `E_i(k)` is converted to an imported-case probability

`p_i(k) = 1 - exp[-h_i E_i(k)]`,

where `h_i = 0.00010 × movement_weight_i × (1 - 0.35 × preparedness_i) × lognormal_noise_i`. The movement weights and preparedness priors are explicit dictionaries in the generator. Uganda receives the largest weight because the repository documents the May–July cross-border importation precedent and continuing eastern movement; South Sudan is next because Dungu is a recent DRC hotspot bordering South Sudan; Rwanda, Burundi, and Tanzania receive intermediate weights because of eastern proximity and movement corridors. Central African Republic reflects northern proximity; Republic of the Congo, Angola, and Zambia receive lower weights because the evidence provides less direct active-corridor signal. These are structural priors, not live movement measurements.

Local transmission is the imported probability multiplied by a destination-specific local-establishment share, always ≤1 and lower where preparedness is higher. `ANY_NEIGHBOUR` is computed pathwise as `1 - product_i(1-p_i)` under conditional independence of residual destination events given the shared DRC path. This shares DRC trajectory uncertainty across neighbours while avoiding an unjustified perfect-correlation assumption. The union values therefore satisfy the requested max/sum bounds.

At +4, the imported/local probabilities are: Angola 0.027/0.003; Burundi 0.122/0.025; Central African Republic 0.104/0.020; Republic of the Congo 0.045/0.006; Rwanda 0.133/0.028; South Sudan 0.193/0.052; Tanzania 0.104/0.019; Uganda 0.206/0.059; Zambia 0.022/0.002; and `ANY_NEIGHBOUR` 0.639/0.197. Drivers not assessable are current bilateral movement volume, destination-specific surveillance sensitivity, and comparable live preparedness measurements for every neighbour; hazard noise and the explicit structural weights preserve that uncertainty.

## 4. Present-state underreporting

The output is [`forecasts/all/underreporting/2026-10-06_full_v2.csv`](../forecasts/all/underreporting/2026-10-06_full_v2.csv). It covers true cases by symptom onset and deaths by date of death up to the anchor that never become confirmed reports. Pending reports are excluded and handled in the next section.

The triangulation points to incomplete and uneven ascertainment: the repository
documents delayed initial detection, community deaths captured retrospectively,
weak or incomplete contact follow-up, incomplete reporting from some health
zones, community resistance affecting alerts and death ascertainment, access
and security barriers, and late confirmation of deaths. Counter-signals include
ongoing alert investigation, contact listing, border surveillance, response
partner support, and continuing report flow. I could not assess a national
onset-linked line list, a complete community-death denominator, all suspected
cases never tested, or national care-seeking completeness.

The code draws one logit-normal reporting-rate distribution per metric:
`cases: median parameter 0.47, logit SD 0.45`; `deaths: 0.57, 0.40`. It then
transforms the same draws into `reporting_rate`, `1-reporting_rate`, and
`1/reporting_rate`, with bounds reversed where appropriate. The displayed
medians are: cases reporting 0.470, underreporting 0.530, factor 2.13; deaths
reporting 0.570, underreporting 0.430, factor 1.75. The observed cumulative
death/case ratio is `4,080/8,442 = 0.483`; applying the separate median
reporting rates gives a coherence check for the implied true ratio of
`0.483 × 0.470/0.570 = 0.399`. This does not change the reported-count
forecast.

## 5. Recent-week late reporting

The output is [`forecasts/all/future_underreporting/2026-10-06_full_v2.csv`](../forecasts/all/future_underreporting/2026-10-06_full_v2.csv). The cohort is the seven days ending 2026-10-04. Because the repository has report-date cumulative totals rather than an onset/death-date line list, the delay distribution is explicitly structured rather than estimated as observed.

For eventually reported cohort members, the generator draws the currently
unreported share `u` from beta distributions with mean/SD 0.60/0.11 for cases
and 0.64/0.11 for deaths. Conditional on `u`, a Dirichlet allocation assigns
the eventual reports to weeks +1 through +4 and a residual after +4:

- cases: `[0.15, 0.10, 0.06, 0.03, 0.66] × u`;
- deaths: `[0.14, 0.10, 0.08, 0.04, 0.64] × u`.

Every simulated path therefore satisfies exactly
`u = late_1 + late_2 + late_3 + late_4 + residual_4` and
`residual_k = u - sum(late_1..late_k)`. The data cannot distinguish a real
incidence dip from report right-truncation and provide no onset-specific delay
histogram, so those signals remain unassessed.

Displayed medians are:

| metric | unreported now | late +1 | late +2 | late +3 | late +4 | still after +4 |
|---|---:|---:|---:|---:|---:|---:|
| cases | 0.603 | 0.087 | 0.057 | 0.033 | 0.015 | 0.395 |
| deaths | 0.645 | 0.086 | 0.061 | 0.048 | 0.022 | 0.409 |

## Cross-deliverable reconciliation

1. **Numbers ↔ turning points.** Both are generated from the same 60,000
   path ensemble. Turning-point regimes are summed over path classifications,
   separately for cases and deaths; no median-only classification is used.
2. **Numbers ↔ underreporting.** Numbers forecast reported confirmed counts.
   Ascertainment is held stable over the four-week window, apart from the
   explicit near-term backlog multiplier. Present underreporting does not
   inflate the Numbers file. Separate case/death reporting-rate distributions
   and the shared recent death/case report ratio preserve metric coherence.
3. **Late reporting ↔ underreporting.** Permanent non-reporting and
   recoverable delay are separate partitions. Using median reporting rates,
   the implied share of this cohort eventually reported by +k is
   `reporting_rate × (1 - still_unreported_k)`: cases **0.230, 0.259, 0.275,
   0.284** and deaths **0.255, 0.292, 0.321, 0.337** for +1 through +4.
   These are plausible structured nowcast quantities, not observed line-list
   completeness.
4. **Late reporting ↔ Numbers.** The backlog multiplier raises the report-date
   rate entering the +1 interval. Late reports arriving during the forecast
   window are therefore part of Numbers and are not added again as permanent
   underreporting. The recent report-date dip is interpreted as partly
   right-truncated.
5. **Spillover ↔ the rest.** Spillover uses the same anchor and the same
   future DRC case increments as Numbers. The neighbour-specific weights encode
   the repository’s Uganda precedent, the Dungu/South Sudan border signal,
   eastern corridors, and lower-information southern/western routes. The
   shared case-path mixture carries the DRC trajectory uncertainty into every
   destination probability.

## Prior-forecast comparison

The mounted 2026-09-29 prior anchored at 8,067 cases and 3,901 deaths and had
central new-count paths of 474, 374, 361, 346 cases and 242, 194, 186, 179
deaths. By this run’s 2026-10-02 anchor, the repository had added 375 cases and
179 deaths over six calendar days from the prior anchor, while the last
complete weekly additions had fallen to 475 then 383 cases and 222 then 192
deaths. This run raises the +1 bridge to 635 cases and 304 deaths because the
new bridge is nine days and the partial-week rate is higher after explicit
right-truncation/backlog treatment; it then retains a declining central path.
Present reporting-rate medians remain close to the prior (cases 0.479 to
0.470; deaths 0.580 to 0.570), while the late-reporting medians are somewhat
lower (cases 0.624 to 0.603; deaths 0.686 to 0.645) to reflect the later,
report-date-only frame and broader evidence of unresolved surveillance gaps.

## Self-check and handoff

- Numbers: 16 rows; exact requested header; non-negative integer intervals;
  cumulative ≥ anchor and non-decreasing; +1 cumulative equals anchor plus
  +1 new at every displayed percentile.
- Turning points: 40 rows; cases/deaths new-series regimes;
  `continued_trend + any_substantial_change = 1` and the three component
  regimes sum to `any_substantial_change`.
- Spillover: 80 rows; cumulative probabilities non-decreasing, local ≤
  imported, and `ANY_NEIGHBOUR` within the max/sum bounds.
- Underreporting: 6 rows; coherent monotone transforms of one distribution per
  metric.
- Late reporting: 18 rows; fractions are bounded, residuals are non-increasing
  and no greater than current unreported, and the pathwise identities hold
  before separate percentile display.

The five CSVs are mutually coherent under the explicit stable-ascertainment,
right-truncation/backlog, common-count-path, and conditional-neighbour-
dependence assumptions documented above.
