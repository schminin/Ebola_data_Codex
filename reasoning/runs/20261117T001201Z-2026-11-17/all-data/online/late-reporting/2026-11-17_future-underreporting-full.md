# DRC reporting-delay / backfill nowcast — 2026-11-17

These are population fractions **conditional on eventual reporting as confirmed**. Cases belong to their symptom-onset week; deaths belong to their date-of-death week. Never-reported events are excluded. Intervals are central **judgmental scenario intervals**, not calibrated confidence intervals or a fitted statistical posterior. Aggregate notification totals do not identify an occurrence-to-report delay distribution.

**Frame, reporting clock, and reproduction**

`run-context.json` and `bundle-metadata.json` establish forecast date **2026-11-17**, frozen information cutoff **2026-11-17T00:37:04Z**, and availability of the mounted bundle at that cutoff. The cohort is **November 9–15**, ending the latest Sunday **2026-11-15**. The anchor is **2026-11-14**, with **11,376 cumulative confirmed cases / 5,568 cumulative confirmed deaths**, from `data/processed/DRC_numerical_data_daily.csv`. Both metrics have observations on the anchor date. Weeks +1 through +4 end **November 22, November 29, December 6, and December 13**. Horizon 0 is November 15, not the anchor or issue date.

The clock is entry into confirmed surveillance totals **as of the series date**. Report publication can follow that date. `extra_publication_delay_days=0` maintains this as-of convention; it does not assert zero public-release delay. No event-level publication history permits separate estimation of public availability. The missing Sunday observation is a data-availability gap, not zero notifications, and is not added mechanically to individual reporting delays.

Run `python reasoning/code/2026-11-17_reporting_delay.py` from `/work`. The standard-library [code](/work/reasoning/code/2026-11-17_reporting_delay.py) generates the CSV, this document from [the evidence template](/work/reasoning/code/2026-11-17_reporting_delay_evidence.md), and a full-precision JSON audit. It selects the next jointly free `_vN` suffix without overwriting results. To regenerate and compare every cell without writing another forecast, run `python reasoning/code/2026-11-17_reporting_delay.py --validate forecasts/future_underreporting/2026-11-17_full.csv`. The audit includes parameters, quantiles, reference arithmetic, prior CSV, validation errors, and hashes of numerical inputs, runtime files, code, template, prior reasoning, and outputs.

**Evidence and source discipline**

All current-outbreak case and death figures in calculations use the reference CSV. Repository summaries supply qualitative interpretation and population surveillance indicators only. Mixed source material was restricted to separable high-level findings; no operational biological or clinical content enters the model or outputs. Live research was limited to statistical nowcasting methods, with no live current-outbreak counts imported. Dates below distinguish report observation dates from publication dates. Frozen source access dates of November 17 do not replace publication dates; the runtime bundle fixes availability. No post-cutoff or undated web finding supplies a numerical coefficient.

Directory discovery found the current context, spread, NPI, and pharma summary JSONs contain report histories through **November 15**, newer than the September dated run files. The latest web-research files were also screened for relevant dated context. Record indices below are zero-based.

