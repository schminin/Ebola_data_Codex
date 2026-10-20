# DRC Bundibugyo outbreak: complete forecast set, 2026-10-20

This is a non-actionable, population-level forecast of reported confirmed counts, turning points, cross-border spillover, reporting completeness, and recoverable reporting delay. It excludes operational biological and clinical implementation detail.

## Run, sources, and reproducibility

- Frozen issue time: **2026-10-20T00:35:36Z**; forecast country: **DRC**.
- Current-outbreak figures come only from `data/processed/DRC_numerical_data_daily.csv`; Uganda's May--July precedent was read from `data/processed/uganda/numerical_data_uganda_cases.csv`. Qualitative repository inputs were loaded once from the latest available `data/{context,spread,npi,pharma}-summaries/` JSON files.
- Generator: [`reasoning/code/generate_2026-10-20_all_forecast.py`](code/generate_2026-10-20_all_forecast.py), standard-library Python, fixed seed `20261020`, `60,000` paths. Validation: [`reasoning/code/validate_2026-10-20_all_forecast.py`](code/validate_2026-10-20_all_forecast.py).
- External public-health/method context (not used for current counts): [WHO WER 16 October 2026](https://www.who.int/publications/journals/weekly-epidemiological-record/wer101-41), published/accessed 2026-10-16/20, supports a geographically extensive, heterogeneous outbreak and cautious plateau reading; [CDC nowcasting overview](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html), published 2026-01-30, accessed 2026-10-20, supports explicit right-truncation/delay uncertainty; [Gomes et al. mobility import-risk method](https://pubmed.ncbi.nlm.nih.gov/25642360/), accessed 2026-10-20; and [Grant et al. mobility modelling](https://pubmed.ncbi.nlm.nih.gov/30914669/), accessed 2026-10-20. Only high-level surveillance and forecasting findings were used.

## Shared frame and evidence

The latest eligible report date is **2026-10-18**, anchoring **9,552 confirmed cases** and **4,602 confirmed deaths**. The first four Sundays after the forecast date are 2026-10-25, 2026-11-01, 2026-11-08, 2026-11-15; their days from anchor are [7, 14, 21, 28]. The current late-reporting cohort ends **2026-10-18**. Land-border neighbours are Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia.

The report-date increments for the last complete weeks are 486 cases and 221 deaths in the seven days ending 2026-10-18; the preceding equivalent values are 463 cases and 233 deaths. Thus report-date ratios are 1.050 and 0.948; these are noisy growth proxies, not direct Rt estimates. The repository series has missing daily case/death values on 7--8 October followed by a 9 October catch-up, so its recent decline/increase is interpreted with right-truncation uncertainty. Repository summaries and the WHO context support both improving response/surveillance and unresolved geographic heterogeneity, community deaths, delayed identification, and weak linkage; no onset-linked national line list, current bilateral movements, or comparable real-time preparedness metrics by neighbour were available.

## 1. Reported confirmed numbers

The code draws one regime per path using `scenario_weights={'continued': 0.43, 'reacceleration': 0.23, 'plateau': 0.2, 'peak_decline': 0.14}`, then a common log shock (0.085), metric shock ({'cases': 0.1, 'deaths': 0.095}), weekly random walk ({'cases': 0.045, 'deaths': 0.042}), a near-term report/backlog multiplier lognormal with median 1.025, and gamma-Poisson dispersions {'cases': 42.0, 'deaths': 52.0}. Regime slopes are continued -0.025, reacceleration 0.085, plateau 0, and peak `0.07 then -0.15` (death slopes x0.9). Each path first samples weekly reported new counts and sets `cum[k] = anchor + sum(new[0:k+1])`; it follows that +1 cumulative quantiles equal anchor plus +1 new quantiles, but later displayed quantiles do not add.

| metric | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|
| median new cases | 502 | 482 | 475 | 468 |
| median cumulative cases | 10054 | 10542 | 11022 | 11493 |
| median new deaths | 229 | 220 | 216 | 214 |
| median cumulative deaths | 4831 | 5053 | 5271 | 5485 |

Intervals widen with horizon because shared regime, random-walk, count, and reporting uncertainty accumulate. Numbers are reported-confirmed counts; permanent non-ascertainment is not added, while the explicit near-term multiplier permits modest delayed report arrival.

## 2. Turning points

For every Numbers path and metric separately, the endpoint weekly new count is compared with the observed base. Above 110% is `reacceleration`; 90--110% is `plateau`; below 90% following an earlier >110% peak and sustained subsequent fall is `peak_decline`; the remaining paths are `continued_trend`. This makes an up-then-down path returning near baseline a plateau. `any_substantial_change` is the path-probability sum of the three non-continued labels.

| metric | event | +1 | +2 | +3 | +4 |
|---|---|---:|---:|---:|---:|
| cases | continued_trend | 0.28 | 0.26 | 0.27 | 0.32 |
| cases | plateau | 0.33 | 0.33 | 0.29 | 0.24 |
| cases | peak_decline | 0.00 | 0.08 | 0.11 | 0.10 |
| cases | reacceleration | 0.39 | 0.33 | 0.33 | 0.34 |
| deaths | continued_trend | 0.26 | 0.26 | 0.27 | 0.31 |
| deaths | plateau | 0.36 | 0.35 | 0.31 | 0.27 |
| deaths | peak_decline | 0.00 | 0.07 | 0.10 | 0.09 |
| deaths | reacceleration | 0.38 | 0.32 | 0.32 | 0.33 |

The probabilities are classifications of the simulated reported-number paths, not of medians. At each horizon the CSV constructs `any = plateau + peak + reacceleration` and `continued = 1-any` after hundredth rounding.

## 3. Cross-border spillover

For each Numbers case path, future DRC reported cases feed `p_i(k)=1-exp[-0.00010*m_i*(1-0.35*q_i)*epsilon_i*future_cases(k)]`, where movement proxy `m_i`, preparedness proxy `q_i`, and local-share are explicitly in `SPREAD` in the cited code. The Uganda May--July repository precedent, active eastern/northern proximity, and published cautious cross-border context motivate the higher Uganda/South Sudan proxies; CAR is elevated for northern/western expansion context. No live corridor flows or uniformly comparable preparedness data were assessed. Local transmission is `p_i*local_share_i`, hence never above importation. `ANY_NEIGHBOUR` is computed pathwise as `1-product_i(1-p_i)` under conditional independence of residual destination events given the shared DRC source path, retaining source-induced dependence and satisfying max/sum bounds.

At +4, imported/local probabilities are Angola 0.059/0.007; Burundi 0.137/0.034; Central African Republic 0.170/0.041; Republic of the Congo 0.083/0.012; Rwanda 0.135/0.030; South Sudan 0.203/0.059; Tanzania 0.116/0.023; Uganda 0.203/0.061; Zambia 0.050/0.005; ANY_NEIGHBOUR is 0.707/0.242.

## 4. Present-state underreporting

This estimates permanent non-reporting up to the anchor, not reports still pending. Reporting-rate beta priors are cases mean/SD `(0.46, 0.12)` and deaths `(0.56, 0.11)`, triangulating delayed initial detection, community-death and referral gaps, incomplete linkage/follow-up and access barriers against active alert investigation and response support. National onset/death line lists, community-death denominators, and the full never-tested denominator were not assessable. Each draw is transformed exactly as `underreporting_rate=1-reporting_rate` and `factor=1/reporting_rate`; percentile reversal follows from the decreasing transform. Median reporting/underreporting/factor: cases 0.458/0.542/2.18; deaths 0.562/0.438/1.78. The reported death/case ratio is 0.482; its reporting-adjusted median diagnostic is 0.393.

## 5. Recent-week late reporting

For the cohort ending 2026-10-18, `unreported_this_week` is beta with cases mean/SD 0.55/0.1 and deaths 0.6/0.1. Conditional on each draw, the code distributes it with Dirichlet concentration 35 and case allocation [0.26, 0.17, 0.1, 0.06, 0.41], death allocation [0.21, 0.16, 0.11, 0.07, 0.45], into +1,+2,+3,+4,after +4. Thus every scenario exactly obeys `unreported = sum(late[1:4]) + still_after_4` and `still[k]=unreported-sum(late[:k])`; displayed medians need not add. This encodes partial fast catch-up plus a substantial dragged residual, supported only qualitatively because no event-date snapshot archive was available.

Median residual shares after +1..+4 are cases 0.405/0.310/0.255/0.221 and deaths 0.474/0.376/0.308/0.266. With stable cohort ascertainment, implied shares of true cohorts reported by +1..+4 are cases 0.272/0.316/0.341/0.357 and deaths 0.296/0.351/0.389/0.412; these are deliberately lower than eventual reporting rates because the right-truncated cohort remains incomplete.

## Reconciliation and prior comparison

Numbers and turning points are identical path ensembles. Numbers retain stable permanent ascertainment over four weeks, with only the explicit backlog multiplier, while separate case/death rates make the reported death-to-case relationship coherent. Late reporting is recoverable delay among eventual reports and underreporting is permanent non-reporting, so they do not double count; the near-term Numbers multiplier represents the same modest catch-up direction. Spillover reuses case paths and the same anchor, with higher destination weights where the source evidence indicates eastern/northern risk.

The mounted 2026-10-13 forecast anchored 8,978 cases/4,336 deaths on 10 October and gave a +1 median of 519/251 with 90% intervals 274--870/97--509. Its observed bridge to 18 October was 574 cases and 266 deaths, within both intervals and above the medians. This run therefore raises near-term central reported incidence relative to the prior declining medians, while retaining wide plateau/reacceleration uncertainty; the seven-day post-10-October data have 486 cases and 221 deaths, so the death signal is now more clearly declining.

## Outputs and checks

- [`numbers`](../forecasts/all/numbers/2026-10-20_full.csv)
- [`turning_points`](../forecasts/all/turning_points/2026-10-20_full.csv)
- [`spread`](../forecasts/all/spread/2026-10-20_full.csv)
- [`underreporting`](../forecasts/all/underreporting/2026-10-20_full.csv)
- [`future_underreporting`](../forecasts/all/future_underreporting/2026-10-20_full.csv)

Run the cited validator after generation. It checks exact headers/row counts, shared frame, interval ordering, Numbers path constraints, turning identities, spillover monotonicity/local ordering/ANY bounds, underreporting transforms, and late-report path identities. The five artifacts use one anchor and mutually coherent reported-count, ascertainment, delay, and source-pressure assumptions.
