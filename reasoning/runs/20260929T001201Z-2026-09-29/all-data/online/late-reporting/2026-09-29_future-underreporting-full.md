# DRC reporting-delay and backfill nowcast, 29 September 2026

This estimates fractions of the **eventually confirmed and reported** occurrence-week cohort. Cases are indexed by symptom onset; deaths by date of death. Every modeled report eventually arrives. The after-four-week remainder contains **no never-reported events**, and the results are not a four-week incidence forecast. This is a judgment-based probabilistic delay scenario model, not an empirically identified delay estimate or a calibrated posterior.

## Frame and deliverables

- Runtime forecast date: **2026-09-29**. Information cutoff: **2026-09-29T08:48:40Z**.
- Country: **DRC only**.
- Current occurrence week: **2026-09-21 through 2026-09-27**, inclusive. The latest Sunday on or before the forecast date is **2026-09-27**.
- Anchor date: **2026-09-26**. Latest cumulative confirmed anchors: **8,067 cases and 3,901 deaths**, both observed on that date in `data/processed/DRC_numerical_data_daily.csv`.
- Horizon week endings: 0 = **September 27**; +1 = **October 4**; +2 = **October 11**; +3 = **October 18**; +4 = **October 25**, all 2026.
- CSV: [2026-09-29_full.csv](../forecasts/future_underreporting/2026-09-29_full.csv).
- Reproducible builder and embedded validations: [reasoning/code/2026-09-29_reporting_delay.py](code/2026-09-29_reporting_delay.py).
- Full-precision quantiles, parameters, input/output hashes, central scenarios, count scaling, sensitivity results and validation findings: [2026-09-29_reporting-delay-audit.json](2026-09-29_reporting-delay-audit.json).

Run `python reasoning/code/2026-09-29_reporting_delay.py` from the repository root. It uses only the Python standard library, seed `20260929`, and 100,000 scenarios per metric. Reruns preserve existing files and choose the next free `_vN` suffix for the CSV and audit. The existing reasoning file is also checked when choosing the suffix. No output existed for today's date before this run.

## Evidence, provenance and cutoff

All current-outbreak counts used in numerical calculations come from the processed DRC reference series. Repository summary observations are used as qualitative context, not substituted counts. The following inventory was searched for the latest entries; source dates, rather than a directory's modification time, govern eligibility.

