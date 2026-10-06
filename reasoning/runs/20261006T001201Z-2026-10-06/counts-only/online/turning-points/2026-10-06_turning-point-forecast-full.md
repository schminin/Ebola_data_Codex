# DRC turning-point forecast — 2026-10-06

Forecast date: **2026-10-06 UTC**. Frozen information cutoff: **2026-10-06T14:39:38Z**. This is a DRC-only, population-level forecast of endpoint regimes in **new reported confirmed cases** and **new confirmed deaths**. It does not forecast case or death counts, cumulative totals, individual outcomes, or operational response actions. Probabilities are model-conditional judgments, not calibrated frequencies.

The shared anchor is **2026-10-02**: **8,442 cumulative confirmed cases** and **4,080 cumulative confirmed deaths**. The four days between the anchor and forecast date are unobserved in the frozen series, not zeros; simulations begin at the anchor and include that gap.

| Horizon | Sunday endpoint | Days from anchor |
|---|---|---:|
| +1 | 2026-10-11 | 9 |
| +2 | 2026-10-18 | 16 |
| +3 | 2026-10-25 | 23 |
| +4 | 2026-11-01 | 30 |

## Evidence and provenance

Every current-outbreak number in this note comes from the frozen [DRC daily series](/work/data/processed/DRC_numerical_data_daily.csv), SHA-256 `e2595ca03477153e3b4b4f31ae23b3de32dba5883cb48de02c68e15631ea975c`. The [repository metadata](/work/data/processed/DRC_numerical_data_daily_metadata.json) also identifies 2026-10-02 as the latest date and 8,442/4,080 as the latest case/death values. The processed series is authoritative; no web count, WHO weekly total, interpolation, or cross-source count was merged into it.

External inputs were limited to safe population-health context published by the cutoff:

