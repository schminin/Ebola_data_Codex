# DRC reporting-delay / backfill nowcast — 2026-10-27

The estimated fraction missing at the end of the occurrence week is shown below. The denominator is only events that will eventually be reported as confirmed. These are elicited population-level delay scenarios: aggregate report-date counts do not identify an occurrence-cohort delay distribution. Intervals are central scenario intervals, not calibrated confidence intervals or a fitted posterior. Never-reported events are excluded.

| Metric | Unreported at Sunday, median (central 90%) | Incremental late +1 / +2 / +3 / +4 | Still unreported +1 / +2 / +3 / +4 |
|---|---|---|---|
| cases | 0.695 (0.425–0.871) | 0.330 / 0.139 / 0.068 / 0.037 | 0.350 / 0.204 / 0.135 / 0.096 |
| deaths | 0.776 (0.497–0.921) | 0.296 / 0.147 / 0.089 / 0.056 | 0.475 / 0.312 / 0.218 / 0.160 |

## Dates, eligibility and reproducibility

`run-context.json` and `bundle-metadata.json` establish forecast date **2026-10-27** and shared cutoff **2026-10-27T00:39:54Z**. The cohort is **19–25 October 2026**, indexed by symptom onset for cases and date of death for deaths. Current week ending: **2026-10-25**. Anchor date: **2026-10-24**, with **9,964 confirmed cases / 4,841 confirmed deaths**, both dated 24 October. Horizon 0 ends 25 October; +1…+4 end **1, 8, 15 and 22 November 2026**. `horizon_week_ending` is also the requested horizon date.

The series has six report days for this occurrence week. The missing Sunday extract is not a known zero, an observed onset/death-cohort deficit, or an extra day automatically added to the delay distribution. This estimate still targets Sunday-end reporting in the national surveillance series, allowing Sunday to have occurred despite its absence from the extract. Publication lag after a surveillance report date is used to assess source eligibility and is not counted twice as an event-report delay.

- CSV: `forecasts/future_underreporting/2026-10-27_full.csv`.
- Reproducibility code: `reasoning/code/2026-10-27_future_underreporting_full.py`; run `python reasoning/code/2026-10-27_future_underreporting_full.py` from `/work` (standard-library Python 3.12.14).
- Audit: `reasoning/code/2026-10-27_future_underreporting_audit.json` contains all full-precision quantiles, parameters, input hashes, count arithmetic, prior comparison, sensitivity results, and validation errors.
- The script generates all three outputs, preserving any existing run using the next common free `_vN` suffix. No forecast fractions are hardcoded.

## Sources reviewed and cutoff discipline

