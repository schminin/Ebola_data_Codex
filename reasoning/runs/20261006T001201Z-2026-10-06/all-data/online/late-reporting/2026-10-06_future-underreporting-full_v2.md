# DRC reporting-delay and backfill nowcast, 6 October 2026 (v2)

This is a nowcast of reporting delay among the **eventually confirmed and reported** occurrence-week cohort. Cases are indexed conceptually by symptom-onset week and deaths by date-of-death week. The after-four-week remainder is eventually reported later; it contains no never-reported events. This is not a four-week incidence forecast and not an estimate of overall under-ascertainment.

## Frame and deliverables

- Runtime forecast date: **2026-10-06**. Frozen information cutoff: **2026-10-06T14:39:38Z**.
- Country: **DRC only**.
- Current occurrence week: **2026-09-28 through 2026-10-04**, ending on the latest Sunday on or before the forecast date.
- Anchor date: **2026-10-02**. The latest cumulative confirmed anchors in the reference series are **8,442 cases and 4,080 deaths**.
- Horizon week endings: 0 = **October 4**; +1 = **October 11**; +2 = **October 18**; +3 = **October 25**; +4 = **November 1**, all 2026.
- Deliverable: [2026-10-06_full_v2.csv](../forecasts/future_underreporting/2026-10-06_full_v2.csv).
- Reproducible builder and embedded checks: [reasoning/code/2026-10-06_reporting_delay.py](code/2026-10-06_reporting_delay.py).
- Full-precision quantiles, parameters, hashes, central paths, contextual counts, sensitivity results and validation record: [2026-10-06_reporting-delay-audit_v2.json](2026-10-06_reporting-delay-audit_v2.json).

The `v2` suffix is required because the builder was rerun after adding the marginal-median and sensitivity checks. The model draws and CSV values are unchanged from the first run. Run `python reasoning/code/2026-10-06_reporting_delay.py` from the repository root. The script uses only the Python standard library, fixed seeds 20261006/20261007, and 100,000 joint scenarios per metric; another run preserves existing results and selects the next free suffix.

## Evidence and provenance

All current-outbreak counts and arithmetic come from repository files. No web current-outbreak count was used.

