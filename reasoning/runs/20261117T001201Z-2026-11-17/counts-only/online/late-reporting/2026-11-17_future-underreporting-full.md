DRC reporting-delay / backfill nowcast — 2026-11-17

This estimates fractions of eventually reported confirmed events in the **2026-11-09–2026-11-15** occurrence cohort: symptom-onset week for cases and date-of-death week for deaths. Never-reported events are excluded. These are prior-informed population-probability scenarios, not an empirically fitted or calibrated posterior; the available report-date totals do not identify occurrence-cohort reporting delays.

Forecast date **2026-11-17**; frozen issue time **2026-11-17T00:37:04Z**; current week ending **2026-11-15**; anchor **2026-11-14**, with **11,376 confirmed cases** and **5,568 confirmed deaths**, both observed on that date. The anchors are cumulative outbreak totals, never cohort denominators. The missing Sunday endpoint does not change the target week. Horizon +1 through +4 ends 22 November, 29 November, 6 December and 13 December 2026, respectively.

Reproducibility and provenance

CSV: [forecasts/future_underreporting/2026-11-17_full.csv](../forecasts/future_underreporting/2026-11-17_full.csv). Audit: [2026-11-17_future-underreporting-audit.json](2026-11-17_future-underreporting-audit.json). Generator and validator: [reasoning/code/build_future_underreporting_2026-11-17.py](code/build_future_underreporting_2026-11-17.py). Python 3.10+ standard library only.

```sh
python3 reasoning/code/build_future_underreporting_2026-11-17.py
python3 reasoning/code/build_future_underreporting_2026-11-17.py --validate-only forecasts/future_underreporting/2026-11-17_full.csv
```

The generator preserves existing outputs by choosing the next common free `_vN` suffix for CSV, reasoning and audit. Validation regenerates all fractions without writing. The audit stores full parameters, unrounded quantiles, evidence arithmetic, sensitivity results, and input/output hashes. Mounted 10 November prior inputs are pinned to prevent a rerun ingesting its own results.

Local sources, accessed 17 November 2026:

