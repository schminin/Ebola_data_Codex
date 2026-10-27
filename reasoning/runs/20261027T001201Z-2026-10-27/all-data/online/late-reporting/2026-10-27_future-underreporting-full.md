# DRC reporting-delay / backfill nowcast, 2026-10-27

This is a **judgmental, population-level reporting-delay nowcast conditional on eventual confirmed reporting**. Cases are grouped by symptom-onset date and deaths by date of death. Never-reported events are outside the denominator. The data do not identify the delay distribution: the uncertainty intervals are scenario intervals, not empirically calibrated confidence or posterior intervals. This is not a four-week forecast of notification counts.

## Frame and reproducibility

`run-context.json` fixes `forecast_date=2026-10-27` and the shared information cutoff at **2026-10-27T00:39:54Z**; `bundle-metadata.json` gives the same frozen availability time. The occurrence cohort is **19–25 October 2026**, ending Sunday **2026-10-25**. The reference series' latest qualifying date is **2026-10-24**, with anchors **9,964 cumulative confirmed cases and 4,841 cumulative confirmed deaths**. The metric-specific latest values coincide on this date. Horizons +1..+4 end **November 1, 8, 15 and 22**; these are also the horizon dates. Horizon 0 is October 25, even though the reference ends October 24.

The reproducibility program is [reasoning/code/2026-10-27_reporting_delay.py](code/2026-10-27_reporting_delay.py); its evidence template is [reasoning/code/2026-10-27_reporting_delay_evidence.md](code/2026-10-27_reporting_delay_evidence.md). Run `python reasoning/code/2026-10-27_reporting_delay.py` from `/work`. It computes all fractions, derives count illustrations, writes CSV/Markdown/audit files and runs validation. It selects the next jointly free `_vN` suffix on reruns. `python reasoning/code/2026-10-27_reporting_delay.py --validate forecasts/future_underreporting/2026-10-27_full.csv` recomputes every label and fraction without writing another forecast. It uses Python's standard library only. The audit records exact parameters, full-precision quantiles, diagnostic arithmetic, sensitivity outputs and input/code/template/output hashes.

## Evidence and provenance

All current-outbreak case/death counts come exclusively from **`data/processed/DRC_numerical_data_daily.csv`**. Report-date increments are not onset-date incidence. Array indices below are zero-based. External links in this section identify the sources of frozen summaries; they were not opened for current counts or biological/clinical material. Newly browsed background was limited to statistical nowcasting methodology. Only separable population-surveillance and response-status information was used; operational descriptions were excluded.