1. **Reference series.** `data/processed/DRC_numerical_data_daily.csv` ends on October 2 at 8,442 confirmed cases and 4,080 confirmed deaths. Its metadata, `data/processed/DRC_numerical_data_daily_metadata.json`, identifies the corresponding in-repository upstream series and records October 2 as the latest date for both metrics. The metadata also records an October 1 parser conflict: the reference series retained 8,376 cases and 4,042 deaths from the GitHub series rather than clearly malformed parser values of 4 and 2. The task designates the processed series as authoritative, so those retained values are used. The upstream URLs in the metadata are provenance only and were not queried for figures.
2. **Latest qualitative summaries.** The aggregate context and spread summaries include report histories through October 3, despite some run-manifest filenames being dated September 28. In `data/context-summaries/context_summary.json`, record 17 documents ongoing provisional figures, reconciliation and missing fields; record 18 reports national contact follow-up at 73.1% on October 2, down from 81.3% on October 1 and below the stated 95% target. Record 134 reports incomplete community-alert notification in North Kivu, including 39.4% of the expected level on October 1 and 71.7% on October 2. Record 150 documents continued incomplete reporting in Haut-Uele, record 252 documents low community-engagement reporting completeness in Ituri, record 267 says response activities in Nizi were suspended because of insecurity on September 28, and record 273 says some October 2 confirmed deaths in Ituri were still unallocated to a health zone. Counter-signals are record 28's 96.7% completeness in one Ituri reporting channel on October 1 and record 156's recovery to 100% completeness in one Tshopo channel on September 29 after 44.4% the day before. These are not national confirmation-completeness estimates and are used only to shape judgment.
3. **Geographic and response summaries.** `data/spread-summaries/spread_summary.json` record 79 identifies Alimbongo as newly affected in the report for October 2. This indicates continuing geographic dispersion, not a quantitative delay. The latest entries in `data/npi-summaries/npi_summary.json` and `data/pharma-summaries/pharma_summary.json` were inspected; they provide no occurrence-to-report distribution and contribute no model parameter. Only high-level surveillance/access findings were used; operational biological and clinical material was excluded.
4. **Repository web-research summaries.** `data/web_research/acceptance_summary.json` record 53 preserves a [September 24 account of improving community access in North Kivu](https://mfumunkentomagazine.com/2026/09/24/nord-kivu-la-riposte-contre-ebola-montre-des-signes-damelioration-malgre-des-defis-persistants/), accessed September 29; this is a qualitative counter-signal. `effectiveness_summary.json` record 30 preserves an [AP surveillance account published August 15](https://apnews.com/article/congo-ebola-contact-tracing-surveillance-workers-57c20999e2acfb4e8e3ea576078d063d), accessed August 18, describing population-level staffing, mobility, road and security constraints; it does not separate their effects. `other_findings_summary.json` record 11 preserves a [July 30 backlog account](https://www.aljazeera.com/news/2026/7/30/congos-ebola-death-toll-passes-1500-as-it-struggles-to-halt-spread), accessed August 4. `flexible_summary.json` records an [external outbreak-size model archived October 1](https://zenodo.org/records/23073843), accessed October 6, and an [open-source nowcast validation preprint published September 8](https://www.medrxiv.org/content/10.64898/2026.09.05.26362336v1), accessed September 15. Neither supplies a usable local reporting triangle here; the outbreak-size model also includes unreported infections and therefore has the wrong denominator. No numerical estimate from these sources enters this forecast.
5. **Mobility.** `data/processed/README_bdbv2026_mobility_data.md` and the listed processed mobility inputs under `data/raw/bdbv2026_mobility_data/` were reviewed. The IDP series ends in December 2025; the relocation and subscriber-day products describe April-June 2026; road impedance is static; and the border series has no stated averaging dates. None measures September-October reporting delays, so no mobility-to-delay conversion is made and missing cells are not treated as zero.
6. **Methods context.** McGough et al., [*Nowcasting by Bayesian Smoothing*](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735), published April 6, 2020 and accessed October 6, 2026, motivates separating occurrence and reporting dates, treating the latest occurrence periods as right-truncated, using a joint delay distribution, and carrying delay uncertainty through the nowcast. Its disease-specific delay values are not transferred.

Every incorporated publication predates the issue time. Repository access dates are reported as recorded in the frozen summaries. Sources without a dated publication before the cutoff were not treated as fresh evidence.

## Numerical reporting signal

The processed series is by **report date**, not by symptom onset or date of death, and it contains no vintage-specific revision triangle. Weekly cumulative differences are:

| Report-date period | Cases | Deaths |
|---|---:|---:|
| Aug 24-30 | 6,100 - 5,584 = **516** | 2,950 - 2,680 = **270** |
| Aug 31-Sep 6 | 6,686 - 6,100 = **586** | 3,226 - 2,950 = **276** |
| Sep 7-13 | 7,258 - 6,686 = **572** | 3,510 - 3,226 = **284** |
| Sep 14-20 | 7,733 - 7,258 = **475** | 3,732 - 3,510 = **222** |
| Sep 21-27 | 8,116 - 7,733 = **383** | 3,924 - 3,732 = **192** |
| Sep 28-Oct 2, five observed days | 8,442 - 8,116 = **326** | 4,080 - 3,924 = **156** |

The current five-day rates are `326/5 = 65.2` cases/day and `156/5 = 31.2` deaths/day, respectively 19.2% and 13.8% above the preceding complete report week's 54.71 and 27.43 per day. Against the same weekdays, September 21-25 added 256 cases and 120 deaths, so the current Monday-Friday additions are 27.3% and 30.0% higher. This could reflect changing occurrence, faster reporting, or backlog clearance; report-date totals alone cannot distinguish them.

October 2 added 66 cases and 38 deaths, 20.2% and 24.4% of the five-day totals. That is not a dominant one-day dump. For comparison, the clear July 22 batch added 369 cases and 236 deaths in one day; the repository context summary reports that 272 of the 839 cases and 174 of the 470 deaths added over July 20-26 arose through retrospective reconciliation (32.4% and 37.0%). The age distribution of those retrospective reports is unknown, so those percentages are evidence of a slow stream, not direct estimates of the current delay PMF.

The anchor is Friday while the target week ends Sunday. The absence of October 3-4 report-date observations is a two-day data-availability gap, not proof that all reports on those days are late. No extra `2/7` missing fraction is added; the model instead averages delay survival over occurrences throughout all seven days.

## Prior forecast comparison

The mounted prior is `prior_forecasts/future_underreporting/2026-09-29_full.csv`, with `reasoning/2026-09-29_future-underreporting-full.md`. It targeted the September 21-27 occurrence cohort, used a September 26 anchor of 8,067 cases and 3,901 deaths, and gave missing-at-week-end medians of 0.633 for cases and 0.754 for deaths.

The current reference series leaves the September 26 anchors unchanged. It now shows 49 case reports and 23 death reports on Sunday September 27, followed by 326 and 156 report-date additions from September 28 through October 2. These totals pool reports from multiple occurrence cohorts. Because neither the old nor current mount contains linked occurrence and report dates or successive vintages of occurrence-week counts, none of those additions can be assigned to the prior cohort. The prior `unreported_this_week` and `late_report_fraction` values therefore cannot be scored or calibrated from this mount; the only defensible learning is that Sunday did not contain an exceptional report-date dump and that a reporting triangle remains essential.

Relative to the prior, this run lengthens the judgmental central means modestly and raises the slow-stream shares: cases move from 5/21 days and 0.30 to **5.5/23 days and 0.32**; deaths move from 8/28 days and 0.40 to **9/32 days and 0.43**. This reflects the new deterioration in national follow-up, incomplete provincial channels, the Nizi suspension, continuing death allocation, and geographic expansion. The changes are deliberately modest because improving access and individual high-completeness channels are counter-signals, and none measures national confirmation delay. The resulting headline medians rise by 0.029 for both metrics. This is a judgment update, not empirical calibration.

## Delay model and named judgments

For each metric, the eventual report delay `D` is a two-component exponential mixture: a routine stream with mean `routine_mean_days` and a persistent-delay stream with mean `slow_mean_days` and mixture share `slow_weight`. It is a population reporting model, not a biological or clinical process.

| Code parameter | Cases | Deaths | Interpretation |
|---|---:|---:|---|
| `routine_mean_days` | 5.5 | 9.0 | Central routine reporting delay; longer for retrospective death attribution. |
| `slow_mean_days` | 23.0 | 32.0 | Central delay in the persistent access/reconciliation stream. |
| `slow_weight` | 0.32 | 0.43 | Eventually reported share in that persistent stream. |
| `duration_log_sd` | 0.60 | 0.65 | Scenario uncertainty in common reporting speed. |
| `slow_excess_log_sd` | 0.42 | 0.47 | Additional uncertainty in how much longer the slow stream takes. |

For each scenario, independent standard normals `z`, `zt`, `zw`, and `zg` generate:

```text
c = exp(duration_log_sd * z)
fast = routine_mean_days * c
slow = fast + (slow_mean_days - routine_mean_days) * c * exp(slow_excess_log_sd * zt)
w = logistic(logit(slow_weight) + 0.65*z + 0.45*zw)
g = 0 + 0.35*zg
```

`WEIGHT_CONGESTION_LOGIT_LOADING=0.65` makes slower scenarios more likely to have a larger persistent-delay share. `WEIGHT_INDEPENDENT_LOGIT_SD=0.45` allows composition uncertainty not explained by speed. `OCCURRENCE_WEEK_LOG_GROWTH_MEAN=0` centers on a flat event week; `...SD=0.35` allows an approximately 0.56-1.78 fold start-to-end occurrence change over its central 90% range without copying the report-date trend into occurrence dates. All are explicit uncertainty judgments, not fitted coefficients.

Let `A` be an event's age in days at the end of the occurrence week, from 0 to 7, with density proportional to `exp(-g*A/7)`. Define `J(x)=(1-exp(-x))/x`, with `J(0)=1`. For reporting horizon `k`:

```text
S_k = (1-w)*exp(-7*k/fast)*J(7/fast+g)/J(g)
    + w*exp(-7*k/slow)*J(7/slow+g)/J(g)

unreported_this_week = S_0
late_report_fraction(+k) = S_(k-1) - S_k
still_unreported_fraction(+k) = S_k
```

Thus every path satisfies `S_0 = late_1 + late_2 + late_3 + late_4 + S_4` exactly, and `S_k` is non-increasing. Both mixture components have finite positive means, so the after-+4 remainder eventually tends to zero; there is no never-reported mass.

The coherent central-parameter PMFs `[on time, +1, +2, +3, +4, after +4]` are:

- Cases: `[0.339460, 0.349315, 0.130954, 0.061107, 0.035135, 0.084030]`.
- Deaths: `[0.217618, 0.290039, 0.159363, 0.094196, 0.060135, 0.178649]`.

These central paths illustrate the accounting but are not the marginal CSV medians. The script takes linearly interpolated empirical quantiles at 0.05, 0.10, ..., 0.95 across the joint scenarios. These map to `lo90`, `lo80`, ..., `median`, ..., `hi90`; values are then rounded to three decimals.

## Results and contextual count scale

| Metric | Unreported at week-end, median (90% interval) | Incremental late medians +1 / +2 / +3 / +4 | Still unreported +2 | Still unreported +4 |
|---|---|---|---:|---:|
| Cases | **0.662 (0.335-0.887)** | 0.325 / 0.123 / 0.060 / 0.035 | 0.181 | 0.084 |
| Deaths | **0.783 (0.464-0.939)** | 0.285 / 0.138 / 0.084 / 0.056 | 0.335 | 0.181 |

On the underlying joint paths, the median fraction of the initially missing reports recovered by +2 is **0.724 for cases** and **0.572 for deaths**. Death backfill is slower and retains the wider tail. The +4 residual 90% intervals are 0.002-0.416 for cases and 0.009-0.599 for deaths.

No eventual occurrence-cohort denominator is observed. For scale only, the named `context_scale_assumption` treats the current partial report throughput as quasi-stationary: `326*7/5 = 456.4` case-equivalents and `156*7/5 = 218.4` death-equivalents. This is not an estimated cohort size; it may be biased by incidence trends, weekday effects, and backlog. In particular, it is not divided by the modeled same-week reporting probability because the 326/156 reports include earlier cohorts.

Multiplying that illustrative scale by the coherent central path gives:

| Metric | Missing initially | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
|---|---:|---:|---:|---:|---:|---:|
| Case-equivalents | **301.5** | 159.4 | 59.8 | 27.9 | 16.0 | 38.4 |
| Death-equivalents | **170.9** | 63.3 | 34.8 | 20.6 | 13.1 | 39.0 |

Each row balances before rounding. These counts provide intuition only and do not forecast all reports over the next four weeks.

## Validation, sensitivity and limitations

All 200,000 paths satisfy bounds, monotone survival, and both accounting identities; the maximum absolute path identity error is `9.72e-17`. The serialized CSV has the exact requested header, 18 distinct rows, correct metric/quantity/horizon combinations, Sunday horizon dates, three-decimal fractions, ordered quantiles, and non-increasing `still_unreported_fraction` at every quantile level, always no larger than `unreported_this_week`.

Marginal quantiles need not add. At +4, the full-precision median identity discrepancy is 0.03579 for cases and 0.03802 for deaths; at earlier horizons it is no larger. The code predeclares and enforces a 0.05 tolerance. Exact balance holds on every underlying scenario and the central paths.

Halving or doubling both central delay means gives a structural sensitivity range. For cases, missing at week-end changes from 0.661 centrally to 0.486/0.800, while the after-+4 share changes from 0.084 to 0.021/0.201. For deaths, the corresponding changes are 0.782 to 0.637/0.880 and 0.179 to 0.061/0.363. These are alternative centers, not confidence limits.

The permitted evidence does **not** identify a current onset-to-report or death-to-report distribution, the age profile of pending reports, a quantitative latest-week completeness flag, the share of current additions due to backlog, national effects of changing reporting capacity, or geographic weights for each delay stream. It also cannot separate falling/rising occurrence, faster/slower reporting, and retrospective reconciliation in the report-date series. Day-of-week batching and future access changes are omitted. Consequently, the model is an explicit judgment distribution with broad uncertainty, not a fitted posterior or calibrated interval. Linked occurrence/death dates, report dates, and successive data vintages would be required for empirical delay estimation.
