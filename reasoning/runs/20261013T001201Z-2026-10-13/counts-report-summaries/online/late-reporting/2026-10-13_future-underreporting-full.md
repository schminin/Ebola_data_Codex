# DRC reporting-delay / backfill nowcast — 2026-10-13

This estimates fractions of **eventually reported confirmed** cases with symptom onset, and confirmed deaths with date of death, during **5–11 October 2026**. It excludes never-reported events. The estimates describe the backfill of one occurrence cohort, not future incident case/death counts. Because the inputs do not identify delays, these are explicitly elicited scenario quantiles, not an empirically fitted delay posterior or calibrated confidence intervals.

## Dates, outputs and headline

`run-context.json` sets forecast date **2026-10-13** and information cutoff **2026-10-13T00:38:29Z**; `bundle-metadata.json` confirms the same frozen availability time. The latest Sunday is **2026-10-11**. The national reference series has its latest confirmed cases or deaths on **2026-10-10**, the anchor date, with **8,978 cumulative confirmed cases and 4,336 cumulative confirmed deaths**. Both metric anchors have that date. Horizons 0/+1/+2/+3/+4 end **11/18/25 October, 1/8 November 2026**. `horizon_week_ending` is the requested horizon date; anchor counts are documented here because the prescribed CSV has no anchor-count column.

CSV: `forecasts/future_underreporting/2026-10-13_full.csv`. Reasoning: `reasoning/2026-10-13_future-underreporting-full.md`. Reproduce all CSV cells, count illustrations, sensitivity calculations and validations from the repository root with:

```sh
python reasoning/code/2026-10-13_future_underreporting_full.py
```

The script uses only Python's standard library. It records full-precision quantiles, all numerical judgments, numerical-source hashes, arithmetic and checks in `reasoning/code/2026-10-13_future_underreporting_audit.json`. Reruns preserve existing artifacts using the next free common `_vN` suffix. Code is not marked executable.

| Metric | Missing at week end (central 90%) | Late +1 | Late +2 | Late +3 | Late +4 | Still missing +1 / +2 / +3 / +4 |
|---|---|---:|---:|---:|---:|---|
| cases | 0.695 (0.444–0.863) | 0.332 | 0.140 | 0.068 | 0.037 | 0.349 / 0.204 / 0.134 / 0.096 |
| deaths | 0.776 (0.510–0.917) | 0.297 | 0.148 | 0.089 | 0.056 | 0.475 / 0.311 / 0.218 / 0.160 |

All table cells and CSV quantiles are derived from the same joint scenario distribution per metric. Median columns need not add exactly.

## Sources and cutoff discipline

