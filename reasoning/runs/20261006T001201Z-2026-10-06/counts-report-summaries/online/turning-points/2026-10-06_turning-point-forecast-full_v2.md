# DRC reported-curve turning-point forecast, 6 October 2026

The final artifact is [2026-10-06_full_v2.csv](/work/forecasts/turning_points/2026-10-06_full_v2.csv). This is a population-level forecast of **regimes in new reported confirmed cases and new confirmed deaths**, separately. It does not export predicted counts. Probabilities are conditional on the frozen repository and the explicit scenario/threshold judgments below; they are not empirically calibrated probabilities.

The runtime forecast date is **2026-10-06**; the information cutoff is **2026-10-06T14:39:38Z**. The common anchor is **2026-10-02**, with **8,442 cumulative confirmed cases and 4,080 cumulative confirmed deaths**, both observed that day. These totals identify the anchor only. All growth calculations and regime classifications use additions to the cumulative series. There are four unobserved calendar days between the anchor and issue date; they are forecast uncertainty, never zero reports.

| Horizon | Endpoint (Sunday) | Days from anchor |
|---|---|---:|
| +1 | 2026-10-11 | 9 |
| +2 | 2026-10-18 | 16 |
| +3 | 2026-10-25 | 23 |
| +4 | 2026-11-01 | 30 |

Each horizon is a separate endpoint comparison with the anchor trajectory, not a probability that a turning point has ever occurred by that date. No monotonic constraint is applied. November 1 is the fourth Sunday strictly after the runtime date, as requested.

## Evidence and cutoff

The only current-outbreak case/death numerical input is [data/processed/DRC_numerical_data_daily.csv](/work/data/processed/DRC_numerical_data_daily.csv). The file hash and every numerical input used by the model are recorded in [the audit JSON](/work/reasoning/code/2026-10-06_turning-point-audit_v2.json). No WHO weekly counts, web counts, or figures from other countries enter the national series.

Directory discovery found newer evidence inside the four consolidated `*_summary.json` files than in the dated run-log filenames. Their report histories extend through **3 October 2026**, before the cutoff. The selected high-level evidence is:

* [Context summary](/work/data/context-summaries/context_summary.json): entry 267 records a security-related suspension of response activities in Nizi on 28 September (INSP publication/report-history date 29 September). Entry 252 describes incomplete community-engagement reporting in Ituri through 1 October (history date 2 October); this is a reporting-system indicator, not a national case-ascertainment percentage. Entry 262 reports a Bas-Uele fuel constraint worsening by 30 September (history date 1 October). Entry 273 notes incomplete geographic allocation of some confirmed deaths in the 2 October table (history date 3 October). Entry 188 documents partial resolution of community resistance in Tshopo, with differing tallies across report sections; only the qualitative improvement is used.
* [Spread summary](/work/data/spread-summaries/spread_summary.json): DRC entries 49, 57, 59, 62 and 75 retain recent activity in Makiso-Kisangani, Rungu, Kalunguta, Lubero and Kayna through 2 October (history date 3 October). Continued geographically dispersed activity limits confidence that the September decline will immediately resume. These are location/status findings, not additional count inputs or a spillover forecast.
* [NPI summary](/work/data/npi-summaries/npi_summary.json): entries 140 and 147 describe continuing community outreach in North Kivu and Bas-Uele through 2 October; entry 158 describes variable surveillance follow-up in Sud Ubangi (latest history date 3 October). This supports a possible downward scenario but does not establish a causal effect size or uniformly improving coverage.
* [Pharmaceutical summary](/work/data/pharma-summaries/pharma_summary.json): the latest eligible report history is dated 3 October, including `2026-10-02_bundibugyo_sitrep.pdf`. Detailed intervention material was excluded under the requested boundary; the bounded review did not identify separable evidence sufficient to quantify a pharmaceutical effect during these horizons. The model's pharmaceutical growth offset is explicitly zero. This is absence of a quantified forecast adjustment, not a claim that interventions have no effect or that none exist.