- `run-context.json` and `bundle-metadata.json`: date, issue time, and frozen availability. All included series dates are no later than cutoff. Individual publication timestamps are unavailable; inclusion relies on the frozen bundle contract. The metadata `checked_at` is stale (2026-07-17T20:03:24.711890+00:00), not a publication timestamp.
- `data/processed/DRC_numerical_data_daily.csv`: sole numerical authority for current-outbreak figures. Only the two cumulative confirmed fields enter numerical evidence and count-context calculations. Other surveillance columns are not used as delay measurements.
- `data/processed/DRC_numerical_data_daily_metadata.json`: source conflicts and provenance only. Its latest case/death summaries agree with the reference anchors. Latest recorded source: [INSP report 184, dated 14 November 2026](https://insp.cd/sitrep-n184-mve-bdbv-14-11-2026/); this link and its document were not fetched.
- `data/processed/outdated_INSP_reports.csv`: document replacement log, latest replacement 4 October 2026 at 14:35:43Z of a 1 October document. No before/after counts or occurrence-cohort revisions are provided.
- `reasoning/2026-11-10_future-underreporting-full.md` and `prior_forecasts/future_underreporting/2026-11-10_full.csv`: latest mounted prior reasoning and forecast, identified by directory listing. Its original data vintage, code and audit are absent. Latent assumptions are extracted from its parameter table; forecast quantiles are used only for comparison, never as new forecast values.

Bounded web research used only statistical surveillance material published before the cutoff, accessed 17 November 2026:

- McGough et al., published 2020-04-06: [https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735). Statistical framework: time-varying reporting-delay uncertainty, not numerical Ebola parameters.
- Bastos et al., published 2019-07-10: [https://doi.org/10.1002/sim.8303](https://doi.org/10.1002/sim.8303). Occurrence-time by delay triangle and uncertainty in its missing cells; no numerical parameter transfer.

McGough’s indexed abstract and publisher page describe time-varying reporting delay. Bastos’s indexed abstract and mathematical description distinguish occurrence time from reporting delay. Direct PubMed opens returned access stubs, so publisher/indexed material was used. These sources motivate accounting and uncertainty only: no numerical Ebola delay estimate, current-outbreak web count, or operational biological/clinical material was used. This is not a fitted implementation of either paper.

Observed reporting dynamics and truncation

All additions below are mixed-cohort report flows, not occurrence counts. Sunday-to-Sunday increments:

| Week ending | Cases added | Deaths added |
| --- | --- | --- |
| 2026-08-30 | 516 | 270 |
| 2026-09-06 | 586 | 276 |
| 2026-09-13 | 572 | 284 |
| 2026-09-20 | 475 | 222 |
| 2026-09-27 | 383 | 192 |
| 2026-10-04 | 487 | 224 |
| 2026-10-11 | 463 | 233 |
| 2026-10-18 | 486 | 221 |
| 2026-10-25 | 508 | 285 |
| 2026-11-01 | 472 | 239 |
| 2026-11-08 | 458 | 228 |

| Metric | From | To | Days | Added | Daily average |
| --- | --- | --- | --- | --- | --- |
| cases | 2026-11-08 | 2026-11-09 | 1 | 52 | 52.0 |
| cases | 2026-11-09 | 2026-11-10 | 1 | 72 | 72.0 |
| cases | 2026-11-10 | 2026-11-11 | 1 | 83 | 83.0 |
| cases | 2026-11-11 | 2026-11-12 | 1 | 57 | 57.0 |
| cases | 2026-11-12 | 2026-11-13 | 1 | 62 | 62.0 |
| cases | 2026-11-13 | 2026-11-14 | 1 | 60 | 60.0 |
| deaths | 2026-11-08 | 2026-11-09 | 1 | 33 | 33.0 |
| deaths | 2026-11-09 | 2026-11-10 | 1 | 46 | 46.0 |
| deaths | 2026-11-10 | 2026-11-11 | 1 | 38 | 38.0 |
| deaths | 2026-11-11 | 2026-11-12 | 1 | 34 | 34.0 |
| deaths | 2026-11-12 | 2026-11-13 | 1 | 27 | 27.0 |
| deaths | 2026-11-13 | 2026-11-14 | 1 | 36 | 36.0 |

For cases, 9–14 November adds `11376 − 10990 = 386` over six days, compared with 388 over the aligned preceding six days: `386/388 − 1 = -0.5%`. The last complete reporting week adds 458. Largest current one-day addition: 83 on 2026-11-11, `83/386 = 21.5%` of the observed flow. Historical 22 July spike: 369 additions out of 839 that reporting week (44.0%).

For deaths, 9–14 November adds `5568 − 5354 = 214` over six days, compared with 197 over the aligned preceding six days: `214/197 − 1 = 8.6%`. The last complete reporting week adds 228. Largest current one-day addition: 46 on 2026-11-10, `46/214 = 21.5%` of the observed flow. Historical 22 July spike: 236 additions out of 470 that reporting week (50.2%).

No observed day dominates the latest reporting flow; a historical spike permits batching as a scenario but does not measure backlog ages. All successive nonmissing confirmed cumulative values are nondecreasing. Smooth increments cannot rule out backlog, and monotone totals cannot rule out retrospective revisions.

The feed lacks 15 and 16 November; the target week is observed only through Saturday. This is missing report coverage, not a measured missing-cohort fraction. There is no explicit incomplete-epidemiological-week flag, onset/date-of-death curve, paired occurrence/report dates, backlog-age distribution or reporting triangle. Thus the magnitude of cohort right-truncation, onset-to-report gaps, fast one-to-two-week catch-up versus a three-to-four-plus-week tail, and relative death-attribution delay cannot be estimated from these data. Surveillance/testing scale-up and access/security effects also cannot be assessed; no such changes are asserted. Within-week occurrence timing remains implicit in the weekly prior.

Locally recorded source disagreements (reference values take precedence):

| Date | Metric | Reference | GitHub metadata | Parser metadata |
| --- | --- | --- | --- | --- |
| 2026-08-08 | cases | 4294 | 4209 | 4294 |
| 2026-08-08 | deaths | 1960 | 1916 | 1960 |
| 2026-08-25 | deaths | 2744 | 2755 | 2744 |
| 2026-10-01 | cases | 8376 | 8376 | 4 |
| 2026-10-01 | deaths | 4042 | 4042 | 2 |
| 2026-10-04 | cases | 8603 | 8603 | 4 |
| 2026-10-04 | deaths | 4148 | 4148 | 2 |
| 2026-10-05 | cases | 8665 | 8665 | 4 |
| 2026-10-05 | deaths | 4178 | 4178 | 2 |
| 2026-10-06 | cases | 8728 | 8728 | 4 |
| 2026-10-06 | deaths | 4205 | 4205 | 2 |
| 2026-10-11 | cases | 9066 | 9066 | 9065 |
| 2026-10-30 | deaths | 5058 | 5058 | 5372 |
| 2026-11-06 | cases | 10878 | 10878 | 10879 |

The 30 October death discrepancy and the one-case 6 November discrepancy are source conflicts, not identified retrospective cohort reports. Parser values of 4 cases / 2 deaths in early October are incompatible in scale with the cumulative series; 7–8 October confirmed fields remain blank in the reference and are not filled from those parser values.

Prior forecast comparison and update

The prior cohort was 2–8 November, with anchor 7 November. Both documented anchor values still match the series, as do all 10 complete weekly increments in its table. This checks the summaries available in the mounted reasoning; a full prior data vintage is unavailable, so it cannot establish absence of every revision.

For cases, the newly visible 8 November endpoint adds 70 beyond the prior anchor; total growth from 7 to 14 November is 456. The prior +1 window, 9–15 November, currently contains 386 reports through Saturday. Its forecast was an incremental fraction of 0.118 [0.051, 0.235] of the earlier eventual cohort. These aggregate reports mix cohorts, and the Sunday endpoint is still absent; they cannot score that fraction or show how much of the earlier cohort filled in.

For deaths, the newly visible 8 November endpoint adds 31 beyond the prior anchor; total growth from 7 to 14 November is 245. The prior +1 window, 9–15 November, currently contains 214 reports through Saturday. Its forecast was an incremental fraction of 0.146 [0.068, 0.274] of the earlier eventual cohort. These aggregate reports mix cohorts, and the Sunday endpoint is still absent; they cannot score that fraction or show how much of the earlier cohort filled in.

There is no identified directional delay update from these additions. I retain the prior latent centers and uncertainty as an exchangeable weekly reporting regime, including its decision not to accumulate another arbitrary weekly shock. No forecast cells are copied: this run independently simulates the joint distribution with new fixed seeds. Week, anchor, evidence comparisons and count scales are updated. The longer death-tail sensitivity below is added to expose the prior’s unverified crossover in later catch-up. Repeated weeks without cohort linkage do not increase confidence.

Joint model and named judgments

U is the fraction of the eventual occurrence cohort missing at its Sunday. Hk is the conditional fraction arriving during week +k among those still missing at the start of that week. For each metric, independent standard normals Z0,…,Z4,D0,…,D4 generate correlated initial missingness and weekly arrival hazards:

```text
a = sqrt(5 * 0.15^2 + 0^2) = 0.3354101966
logit(U) = logit(u*) + headline_center_shift + s*Z0 + a*D0
logit(Hk) = logit(hk*) + hazard_center_shift
            + 0.50*(-0.50*Z0 + sqrt(1-0.50^2)*Zk) + a*Dk
R0 = U
Lk = R(k-1)*Hk
Rk = R(k-1)*(1-Hk), k=1,...,4
```

| Metric | u* | s | h1* | h2* | h3* | h4* |
| --- | --- | --- | --- | --- | --- | --- |
| cases | 0.285 | 0.553575 | 0.438596 | 0.34375 | 0.209524 | 0.120482 |
| deaths | 0.375 | 0.519173 | 0.413333 | 0.386364 | 0.348148 | 0.261364 |

The table is parsed from the mounted prior’s latent-parameter table, not its result table. Its values are unvalidated epidemiological judgments. Higher death missingness and a slightly lower first hazard allow retrospective attribution. Falling conditional hazards leave a persistent tail. They are not numerical estimates from the aggregate series or the web papers. The prior’s relatively high same-week completeness may be optimistic for symptom-onset cohorts. Death hazards after +1 exceed case hazards, causing a smaller death tail at +4; that crossover is unverified and should not be interpreted as measured faster death attribution.

Named parameters and computational choices are exactly:

```json
{
  "draws": 200000,
  "sensitivity_draws": 40000,
  "seeds": {
    "cases": 20261117,
    "deaths": 20261118
  },
  "hazard_logit_sd": 0.5,
  "shared_severity_loading": 0.5,
  "inherited_innovation_count": 5,
  "inherited_innovation_logit_sd": 0.15,
  "new_week_innovation_logit_sd": 0.0,
  "headline_center_shift": 0.0,
  "hazard_center_shift": 0.0,
  "slow_headline_odds_multiplier": 2.0,
  "slow_hazard_odds_multiplier": 0.5,
  "fast_headline_odds_multiplier": 0.5,
  "fast_hazard_odds_multiplier": 2.0,
  "death_tail_sensitivity": "cap death hazards +3,+4 at case hazard centers",
  "week_days": 7,
  "horizons": 4,
  "rounding_digits": 3,
  "quantile_method": "linear interpolation at (n-1)*p",
  "antithetic": true,
  "path_tolerance": 1e-12,
  "median_approximation_tolerance": 0.04,
  "count_context_assumption": "stable local eventual incidence and delay; six-day report flow times 7/6",
  "within_week_timing": "implicit occurrence-week-average probabilities",
  "cross_metric_dependence": "independent; no joint case/death inference",
  "uncertainty_target": "uncertainty in cohort probabilities; no finite-cohort sampling layer",
  "tail_extension": "repeat each positive H4 after +4; residual tends to zero"
}
```

Parameter rationale: zero center shifts and zero new-week shock reflect the lack of an identified delay change. The inherited five 0.15 logit-SD innovations preserve prior variance; they are not five newly observed shocks. Hazard SD 0.50 and severity loading 0.50 retain wide hazard uncertainty and assumed dependence: larger initial missingness tends to imply smaller subsequent arrival hazards. Metric independence avoids inventing a case/death joint relationship. The occurrence-week timing average is assumed, not estimated. The same positive H4 repeated after +4 ensures every remaining report eventually arrives, since `R4*(1−H4)^n → 0`; no schedule beyond +4 is claimed.

200,000 paths per metric use 100,000 independent ten-normal vectors paired with their negatives. These are uncertainty intervals for population probabilities under the stated scenarios, without finite-cohort binomial variation or empirical coverage guarantees. Quantiles use linear interpolation at `(n−1)p`, p=0.05,0.10,…,0.95. Central loX/hiX are percentiles 50−X/2 and 50+X/2; only final CSV values are rounded to three decimals.

The output mapping is `unreported_this_week = U`, `late_report_fraction(+k) = Lk`, and `still_unreported_fraction(+k) = Rk`. Every path obeys `U = L1+L2+L3+L4+R4` and `Rk = U−sum(L1,…,Lk)`. Because residuals decrease on every path, their quantiles also decrease. Marginal quantiles need not add; there is no independent editing or rescaling of quantiles.

Results: median [central 90% interval]

| Metric | Unreported 0 | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
| --- | --- | --- | --- | --- | --- | --- |
| cases | 0.285 [0.121, 0.536] | 0.118 [0.051, 0.236] | 0.051 [0.017, 0.122] | 0.020 [0.006, 0.056] | 0.009 [0.002, 0.027] | 0.066 [0.015, 0.201] |
| deaths | 0.375 [0.178, 0.624] | 0.146 [0.068, 0.273] | 0.078 [0.029, 0.171] | 0.042 [0.013, 0.105] | 0.020 [0.005, 0.058] | 0.058 [0.012, 0.179] |

| Metric | Still missing +1 | Still missing +2 | Still missing +3 | Still missing +4 | Initial missing recovered by +2 | By +4 |
| --- | --- | --- | --- | --- | --- | --- |
| cases | 0.155 | 0.099 | 0.076 | 0.066 | 0.644 | 0.763 |
| deaths | 0.214 | 0.127 | 0.080 | 0.058 | 0.652 | 0.843 |

Recovered shares are quantiles of `1−Rk/U` on joint paths, not ratios of marginal medians. The CSV includes all central 10% through 90% intervals.

Implied counts for context

Actual eventual cohort sizes N are unknown. Any scenario’s implied counts are `N×U`, `N×Lk` and `N×Rk`. Only for scale, assume stable local eventual occurrence incidence and reporting delay, so six days of mixed-cohort report flow times 7/6 approximates a weekly eventual occurrence cohort. This does not divide report flows by same-week completeness, which would incorrectly treat all incoming reports as belonging to this occurrence week.

Illustrative cases N = `386 × 7/6 = 450.333`, compared with 458 in the last complete reporting week. This scale is a judgment for context only, not an observed occurrence cohort or estimated number never reported.

Illustrative deaths N = `214 × 7/6 = 249.667`, compared with 228 in the last complete reporting week. This scale is a judgment for context only, not an observed occurrence cohort or estimated number never reported.

| Metric | Illustrative N | Initially missing | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cases | 450.333 | 128.3 | 53.2 | 22.8 | 8.8 | 3.9 | 29.7 |
| deaths | 249.667 | 93.6 | 36.5 | 19.4 | 10.4 | 4.9 | 14.4 |

Any interval endpoint scales by the same N. N uncertainty is omitted; a different cohort-size assumption rescales these illustrative counts but changes none of the CSV fractions. This is not a four-week count forecast.

Structural sensitivity checks, not weighted into the primary distribution

| Scenario | Metric | Unreported 0 [90%] | After +4 [90%] |
| --- | --- | --- | --- |
| faster_reporting | cases | 0.166 [0.064, 0.367] | 0.015 [0.002, 0.067] |
| faster_reporting | deaths | 0.231 [0.099, 0.452] | 0.011 [0.001, 0.053] |
| slower_reporting | cases | 0.444 [0.215, 0.699] | 0.194 [0.063, 0.408] |
| slower_reporting | deaths | 0.545 [0.304, 0.767] | 0.187 [0.062, 0.387] |
| persistent_death_tail | deaths | 0.375 [0.179, 0.622] | 0.085 [0.021, 0.233] |

Faster/slower scenarios halve/double initial-missingness odds and respectively double/halve conditional arrival odds. The persistent-death-tail scenario caps death +3/+4 hazard centers at the case centers, retaining all other parameters. Each uses 40,000 antithetic paths and the same metric seeds. These are alternative structural assumptions, not observed changes; the data cannot choose among them. Main uncertainties are the missing occurrence/report linkage, optimistic possible same-week completeness, time-varying delays, within-week timing, retrospective death attribution and the long-delay tail.

Validation

| Metric | Maximum path identity error | Maximum unrounded marginal-median discrepancy |
| --- | --- | --- |
| cases | 2.22e-16 | 0.021774 |
| deaths | 2.22e-16 | 0.032107 |

All primary and sensitivity paths passed conservation and [0,1] checks. Output checks enforce the exact header, 18 unique rows, metric/quantity/horizon mapping, dates and Sunday endpoints, three-decimal fractions, nested intervals, and residual-quantile monotonicity and bounds. Marginal-median discrepancies are reported rather than concealed; the predeclared approximate check allows 0.04 of a cohort, while path conservation tolerance is 1e−12. The standalone validation mode regenerates all 342 fraction cells and compares them exactly. No cohort backfill is empirically scored, and no never-reported fraction is estimated.
