# 2026-09-29 consolidated DRC forecast — Bundibugyo outbreak

This is a non-actionable, population-level forecast set for reported confirmed cases and deaths in the Democratic Republic of the Congo (DRC), endpoint dynamics, cross-border spillover, present-state ascertainment, and recoverable reporting delay. It uses the repository’s frozen surveillance data for all current DRC counts. It does not include operational biological, laboratory, diagnostic, treatment-protocol, dosing, or clinical implementation material.

## Run, information cutoff, and reproducibility

- Forecast date: **2026-09-29**.
- Shared issue time / information cutoff: **2026-09-29T08:48:40Z**.
- Forecast country: **DRC only**. The other countries appear only as destinations in the spillover file.
- Current-count source: [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv), loaded once by [`reasoning/code/generate_2026-09-29_all_forecast.py`](code/generate_2026-09-29_all_forecast.py). Its metadata is [`data/processed/DRC_numerical_data_daily_metadata.json`](../data/processed/DRC_numerical_data_daily_metadata.json). The metadata links the latest row to the INSP situation-report page [`SitRep N135`](https://insp.cd/sitrep-n135-mve-bdbv-26-09-2026/) and PDF [`26 September 2026 report`](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_135_26_09_2026.pdf), published 2026-09-27. No current DRC count was taken from the web.
- Uganda’s repository-only spillover precedent was read from [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv), [`numerical_data_uganda_numerical_values.csv`](../data/processed/uganda/numerical_data_uganda_numerical_values.csv), and [`numerical_data_uganda_metadata.json`](../data/processed/uganda/numerical_data_uganda_metadata.json). That frozen snapshot ends 2026-07-28 at 20 confirmed cases, 2 confirmed deaths, 15 imported cases, and 5 local cases; it was not used as a current DRC count.
- Latest qualitative repository evidence was read from [`context_summary.json`](../data/context-summaries/context_summary.json), [`spread_summary.json`](../data/spread-summaries/spread_summary.json), [`npi_summary.json`](../data/npi-summaries/npi_summary.json), and [`pharma_summary.json`](../data/pharma-summaries/pharma_summary.json), with run summaries dated 2026-09-26 or 2026-09-28. Relevant high-level signals include weak reporting/ambulance visibility in Ituri, access and security constraints in North Kivu and Bas-Uele, community resistance affecting death ascertainment, the new Dungu activity near South Sudan, continued surveillance and vaccination activity, and uneven preparedness/logistics. These qualitative summaries were not converted into operational instructions.
- External, non-actionable method/context sources were accessed 2026-09-29: [Soci et al., reporting delays and effective reproduction number in DRC Ebola](https://www.sciencedirect.com/science/article/pii/S175543651830166X) (2019); [Gomes et al., mobility-informed international spreading risk](https://pubmed.ncbi.nlm.nih.gov/25642360/) (2014); [mobility models in the DRC Ebola setting](https://pubmed.ncbi.nlm.nih.gov/36707191/) (2023); [Chamla et al., BDBV stochastic modelling and spillover context](https://pubmed.ncbi.nlm.nih.gov/42349475/) (2026); and the [WHO DRC 2026 outbreak overview](https://www.who.int/emergencies/situations/ebola-outbreak---drc-2026) (accessed 2026-09-29). They supplied modelling context only. I did not use an external current-outbreak count.
- The generated CSVs are the v5 rerun after correcting two implementation checks (the first attempted run left an incomplete Numbers file; the complete v5 set is the handoff):
  - [`forecasts/all/numbers/2026-09-29_full_v5.csv`](../forecasts/all/numbers/2026-09-29_full_v5.csv)
  - [`forecasts/all/turning_points/2026-09-29_full_v5.csv`](../forecasts/all/turning_points/2026-09-29_full_v5.csv)
  - [`forecasts/all/spread/2026-09-29_full_v5.csv`](../forecasts/all/spread/2026-09-29_full_v5.csv)
  - [`forecasts/all/underreporting/2026-09-29_full_v5.csv`](../forecasts/all/underreporting/2026-09-29_full_v5.csv)
  - [`forecasts/all/future_underreporting/2026-09-29_full_v5.csv`](../forecasts/all/future_underreporting/2026-09-29_full_v5.csv)
- Validation is implemented in [`reasoning/code/validate_2026-09-29_all_forecast.py`](code/validate_2026-09-29_all_forecast.py); it returned `all checks passed` for all five files.

## Shared frame

The latest DRC row on or before the cutoff containing each required metric is 2026-09-26. The shared anchor is therefore:

| item | value |
|---|---:|
| anchor date | 2026-09-26 |
| confirmed cases | 8,067 |
| confirmed deaths | 3,901 |
| current week ending | 2026-09-27 |

The first four Sundays strictly after the forecast date are:

| horizon | horizon date | days from anchor |
|---|---:|---:|
| +1 | 2026-10-04 | 8 |
| +2 | 2026-10-11 | 15 |
| +3 | 2026-10-18 | 22 |
| +4 | 2026-10-25 | 29 |

The +1 Numbers interval is the eight-day bridge from 2026-09-27 through 2026-10-04. Each later `new` interval is seven days. This distinction is encoded as `INTERVAL_DAYS = [8, 7, 7, 7]`; `days_from_anchor` remains `[8, 15, 22, 29]` in every file that carries it.

The land-border neighbour set is exactly: **Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia**. `ANY_NEIGHBOUR` is their union probability.

## Common count ensemble

The report-date DRC series shows the following Sunday-to-Sunday increases, calculated directly from the processed CSV:

| week ending | cases | deaths |
|---|---:|---:|
| 2026-08-30 | 516 | 270 |
| 2026-09-06 | 586 | 276 |
| 2026-09-13 | 572 | 284 |
| 2026-09-20 | 475 | 222 |

The latest six observed days, 2026-09-21 through 2026-09-26, add 334 cases and 169 deaths. The observed case rate fell from 572 to 475 between the last two complete weeks, a weekly growth/Rt-like proxy of `475 / 572 = 0.83` (a decline with an approximate halving time of `ln(2)/|ln(0.83)| = 3.7 weeks`). The death proxy fell from 284 to 222, `0.78` (approximate halving time 2.8 weeks). The latest six-day data are right-truncated; multiplying by `7/6` gives 390 cases and 197 deaths before a backlog adjustment. A current-week reporting dip is therefore not treated as a clean epidemiological turning point.

The generator uses 60,000 seeded paths. Its named parameters are:

1. `backlog_median = 1.12` and `backlog_log_sd = 0.14`: a lognormal multiplier on the partial-week 7-day equivalent, representing the likely missing Sunday report and near-term reporting catch-up. It is a reporting parameter, not a claim about biological transmission.
2. The central latent reported-rate trajectory starts from the backlog-adjusted partial week and has log slopes `-0.045` per later week for cases and `-0.040` for deaths. A common normal shock makes the two metrics move together; metric-specific noise is 0.12 for cases and 0.11 for deaths.
3. A 0.18 probability of a rebound path applies multipliers `[0.90, 1.06, 1.20]` after the first interval; a separate 0.16 probability of a peak-then-decline path applies `[1.25, 0.91, 0.75, 0.62]` to cases and `[1.22, 0.92, 0.78, 0.66]` to deaths. The labels are not copied into the Turning Points file: they only perturb the same Numbers paths, which are classified afterward.
4. Counts are Gamma-Poisson / negative-binomial draws with dispersion 35 for cases and 45 for deaths. For deaths, a shared lognormal report-scale ratio has median 0.505 and log standard deviation 0.10, normalized around the current observed death-to-case relationship. The observed cumulative CFR at the anchor is `3,901 / 8,067 = 0.483`; the central future weekly reported death-to-case ratios remain about 0.51, not an independently chosen death trajectory.

For every path and horizon, cumulative count is generated as `anchor + sum(new intervals)`. Quantiles are then calculated from the joint paths, rather than added across separately reported quantiles. The central paths are:

| metric | +1 new | +2 new | +3 new | +4 new | +4 cumulative median |
|---|---:|---:|---:|---:|---:|
| cases | 474 | 374 | 361 | 346 | 9,642 |
| deaths | 242 | 194 | 186 | 179 | 4,710 |

The cumulative central values are 8,541, 8,923, 9,291, 9,642 cases and 4,143, 4,340, 4,528, 4,710 deaths. Intervals widen with horizon because independent future count uncertainty accumulates through the running sum; all cumulative quantiles stay at or above their anchor and are non-decreasing.

## 1. Numbers

The Numbers file has the exact requested 16 rows: cases/deaths × new/cumulative × four horizons. Its interval columns are the 5th through 95th percentiles in the requested order. At +1, each cumulative quantile is exactly the corresponding anchor plus the +1 new quantile; from +2 onward, cumulative quantiles are taken from pathwise sums and are not treated as sums of quantiles. All values are non-negative integers.

The +4 central 90% ranges are 9,083–10,505 for cumulative cases and 4,422–5,161 for cumulative deaths. The larger width at +4 reflects both accumulating reporting-count noise and the deliberately retained rebound/peak-decline mixture.

## 2. Turning points

Turning-point regimes are assigned separately for cases and deaths from the same simulated `new` paths used in Numbers. For each horizon, the path’s new count is converted to a seven-day-equivalent level using the interval duration. The current comparison levels are the median backlog-adjusted partial-week rates: approximately 436 cases and 221 deaths per seven days.

The named endpoint rules are: `reacceleration` if the endpoint is more than 10% above current; `plateau` if it is within ±10%; `peak_decline` if it is more than 20% below current and the path has first exceeded current by 10%; otherwise `continued_trend`. Thus an up-then-down path is peak-decline only when the endpoint is both lower and preceded by the required peak. These are endpoint classifications, not classifications of cumulative counts.

The resulting `any_substantial_change` probabilities are:

| metric | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|
| cases | 0.58 | 0.49 | 0.50 | 0.49 |
| deaths | 0.59 | 0.51 | 0.49 | 0.51 |

Each is the sum of the path weights for plateau, peak-decline, and reacceleration; `continued_trend` is its displayed complement. The probabilities are not forced to be monotone because they are point-in-time endpoint probabilities.

## 3. Spillover

Spillover is cumulative probability of at least one new officially confirmed event after the cutoff and by each horizon. `imported_case` is used in the prompt’s broad sense, including countries with prior cases; `local_transmission` is a confirmed case acquired within the destination country.

The method uses each Numbers case path’s cumulative forecast increment `E_k`. For neighbour `i`, the conditional importation probability is `1 - exp(-h_i E_k)`, with

`h_i = 0.00012 × LogNormal(0, 0.20) × movement_weight_i × (1 − 0.35 × preparedness_score_i)`.

The weights are named structural judgements, not observed current counts: Uganda 1.45, South Sudan 1.20, Rwanda 0.92, Burundi 0.78, Tanzania 0.72, Central African Republic 0.62, Republic of the Congo 0.32, Angola 0.18, and Zambia 0.16. They reflect the DRC-to-Uganda importation precedent in the repository, active eastern/northern corridors, Dungu’s South Sudan border, proximity, and less direct corridors. Preparedness scores range from 0.55 for Uganda to 0.82 for Zambia and represent uncertainty-weighted control/preparedness priors, not a claim about a current operational status.

Local transmission is the imported probability multiplied by `min(0.55, 0.12 + 0.22 × movement_weight + 0.08 × (1 − preparedness_score))`, so it is always no greater than importation. Conditional on a shared DRC path, neighbour events are treated as independent for the union calculation, producing `ANY_NEIGHBOUR = 1 − product_i(1 − p_i)` pathwise. This is a simplifying dependence assumption: common DRC trajectory uncertainty is shared through the path, while residual destination-specific events are conditionally independent. It guarantees the requested bounds after aggregation.

At +4, the individual imported/local probabilities are: Angola 0.026/0.005; Burundi 0.109/0.034; Central African Republic 0.089/0.025; Republic of the Congo 0.046/0.010; Rwanda 0.134/0.047; South Sudan 0.164/0.067; Tanzania 0.104/0.032; Uganda 0.206/0.098; and Zambia 0.022/0.004. `ANY_NEIGHBOUR` is 0.604 for imported case and 0.279 for local transmission. The file’s probabilities are non-decreasing over horizons, and local transmission is no greater than imported case for every neighbour and horizon.

Drivers not assessable from the available evidence include current bilateral movement volumes, destination-specific active surveillance sensitivity, and comparable live preparedness measurements for all nine neighbours. Those gaps are represented by the hazard uncertainty and broad structural weights rather than filled with invented data.

## 4. Present-state underreporting

The present-state distribution concerns reports that never arrive as confirmed, not reports that are pending. I used one logit-normal reporting-rate distribution per metric and transformed the same draws:

- cases: median reporting rate 0.479, so median underreporting rate 0.521 and factor 2.09;
- deaths: median reporting rate 0.580, so median underreporting rate 0.420 and factor 1.72.

The central rates imply an underlying CFR of approximately `0.483 × (0.479 / 0.580) = 0.397` if the reporting-rate relationship is applied to the observed cumulative CFR. This is the consistency link between the separate case and death ascertainment distributions; it does not alter the reported-count forecast.

Signals supporting incomplete ascertainment are weak and uneven community-alert reporting in Ituri, weak ambulance/referral visibility, access and security constraints, community resistance affecting burials and death ascertainment, refusals of transfer, and incomplete visibility of suspected cases. Signals supporting some ascertainment include ongoing alert investigation, contact follow-up, points-of-control activity, and continuing response coverage. I could not assess a national line list by symptom onset/date of death, the complete community-death denominator, all suspected cases never tested, or national contact-follow-up completeness. Therefore the intervals are intentionally broad.

## 5. Recent-week late reporting

The recent cohort ends **2026-09-27**. Because the repository has DRC cumulative report-date totals rather than a line list linking onset/death dates to report dates, I use a structured delay scenario rather than pretending to estimate an observed delay distribution.

For cases, the current recoverable-delay share `u` has mean 0.62 and standard deviation 0.10; for deaths, mean 0.68 and standard deviation 0.10. Conditional on `u`, the Dirichlet mean allocations over weeks +1 to +4 and the residual after +4 are:

- cases: `[0.11, 0.07, 0.04, 0.02, 0.38] × u`;
- deaths: `[0.12, 0.08, 0.06, 0.03, 0.39] × u`.

Thus the median current unreported fractions are 0.624 for cases and 0.686 for deaths. Median incremental late-report fractions are cases 0.106, 0.066, 0.036, 0.016 and deaths 0.116, 0.076, 0.056, 0.026 over +1 to +4. Median residual fractions after +4 are 0.379 cases and 0.389 deaths. Every simulated path satisfies exactly `u = late_1 + late_2 + late_3 + late_4 + residual_4` and `residual_k = u − cumulative late through k`; displayed quantiles satisfy the required ordering and non-increasing residual property, while quantile identities are only approximate after independent percentile display rounding.

The right-truncation magnitude is the main recent-week uncertainty. The available data cannot distinguish how much of the partial-week dip is a real incidence decline from delayed report entry, and it does not provide onset-specific delay histograms, so those signals remain explicitly unassessed. The `late_report_fraction` mass expected within +1 to +4 is part of the future report-date counts in Numbers; it is not added again as permanent underreporting.

## Cross-deliverable reconciliation

1. **Numbers ↔ Turning Points.** Both are generated from the same 60,000 joint cases/deaths path ensemble. Turning-point probabilities sum path weights after classifying each metric’s `new` curve at each horizon; no median-only classification is used.
2. **Numbers ↔ Underreporting.** Numbers forecast reported confirmed counts. Ascertainment is held stable over the four-week window in the count model, except for the explicit near-term reporting/backlog multiplier. The underreporting distributions describe the present state and do not inflate the Numbers output. Cases and deaths retain separate reporting rates, while the reported death-to-case path remains near the observed 0.483 relationship.
3. **Late reporting ↔ Underreporting.** Permanent non-reporting and recoverable delay are separate partitions. Using the median reporting rates, the implied share of the cohort reported by +k is `reporting_rate × (1 − still_unreported_k)`: cases **0.234, 0.268, 0.287, 0.297** and deaths **0.253, 0.301, 0.336, 0.354** for +1 through +4. These are plausible given the broad surveillance/access constraints and are not interpreted as observed line-list completeness.
4. **Late reporting ↔ Numbers.** The current six-day report increment is adjusted by the explicit 1.12 backlog median before future report-date count paths are drawn. Thus expected catch-up enters the +1 report-date interval. The recent dip is interpreted as partly right-truncated, not as proof of a sharp peak or decline.
5. **Spillover ↔ the rest.** Spillover uses the same DRC case paths and anchor as Numbers. Higher weights for Uganda, South Sudan, Rwanda, Burundi, and Tanzania reflect the repository’s importation precedent, eastern/northern proximity and active corridors; Dungu’s new activity raises the South Sudan read. The broader DRC forecast mass and its rebound/decline mixture flow into each neighbour’s cumulative hazard.

## Prior-forecast comparison

The mounted 2026-09-22 prior used a DRC anchor of 7,672 cases and 3,699 deaths and central weekly paths of roughly 540, 530, 520, 510 cases and 260, 255, 250, 245 deaths. By this run’s 2026-09-26 anchor, the repository had observed 8,067 cases and 3,901 deaths; the complete weekly case additions had fallen to 572 and then 475, and deaths to 284 and then 222. The new forecast therefore lowers the central reported additions to 474, 374, 361, 346 cases and 242, 194, 186, 179 deaths, adds the explicit right-truncation/backlog treatment, and narrows the scope to DRC as required here. The prior’s broader country set and aggregate conventions were not carried over; the current spillover set is the exact nine-country land-border set in the task.

## Self-check and handoff

- Numbers: 16 rows; non-negative integer intervals; cumulative values at least the anchor and non-decreasing; +1 cumulative quantiles equal anchor plus +1 new quantiles.
- Turning Points: 40 rows; case/death new-series regimes; `continued_trend + any_substantial_change = 1.00`; `any_substantial_change = plateau + peak_decline + reacceleration` after two-decimal construction.
- Spillover: 80 rows; cumulative non-decreasing probabilities; local ≤ imported; `ANY_NEIGHBOUR` satisfies max-neighbour ≤ ANY ≤ min(1, sum-neighbours).
- Underreporting: 6 rows; one common draw distribution per metric transformed into reporting rate, complement, and reciprocal.
- Late reporting: 18 rows; fractions in [0,1]; residuals non-increasing and no greater than current unreported fractions; scenario identities hold before display quantiles.
- Shared dates and horizons are consistent across all files. The five files are mutually coherent under the stable-ascertainment, explicit-backlog, common-count-path, and conditional-neighbour-dependence assumptions documented above.
