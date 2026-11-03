# DRC Bundibugyo outbreak: complete forecast set, 2026-11-03

This is a non-actionable, population-level forecast of reported confirmed counts, turning points, cross-border spillover, permanent underreporting, and recoverable reporting delay. It excludes operational biological and clinical implementation detail.

## Run, evidence boundary, and reproducibility

- Forecast date: **2026-11-03**. Frozen information cutoff: **2026-11-03T00:50:55Z**.
- Current-outbreak case and death figures come only from [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv). The Uganda importation precedent comes only from [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv), whose series ends 2026-07-28 at 20 cumulative confirmed cases. No web count was substituted for either repository series.
- Qualitative repository evidence was read from the newest available context, spread, NPI, and pharma summaries: `data/context-summaries/context_summary.json` and `context_run_2026-09-26.json`; `data/spread-summaries/spread_summary.json` and `run_output_2026-09-28.json`; `data/npi-summaries/npi_summary.json`; and `data/pharma-summaries/pharma_summary.json` and `run_output_2026-09-28.json`. These were used only for high-level surveillance, response, access, and reporting context.
- Generator: [`reasoning/code/generate_2026-11-03_all_forecast.py`](code/generate_2026-11-03_all_forecast.py), standard-library Python, fixed seed `20261103`, 100,000 paths. Validator: [`reasoning/code/validate_2026-11-03_all_forecast.py`](code/validate_2026-11-03_all_forecast.py). The generator loads the DRC series and Uganda series once, derives one shared frame, generates one joint count-path set, and reuses it for Numbers, Turning points, and Spillover.
- Public, non-actionable context used: WHO's 20 August 2026 rapid risk assessment described very high risk in DRC and high risk in neighbouring countries, while noting surveillance expansion alongside insecurity, capacity, and information gaps ([WHO RRA, published 2026-08-20, accessed 2026-11-03](https://www.who.int/publications/m/item/who-rapid-risk-assessment-ebola-disease-caused-by-bundibugyo-virus--democratic-republic-of-the-congo-v4)). WHO's October 2026 epidemiological summary described continued transmission and exportation beyond neighbouring countries ([WHO WER 101-41, published 2026-10-16, accessed 2026-11-03](https://www.who.int/publications/journals/weekly-epidemiological-record/wer101-41/)). For methods, CDC's public nowcasting overview explains right truncation and the need for event-date/report-date delay information ([CDC Nowcasting, published 2026-01-30, accessed 2026-11-03](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html)). These web sources provide context or method only; current DRC/Uganda figures remain repository-derived.
- A prior forecast was mounted at [`reasoning/2026-10-27_all-forecast-full.md`](2026-10-27_all-forecast-full.md), with prior CSVs under `prior_forecasts/all/`; it was compared below and not copied.

## Shared frame

The latest eligible DRC record on or before the cutoff is **2026-10-31**, with **10,467 confirmed cases** and **5,103 confirmed deaths**. This is the shared anchor for both metrics. The first four Sundays strictly after the forecast date are:

| horizon | horizon date | days from anchor |
|---|---|---:|
| +1 | 2026-11-08 | 8 |
| +2 | 2026-11-15 | 15 |
| +3 | 2026-11-22 | 22 |
| +4 | 2026-11-29 | 29 |

The latest Sunday on or before the forecast date is **2026-11-01**, so this is the late-reporting `current_week_ending`. The +1 through +4 late-reporting week endings are the same four horizon dates. The DRC series has a missing cumulative case/death record on 7–8 October and a missing death value on 30 October; these are treated as missing surveillance values, not zeros. The anchor uses the last non-missing cumulative values on 31 October.

Recent report-date dynamics are mild decline or near-plateau rather than clear biological turning points. The latest seven-day bridge is **503 cases** and **262 deaths** (10/24 to 10/31), versus **509 cases** and **280 deaths** in the preceding bridge. Thus the weekly growth ratios are `503/509 = 0.988` for cases and `262/280 = 0.936` for deaths; log-rate proxies are about −0.0017 and −0.0094 per day. Because both ratios are below one, a positive doubling time is not defined; the equivalent noisy half-time proxies are about 410 days for cases and 74 days for deaths. These are report-date diagnostics, not direct Rt estimates, and the missing/revised records and right truncation make the death decline especially uncertain.

The neighbour set is **Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia**. Only these DRC land-border neighbours enter Spillover; isolated imported or medevac cases in non-neighbours do not alter the set.

## 1. Reported confirmed numbers

Output: [`forecasts/all/numbers/2026-11-03_full_v5.csv`](../forecasts/all/numbers/2026-11-03_full_v5.csv). It has 16 rows: cases/deaths × new/cumulative × four horizons. The central 90% intervals (`lo90`–`hi90`) and medians are:

| metric | quantity | +1 | +2 | +3 | +4 |
|---|---|---:|---:|---:|---:|
| cases | new | 647 (481–850) | 507 (375–701) | 487 (347–669) | 473 (323–650) |
| cases | cumulative | 11,114 (10,948–11,317) | 11,624 (11,354–11,976) | 12,106 (11,730–12,623) | 12,572 (12,081–13,257) |
| deaths | new | 331 (245–439) | 260 (193–361) | 249 (179–345) | 241 (167–335) |
| deaths | cumulative | 5,434 (5,348–5,542) | 5,696 (5,556–5,880) | 5,943 (5,751–6,213) | 6,182 (5,934–6,539) |

The model first draws a scenario, a shared surveillance shock, metric-specific overdispersed integer increments, and a small decaying report-catch-up term. The named scenario parameters are:

| scenario | cases weight | deaths weight | new-count multipliers at +1,+2,+3,+4 |
|---|---:|---:|---|
| continued_trend | 0.20 | 0.25 | 0.88, 0.85, 0.82, 0.80 |
| plateau | 0.36 | 0.36 | 1.00, 1.00, 1.00, 1.00 |
| reacceleration | 0.25 | 0.21 | 1.18, 1.20, 1.16, 1.14 |
| peak_decline | 0.19 | 0.18 | 1.18, 0.84, 0.78, 0.72 |

The current seven-day bases are 503 cases and 262 deaths. Only +1 is the eight-day bridge, so its scale is `8/7`; +2–+4 are seven-day increments. The catch-up multiplier is `[1.07, 1.035, 1.015, 1.00]`. For example, the +1 case median is generated from the mixture around `503 × (8/7) × 1.07`, with the path mixture and count noise determining the displayed median 647; the +1 cumulative median is exactly `10,467 + 647 = 11,114`. The corresponding death identity is `5,103 + 331 = 5,434`.

Every path sets `cumulative_k = anchor + sum(new_1...new_k)`. Therefore the +1 cumulative quantiles equal anchor plus the +1 new quantiles; later cumulative quantiles are computed from the joint paths and are not sums of displayed quantiles. New-count medians decrease after the +1 bridge as the mixture moves toward plateau/decline, while cumulative intervals widen with horizon because uncertainty accumulates. The intervals use the 5th through 95th percentiles in 5-point increments; the simulation mixture and overdispersion are the calibration choices, with no complete event-date line list available for formal empirical backtesting.

## 2. Turning points

Output: [`forecasts/all/turning_points/2026-11-03_full_v5.csv`](../forecasts/all/turning_points/2026-11-03_full_v5.csv). The probabilities are calculated from the same simulated new-count paths as Numbers, not from the median alone. For each path and metric, the endpoint is normalized to a seven-day rate. With `B` equal to the current seven-day bridge (503 cases or 262 deaths), the mutually exclusive rule is:

1. `reacceleration` if endpoint `> 1.10 B`;
2. `plateau` if endpoint is between `0.90 B` and `1.10 B` inclusive;
3. `peak_decline` if endpoint is `< 0.90 B`, a previous endpoint on that path exceeded `1.10 B`, and the endpoint is below that earlier peak;
4. `continued_trend` otherwise, representing continuation of the current mild-decline regime.

The displayed regime probabilities are:

| metric | event | +1 | +2 | +3 | +4 |
|---|---|---:|---:|---:|---:|
| cases | continued_trend | 0.11 | 0.19 | 0.23 | 0.25 |
| cases | any_substantial_change | 0.89 | 0.81 | 0.77 | 0.75 |
| cases | plateau | 0.34 | 0.38 | 0.35 | 0.33 |
| cases | peak_decline | 0.00 | 0.09 | 0.15 | 0.18 |
| cases | reacceleration | 0.55 | 0.34 | 0.27 | 0.24 |
| deaths | continued_trend | 0.13 | 0.22 | 0.26 | 0.29 |
| deaths | any_substantial_change | 0.87 | 0.78 | 0.74 | 0.71 |
| deaths | plateau | 0.36 | 0.39 | 0.35 | 0.33 |
| deaths | peak_decline | 0.00 | 0.09 | 0.14 | 0.17 |
| deaths | reacceleration | 0.51 | 0.30 | 0.25 | 0.21 |

The generator rounds the four mutually exclusive regime masses as a single 100-point allocation, so in the CSV `continued_trend + any_substantial_change = 1` and `any_substantial_change = plateau + peak_decline + reacceleration` exactly at two decimals. The +1 bridge has no peak-decline mass because there is no earlier simulated future endpoint in the window; peak-decline mass appears later when a path first rises above the threshold and then ends below it. Cases retain more rebound mass than deaths because their latest report-date bridge is near-flat while deaths have the larger recent decline proxy.

## 3. Cross-border spillover

Output: [`forecasts/all/spread/2026-11-03_full_v5.csv`](../forecasts/all/spread/2026-11-03_full_v5.csv). At +4 the cumulative probabilities are:

| neighbour | imported case | local transmission |
|---|---:|---:|
| Angola | 0.090 | 0.009 |
| Burundi | 0.201 | 0.050 |
| Central African Republic | 0.219 | 0.052 |
| Republic of the Congo | 0.122 | 0.018 |
| Rwanda | 0.201 | 0.046 |
| South Sudan | 0.261 | 0.076 |
| Tanzania | 0.164 | 0.031 |
| Uganda | 0.269 | 0.081 |
| Zambia | 0.076 | 0.008 |
| ANY_NEIGHBOUR | 0.827 | 0.317 |

For every path, destination importation risk is `p_i(k) = 1 − exp(−0.000105 × w_i × future_DRC_reported_cases(k))`, where `future_DRC_reported_cases(k)` is the pathwise DRC case increase since anchor. The transparent movement/proximity weights are `{Angola:0.42, Burundi:1.00, CAR:1.10, Republic of the Congo:0.58, Rwanda:1.00, South Sudan:1.35, Tanzania:0.80, Uganda:1.40, Zambia:0.35}`. They combine qualitative border proximity, plausible corridor pressure, the repository's Uganda May–July precedent, and the WHO regional-risk context. Local transmission is `local_share_i × p_i`, with shares from 0.10 to 0.30; this is a residual judgment about transmission after an imported event, not a claim of measured country-specific transmission.

`ANY_NEIGHBOUR` is calculated pathwise under conditional independence of residual destination events given the shared DRC trajectory: `1 − product_i(1 − p_i)`. This preserves dependence induced by the common DRC source path and guarantees before rounding `max_i p_i ≤ ANY_NEIGHBOUR ≤ min(1, sum_i p_i)`. Risks are cumulative and non-decreasing by construction, and local transmission is never above importation. I could not assess a contemporaneous bilateral mobility matrix, comparable preparedness score, or border-specific surveillance completeness for all nine neighbours; those limitations are represented by broad qualitative weights rather than hidden precision.

## 4. Present-state underreporting

Output: [`forecasts/all/underreporting/2026-11-03_full_v5.csv`](../forecasts/all/underreporting/2026-11-03_full_v5.csv). This is permanent non-reporting through the 2026-10-31 anchor; reports still pending are assigned only to Late reporting.

The reporting-rate distributions are Beta draws with case mean/SD `0.44/0.11` and death mean/SD `0.54/0.10`. The centres triangulate the observed confirmed death-to-case ratio `5,103/10,467 = 0.487` with repository qualitative evidence of community deaths, incomplete follow-up, suspected illness not entering the confirmed series, and access/reporting barriers. Death ascertainment is set higher than case ascertainment because events that enter a confirmed-death series can be more consistently captured than the full case pool, but the death distribution remains wide. I could not assess a complete onset-linked line list, a denominator for community deaths, or the full never-tested/suspected population.

The median outputs are:

| metric | reporting rate | underreporting rate | underreporting factor |
|---|---:|---:|---:|
| cases | 0.438 | 0.562 | 2.28 |
| deaths | 0.541 | 0.459 | 1.85 |

Each row is a transform of the same reporting-rate draws: `underreporting_rate = 1 − reporting_rate` and `underreporting_factor = 1/reporting_rate`, with percentile sides reversed for the decreasing rate transform. Thus the three quantities are coherent and do not double-count delayed reports.

## 5. Recent-week late reporting

Output: [`forecasts/all/future_underreporting/2026-11-03_full_v5.csv`](../forecasts/all/future_underreporting/2026-11-03_full_v5.csv). The cohort is by symptom onset for cases and date of death for deaths in the seven days ending **2026-11-01**. The repository has no event-date/report-date archive, so the delay curve is necessarily judgemental and broad; I could not directly estimate a facility-specific delay distribution, a full long-tail distribution, or separate onset/death delay histories. CDC's nowcasting guidance supports treating the most recent data as right-truncated when these archives are incomplete.

For cases, the latent current-unreported fraction has mean/SD `0.58/0.10`; for deaths it is `0.62/0.10`. Conditional on that draw, a Dirichlet allocation with concentration 20 divides the recoverable fraction across weeks +1, +2, +3, +4, and after +4. Mean allocations are `[0.24,0.16,0.10,0.07,0.43]` for cases and `[0.18,0.14,0.10,0.08,0.50]` for deaths. For every path, `u = late_1 + late_2 + late_3 + late_4 + still_4` and `still_k = u − sum(late_1...late_k)` exactly; separately displayed quantiles need not add exactly.

Median values are:

| metric | unreported this week | late +1 / +2 / +3 / +4 | still unreported +1 / +2 / +3 / +4 |
|---|---:|---:|---:|
| cases | 0.582 | 0.131 / 0.084 / 0.049 / 0.032 | 0.439 / 0.344 / 0.285 / 0.244 |
| deaths | 0.624 | 0.103 / 0.078 / 0.053 / 0.040 | 0.509 / 0.419 / 0.356 / 0.305 |

Assuming the cohort's ascertainment matches the present-state reporting-rate distribution, the implied share of the cohort's true events reported by +k is `reporting_rate × (1 − still_unreported_k)`. Using displayed medians, this is approximately **0.246, 0.288, 0.313, 0.331** for cases and **0.266, 0.314, 0.348, 0.376** for deaths at +1 through +4. The residual after +4 is late reporting after four weeks, not permanent underreporting; permanent non-reporting remains the separate Section 4 quantity.

## Reconciliation and prior comparison

**Numbers ↔ turning points.** Both deliverables use the same 100,000 case and death increment paths. Turning-point probabilities sum classifications across all paths at each horizon using new-count endpoints, never cumulative counts. The modest recent decline proxy, broad plateau mass, and explicit rebound/peak-decline scenarios generate the non-monotone point-in-time regime probabilities shown in the CSV.

**Numbers ↔ underreporting.** Numbers forecast reported confirmed counts. Permanent ascertainment is held stable over the four-week window; only the small decaying catch-up term changes report-date counts. Cases and deaths have separate reporting-rate distributions and separate count dispersion, so the reported death-to-case relationship is not forced to equal the true-event relationship.

**Late reporting ↔ underreporting.** Section 4 is the eventual reporting fraction; Section 5 is the delay among the eventually reported portion. They partition permanent non-reporting from recoverable delay. The implied reported-by-+k calculations above use the requested `reporting_rate × (1 − still_unreported_k)` relationship and remain plausible under substantial right truncation.

**Late reporting ↔ Numbers.** The Numbers catch-up multipliers `[1.07,1.035,1.015,1.00]` encode a larger early arrival of the current backlog followed by a dragged residual. The late-report distribution independently yields the same qualitative pattern: most recoverable reports arrive in the first two weeks, with a non-trivial tail after four weeks. Therefore a recent report-date dip is not treated as conclusive evidence of a true decline.

**Spillover ↔ the rest.** Spillover uses the same 2026-10-31 anchor and the same pathwise DRC case pressure as Numbers. Uganda and South Sudan receive the largest weights because of border/corridor proximity and importation precedent; Burundi, Rwanda, and CAR receive elevated eastern/northern weights; Angola and Zambia receive lower weights. The uncertainty in DRC plateau, rebound, and decline paths is propagated into every neighbour and `ANY_NEIGHBOUR`.

**Interventions.** The repository summaries support a possibility of stabilization from ongoing high-level surveillance, community engagement, and response activity, while also documenting incomplete surveillance, access/security constraints, and uneven reporting. The high-level pharmaceutical summary did not support a quantified product-specific population effect in this four-week window. Accordingly, the model does not impose a product-specific multiplier or assume a zero effect; possible intervention stabilization is represented by the plateau/decline scenario mass and the remaining uncertainty.

The prior 2026-10-27 forecast was anchored on 2026-10-24 at 9,964 cases and 4,841 deaths, with +1 medians of 630 cases and 343 deaths. The newly observed bridge to 10/31 was 503 cases and 262 deaths over seven days, below those prior +1 medians but consistent with the prior broad uncertainty. This run advances the anchor to 10/31, updates the recent bases to 503/262 from 509/280, retains broad count dispersion, and keeps a visible early-backfill component rather than interpreting the latest missing/revised records as zeros. The underreporting and late-reporting centres remain close to the prior because no new complete event-date/report-date archive or full ascertainment denominator appeared in the repository.

## Outputs and checks

- [Numbers CSV](../forecasts/all/numbers/2026-11-03_full_v5.csv)
- [Turning-points CSV](../forecasts/all/turning_points/2026-11-03_full_v5.csv)
- [Spillover CSV](../forecasts/all/spread/2026-11-03_full_v5.csv)
- [Underreporting CSV](../forecasts/all/underreporting/2026-11-03_full_v5.csv)
- [Late-reporting CSV](../forecasts/all/future_underreporting/2026-11-03_full_v5.csv)

The validator passed: **16 Numbers rows, 40 turning-point rows, 80 spillover rows, 6 underreporting rows, and 18 late-reporting rows**. It checked exact headers, one shared anchor, interval ordering, non-negative integer count outputs, cumulative constraints and the +1 bridge identity, turning-point regime identities, spillover monotonicity/local ordering/`ANY_NEIGHBOUR` bounds, monotone underreporting transforms, and late-reporting range/monotonicity checks. The five CSVs are mutually coherent under one shared frame, one joint reported-count distribution, one reporting partition, and one DRC source-pressure trajectory.
