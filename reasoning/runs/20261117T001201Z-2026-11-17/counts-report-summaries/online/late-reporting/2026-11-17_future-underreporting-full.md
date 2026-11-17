# DRC reporting-delay / backfill nowcast — 2026-11-17

The cohort is **9–15 November 2026**, cases by symptom onset and deaths by date of death, conditional on eventual confirmed reporting. Never-reported events are excluded. These are elicited population-delay scenario intervals, not a fitted posterior or calibrated confidence intervals. The eventual cohort sizes are unknown; finite-cohort sampling noise is not included.

| Metric | Unreported at Sunday end: median (90% interval) | Incremental late +1 / +2 / +3 / +4 | Still unreported +1 / +2 / +3 / +4 |
|---|---|---|---|
| cases | 0.716 (0.429–0.890) | 0.322 / 0.141 / 0.074 / 0.041 | 0.379 / 0.228 / 0.152 / 0.110 |
| deaths | 0.793 (0.502–0.932) | 0.284 / 0.146 / 0.090 / 0.060 | 0.505 / 0.341 / 0.242 / 0.181 |

## Dates, provenance and reproduction

Forecast date **2026-11-17** and shared issue time **2026-11-17T00:37:04Z** are read from `run-context.json` and checked against the runtime contract. `bundle-metadata.json` records availability at that issue time. The latest Sunday is **2026-11-15**. The anchor is **2026-11-14**, with **11,376 cumulative confirmed cases and 5,568 cumulative confirmed deaths**, both dated 14 November in `data/processed/DRC_numerical_data_daily.csv`. Horizons +1 through +4 end **22 November, 29 November, 6 December and 13 December 2026**; each horizon week ending is also its horizon date.

The extract stops one day before cohort week end. Missing Sunday data do not establish zero reports or add one day to occurrence-to-report delay. R0 estimates reporting by Sunday end; it is not the fraction absent from the Saturday extract. Exact within-day occurrence and publication times are unavailable. The frozen bundle is treated as available by issue time; later report-date rows and later-dated source histories are excluded.

- CSV: `forecasts/future_underreporting/2026-11-17_full.csv`.
- Reasoning: `reasoning/2026-11-17_future-underreporting-full.md`.
- Code: `reasoning/code/2026-11-17_future_underreporting_full.py`.
- Audit: `reasoning/code/2026-11-17_future_underreporting_audit.json`; parameters, input hashes, unrounded quantiles, arithmetic and validation.
- Reproduce from `/work`: `python reasoning/code/2026-11-17_future_underreporting_full.py`. Python standard library only; existing output files are preserved using the next common free `_vN` suffix.

