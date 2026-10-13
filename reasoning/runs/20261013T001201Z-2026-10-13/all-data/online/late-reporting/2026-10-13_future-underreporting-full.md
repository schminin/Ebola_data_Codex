# DRC reporting-delay / backfill nowcast, issued 2026-10-13

This estimates reporting delays **conditional on eventual confirmed reporting**. It excludes never-reported cases and deaths. It is a judgment-based population delay distribution, not an empirically fitted posterior or a forecast of the next four weeks' total case/death reports.

- Frozen issue time: **2026-10-13T00:38:29Z**; forecast date: **2026-10-13**, taken from the runtime contract, not the machine clock.
- Current occurrence cohort: **October 5–11, 2026**, week ending **2026-10-11**. Cases use symptom-onset date; deaths use date of death, not the case-onset date.
- Anchor: **2026-10-10**, **8,978 cumulative confirmed cases** and **4,336 cumulative confirmed deaths**, both from `data/processed/DRC_numerical_data_daily.csv`.
- Reporting-week endpoints: horizon 0 **October 11**, +1 **October 18**, +2 **October 25**, +3 **November 1**, +4 **November 8**. These endpoints are also the horizon dates; `horizon_date` is not an extra CSV column.
- Deliverable: [2026-10-13_full.csv](../forecasts/future_underreporting/2026-10-13_full.csv).
- Reproducible computation: [code/2026-10-13_reporting_delay.py](code/2026-10-13_reporting_delay.py). Run `python reasoning/code/2026-10-13_reporting_delay.py` from the repository root. Python standard library only; 100,000 joint scenarios per metric, seeds 20261013 and 20261014. Reruns preserve existing output and select the next free `_vN` suffix, including checking whether that reasoning filename is already occupied.
- Full-precision quantiles, parameters, coherent central paths, sensitivity calculations, input/code/output SHA-256 hashes, Python version and validation results: [2026-10-13_reporting-delay-audit.json](2026-10-13_reporting-delay-audit.json).

## Evidence selection and provenance

Only frozen repository inputs supply current-outbreak case/death figures. Web browsing was limited to the statistical nowcasting paper below. Source URLs preserved inside repository summaries are cited as provenance, not as newly fetched current surveillance. All incorporated publications predate the issue time; a recorded October 13 access date in a frozen summary does not establish a precise access hour. Undated source material and material with ambiguous eligibility were not used as fresh evidence. Only population surveillance, reporting, access and public-response context was selected; operational biological and clinical content was excluded.

Record numbers below are **zero-based JSON array indices**. Aggregate summaries have newer histories than several dated run-manifest filenames, so the histories, rather than those filenames, determine recency.

