# DRC reporting-delay / backfill nowcast, issued 2026-09-29

This estimates the fraction of the latest occurrence-week cohort that is eventually reported as confirmed but had not yet been reported by that week's end, and its subsequent reporting schedule. **Never-reported cases and deaths are excluded from every denominator and every tail.** This is a prior-informed scenario nowcast, not a fitted delay estimate or a four-week count forecast. The available aggregate surveillance series does not identify occurrence-to-report delays.

## Frame and deliverables

- Runtime forecast date: **2026-09-29**; shared information cutoff: **2026-09-29T08:48:40Z**, from `run-context.json`. `bundle-metadata.json` says the frozen counts-only bundle was available at that cutoff. No observation beyond the cutoff is used.
- Country: **DRC only**. Latest Sunday on or before the forecast date: **2026-09-27**. The cohort covers **21–27 September**, by symptom-onset date for cases and date of death for deaths, conditional on eventual confirmed reporting.
- Anchor: **2026-09-26**, with **8,067 cumulative confirmed cases and 3,901 cumulative confirmed deaths**, directly from `data/processed/DRC_numerical_data_daily.csv`. Both latest metric values occur on that date. The anchor is one calendar day before the cohort ends; no Sunday observation is manufactured.
- Reporting week-ends for +1 through +4: **2026-10-04, 2026-10-11, 2026-10-18, 2026-10-25**. For example, +1 reports arrive during 28 September–4 October and refer to the 21–27 September occurrence cohort.
- CSV: [2026-09-29_full.csv](../forecasts/future_underreporting/2026-09-29_full.csv).
- Reproducibility code: [build_validate_future_underreporting_2026-09-29.py](code/build_validate_future_underreporting_2026-09-29.py). Uses Python's standard library only. All output fractions are computed, with no forecast cells entered manually.
- Machine-readable evidence arithmetic, parameters, input/code/output hashes, sensitivity analyses, and validation: [2026-09-29_future-underreporting-audit.json](2026-09-29_future-underreporting-audit.json).

Run from repository root:

```sh
python3 reasoning/code/build_validate_future_underreporting_2026-09-29.py
python3 reasoning/code/build_validate_future_underreporting_2026-09-29.py --validate-only forecasts/future_underreporting/2026-09-29_full.csv
```

The first command regenerates the forecast into the next free `_vN` CSV/audit pair rather than overwriting an existing result; the second regenerates the joint distribution and checks every CSV cell without writing a new forecast. This Markdown documents this run. A changed-method rerun requires corresponding new reasoning, using the next free suffix. The script reserves versions against existing CSV, reasoning, and audit files.

## Sources and cutoff discipline

Current-outbreak numerical evidence is exclusively the frozen repository:

