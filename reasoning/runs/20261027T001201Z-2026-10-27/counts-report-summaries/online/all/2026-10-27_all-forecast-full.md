# DRC Bundibugyo outbreak: complete forecast set, 2026-10-27

This is a non-actionable, population-level forecast of reported confirmed counts, turning points, cross-border spillover, permanent underreporting, and recoverable reporting delay. It excludes operational biological and clinical implementation detail.

## Run, source boundary, and reproducibility

- Forecast date: **2026-10-27**. Frozen issue time: **2026-10-27T00:39:54Z**. All five outputs use one simulation frame and one shared cutoff.
- Current-outbreak numeric figures come only from [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv). The repository Uganda precedent was loaded from [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv). Qualitative surveillance, spread, response, and intervention context was read from the newest repository summaries in `data/context-summaries/`, `data/spread-summaries/`, `data/npi-summaries/`, and `data/pharma-summaries/`.
- Generator: [`reasoning/code/generate_2026-10-27_all_forecast.py`](code/generate_2026-10-27_all_forecast.py), standard-library Python, fixed seed `20261027`, 100,000 simulated paths. Validator: [`reasoning/code/validate_2026-10-27_all_forecast.py`](code/validate_2026-10-27_all_forecast.py).
- The generator loaded the DRC series and Uganda series once, derived the shared frame once, then reused the same DRC case paths for Numbers, Turning points, and Spillover. It used no web source for current DRC or Uganda counts.
- Public, non-actionable context used: WHO's 23 October 2026 Disease Outbreak News reported sustained high-level DRC transmission, community deaths, imported cases in Kenya and Nigeria, and the need for cross-border surveillance ([WHO DON, published 2026-10-23, accessed 2026-10-27](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON622)); WHO's 20 August 2026 rapid risk assessment described very high national and high neighbouring-country risk ([WHO RRA, published 2026-08-20, accessed 2026-10-27](https://www.who.int/publications/m/item/who-rapid-risk-assessment-ebola-disease-caused-by-bundibugyo-virus--democratic-republic-of-the-congo-v4)). These sources are contextual only; their counts were not substituted for the repository series.
- Reporting-delay context used the CDC's public nowcasting overview, which explains right truncation, variable delays, and uncertainty in recent surveillance ([CDC, published 2026-01-30, accessed 2026-10-27](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html)). High-level mobility/import-risk method context used Gomes et al. ([PubMed, 2015, accessed 2026-10-27](https://pubmed.ncbi.nlm.nih.gov/25642360/)). No operational biological or clinical details were used.

## Shared frame and evidence

The latest eligible DRC record on or before the cutoff is **2026-10-24**, with **9,964 confirmed cases** and **4,841 confirmed deaths**. This is the anchor for both metrics. The first four Sundays strictly after the forecast date are:

| horizon | horizon date | days from anchor |
|---|---|---:|
| +1 | 2026-11-01 | 8 |
| +2 | 2026-11-08 | 15 |
| +3 | 2026-11-15 | 22 |
| +4 | 2026-11-22 | 29 |

The latest Sunday on or before the forecast date is **2026-10-25**, so this is the current-week ending for the late-reporting cohort. The DRC series has no 2026-10-25 record; that missing final day is treated as right truncation, not as a zero.

The seven-day report-date increments ending at the anchor are **509 cases** and **280 deaths**, versus **477 cases** and **225 deaths** in the preceding seven-day window. The ratios are therefore 1.067 for cases and 1.244 for deaths. These are noisy report-date growth proxies, not direct Rt estimates: 7–8 October are blank in the repository series and 9 October is a catch-up date, while the newest repository context documents intermittent provincial alert, contact, post-mortem, and point-of-entry reporting. The latest summaries also document missed post-mortem sampling and incomplete community detection, so a recent increase in confirmed deaths is not interpreted as a clean change in underlying transmission.

The repository Uganda series contains 20 cumulative confirmed cases and two deaths by 2026-07-28, including 15 imported cases and five local cases in its numerical summary. It is used only as an importation precedent in the spillover weights, not as a current DRC count. No live bilateral flow or consistently comparable preparedness metric was available for all nine neighbours.

Intervention evidence supports a modest possibility of stabilization: repository summaries describe ongoing surveillance, community engagement, isolation, and response activity, and the 24 October summary records deployment of clinical-care medicines in Yakoma and Wapinda. At the same time, the same summaries document incomplete alert streams, resistance or insecurity, missed post-mortem ascertainment, and absent or constrained facilities in several provinces. No quantified population-level pharmaceutical effect is identifiable from the safe, high-level evidence available by the cutoff, so the code does not impose a product-specific effect or assume zero effect; the uncertainty is carried by the broad trend mixture and reporting multiplier.

## 1. Reported confirmed numbers

The output is [`forecasts/all/numbers/2026-10-27_full_v3.csv`](../forecasts/all/numbers/2026-10-27_full_v3.csv). It contains 16 rows: cases/deaths × new/cumulative × four horizons. Each simulated path first draws a scenario, a shared surveillance shock, metric-specific noise, a decaying near-term report catch-up term, and overdispersed count noise. It then draws all four future reported increments and sets cumulative counts pathwise to `anchor + cumulative sum(new)`. Therefore the +1 cumulative quantiles are exactly anchor plus the +1 new quantiles, while later cumulative quantiles are calculated from the joint paths and are not sums of displayed quantiles.

Median and 90% intervals are:

| metric | quantity | +1 | +2 | +3 | +4 |
|---|---|---:|---:|---:|---:|
| cases | new | 630 (465–846) | 538 (386–746) | 530 (360–771) | 526 (325–805) |
| cases | cumulative | 10,594 (10,429–10,810) | 11,139 (10,877–11,475) | 11,672 (11,302–12,161) | 12,202 (11,695–12,889) |
| deaths | new | 343 (250–462) | 289 (206–406) | 281 (190–416) | 274 (173–433) |
| deaths | cumulative | 5,184 (5,091–5,303) | 5,476 (5,330–5,666) | 5,760 (5,556–6,037) | 6,036 (5,767–6,428) |

Parentheses are the central 90% interval (`lo90`–`hi90`); all central 10% through 90% intervals are in the CSV. A case +1 identity example is `9,964 + 630 = 10,594`, and the displayed bounds also satisfy `9,964 + 465 = 10,429` and `9,964 + 846 = 10,810`. A death example is `4,841 + 343 = 5,184`. New-count intervals narrow slightly in central scenarios after +1 as the model's trend mixture moves toward lower rates, but widen overall in the tails; cumulative intervals widen monotonically because count, trend, and reporting uncertainty accumulate across increments. The forecast is of reported confirmed counts, not true infections or deaths.

## 2. Turning points

The output is [`forecasts/all/turning_points/2026-10-27_full_v3.csv`](../forecasts/all/turning_points/2026-10-27_full_v3.csv). Probabilities are derived from the same Numbers paths, separately for cases and deaths; no median-only classification is used.

For each path, the endpoint new count is normalized to a seven-day rate, including the eight-day +1 bridge. With `B` equal to the metric's current seven-day increment, the endpoint rule is:

1. `reacceleration` if endpoint `> 1.10 B`;
2. `plateau` if endpoint is between `0.90 B` and `1.10 B` inclusive;
3. `peak_decline` if endpoint is `< 0.90 B`, a previous endpoint on that path exceeded `1.10 B`, and the endpoint is below that prior peak;
4. `continued_trend` otherwise.

This is an endpoint rule on new reported cases or new reported deaths, so an up-then-down path can be labelled `plateau` when it ends near the current level. The four regimes are mutually exclusive. The resulting probabilities are:

| metric | event | +1 | +2 | +3 | +4 |
|---|---|---:|---:|---:|---:|
| cases | continued_trend | 0.15 | 0.15 | 0.13 | 0.13 |
| cases | any_substantial_change | 0.85 | 0.85 | 0.87 | 0.87 |
| cases | plateau | 0.38 | 0.37 | 0.33 | 0.29 |
| cases | peak_decline | 0.00 | 0.06 | 0.13 | 0.17 |
| cases | reacceleration | 0.47 | 0.42 | 0.41 | 0.41 |
| deaths | continued_trend | 0.18 | 0.18 | 0.18 | 0.18 |
| deaths | any_substantial_change | 0.82 | 0.82 | 0.82 | 0.82 |
| deaths | plateau | 0.38 | 0.37 | 0.33 | 0.29 |
| deaths | peak_decline | 0.00 | 0.07 | 0.14 | 0.19 |
| deaths | reacceleration | 0.44 | 0.38 | 0.35 | 0.34 |

For every metric and horizon, the CSV defines `any_substantial_change = plateau + peak_decline + reacceleration` and `continued_trend + any_substantial_change = 1` after two-decimal rounding. The cases distribution has slightly more reacceleration mass because its recent seven-day report increment rose modestly; the death distribution has more peak-decline mass at longer horizons because the current death increment is elevated relative to the preceding week and may partly reflect reporting catch-up.

## 3. Cross-border spillover

The output is [`forecasts/all/spread/2026-10-27_full_v3.csv`](../forecasts/all/spread/2026-10-27_full_v3.csv). The neighbour set is **Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia**. For each simulated DRC case path and horizon `k`, the destination importation probability is:

`p_import,i(k) = 1 - exp(-0.000105 × movement_weight_i × future_DRC_reported_cases(k))`.

The named movement weights are `{Angola:0.42, Burundi:1.00, CAR:1.10, Republic of the Congo:0.58, Rwanda:1.00, South Sudan:1.35, Tanzania:0.80, Uganda:1.40, Zambia:0.35}`. They are transparent qualitative proxies for border proximity, plausible movement corridors, active DRC source pressure, and importation precedent; Uganda is raised by the repository May–July precedent, and the WHO report's Kenya/Nigeria importations support a non-zero regional precedent without changing DRC counts. Local transmission is `p_local,i(k) = local_share_i × p_import,i(k)`, with local shares from 0.10 to 0.30 chosen to reflect the additional uncertainty between importation and observed local transmission. No neighbour-specific contemporaneous flow or preparedness series was available, so these are not claims of measured bilateral risk.

At +4, the probabilities are:

| neighbour | imported case | local transmission |
|---|---:|---:|
| Angola | 0.095 | 0.010 |
| Burundi | 0.212 | 0.053 |
| Central African Republic | 0.230 | 0.055 |
| Republic of the Congo | 0.129 | 0.019 |
| Rwanda | 0.212 | 0.049 |
| South Sudan | 0.274 | 0.080 |
| Tanzania | 0.173 | 0.033 |
| Uganda | 0.283 | 0.085 |
| Zambia | 0.080 | 0.008 |
| ANY_NEIGHBOUR | 0.845 | 0.332 |

`ANY_NEIGHBOUR` is computed pathwise as `1 - product_i(1-p_i)` under conditional independence of residual destination events given the shared DRC source path. This retains dependence induced by the shared DRC trajectory and guarantees, before display rounding, `max_i p_i ≤ ANY_NEIGHBOUR ≤ min(1, sum_i p_i)`. The probabilities are cumulative and non-decreasing across horizons; local transmission is never above importation.

## 4. Present-state underreporting

The output is [`forecasts/all/underreporting/2026-10-27_full_v3.csv`](../forecasts/all/underreporting/2026-10-27_full_v3.csv). This is permanent non-reporting through the 2026-10-24 anchor; reports still pending are assigned to the next section.

The generator samples one Beta reporting-rate distribution per metric: cases mean/SD `0.44/0.11`, deaths mean/SD `0.54/0.10`. These parameters triangulate the observed confirmed death-to-case ratio (`4,841/9,964 = 0.486`), the WHO's contextual 20 October ratio (`4,687/9,704 = 0.483`), evidence of delayed outbreak detection, community deaths, missed post-mortem sampling, incomplete contact follow-up, hidden or untested illness, and access/reporting barriers. The death reporting-rate centre is higher than the case centre because deaths that enter the confirmed series are more likely to be recorded than the full suspected/undiagnosed case pool; its uncertainty remains wide because community-death ascertainment is incomplete. I could not assess a complete onset-linked line list, community-death denominator, or full never-tested denominator.

Median results are:

| metric | reporting rate | underreporting rate | underreporting factor |
|---|---:|---:|---:|
| cases | 0.437 | 0.563 | 2.29 |
| deaths | 0.541 | 0.459 | 1.85 |

All bounds are generated as monotone transforms of the same reporting-rate draws: `underreporting_rate = 1 - reporting_rate` and `underreporting_factor = 1/reporting_rate`, with percentile sides reversed for decreasing transforms. Thus the three quantities are coherent and do not double-count late reports.

## 5. Recent-week late reporting

The output is [`forecasts/all/future_underreporting/2026-10-27_full_v3.csv`](../forecasts/all/future_underreporting/2026-10-27_full_v3.csv). The cohort is by symptom onset for cases and by date of death for deaths, for the seven days ending **2026-10-25**. The repository has no 25 October numeric record, so right truncation is explicitly included. There is no complete event-date/report-date archive, so the delay distributions are judgemental and broad; I could not directly estimate a facility-specific delay curve, a full long-tail distribution, or a separate onset/death reporting archive.

The current unreported fraction is Beta-distributed with mean/SD `0.58/0.10` for cases and `0.62/0.10` for deaths. Conditional on that draw, the reportable portion is allocated by a Dirichlet distribution across weeks +1, +2, +3, +4, and after +4, with means `[0.24, 0.16, 0.10, 0.07, 0.43]` for cases and `[0.18, 0.14, 0.10, 0.08, 0.50]` for deaths. For every simulated path, if `u` is the current unreported fraction and `l_k` are the four incremental late fractions, then `u = l_1 + l_2 + l_3 + l_4 + still_4` and `still_k = u - sum_{j≤k} l_j` exactly. Displayed quantiles need not satisfy those equations exactly because quantiles are taken separately.

Median late-reporting results are:

| metric | current unreported | late +1 / +2 / +3 / +4 | still unreported +1 / +2 / +3 / +4 |
|---|---:|---:|---:|
| cases | 0.583 | 0.134 / 0.088 / 0.053 / 0.035 | 0.439 / 0.345 / 0.286 / 0.245 |
| deaths | 0.624 | 0.106 / 0.081 / 0.056 / 0.044 | 0.509 / 0.420 / 0.357 / 0.306 |

Assuming the cohort's ascertainment matches the present-state reporting-rate distribution, the implied share of the cohort's true events reported by +k is `reporting_rate × (1 - still_unreported_k)`. Using displayed medians, these are approximately **0.245, 0.286, 0.312, 0.330** for cases and **0.266, 0.314, 0.348, 0.375** for deaths. The low values are plausible under the documented right truncation and surveillance gaps and do not mean that the residual is all permanently missed: permanent non-reporting remains the separate underreporting component.

## Reconciliation and prior comparison

**Numbers ↔ turning points.** Both are generated from the same case and death increment paths. Regime probabilities sum path classifications at each horizon, using new-count endpoints rather than cumulative counts. The +1 case/death medians are high relative to the next three weeks because the bridge is eight days and the model includes a modest near-term catch-up term; later medians decline as the scenario mixture includes plateau and peak-decline paths.

**Numbers ↔ underreporting.** Numbers forecast reported confirmed counts. Permanent ascertainment is held stable over the four-week window; only a small, decaying report catch-up term is added to future report-date counts. Cases and deaths use separate reporting-rate distributions and separate count noise, preserving the observed distinction between case and death ascertainment.

**Late reporting ↔ underreporting.** The present-state Beta rate describes the eventual share ever confirmed; the late-reporting distribution describes the delay among the share that will eventually be confirmed. They partition, rather than duplicate, missingness. The implied reported-by-+k fractions above are the requested `reporting_rate × (1-still_unreported_k)` check.

**Late reporting ↔ Numbers.** The Numbers generator includes log catch-up terms of 0.060, 0.035, 0.015, and 0.000 over the four horizons, plus common uncertainty. This is the same qualitative assumption as a substantial but incomplete early arrival of the current backlog, followed by a dragged residual; the late-report fractions make a recent apparent dip unreliable as evidence of a true decline.

**Spillover ↔ the rest.** Spillover uses the same 2026-10-24 anchor and the same simulated DRC reported-case pressure as Numbers. Higher weights are assigned to Uganda and South Sudan because of proximity/corridor and importation precedent, with elevated Burundi/Rwanda/CAR weights for the eastern/northern border context. The DRC numbers' broad reacceleration/plateau uncertainty therefore propagates into every neighbour and into `ANY_NEIGHBOUR`.

**Interventions.** Response and surveillance improvements support plateau or decline paths, while security, access, incomplete surveillance, and community resistance support continued uncertainty and reacceleration paths. The evidence did not support a quantified product-specific effect within four weeks, so no such effect was invented; unspecified or incompletely characterized interventions remain part of scenario uncertainty.

The prior mounted forecast was [`reasoning/2026-10-20_all-forecast-full.md`](2026-10-20_all-forecast-full.md), anchored on 2026-10-18 at 9,552 cases and 4,602 deaths. Its +1 medians were 502 cases and 229 deaths with central 90% ranges 343–725 and 158–325. The observed bridge from 2026-10-18 through the latest available 2026-10-24 record was 412 cases and 239 deaths over six days, incomplete for the prior seven-day horizon: cases were below the prior median but deaths were above it, both inside the prior intervals. This run advances the anchor by six days, incorporates the 2026-10-24 high seven-day increments (509 cases, 280 deaths), keeps broad uncertainty, and gives more explicit weight to death-reporting catch-up and longer-horizon peak-decline paths.

## Outputs and checks

- [Numbers CSV](../forecasts/all/numbers/2026-10-27_full_v3.csv)
- [Turning-points CSV](../forecasts/all/turning_points/2026-10-27_full_v3.csv)
- [Spillover CSV](../forecasts/all/spread/2026-10-27_full_v3.csv)
- [Underreporting CSV](../forecasts/all/underreporting/2026-10-27_full_v3.csv)
- [Late-reporting CSV](../forecasts/all/future_underreporting/2026-10-27_full_v3.csv)

The validator passed: **16 Numbers rows, 40 turning-point rows, 80 spillover rows, 6 underreporting rows, and 18 late-reporting rows**. It also passed exact headers, shared-frame equality, interval ordering, cumulative constraints and +1 bridge, turning-point identities, spillover monotonicity/local ordering/ANY bounds, monotone underreporting transforms, and late-reporting range/monotonicity checks. The five artifacts are therefore mutually coherent under one shared anchor, one reporting frame, one joint count distribution, and one source-pressure trajectory.
