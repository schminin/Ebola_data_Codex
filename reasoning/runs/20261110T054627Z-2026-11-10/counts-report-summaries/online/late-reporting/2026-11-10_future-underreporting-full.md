# DRC reporting-delay / backfill nowcast — 2026-11-10

The cohort is **2–8 November 2026**: cases by symptom onset and deaths by date of death, conditional on eventual confirmed reporting. Never-reported events are excluded. These are elicited population-delay scenario intervals, not an empirically fitted posterior or a calibrated confidence interval. No finite-cohort noise is added because the eventual cohort denominators are unknown.

| Metric | Unreported at week end, median (central 90%) | Incremental late +1 / +2 / +3 / +4 | Still unreported +1 / +2 / +3 / +4 |
|---|---|---|---|
| cases | 0.716 (0.438–0.887) | 0.323 / 0.142 / 0.074 / 0.041 | 0.379 / 0.227 / 0.152 / 0.109 |
| deaths | 0.792 (0.508–0.931) | 0.284 / 0.146 / 0.091 / 0.060 | 0.505 / 0.340 / 0.242 / 0.181 |

## Dates, outputs and reproducibility

Forecast date **2026-11-10**, shared frozen issue time **2026-11-10T06:09:12Z**, both from the pipeline runtime contract. Current week ends **2026-11-08**, the latest Sunday on or before the forecast date. Anchor **2026-11-07**: **10,920 cases / 5,323 deaths**, with both metric values dated 7 November. Horizon +1…+4 ends **15, 22, 29 November and 6 December 2026**. The horizon week ending is also the requested horizon date.

- CSV: `forecasts/future_underreporting/2026-11-10_full.csv`.
- Code: `reasoning/code/2026-11-10_future_underreporting_full.py`.
- Audit: `reasoning/code/2026-11-10_future_underreporting_audit.json`; contains parameters, input hashes, unrounded values, evidence arithmetic, sensitivity and validation.
- Reproduce from `/work`: `python reasoning/code/2026-11-10_future_underreporting_full.py`. Standard-library Python; existing CSV, reasoning and audit files are preserved using the next common free `_vN` suffix.

The extract stops on Saturday, one day before cohort week end. Missing Sunday's extract is not proof of zero reports or an additional day of occurrence-to-report delay. We estimate reporting by Sunday end, without adding publication lag again. Publication dates bound eligible evidence; the repository's report-date series does not identify exact public-release times for each event.

## Sources and cutoff