- **Current counts:** `data/processed/DRC_numerical_data_daily.csv`, frozen at the issue time, is the only source for case/death totals, differences and count illustrations. `data/processed/DRC_numerical_data_daily_metadata.json` documents the [upstream national cases series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv), corresponding deaths series, and the 10 October fallback, [INSP report 149](https://insp.cd/sitrep-n149-mve-bdbv-10-10-2026/). The summary histories date publication of the 10 October report to **11 October 2026**, before cutoff. These links are provenance from repository metadata, not web-fetched current figures. The metadata's top-level `checked_at` is stale (17 July); the frozen bundle and dated report histories establish eligibility.
- **Qualitative summaries:** `data/context-summaries/context_summary.json`, `data/npi-summaries/npi_summary.json`, `data/spread-summaries/spread_summary.json`, and `data/pharma-summaries/pharma_summary.json` all have dated report-history entries through **11 October**. Older run files dated 26/28 September are not the latest summaries. Only separable population surveillance/access statements were used. Spread metadata confirms latest DRC observation dates; it supplies no counts to this model. Pharma review was limited to recency/provenance metadata; substantive intervention content supplies no delay parameter. Unknown publication dates were not used as new evidence. No source later than cutoff is used.
- **Prior:** `reasoning/2026-10-06_future-underreporting-full.md` and `prior_forecasts/future_underreporting/2026-10-06_full.csv`. The prior code, archived numerical vintage and occurrence-cohort backfill triangle are not mounted. Its elicited parameter values are a weak prior, not observations of delay.
- **External methods only, accessed 13 October 2026:** CDC, [Behind the Model: Nowcasting](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html), published **30 January 2026**; McGough et al., [Nowcasting by Bayesian Smoothing](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735), published **6 April 2020**. CDC explains estimation from event/report dates and archived snapshots. McGough et al. discuss changes in delay and temporal smoothing. These support the statistical framing and identifiability limitation only. No numerical delay estimates from another disease, current-outbreak web figures, or operational biological/clinical content enter the analysis. This model is not a fitted implementation of NobBS.

## Numerical evidence and truncation arithmetic

Every figure in this section is computed from the reference CSV:

| Reporting window | Confirmed case additions | Confirmed death additions |
|---|---:|---:|
| 2026-09-13 exclusive → 2026-09-20 inclusive | 7,733 − 7,258 = 475 | 3,732 − 3,510 = 222 |
| 2026-09-20 exclusive → 2026-09-27 inclusive | 8,116 − 7,733 = 383 | 3,924 − 3,732 = 192 |
| 2026-09-27 exclusive → 2026-10-04 inclusive | 8,603 − 8,116 = 487 | 4,148 − 3,924 = 224 |
| 2026-10-04 exclusive → 2026-10-10 inclusive | 8,978 − 8,603 = 375 | 4,336 − 4,148 = 188 |

The latest six-calendar-day flow equivalents are **375 × 7/6 = 437.5 cases** and **188 × 7/6 = 219.3 deaths**. Relative to the previous complete report week's 487/224, these are **-10.2% / -2.1%**. The earlier rebound from 383/192 to 487/224 was **27.2% / 16.7%**. Neither change identifies occurrence incidence or backlog clearing.

Within 5–10 October, increments between observed confirmed totals are **62, 63, 186, 64 cases** and **30, 27, 110, 21 deaths**. The 186/110 increments span **7–9 October (three days)** because both confirmed fields are blank on 7–8 October. Their per-calendar-day averages are **62.0/36.7**. The blocks account for **49.6%/58.5%** of the six-day flows, but cover half the calendar days; they are not identified one-day backlog dumps. Missing cells are neither zero incidence nor zero reports; no within-gap counts are imputed for inference. The endpoint differences still identify total additions over the six-day window.

On 3 October, the previous week had a single-day increase of **8,544−8,442 = 102 cases**, **20.9%** of that week's 487. For 28 September–4 October the largest one-day death increase was **4,080−4,042 = 38**, **17.0%** of 224. For a clearly larger historical concentration, 22 July added **369 cases / 236 deaths**, **44.0%/50.2%** of 19–26 July differences **839/470**. None of these report-date concentrations reveals the events' occurrence dates, so none is numerically converted into cohort missingness.

Context summary **17** independently confirms retrospective reconciliation/batch reporting in the week ending **26 July**, and describes the latest epidemiological week as shaded incomplete because of reporting delays in the **26 July and 2 August WHO reports**. Their report histories give publication dates **26 July and 2 August**, filenames `2026-07-26_afro_who_reports.pdf` and `2026-08-02_afro_who_reports.pdf`; original URLs are not present in those history records and were not invented or fetched. This strengthens the qualitative interpretation of the older spike as including reconciliation, without establishing that the entire 22 July increase was late or carrying a historical incomplete-week flag forward to October. Numeric totals above remain exclusively from the reference CSV.

The reference series contains **no negative confirmed cumulative increments**. That does not prove absence of historical revisions: a single final vintage cannot show how earlier values changed. The available supersession registry `data/processed/outdated_INSP_reports.csv` lists replaced documents, including the 1 October report, but contains no old numerical cohort values or reporting triangle.

There is **one missing calendar day between anchor and Sunday**. Reports on 11 October may have occurred without appearing in this frozen numerical extract. Horizon 0 is evaluated at Sunday end, not Saturday; the model adds **no 1/7 penalty** and does not treat absent rows as unreported events. This is a publication/extract gap separate from onset-to-report or death-to-report delay. The visible one-day difference between a report's data date and publication date is used for cutoff eligibility, not added again to the assumed total delay. The endpoint is reporting in the national surveillance series, not the subsequent public release of that series.

No current-cohort completeness flag, linked onset/report or death/report dates, multi-vintage revisions, or ages of backlog additions are available. The October occurrence cohort's right truncation is consequently estimated by scenarios; the observed report-date totals cannot measure its missing fraction. Permitted high-level evidence does not quantify a current change in confirmation/reporting throughput or connect scale-up to the ages of reports. Faster catch-up and discovery of older backlog remain confounded.

## Safe qualitative evidence and what it changes

Entry numbers are zero-based and refer to the repository JSON, not to web extraction. The most recent statements have dated INSP publication histories at or before 11 October:

- Context **240**, Bas-Uele: the report for **4 October**, published **5 October**, explicitly describes low and delayed community-death alerts. Earlier entries link weak reporting to communication and road constraints. Provenance: [INSP report 143](https://insp.cd/sitrep-n143-mve-bdbv-04-10-2026/), available as an in-repository summary. This is direct qualitative support for a longer death-reporting tail, with no measured delay duration.
- Context **134**, North Kivu: community alerts reached **41.4% of expected on 7 October**, and **396/650 = 60.9% on 10 October**, reported on **8/11 October**. Context **150** gives point-of-entry/control reporting completeness **70.0% on 9 October** (publication 10 October). These measure other surveillance denominators, not the reporting completeness of eventually confirmed events.
- NPI **3**: contact follow-up was **80.4%, 82.0%, 80.0%, 83.5%, 83.1%** on **5–9 October**. The **81.0%** figure on **10 October** covers only reporting provinces because Ituri and South Ubangi supplied no updated follow-up data (publication 11 October, report 149). Thus an apparently steady rate does not establish national reporting improvement. No contact counts are interpreted as cases.
- Context **206**: Bas-Uele point-of-entry/control completeness moved **83.3% → 88.9% → 72.2% on 7–9 October** (publications 8–10 October). Context **265** describes unavailable South Ubangi alert data on **8–9 October**, and missing follow-up data on 9 October. Context **298**, reported 11 October, records a missing service-continuity return in Bas-Uele for 10 October. These support continuing administrative heterogeneity; none supplies a delay-distribution weight.
- Context **286** records an assault on a surveillance worker in Kabondo on **6 October**, published **7 October**, while **234** describes continued threats to reporting/response personnel in Tshopo through **7 October**, published 8 October. This renews the qualitative access signal behind a slow tail. Context **290** reports calm at Bas-Uele sites on 7 October, showing constraints are geographically mixed rather than uniform.

The updated evidence supports keeping a fast 1–2-week component and a persistent 3–4+-week component, particularly for retrospective death attribution. It does not identify a national change in their centers. The prior's central assumptions are retained after this independent review, while another week's unobserved speed drift is propagated. Administrative missingness may also reflect never-reporting, but that mechanism is excluded from the denominator here and no administrative rate is directly used as a missing-cohort probability.

Source disagreements: the metadata lists retained upstream totals **8,603/4,148 on 4 October**, **8,665/4,178 on 5 October**, and **8,728/4,205 on 6 October**, versus parser outputs **4/2** on each date. The national reference CSV governs; these parser values are not cumulative revisions or negative backfill. The same problem appears on 1 October (**8,376/4,042** versus **4/2**). Older conflicts on 8 August and 25 August also have explicitly chosen values in the reference series. No auxiliary summary totals replace the reference counts.

## Joint statistical model and named judgments

Conditional on eventual reporting, event-to-report delay D has survival

`S(d) = (1−w) exp(−d/tau_fast) + w exp(−d/tau_slow)`, for d ≥ 0.

There is no mass at infinity and no hard cutoff at four weeks. The two-exponential family is an assumed parsimonious shape, not an empirical distribution. The clock starts at symptom onset for cases and date of death for deaths; no onset-to-death interval is used. Delays are assumed exchangeable across this week's events conditional on each scenario, with no fitted weekday or local weights. The +4 remainder comprises reports arriving later, not never-reported events.

All numerical judgments are named in dictionary `P` in the code:

| Parameter | Cases | Deaths | Basis |
|---|---:|---:|---|
| `fast_center_days` | 7 | 10 | Weak prior; allows substantial early catch-up; longer death attribution assumed |
| `slow_center_days` | 35 | 42 | Weak prior; ongoing access and administrative gaps allow a long tail |
| `slow_weight_center` | 0.20 | 0.25 | Minority slow component; no geographic weight estimates available |
| `shared_log_sd` | 0.50 | 0.60 | Wide uncertainty with absent linked dates, greater for deaths |
| `fast_log_sd` | 0.20 | 0.20 | Independent fast-scale uncertainty |
| `slow_excess_log_sd` | 0.30 | 0.30 | Independent slow-excess uncertainty, ensuring slow > fast |
| `weight_logit_sd` | 0.75 | 0.75 | Broad uncertainty in slow-component share |
| `weekly_drift_log_sd` | 0.15 | 0.15 | Unmeasured reporting-speed evolution; judgment, not fitted variance |
| `occurrence_growth_mean_per_day` | 0 | 0 | Center uniform occurrences across the week |
| `occurrence_growth_sd_per_day` | 0.04 | 0.04 | Allow within-week trend without equating report flow and incidence |
| `observation_gap_penalty` | 0 | 0 | Missing extract rows do not mean missing reports |

`tau` denotes component mean, not median. For each metric draw six independent standard normals z_shared, z_fast, z_slow, z_weight, z_drift, z_growth:

```
delta_weeks = (forecast_date - drift_origin) / 7 = 2
scale = shared_log_sd*z_shared + weekly_drift_log_sd*sqrt(delta_weeks)*z_drift
tau_fast = fast_center_days * exp(scale + fast_log_sd*z_fast)
tau_slow = tau_fast + (slow_center_days-fast_center_days)
                     * exp(scale + slow_excess_log_sd*z_slow)
w = logistic(logit(slow_weight_center) + weight_logit_sd*z_weight)
g = occurrence_growth_mean_per_day + occurrence_growth_sd_per_day*z_growth
```

The prior used one week's drift after its 29 September baseline. This run retains that unresolved variance and adds the next week: drift SD becomes **0.15√2 = 0.2121**, rather than resetting to 0.15. Combined shared-scale SD rises from **√(0.50²+0.15²)=0.5220 to √(0.50²+2×0.15²)=0.5431 for cases**, and **0.6185 to 0.6364 for deaths**. This preserves broad uncertainty without inventing evidence of a shift in speed. It is not indefinitely extrapolated beyond this cohort. All four future reporting windows are implied by each drawn cohort delay distribution.

Within the occurrence week, intensity at t days after Monday is proportional to exp(g*t). At Sunday end, event age a ranges from 0 to 7 days and has density exp(−g*a)/I(g), where `I(x)=(1−exp(−7*x))/x`, with `I(0)=7`. Exact integration gives

```
R[k] = (1−w)*I(g+1/tau_fast)/I(g)*exp(−7*k/tau_fast)
       + w*I(g+1/tau_slow)/I(g)*exp(−7*k/tau_slow)
unreported_this_week = R[0]
late_report_fraction[k] = R[k−1] − R[k], k=1,…,4
still_unreported_fraction[k] = R[k], k=1,…,4
```

Thus `R[0] = sum(late[1:4]) + R[4]` and `R[k] = R[0] − sum(late[1:k])` on every path. Shared scales correlate the fast and slow components. Metrics are simulated independently; no cross-metric probability claim is made. No individual-event binomial noise is added because eventual cohort sizes are unidentified; uncertainty is over population fractions, conditional on the assumed family.

The code generates **100,000 paths per metric** using **50,000 independent six-normal vectors and their negatives** (antithetic sampling), with `random.Random` seeds **20261013/20261014**. Antithetic pairing preserves normal marginal distributions and reduces simulation imbalance; it supplies no extra epidemiological information. It evaluates empirical linear-interpolated quantiles at **5%,10%,…,95%**, with `lo90=5th`, `lo10=45th`, `median=50th`, `hi10=55th`, `hi90=95th`. Only the CSV is rounded to three decimals; the audit retains full precision. The medians need not be the values of one common scenario.

To expose dependence on elicitation, the code also evaluates the central parameter configuration with both delay scales multiplied by **0.70, 1.00 and 1.30**. These are illustrative sensitivity multipliers, not extra forecast quantiles, and do not affect the CSV:

- cases: scale 0.7: missing 0.600, after +4 0.057; scale 1.0: missing 0.687, after +4 0.091; scale 1.3: missing 0.743, after +4 0.126.
- deaths: scale 0.7: missing 0.697, after +4 0.095; scale 1.0: missing 0.770, after +4 0.151; scale 1.3: missing 0.815, after +4 0.208.

## Prior comparison and update

The prior issue covered **28 September–4 October**, anchored **2 October** at **8,442 cases/4,080 deaths**. Both anchor values remain unchanged in today's reference CSV. Its missing medians were **0.694 cases/0.777 deaths**, late +1 **0.333/0.296**, and +4 residual **0.095/0.161**. The current CSV does not retroactively attribute new reports to that cohort.

- cases: 161 additions on 3–4 October complete the prior reporting week at 487; 375 additions on 5–10 October and 536 since the old anchor. The prior illustrative flow equivalent was 456.4; the completed reporting flow is 6.7% higher. This checks flow extrapolation only.
- deaths: 68 additions on 3–4 October complete the prior reporting week at 224; 188 additions on 5–10 October and 256 since the old anchor. The prior illustrative flow equivalent was 218.4; the completed reporting flow is 2.6% higher. This checks flow extrapolation only.

The prior's +1 horizon ends **11 October**, still beyond the numerical anchor. Even if the endpoint were present, report-date additions from all cohorts would not identify the earlier cohort's late fraction. There is no linked onset/death information or prior numerical vintage, so observed backfill, interval coverage and the prior's delay accuracy cannot be scored. In particular, the 375/188 additions in 5–10 October must not all be assigned to the prior cohort.

What changed: the cohort, anchor and count illustration advance; the gap is one day rather than two, but is not translated into cohort missingness; internal missing fields are handled as multi-day differences; and drift variance accumulates for a second week. Central delay assumptions remain unchanged because the new evidence does not quantify a speed shift. Small changes in marginal medians also reflect the broadened scenario distribution and simulation, not an observed delay change.

## Conditional late-count context

For any eventual cohort size N, each sample's late counts are N times its fractions. These totals cannot identify N by onset/death week. For scale only, `conditional_count_scale` assumes approximately stationary occurrence and reporting delays so N is the latest six-day report flow × 7/6. This can fail under changing incidence, weekday effects and backlog release; it does not affect the CSV.

- cases: N = 375 × 7/6 = 437.5; missing at week end 304.2; incremental late +1…+4 = 145.3, 61.2, 29.8, 16.3; after +4 = 41.9.
- deaths: N = 188 × 7/6 = 219.3; missing at week end 170.2; incremental late +1…+4 = 65.1, 32.5, 19.6, 12.4; after +4 = 35.1.

These are marginal-median products under a fixed illustrative N, not forecasts of actual future weekly counts or estimates of the true cohort size. The report flow already contains older cohorts, so it is **not divided by the modeled same-week reporting fraction**. No uncertainty for the unidentified N is claimed.

## Validation and main uncertainties

The script checks 200,000 paths, fraction bounds, both path identities, exact column order, 18 unique metric/quantity/horizon rows, DRC-only scope, correct dates, all interval ordering, and non-increasing remaining fractions at every quantile. It rereads the serialized CSV and repeats the bounds, order and date checks. cases: maximum path mass-balance error 9.7e-17, cumulative-identity error 9.7e-17, and maximum discrepancy among separately rounded marginal medians 0.022; deaths: maximum path mass-balance error 9.7e-17, cumulative-identity error 9.7e-17, and maximum discrepancy among separately rounded marginal medians 0.026. The median discrepancy tolerance is explicitly 0.04; non-additivity of marginal quantiles explains these small residuals, and no renormalization alters them.

The largest uncertainties are absent event/report pairs and vintage revisions, unknown within-week occurrence pattern, missing recent extract data, unmeasured delay evolution, heterogeneous access without national weights, and the assumed exponential-mixture family. Numerical delay centers and interval widths are elicited, not estimated from current totals. Publication lag and reference-series reporting lag are distinguished. Population surveillance indicators support uncertainty and delay heterogeneity but cannot identify the probability of reporting among eventually confirmed events. Never-reported cases/deaths remain outside this analysis.