The dated context run log is 26 September; the latest spread/pharma run logs are 28 September. They are older processing records, not the latest consolidated evidence. Summary publication-history dates and observation dates are kept distinct. No post-cutoff material was used. The numerical CSV has report dates rather than publication timestamps; its eligibility relies on the pipeline's frozen-input contract and the repository's pre-cutoff source histories.

[National-series metadata](/work/data/processed/DRC_numerical_data_daily_metadata.json) records a same-date source/parser disagreement on 1 October: the retained series has 8,376 cases and 4,042 deaths, while the alternative parser returned 4 and 2. The latter are not substituted or interpreted as cumulative totals. The metadata's `checked_at` field is stale relative to its October content, and a source filename/page date differs from its reporting period. The latest provenance points to [INSP SitRep 141](https://insp.cd/sitrep-n141-mve-bdbv-01-10-2026/) and its [repository-listed report URL](https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_141_02_10_2026.pdf), with report history dated 3 October. These URLs are provenance copied from the repository, not documents opened for this forecast. The processed series remains authoritative despite these inconsistencies.

External research was limited to population-level statistical methods, accessed **6 October 2026**:

* [Hyndman and Athanasopoulos, Forecasting: Principles and Practice, 3rd edition (2021), §8.2](https://otexts.com/fpp3/holt.html) describes damping a trend rather than extrapolating it indefinitely. This motivates the damped-slope scenario; the forecast here is not a fitted Holt model and imports no parameter estimate from the book.
* [EpiNow2, model definition for right-truncation estimation](https://epiforecasts.io/EpiNow2/articles/estimate_truncation.html), undated documentation, describes inference from multiple historical snapshots. It supports retaining uncertainty when such snapshots are unavailable. No software-specific default or current-outbreak estimate is imported. The generic method predates this issue; the documentation's exact publication timestamp is not supplied, so it supplies methodological background only.

These sources do not justify the specific scenario weights, thresholds, or delay assumptions, which remain explicit forecast judgments. No operational biological or clinical material contributes to the model or artifacts.

## Growth read and arithmetic

Seven-day cumulative differences use matching weekdays and complete observed boundaries. All recent daily observations needed by this calculation are present; no missing date is filled with zero. The six complete weeks avoid most early-outbreak reporting discontinuities while preserving the recent rise, decline and rebound.

| Metric | Cumulative boundaries, 21 Aug → 28 Aug → 4 Sep → 11 Sep → 18 Sep → 25 Sep → 2 Oct | Weekly additions |
|---|---|---|
| Cases | 5458, 5945, 6522, 7113, 7614, 7989, 8442 | 487, 577, 591, 501, 375, 453 |
| Deaths | 2606, 2862, 3134, 3437, 3676, 3852, 4080 | 256, 272, 303, 239, 176, 228 |

Cases: the latest weekly addition is `8442 − 7989 = 453`, versus `7989 − 7614 = 375`. The ratio is `453/375 = 1.208`, a **20.8% rebound**. The new-report growth rate is `ln(453/375)/7 = 0.026995/day`, with a conditional doubling time `ln(2)/r = 25.68 days`. The preceding ratios were 0.8477 and 0.7485, so this is a reversal after two declining weekly additions. The longer comparison remains mildly negative: `ln(453/501)/14 = −0.007194/day`, a conditional halving time of 96.35 days. The endpoint is therefore **rebounding/accelerating after decline**, with an uncertain persistent trend, not an established return to sustained rapid growth.

Deaths: `4080 − 3852 = 228`, versus `3852 − 3676 = 176`; `228/176 = 1.29545`, a **29.55% rebound**. `ln(228/176)/7 = 0.036980/day`, giving a conditional doubling time of 18.74 days. The preceding ratios were 0.7888 and 0.7364. `ln(228/239)/14 = −0.003366/day`, a conditional halving time of 205.95 days. The new-death curve is also **rebounding after decline**, with greater reporting uncertainty. Doubling/halving times describe smoothed new reports if those rates persisted; they are not predictions for cumulative totals.

No Rt proxy is calculated: report-date data and uncertain reporting processes do not require a generation-time assumption to answer this endpoint question. No quantitative biological case-to-death lag is inferred. Deaths use their own observed growth, historical volatility and anchor; a slower adjustment assumption is explored separately as a judgment about the reported curve.

## Method and named judgments

[reasoning/code/turning_points_2026-10-06.py](/work/reasoning/code/turning_points_2026-10-06.py) is the runtime contract. It uses only the Python standard library and can be run from `/work` with `python reasoning/code/turning_points_2026-10-06.py`. It writes a newly suffixed CSV and calculation audit, preserving previous runs. The final CSV is v2 because the model was rerun after adding an explicit decline-duration check; the probabilities did not change. The audit contains unrounded component probabilities and conditional probabilities for every scenario, metric and horizon.

Let `W_j` be a seven-day addition, `r_j = ln(W_j/W_(j−1))/7`, `r0` the latest rate, `s = sample_SD(r_j)` over five comparisons, and `t` the actual number of days from the anchor. Model `X_t = ln(I_t/I_0)`, where `I` denotes the smoothed rate of **new reports** represented by a weekly addition. Only regime probabilities are exported.

There are three uncertain future-slope scenarios:

| Scenario | Weight | Target slope `m` | Basis |
|---|---:|---|---|
| `damped_continuity` | 0.50 | Mean of the five recent `r_j` | A single rebound week may fade; give the mixed recent history half the mass. |
| `renewed_decline` | 0.25 | Mean of the negative `r_j` | Observed September declines plus ongoing outreach/surveillance support a return to slowing. No efficacy is inferred. |
| `disruption_or_reporting_rebound` | 0.25 | `r0 + 0.5s` | Continued geographic activity, access constraints and reporting reconciliation support an upward alternative. |

These are scenario weights, not the requested regime probabilities; each scenario can produce every regime. The final probabilities are calculated by integrating their distributions over the endpoint thresholds. Equal up/down alternative weights reflect conflicting evidence rather than a measured balance of causal effects.

Within scenario `m`, the mean slope gradually changes from `r0` toward `m`: `r(u)=m+(r0−m)exp(−u/τ)`. Thus

`μ_m(t) = m t + (r0−m)τ(1−exp(−t/τ))`.

`slope_adjustment_days` sets `τ=14` for cases and `τ=21` for deaths. These two/three-week timescales are subjective persistence assumptions; the extra week for deaths represents possible later adjustment and backfill, not an estimated clinical lag. Sensitivity to 14, 21 and 28 days is reported below. No pharmaceutical growth adjustment is added (`pharmaceutical_growth_offset_per_day=0`).

Let `u = max(sqrt(1/W_last+1/W_previous)/7, 0.5s)`. This combines a count-noise lower bound with persistent slope uncertainty at half the observed between-week SD (`slope_uncertainty_sd_multiple`). Let `v = max(reporting_floor, CV(last 14 daily additions)/sqrt(7))`. The 14-day window supplies recent within-week variability, while `reporting_log_sd_floor` is 0.10 for cases and 0.15 for deaths. These floors allow unmeasured revisions and additional death backfill; they are not fitted reporting-delay estimates. Conditional on each scenario:

`X_t ~ Normal(μ_m(t), σ(t)^2)`, where `σ(t)^2 = (u t)^2 + 2 v^2`.

The first variance term represents uncertain persistent slope; the second represents uncertain reported levels at both ends of the comparison. The observed anchor total is fixed, while the interpretation of its recent rate and its comparability with future reports remains uncertain. Short-lived backlog effects are represented by level uncertainty and the upward scenario. A Gaussian endpoint model does not separately identify backlog size or transmission.

| Derived quantity | Cases | Deaths |
|---|---:|---:|
| `r0` per day | 0.026995 | 0.036980 |
| Mean recent slope | −0.002068 | −0.003309 |
| Negative-slope target | −0.032492 | −0.038803 |
| Upward target | 0.041944 | 0.054092 |
| Persistent slope SD `u` | 0.014949 | 0.017112 |
| Reporting log SD `v` | 0.100000 | 0.150000 |

Endpoint classifications use three named boundaries: `a=ln(0.80)`, `b=ln(1.20)`, and `c_t=max(b, r0 t+ln(1.25))`:

* `peak_decline`: `X_t < a`, a clear reduction of more than 20% in the smoothed rate of new reports relative to the anchor.
* `plateau`: `a ≤ X_t ≤ b`, net incidence within −20% to +20% of its anchor level. A path rising then returning near baseline is assigned here, even if it contained a transient peak. This is the specified net endpoint convention, not a requirement that every intervening day be flat.
* `continued_trend`: `b < X_t ≤ c_t`, continued net growth without a marked upward departure from the current rebound trajectory.
* `reacceleration`: `X_t > c_t`, more than 25% above the extrapolated current growth trajectory and outside the plateau band. Current rebound alone does not automatically qualify as future reacceleration.

The thresholds are judgments about meaningful changes in a noisy reported series, not biological constants. They are exhaustive and disjoint for the present positive anchor slopes. The implementation deliberately asserts positive current growth; this classifier would need revisiting for a declining or quiescent anchor.

To make the `peak_decline` label internally consistent with sustained decline, the endpoint model uses a smooth log-incidence path convention `L(u)=r0 u+(X_t−r0 t)(u/t)^2` between anchor and horizon. For negative endpoints below `a`, this path starts with the observed positive slope, peaks at `u*=r0 t²/[2(r0 t−X_t)]`, and then declines to the endpoint. `sustained_decline_min_days=6` requires at least six days of declining smoothed incidence before the horizon. The code verifies that even the least negative endpoint in the decline class satisfies this condition at all horizons, including the threshold sensitivities. This is a modeling convention, not evidence that the true daily path will be quadratic; short-lived reporting fluctuations can differ substantially. It lets the forecast represent a peak and sustained decline without replacing the user's net endpoint criterion with an “ever peaked” event.

For each scenario, compute `F_m(z)=Φ((z−μ_m)/σ)`. The four probabilities are `F_m(a)`, `F_m(b)−F_m(a)`, `F_m(c_t)−F_m(b)`, and `1−F_m(c_t)` for decline, plateau, continuation and reacceleration, respectively. Weight by 0.50/0.25/0.25 and sum. As an example, case plateau at +1 is `0.50×0.495454 + 0.25×0.611070 + 0.25×0.306448 = 0.477107` before rounding.

`rounding_units=100` applies largest-remainder apportionment to the four disjoint probabilities, so they sum to exactly 100 percentage points. The aggregate is then the integer sum of plateau, decline and reacceleration; continuation is its complement. This can differ from independently rounding each probability by one percentage point, but avoids incoherent totals. The code documents every judgment parameter; the audit exposes every calculation.

## Results and interpretation

| Metric | Horizon | Continued | Any substantial change | Plateau | Peak/decline | Reacceleration |
|---|---|---:|---:|---:|---:|---:|
| Cases | +1 | 0.42 | 0.58 | 0.48 | 0.02 | 0.08 |
| Cases | +2 | 0.48 | 0.52 | 0.34 | 0.06 | 0.12 |
| Cases | +3 | 0.45 | 0.55 | 0.27 | 0.13 | 0.15 |
| Cases | +4 | 0.42 | 0.58 | 0.22 | 0.20 | 0.16 |
| Deaths | +1 | 0.49 | 0.51 | 0.33 | 0.03 | 0.15 |
| Deaths | +2 | 0.58 | 0.42 | 0.22 | 0.04 | 0.16 |
| Deaths | +3 | 0.58 | 0.42 | 0.18 | 0.08 | 0.16 |
| Deaths | +4 | 0.55 | 0.45 | 0.16 | 0.12 | 0.17 |

At +1, the short interval leaves much of the case distribution near the anchor despite positive growth, making plateau the modal case regime. The stronger observed death rebound, slower assumed adjustment and larger reporting noise leave continuation as its modal regime. At +2, persistence of the rebound moves probability out of the fixed plateau band, reducing the aggregate change probability for both metrics. At +3 and +4, the renewed-decline scenario and accumulating slope uncertainty increase the lower tail, while access/reporting disruption sustains an upper tail. Continuation remains the largest individual category at these later horizons, even where the combined alternatives exceed it. The higher death continuation probability is a consequence of its own series and persistence assumption, not a copied case curve.

The negative/soft-turn forces are the preceding sustained reductions in weekly additions and continuing public response activity. The upward forces are the latest increases, ongoing geographically dispersed reports, resistance, and access/logistics constraints. Reporting changes affect the target itself: recovery of reporting completeness, reconciliation of prior reports, or changing confirmation coverage can produce a reported reacceleration without an equivalent change in transmission. Conversely, delayed or missing reporting can mimic a decline. The four-day data gap and death geographic-allocation problem make these possibilities material. A specific backlog dump is **not established** for the latest week, and no unsupported attribution is made.

Changing the plateau/reacceleration log thresholds by ±25% gives unrounded substantial-change ranges of approximately **55–64%, 51–55%, 54–56%, 57–59%** for cases and **50–54%, 42–43%, 42–43%, 45–46%** for deaths. Varying adjustment time from 14 to 28 days gives broader ranges: **54–58%, 44–52%, 44–55%, 46–58%** for cases and **50–53%, 40–47%, 39–50%, 40–53%** for deaths. These are sensitivity ranges, not confidence intervals. They show that persistence judgments matter more than hundredth-level reporting precision, especially at later horizons. The scenario weights and path convention remain additional unquantified model uncertainty.

## Prior comparison and learning

The mounted prior is [29 September reasoning](/work/reasoning/2026-09-29_turning-point-forecast-full.md), with [its CSV](/work/prior_forecasts/turning_points/2026-09-29_full.csv). Its first endpoint, **4 October**, has passed the present issue date, but **has not been reached by the observed series**, which ends 2 October. Therefore no endpoint outcome, Brier score or calibration result is available. No outcome is filled in from the web. The later prior endpoints have not passed the issue date.

A partial directional comparison is possible: the prior anchor-week additions were **395 cases and 202 deaths** through 26 September. The current seven-day additions through 2 October are **453 and 228**, increases of **14.68% and 12.87%**, respectively. These shifted seven-day windows overlap by one day, so this is a partial descriptive comparison, not an independent weekly score. Since the old anchor, the series has added 375 confirmed cases and 179 confirmed deaths over six days. The earlier downward signal has weakened; its reversal is a reason to preserve positive continuation and upward uncertainty.

The prior additionally computed growth and doubling times from cumulative totals and described falling weekly additions as “still growing.” That interpretation was inappropriate for this task. This forecast corrects it by taking log ratios of **weekly additions**, defines numerical endpoint categories, and integrates scenario distributions rather than copying the prior's additive probability adjustments. Differences in probabilities reflect both new evidence and this methodological correction; they should not be interpreted as a calibrated posterior update of the prior model. No matched-date score is possible yet.

The most informative subsequent population-level indicators are reconciled weekly additions through the Sunday endpoints, whether successive comparable weeks sustain the rebound or restore decline, changes in reporting completeness and revision patterns, continued geographic dispersion, and whether deaths follow a similar directional change after accounting for backfill. Their value is in distinguishing the reported regimes; this document gives no operational response instructions.

## Validation and limits

The final CSV has the exact requested header, **40 unique rows**, DRC only, separate case/death metrics, the correct four Sundays, and correct anchor-relative day offsets. All probabilities lie in [0,1]. At every metric/horizon, the four disjoint probabilities sum to 1, `continued_trend + any_substantial_change = 1`, and `any_substantial_change = plateau + peak_decline + reacceleration` exactly in integer hundredths. The final code reproduces every CSV value. The audit includes threshold and adjustment-time sensitivities; no monotonicity is imposed or tested as a requirement.

This is a transparent, judgment-informed statistical scenario forecast from a single frozen series. It cannot distinguish transmission changes from reporting changes, estimate national ascertainment, identify actual case-to-death delays, or causally attribute intervention effects. Those limitations are represented partly by scenario and reporting uncertainty but are not fully resolved by the model.