* **Anchor and source disagreements:** `data/processed/DRC_numerical_data_daily_metadata.json` identifies the October 24 endpoint as [INSP SitRep 163](https://insp.cd/sitrep-n163-mve-bdbv-24-10-2026/), as of October 24 and published October 25 according to summary histories. Metadata's top-level July check time is stale and does not override the runtime cutoff. Its GitHub subsection stops October 21, while the combined reference includes subsequent INSP fallback updates through October 24. The metadata retains 9,066 cases on October 11 against an alternate parser's 9,065; the reference is followed. Earlier October parser artifacts reporting 4 cases/2 deaths and historical August reconciliations are not substituted into the series. October 7–8 case/death blanks remain missing. No occurrence-by-report-vintage revision triangle is mounted.
* **Newest surveillance signal:** `data/context-summaries/context_summary.json` histories extend to October 25. Record 181 reports investigation coverage of 98.9% October 20, 97.5% October 21, 90.9% October 22, 81.8% October 23 and 88.4% October 24; verification on October 23 was 84.2%. Reporting-province coverage also changed, so this is not a controlled national trend. Record 134 explicitly describes **626 unverified alerts among 2,074 in North Kivu on October 23**, including carry-over from the previous day: **626/2,074 = 30.2%**. Alerts are not confirmed cases and this percentage is not a cohort-missing fraction. These are population reporting constraints, not instructions or a measured confirmation-delay distribution. Source: [INSP October 23 report](https://insp.cd/sitrep-n162-mve-bdbv-23-10-2026/), published October 24, and SitRep 163, published October 25, as attributed by the frozen histories.
* **Counter-signals:** context record 18 reports contact follow-up reaching 89.1% October 22 and 87.1% October 24, compared with the prior reasoning's October 18 figure of 76.9%; it remained below the stated 95% target. Record 19 reports point-of-entry/control reporting completeness of 94% October 24. These channel-specific indicators do not establish eventual-confirmed-event completeness. Record 206 describes fluctuating Bas-Uele site reporting (100% October 22, 80% October 23, 85% October 24) and persistent connectivity/transport constraints. Record 150 flags absent Haut-Uele data October 24 despite figures elsewhere in that report, leaving their currency uncertain. All are frozen INSP summaries published by October 25.
* **Long tail and deaths:** context record 240 explicitly records delayed community-death alerts in Bas-Uele on October 4, with history through the October 12 report, published October 13. This is older, qualitative evidence for delayed attribution, not a new national numerical death-delay estimate. Record 391 reports attacks/threats against response teams in Tshopo October 22; record 402 reports a lack of mobility resources in Bas-Uele October 23; record 406 reports suspended activity after an incident in Haut-Uele October 24. These are geographically limited constraints. Longer death delays remain a prior judgment; the aggregate death/case ratio cannot estimate them.
* **New service disruption:** `data/web_research/effectiveness_summary.json` record 51 summarizes suspension of surveillance and community activities in Nia-Nia during a strike. [Radio Okapi](https://www.radiookapi.net/2026/10/24/actualite/sante/les-prestataires-de-la-riposte-contre-ebola-en-greve-nia-nia-pour), published October 24, and [Actualite.cd](https://actualite.cd/index.php/2026/10/25/ebola-en-ituri-impayes-depuis-aout-les-agents-de-la-riposte-decretent-une-greve), published October 25, disagree on an October 22 versus 23 start. This establishes a reported interruption, not its national delay effect. `other_findings_summary.json` record 57 records an October 24 attack on responders, with differing accounts of circumstances in [Actualite.cd](https://actualite.cd/2026/10/25/ebola-dans-la-tshopo-un-infirmier-pris-pour-cible-et-tue-sur-fond-de-rumeur-bafwasende) (October 25) and [AP](https://apnews.com/article/b739277681b530aef772cf66be7e41f0) (October 26). Records 60–61 describe threatened additional stoppages; these are not treated as completed interruptions. Frozen access dates are October 27, with pre-cutoff publications and inclusion in the frozen bundle establishing eligibility.
* **Acceptance and other summaries:** `data/web_research/acceptance_summary.json` records 82–84 describe reported care refusal, noncooperation and rumors in Bafwasende; record 85 reports favorable community testimony in Katwa. Sources: [Forum des As](https://www.forumdesas.cd/tshopo-18-cas-debola-dont-7-deces-bafwasende-la-societe-civile-denonce-la-resistance-communautaire), October 21; the Actualite.cd October 25 attack article above; and [Actualite.cd Katwa report](https://actualite.cd/2026/10/25/ebola-butembo-neuf-personnes-gueries-en-une-semaine-au-cte-de-katwa), October 25. None measures a national change in reporting delay. `other_findings_summary.json` record 62 notes unreconciled news-report reference dates, not a demonstrated same-date conflict with the repository; no news counts are imported.
* **Other requested inputs:** `data/spread-summaries/spread_summary.json` records 83–84 retain an unresolved September/October introduction-date inconsistency for Nord Ubangi/Wapinda; record 87 reports renewed notifications in Mahagi as of October 21, published October 22. These establish heterogeneous coverage, not an onset-to-report gap. `data/npi-summaries/npi_summary.json` and `data/pharma-summaries/pharma_summary.json` have histories through October 25. Only safe response-status/publication metadata were considered; no biological or clinical implementation material enters this work. `data/web_research/flexible_summary.json` record 128 describes a secondary [Atlas dashboard](https://outbreak.loew-beer.at/), frozen update October 26, accessed October 27, that warns later data are incomplete. Its conditional count forecasts and numerical inputs are not used here; they do not measure this cohort's reporting delays.
* **Mobility:** read `data/processed/README_bdbv2026_mobility_data.md` and inspected all 28 processed CSVs under `data/raw/bdbv2026_mobility_data/data/`. The IDP weekly series ends December 22, 2025, relocation matrices describe March/April 2026, and subscriber-presence windows end June 8. Road accessibility is static and border movement averages lack a dated averaging window. These products do not measure October reporting speed. No mobility coefficient is imposed, and missing/redacted cells are not interpreted as zero.
* **Statistical background:** McGough et al., [*Nowcasting by Bayesian Smoothing*](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735), published April 6, 2020, accessed October 27, 2026. Its abstract and statistical discussion support explicitly representing uncertain reporting delays and allowing temporal change. This is not a NobBS fit: an occurrence/reporting triangle is unavailable. No disease-specific numerical delay estimate is borrowed from the paper.

## Truncation, batching, and what cannot be learned

The latest occurrence week extends one day beyond the reference anchor. October 25 is unobserved, **not zero**, and the absence of its row does not prove that no reports occurred that day. The model integrates occurrence times through the end of Sunday, retaining the ordinary delay distribution; it does not force Sunday events to be unreported simply because the data snapshot lacks Sunday's totals. Report-date weekly sums themselves mix this and older occurrence cohorts.

The recent six daily changes, shown below, have no obvious large outlier: their maximum/median ratios are 1.375 for cases and 1.136 for deaths. The much larger July 22 steps are consistent with batching/reconciliation but cannot be assigned to a measured backlog cohort. The October 6–9 change spans three days because October 7–8 confirmed fields are missing; it is not a one-day dump. Rising death additions this week could reflect occurrence changes, delayed attribution, or both. Changing alert coverage and confirmation capacity could speed recent reporting while also releasing older reports; these effects cannot be separated here.

No selected evidence provides a quantitative latest-week incomplete-epi-week flag, current onset-to-report or death-to-report distribution, age distribution or size of the national confirmed-event backlog, occurrence-cohort denominator, or identified effect of confirmation-capacity expansion. The report's as-of clock and subsequent publication time are distinct: this model targets entry in confirmed surveillance reporting, the clock represented by the reference. An additional public-release lag cannot be estimated; `extra_publication_delay_days=0` is a convention, not proof of same-day public availability. Those requiring public-availability completeness should treat that unestimated lag as an additional limitation.

## Prior comparison and update

The mounted prior is `prior_forecasts/future_underreporting/2026-10-20_full.csv`, with `reasoning/2026-10-20_future-underreporting-full.md`. Its October 12–18 cohort used an October 18 anchor of 9,552 cases/4,602 deaths; that anchor and its cited October 4/11 endpoints remain unchanged in the current reference. Since then, the reference adds **412 cases and 239 deaths through October 24**. The prior cohort's +1 reporting week ends October 25, which is still missing. These additions mix cohorts, so they neither validate nor contradict the prior's +1 late fractions of 0.320 cases and 0.277 deaths, or +1 residuals of 0.327 and 0.509. No realized cohort backfill or forecast score can be calculated; exact earlier daily-vintage data are not mounted.

The prior model's means, mixture weights and uncertainty scales are retained as a prior, not copied forecast cells. A new **20% disruption-state probability**, multiplying both delay means by **1.5** in those scenarios, reflects new late-week alert carry-over, reduced investigation coverage and reported surveillance suspension. These two numbers are explicit judgment calls: local disruptions have unknown national reach, while improved contact follow-up and ordinary report increments argue against applying a large penalty to every scenario. The disruption state represents a possible persistence of reporting friction for this cohort, not a claim that all provinces were disrupted. Probability sensitivities of 0%, 20% and 40% and half/double delay-center sensitivities are reported below. Prior headline medians were 0.671 cases and 0.790 deaths; new output is recomputed from the joint delay distribution with fixed new seeds. Differences from the no-disruption sensitivity isolate the model change from Monte Carlo variation.

## Joint delay model and all substantive judgments

Conditional on eventual reporting, individual-event delay D has a two-exponential mixture: routine mean f, slow mean s, slow-stream probability w. Both components have finite means in every scenario and survival tends to zero; there is no never-reporting mass. Death delay starts at date of death, without adding the preceding illness duration. The model averages event-delay probabilities over the cohort's occurrence times.

| Parameter | Cases | Deaths | Basis |
|---|---:|---:|---|
| `routine_mean_days` | 5.5 | 9.0 | Prior scenario centers; regular reports support a routine stream, but exact means are unmeasured. |
| `slow_mean_days` | 24.0 | 34.0 | Prior centers for access/reconciliation friction; qualitative delayed-death alerts support retaining a longer death tail. |
| `slow_weight` | 0.34 | 0.46 | Prior mixture shares reflecting heterogeneity, not observed national proportions. |
| `duration_log_sd` | 0.60 | 0.65 | Broad uncertainty in overall speed, greater for deaths. |
| `slow_excess_log_sd` | 0.42 | 0.47 | Extra uncertainty in the persistent-delay stream. |

For each metric, independently draw standard normals z, zt, zw, zg and uniform u. With `disruption_probability=0.20` and `disruption_duration_multiplier=1.50`, put b=1.5 if u<0.20 and b=1 otherwise:

```text
c = exp(duration_log_sd * z)
f = b * routine_mean_days * c
s = b * [routine_mean_days*c + (slow_mean_days-routine_mean_days)*c
         * exp(slow_excess_log_sd*zt)]
w = logistic(logit(slow_weight) + 0.65*z + 0.45*zw)
g = 0 + 0.35*zg
```

`weight_congestion_logit_loading=0.65` correlates slower systems with a larger slow share; `weight_independent_logit_sd=0.45` allows additional composition uncertainty. `disruption_changes_slow_weight=False` avoids double-counting the new disruption. All are scenario assumptions, not fitted coefficients. `occurrence_week_log_growth_mean=0` gives a flat central week; `occurrence_week_log_growth_sd=0.35` permits a central 90% start-to-end incidence ratio of exp(±1.645×0.35), approximately 0.562–1.778. Report-date growth is not treated as occurrence-date growth.

Let A be occurrence age in days at Sunday end, with density proportional to exp(−gA/7), A in [0,7]. Define J(x)=(1−exp(−x))/x and J(0)=1. The integrated survival is

```text
S_k = (1-w)*exp(-7*k/f)*J(7/f+g)/J(g)
    + w*exp(-7*k/s)*J(7/s+g)/J(g),  k=0,1,2,3,4.

unreported_this_week = S_0
late_report_fraction(+k) = S_(k-1) - S_k
still_unreported_fraction(+k) = S_k
```

Thus each scenario obeys S0 = sum(late +1..+4) + S4 and Sk = S0 − sum(late +1..+k). The final residual arrives **after November 22**, rather than never. `delay_stationary_within_cohort=True` means abrupt future recovery, deterioration, and weekday batching are not explicitly modeled. `finite_cohort_sampling=False` means the uncertainty concerns population delay fractions; no binomial layer is imposed on an unknown finite cohort size. Cross-metric dependence is unspecified because no combined cases-plus-deaths total is requested.

`n_scenarios=200000` per metric; seeds are **20261027** for cases and **20261028** for deaths. Quantiles use linear type-7 interpolation at 0.05, 0.10, …, 0.95, mapping to lo90, lo80, …, lo10, median, hi10, …, hi90. `fraction_decimal_places=3` applies only at CSV serialization. `scenario_balance_tolerance=1e-12` checks exact joint identities; `median_balance_tolerance=0.05` is a disclosed numerical acceptance rule for marginal median discrepancies, not a statistical uncertainty parameter. Quantiles do not add; none is modified to force balance. Independent midpoint integration uses 20,000 age points on 12 scenarios per metric, with tolerance 1e-7. The coherent count illustration and structural sensitivities below are calculated by the same survival function, not manually entered fractions.

CSV: [2026-10-27_full.csv](../forecasts/future_underreporting/2026-10-27_full.csv). Full-precision audit: [2026-10-27_reporting-delay-audit.json](2026-10-27_reporting-delay-audit.json).

## Computed results

| Metric | Missing at week end, median (90% interval) | Late +1 | Late +2 | Late +3 | Late +4 | After +4, median (90% interval) |
|---|---|---|---|---|---|---|
| cases | 0.688 (0.358–0.900) | 0.317 | 0.125 | 0.065 | 0.039 | 0.105 (0.004–0.463) |
| deaths | 0.804 (0.491–0.947) | 0.268 | 0.136 | 0.084 | 0.058 | 0.217 (0.014–0.645) |

All entries in that table are fractions of the original eventually reported occurrence cohort. Late columns are incremental; the last column arrives after four weeks.

| Metric | Still missing +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| cases | 0.349 | 0.212 | 0.145 | 0.105 |
| deaths | 0.533 | 0.377 | 0.281 | 0.217 |

## Reference-series arithmetic

| Metric | Week ending Oct 4 | Oct 11 | Oct 18 | Oct 19–24 (six days) | Prior matched six days | Matched change |
|---|---|---|---|---|---|---|
| cases | 487 | 463 | 486 | 412 | 389 | 5.9% |
| deaths | 224 | 233 | 221 | 239 | 180 | 32.8% |

Cases: October 19–24 daily increments are [85, 67, 61, 51, 60, 88]; maximum/median = 1.375. July 22 step = 369/839 of the July 20–26 additions = 44.0%.

Deaths: October 19–24 daily increments are [44, 41, 40, 30, 46, 38]; maximum/median = 1.136. July 22 step = 236/470 of the July 20–26 additions = 50.2%.

## Illustrative late counts, not a cohort-size estimate

The unknown eventual cohort size is N, so each implied count is N times its fraction. For context only, `context_scale_assumption` uses the observed six-day throughput × 7/6: no same-week-completeness divisor is used. This assumes stationary throughput and balanced cross-cohort inflow/outflow; it does not identify the occurrence cohort. Counts use the coherent representative path (parameter centers, averaged across disruption state), not products of unrelated marginal medians.

| Metric | Illustrative scale | Initially missing | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
|---|---|---|---|---|---|---|---|
| cases | 480.67 | 329.4 | 161.8 | 65.2 | 32.2 | 19.1 | 51.3 |
| deaths | 278.83 | 223.9 | 75.1 | 43.2 | 26.7 | 17.7 | 61.2 |

Coherent representative fractions (cases): `0.685368, 0.336516, 0.135580, 0.066899, 0.039689, 0.106684` (initial, late +1..+4, after +4).

Coherent representative fractions (deaths): `0.803077, 0.269314, 0.154851, 0.095722, 0.063609, 0.219580` (initial, late +1..+4, after +4).

## Sensitivity and validation

| Metric | Disruption probability | Missing median | After +4 median |
|---|---|---|---|
| cases | 0.0 | 0.670 | 0.094 |
| cases | 0.2 | 0.688 | 0.105 |
| cases | 0.4 | 0.706 | 0.117 |
| deaths | 0.0 | 0.791 | 0.199 |
| deaths | 0.2 | 0.804 | 0.217 |
| deaths | 0.4 | 0.817 | 0.237 |

| Metric | Delay multiplier, no disruption | Missing at parameter centers | After +4 |
|---|---|---|---|
| cases | 0.5 | 0.497 | 0.025 |
| cases | 1.0 | 0.668 | 0.094 |
| cases | 2.0 | 0.805 | 0.215 |
| deaths | 0.5 | 0.651 | 0.073 |
| deaths | 1.0 | 0.791 | 0.199 |
| deaths | 2.0 | 0.884 | 0.384 |

cases: maximum joint accounting error 9.71e-17; independent midpoint-quadrature error 2.94e-10; marginal-median identity discrepancies at +1..+4: 0.02119, 0.03305, 0.03516, 0.03635.

deaths: maximum joint accounting error 9.71e-17; independent midpoint-quadrature error 8.37e-11; marginal-median identity discrepancies at +1..+4: 0.00319, 0.02367, 0.03528, 0.04097.

All 400,000 scenarios pass bounds, monotonicity, and exact accounting to 1e-12. Serialized output passes the exact header, 18 unique required rows, Sunday endpoints, three-decimal formatting, ordered intervals, residual monotonicity at every quantile, and median accounting within the predeclared 0.05 tolerance. No marginal quantile is adjusted to force additivity. `--validate` regenerates and compares all 342 fraction cells, as well as every label.