1. **All current-outbreak case/death figures and arithmetic:** `data/processed/DRC_numerical_data_daily.csv`. Provenance is `data/processed/DRC_numerical_data_daily_metadata.json`, including [INSP report 163, data dated 24 October 2026](https://insp.cd/sitrep-n163-mve-bdbv-24-10-2026/) and the [upstream national case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv). These URLs are local provenance, not web-fetched current figures. The newest report's local history gives publication **25 October** and screening **26 October**, both before cutoff. The metadata top-level `checked_at` is stale (17 July); the frozen runtime and dated histories govern eligibility. Upstream cached provenance ends 21 October; local INSP fallback entries supply 22–24 October in the authoritative combined CSV.
2. **Newest qualitative summaries:** `data/context-summaries/context_summary.json`, `data/npi-summaries/npi_summary.json`, `data/spread-summaries/spread_summary.json`, `data/pharma-summaries/pharma_summary.json`. All have dated histories through **25 October**, newer than the September 26/28 run summaries. Directory listings and report-history metadata were checked in all four. Only separable surveillance, geographic and access statements were considered; pharma review was restricted to dates/provenance, with no intervention detail used. Unknown publication dates did not supply new evidence. Entry indices below are zero-based. `data/processed/outdated_INSP_reports.csv` lists superseded reports but provides no prior cohort-count snapshots.
3. **Mounted prior:** `reasoning/2026-10-20_future-underreporting-full.md` and `prior_forecasts/future_underreporting/2026-10-20_full.csv`, issued **20 October** for the occurrence week ending **18 October**. Its explicit delay assumptions are a weak prior, reviewed against this week's new evidence. Prior code and a full earlier numerical vintage are not mounted.
4. **Web methods, accessed 27 October 2026:** CDC, [Behind the Model: Nowcasting](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html), published **30 January 2026**, explains use of event/report dates and archived snapshots to estimate delays. McGough et al., [Nowcasting by Bayesian Smoothing](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735), published **6 April 2020**, supports allowing time-varying reporting and uncertainty. These motivate the framing only; no numerical delay estimates are transferred from other diseases, and the present scenario model is not fitted NobBS. No web current-outbreak figures enter the analysis.

## Reporting dynamics and right truncation

| Report-date window, start exclusive | Cases | Deaths |
|---|---:|---:|
| 2026-09-13 → 2026-09-20 | 7,733 − 7,258 = 475 | 3,732 − 3,510 = 222 |
| 2026-09-20 → 2026-09-27 | 8,116 − 7,733 = 383 | 3,924 − 3,732 = 192 |
| 2026-09-27 → 2026-10-04 | 8,603 − 8,116 = 487 | 4,148 − 3,924 = 224 |
| 2026-10-04 → 2026-10-11 | 9,066 − 8,603 = 463 | 4,381 − 4,148 = 233 |
| 2026-10-11 → 2026-10-18 | 9,552 − 9,066 = 486 | 4,602 − 4,381 = 221 |
| 2026-10-18 → 2026-10-24 | 9,964 − 9,552 = 412 | 4,841 − 4,602 = 239 |

The final window is six days, not a complete reporting week. These differences are report flows across all occurrence cohorts, not occurrence incidence.

- **cases:** 19–24 October daily additions are [85, 67, 61, 51, 60, 88]; the maximum is 88/412 = 21.4% of the six-day flow. The previous Monday–Saturday flow was 389; the matched-day change is +5.9%. The historical 22 July addition was 369, or 44.0% of the 19→26 July flow of 839.
- **deaths:** 19–24 October daily additions are [44, 41, 40, 30, 46, 38]; the maximum is 46/239 = 19.2% of the six-day flow. The previous Monday–Saturday flow was 180; the matched-day change is +32.8%. The historical 22 July addition was 236, or 50.2% of the 19→26 July flow of 470.

There is no isolated large new spike comparable with July's visible reporting concentration. Higher death flow could be genuine deaths, retrospective attribution, changing completeness, or a mixture; it does not identify a backlog release. Context entry 17 independently describes retrospective reconciliation/batch reporting in the week ending 26 July and incomplete latest epidemic curves in July/August. Its WHO source history includes `2026-07-26_afro_who_reports.pdf`; the source URL is absent. Those historical flags support a slow component but cannot quantify October truncation. We use the reference CSV for all national flow magnitudes, and do not equate one day's large increment with a measured late fraction.

The 7–8 October confirmed fields are still blank. The 6→9 October increments are **186/110 cases/deaths over three days**, averaging **62.0/36.7 per day**, not single-day dumps. There are **0/0 negative cumulative differences** in cases/deaths. One numerical vintage cannot expose revisions to earlier occurrence weeks.

**Not identifiable from permitted evidence:** the magnitude of this cohort's right truncation, an October occurrence-week incompleteness flag, an onset-versus-report or death-versus-report gap distribution, ages of the backlog, actual cohort denominators, and a numerical reporting-speed effect of scale-up. Increased reporting capacity could both shorten delay and expose older backlog; the available safe evidence cannot distinguish these effects. No numerical scale-up correction is applied.

## Latest safe qualitative findings

- **Context 18 and NPI 3:** follow-up on 22 October was 89.1%; the surveillance section gives 88.4% on 23 October and 87.1% on 24 October. This is improved relative to 76.9% on 18 October, but coverage and reporting provinces vary. Context 17 records 88.1% in the 23 October key messages versus 88.4% in the surveillance section. These are contact-follow-up denominators, not probabilities that an eventual confirmed case is already reported.
- **Context 150, Haut-Uele:** 20 October point-of-control completeness was 70.0% amid connectivity failures; two of ten returns were absent on 21 October. **Context 156 and 190:** Tshopo and Bas-Uele alert data were unavailable on 24 October. **Context 373:** North Ubangi alerts were unavailable on 21 October but appeared again on 24 October. These suggest uneven reporting availability rather than a measured national delay shift.
- **Context 19:** overall point-of-entry/control completeness reached 94% on 24 October, while South Kivu was 56% and Bas-Uele 85%. **Context 252:** Ituri community-engagement reporting completeness fell to 35.7% on 24 October. These distinct reporting systems cannot be substituted for confirmed-event completeness.
- **Context 240, Bas-Uele:** delayed community-death alerts were explicitly identified on 4 October (published 5 October); prior communication and road constraints support a possible prolonged attribution tail. This is older supporting evidence, not a newly measured delay.
- **Context 338/391:** the 22 October report (published 23 October) describes threats and violence affecting response work in Bafwasende and at PK15. This supports continuing access uncertainty; it gives no national delay weights. Spread metadata and separable geographic statements indicate continuing geographically dispersed surveillance, but supply no timing distribution.

Improved follow-up and persistent administrative/access gaps pull in different directions. They do not justify a numerical change in the national delay center. Death attribution retains a slower, more uncertain component; its duration and national weight remain judgments, not observations. Potential never-reporting implied by access gaps is outside the denominator and is not included.

**Reference-series disagreements:** the numerical metadata retains 9,066 confirmed cases on 11 October versus a parser's 9,065. For 1, 4, 5 and 6 October it retains cases/deaths 8,376/4,042; 8,603/4,148; 8,665/4,178; and 8,728/4,205 against parser outputs 4/2. On 8 August the reference uses 4,294/1,960 rather than upstream 4,209/1,916; on 25 August it uses 2,744 deaths rather than upstream 2,755. These resolved extraction disagreements are not observed negative cohort backfill. The reference CSV governs throughout; no summary replaces its national totals.

## Model, calculation and named judgments

Conditional on eventual confirmed reporting, the event-to-report delay D has survival

`S(d) = (1-w) exp(-d/tau_fast) + w exp(-d/tau_slow)`, for `d >= 0`.

The two components allow early catch-up and a prolonged reporting tail. Both component means are finite and S tends to zero: the +4 residual eventually reports. The death clock begins at death; no onset-to-death interval is added. Within each scenario the delay parameters apply to the occurrence cohort over its follow-up, with no assumed future intervention or weekly operational schedule.

The following values are explicitly named in `PARAMETERS` and `ASSUMPTIONS` in the code:

| Named parameter | Cases | Deaths | Basis |
|---|---:|---:|---|
| `fast_center_days` | 7 | 10 | Retain prior elicited component mean: main catch-up over 1–2 weeks, slower retrospective death attribution |
| `slow_center_days` | 35 | 42 | Retain prior prolonged tail consistent with access gaps and historical reconciliation; not measured durations |
| `slow_weight_center` | 0.20 | 0.25 | Minority delayed component; larger for deaths, unknown geographic composition |
| `shared_log_sd` | 0.50 | 0.60 | Broad reporting-speed uncertainty, larger for deaths |
| `fast_log_sd` | 0.20 | 0.20 | Residual uncertainty in fast component |
| `slow_excess_log_sd` | 0.30 | 0.30 | Uncertainty in slow-minus-fast mean |
| `weight_logit_sd` | 0.75 | 0.75 | Wide uncertainty in slow share |
| `weekly_drift_log_sd` | 0.15 | 0.15 | Unobserved national delay drift since `drift_reference_date` 29 September |
| `occurrence_growth_mean_per_day` | 0 | 0 | Center uniform occurrence within the week |
| `occurrence_growth_sd_per_day` | 0.04 | 0.04 | Allow within-week trend without interpreting report flow as occurrence incidence |
| `observation_gap_delay_penalty_days` | 0 | 0 | Missing extract day is not a measured delay; broad existing scenarios cover reporting uncertainty |

The drift reference date continues the prior's uncertainty convention, not an empirically validated baseline. `drift_weeks = (forecast_date - 2026-09-29)/7 = 4`. With independent standard normal draws `zs,zf,zl,zw,zd,zg`:

```text
scale = shared_log_sd*zs + weekly_drift_log_sd*sqrt(drift_weeks)*zd
tau_fast = fast_center_days*exp(scale + fast_log_sd*zf)
tau_slow = tau_fast + (slow_center_days-fast_center_days)*exp(scale + slow_excess_log_sd*zl)
w = logistic(logit(slow_weight_center) + weight_logit_sd*zw)
g = occurrence_growth_mean_per_day + occurrence_growth_sd_per_day*zg
```

Four weeks of unresolved drift give drift SD 0.3000, versus 0.2598 for last week's three. Combined shared-scale SD becomes 0.5831 for cases and 0.6708 for deaths (previously 0.5635/0.6538). This modest widening represents uncertainty about current speed, not evidence of slower reporting, and is not added afresh to each future horizon. Component centers are means of the conditional exponentials, not delay medians.

Let event age `a` at Sunday end lie continuously in `[0,7]`, with density proportional to `exp(-g*a)`. This models time of occurrence within the week. Define `I(x) = (1-exp(-7*x))/x`, with `I(0)=7`. Integrating over event ages gives:

```text
R[k] = (1-w)*I(g+1/tau_fast)/I(g)*exp(-7*k/tau_fast)
     + w*I(g+1/tau_slow)/I(g)*exp(-7*k/tau_slow)
unreported_this_week = R[0]
late_report_fraction[k] = R[k-1] - R[k]          for k=1,...,4
still_unreported_fraction[k] = R[k]            for k=1,...,4
```

Thus `R[0] = sum(late[1:4]) + R[4]` and `R[k] = R[0] - sum(late[1:k])` on every path. No mass is assigned to never-reporting. Because every path's R decreases with k, every marginal quantile of R also decreases with k and is bounded by the corresponding R[0] quantile. Marginal quantiles of the incremental late fractions need not be additive or decrease.

Each metric uses **100,000 paths**, from 50,000 independent six-normal draws and their negatives; seeds are **20261027** for cases and **20261028** for deaths. Metrics are simulated independently. Linear-interpolated quantiles at `p*(n-1)` for p=0.05,0.10,...,0.95 map exactly to `lo90,...,lo10,median,hi10,...,hi90`. Only CSV serialization rounds to three decimals. The audit retains full precision. `finite_cohort_noise=False`: unknown cohort size precludes a defensible finite-cohort sampling model, so these quantify uncertainty in population fractions. No fitted weekday/geographic effects are claimed.

The ±30% sensitivity multipliers are named judgments, fix w at its center and g=0, and are not additional probability intervals or inputs to the CSV:

| Metric | Both delay means multiplied by | R0 | R4 |
|---|---:|---:|---:|
| cases | 0.7 | 0.600 | 0.057 |
| cases | 1.0 | 0.687 | 0.091 |
| cases | 1.3 | 0.743 | 0.126 |
| deaths | 0.7 | 0.697 | 0.095 |
| deaths | 1.0 | 0.770 | 0.151 |
| deaths | 1.3 | 0.815 | 0.208 |

## Comparison with the mounted previous forecast

The prior cohort ended 18 October and its first late-reporting week ended 25 October. The new extract reaches only 24 October, so even that reporting window is incomplete.

- **cases:** prior missing fraction 0.695 (90% 0.434–0.868), late +1 0.331, still missing +1 0.349. The prior 18 October anchor remains 9,552; newly visible 19–24 October reports total 412, across all occurrence cohorts. The prior illustration used the complete previous report-week flow, 486; the present six-day flow scaled to seven days is 480.7 (-1.1%). This is only a flow-scale comparison.
- **deaths:** prior missing fraction 0.776 (90% 0.503–0.919), late +1 0.296, still missing +1 0.475. The prior 18 October anchor remains 4,602; newly visible 19–24 October reports total 239, across all occurrence cohorts. The prior illustration used the complete previous report-week flow, 221; the present six-day flow scaled to seven days is 278.8 (+26.2%). This is only a flow-scale comparison.

The available anchor values are unchanged. There is no occurrence-linked report triangle or full previous numerical vintage, so the new reports cannot be assigned to the old cohort. We cannot score the prior late fractions, occurrence-week fill-in, or interval coverage; a higher death report flow is not evidence that the old death cohort backfilled faster. This limits what can be learned from the previous issue.

Changes this run are the cohort/anchor dates, a one-day endpoint extract gap, new six-day flow evidence and updated access/reporting summaries, and a fourth week of unresolved speed uncertainty. Central delay assumptions remain unchanged after review. The resulting fractions are newly computed from this week's scenario distribution; the prior CSV is used only for comparison.

## Conditional late counts for context

If an eventual cohort contains N cases/deaths, its path-level late counts are N times the corresponding fractions. N is unidentified. `count_scale_assumption` uses approximate stationary occurrence and reporting solely to illustrate scale: this week's six-day flow times **7/6**, giving **480.7 cases / 278.8 deaths**. These are not observed cohort totals or count forecasts. The previous complete report-week flow was 486/221; report flow can include old events. No flow is divided by the same-week reporting probability. Sunday effects, changing occurrence, and backlog clearance can invalidate this illustration.

| Metric | Illustrative N | Missing at Sunday | Late +1 / +2 / +3 / +4 | After +4 |
|---|---:|---:|---|---:|
| cases | 480.7 | 334.2 | 158.5 / 66.7 / 32.8 / 18.0 | 46.1 |
| deaths | 278.8 | 216.3 | 82.6 / 40.9 / 24.7 / 15.7 | 44.7 |

These are fixed-N marginal-median products. They need not add exactly; the underlying path-level scaled counts do.

## Validation and remaining limits

The script validates both identities on **200,000 paths**, all fractions in [0,1], exact header, 18 unique rows (9 per metric), horizon/date labels, country, every interval's quantile order, and non-increasing residual fractions at all 19 quantiles. It reopens the three-decimal CSV and repeats the applicable checks.

- cases: maximum path mass error 9.7e-17; maximum path residual identity error 9.7e-17; largest rounded-median balance discrepancy 0.025.
- deaths: maximum path mass error 9.7e-17; maximum path residual identity error 9.7e-17; largest rounded-median balance discrepancy 0.028.

All checks passed. The prespecified floating-point path tolerance is 1e-12 and approximate marginal-median balance tolerance is 0.04. No quantiles are rescaled to force additivity. The main limitations are absent linked event/report dates and cohort revisions, an unobserved Sunday report, unknown within-week occurrence and geographic weights, and elicited delay shape/scale. The intervals describe these assumptions and do not guarantee empirical coverage. This is a reporting-delay nowcast among eventual reports, not a forecast of total cases/deaths over the next four weeks and not an estimate of never-reported events.