All national case/death totals, additions and illustrative cohort scales come exclusively from `data/processed/DRC_numerical_data_daily.csv`. Local metadata (`data/processed/DRC_numerical_data_daily_metadata.json`, `insp_fallback`) cites [INSP report 177, data dated 7 November](https://insp.cd/sitrep-n177-mve-bdbv-07-11-2026/). That URL is local provenance and was **not fetched for outbreak figures**. Its summary history gives publication **8 November**, and `data/context-summaries/screened_reports.json` records screening **9 November**: both before cutoff. The metadata's top-level `checked_at` remains 17 July and is not a publication timestamp. The frozen bundle is treated as available by issue time; no information after cutoff is incorporated.

Directory listings identify the newest cumulative summaries as `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`. All four have report histories through **8 November**, superseding their September run files. Only separable population surveillance/access statements and geographic metadata were used. Pharma review was restricted to history dates and provenance, with no content-derived model input. Spread metadata confirms ongoing reporting across multiple DRC locations but supplies no delay linkage used here. Undated histories add no independent current evidence. Indices below are zero-based. The local summaries often give filenames rather than URLs; no URLs are invented.

Prior inputs: `reasoning/2026-11-03_future-underreporting-full.md` and `prior_forecasts/future_underreporting/2026-11-03_full.csv`. No previous numerical vintage or previous model code is mounted. `data/processed/outdated_INSP_reports.csv` lists superseded documents, not a cohort revision triangle.

External inputs are bounded forecasting-method context only:

- [CDC: Behind the Model: Nowcasting](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html), published 2026-01-30, accessed 2026-11-10: Event/report linkage and archived vintages are needed for empirical delay estimation; conceptual only.
- [McGough et al.: Nowcasting by Bayesian Smoothing](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735), published 2020-04-06, accessed 2026-11-10: Reporting delays can vary over time; conceptual only. No numerical delay parameter imported.

Both sources were published before cutoff. Neither supplies current-outbreak counts or numerical delay parameters. This is not fitted NobBS. No operational biological or clinical material is an input.

## Report-flow evidence and arithmetic

| Window (start exclusive, end inclusive) | Confirmed cases added | Confirmed deaths added |
|---|---:|---:|
| 2026-10-04 → 2026-10-11 | 9,066 − 8,603 = 463 | 4,381 − 4,148 = 233 |
| 2026-10-11 → 2026-10-18 | 9,552 − 9,066 = 486 | 4,602 − 4,381 = 221 |
| 2026-10-18 → 2026-10-25 | 10,060 − 9,552 = 508 | 4,887 − 4,602 = 285 |
| 2026-10-25 → 2026-11-01 | 10,532 − 10,060 = 472 | 5,126 − 4,887 = 239 |
| 2026-11-01 → 2026-11-07 | 10,920 − 10,532 = 388 | 5,323 − 5,126 = 197 |

The last row spans six days. These are additions by report date across all occurrence cohorts, **not** onset/death-date incidence.

- Cases: 1→3 November adds **136 across two days**, then daily increments **73, 62, 75, 42**, totaling **388** through 7 November. The two-day average is **68/day**, not a one-day 136-case dump. Largest fully observed one-day increment is **75/388 = 19.3%** of the six-day flow, although the unobserved split of 2–3 November could contain a larger daily addition. Matched 26–31 October flow was **407**, so **388/407 − 1 = -4.7%**.
- Deaths: 1→3 November adds **72 across two days**, then **32, 37, 35, 21**, totaling **197**. The two-day average is **36/day**. Largest fully observed one-day increment is **37/197 = 18.8%**. Matched 26–31 October flow was **216**, so **197/216 − 1 = -8.8%**.
- Historical concentration: 22 July adds **369 cases / 236 deaths** from the reference series, versus **839 / 470** that report week: **44.0% / 50.2%**. Context entry **17** independently describes retrospective batch reconciliation and an incomplete latest epidemic curve in that July week. Daily concentration is not itself the proportion of a cohort reported late; no individual July addition is assumed wholly backlog.
- Missing confirmed fields on 7–8 October produce a 6→9 October span of **186 cases / 110 deaths over three days**. The missing 2 November row similarly spans two days. Missing values are never treated as zero. There are **0 / 0** negative changes between observed cumulative case/death values, but this does not rule out within-cohort revisions.

There is no clear new isolated backlog release comparable with July. Lower report flow is compatible with lower incidence, more delay, or both. No latest-week occurrence curve, age of pending reports, or current incomplete-epi-week flag is available in the permitted evidence. Historical warnings justify accounting for truncation but do not measure November completeness. Case onset/report and death/report gaps cannot be estimated from these cumulative totals. Capacity scale-up and its balance between faster new reporting and older backlog release cannot be quantified safely from the available surveillance summaries; no numerical capacity correction is made.

**Source disagreements and revisions:** the prior reasoning says 30 October deaths were blank. The current reference now supplies **5,058**, between **5,026** on 29 October and **5,103** on 31 October: additions **32 then 45**, rather than an unsplit **77** across two days. This fills a historical report-date cell, not an occurrence-cohort backfill measurement. Metadata explicitly retains **5,058** over parser **5,372**; the latter would create an artificial surge/reversal and is not used. On 6 November the reference retains **10,878 cases** over parser **10,879**. Metadata also retains **9,066** over **9,065** on 11 October and the reference's October 1/4/5/6 totals over implausible parser values of 4 cases/2 deaths. Other metadata conflicts are historical or concern non-model fields; none replaces the reference series.

## Current surveillance context and judgment

- Context **18**, corroborated by NPI **3, 295, 296**, reports contact follow-up **84.0%** on 1 November, **83.9%** on 3 November, **82.7%** on 4 November, **82.6%** on 5 November, **75.4%** on 6 November and **69.8%** on 7 November. These dated INSP histories extend through publication 8 November. Different geographic coverage and missing reports mean this decline is not a clean national like-for-like trend. Contact follow-up is not eventual confirmed-event reporting completeness.
- Context **18** says Bafwasende data were unavailable because insecurity suspended response activities and South Ubangi contact data were unavailable on 6–7 November. Context **234** reports threats against response teams on 6 November. Context **415** links the continuing Tshopo strike to disrupted follow-up on 3 November. NPI **312** records a 5–6 November security disruption affecting observation of contacts; only the population-surveillance implication is used.
- Context **206** reports Bas-Uele administrative reporting completeness **45%, 59%, 55%, 50%** on 1, 3, 4, 5 November, with connectivity, mobility and strike constraints. Context **150** describes incomplete Haut-Uele administrative reports. These denominators differ from confirmed cases and deaths and cannot be substituted for delay probabilities.
- Context **240** specifically reported delayed community-death alerts in Bas-Uele on **4 October** (published 5 October), and sparse community reporting on 3–4 November. This supports a distinct longer death-attribution tail, without measuring its duration.

The strengthened access/reporting concerns warrant a **modest 1.10 multiplier on both delay-component means**, retaining prior weights and broad uncertainty. This is a named elicitation (`current_access_delay_multiplier`), not a fitted effect or a conversion of the contact percentages into delay. Unknown national geographic weights and denominator changes limit the adjustment; the no-adjustment and 1.25 alternatives below show its sensitivity. Barriers resulting in never-reporting remain outside this denominator. No future response schedule is assumed.

## Model, parameters and calculation of every CSV value

Delay D, conditional on eventual reporting, has survival

`S(d) = (1-w)*exp(-d/tau_fast) + w*exp(-d/tau_slow)`, for d ≥ 0.

Both components eventually report. This flexible early-plus-long-tail family is a scenario choice, not an observed delay law. Death delay starts at death; no onset-to-death interval is included.

| Named parameter | Cases | Deaths | Basis |
|---|---:|---:|---|
| `fast_center_days` | 7 | 10 | Prior elicited centers; catch-up concentrated in 1–2 weeks, longer attribution for deaths |
| `slow_center_days` | 35 | 42 | Prior elicited long tail; historical reconciliation and persistent access gaps, not measured durations |
| `slow_weight_center` | 0.20 | 0.25 | Prior minority slow shares; greater retrospective death uncertainty |
| `shared_log_sd` | 0.50 | 0.60 | Broad speed uncertainty, greater for deaths |
| `fast_log_sd` | 0.20 | 0.20 | Residual fast-component uncertainty |
| `slow_excess_log_sd` | 0.30 | 0.30 | Uncertainty in difference between slow and fast means |
| `weight_logit_sd` | 0.75 | 0.75 | Broad unknown national slow-component mix |
| `weekly_drift_log_sd` | 0.15 | 0.15 | Prior unresolved reporting-speed drift convention |
| `drift_baseline_date` | 2026-09-29 | 2026-09-29 | Inherited prior baseline, not a validated change point |
| `current_access_delay_multiplier` | 1.10 | 1.10 | New modest access-stress judgment, as documented above |
| `occurrence_growth_mean_per_day` | 0 | 0 | Uniform occurrence within week at center; report trends do not identify occurrence trend |
| `occurrence_growth_sd_per_day` | 0.04 | 0.04 | Allows mild within-week growth or decline |
| `observation_gap_delay_penalty_days` | 0 | 0 | Missing extract day does not itself add event-report delay |

These parameters are assumptions, not estimates fitted from cumulative totals. Additional named choices in `ASSUMPTIONS` are constant parameters over follow-up for each cohort scenario, no weekday effect, independent metric simulations, no finite-cohort sampling noise, and illustrative stationary count scaling only.

Let `zs,zf,zl,zw,zd,zg` be independent standard normals. `drift_weeks = (2026-11-10 - 2026-09-29)/7 = 6`. The script computes:

```text
scale = shared_log_sd*zs + weekly_drift_log_sd*sqrt(drift_weeks)*zd
tau_fast = current_access_delay_multiplier*fast_center_days*exp(scale + fast_log_sd*zf)
tau_slow = tau_fast + current_access_delay_multiplier*(slow_center_days-fast_center_days)*exp(scale + slow_excess_log_sd*zl)
w = logistic(logit(slow_weight_center) + weight_logit_sd*zw)
g = occurrence_growth_mean_per_day + occurrence_growth_sd_per_day*zg
```

The drift SD is **0.3674**, versus **0.3354** at the previous issue. Combined shared-scale SD is **0.6205 cases / 0.7036 deaths**. Drift is applied once to this cohort, not repeatedly to each future horizon. The inherited random-walk uncertainty is a judgment and should be replaced by linked data when available.

Age a at Sunday end lies continuously in [0,7], with density proportional to `exp(-g*a)`. Define `I(x)=(1-exp(-7*x))/x`, with `I(0)=7`. Analytically integrate survival over occurrence times:

```text
R[k] = (1-w)*I(g+1/tau_fast)/I(g)*exp(-7*k/tau_fast)
     + w*I(g+1/tau_slow)/I(g)*exp(-7*k/tau_slow)
unreported_this_week = R[0]
late_report_fraction[k] = R[k-1] - R[k], k=1,...,4
still_unreported_fraction[k] = R[k], k=1,...,4
```

Every path obeys `R[0] = sum(late[1:4]) + R[4]` and `R[k] = R[0] - sum(late[1:k])`. R tends to zero at long horizons; residual +4 means very late eventual reports, not never-reported events.

`simulate`, `residuals` and `quantiles` in the saved code produce all 342 numeric quantile cells. Each metric uses **100,000 paths**, 50,000 six-normal draws plus their antithetic negatives, with seeds **20261110 / 20261111**. Quantiles use linear interpolation at p(n−1) for p = .05, .10, …, .95, mapped exactly to `lo90,…,lo10,median,hi10,…,hi90`. Thus lo10/hi10 are the 45th/55th percentiles. Rounding to three decimals occurs only during CSV writing. Quantiles are computed from coherent joint paths and are not forced to add.

## Sensitivity, excluded from the probability intervals

Fix g=0 and w at its center. Access rows multiply the prior component centers by the listed factor. Scale-stress rows multiply this run's 1.10-adjusted centers by 0.7, 1.0 or 1.3; these ±30% stresses examine unidentified overall delay scale. These named alternatives illustrate assumptions and do not enter CSV quantiles.

| Metric | Sensitivity type | Multiplier | R0 | R4 |
|---|---|---:|---:|---:|
| cases | access | 1.00 | 0.687 | 0.091 |
| cases | access | 1.10 | 0.708 | 0.102 |
| cases | access | 1.25 | 0.735 | 0.120 |
| cases | scale stress | 0.70 | 0.624 | 0.065 |
| cases | scale stress | 1.00 | 0.708 | 0.102 |
| cases | scale stress | 1.30 | 0.762 | 0.142 |
| deaths | access | 1.00 | 0.770 | 0.151 |
| deaths | access | 1.10 | 0.787 | 0.170 |
| deaths | access | 1.25 | 0.808 | 0.198 |
| deaths | scale stress | 0.70 | 0.717 | 0.108 |
| deaths | scale stress | 1.00 | 0.787 | 0.170 |
| deaths | scale stress | 1.30 | 0.829 | 0.232 |

## Comparison with the mounted previous forecast

The 3 November issue covered the occurrence week ending **1 November**. Its +1 week ends **8 November**, but this extract ends one day earlier.

- cases: prior R0 0.695 (0.418–0.875), late +1 0.329, residual +1 0.350. The old 31 October anchor remains 10,467. Newly visible 1 November reports add 65; 2–7 November adds 388; total since the old anchor is 453.
- deaths: prior R0 0.776 (0.493–0.922), late +1 0.296, residual +1 0.475. The old 31 October anchor remains 5,103. Newly visible 1 November reports add 23; 2–7 November adds 197; total since the old anchor is 220.

The 31 October cumulative anchors are unchanged. The newly visible 1 November values complete that **report** week, and the 30 October death cell has been filled as described above. No new additions can be allocated to the old occurrence cohort: they mix that cohort, earlier cohorts and new events. Consequently its late fractions, eventual cohort denominator and interval coverage **cannot be scored**. No central parameter is recalibrated to those mixed-cohort additions.

Changes this run: new cohort/anchor and flows; explicit two-day treatment of 2–3 November; resolution in the reference of the old missing 30 October death cell; new surveillance-access deterioration supporting the small 1.10 delay multiplier; and a sixth rather than fifth week of unresolved drift. The prior supplies assumptions and comparison, not copied output fractions.

## Implied late counts for context only

For eventual cohort size N, missing counts are N*R[k] and late counts N*late[k]. N is unknown. The named stationary-flow illustration uses **388×7/6 = 452.7 cases** and **197×7/6 = 229.8 deaths**. These are hypothetical denominators, not measured cohort sizes or count forecasts. They assume approximate balance between incoming older reports and outgoing late reports and a representative missing Sunday. Prior full report-week flows were 472/239; nonstationary incidence or backlog releases can invalidate the illustration. Report-date flow is not divided by the same-week reporting fraction, which would mix cohorts.

| Metric | Illustrative eventual N | Missing at Sunday | Late +1 / +2 / +3 / +4 | After +4 |
|---|---:|---:|---|---:|
| cases | 452.7 | 324.2 | 146.3 / 64.2 / 33.5 / 18.7 | 49.5 |
| deaths | 229.8 | 182.1 | 65.3 / 33.6 / 20.9 / 13.7 | 41.5 |

These are fixed-N marginal median products and need not sum exactly; path-level counts do sum. The CSV contains fractions only.

## Validation and limitations

The code checks all 200,000 paths for bounds, monotonic residuals, and both mass identities to 1e-12. It checks the exact header, 18 unique rows, nine per metric, horizon/date/country labels, ordered quantiles, and non-increasing residuals bounded by R0 at every quantile level. It reopens the rounded CSV and repeats all applicable checks. The prespecified approximate marginal-median identity tolerance is 0.04; it is not used to alter quantiles.

- cases: 100,000 paths; maximum mass error 9.7e-17; residual identity error 9.7e-17; largest rounded median identity discrepancy 0.027.
- deaths: 100,000 paths; maximum mass error 9.7e-17; residual identity error 9.7e-17; largest rounded median identity discrepancy 0.030.

**All checks passed.** The main uncertainties are unidentifiable occurrence/report linkage and denominators, no cohort revision triangle, missing Sunday and 2 November report snapshots, unknown national weights of disrupted areas, unmeasured capacity changes, and elicited delay shape/scale. These wide scenario intervals do not establish empirical coverage. This is reporting-delay/backfill among eventual confirmed reports, not a four-week count forecast or a never-reported undercount estimate.
