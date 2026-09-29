DRC turning-point forecast — 2026-09-29

Forecast date: 2026-09-29 UTC. Frozen information cutoff: 2026-09-29T08:48:40Z. Source commit supplied by runtime: `116c22208607e19150d5e65a1d33b405b55ca498`. This is a DRC-only, population-level forecast of mutually exclusive endpoint regimes in **new reported confirmed cases** and **new confirmed deaths**. It does not forecast cumulative totals or spillover. Probabilities are model-conditional judgments, not empirically calibrated frequencies.

The shared anchor is **2026-09-26**: **8,067 cumulative confirmed cases** and **3,901 cumulative confirmed deaths**, each reported on that date. The three calendar days after the anchor and before the issue date are unobserved, not zero. Simulation starts at the anchor and includes that gap.

| Horizon | Sunday endpoint | Days from anchor |
|---|---|---:|
| +1 | 2026-10-04 | 8 |
| +2 | 2026-10-11 | 15 |
| +3 | 2026-10-18 | 22 |
| +4 | 2026-10-25 | 29 |

Evidence and provenance. All outbreak figures below come exclusively from [the frozen DRC series](/work/data/processed/DRC_numerical_data_daily.csv). Its SHA-256 is `99508264da8df0211b3a57aad5cee37b35600c582ecd27eb24b7e8974027dd88`. The [local metadata](/work/data/processed/DRC_numerical_data_daily_metadata.json) identifies the national INSP/INRB source and the 2026-09-26 report: [INSP report landing page](https://insp.cd/sitrep-n135-mve-bdbv-26-09-2026/). This URL is provenance from the repository, not a web count input; the report was not fetched. The metadata's top-level `checked_at` is 2026-07-17 and is stale relative to its September records. Availability is therefore taken from the frozen runtime/bundle contract, not that timestamp. The series' report dates are at or before the cutoff; individual publication timestamps are not supplied. Metadata records source reconciliation on 2026-08-08 and 2026-08-25; processed values remain authoritative. No alternative source counts or WHO weekly totals were merged.

External method context: Gostic et al., published **2020-12-10**, [Practical considerations for measuring the effective reproductive number, Rt](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008409), accessed 2026-09-29. Its population-surveillance findings support accounting for reporting delays, changing observation processes and smoothing uncertainty. Its right-truncation warning concerns inference of recent infections; it does not prove that these report-date totals will be revised upward. No disease-specific delay or numerical parameter is borrowed from that paper. Search also surfaced undated, mutable EpiNow2 documentation; it was not used as a frozen forecast input. Only public statistical/surveillance context was used; no operational biological or clinical material was sought or retained.

Arithmetic uses matched seven-day cumulative differences, `W(t)=C(t)-C(t-7)`, not growth of the cumulative curve. Seven full anchor-aligned weeks inform variability. There is no interpolation, forward-filling, or treating absent reports as zeros. The death value missing on 2026-09-16 does not prevent exact weekly differences.

| Seven-day interval (start exclusive, end inclusive) | New cases | New deaths |
|---|---:|---:|
| 2026-08-08 → 2026-08-15 | 4945 − 4294 = 651 | 2325 − 1960 = 365 |
| 2026-08-15 → 2026-08-22 | 5514 − 4945 = 569 | 2642 − 2325 = 317 |
| 2026-08-22 → 2026-08-29 | 6041 − 5514 = 527 | 2911 − 2642 = 269 |
| 2026-08-29 → 2026-09-05 | 6604 − 6041 = 563 | 3175 − 2911 = 264 |
| 2026-09-05 → 2026-09-12 | 7200 − 6604 = 596 | 3475 − 3175 = 300 |
| 2026-09-12 → 2026-09-19 | 7672 − 7200 = 472 | 3699 − 3475 = 224 |
| 2026-09-19 → 2026-09-26 | 8067 − 7672 = 395 | 3901 − 3699 = 202 |

**Cases: declining**, with a less negative latest weekly growth rate. The latest two week-over-week ratios are 472/596 = 0.7919 and 395/472 = 0.8369. Latest `r=ln(395/472)/7` = -0.025442/day; the associated halving time `ln(2)/abs(r)` is 27.2 days. The model anchor growth `g0=0.65 ln(395/472) + 0.35 ln(472/596)` is -0.197402/week (-0.028200/day), a descriptive halving time of 24.6 days if maintained. There is no positive doubling time for this declining incidence curve.

**Deaths: declining**, with a less negative latest weekly growth rate. The latest two week-over-week ratios are 224/300 = 0.7467 and 202/224 = 0.9018. Latest `r=ln(202/224)/7` = -0.014768/day; the associated halving time `ln(2)/abs(r)` is 46.9 days. The model anchor growth `g0=0.65 ln(202/224) + 0.35 ln(224/300)` is -0.169444/week (-0.024206/day), a descriptive halving time of 28.6 days if maintained. There is no positive doubling time for this declining incidence curve.

No Rt proxy is computed: the required generation-interval and reporting-delay assumptions are not identified by this aggregate report-date series. Case and death weekly reductions occur in the same aligned windows. A causal case-to-death lag may exist, but these data cannot estimate it reliably; `cross_metric_lag_days=None` means independent marginal fits with no forced shift or case/death probability ordering. A case-linked death forecast would risk adding an unidentifiable lag to a trend already present in reported deaths.

Prior comparison. Read the latest mounted [2026-09-22 reasoning](/work/reasoning/2026-09-22_turning-point-forecast-full.md) and [prior CSV](/work/prior_forecasts/turning_points/2026-09-22_full.csv). Only the 2026-09-27 horizon has elapsed by this issue time; there is no 2026-09-27 observation. It is therefore **not scored as resolved**. Through 2026-09-26, the one-day-early, matched-week proxy is 395 versus 472 cases and 202 versus 224 deaths, reductions of 16.3% and 9.8%. The prior assigned continued-trend probabilities 0.61/0.71 and any-change probabilities 0.39/0.29 (cases/deaths) to 2026-09-27. Those observations support continuing *incidence decline*, although the prior incorrectly described growth using cumulative ratios and compared offset weekly intervals. They cannot establish a calibrated success/failure for its unspecified numerical event boundaries. Later prior horizons have not elapsed. The current run corrects both arithmetic issues, explicitly distinguishes continuing decline from a new stronger downturn, adds reporting variation to the event probabilities, and removes the prior's unsupported lag and imposed death/case ordering. No probability parameter is fitted to this single unresolved prior outcome.

Endpoint definition and disjoint classification. Let `L(t)` be the simulated log ratio of the trailing seven-day reported rate at horizon t to that at the anchor; let `G(t)=7 L(t)/t`. This measures net change from now, not whether a turning point occurred at any earlier time. The default threshold is `b=ln(1.15)=0.139762`, and rules are applied in this order:

1. `plateau` if `abs(L(t)) <= b`: endpoint reported incidence is within the reciprocal band [1/1.15, 1.15] of the anchor. A rise followed by a return, or a fall followed by a return, is assigned here.
2. `reacceleration` if outside that band and `G(t)-g0 > b`: average weekly growth has increased substantially relative to the current trajectory. This includes markedly slower contraction as well as renewed positive growth, consistent with an upward growth-rate change.
3. `peak_decline` if outside that band, `G(t)-g0 < -b`, `L(t)<-b`, and `L(t)-L(t-7)<-ln(1.05)`: a substantially stronger net downturn than today's decline, with at least a further 4.76% contraction of the seven-day rate over the final week. The recent observed local peak can precede the anchor; a new peak inside the forecast window is not required.
4. `continued_trend` otherwise: the current broad decline regime persists without meeting one of the specified substantial-change criteria. This includes noisy or weakly supported endpoint departures.

The already declining anchor creates semantic overlap between continued decline and peak/decline. The relative-growth threshold resolves it explicitly: ordinary continuation of today's decline is not automatically a new turning point. `plateau` is deliberately an endpoint-level definition required by the task, so it takes precedence even if the terminal instantaneous slope is nonzero. The final-week test only checks persistence of a decline at that endpoint; no ever-crossed event is used.

Computational method. This is a stochastic local-growth model of the smoothed **reported** series, not a mechanistic transmission or latent infection model. For each metric, compute six consecutive log weekly ratios from seven weeks. Let `s=max(sample_sd(ratios),0.12)`. Initialize `g(0)~Normal(g0,s*sqrt(0.65^2+0.35^2))`. For each future day, `g(t)=mu+phi*(g(t-1)-mu)+Normal(0,s/sqrt(7))`, `phi=2^(-1/28)`, `mu=0`. Integrate `x(t)=x(t-1)+g(t)/7`, starting at zero. This models the log trailing-week rate directly; no point count forecast is emitted.

Reporting variation is part of the target: `e(0)~Normal(0,sigma_report)`, `e(t)=rho*e(t-1)+Normal(0,sigma_report*sqrt(1-rho^2))`, `rho=2^(-1/3.5)`. Use `sigma_report=max(daily_CV/sqrt(7),metric_floor)` from available adjacent daily differences in the final 28 days. Add pulses `p(t)=2^(-1/7)*p(t-1)+J(t)`, with daily pulse probability `1-(1-p_week)^(1/7)` and equal-probability positive/negative `ln(1.35)` amplitudes. Set `L(t)=x(t)+e(t)-e(0)+p(t)`, so the observed anchor is fixed exactly and its possible observation distortion can resolve later. Pulse effects may represent delayed batches, reporting interruption or changing ascertainment; they are not evidence of a known event. Report-date delays are not corrected away. Observed variability partly overlaps process variability, so this deliberately conservative decomposition may widen uncertainty; it is not an identified measurement-error model.

| Fitted quantity | Cases | Deaths |
|---|---:|---:|
| g0_per_week | -0.197402 | -0.169444 |
| empirical_growth_sd | 0.123402 | 0.142285 |
| process_sd | 0.123402 | 0.142285 |
| initial_growth_sd | 0.091100 | 0.105040 |
| daily_cv | 0.222726 | 0.275513 |
| report_log_sd | 0.084183 | 0.120000 |
| daily_increments_used | 28.000000 | 26.000000 |

Named judgment parameters and their basis (all live in `P` in the script):

| Parameter | Value | Basis / limitation |
|---|---|---|
| week_days; history_weeks | 7; 7 | Match day-of-week boundaries; recent variability without giving the July reporting jump direct trend weight. |
| recent_growth_weight | 0.65 newest, 0.35 preceding | Prefer fresh trend while avoiding dependence on one weekly ratio. |
| growth_innovation_sd_floor_per_sqrt_week | 0.12 | Modest extra uncertainty if recent data become too smooth; empirical SD exceeds it for both metrics. |
| growth_mean_reversion_half_life_days; long_run_weekly_log_growth | 28; 0 | Avoid indefinite extrapolation of contraction; four-week memory is a forecast judgment, not a biological duration. |
| daily_variability_window_days | 28 | Recent report variability; omit only undefined adjacent differences for the noise calculation. |
| report_log_sd_floor | cases 0.08; deaths 0.12 | Death series is smaller, has a missing daily value and is susceptible to delayed reconciliation; floors are judgmental. |
| report_noise_half_life_days | 3.5 | Short-lived correlated reporting fluctuations across a week. |
| report_pulse_probability_per_week | cases 0.10; deaths 0.15 | Low-frequency disruption allowance, larger for deaths; neither is estimated as an observed event frequency. |
| report_pulse_factor; report_pulse_positive_probability; report_pulse_half_life_days | 1.35; 0.5; 7 | Material but temporary report-level shocks; no evidence warrants a directional bias. |
| substantial_factor | 1.15 | 15% reciprocal level band and 0.139762/week growth-change band; defines substantial, not a fitted fact. |
| sustained_decline_factor | 1.05 | Require terminal-week persistence, rather than a single downward excursion. |
| sensitivity_substantial_factors | 1.10, 1.20 | Reclassify the same paths to expose threshold dependence. |
| intervention_drift_per_week; cross_metric_lag_days | 0; None | No quantified response effect or identifiable lag supplied; independent metric trajectories. |
| seed; simulation_paths_per_metric; horizon_count | 20260929 (+1 for deaths); 120000; 4 | Reproducibility and Monte Carlo precision; at most 0.00145 sampling SE per unrounded probability. |

Every emitted probability is the simulated frequency of its endpoint label. Exclusive probabilities are rounded together by the largest-remainder method in integer hundredths (ties follow regime order). `any_substantial_change` is then the sum of the three rounded change probabilities. No probability is typed into a forecast matrix, and no cross-horizon monotonicity is imposed.

| Metric | Horizon | continued_trend | plateau | peak_decline | reacceleration | any_substantial_change |
|---|---|---:|---:|---:|---:|---:|
| cases | +1 | 0.49 | 0.33 | 0.15 | 0.03 | 0.51 |
| cases | +2 | 0.66 | 0.19 | 0.10 | 0.05 | 0.34 |
| cases | +3 | 0.67 | 0.14 | 0.08 | 0.11 | 0.33 |
| cases | +4 | 0.65 | 0.12 | 0.07 | 0.16 | 0.35 |
| deaths | +1 | 0.34 | 0.35 | 0.22 | 0.09 | 0.66 |
| deaths | +2 | 0.52 | 0.22 | 0.15 | 0.11 | 0.48 |
| deaths | +3 | 0.57 | 0.16 | 0.13 | 0.14 | 0.43 |
| deaths | +4 | 0.59 | 0.13 | 0.11 | 0.17 | 0.41 |

Balance behind the probabilities. Declining matched-week reports in both metrics place the anchor in contraction; continuation therefore remains a serious possibility at every endpoint. The latest contraction is less steep than the preceding week, and model mean reversion lets that decline soften into a plateau or a marked upward change in growth. Persistent negative growth shocks support the stronger peak/decline tail; positive shocks and report catch-up support reacceleration. Death uncertainty is wider because its fitted variability and reporting floor are larger, without assuming its probability of change must be below the case probability. As endpoints move out, accumulated growth uncertainty competes with the shrinking chance of ending inside the fixed anchor-level plateau band. Each row above results from that balance at its own endpoint, rather than a cumulative chance of ever turning.

Threshold sensitivity, using identical paths. Entries are `any_substantial_change`; the last column removes future observation noise and pulses, retaining initial growth uncertainty. This is a diagnostic of reporting effects, not an alternative estimate of true transmission.

| Metric | Horizon | 10% threshold | 15% main | 20% threshold | No future reporting variation |
|---|---|---:|---:|---:|---:|
| cases | +1 | 0.543 | 0.517 | 0.556 | 0.392 |
| cases | +2 | 0.503 | 0.343 | 0.345 | 0.289 |
| cases | +3 | 0.506 | 0.333 | 0.296 | 0.309 |
| cases | +4 | 0.522 | 0.351 | 0.284 | 0.338 |
| deaths | +1 | 0.650 | 0.656 | 0.676 | 0.525 |
| deaths | +2 | 0.565 | 0.480 | 0.471 | 0.413 |
| deaths | +3 | 0.555 | 0.426 | 0.409 | 0.395 |
| deaths | +4 | 0.560 | 0.410 | 0.391 | 0.394 |

Reporting and response assessment. The isolated last-day increments increase from 43 to 78 cases and from 19 to 49 deaths (2026-09-25 to 2026-09-26), while full-week totals remain lower. These may reflect batching or ordinary report variability; they do not establish renewed transmission. The missing 2026-09-16 death observation, historical source corrections, and the three-day gap after the latest report make reporting artifacts plausible. A missing date is not evidence of a zero and is not itself evidence of a biological decline. Delayed death backfill or expanded ascertainment can produce upward reported regimes even if underlying transmission falls; interruptions can produce downward reported regimes. The simulation counts these changes as events rather than discarding them. It does not automatically apply an infection-date right-truncation correction to report-date totals.

The frozen counts and metadata do not identify intervention timing, population coverage or effectiveness. The observed fall is compatible with aggregate response effects, changing access or surveillance, or ordinary epidemic variation, but does not attribute causality. No verified evidence here supports a specific incremental pharmaceutical effect within these four horizons; no such effect is inserted. Possible ongoing nonpharmaceutical response effects are absorbed in the observed trend, without assuming they strengthen. Access or security disruption is an unquantified uncertainty, not an asserted current event. This counts-only analysis has no new verified qualitative response information.

Leading indicators are complete subsequent seven-day increments aligned to the same weekday, revisions to cumulative confirmed totals, persistence or reversal of the September contraction, sustained case/death divergence, and evidence of changing completeness. A single report spike is weaker evidence than a sustained increase in rolling weekly reports, but either can affect the target. Principal uncertainties are the regime threshold, the unestimated 28-day persistence assumption, process/reporting decomposition, lack of data vintages or a reporting-delay distribution, aggregate geography, and absence of validated out-of-sample calibration. The sensitivity table is limited to classification and reporting assumptions; it does not quantify every structural uncertainty. Two decimals meet the file contract and do not imply two-decimal epidemiological certainty.

Reproduction: run `python reasoning/code/turning_points_2026-09-29.py` from `/work`. [Persistent code](/work/reasoning/code/turning_points_2026-09-29.py) computes all inputs, simulations, rounding, this note and the [CSV](/work/forecasts/turning_points/2026-09-29_full.csv). The [audit JSON](/work/reasoning/code/2026-09-29_turning-point-audit.json) contains all parameters, fitted statistics, raw simulation label counts and sensitivity counts, allowing every CSV value to be reconstructed as `count/120000` followed by documented coherent rounding. The code selects the next free `_vN` suffix on a rerun. Self-check passed: 40 unique rows; exact requested header, DRC only, both metrics, five events, four Sundays strictly after the forecast date; correct anchor day differences; all probabilities in [0,1]; both probability identities hold exactly in decimal arithmetic. No monotonicity constraint was applied.