1. `data/processed/DRC_numerical_data_daily.csv`, latest observation 26 September 2026, read on 29 September. This is the reference for every outbreak count below. The audit records its SHA-256 and the pipeline source-commit identifier without running Git.
2. `data/processed/DRC_numerical_data_daily_metadata.json`, read on 29 September, for source reconciliation only. It identifies the latest retained source as [INSP sitrep 135, dated 26 September 2026](https://insp.cd/sitrep-n135-mve-bdbv-26-09-2026/), and the underlying [INRB-UMIE confirmed-case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed-death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv). These are provenance URLs recorded locally, **not fetched web inputs**. The metadata's top-level `checked_at` is stale (17 July) despite later observations; it cannot verify individual September publication times. Availability is therefore taken from the frozen runtime contract, not that stale field.
3. `data/processed/outdated_INSP_reports.csv`, read on 29 September, is an index of two superseded documents, not a numerical revision triangle. Its 22 September report was superseded on 25 September at 07:44:26Z, before the cutoff. Old and replacement numerical contents are not mounted, so the size and cohort allocation of that revision cannot be determined.
4. The newest mounted prior is [reasoning/2026-09-22_future-underreporting-full.md](2026-09-22_future-underreporting-full.md), together with `prior_forecasts/future_underreporting/2026-09-22_full.csv`, issued 22 September. Its DRC rows are used as weak judgmental prior inputs; its Uganda rows are excluded. The older files and prior code referenced within that Markdown are not mounted and were not assumed available.

Bounded web research supplied statistical-method context only, with no current-outbreak counts, delay parameter estimates, or operational biological/clinical material:

- McGough et al., **Nowcasting by Bayesian Smoothing: A flexible, generalizable model for real-time epidemic tracking**, published **6 April 2020**, [PLOS Computational Biology](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735), searched/accessed **29 September 2026**. Its population-surveillance summary and reporting-triangle description motivate joint delay distributions and uncertainty under changing delays. This run does not claim to implement or fit NobBS: the necessary occurrence-by-reporting-week observations are absent.
- Günther et al., **Nowcasting the COVID-19 pandemic in Bavaria**, **March 2021, volume 63, pages 490–502**, [Biometrical Journal](https://onlinelibrary.wiley.com/doi/10.1002/bimj.202000112), population-surveillance abstract/search excerpt accessed **29 September 2026**. It supports distinguishing onset from report dates and recognizing time-varying/weekday reporting effects. No numerical delay distribution from that different setting is transferred here. Both publications predate the information cutoff.

Only safe statistical and population-health summaries were used. The prior's separate WHO citation was not re-verified or treated as a new web input. No current qualitative access/security assessment was imported from the web.

## Reporting dynamics and identifiable limits

Complete Sunday-ended **report-date** increments, computed from the reference cumulative series, are:

| Week ending | Confirmed-case additions | Confirmed-death additions |
|---|---:|---:|
| 2026-08-16 | 640 | 367 |
| 2026-08-23 | 563 | 302 |
| 2026-08-30 | 516 | 270 |
| 2026-09-06 | 586 | 276 |
| 2026-09-13 | 572 | 284 |
| 2026-09-20 | 475 | 222 |

The last two complete weeks are explicitly `7,258 − 6,686 = 572` and `7,733 − 7,258 = 475` cases, and `3,510 − 3,226 = 284` and `3,732 − 3,510 = 222` deaths. These are reporting flows, not occurrence cohorts.

During 21–26 September, additions are **40, 47, 70, 56, 43, 78 cases** and **27, 20, 20, 34, 19, 49 deaths**. Thus the observed partial-week increments are `8,067 − 7,733 = 334` cases and `3,901 − 3,732 = 169` deaths across six days. Daily means are 55.67 and 28.17; the largest days are 1.40 and 1.74 times those means. A mechanical seven-day equivalent is `334 × 7/6 = 389.67` and `169 × 7/6 = 197.17`, respectively 82.0% and 88.8% of the preceding full week's notifications. Missing Sunday alone makes raw partial-week totals smaller; the rate comparison still suggests a slower reporting flow, but cannot distinguish lower occurrence, delayed notification, or changed ascertainment.

For historical batching context, 22 July added `2,905 − 2,536 = 369` cases and `1,269 − 1,033 = 236` deaths. These account for **44.0%** and **50.2%** of the week ending 26 July totals (`3,262 − 2,423 = 839`, `1,437 − 967 = 470`). This is a batching-compatible spike, not proof of a particular backlog size or delay. The latest six days show nothing comparably concentrated. Regular daily reporting does **not** establish rapid reporting of recent occurrences.

The following distinctions govern the model:

- **Availability gap:** the feed ends Saturday, one day before the target Sunday. This is not automatically an additional 1/7 of the occurrence cohort missing. The model predicts reporting status at Sunday even though Sunday's observation is unavailable.
- **Occurrence right-truncation:** no onset-date/date-of-death curve or completeness flag is retained, so its magnitude cannot be measured. The assumed same-week completeness comes from a weak prior, not from dividing recent report counts by older counts.
- **Delay shape:** weekly notification totals have no occurrence-to-report linkage. Fast +1/+2-week catch-up and a persistent +3/+4/beyond-four-week tail are assumptions compatible with, but not estimated from, the totals.
- **Retrospective death attribution:** deaths receive a separate delay distribution inherited from the prior; longer early backfill is a surveillance judgment, not a measured attribution lag. Death delay begins at death, not at case onset. No case-to-death interval is added.
- **Scale-up and access:** the counts-only inputs do not measure testing scale-up, reporting throughput, dated unresolved backlog, onset-to-report gaps, or insecurity-related delay. Their effects cannot be separately assessed. Other surveillance-stock columns are not treated as confirmed cohorts or delay denominators.

There are no negative cumulative steps in either retained confirmed series. There is a missing daily death field on 16 September, with 62 deaths reported across the 15–17 September interval; it is not filled with a zero. There are no missing metric fields during the latest six observed days.

Metadata records same-date source conflicts on 8 August: alternate totals 4,209 cases/1,916 deaths versus the reference 4,294/1,960, differences of 85/44. On 25 August an alternate death total is 2,755 versus reference 2,744, a difference of 11. The reference CSV is used throughout. These are source-reconciliation examples, not observed fill-in of a dated occurrence cohort.

## Comparison with the mounted previous forecast

The prior forecast concerned the week ending **20 September**, anchored on **19 September** at **7,672 cases and 3,699 deaths**. Those endpoint values agree with the current series. The now-available 20 September endpoint is **7,733/3,732**: additions of **61 cases and 33 deaths**. Consequently the previously partial report week of **414/189** becomes **475/222**. This is an extension to a previously unavailable reporting day, not demonstrated backfill of 14–20 September occurrences.

The next six report days add **334/169**, but those reports may concern many occurrence weeks. The current bundle still lacks the 27 September reporting endpoint and any occurrence-date decomposition. Hence the prior's DRC +1 late fractions of **0.125 cases and 0.155 deaths** cannot be scored for coverage or accuracy. In particular, neither the new Sunday additions nor all subsequent notifications are assigned to that prior cohort. There is no empirical evidence here that its headline fractions 0.285/0.375 were right or wrong.

Changes in this run are substantive but conservative: updated DRC-only frame and evidence; a reproducible **joint** random delay model; all 19 requested quantiles; wider headline uncertainty; explicit separation of publication gaps from reporting delay; and count context that does not assume all report-date additions are on-time cohort reports. No direction of change in the prior median delay is identifiable, so its headline centers are retained rather than nudged using declining totals. Its central delay shape is treated as an elicited prior, not a copied final forecast. The prior's marginal intervals do not establish a joint distribution; this run supplies one. Its description of the +4 tail as a possible bridge to permanent undercount is not retained: all this run's tail mass is eventually reported.

## Joint delay model and every judgmental parameter

Let `U` be the initially unreported fraction, and `H_k` the probability that an as-yet-unreported member of the cohort is reported in week +k. These are reporting-calendar hazards already averaged over an occurrence week; they are not individual biological parameters.

The script reads prior DRC headline medians `u*`, 90% endpoints `a,b`, and incremental late medians `l*_k` directly from the mounted CSV. It computes:

```text
s_prior = [logit(b) − logit(a)] / [2 Φ^−1(0.95)]
h*_k    = l*_k / [u* − sum(l*_j, j < k)]
logit(U)   = logit(u*) + 1.5 s_prior Z0
logit(H_k) = logit(h*_k) + 0.50[−0.50 Z0 + sqrt(1 − 0.50²) Zk]
```

`Z0,...,Z4` are independent standard normals before the displayed shared-severity construction. For each metric the model draws 100,000 normal vectors and their sign-reversed counterparts, yielding **200,000 paths**. Antithetic draws reduce Monte Carlo variation and retain the specified headline median. Cases use seed **20260929**, deaths **20260930**. No numerical case/death series likelihood is applied because incidence and reporting delays are not separately identifiable from these data.

| Code parameter / derived input | Value and basis |
|---|---|
| `headline_logit_center_shift` | 0: newer report totals do not identify a directional change in delay. |
| `weekly_hazard_logit_center_shift` | 0: no dated cohort evidence for a changed shape. |
| `headline_logit_sd_inflation` | 1.5: explicit uncertainty inflation over the earlier elicitation because neither it nor occurrence-date completeness can be validated. Judgment, not a fitted multiplier. |
| `hazard_logit_sd` | 0.50: moderate independent uncertainty in each catch-up hazard; its marginal 90% odds multiplier is about 0.44–2.28. Combined with wide uncertainty in U this permits substantial late-tail variation. Judgment, not measured throughput. |
| `shared_severity_loading` | 0.50: a cohort with more initially missing reports tends to have slower subsequent catch-up. This gives correlation −0.50 between standardized headline and each hazard logit, and +0.25 between different hazard logits. No empirical correlation estimate is available. |
| `cross_metric_dependence` | Independent marginal simulations; no joint case/death total or risk is inferred. |
| `beyond_four_weeks` | For mathematical completion only, repeat sampled H4 after +4. Since H4 is strictly positive, remaining mass tends to zero; no never-reported category. The CSV does not estimate a detailed post-+4 schedule. |
| `stationary_scale_days` | 7: convert six observed report days to a weekly flow solely for illustrative counts below. |
| `draws`, `seed`, quantiles | 200,000 paths per metric; seeds above; sorted-sample linear interpolation at index `(n−1)p`. Numerical reproducibility choices. |
| Precision/check tolerance | Three decimal places; maximum permitted median accounting discrepancy 0.025 of cohort. Exact path accounting is checked to 1e−12. This tolerance does not alter any sampled or reported value. |

Derived prior inputs are:

| Metric | u* | Prior 90% interval | s_prior | Current logit SD | h*1 | h*2 | h*3 | h*4 |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| Cases | 0.285 | 0.180–0.425 | 0.369050 | 0.553575 | 0.438596 | 0.343750 | 0.209524 | 0.120482 |
| Deaths | 0.375 | 0.250–0.510 | 0.346115 | 0.519173 | 0.413333 | 0.386364 | 0.348148 | 0.261364 |

For example the case hazards are `0.125/0.285`, `0.055/0.160`, `0.022/0.105`, and `0.010/0.083`. The zero-shock path reconstructs the prior central accounting, but the reported marginal quantiles come from the new joint ensemble. The higher death unreported fraction and its larger middle-week late fractions represent slower early retrospective attribution. The prior's case tail after four weeks was slightly greater than the death tail; that ordering is not forced to reverse without evidence, and the new tail intervals overlap widely.

For every path:

```text
R0 = U
Lk = R(k−1) Hk
Rk = R(k−1) (1−Hk), k=1,...,4
unreported_this_week (0)       = U
late_report_fraction (+k)      = Lk
still_unreported_fraction (+k)= Rk
U = L1 + L2 + L3 + L4 + R4
```

The reported quantiles are calculated from these pathwise quantities, rather than from independently assigned intervals. `loX`/`hiX` use probabilities `(50−X/2)/100` and `(50+X/2)/100`, for X=10,...,90. This construction guarantees cumulative residual quantiles decline with horizon. Intervals express uncertainty in cohort reporting fractions conditional on this prior model; they are not empirically calibrated coverage statements or a fitted Bayesian posterior. No finite-cohort multinomial noise is added because the cohort denominator is unidentified.

## Results, implied count context, and sensitivity

All entries below are fractions of the eventual confirmed cohort; brackets give the central 90% interval.

| Metric | Missing at week-end | Late +1 | Late +2 | Late +3 | Late +4 | Still missing after +4 |
|---|---|---|---|---|---|---|
| Cases | **0.285 [0.138, 0.499]** | 0.120 [0.064, 0.204] | 0.052 [0.022, 0.106] | 0.020 [0.007, 0.048] | 0.009 [0.003, 0.023] | 0.069 [0.017, 0.193] |
| Deaths | **0.375 [0.204, 0.584]** | 0.148 [0.085, 0.238] | 0.080 [0.037, 0.150] | 0.043 [0.016, 0.093] | 0.021 [0.007, 0.051] | 0.060 [0.015, 0.172] |

Median residuals after +1/+2/+3/+4 are **0.157/0.101/0.079/0.069** for cases and **0.216/0.130/0.083/0.060** for deaths. The median pathwise share of initially missing reports recovered by +2, `1−R2/U`, is **0.640 cases and 0.648 deaths**. Thus most catch-up occurs in the first two weeks, while a material and poorly known fraction arrives after four weeks.

The actual occurrence-cohort sizes are not identifiable. For any eventual cohort size N, the implied late counts are simply `N × Lk`, and initially missing count is `N × U`. For a **scale-only scenario**, assume locally stationary occurrence intensity and stable reporting, so expected report flow approximately equals eventual occurrence flow. Then set `N_cases = 334 × 7/6 = 389.67` and `N_deaths = 169 × 7/6 = 197.17`. These assumptions are questionable during the observed decline and are not used to fit fractions or presented as cohort-size forecasts.

Multiplying those fixed proxies by the **unrounded** simulated marginal medians yields:

| Metric | Illustrative initially missing | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
|---|---:|---:|---:|---:|---:|---:|
| Cases | 111.1 | 46.6 | 20.2 | 8.0 | 3.6 | 26.8 |
| Deaths | 73.9 | 29.2 | 15.8 | 8.6 | 4.1 | 11.9 |

These are conditional context, not observed counts or count-forecast deliverables. In particular, dividing report-week additions by assumed on-time completeness would wrongly treat older-cohort reports as current-cohort on-time reports. The script uses the flow proxy instead. The count medians need not add for the same reason fraction medians do not add.

The audit includes four sensitivity scenarios (40,000 antithetic paths each, same metric seeds): headline SD multiplier **1.0** versus **2.0**, and shared-severity loading **0** versus **0.8**. The primary choices are 1.5 and 0.5. With multiplier 2.0, the headline 90% ranges widen to approximately **0.105–0.575 cases** and **0.160–0.653 deaths**, keeping centers fixed. With loading 0 versus 0.8, the +4 90% upper tail changes from approximately **0.141 to 0.230 cases** and **0.121 to 0.214 deaths**. These are assumption checks, not independently validated alternatives; absent dated reporting triangles, numerical precision cannot remove this sensitivity.

## Validation and remaining uncertainty

The generated CSV has the exact requested header, **18 DRC rows**, the correct horizon/date combinations, fractions in [0,1] to three decimals, and all central 10% through 90% intervals in order. At every reported quantile, cumulative residuals are non-increasing and no greater than the initial missing fraction. Every sample path satisfies both accounting identities; maximum numerical errors are below **1.4e−16**. Regeneration reproduces all formatted cells.

Quantiles do not add. For the rounded medians, case late fractions plus terminal residual sum to **0.270** versus initial **0.285**, and death fractions sum to **0.352** versus initial **0.375**. The unrounded discrepancies are **0.01510** and **0.02217**; all intermediate median accounting discrepancies are below 0.025. These small absolute discrepancies are documented rather than repaired by changing quantiles. Pathwise accounting remains exact.

The dominant uncertainty is structural: no occurrence-date counts, revision triangle, known-date backlog, or measured reporting lag is supplied. Aggregate slowing cannot distinguish falling incidence, slower reports, or changing detection. The unknown Sunday endpoint and a documented superseded source add availability/reconciliation uncertainty but cannot be converted directly to cohort backfill. The assumed prior on-time completeness may be optimistic, especially when interpreted from onset, and remains unvalidated; the delay tail and death attribution schedule are similarly prior-sensitive. These limitations justify a transparent scenario distribution and wide intervals, not a claim of empirical calibration. Nothing in this output estimates people who will never be reported.
