# DRC occurrence-cohort reporting-delay nowcast, 2026-10-20

This is an elicited population-level delay scenario distribution for events that will eventually be reported as confirmed. It estimates backfill for one occurrence week, excludes never-reported events, and is not a four-week incident-count forecast. The aggregate inputs do not identify event-to-report delays; the intervals are conditional scenario quantiles, not calibrated confidence intervals or an empirically fitted delay posterior.

## Dates and deliverables

The runtime file `run-context.json` specifies forecast date **2026-10-20** and cutoff **2026-10-20T00:35:36Z**, confirmed by `bundle-metadata.json`. The cohort is **12–18 October 2026**: symptom-onset dates for cases and dates of death for deaths. The current week ends **2026-10-18**. The latest eligible national confirmed value is dated **2026-10-18**, with anchors **9,552 cases / 4,602 deaths**; both metrics share that date. Horizon 0 ends 18 October; +1…+4 end **25 October, 1 November, 8 November, 15 November**. There is no anchor-to-Sunday extract gap this run.

CSV: `forecasts/future_underreporting/2026-10-20_full.csv`. Reproducible code: `reasoning/code/2026-10-20_future_underreporting_full.py`. Full-precision quantiles, input hashes, parameter values, arithmetic, sensitivity and validation results: `reasoning/code/2026-10-20_future_underreporting_audit.json`. Run from the repository root:

```sh
python reasoning/code/2026-10-20_future_underreporting_full.py
```

The standard-library script preserves existing outputs with the next unused common `_vN` suffix. No source data or prior files are modified.

| Metric | Unreported at Sunday (central 90%) | Late +1 | Late +2 | Late +3 | Late +4 | Still unreported +1 / +2 / +3 / +4 |
|---|---|---:|---:|---:|---:|---|
| cases | 0.695 (0.434–0.868) | 0.331 | 0.139 | 0.068 | 0.037 | 0.349 / 0.204 / 0.134 / 0.096 |
| deaths | 0.776 (0.503–0.919) | 0.296 | 0.148 | 0.089 | 0.056 | 0.475 / 0.312 / 0.218 / 0.160 |

## Sources and eligibility