All outbreak case/death numbers used below come from the reference CSV. Local numerical metadata links the anchor to [INSP report 184, data dated 14 November](https://insp.cd/sitrep-n184-mve-bdbv-14-11-2026/). This is an in-repository provenance URL, not a web-fetched count source. Summary history gives publication **15 November** and screened-report metadata records screening **16 November**, before cutoff. The stale top-level numerical metadata check timestamp is not treated as publication time.

Directory discovery found the newest cumulative files at `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json` and `data/pharma-summaries/pharma_summary.json`, all with histories through **15 November**. They supersede the dated September run files. Only separable population surveillance/access statements and geography/provenance fields were used. Pharma review was restricted to metadata; it contributes no numerical or descriptive model input. Spread metadata confirms ongoing DRC reporting across multiple locations but supplies no usable occurrence/report linkage. No operational biological or clinical content is incorporated. Entry indices below are zero-based; where local histories supply filenames rather than URLs, no URL is invented.

Bounded external research supplied forecasting-method context only:

- [CDC: Behind the Model: Nowcasting](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html), published 2026-01-30, accessed 2026-11-17: Event/report linkage and archived vintages inform delay estimation; conceptual only.
- [McGough et al.: Nowcasting by Bayesian Smoothing](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735), published 2020-04-06, accessed 2026-11-17: Delays can vary with time; conceptual only. No numerical parameter imported.

Both sources predate cutoff. No web outbreak counts, numerical delay estimates or biological-method inputs were used. The method below is not fitted NobBS.

## Report-flow evidence and truncation

| Window (start exclusive, end inclusive) | Confirmed case additions | Confirmed death additions |
|---|---:|---:|
| 2026-10-11 → 2026-10-18 | 486 | 221 |
| 2026-10-18 → 2026-10-25 | 508 | 285 |
| 2026-10-25 → 2026-11-01 | 472 | 239 |
| 2026-11-01 → 2026-11-08 | 458 | 228 |
| 2026-11-08 → 2026-11-14 | 386 | 214 |

These are differences of cumulative report-date totals across all occurrence cohorts, not onset/death-date incidence. The last window covers six days. In particular, the latest full report week is 10,990 − 10,532 = **458 cases** and 5,354 − 5,126 = **228 deaths**; the current partial week is 11,376 − 10,990 = **386 cases** and 5,568 − 5,354 = **214 deaths**.

- Cases: daily additions on 9–14 November are **52, 72, 83, 57, 62, 60**, totaling **386**. Matched 2–7 November flow was **388**: change **-0.5%**. Largest current daily share is **83/386 = 21.5%**. On 22 July, the addition was **369**, versus **839** for 20–26 July: **44.0%**.
- Deaths: daily additions on 9–14 November are **33, 46, 38, 34, 27, 36**, totaling **214**. Matched 2–7 November flow was **197**: change **+8.6%**. Largest current daily share is **46/214 = 21.5%**. On 22 July, the addition was **236**, versus **470** for 20–26 July: **50.2%**.

Context entry **17**, INSP histories published 23–28 July, explicitly attributes the July jump mainly to retrospective national/provincial reconciliation and marks the latest occurrence curve as incomplete. That establishes historical batching and truncation, not a measured November delay. The latest additions contain no comparable isolated surge. The unknown age composition of all additions prevents translating their size into a cohort late fraction.

There is no current occurrence-week curve, linked onset/report or death/report gap distribution, age of pending reports, or current incomplete-epi-week flag in the permitted evidence. Thus the magnitude of current right-truncation, a rapid 1–2-week catch-up component, and the 3–4+-week tail cannot be fitted. Changes in surveillance capacity can both speed reporting and uncover older events; their net effect is not identifiable, and no capacity multiplier is applied. Both metrics have zero negative changes between observed cumulative values, which does not rule out within-cohort revisions.

Missing 7–8 October confirmed values span 186 cases / 110 deaths over 6–9 October; the missing 2 November row spans 136 / 72 over 1–3 November. These are multi-day additions, not one-day dumps. Missing cells are never zero-filled. `outdated_INSP_reports.csv` indexes superseded documents; it is not a numerical vintage or cohort revision triangle.

**Source disagreements:** numerical metadata retains the reference 30 October deaths **5,058** over parser **5,372**, and 6 November cases **10,878** over parser **10,879**. It retains 11 October cases **9,066** over parser **9,065**, and reference October 1/4/5/6 totals over implausible parser values of 4 cases / 2 deaths. These alternatives are not observations used in this forecast. No newly listed case/death conflict after 6 November was found. Administrative indicators also contain inconsistencies: context entry 19 gives Bas-Uele 14 November completeness as 72% with 17/22, while the narrative states 77.3%. Neither is converted to case/death reporting completeness.

## Latest surveillance context and parameter judgment

- Context **18** (INSP histories published 10–15 November) reports national contact follow-up of **79.7%, 85.5%, 80.9%, 82.6%, 83.8%, 83.1%** on 9–14 November. This improves on the **69.8%** reported on 7 November, but geographic coverage changes and missing provinces limit comparability. NPI **295–296** corroborate improvement in Haut-Uele/Tshopo; Tshopo rose from 56.1% on 9 November to 86.0% on 14 November. These denominators are contacts, not eventual confirmed events.
- Context **18** says Bafwasende activities remained suspended for insecurity on 9 November and South Ubangi contact data were missing on 11, 12 and 14 November. Context **150** says Haut-Uele alert reporting was absent/incomplete on 11–12 November and resumed on 13 November (publications 12–14 November). This is evidence of intermittent visibility, not measured cohort delay.
- Context **206** records Bas-Uele administrative reporting at 64% on 9–11 November, with strike/connectivity constraints; **602** records an insecure, non-functional Tshopo reporting site on 11 November. Context **616–617**, published 15 November, records poor communication networks and insufficient communication resources for contact follow-up in North Ubangi on 14 November.
- Context **240**, published 5 October, specifically describes delayed community-death alerts on 4 October; its latest histories through 5 November describe sparse community reporting. Context **234** also describes threats against community-death reporting. This supports a separate, longer death-attribution tail, without identifying its duration or national weight.

Decision: **retain**, rather than compound, the prior `current_access_delay_multiplier = 1.10`. Improved contact follow-up and continuing reporting gaps give mixed evidence; neither justifies a precise national speed change. Preserve prior component centers, weights and uncertainty scales, and advance the inherited unresolved-drift clock from six to seven weeks. This is an explicit judgment, not a fitted mapping from surveillance percentages. Barriers that cause never-reporting remain outside the denominator.

## Delay distribution and calculation of every CSV cell

For delay D conditional on eventual reporting, use survival `S(d) = (1−w) exp(−d/tau_fast) + w exp(−d/tau_slow)`, d ≥ 0. Both components report eventually. Death delay begins at death; no onset-to-death interval is added. The exponential mixture is a deliberately simple early-plus-tail scenario family, not an observed delay law.

| Parameter | Cases | Deaths | Basis |
|---|---:|---:|---|
| fast_center_days | 7 | 10 | Inherited elicited means: early catch-up; longer death attribution |
| slow_center_days | 35 | 42 | Inherited tail means: historical reconciliation and persistent access gaps |
| slow_weight_center | 0.20 | 0.25 | Elicited minority slow share; greater death-attribution uncertainty |
| shared_log_sd | 0.50 | 0.60 | Broad overall speed uncertainty, larger for deaths |
| fast_log_sd | 0.20 | 0.20 | Residual fast-mean uncertainty |
| slow_excess_log_sd | 0.30 | 0.30 | Uncertainty in excess of slow over fast mean |
| weight_logit_sd | 0.75 | 0.75 | Unidentified national slow-component mixture |
| weekly_drift_log_sd | 0.15 | 0.15 | Inherited unresolved temporal drift convention |
| drift_baseline_date | 2026-09-29 | 2026-09-29 | Inherited reference, not an observed change point |
| current_access_delay_multiplier | 1.10 | 1.10 | Retained prior judgment given mixed new signals |
| occurrence_growth_mean_per_day | 0 | 0 | Uniform occurrence within week at center |
| occurrence_growth_sd_per_day | 0.04 | 0.04 | Mild unobserved within-week growth/decline |
| observation_gap_delay_penalty_days | 0 | 0 | Missing extract day does not create event delay |

Every numeric choice above is an assumption, not an estimate from these cumulative totals. `ASSUMPTIONS` additionally documents fixed speed over follow-up within a scenario, no weekday effect, independent metric simulations, no finite-cohort noise, and stationary-flow count context only.

Draw independent standard normals zs, zf, zl, zw, zd, zg. With drift_weeks = (17 November − 29 September)/7 = 7:

```text
scale = shared_log_sd*zs + weekly_drift_log_sd*sqrt(drift_weeks)*zd
tau_fast = access*fast_center_days*exp(scale + fast_log_sd*zf)
tau_slow = tau_fast + access*(slow_center_days-fast_center_days)*exp(scale + slow_excess_log_sd*zl)
w = logistic(logit(slow_weight_center) + weight_logit_sd*zw)
g = occurrence_growth_mean_per_day + occurrence_growth_sd_per_day*zg
```

Here access = 1.10. Drift SD is **0.3969**; combined shared-scale SD is **0.6384 cases / 0.7194 deaths**. Drift enters once for this cohort, not separately at each horizon.

Age a at Sunday end lies in [0,7], with density proportional to exp(−g*a). Let `I(x) = (1−exp(−7*x))/x`, with I(0)=7. The code integrates over occurrence times analytically:

```text
R[k] = (1-w)*I(g+1/tau_fast)/I(g)*exp(-7*k/tau_fast)
     + w*I(g+1/tau_slow)/I(g)*exp(-7*k/tau_slow)
unreported_this_week = R[0]
late_report_fraction[k] = R[k-1] - R[k], k=1,...,4
still_unreported_fraction[k] = R[k], k=1,...,4
```

On every path, `R0 = sum(late[1:4]) + R4` and `Rk = R0 − sum(late[1:k])`. R tends to zero as horizon grows. R4 is the share reported after four weeks, not a never-reported fraction.

`simulate`, `residuals`, and `quantiles` produce all **342 numeric quantile cells** from **100,000 paths per metric**: 50,000 six-normal draws plus their antithetic negatives, seeds **20261117** and **20261118**. Linear interpolation at p(n−1), p=.05,.10,…,.95, maps to `lo90,…,lo10,median,hi10,…,hi90`; lo10/hi10 are the 45th/55th percentiles. Quantiles are marginal summaries of coherent joint paths; they are not forced to add. Rounding occurs only when writing the CSV.

## Sensitivity outside the probability intervals

Fix growth at zero and weight at its center. Access rows multiply the unadjusted component means by the listed factor; scale rows multiply the 1.10-adjusted means by 0.70, 1.00 or 1.30. These named stresses illustrate unidentified delay scale and do not enter the CSV intervals.

| Metric | Type | Multiplier | R0 | R4 |
|---|---|---:|---:|---:|
| cases | access | 1.00 | 0.687 | 0.091 |
| cases | access | 1.10 | 0.708 | 0.102 |
| cases | access | 1.25 | 0.735 | 0.120 |
| cases | scale | 0.70 | 0.624 | 0.065 |
| cases | scale | 1.00 | 0.708 | 0.102 |
| cases | scale | 1.30 | 0.762 | 0.142 |
| deaths | access | 1.00 | 0.770 | 0.151 |
| deaths | access | 1.10 | 0.787 | 0.170 |
| deaths | access | 1.25 | 0.808 | 0.198 |
| deaths | scale | 0.70 | 0.717 | 0.108 |
| deaths | scale | 1.00 | 0.787 | 0.170 |
| deaths | scale | 1.30 | 0.829 | 0.232 |

## Comparison with the mounted prior

Read `reasoning/2026-11-10_future-underreporting-full.md` and `prior_forecasts/future_underreporting/2026-11-10_full.csv`. The prior cohort ends **8 November**, and its +1 window ends **15 November**, one day beyond the current anchor. Prior code and a previous full numerical vintage are not mounted.

- Cases: prior R0 **0.716 (0.438–0.887)**, +1 late **0.323**, +1 residual **0.379**. The old 7 November anchor remains **10,920**. Newly visible 8 November adds **70**; 9–14 November adds **386**; total since the old anchor is **456**.
- Deaths: prior R0 **0.792 (0.508–0.931)**, +1 late **0.284**, +1 residual **0.505**. The old 7 November anchor remains **5,323**. Newly visible 8 November adds **31**; 9–14 November adds **214**; total since the old anchor is **245**.

The prior report-date anchors and the historical values quoted in its evidence remain consistent with this extract. The new Sunday point completes a report week; it is not a measured occurrence-cohort revision. New additions mix earlier cohorts, the prior cohort and new events, so its eventual denominator, realized late fractions and interval coverage **cannot be scored**. No central delay parameter is recalibrated to those mixed-cohort additions. Changes are the new cohort/anchor, updated report-flow arithmetic and surveillance evidence, one more week of drift uncertainty, and new simulation seeds; central delay assumptions remain unchanged. This is a newly computed distribution, not copied prior CSV values.

## Implied late counts for context only

For eventual cohort size N, missing counts are N*Rk and late counts N*late[k]. N is not identified. A named stationary-flow illustration sets **N_cases = 386×7/6 = 450.3** and **N_deaths = 214×7/6 = 249.7**, assuming approximate balance between incoming older reports and outgoing delayed reports, and a representative missing Sunday. These are hypothetical scales, not measured onset/death cohorts or count forecasts. The preceding full report-week flow was 458 / 228. No report flow is divided by a same-week reporting fraction, which would mix cohorts.

| Metric | Illustrative N | Missing at week end | Late +1 / +2 / +3 / +4 | After +4 |
|---|---:|---:|---|---:|
| cases | 450.3 | 322.6 | 145.1 / 63.7 / 33.2 / 18.6 | 49.4 |
| deaths | 249.7 | 197.9 | 70.9 / 36.4 / 22.6 / 14.9 | 45.2 |

These products use fixed N and marginal medians, so their sums need not agree exactly; scenario counts do. The CSV contains fractions only.

## Validation and limits

All 200,000 paths pass bounds, residual monotonicity and both mass identities at tolerance 1e−12. Independent midpoint quadrature checks the analytic integration (maximum absolute error 4.86e-10). Unrounded and reloaded rounded CSV values pass exact header, 18 unique rows, nine per metric, country/horizon/date labels, three decimals, quantile order, and residuals non-increasing and no larger than R0 at every quantile. Approximate marginal-median identities use the prespecified 0.04 tolerance without adjusting any quantile.

- Cases: maximum path identity error 9.71e-17; largest rounded marginal-median identity discrepancy 0.028.
- Deaths: maximum path identity error 9.71e-17; largest rounded marginal-median identity discrepancy 0.032.

**All checks passed.** Main uncertainties are unidentifiable event/report linkage and cohort denominators, missing Sunday, no revision triangle, unknown geographic weights, unmeasured reporting-capacity changes, the elicited mixture shape and scale, and possible future changes in access. Scenario intervals do not establish empirical coverage and exclude finite-cohort variation. This is a reporting-delay/backfill nowcast among eventual confirmed reports; it excludes never-reported cases/deaths and does not forecast four-week counts.