1. **Numerical reference and metadata.** `data/processed/DRC_numerical_data_daily.csv` contains the authoritative series. The metadata file identifies the October 10 fallback from [INSP SitRep 149](https://insp.cd/sitrep-n149-mve-bdbv-10-10-2026/), as-of October 10, with publication recorded as October 11 in the summary histories. The upstream GitHub portion ends October 9 at 8,914 cases and 4,315 deaths; this is an earlier endpoint, not a competing October 10 anchor. Metadata's top-level July `checked_at` is stale relative to its dated contents and is not used to set the cutoff. The reference has blank confirmed case/death fields on October 7–8. Metadata records implausible parser values of 4 cases and 2 deaths, including an October 7 gap fallback and conflicts on October 4–6; the processed series retains 8,603/4,148, 8,665/4,178 and 8,728/4,205 on October 4–6. I retain those reference values and leave October 7–8 missing. They are not zero counts or a collapse in incidence. Metadata also documents source overrides on August 8 and August 25. `outdated_INSP_reports.csv` is a three-entry document-supersession log, not a vintage-specific occurrence-count table.
2. **Surveillance and access context.** `data/context-summaries/context_summary.json` histories extend through October 11. Record 18 reports follow-up of 82.0% on October 6, 80.0% October 7, 83.5% October 8, 83.1% October 9 and 81.0% October 10, below its stated 95% target. The final percentage covers reporting provinces only: Ituri and South Ubangi supplied no updated data. Record 28 separately documents missing Ituri alert updates on October 8 and 10; record 265 documents missing South Ubangi alert/follow-up updates on October 8–9. Record 134 reports 396/650 = 60.9% of expected community alerts in North Kivu on October 10. Record 252 reports Ituri community-engagement reporting completeness of 10/28 = 35.7% (reported as 36%) on October 8 and 11/28 = 39.3% on October 10. These are channel-specific indicators, **not** estimates of the fraction of eventual confirmed events already reported.
3. **Death and access-specific evidence.** Context record 240 explicitly identifies low and delayed community-death alerts in Bas-Uele for October 4, published October 5. Record 234 describes threats after community-death reporting and continuing attacks on response teams in Tshopo through October 7, published October 8. Records 286–287 describe attacks on surveillance personnel in Kabondo on October 6, published October 7. Record 267's Nizi suspension is dated September 28, published September 29; a continuing suspension is not assumed without an update. Record 273 notes confirmed Ituri deaths unallocated to health zones on October 2. Geographic reallocation of already national-reported deaths is **not national backfill**, so this last observation supports attribution uncertainty only.
4. **Counter-signals.** Context record 181 reports complete processing of received alerts on October 6, and 97.1% alert verification on October 9. Record 19 reports 95.0% completeness on October 10 in the point-of-entry/control table for Ituri, North Kivu and Tshopo. These condition on particular reporting channels and do not cover all unnotified events. They argue against sharply lengthening the routine delay. Improving follow-up in reporting provinces cannot establish national improvement when large reporting areas are absent.
5. **Other newest response summaries.** `data/spread-summaries/spread_summary.json`, record 82, identifies Dakwa as newly affected in the report for October 8, published October 9; record 79 updates Alimbongo through October 6. This is evidence of geographic reporting heterogeneity, not a numerical national-count adjustment. The spread summary's duplicated highlight versus dated-table issue in record 79 is not used to alter the reference series. The latest `data/npi-summaries/npi_summary.json` histories extend to October 11, including community communication activities; the latest `data/pharma-summaries/pharma_summary.json` histories also extend to October 11. Only safe high-level summary fields were screened. Neither supplies a usable occurrence-to-report distribution; no intervention efficacy, clinical detail or operational method enters the model.
6. **Frozen web-research summaries.** These were reviewed for context, not used as current national counts or as numerical delay measurements:
   - `acceptance_summary.json`, record 69: [Radio Okapi's Watalinga cooperation account](https://www.radiookapi.net/2026/10/09/actualite/sante/ebola-au-nord-kivu-leglise-anglicane-appelle-les-fideles-respecter-les), published October 9, accessed October 13 as recorded. It reports calls for cooperation without measuring a change in adherence.
   - `effectiveness_summary.json`, record 48: [Radio Okapi's Beni service-continuity account](https://www.radiookapi.net/2026/10/08/actualite/sante/aucun-centre-de-traitement-debola-na-ferme-ses-portes-beni), published October 8, recorded access October 13. The safe high-level finding is an attributed continuity claim without independent utilization or surveillance-delay estimates. No clinical content was used.
   - `other_findings_summary.json`, record 45: [Actualite.cd's Biakato response-access account](https://actualite.cd/index.php/2026/10/09/ituri-12-jeunes-arretes-biakato-apres-des-incidents-visant-la-riposte-contre-ebola), published October 9, recorded access October 13, describes alleged threats to responders; it is qualitative corroboration, not a measured reporting-delay effect.
   - `flexible_summary.json`, record 97: [published conditional six-month scenarios](https://www.mdpi.com/1999-4915/18/10/1104), published October 6, recorded access October 13, use an older cutoff and model cumulative outbreak trajectories, not the requested occurrence-week reporting delay. No scenario numbers are transferred. Records with undated publication or other-country information are not used to update this DRC estimate.
7. **Mobility.** Read `data/processed/README_bdbv2026_mobility_data.md` and inspected the 28 processed CSVs within `data/raw/bdbv2026_mobility_data/data/`. The IDP weekly data end December 22, 2025; the relocation products describe March/April 2026; the latest subscriber-presence products end June 8; road matrices are static, and the border-flow averaging window is unspecified. Missing/redacted cells are not zero. These files support heterogeneous accessibility only; none establishes October reporting speed or the sizes of the two delay streams. No numerical mobility-to-delay mapping is imposed.
8. **Statistical method context.** McGough et al., [*Nowcasting by Bayesian Smoothing*](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735), published April 6, 2020, accessed October 13, 2026. The paper motivates explicit reporting-delay distributions, right-truncation and propagation of uncertainty. This forecast does not implement NobBS, because the local occurrence-by-reporting-delay triangle is absent; neither the paper's disease-specific delays nor its fitted estimates are transferred.

## Numerical reporting signal and truncation

The supplied cumulative series is an as-of/report-date series, not an onset-date or death-date series. The cohort's observed denominator and onset-to-report/death-to-report gaps are unavailable. Source publication can follow the as-of date; no linked data measure that extra lag, and no deterministic publication-day correction is imposed.

| Report-date period | Confirmed case additions | Confirmed death additions |
|---|---:|---:|
| September 7–13 | 7,258 − 6,686 = 572 | 3,510 − 3,226 = 284 |
| September 14–20 | 7,733 − 7,258 = 475 | 3,732 − 3,510 = 222 |
| September 21–27 | 8,116 − 7,733 = 383 | 3,924 − 3,732 = 192 |
| September 28–October 4 | 8,603 − 8,116 = 487 | 4,148 − 3,924 = 224 |
| October 5–10, six calendar days | 8,978 − 8,603 = 375 | 4,336 − 4,148 = 188 |

The recent six-day mean report rates are 375/6 = **62.50 cases/day** and 188/6 = **31.33 deaths/day**. The previous complete week's rates were 487/7 = 69.57 and 224/7 = 32.00: changes of **−10.2%** and **−2.1%**. Comparing the same weekdays, September 28–October 3 added 428 cases and 190 deaths, so the latest Monday–Saturday changes are **−12.4%** and **−1.1%**. Neither comparison identifies changes in the occurrence cohort or in reporting delay.

The October 6→9 increase is 8,914−8,728 = **186 cases** and 4,315−4,205 = **110 deaths** across **three days**. These represent 49.6% and 58.5% of the six-day additions, but calling them an October 9 one-day dump would be incorrect. Their three-day average rates, 62.0 and 36.7, are not evidence of a dominant exceptional national backlog release. Other observed single-day increments on October 5, 6 and 10 are respectively 62, 63, 64 cases and 30, 27, 21 deaths. Batching inside the missing interval cannot be assessed.

Historically, July 22 added 2,905−2,536 = **369 cases** and 1,269−1,033 = **236 deaths**. July 20–26 added 3,262−2,423 = **839 cases** and 1,437−967 = **470 deaths**. Context record 17's WHO summary explicitly assigns **272/839 = 32.4%** of cases and **174/470 = 37.0%** of deaths that week to retrospective reconciliation. The national weekly sums agree with the reference. These old batch shares demonstrate a persistent-delay mechanism but are neither the latest week's missing fractions nor measured slow-stream weights. Their occurrence-date ages are not given. Record 17 also preserves older WHO latest-epi-week incompleteness flags and warnings through September 6; it does not supply a quantified October 11 completeness flag.

The anchor precedes the target Sunday by one day. This is a **data-availability gap**, not evidence that Sunday's reports were late; no extra 1/7 is added to the missing fraction. The model averages over all seven occurrence days. Blank October 7–8 values also are not zero-report days, and the six-day scale uses cumulative endpoints, so it does not omit their aggregate additions.

## Comparison with the mounted prior

Both `prior_forecasts/future_underreporting/2026-10-06_full.csv` and `_full_v2.csv` are mounted and are byte-identical. The corresponding [prior reasoning](2026-10-06_future-underreporting-full_v2.md) used an October 2 anchor of **8,442/4,080**, targeted the September 28–October 4 occurrence cohort, and reported missing-at-week-end medians of **0.662 cases** and **0.783 deaths**. Its incremental +1 medians were 0.325/0.285 and +1 residual medians 0.313/0.494.

The current reference retains the prior October 2 anchor and the prior reasoning's cited Sunday cumulative endpoints unchanged. It adds October 3–4 reports of **8,603−8,442 = 161 cases** and **4,148−4,080 = 68 deaths**, then **375/188** report additions over October 5–10, within the earlier cohort's +1 reporting week. October 11 itself is still unavailable. These are new report-date observations; they do not show how much the earlier occurrence cohort filled in. No linked occurrence/death dates or vintage-specific occurrence counts allow assignment of those additions to the prior cohort. Therefore prior coverage, calibration error and realized late-report fractions are **not scoreable** from this mount; none of the 375/188 is treated as observed prior-cohort backfill.

Learning from the comparison: October 3–4 added ordinary-sized reports, and the apparent later large increment is a multi-day gap. This offers no evidence for a dramatic routine-speed change. I keep the prior routine means and uncertainty parameters, while making a modest judgment increase in persistent-delay weights and means for the newer missing Ituri updates, continuing access constraints, geographic extension, and explicitly delayed death alerts. This is not a fitted correction to a prior forecast error. The new marginal headline medians are **0.671/0.791**, increases of 0.009/0.008 from the rounded prior; some small difference is Monte Carlo variation because the seed has changed.

## Joint reporting-delay model and named judgments

Conditional on eventual reporting, delay `D` is a mixture of two exponential distributions: routine reporting with mean `fast`, and persistent access/reconciliation delay with mean `slow` and share `w`. All delays are positive and finite; the survival probability tends to zero. There is no never-reported component. The death clock starts at death and does not include the prior illness duration.

| Named code parameter | Cases | Deaths | Basis / status |
|---|---:|---:|---|
| `routine_mean_days` | 5.5 | 9.0 | Retained prior judgments; current aggregate throughput and processing of reported alerts give no basis for a large shift. |
| Prior `slow_mean_days` | 23.0 | 32.0 | Prior scenario centers, not empirical delay estimates. |
| `slow_mean_days_increment` | +1.0 | +2.0 | Modest access/missing-update adjustment, larger for explicitly delayed death alerts. |
| Final `slow_mean_days` | 24.0 | 34.0 | Sum of prior center and named increment. |
| Prior `slow_weight` | 0.32 | 0.43 | Prior judgment informed by historical reconciliation and access heterogeneity. |
| `slow_weight_increment` | +0.02 | +0.03 | Modest composition shift; no completeness percentage is substituted for this parameter. |
| Final `slow_weight` | 0.34 | 0.46 | Sum of prior and increment. |
| `duration_log_sd` | 0.60 | 0.65 | Broad retained uncertainty in common speed; slower death attribution is more uncertain. |
| `slow_excess_log_sd` | 0.42 | 0.47 | Retained additional uncertainty in the persistent tail. |

The update sizes are explicit elicitation choices, not effects identified from the named indicators. Without a reporting triangle the data cannot choose these exact numbers. The uncertainty distribution and sensitivity analysis are essential to their interpretation.

Each scenario draws independent standard normals `z, zt, zw, zg` and calculates:

```text
c = exp(duration_log_sd*z)
fast = routine_mean_days*c
slow = fast + (slow_mean_days-routine_mean_days)*c*exp(slow_excess_log_sd*zt)
w = logistic(logit(slow_weight) + 0.65*z + 0.45*zw)
g = 0 + 0.35*zg
```

`WEIGHT_CONGESTION_LOGIT_LOADING=0.65` makes slow scenarios tend to have more persistent-delay reports. `WEIGHT_INDEPENDENT_LOGIT_SD=0.45` allows separate composition uncertainty. Both are unmeasured prior judgments retained rather than calibrated to aggregate report counts. `OCCURRENCE_WEEK_LOG_GROWTH_MEAN=0` and `...SD=0.35` represent a flat central occurrence week with uncertain slope; the central 90% start-to-end occurrence ratio is approximately 0.562–1.778. The report-date decline is not imposed on occurrence dates. These distributions describe uncertainty in population fractions, not finite-cohort multinomial sampling: the eventual cohort size is unknown.

Let occurrence age at week-end be `A` in `[0,7]`, with density proportional to `exp(-g*A/7)`. For a flat week this is uniform, and `A=0` represents events just before week-end. Let `J(x)=(1-exp(-x))/x`, with its continuous limit `J(0)=1`. Integrating over the week gives:

```text
S_k = (1-w)*exp(-7*k/fast)*J(7/fast+g)/J(g)
    + w*exp(-7*k/slow)*J(7/slow+g)/J(g), k=0,1,2,3,4

unreported_this_week = S_0
late_report_fraction(+k) = S_(k-1)-S_k
still_unreported_fraction(+k) = S_k
```

Thus **every scenario** satisfies `S_0 = sum(late_1..late_4) + S_4` and `S_k = S_0 − sum(late_1..late_k)`. Every fraction lies in `[0,1]`. `S_4` is the eventually reported share arriving after November 8, not never-reported events. The delay mechanism is held constant for this cohort across the horizons; future abrupt access changes are represented only indirectly by broad scenario uncertainty.

Coherent central-parameter PMFs `[on time, +1, +2, +3, +4, after +4]` are:

- Cases: `[0.331758, 0.343383, 0.131008, 0.062715, 0.037005, 0.094131]`.
- Deaths: `[0.208951, 0.280241, 0.156173, 0.094070, 0.061386, 0.199179]`.

These central paths balance and illustrate the model; **they are not the marginal medians**. The CSV uses linearly interpolated empirical quantiles (type 7) of the joint scenarios at probabilities 0.05, 0.10, …, 0.95. These map exactly to `lo90, lo80, …, lo10, median, hi10, …, hi90`. Fractions are rounded to three decimals only at serialization. The audit records every unrounded CSV quantile; no forecast value is typed into the code.

## Results and conditional count interpretation

| Metric | Missing at October 11, median (90% interval) | Incremental late medians +1 / +2 / +3 / +4 | Residual +2 | Residual +4 (90% interval) |
|---|---|---|---:|---|
| Cases | **0.671 (0.343–0.891)** | 0.320 / 0.122 / 0.062 / 0.037 | 0.196 | **0.095 (0.003–0.436)** |
| Deaths | **0.791 (0.473–0.942)** | 0.276 / 0.135 / 0.083 / 0.057 | 0.355 | **0.200 (0.011–0.619)** |

The joint-scenario median share of initially missing reports recovered by +1/+2/+4 is **0.510/0.705/0.857 for cases** and **0.354/0.550/0.746 for deaths**. These recovery ratios are calculated within each scenario before taking quantiles, not obtained by dividing marginal medians.

Absolute late-cohort counts are unidentifiable without the eventual occurrence-cohort denominator. For any assumed eventual cohort size `N`, counts on a scenario are `N*S_0`, `N*late_k` and `N*S_4`. For context only, the named `CONTEXT_SCALE_ASSUMPTION` treats partial report throughput as quasi-stationary, giving **375×7/6 = 437.5 case-equivalents** and **188×7/6 = 219.333 death-equivalents**. Those are illustrative scales, not estimated cohort sizes. They are **not divided by same-week completeness**, since the observed reports include earlier cohorts.

Multiplying those scales by the coherent central path gives:

| Illustrative metric | Missing initially | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
|---|---:|---:|---:|---:|---:|---:|
| Case-equivalents | 292.4 | 150.2 | 57.3 | 27.4 | 16.2 | 41.2 |
| Death-equivalents | 173.5 | 61.5 | 34.3 | 20.6 | 13.5 | 43.7 |

Each row balances before rounding. These conditional counts do not predict all reports arriving in those weeks. Trend, weekday variation and older backlog could materially invalidate the illustrative scale.

## Validation and limits

All **200,000 scenarios** passed fraction bounds, monotone survival and the accounting identities at all four horizons; the maximum identity error was **9.72×10⁻¹⁷**. The serialized CSV passed the exact requested header, 18 unique rows, correct combinations and Sunday dates, three-decimal formatting, `[0,1]` bounds, ascending quantile order, and non-increasing residuals at **every quantile level**, each no greater than the same quantile of initially unreported.

An additional check, [code/2026-10-13_validate_reporting_delay.py](code/2026-10-13_validate_reporting_delay.py), reproduced **all 342 fraction cells** exactly and verified input/code/CSV hashes. Independent midpoint integration over 2,800 occurrence-age bins checked the analytic survival formula at weekly log-growth values −0.7, 0 and +0.7; its maximum absolute difference was **8.03×10⁻⁹**, below the declared 10⁻⁷ numerical tolerance. Run `python reasoning/code/2026-10-13_validate_reporting_delay.py` to repeat these checks without creating another forecast version.

Marginal quantiles need not add. The unrounded +4 median accounting discrepancies are **0.03541 cases** and **0.03949 deaths**; rounded discrepancies are **0.035/0.040**, and earlier-horizon errors are smaller. The code predeclares a **0.05 absolute-fraction tolerance** for approximate median balance; exact identities hold on scenarios and central paths. No marginal quantile has been altered to force additivity.

Structural sensitivity (`SENSITIVITY_SPEED_FACTORS=0.5,1,2`) halves/doubles both central mean delays, holding central mixture weights and within-week slope fixed:

| Metric | Half means: missing / after +4 | Central: missing / after +4 | Double means: missing / after +4 |
|---|---|---|---|
| Cases | 0.497 / 0.025 | 0.668 / 0.094 | 0.805 / 0.215 |
| Deaths | 0.651 / 0.073 | 0.791 / 0.199 | 0.884 / 0.384 |

These are alternative coherent centers, not additional confidence limits. Keeping the entire prior central delay model would give 0.661/0.084 for cases and 0.782/0.179 for deaths, showing the modest size of the current judgment update.

The permitted evidence does **not** identify the latest onset-to-report or death-to-report distribution, the national October 11 missing fraction, the age of pending reports, a latest-week national backlog share, or the delay effect of capacity expansion. Increased confirmation/reporting capacity can both shorten recent delays and release older reports; available totals cannot separate those mechanisms from changing occurrence incidence. Missing fields also prevent measuring daily batching in October 7–9. Historical unallocated deaths are not automatically nationally unreported deaths. Mobility cannot supply October delay parameters, and no reporting triangle allows empirical prior scoring. Exponential components omit explicit weekday batching and may miss abrupt changes or a differently shaped long tail. The intervals therefore express broad, transparent scenario uncertainty; they are not validated frequentist coverage or a calibrated Bayesian posterior.