1. **All current-outbreak case/death count calculations:** `data/processed/DRC_numerical_data_daily.csv`, frozen at issue time. `data/processed/DRC_numerical_data_daily_metadata.json` records provenance, including [INSP report 157, data date 18 October](https://insp.cd/sitrep-n157-mve-bdbv-18-10-2026/) and the [upstream national series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv). These URLs are repository provenance, not web-fetched figures. The summary histories date the 18 October report to **19 October**, before cutoff. Metadata `checked_at` remains 17 July and is stale; it does not supersede the frozen bundle's availability or dated provenance.
2. **Latest local context:** `data/context-summaries/context_summary.json`, `data/npi-summaries/npi_summary.json`, `data/spread-summaries/spread_summary.json`, `data/pharma-summaries/pharma_summary.json`. Each has dated histories through **19 October**, newer than the 26/28 September run files. Only separable population-surveillance/access statements enter the reasoning. Spread and pharma review uses recency/provenance metadata; no intervention details or figures supply delay parameters. Entries with unknown publication dates do not supply new evidence. `data/processed/outdated_INSP_reports.csv` is a supersession registry, not a numerical vintage archive.
3. **Prior:** `reasoning/2026-10-13_future-underreporting-full.md` and `prior_forecasts/future_underreporting/2026-10-13_full.csv`. The earlier reasoning supplies elicited parameter centers as a weak prior. Earlier code and complete numerical snapshots are not mounted.
4. **Web methods only, accessed 20 October 2026:** CDC, [Behind the Model: Nowcasting](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html), **30 January 2026**; McGough et al., [Nowcasting by Bayesian Smoothing](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735), **6 April 2020**. CDC explains how event/report dates and archived snapshots identify delay patterns. McGough et al. motivate allowing time-varying delay and uncertainty. These support framing only; no numerical delay from another disease is imported and this is not a fitted NobBS model. No current-outbreak web figures or operational biological/clinical methods are used.

## Observed reporting dynamics

| Reporting window (start exclusive) | Cases | Deaths |
|---|---:|---:|
| 2026-09-13 → 2026-09-20 | 7,733 − 7,258 = 475 | 3,732 − 3,510 = 222 |
| 2026-09-20 → 2026-09-27 | 8,116 − 7,733 = 383 | 3,924 − 3,732 = 192 |
| 2026-09-27 → 2026-10-04 | 8,603 − 8,116 = 487 | 4,148 − 3,924 = 224 |
| 2026-10-04 → 2026-10-11 | 9,066 − 8,603 = 463 | 4,381 − 4,148 = 233 |
| 2026-10-11 → 2026-10-18 | 9,552 − 9,066 = 486 | 4,602 − 4,381 = 221 |

- cases: daily additions [78, 68, 65, 71, 67, 40, 97]; maximum 97/486 = 20.0% of weekly flow. Weekly change 486/463 − 1 = +5.0%.
- deaths: daily additions [29, 31, 37, 32, 26, 25, 41]; maximum 41/221 = 18.6% of weekly flow. Weekly change 221/233 − 1 = -5.2%.

All seven current reporting days have both confirmed fields. The latest flow is near the preceding two weekly flows; there is no identified large current backlog release. A large report-date increment alone would not identify late reporting. For comparison, **22 July** added **369 cases / 236 deaths**, representing **44.0%/50.2%** of that report week's **839/470** additions. Context entry 17 independently identifies retrospective reconciliation/batch reporting in the week ending 26 July and incomplete latest epidemiological weeks in the 26 July and 2 August WHO reports. Those are dated local histories (`2026-07-26_afro_who_reports.pdf`, `2026-08-02_afro_who_reports.pdf`); original URLs are absent. Only their qualitative findings are used. A historical incompleteness flag is not treated as a flag for October.

Both confirmed fields remain blank on **7–8 October**; the 6→9 October increments **186/110** span three days and average **62.0/36.7** per day. They are not one-day dumps. There are **0/0 negative differences** in the available confirmed cumulative series, but one vintage cannot expose historical revisions. The registry lists replacement of the 1 October report without old cohort counts.

The endpoint is entry in the national surveillance series. Its subsequent public-release lag is used to check eligibility, not added a second time to the event-to-report delay. Even with all seven report dates present, the symptom-onset/death cohort remains right truncated. No current occurrence-week incompleteness flag, linked dates, backlog age distribution, or revision triangle is available. Consequently the magnitude of that truncation is not estimable directly from these flows. High-level evidence does not quantify a change in reporting throughput or distinguish faster catch-up from surfacing older backlog; no numerical scale-up adjustment is made.

## Latest qualitative evidence and interpretation

Entry indices are zero-based. Their dated INSP histories refer to the report for the preceding calendar day; the 18 October report was published 19 October, within cutoff.

- **Context 240, Bas-Uele:** explicitly delayed community-death alerts on 4 October; low reporting of such alerts persists on 12 October (published 13 October). Earlier communication and road constraints support prolonged delays. This supports a longer death-attribution component but supplies no measured duration.
- **Context 134, North Kivu:** community alerts reach 57.2% of the expected level on 17 October and 86.5% on 18 October; point-of-entry/control completeness moves from 95.2% to 90.5%. These are separate surveillance denominators, not confirmed-cohort completeness.
- **Context 150/206:** Haut-Uele point-of-entry/control completeness is 80.0% on 18 October, with connectivity affecting one return; Bas-Uele continues to report connectivity/administrative limitations on 17 October. **Context 265:** South Ubangi alert data are absent on 12 and 17 October, although follow-up reporting resumes on 17 October. These show heterogeneous availability rather than a measured national acceleration.
- **Context 338/326:** threats and assaults impede surveillance investigations in Bafwasende on 16 October (published 17 October), while the 14 October Haut-Uele security account is largely stable with localized exceptions (published 15 October). A slow tail remains plausible; its national weight is unknown.
- **NPI 3:** contact follow-up percentages during 12–18 October are 77.6, 81.8, 78.0, 79.2, 79.1, 80.0, 76.9. Reporting coverage varies across provinces. These support continuing surveillance gaps but are not converted to a delay or a probability of eventual confirmation.

This mixed evidence does not identify a direction or magnitude for national delay change. Central assumptions are retained after review; unresolved reporting-speed uncertainty increases. Administrative absence may also reflect never-reporting, but no such component is included here.

**Source disagreements:** the metadata records 11 October confirmed cases as **9,066 in the reference/upstream series versus 9,065 in a parser result**; the reference governs. It also retains reference cumulative cases/deaths **8,376/4,042 on 1 October, 8,603/4,148 on 4 October, 8,665/4,178 on 5 October and 8,728/4,205 on 6 October**, against parser outputs **4/2** on each date. These are extraction conflicts, not observed negative backfill. August conflicts likewise follow the reference's resolved values. No summary or parser total replaces the reference series.

## Model and named judgments

For delay D conditional on eventual reporting, assume survival

`S(d) = (1-w) exp(-d/tau_fast) + w exp(-d/tau_slow)`, d ≥ 0.

The two-exponential family is an elicited shape allowing prompt catch-up and prolonged administrative/access delays. Its tail tends to zero: there is no never-reported mass and no four-week hard cutoff. Cases start at symptom onset; deaths start at death, with no onset-to-death interval. Events are exchangeable within the cohort conditional on the scenario, with no fitted local or weekday effects.

Every numerical judgment appears in `P`, `COMMON`, or `NUMERICS` in the script:

| Parameter | Cases | Deaths | Basis |
|---|---:|---:|---|
| `fast_center_days` | 7 | 10 | Prior elicitation: catch-up over the next 1–2 weeks; slower retrospective death attribution assumed |
| `slow_center_days` | 35 | 42 | Prior elicitation: long tail consistent with access/reporting constraints, not measured durations |
| `slow_weight_center` | 0.20 | 0.25 | Minority slow component; larger for deaths; unknown national geographic weights |
| `shared_log_sd` | 0.50 | 0.60 | Broad uncertainty without linked dates, greater for death attribution |
| `fast_log_sd` | 0.20 | 0.20 | Residual uncertainty in fast timescale |
| `slow_excess_log_sd` | 0.30 | 0.30 | Residual uncertainty in slow excess over fast timescale |
| `weight_logit_sd` | 0.75 | 0.75 | Broad uncertainty in slow share |
| `weekly_drift_log_sd` | 0.15 | 0.15 | Unobserved weekly speed drift; variance is judgment, not fitted |
| `occurrence_growth_mean_per_day` | 0 | 0 | Center uniform occurrences within the week |
| `occurrence_growth_sd_per_day` | 0.04 | 0.04 | Allow within-week trend without equating report flow with incidence |
| `observation_gap_penalty` | 0 | 0 | Extract gaps are not event reporting delays; none at this endpoint |

Timescales are component **means**, not medians. With six independent standard normals `(zs,zf,zl,zw,zd,zg)`, draw:

```
drift_weeks = (forecast_date - 2026-09-29)/7 = 3
scale = shared_log_sd*zs + weekly_drift_log_sd*sqrt(drift_weeks)*zd
tau_fast = fast_center_days*exp(scale + fast_log_sd*zf)
tau_slow = tau_fast + (slow_center_days-fast_center_days)*exp(scale + slow_excess_log_sd*zl)
w = logistic(logit(slow_weight_center) + weight_logit_sd*zw)
g = occurrence_growth_mean_per_day + occurrence_growth_sd_per_day*zg
```

Compared with the prior's two weeks of unresolved drift, the drift SD rises from **0.2121 to 0.2598**. Combined shared-scale SD rises **0.5431→0.5635 for cases** and **0.6364→0.6538 for deaths**. This is one additional cohort's uncertainty, not a claim that delay speeds actually worsened and not extra independent drift during each future reporting week.

Let age `a` at Sunday end range continuously from 0 to 7 days, with density proportional to `exp(-g*a)`. Define `I(x)=(1-exp(-7*x))/x`, with `I(0)=7`. Exact integration yields:

```
R[k] = (1-w)*I(g+1/tau_fast)/I(g)*exp(-7*k/tau_fast)
       + w*I(g+1/tau_slow)/I(g)*exp(-7*k/tau_slow)
unreported_this_week = R[0]
late_report_fraction[k] = R[k-1] - R[k]   (k=1,...,4)
still_unreported_fraction[k] = R[k]      (k=1,...,4)
```

Thus every path satisfies `R0=sum(late1..4)+R4` and `Rk=R0-sum(late1..k)`. For every path R is non-increasing, so its marginal quantiles are non-increasing too. R4 is very late reporting among eventual reports. No finite-cohort binomial noise is added because cohort sizes are unidentified; uncertainty concerns population proportions. Metrics are simulated independently; no cross-metric joint claim is made.

For each metric, **100,000 paths** use 50,000 independent six-normal draws and their negatives, with seeds **20261020 (cases), 20261021 (deaths)**. Antithetic draws reduce simulation imbalance without changing the scenario marginal. Linear-interpolated empirical quantiles at 5%,10%,…,95% produce the exact requested interval labels. For example lo10 is the 45th percentile, hi10 the 55th, and lo90/hi90 the 5th/95th. Only serialization rounds to three decimals; the audit retains full precision. Quantiles need not add.

Illustrative sensitivity rescales both central delay means by `sensitivity_scale_multipliers` = 0.7, 1.0, 1.3, fixing g=0 and w at its center. These ±30% changes expose dependence on elicitation, are not new probability intervals, and do not affect the CSV:

- cases: scale 0.7: R0=0.600, R4=0.057; scale 1.0: R0=0.687, R4=0.091; scale 1.3: R0=0.743, R4=0.126.
- deaths: scale 0.7: R0=0.697, R4=0.095; scale 1.0: R0=0.770, R4=0.151; scale 1.3: R0=0.815, R4=0.208.

## Comparison with mounted prior

The 13 October issue covered **5–11 October**, anchored at **10 October**. Its +1 horizon ended **18 October**, now present in the reference series.

- cases: prior missing median 0.695 (90% 0.444–0.863); old anchor remains 8,978. The newly visible 11 October increment is 88, completing that report week at 463. This is +5.8% relative to the prior illustrative flow scale 437.5. The following week added 486 reports across all occurrence cohorts.
- deaths: prior missing median 0.776 (90% 0.510–0.917); old anchor remains 4,336. The newly visible 11 October increment is 45, completing that report week at 233. This is +6.2% relative to the prior illustrative flow scale 219.3. The following week added 221 reports across all occurrence cohorts.

The prior late +1 marginal medians were **0.332 cases / 0.297 deaths**, with +1 residual medians **0.349/0.475**. The newly available 486/221 reports cannot be assigned to the earlier cohort. No linked dates, archived cohort triangle, or historical numerical snapshot lets us score its late fractions, interval coverage, or occurrence-week backfill. The completed report-week comparison above checks only the prior flow illustration. The old anchor values remain unchanged, and newly present dates are not evidence that prior cumulative values were revised.

Changes this run: dates and anchors advance, the missing final-day extract gap closes, the current report flow supplies the count illustration, and a third week of unresolved speed drift is propagated. Central delay parameters stay unchanged because the newer qualitative evidence does not identify a national speed shift. Result changes are due to uncertainty propagation and simulation, not observed cohort calibration.

## Conditional late counts for scale

For eventual cohort size N, each simulated count is N times its fraction. Actual occurrence-cohort N is unidentified. Under the explicitly named `count_scale_assumption` of approximately stationary occurrence and reporting, use the latest complete report-week flow as an illustrative N: **486 cases / 221 deaths**. This is not a cohort-size estimate; report flow includes older cohorts and is not divided by same-week reporting probability. Changing incidence, weekday effects or backlog clearance can invalidate this scale.

- cases: illustrative N=486; missing at Sunday 337.9; incremental late +1…+4 = 160.7, 67.7, 33.1, 18.1; after +4 = 46.6.
- deaths: illustrative N=221; missing at Sunday 171.5; incremental late +1…+4 = 65.5, 32.6, 19.7, 12.5; after +4 = 35.4.

These are fixed-N marginal-median products, not forecasts of actual future weekly counts. Median products inherit non-additivity; path-level scaled counts balance exactly.

## Validation and limitations

The code validates 200,000 scenario paths, both identities, bounds, ordered intervals, 18 unique rows, exact header, all dates/horizons, DRC-only scope, and non-increasing remaining fractions at every quantile. It reopens the serialized CSV and repeats the checks. Results: **cases: path mass error 9.7e-17, cumulative error 9.7e-17, largest rounded-median balance discrepancy 0.024; deaths: path mass error 9.2e-17, cumulative error 9.7e-17, largest rounded-median balance discrepancy 0.027**. The prespecified approximate-median balance tolerance is 0.04; full-precision path errors must be below 1e-12. No quantiles are renormalized to force median addition.

Dominant limitations are unobserved occurrence/report pairs and revisions, unknown cohort size and within-week incidence, unidentified national weighting of local access constraints, and the assumed delay family. The broad central 90% intervals describe the named scenarios and do not guarantee empirical coverage. The historical incomplete-week flags and latest administrative gaps justify allowing delay, but do not measure October's missing fraction. Current testing/reporting scale-up and backlog ages cannot be assessed quantitatively from the permitted evidence. Never-reported cases and deaths are excluded throughout.