- Africa CDC, **2026-09-17**, [“Ebola Response Shows Progress, but Outbreak Remains a Continental Emergency”](https://africacdc.org/news-item/ebola-response-shows-progress-but-outbreak-remains-a-continental-emergency-african-scientists-say/), accessed 2026-10-06. The high-level findings used are that declines were occurring in some hotspots while increases persisted elsewhere, control was not consistent, short declines did not establish a peak, and data completeness/timeliness remained a concern. No operational or clinical content was used.
- Associated Press, **2026-10-02 08:45 UTC**, [“Congo's Ebola outbreak records more than 4,000 deaths”](https://apnews.com/article/congo-ebola-outbreak-virus-4c79b59ec81a08675d2506c9e176d125), accessed 2026-10-06. Only the population-level findings that surveillance workers had protested over unpaid wages, strikes had hampered the response, and response capacity had been disrupted were used. Its outbreak counts were disregarded.
- Gostic et al., published **2020-12-10**, [“Practical considerations for measuring the effective reproductive number, Rt”](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008409), accessed 2026-10-06. Its surveillance-method findings support treating changes in ascertainment, report delay, right truncation, and daily report noise as uncertainty rather than reading the latest report-date slope literally.

All three sources predate the shared issue time. No operational biological methods, sample or diagnostic procedures, pathogen handling, treatment instructions, regimens, or experimental protocols were used or retained.

## Prior forecast comparison

The newest prior is the mounted [2026-09-29 reasoning](/work/reasoning/2026-09-29_turning-point-forecast-full.md) and [forecast CSV](/work/prior_forecasts/turning_points/2026-09-29_full.csv). Its +1 endpoint, 2026-10-04, has passed, but the frozen series ends on 2026-10-02, so the exact endpoint cannot be scored.

A two-day-early proxy is informative but not definitive. At the prior 2026-09-26 anchor, trailing-week incidence was 395 cases and 202 deaths. By 2026-10-02, it was 453 and 228, ratios of `453/395 = 1.1468` and `228/202 = 1.1287`; both remain just inside the prior ±15% plateau band. The prior assigned +1 probabilities of 0.51/0.66 to any change and 0.33/0.35 to plateau for cases/deaths, so this partial proxy is compatible with its soft-inflection mass. However, on matched Friday weeks, growth reversed to `453/375 = 1.2080` and `228/176 = 1.2955`, while the prior gave reacceleration only 0.03/0.09. That shows how quickly the report-date slope could reverse and suggests the prior's smoothed anchor growth underweighted a fresh rebound.

This run therefore makes two documented changes: the newest complete matched-week ratio, rather than a two-ratio weighted average, defines current growth; its uncertainty is explicitly wide and data-derived. It also raises the weekly temporary-report-pulse probabilities from 0.10/0.15 to 0.18/0.22 for cases/deaths because a pre-cutoff public report now documents surveillance and response disruption. The exact prior horizon remains unresolved, so no parameter is fitted to a binary success/failure score.

## Growth read from new reports

Arithmetic uses exact seven-day cumulative differences, `W(t)=C(t)-C(t-7)`, on anchor-aligned Fridays. These are new reported counts, not growth of the cumulative curve.

| Seven-day interval (start exclusive, end inclusive) | New cases | New deaths |
|---|---:|---:|
| 2026-08-07 → 2026-08-14 | 4,843 − 4,209 = 634 | 2,272 − 1,916 = 356 |
| 2026-08-14 → 2026-08-21 | 5,458 − 4,843 = 615 | 2,606 − 2,272 = 334 |
| 2026-08-21 → 2026-08-28 | 5,945 − 5,458 = 487 | 2,862 − 2,606 = 256 |
| 2026-08-28 → 2026-09-04 | 6,522 − 5,945 = 577 | 3,134 − 2,862 = 272 |
| 2026-09-04 → 2026-09-11 | 7,113 − 6,522 = 591 | 3,437 − 3,134 = 303 |
| 2026-09-11 → 2026-09-18 | 7,614 − 7,113 = 501 | 3,676 − 3,437 = 239 |
| 2026-09-18 → 2026-09-25 | 7,989 − 7,614 = 375 | 3,852 − 3,676 = 176 |
| 2026-09-25 → 2026-10-02 | 8,442 − 7,989 = 453 | 4,080 − 3,852 = 228 |

**Cases: reaccelerating in the latest matched week, but not yet a securely sustained rise.** The last two week-over-week ratios are `375/501 = 0.7485` and `453/375 = 1.2080`. Latest growth is `r=ln(453/375)/7 = 0.026995/day`, corresponding to a descriptive doubling time `ln(2)/r = 25.7 days` if maintained. The full eight-week sequence alternates enough that the sample SD of weekly log growth is 0.1895. The latest level, 453, also remains 9.6% below the 501 reported two weeks earlier. The read is therefore a sharp rebound/soft inflection after decline, with high uncertainty rather than a confirmed new growth phase.

**Deaths: reaccelerating in the latest matched week, also unconfirmed.** The last two ratios are `176/239 = 0.7364` and `228/176 = 1.2955`. Latest growth is `r=ln(228/176)/7 = 0.036980/day`, a descriptive 18.7-day doubling time if maintained. The sample SD of weekly log growth is 0.2155, and 228 remains 4.6% below the 239 reported two weeks earlier. As with cases, this is a report-date rebound after a steep decline, not sufficient evidence of a durable new wave.

An Rt proxy is deliberately not reported. This aggregate report-date series supplies neither an identified generation-interval distribution nor a reporting-delay distribution, and the method source shows that both are required to orient near-real-time Rt estimates. Substituting a disease parameter from memory would create false precision and is unnecessary for this forecast of reported-curve shape.

The eight weekly case/death totals are strongly same-week correlated (`Pearson r=0.964`) and less correlated with deaths shifted one week later (`r=0.534`). Eight aggregate pairs cannot identify a causal case-to-death lag, especially when reporting processes may be synchronized. `cross_metric_lag_days=None`: cases and deaths are simulated independently, and no probability ordering is imposed.

## Endpoint definition and model

Let `L(t)` be the simulated log ratio of trailing-seven-day reported incidence at endpoint `t` to its anchor level. Let `G(t)=7L(t)/t`, the average weekly log growth from anchor to endpoint. Each simulation also has an uncertain current weekly growth draw `g_anchor`. With `b=ln(1.15)=0.139762` and `q=ln(1.05)=0.048790`, labels are assigned in this order:

1. `plateau` if `abs(L(t)) <= b`. The endpoint is within the reciprocal 15% anchor-level band. A path that rises then falls back, or falls then returns, is plateau because classification is by net endpoint change.
2. `reacceleration` if outside that band, `L(t)>b`, `G(t)-g_anchor>b`, and `L(t)-L(t-7)>q`. This requires a net rise, a marked upward growth change versus now, and at least 5% terminal-week persistence.
3. `peak_decline` if outside the band, `L(t)<-b`, `G(t)-g_anchor<-b`, and `L(t)-L(t-7)<-q`. This requires a net fall, a marked downward growth change, and terminal-week persistence.
4. `continued_trend` otherwise: the current rebound/broad trajectory continues without meeting a substantial endpoint-change rule. It also absorbs noisy excursions that lack a sustained terminal direction.

These rules are mutually exclusive and endpoint-based; they do not ask whether a boundary was ever crossed earlier. Because every horizon is a separate snapshot, no monotonicity constraint is applied.

The stochastic model is implemented in [turning_points_2026-10-06.py](/work/reasoning/code/turning_points_2026-10-06.py). For each metric, the newest exact weekly log ratio is `g0`. Its uncertainty is `g_anchor ~ Normal(g0, s/sqrt(2))`, where `s=max(sample SD of seven weekly log ratios, 0.12)`. Daily growth evolves as

`g(t) = phi*g(t-1) + Normal(0, s/sqrt(7))`, with `phi=2^(-1/28)`,

and latent log reported-rate level is integrated as `x(t)=x(t-1)+g(t)/7`. The long-run growth mean and added intervention drift are both zero. This is a local reported-incidence model, not a transmission or latent-infection model.

Short-lived reporting variation is included because it is part of the forecast target. Correlated report noise has half-life 3.5 days and fitted scale `max(daily_increment_CV/sqrt(7), metric floor)`. Temporary positive or negative log pulses of `ln(1.35)` decay with a seven-day half-life. Their weekly probabilities are 0.18 for cases and 0.22 for deaths, with equal direction probability. Pulses represent generic interruption, catch-up, reconciliation, or ascertainment changes; they are not asserted to be a specific known backlog. The observed level is `L(t)=x(t)+e(t)-e(0)+pulse(t)`, fixing the anchor observation exactly.

| Fitted quantity | Cases | Deaths |
|---|---:|---:|
| Current `g0` per week | 0.188966 | 0.258862 |
| Current weekly factor | 1.2080 | 1.2955 |
| Empirical/process growth SD | 0.189511 | 0.215521 |
| Initial growth SD | 0.134005 | 0.152396 |
| Daily-increment CV (28 observations) | 0.224961 | 0.261945 |
| Report log SD used | 0.085027 | 0.120000 |

All judgment calls are named in `P` in the script:

| Parameter | Value | Basis and limitation |
|---|---|---|
| `week_days`; `history_weeks` | 7; 8 | Exact weekday matching; eight weeks retain recent variation without letting July jumps set the local trend. |
| `anchor_growth_uncertainty_divisor` | sqrt(2) | Treat the newest ratio as current but assign broad state/measurement uncertainty rather than accept it literally. |
| `growth_innovation_sd_floor_per_sqrt_week` | 0.12 | Prevent implausible certainty if recent ratios are smooth; empirical SD is larger for both metrics. |
| `growth_mean_reversion_half_life_days`; `long_run_weekly_log_growth` | 28; 0 | Avoid indefinite extrapolation of one rebound; a forecast judgment, not a biological duration. |
| `daily_variability_window_days` | 28 | Recent adjacent daily increments determine the observation-noise scale. |
| `report_log_sd_floor` | cases 0.08; deaths 0.12 | Death reporting is smaller and more susceptible to reconciliation; the death floor binds. |
| `report_noise_half_life_days` | 3.5 | Short correlated report fluctuations can span several days. |
| `report_pulse_probability_per_week` | cases 0.18; deaths 0.22 | Judgmentally elevated after documented surveillance/response disruption; deaths receive the larger allowance. |
| `report_pulse_factor`; positive probability; half-life | 1.35; 0.50; 7 days | Material temporary report shocks with no assumed directional bias. |
| `substantial_factor`; `sustained_endpoint_factor` | 1.15; 1.05 | 15% endpoint/growth-change threshold plus 5% terminal-week persistence. |
| `intervention_drift_per_week` | 0 | No source quantifies an incremental population-level intervention effect over this four-week window. Existing response pressure is already reflected in observed growth. |
| `cross_metric_lag_days` | None | The aggregate series does not identify a stable lag; metrics remain separate. |
| paths; seeds | 160,000 per metric; 20261006/20261007 | Reproducibility; maximum binomial Monte Carlo SE is 0.00125 before rounding. |

## Forecast probabilities and balance of forces

Exclusive probabilities are simulated frequencies. The script rounds the four exclusive regimes together using largest-remainder integer hundredths and defines `any_substantial_change` as the sum of the three rounded change events.

| Metric | Horizon | continued_trend | plateau | peak_decline | reacceleration | any_substantial_change |
|---|---|---:|---:|---:|---:|---:|
| cases | +1 | 0.47 | 0.30 | 0.07 | 0.16 | 0.53 |
| cases | +2 | 0.58 | 0.18 | 0.10 | 0.14 | 0.42 |
| cases | +3 | 0.60 | 0.13 | 0.13 | 0.14 | 0.40 |
| cases | +4 | 0.61 | 0.10 | 0.15 | 0.14 | 0.39 |
| deaths | +1 | 0.50 | 0.23 | 0.07 | 0.20 | 0.50 |
| deaths | +2 | 0.60 | 0.14 | 0.09 | 0.17 | 0.40 |
| deaths | +3 | 0.63 | 0.10 | 0.11 | 0.16 | 0.37 |
| deaths | +4 | 0.63 | 0.08 | 0.14 | 0.15 | 0.37 |

At +1, the sharp latest rebound competes with rapid mean reversion and reporting noise, leaving substantial probability on a soft return to the anchor-level band (plateau) and on further reacceleration. A clear decline is less likely immediately because it must reverse the current positive weekly slope and persist through the terminal week. At +2 to +4, `continued_trend` becomes modal: many paths retain broadly positive/noisy movement without exceeding the rule's relative-growth-change threshold. The fixed anchor-level plateau band becomes harder to land in as uncertainty accumulates, while the sustained decline tail grows. Reacceleration remains material but does not rise with horizon because it must be substantially faster than an already positive current growth estimate.

Deaths have a somewhat larger near-term reacceleration probability because their latest weekly factor, process variability, report-noise floor, and pulse allowance are all larger. This is not an imposed case-to-death ordering. Downward forces are the two prior weeks of falling reports, 28-day mean reversion, possible continued response pressure, and the fact that latest weekly totals remain below their values two weeks earlier. Upward forces are the newest 20.8%/29.5% weekly rebounds, documented spatial heterogeneity and re-emergence risk, and possible positive reporting catch-up. Temporary interruptions can push either direction and can also break the terminal-persistence tests.

Threshold/reporting sensitivity below shows raw `any_substantial_change` frequencies on the same paths. The 10%, 15%, and 20% classifications need not be monotone because widening the plateau band adds plateau paths while making directional changes harder. “No future reporting variation” retains growth uncertainty but removes future report noise and pulses.

| Metric | Horizon | 10% rule | 15% main | 20% rule | No future reporting variation |
|---|---|---:|---:|---:|---:|
| cases | +1 | 0.537 | 0.534 | 0.547 | 0.446 |
| cases | +2 | 0.451 | 0.421 | 0.407 | 0.399 |
| cases | +3 | 0.433 | 0.397 | 0.370 | 0.392 |
| cases | +4 | 0.426 | 0.387 | 0.356 | 0.392 |
| deaths | +1 | 0.507 | 0.498 | 0.498 | 0.376 |
| deaths | +2 | 0.423 | 0.395 | 0.376 | 0.361 |
| deaths | +3 | 0.406 | 0.372 | 0.346 | 0.366 |
| deaths | +4 | 0.399 | 0.366 | 0.338 | 0.370 |

## Reporting, response, and uncertainty assessment

Reporting artifacts are part of the requested reported-series target and are not corrected away. Recent daily case increments range from 40 to 99 and death increments from 19 to 51; isolated spikes can be ordinary variation, reconciliation, or catch-up. The public evidence of staff protests, earlier strikes, and response-capacity disruption raises the chance of temporary gaps and later batches. Conversely, strengthened or more complete surveillance can raise reported incidence without the same increase in underlying transmission. The model therefore permits both positive and negative temporary shocks; the near-term sensitivity difference shows that this materially affects the forecast.

Africa CDC's high-level assessment supports two competing readings: observed declines in some places and sustained response pressure are compatible with further control, while heterogeneous increases, re-emergence, and incomplete/tardy reporting argue against declaring a national peak. No cited source supplies a quantified incremental pharmaceutical or other intervention effect for these horizons. The model sets added intervention drift to zero rather than inventing one; any ongoing aggregate effect already present is carried through the observed current trajectory and mean-reverting uncertainty.

Leading indicators are subsequent complete weekday-matched seven-day increments, persistence or reversal of the newest rebound, revisions to cumulative confirmed totals, report gaps followed by batches, sustained case/death divergence, and high-level evidence that data completeness or access has changed. A single daily jump is weaker evidence than two or more consistently aligned weekly increases, but a reporting batch can itself change this forecast's reported-curve regime.

Key uncertainties are the unconfirmed nature of the one-week rebound, aggregate national data masking offsetting local curves, the 15%/5% event thresholds, the 28-day mean-reversion choice, growth-versus-reporting variance decomposition, unknown report-delay and revision processes, lack of an identified case-to-death lag, and absence of out-of-sample probability calibration. Two-decimal output satisfies the contract but does not imply two-decimal epidemiological certainty.

## Reproduction and self-check

Run `python reasoning/code/turning_points_2026-10-06.py` from `/work`. The rerun-selected deliverable is [2026-10-06_full_v2.csv](/work/forecasts/turning_points/2026-10-06_full_v2.csv); the [v2 audit JSON](/work/reasoning/code/2026-10-06_turning-point-audit_v2.json) stores parameters, intervals, fitted statistics, raw probabilities, sensitivities, rounded rows, and the input hash. Every CSV value is reconstructible from its simulation frequency and the documented largest-remainder rounding.

The persistent validator [validate_turning_points_2026-10-06.py](/work/reasoning/code/validate_turning_points_2026-10-06.py) reports: 40 unique rows; exact required header; DRC only; two metrics, five events, and four horizons; two decimal probabilities in [0,1]; and, at every metric/horizon, exact decimal identities `continued_trend + any_substantial_change = 1` and `any_substantial_change = plateau + peak_decline + reacceleration`. Horizon dates are the first four Sundays strictly after the forecast date, day offsets are from the anchor, and no monotonicity constraint was applied.