* **Reference and discrepancies.** `data/processed/DRC_numerical_data_daily_metadata.json` links the November 14 anchor to [INSP SitRep 184](https://insp.cd/sitrep-n184-mve-bdbv-14-11-2026/), published November 15 according to the frozen summary histories. Metadata retains a November 6 alternative of 10,879 cases, versus **10,878** in the reference, and an October 30 alternative of 5,372 deaths versus **5,058** in the reference. Neither discrepancy is treated as cohort backfill. Sources: [SitRep 176](https://insp.cd/sitrep-n176-mve-bdbv-06-11-2026/), published November 7; [SitRep 169](https://insp.cd/sitrep-n169-mve-bdbv-30-10-2026/), published October 31. The reference controls. The metadata's old top-level July check timestamp does not supersede its November entries and the runtime manifest.
* **Improved but incomplete follow-up.** `data/context-summaries/context_summary.json`, record 18, reports follow-up of **79.7%, 85.5%, 80.9%, 82.6%, 83.8%, and 83.1%** on November 9–14. November 14 is **13.3 percentage points above November 7's 69.8%**, but **11.9 points below the stated 95% target**. The reporting base changes, including missing provincial data, and Bafwasende activities remained suspended for insecurity on November 9. These percentages concern followed contacts, not completeness among eventual confirmed events. Sources: INSP reports for November 9–14, published November 10–15; specifically [SitRep 179](https://insp.cd/sitrep-n179-mve-bdbv-09-11-2026/) and [SitRep 184](https://insp.cd/sitrep-n184-mve-bdbv-14-11-2026/). Improvement supports keeping a routine reporting stream, without directly converting coverage into delay probabilities.
* **Intermittent reporting channels.** Context records 150 and 181 report Haut-Uele alert data unavailable on November 11–12 and reporting resumed November 13. Among the six reporting provinces, 99.6% of notified alerts were verified November 11. Record 206 reports Bas-Uele point-of-control completeness of 64% on November 9–11, including late reports, strikes, and missing indicators on November 10. Record 265 reports missing South Ubangi follow-up and point-of-entry/control indicators on November 11. These are channel-specific proxies with different denominators. Sources: [SitRep 180](https://insp.cd/sitrep-n180-mve-bdbv-10-11-2026/), published November 11; [181](https://insp.cd/sitrep-n181-mve-bdbv-11-11-2026/), published November 12; [182](https://insp.cd/sitrep-n182-mve-bdbv-12-11-2026/), published November 13; [183](https://insp.cd/sitrep-n183-mve-bdbv-13-11-2026/), published November 14. No national confirmed-event completeness is inferred from these proxies.
* **Continuing disruption.** Context records 602 and 606 describe a nonfunctional control point due to insecurity and continuing threats against response infrastructure on November 11 (SitRep 181, published November 12). `data/web_research/effectiveness_summary.json` record 72 reports a wage strike stopping activities on the Komanda–Yedi road from November 12, with resumption unconfirmed: [Radio Okapi, November 13](https://www.radiookapi.net/2026/11/13/actualite/sante/ebola-en-ituri-les-prestataires-de-controle-et-prevention-en-greve-sur). Record 73 reports agreement on November 13 to four days of minimum service at half staffing around Butembo and Katwa; the strike was not lifted. `other_findings_summary.json` record 84 reports announced payment reforms without established implementation. Both cite [RTVH, November 14](https://rtvh.net/butembo-ebola-les-prestataires-de-la-riposte-allegent-leur-greve-pour-quatre-jours/). All these web-research records were accessed November 17 in the frozen bundle. No future restoration date or staffing-to-delay coefficient is assumed.
* **Death attribution.** Context record 156 identifies weak death-alert notification in Tshopo on November 6; record 234 describes threats against response teams. Source: SitRep 176, published November 7. Record 240 identifies delayed community-death alerts in Bas-Uele on October 4: [SitRep 143](https://insp.cd/sitrep-n143-mve-bdbv-04-10-2026/), published October 5. These support a separate, potentially longer retrospective-attribution tail. They do not quantify that tail or separate temporary delay from permanent non-ascertainment. Only the eventually confirmed denominator is modeled.
* **Other requested inputs.** Safe portions of `data/spread-summaries/spread_summary.json` and `data/npi-summaries/npi_summary.json` describe ongoing geographic heterogeneity and interruptions, but supply no occurrence/report triangle. Pharma summary review was limited to publication/location metadata, with no numerical delay input. `data/web_research/acceptance_summary.json` records 108–111 describe a nonrepresentative August poll, not a November cooperation trend: [U-Report, August 23](https://drc.ureport.in/opinion/15720/), accessed November 17. It supplies no coefficient. Flexible-summary record 139 describes uncertainty in surveillance timeliness in a qualitative scenario assessment: [CDC CFA, November 2](https://www.cdc.gov/cfa-qualitative-assessments/php/data-research/eboladrc2026-scenarioassessment.html), accessed November 17. Neither that scenario nor record 140's external model projections/ascertainment estimates are used as observed counts or reporting-delay calibration. Ascertainment and reporting delay have different denominators.
* **Mobility.** Read `data/processed/README_bdbv2026_mobility_data.md` and inspected dimensions and date coverage of all **28 processed CSVs** beneath `data/raw/bdbv2026_mobility_data/data/`. Weekly displacement observations end December 22, 2025; relocation snapshots concern March/April 2026; short-trip/presence windows end June 8. Road access is static and border means lack a dated averaging window. These data cannot identify November reporting delays. `mobility_delay_coefficient=0`; missing or redacted mobility is not zero. No foreign-country projection is produced.
* **Statistical method context.** Bounded web research on November 17 consulted [McGough et al., *Nowcasting by Bayesian Smoothing*](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735), published **April 6, 2020**, DOI 10.1371/journal.pcbi.1007735. It motivates explicit delay distributions and uncertainty when delays change. This analysis is not a fitted NobBS model: the historical occurrence/report pairs required for that fit are absent. No numerical delay parameter is borrowed from the paper.

**Truncation, daily arithmetic, and prior comparison**

The latest week has six observed notification days, November 9–14. Cases added **11,376−10,990=386**, versus **10,920−10,532=388** over the previous matched six days (**−0.52%**). Deaths added **5,568−5,354=214**, versus **5,323−5,126=197** (**+8.63%**). Daily additions are cases **52, 72, 83, 57, 62, 60** and deaths **33, 46, 38, 34, 27, 36**. The maxima are about **1.36 and 1.31 times** their respective daily medians, without a conspicuous isolated dump. The now-complete week ending November 8 added **458 cases / 228 deaths**. These are report-date additions spanning multiple occurrence cohorts; they are not target-cohort totals or estimated onset incidence.

The permitted evidence does not identify a formal incomplete-epi-week flag, national onset-to-report or death-to-report intervals, ages of backlogged events, a cohort-specific backlog release, or eventual cohort sizes. Capacity expansion could accelerate recent reporting while revealing old backlog, but there is no dated comparable high-level throughput/turnaround series to separate those effects. Regular additions do not establish completeness. Missing Sunday data and intermittent provincial channels prevent assuming that the latest occurrence week is fully observed.

Mounted prior: `prior_forecasts/future_underreporting/2026-11-10_full.csv` and `reasoning/2026-11-10_future-underreporting-full.md`. It targeted November 2–8 with a November 7 anchor of **10,920 cases / 5,323 deaths**, unchanged in this reference. Its quoted October 11, 18, 25 and November 1 cumulative endpoints also remain unchanged. No complete older numerical vintage or revision triangle is mounted, so this is an endpoint comparison, not proof that every historical row is unchanged.

Since that anchor, the reference adds **456 cases / 245 deaths**: **70/31** on the newly visible November 8, then **386/214** on November 9–14. The prior's +1 reporting week ends November 15, still beyond the new anchor. None of these additions can be allocated to its occurrence cohort, so its backfill forecast cannot be scored. In particular, the new November 8 totals repair a missing report-date observation; they do not measure an occurrence-week revision.

Prior initial-missing medians were **0.716 cases / 0.824 deaths**, +1 late medians **0.313 / 0.252**, and +1 residual medians **0.388 / 0.570**. I retain its broad delay-parameter prior and disruption probability **0.50**: better reported follow-up and resumed channels counterbalance new strikes and persistent insecurity. There is no empirical basis to narrow uncertainty or force a directional national delay change. The new cohort, anchor, notification arithmetic, source assessment, illustrative counts, and random seeds are updated; no forecast cells are copied. Differences of a few thousandths from the prior can be Monte Carlo variation, not evidence of epidemiological change. Sensitivities below show the effect of alternative disruption beliefs.

**Joint delay model and named judgments**

Conditional eventual reporting delay D follows a two-exponential mixture: routine mean f, slow mean s, and slow-stream probability w. Both components eventually report with probability one. For deaths D begins at date of death; no preceding illness duration is added. The mixture represents a routine stream plus slower access and retrospective reconciliation, without assigning either stream to particular people or zones.

| Named parameter | Cases | Deaths | Judgment and basis |
|---|---|---|---|
| `routine_mean_days` | 5.5 | 9.0 | Prior working centers for regular notifications; absolute delays unmeasured. |
| `slow_mean_days` | 24.0 | 34.0 | Prior multiweek reconciliation tail; persistent interruptions and death-alert evidence. |
| `slow_weight` | 0.34 | 0.46 | Prior central mixture shares, not measured population shares. |
| `duration_log_sd` | 0.60 | 0.65 | Broad uncertainty in absolute speed; larger for deaths. |
| `slow_excess_log_sd` | 0.42 | 0.47 | Additional independent uncertainty in the slow tail. |

For each scenario, draw independent standard normals z, zt, zw, zg and u uniform on [0,1]. Set b=1.5 when u<0.50, otherwise b=1. Then:

```text
c = exp(duration_log_sd*z)
f = b*routine_mean_days*c
s = b*c*(routine_mean_days + (slow_mean_days-routine_mean_days)*exp(slow_excess_log_sd*zt))
w = logistic(logit(slow_weight) + 0.65*z + 0.45*zw)
g = 0 + 0.35*zg
```

`disruption_probability=0.50` and `disruption_duration_multiplier=1.5` describe uncertain persistent slowdown, not an observed share of affected people. `weight_congestion_logit_loading=0.65` correlates slower speed with greater slow-stream weight; `weight_independent_logit_sd=0.45` adds share uncertainty. `disruption_changes_slow_weight=False` avoids a second penalty on top of the duration multiplier. These values remain explicit prior judgments.

`occurrence_week_log_growth_mean=0` and `occurrence_week_log_growth_sd=0.35` center the within-week occurrence profile on flat incidence, allowing a central 90% end/start ratio of approximately **0.562–1.778**. Notification growth is not treated as occurrence growth. At Sunday end, occurrence age A has density proportional to exp(−gA/7), for A between 0 and 7 days. With J(x)=(1−exp(−x))/x and J(0)=1, exact averaging gives:

```text
S_k = [(1-w)*exp(-7*k/f)*J(7/f+g) + w*exp(-7*k/s)*J(7/s+g)] / J(g)
unreported_this_week(0) = S_0
late_report_fraction(+k) = S_(k-1) - S_k
still_unreported_fraction(+k) = S_k
```

Thus every path satisfies S0=late1+late2+late3+late4+S4 and Sk=S0−sum(late1..latek). S4 is eventual reporting **after four weeks**, not permanent underreporting. The model supports 1–2-week catch-up alongside a 3–4+-week tail. It assumes `delay_stationary_within_cohort=True`: each scenario's distribution remains fixed through follow-up, with no explicit weekday batching or announced recovery date. `finite_cohort_sampling=False` estimates population fractions without finite-N noise because N is unidentified. Case/death joint dependence is unspecified; no combined statistic is issued.

The code uses **200,000 scenarios per metric**, seeds **20261117 / 20261118**, and linear type-7 quantiles at probabilities 0.05, 0.10, …, 0.95. The 45th/55th percentiles form the central 10% interval, and the 5th/95th the central 90%. Only serialization rounds to three decimals. Numerical checks use `scenario_balance_tolerance=1e-12`, `median_balance_tolerance=0.05`, and independent midpoint integration with 20,000 bins for the first 12 scenarios per metric at k=0,1,4, tolerance 1e-7. All named parameters and numerical settings are in P in the code.

For context only, `illustrative_cohort_scale` is six-day notifications times 7/6, assuming approximately stationary occurrence and balanced cross-cohort reporting flows. This is **not an estimated occurrence-cohort size**. Mixed-cohort notifications are never divided by same-week completeness. `illustrative_delay_path` averages parameter-center survival across the two disruption states; multiplying this coherent path by the scale yields additive illustrative counts. They are not products of marginal medians and are not a four-week count forecast. For any independently established eventual cohort size N, use N times each scenario's fractions.

Main limitations are unidentified absolute delays, unknown size and persistence of local disruptions, changing surveillance denominators, absent Sunday data, no measurable capacity-driven catch-up effect, and no cohort-level prior validation. The longer death tail is qualitatively plausible but quantitatively unmeasured. Broad intervals express those judgments; they do not establish empirical coverage. Never-reported cases and deaths belong to the separate underreporting task.


**Computed results**

CSV: `forecasts/future_underreporting/2026-11-17_full.csv`. Audit: `reasoning/code/2026-11-17_reporting_delay_audit.json`. All numbers below are generated by the code.

| Metric | Unreported at week end (90% interval) | Late +1 | +2 | +3 | +4 | After +4 (90% interval) |
|---|---|---|---|---|---|---|
| cases | 0.715 (0.385–0.912) | 0.313 | 0.130 | 0.071 | 0.043 | 0.123 (0.005–0.500) |
| deaths | 0.824 (0.518–0.954) | 0.251 | 0.135 | 0.086 | 0.060 | 0.250 (0.018–0.677) |

| Metric | Still unreported +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| cases | 0.385 | 0.241 | 0.167 | 0.123 |
| deaths | 0.572 | 0.417 | 0.317 | 0.250 |

**Report-date arithmetic (not cohort incidence)**

cases: `{"daily_increments": [52, 72, 83, 57, 62, 60], "illustrative_N": 450.3333333333333, "latest_six_days": 386, "matched_percent_change": -0.5154639175257714, "max_to_median": 1.360655737704918, "previous_six_days": 388, "since_prior_anchor": 456, "sunday_newly_visible": 70, "weekly_additions": {"2026-10-18": 486, "2026-10-25": 508, "2026-11-01": 472, "2026-11-08": 458}}`.

deaths: `{"daily_increments": [33, 46, 38, 34, 27, 36], "illustrative_N": 249.66666666666666, "latest_six_days": 214, "matched_percent_change": 8.629441624365475, "max_to_median": 1.3142857142857143, "previous_six_days": 197, "since_prior_anchor": 245, "sunday_newly_visible": 31, "weekly_additions": {"2026-10-18": 221, "2026-10-25": 285, "2026-11-01": 239, "2026-11-08": 228}}`.

**Illustrative counts, conditional on a throughput-scale eventual cohort**

| Metric | Assumed N | Missing at week end | Late +1 | +2 | +3 | +4 | After +4 |
|---|---|---|---|---|---|---|---|
| cases | 450.33 | 320.2 | 146.9 | 64.1 | 33.0 | 19.7 | 56.5 |
| deaths | 249.67 | 205.0 | 63.1 | 38.2 | 24.5 | 16.7 | 62.5 |

**Sensitivity to disruption probability (same random draws)**

| Metric | Probability | Unreported median | After +4 median |
|---|---|---|---|
| cases | 0.0 | 0.669 | 0.094 |
| cases | 0.25 | 0.692 | 0.107 |
| cases | 0.5 | 0.715 | 0.123 |
| cases | 0.75 | 0.736 | 0.140 |
| deaths | 0.0 | 0.792 | 0.201 |
| deaths | 0.25 | 0.809 | 0.225 |
| deaths | 0.5 | 0.824 | 0.250 |
| deaths | 0.75 | 0.839 | 0.276 |

**Sensitivity to absolute duration at parameter centers, without disruption**

| Metric | Duration multiplier | Unreported | After +4 |
|---|---|---|---|
| cases | 0.5 | 0.497 | 0.025 |
| cases | 1.0 | 0.668 | 0.094 |
| cases | 2.0 | 0.805 | 0.215 |
| deaths | 0.5 | 0.651 | 0.073 |
| deaths | 1.0 | 0.791 | 0.199 |
| deaths | 2.0 | 0.884 | 0.384 |

**Validation**

cases: `{"max_path_error": 9.71445146547012e-17, "max_quadrature_error": 2.909860130628772e-10, "median_errors": [0.016126632682891773, 0.031338205076921255, 0.034528153957858826, 0.03558128055080506]}`.

deaths: `{"max_path_error": 9.71445146547012e-17, "max_quadrature_error": 9.09776698421183e-11, "median_errors": [0.0017283448498770504, 0.02091005460407591, 0.03462619738958189, 0.042003691308871244]}`.

All 400,000 joint paths pass bounds, residual monotonicity, and accounting. Independent midpoint integration agrees with the analytic cohort average. All 18 serialized rows pass the exact header, unique row keys, horizon dates, three-decimal fractions, nested intervals, and residual monotonicity at every quantile. Marginal medians satisfy accounting within 0.05; they are not adjusted to add.