1. **Numerical series and metadata.** `data/processed/DRC_numerical_data_daily.csv` ends September 26. `data/processed/DRC_numerical_data_daily_metadata.json` identifies [INSP situation report 135](https://insp.cd/sitrep-n135-mve-bdbv-26-09-2026/) and its [source document](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_135_26_09_2026.pdf), observation date September 26, publication September 27 as recorded in the summary report histories. These URLs are repository provenance; the documents were not opened. The metadata's July `checked_at` predates some of its September contents and is not treated as proof of publication timing. The frozen runtime contract and dated report histories establish the information frame.
2. **Context, NPI and spread summaries.** The aggregate files under `data/context-summaries/`, `data/npi-summaries/` and `data/spread-summaries/` include the September 25–26 INSP observations screened September 28, later than the September 26 run manifests. In `context_summary.json`, zero-based records 96, 134, 150, 156 and 181 document continuing community resistance, delayed alerts, late or missing provincial reporting, and contact-follow-up gaps. NPI record 3 records reduced contact-follow-up coverage on September 26. Tshopo reporting recovered in one surveillance channel on September 24, but that is not a national confirmation-completeness measure. Context record 141, from the WHO report dated September 20, describes continued community death attribution concerns despite improvement. Only these population reporting/access findings were used; the coverage percentages are not equated to the fraction of eventually reported events missing.
3. **Spread and pharma freshness.** `spread_summary.json` record 78 retains Dungu's first-case date of September 18, a qualitative geographic-expansion signal, not a count input. The latest spread and pharma run manifests are dated September 28 and cover INSP reports published September 26–27. Pharma source-history metadata was inspected; its intervention content supplies no usable occurrence-to-report delay distribution and is excluded from the model. Operational biological and clinical material was not used or reproduced.
4. **Acceptance and effectiveness.** In `data/web_research/acceptance_summary.json`, record 53 preserves a [September 24 North Kivu access account](https://mfumunkentomagazine.com/2026/09/24/nord-kivu-la-riposte-contre-ebola-montre-des-signes-damelioration-malgre-des-defis-persistants/), accessed by the repository pipeline September 29: the response manager described improving community access. This is a qualitative counter-signal, not measured delay shortening. `effectiveness_summary.json` records 30 and 31 preserve [AP's August 15 Nizi surveillance account](https://apnews.com/article/congo-ebola-contact-tracing-surveillance-workers-57c20999e2acfb4e8e3ea576078d063d), repository access August 18, describing staffing, mobility, road and security constraints. Record 44 preserves an [Aru community-engagement account dated September 25](https://visiondarunews.com/riposte-contre-ebola-aru-partage-son-modele-avec-des-experts-dafrique-de-lest-et-du-sud/), accessed September 29. These are repository summaries, not independently verified causal effects. National downtrend claims and mixed provincial trends in record 42 do not identify delay shortening.
5. **Other findings and forecasting context.** `data/web_research/other_findings_summary.json`, record 11, preserves a [July 30 reporting-backlog account](https://www.aljazeera.com/news/2026/7/30/congos-ebola-death-toll-passes-1500-as-it-struggles-to-halt-spread), accessed August 4. It supports interpreting the July jump as containing backfill; no news count enters the calculation. Records 8 and 27 flag differing as-of dates or denominators in public reporting, so the processed series remains authoritative. `flexible_summary.json` includes an [open-source nowcast validation](https://www.medrxiv.org/content/10.64898/2026.09.05.26362336v1), publication September 8, repository access September 15, and an [outbreak-size analysis](https://epiforecasts.io/BVDOutbreakSize/stable/analysis), publication date unspecified, repository access September 15. They were considered only as background via the supplied summaries: neither provides a usable linked delay sample here, and outbreak-size estimates including never-reported events have the wrong denominator. Their numerical estimates were not imported, and the live pages were not queried.
6. **Mobility.** Read `data/processed/README_bdbv2026_mobility_data.md` (reviewed September 1), listed all mirrored mobility files, and inspected CSV dimensions, missingness and dates for the weekly IDP, April Flowminder, June North Kivu subscriber-day, OSRM and border-flow files under `data/raw/bdbv2026_mobility_data/data/`. IDP observations end December 22, 2025; the movement/cohort inputs describe April–June 2026, while road impedance is static. The April matrix has 57,339 missing cells and road-time data have 2,070 missing cells. None measures September reporting delay. No flow-to-delay conversion, missing-as-zero imputation or country spillover component is used.
7. **Bounded external methods research.** A web search and the primary paper [McGough et al., *Nowcasting by Bayesian Smoothing*](https://doi.org/10.1371/journal.pcbi.1007735), published **April 6, 2020**, accessed **September 29, 2026**, support separating occurrence and reporting dates, representing delay probabilistically, and retaining uncertainty when delays change. This is methodological motivation only: neither its disease-specific data nor its numerical delay estimates were transferred. Search results for undated package documentation were not used as time-specific evidence. No current-outbreak figures were obtained from the web.

All incorporated source publications precede the shared issue time. September 29 access dates for repository web research are taken from the frozen inputs; no access-time inference is used to admit a later publication. Report histories with missing dates were not treated as proof of recency. Relevant dated histories and the frozen input set were used instead.

## Numerical evidence and what it cannot identify

The processed series contains cumulative **report-date** values, not a reporting triangle linking occurrence dates with report dates. The latest week has six observed days, September 21–26; there is no Sunday observation. That absence is a data-availability gap, not evidence that all Sunday reports were delayed. The target remains completeness at the end of Sunday, and the model integrates occurrences across the full seven-day week. No extra `1/7` missing fraction is added.

| Report-date period | Cases: cumulative difference | Deaths: cumulative difference |
|---|---:|---:|
| August 24–30 | 6,100 − 5,584 = 516 | 2,950 − 2,680 = 270 |
| August 31–September 6 | 6,686 − 6,100 = 586 | 3,226 − 2,950 = 276 |
| September 7–13 | 7,258 − 6,686 = 572 | 3,510 − 3,226 = 284 |
| September 14–20 | 7,733 − 7,258 = 475 | 3,732 − 3,510 = 222 |
| September 21–26, six days | 8,067 − 7,733 = **334** | 3,901 − 3,732 = **169** |

The current six-day rates are `334/6 = 55.67` cases/day and `169/6 = 28.17` deaths/day, versus `475/7 = 67.86` and `222/7 = 31.71` in the preceding complete report-date week: declines of 18.0% and 11.2%. Comparing identical weekdays, September 14–19 had `7,672−7,258 = 414` cases and `3,699−3,510 = 189` deaths; the current six-day additions are down 19.3% and 10.6%. Cumulative differences bypass the missing September 16 death value without imputing its daily value.

Daily additions on September 21–26 are cases `[40,47,70,56,43,78]` and deaths `[27,20,20,34,19,49]`. The September 26 additions comprise `78/334 = 23.4%` and `49/169 = 29.0%` of the six-day totals. These could contain batching, but no age-of-report information identifies a recent backlog dump. There is no basis for calling the whole final-day increase retrospective.

The stronger historical batching signal is July 22: `2,905−2,536 = 369` cases and `1,269−1,033 = 236` deaths. The full July 20–26 report-date increments were `3,262−2,423 = 839` and `1,437−967 = 470`; that single day contributed 44.0% and 50.2%. The repository's July backlog account supports a reporting interpretation, but the actual fraction of those additions from older occurrence weeks remains unknown.

Metadata documents source reconciliation, not a longitudinal revision triangle: on August 8 the processed series uses 4,294 cases/1,960 deaths instead of alternative feed values 4,209/1,916; on August 25 it uses 2,744 deaths instead of 2,755. These are retained reference-series resolutions. No independent prior vintage is mounted that would establish when earlier occurrence-week counts changed. The series alone cannot separate falling incidence, surveillance loss, better timeliness or clearance of older backlog.

There is no usable current linked onset-to-report or death-to-report distribution, no explicit latest-week completeness flag in the numerical CSV, no measured age profile of pending reports, and no safe separated quantitative evidence identifying the net effect of recent confirmation-capacity scale-up on reporting delay. Faster processing and surfacing older backlog can coexist. These missing signals are the reason for wide scenario uncertainty and for not fitting delay parameters to the national report-date decline.

## Model, named judgments and calculations

For each metric, a report's delay `D` follows a two-component exponential mixture, conditional on eventual reporting. This is a parsimonious population reporting model with one faster stream and one persistent-delay stream; it does not represent a biological waiting time or a sequence of clinical procedures.

| Code parameter | Cases | Deaths | Basis and limitation |
|---|---:|---:|---|
| `routine_mean_days` | 5 | 8 | Several-day routine reporting; longer retrospective death attribution. Expert judgment, not a measured local mean. |
| `slow_mean_days` | 21 | 28 | Persistent multiweek access and reconciliation delays; historical batching and recent reporting gaps. Expert judgment. |
| `slow_weight` | 0.30 | 0.40 | Substantial slower stream, larger for death attribution; not a community-death percentage or underreporting rate. |
| `duration_log_sd` | 0.60 | 0.65 | Broad unknown reporting speed; death timing is less well constrained. |
| `slow_excess_log_sd` | 0.40 | 0.45 | Independent uncertainty in how much longer the slow stream takes. |

The mixture family and its parameters are explicit assumptions. Qualitative access improvements argue against forcing all events into the slow stream; persistent access/reporting gaps argue against assuming near-complete same-week reporting. No evidence justifies a precise recent numerical change in the delay. These judgments motivate the scenario centers and breadth, rather than a likelihood update.

For each scenario draw independent standard normals `z, zt, zw, zg`. With `m_f`, `m_s`, `w0` and the standard deviations from the table:

```
c = exp(duration_log_sd * z)
fast = m_f * c
slow = fast + (m_s - m_f) * c * exp(slow_excess_log_sd * zt)
w = logistic(logit(w0) + 0.65*z + 0.45*zw)
g = 0 + 0.35*zg
```

The common congestion loading `WEIGHT_CONGESTION_LOGIT_LOADING=0.65` makes slower reporting coincide with a larger slow-stream share, an explicit dependence judgment. `WEIGHT_INDEPENDENT_LOGIT_SD=0.45` allows composition uncertainty independent of congestion. These are uncertainty assumptions, not fitted effects. `slow > fast` on every path. The multipliers for mobility, interventions and measured backlog dumps are all named and fixed at 1 because those effects cannot be quantified here.

Let `A` be the event's age in days at the end of Sunday, between 0 and 7. Its density is proportional to `exp(-g*A/7)`, corresponding to smoothly changing occurrence intensity during the week. `OCCURRENCE_WEEK_LOG_GROWTH_MEAN=0` centers on a flat occurrence week rather than transferring report-date decline to onset/death dates; `...SD=0.35` allows an approximately 0.56–1.78-fold start-to-end intensity change across its central 90% range. Occurrence position is otherwise independent of reporting stream. These are named within-week composition judgments.

Define `J(x)=(1−exp(−x))/x`, with `J(0)=1`. For reporting week `k`:

```
S_k = (1-w)*exp(-7*k/fast)*J(7/fast+g)/J(g)
    + w*exp(-7*k/slow)*J(7/slow+g)/J(g)
unreported_this_week = S_0
late_report_fraction(+k) = S_(k-1) - S_k
still_unreported_fraction(+k) = S_k
```

This analytically averages delay survival across the event week; no individual-level event simulation is needed. Both exponential components have positive finite means, so `S_k → 0` as `k → ∞`. The +4 remainder is therefore strictly eventual reporting after four weeks, with no never-reported mass.

The central-parameter PMFs `[on time,+1,+2,+3,+4,after +4]` are:

- Cases: `[0.368177,0.356127,0.121805,0.054388,0.030861,0.068642]`.
- Deaths: `[0.246215,0.311464,0.158172,0.088003,0.053871,0.142274]`.

These are illustrative coherent parameter-center paths, **not** the CSV marginal medians. The script calculates each CSV value from the simulated joint distribution, using linearly interpolated empirical quantiles at probabilities 0.05, 0.10, …, 0.95. These map exactly to the requested lo90 through hi90 columns, including median at 0.50; final values are rounded to three decimals. Interval widths describe uncertainty in reporting probabilities, not additional binomial sampling of an unknown cohort size.

## Results and contextual count scale

| Metric | Missing at week-end, median (90% interval) | Incremental late fractions, +1 / +2 / +3 / +4 medians | Still missing +2 | Still missing +4 |
|---|---|---|---:|---:|
| Cases | **0.633 (0.310–0.872)** | 0.327 / 0.117 / 0.054 / 0.030 | 0.155 | 0.068 |
| Deaths | **0.754 (0.425–0.928)** | 0.303 / 0.138 / 0.081 / 0.052 | 0.285 | 0.143 |

On the underlying paths, the median share of initially missing reports recovered by +2 is **0.754 for cases** and **0.621 for deaths**. This is calculated as `(S_0−S_2)/S_0` per scenario before taking its median. After-four-week residual uncertainty is especially broad: cases 0.002–0.378 and deaths 0.005–0.552, central 90% intervals.

No observed eventual cohort denominator is available. For context only, `CONTEXT_SCALE_ASSUMPTION` uses quasi-stationary report throughput: **334×7/6 = 389.67** eventual case-equivalents and **169×7/6 = 197.17** eventual death-equivalents. This is a scenario scale, not an inferred cohort count; it can overstate a declining occurrence cohort, and it is sensitive to weekday effects and delays. In particular, the six-day increments are **not** divided by the same-week reporting probability, since those reports include earlier cohorts.

Multiplying that illustrative scale by the coherent central-parameter paths gives:

| Metric | Missing initially | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
|---|---:|---:|---:|---:|---:|---:|
| Case-equivalents | 246.2 | 138.8 | 47.5 | 21.2 | 12.0 | 26.7 |
| Death-equivalents | 148.6 | 61.4 | 31.2 | 17.4 | 10.6 | 28.1 |

Each row balances before rounding. These figures follow directly from `central_parameter_survival` and `contextual_eventual_cohort_scale` in the audit. The audit separately provides scale times each **marginal median**, whose components need not add. Neither translation forecasts all national reports over the next four weeks.

## Prior comparison and changes

The mounted prior is `prior_forecasts/future_underreporting/2026-09-22_full.csv`, with reasoning `reasoning/2026-09-22_future-underreporting-full.md`. Its DRC cohort ended September 20 and its anchor was September 19: 7,672 cases and 3,699 deaths, unchanged at that date in the current reference series. Its missing-fraction medians were 0.660 cases and 0.800 deaths; +1 late fractions 0.290 and 0.270, and after-four-week residuals 0.040 and 0.080.

Since then the series has added the September 20 observation, **61 cases and 33 deaths**, and September 21–26 reports of **334 cases and 169 deaths**. Across September 19–26 the cumulative changes are therefore **395 and 202**. These additions are observed report-date data, not identified fill-in of the September 14–20 occurrence cohort. Even the prior cohort's first subsequent reporting week ends September 27, beyond the current anchor. Thus neither its delay fractions nor interval coverage can be scored from this mount. The unchanged September 19 cumulative value does not prove zero occurrence-date backfill.

The prior reasoning explicitly included never-reported events in its +4 remainder, contrary to this task's denominator. It also translated the six-day report additions as if they were on-time cohort reports. This run removes the denominator ambiguity, avoids that count inversion, and separates the unobserved Sunday from event-report delay. It replaces tabulated delay fractions with a proper continuous delay mixture and derives all quantities and intervals from shared scenarios. Only DRC is included. No prior code or underlying joint draws were mounted, so their interval-generation method cannot be audited here.

The new headline medians, 0.633 and 0.754, are modestly lower than the prior's, while the central residual tail is larger. These changes are model/definition corrections and current evidence-informed judgments, **not demonstrated learning from observed cohort completion**. Evidence remains insufficient to claim improved calibration or a measured week-to-week reduction in reporting delays.

## Validation, sensitivity and limits

All **200,000** metric-specific paths satisfy bounds, monotone survival, and both required mass-balance identities; the maximum absolute numerical identity error is below `1e-16`. The serialized CSV has exactly **18 distinct rows**, the exact requested header, correct metric/quantity/horizon combinations and Sunday dates, three-decimal fractions, nested quantile ordering, and non-increasing `still_unreported` at every quantile level, always below `unreported_this_week`.

Marginal medians do not sum exactly. At +4, the case identity discrepancy is **0.03694** and the death discrepancy **0.03766** before rounding, within the predeclared code tolerance of 0.04. The case median remainder identity discrepancies at +1/+2/+3 are 0.02938/0.03444/0.03608; deaths 0.00863/0.02849/0.03569. This roughly four-percentage-point nonadditivity is a visible consequence of broad shape uncertainty; no marginal quantiles were adjusted to manufacture exact median balance. Exact balance holds on every underlying path and on the central-parameter illustrations.

An explicit sensitivity in the code halves or doubles both central delay means while retaining the mixture share and a flat event week. The case missing fraction changes from **0.632** to **0.454/0.780**, and the +4 remainder from **0.069** to **0.015/0.172**. The death missing fraction changes from **0.754** to **0.598/0.862**, and the +4 remainder from **0.142** to **0.043/0.313**. These are alternative scenario centers, not confidence limits.

Main limitations are unidentified local delay lengths, unknown cohort sizes and within-week event composition, uncertain reporting-stream changes, uneven geography, and an unobserved final reporting day. The simple exponential mixture does not estimate day-of-week batching or changing future access conditions. The intervals are intentionally broad but are not empirically calibrated; Monte Carlo quantiles also have finite-simulation variation. Linked onset/death dates with successive report vintages would be required to replace these judgments with estimable delay distributions. Missingness that persists forever remains outside every output quantity.
