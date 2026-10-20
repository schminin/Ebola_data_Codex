# DRC reporting-delay / backfill nowcast, issued 2026-10-20

This is a population-level scenario nowcast conditional on eventual confirmed reporting. The denominator excludes never-reported events. Cases belong to their symptom-onset week and deaths to their date-of-death week. It is neither a four-week forecast of total notifications nor an estimate of overall ascertainment. The intervals express judgmental delay uncertainty; the available data cannot identify or calibrate the delay distribution.

## Frozen frame and reproducibility

The runtime contract fixes the forecast date at **2026-10-20** and the information cutoff at **2026-10-20T00:35:36Z**. The current occurrence week is **October 12–18, 2026**, ending Sunday **2026-10-18**. The latest qualifying reference row is also **2026-10-18**, with **9,552 cumulative confirmed cases and 4,602 cumulative confirmed deaths**. The October 18 report was published October 19, before the cutoff. Horizons +1 through +4 end October 25, November 1, November 8 and November 15. These are also the horizon dates; no extra horizon-date column is added.

The program [2026-10-20_reporting_delay.py](code/2026-10-20_reporting_delay.py) computes every forecast value, writes the CSV, audit JSON and this document, and validates the result. Run `python reasoning/code/2026-10-20_reporting_delay.py` from `/work`; it chooses the next jointly free `_vN` suffix on reruns. To reproduce all 342 fraction cells without writing another version, run `python reasoning/code/2026-10-20_reporting_delay.py --validate forecasts/future_underreporting/2026-10-20_full.csv`. The evidence template is `reasoning/code/2026-10-20_reporting_delay_evidence.md`. Both scripts and data use Python's standard library only. Numerical results and exact output links appear below.

## Evidence, eligibility and source provenance

All current-outbreak counts and arithmetic use `data/processed/DRC_numerical_data_daily.csv`. The metadata and frozen summaries interpret this reference; no web count replaces it. All incorporated publications are dated October 19 or earlier. Frozen web summaries sometimes record an October 20 access date without a time; their eligible publication dates and presence in the frozen mount, rather than an assumed access hour, establish availability. Newly browsed material was restricted to a pre-cutoff statistical-method paper. Only safe population-surveillance and response-context portions of mixed summaries were selected; no operational biological or clinical material was used. Array indices below are zero-based.

1. **Reference and source disagreements.** `data/processed/DRC_numerical_data_daily_metadata.json` attributes the October 18 endpoint to [INSP SitRep 157](https://insp.cd/sitrep-n157-mve-bdbv-18-10-2026/), as of October 18, published October 19 according to summary histories. The metadata records a one-case discrepancy on October 11: reference/GitHub **9,066**, alternate parser **9,065**. The reference **9,066** is retained, so this week's addition is **486**, not **487**. October 7–8 confirmed fields remain blank, not zero. Implausible alternate parser outputs of 4 cases and 2 deaths for several earlier October dates are not used; the processed reference takes precedence. Historical August source overrides and `data/processed/outdated_INSP_reports.csv` document reconciliation/document replacement but do not provide an occurrence-by-report-vintage triangle. Metadata's stale top-level check date is not the information cutoff.
2. **Newest surveillance context.** `data/context-summaries/context_summary.json` histories extend through October 19. Record 18 reports national contact follow-up of 79.1% on October 16, 80.0% October 17 and 76.9% October 18, below its stated 95% target; the last day has particularly weak follow-up in Ituri (69.9%) and Bunia (26.0%). These are follow-up indicators, not completeness estimates for this forecast's cohort. Record 134 reports North Kivu community alerts at 40.5%, 40.9%, 57.2% and 86.5% of the expected level on October 15–18, and delayed responses to point-of-control alerts on October 13–17. Changes in expected-alert coverage cannot be mapped directly to confirmed-event delay probabilities. Record 150 describes connectivity-related missing reporting in Haut-Uele. Record 206 describes continuing connectivity and transport constraints in Bas-Uele. Record 265 reports South Ubangi alert data absent October 17 even though follow-up data had resumed.
3. **Counter-signals and uncertainty.** Context record 28 says Ituri alert data were supplied again on October 12; investigation coverage among reporting provinces was 98.7% October 18, with outstanding investigations in Nyankunde and Mongbwalu. Record 181 gives October 16 alert verification of 99.1% and investigation of 96.8% among reporting provinces. Record 19 reports October 18 point-of-entry/control reporting completeness of 92.5%. Those indicators condition on particular channels and notified alerts; they do not prove rapid reporting among all eventually confirmed events. Record 17 flags conflicting direction-of-change descriptions and unreconciled investigation totals on October 13 and 16. Improved reporting scope relative to the prior week argues against automatically lengthening all delays.
4. **Deaths and access.** Context record 240 explicitly describes low and delayed community-death alerts in Bas-Uele on October 4; its history was updated through the October 12 report, published October 13. The specific delayed-death finding is older evidence, not a newly measured October 18 delay. Records 126 and 320 describe response-access/security obstacles during the latest week. These support a persistent tail and more uncertainty for retrospective death attribution. Geographic reassignment of deaths already included in national totals is not national death backfill. No numerical increase is imposed merely because these problems remain documented.
5. **Other newest summaries.** `data/spread-summaries/spread_summary.json` records 83–84 identify Nord Ubangi/Wapinda as newly affected in the October 16 report, published October 17; the highlighted September introduction date conflicts with the October daily narrative. This is evidence of geographic heterogeneity, not a resolved introduction date or a numerical count adjustment. `data/npi-summaries/npi_summary.json` and `data/pharma-summaries/pharma_summary.json` histories both extend through October 19. Safe response-status fields and publication metadata were screened; no intervention efficacy, clinical content or biological implementation details enter the calculation. They supply no usable occurrence-to-report distribution.
6. **Frozen public context, not numerical delay measurements.** `data/web_research/acceptance_summary.json` record 77 contains an attributed concern about low service use and complacency in Tchomia ([Forum des As](https://www.forumdesas.cd/ituri-les-autorites-sanitaires-appellent-la-population-de-tchomia-au-respect-strict-des-mesures-de), published October 15, accessed October 20 as recorded); record 78 describes an appeal to stop attacks on response staff ([ACP](https://acp.cd/science-sante-environnement/ebola-les-jeunes-de-kisangani-interdits-de-sattaquer-aux-agents-de-la-riposte/), October 16, recorded access October 20); record 79 describes stigma without a prevalence or delay estimate ([Africanews](https://www.africanews.com/2026/10/19/dr-congo-ebola-outbreak-deepens-mental-health-crisis-amid-stigma-and-conflict/), October 19, recorded access October 20). `effectiveness_summary.json` record 42 describes mixed provincial trends and expanding geographic reach ([DW](https://amp.dw.com/en/ebola-kenya-cases-rise-to-8-spreads-to-8th-congo-province/a-79694614), October 19, recorded access October 20), not an identified intervention effect. Record 50 describes a locally reported interruption in confirmations, without proving the absence of undetected transmission ([Radio Okapi](https://www.radiookapi.net/journal-journal-francais/journal-soir-859), October 15, recorded access October 20). `other_findings_summary.json` record 52 describes reported accreditation restrictions without measuring resulting disruption ([AP via ABC News](https://abcnews.com/amp/International/wireStory/millions-dollars-unaccounted-ebola-response-officials-137386655), October 19, recorded access October 20). Record 55 describes financing announcements without establishing receipt or expenditure ([Ouragan](https://www.ouragan.cd/2026/10/ebola-la-banque-mondiale-decaisse-encore-80-millions-usd), October 16, recorded access October 20). None justifies a quantified change in reporting speed.
7. **Existing forecast context.** `data/web_research/flexible_summary.json` record 121 summarizes Abbott and Funk's author-hosted [BVDOutbreakSize manuscript](https://epiforecasts.io/BVDOutbreakSize/dev/paper/), dated October 16, recorded access October 20. Its high-level finding is that outbreak-size uncertainty remains limited by poorly informed ascertainment and delay assumptions. Its outbreak-size estimates are not imported into this reporting-delay task; no numerical current-outbreak figure is taken from the website. This is a frozen summary citation, not a claim to have inspected its full manuscript.
8. **Mobility.** Read `data/processed/README_bdbv2026_mobility_data.md` and inspected all 28 processed CSVs in `data/raw/bdbv2026_mobility_data/data/`. IDP weekly data end December 22, 2025; relocation matrices describe March/April 2026; the latest subscriber-presence product ends June 8; road matrices are static; the border product lacks a dated averaging window. Missing/redacted values are not zero. These data show heterogeneous accessibility but cannot measure October reporting delays. No mobility-to-delay coefficient is applied.
9. **Statistical method.** McGough et al., [*Nowcasting by Bayesian Smoothing*](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735), published April 6, 2020, web accessed October 20, 2026. Its public abstract and statistical description support representing reporting delays and uncertainty explicitly and recognizing that delays may change over time. This calculation does not implement NobBS: the repository lacks the occurrence/reporting triangle needed to estimate its delay mechanism. No disease-specific numerical delay parameter is borrowed from this paper.

## Reporting signal and prior comparison

The series indexes as-of/report dates, not occurrence dates. October 18 is present, so there is no missing final calendar day in the latest report-date week; occurrence-week right truncation still exists. Public release can follow the as-of day, and the data do not separate event-to-internal-notification delay from the subsequent publication lag. The model's report clock means entry in confirmed surveillance reporting; there is no empirically identified extra publication-day adjustment. No explicit latest-week incomplete-epi-week flag was found in the selected evidence.

Recent weekly additions and daily diagnostics are computed below. The October 12–18 changes are +5.0% for cases and −5.2% for deaths relative to October 5–11. The seven daily increments are 78/68/65/71/67/40/97 cases and 29/31/37/32/26/25/41 deaths. The maximum day is only 1.43 times the median for cases and 1.32 times for deaths; this does not demonstrate a major new backlog release. A much larger historical step on July 22 was 369 cases and 236 deaths, representing 44.0% and 50.2% of that report week's additions. Without occurrence dates, even that step is batching/reconciliation-compatible evidence, not a measured delayed-cohort fraction. The October 6–9 increase spans three days because October 7–8 fields are missing; it must not be labelled a one-day dump. Neither the age distribution of pending reports nor effects of changes in confirmation capacity can be inferred from these aggregates.

The mounted prior files are `prior_forecasts/future_underreporting/2026-10-13_full.csv` and `reasoning/2026-10-13_future-underreporting-full.md`. They used the October 5–11 occurrence cohort and an October 10 anchor of 8,978 cases/4,336 deaths. The current series retains that anchor and the prior's cited Sunday endpoints unchanged. It now adds October 11 totals of 9,066/4,381, increases of 88/45, followed by **486/221** report additions during the earlier cohort's +1 week. Those reports cannot be assigned to that cohort. The prior forecast's +1 late medians (0.320 cases/0.276 deaths) and residual medians (0.328/0.511) therefore remain unscoreable; no realized cohort completeness, coverage or calibration error can be claimed.

**Update decision:** keep the prior delay-parameter distributions, including the distinct death tail. Ordinary-sized additions and resumed Ituri reporting provide no clear evidence for a further deterioration; weak follow-up, intermittent reporting and access constraints provide no clear evidence for shortening the tail. This avoids an unsupported weekly accumulation of qualitative penalties. New results are recomputed for the new cohort with new Monte Carlo seeds; small headline differences from the prior are simulation variation, not a fitted change. The new complete-week report throughput replaces the prior partial-week scale only for illustrative counts.

## Joint delay model and named judgments

Conditional on eventual confirmed reporting, delay D is a mixture of two exponentials: a routine stream with mean f and a persistent-delay stream with mean s and probability w. Both components are finite almost surely; survival tends to zero, so the tail does not contain never-reported events. For deaths the delay begins at death, with no prior illness duration added.

| Named parameter | Cases | Deaths | Interpretation and basis |
|---|---:|---:|---|
| `routine_mean_days` | 5.5 | 9.0 | Retained prior scenario centers; regular reporting and high verification among received alerts support a routine stream. No measured current delay supports these exact values. |
| `slow_mean_days` | 24.0 | 34.0 | Retained prior centers for access/reconciliation delays; older explicit delayed-death evidence supports the longer death tail. |
| `slow_weight` | 0.34 | 0.46 | Retained prior mixture shares; geographic heterogeneity supports a mixture but does not identify these shares. |
| `duration_log_sd` | 0.60 | 0.65 | Broad uncertainty in common reporting speed, greater for death attribution. |
| `slow_excess_log_sd` | 0.42 | 0.47 | Additional tail uncertainty, retained from the prior. |
| `WEEKLY_PARAMETER_UPDATE` | 0 | 0 | No identifiable directional delay change in the new evidence. |

Each scenario draws independent standard normals z, zt, zw and zg, and uses:

```text
c = exp(duration_log_sd * z)
f = routine_mean_days * c
s = f + (slow_mean_days - routine_mean_days) * c * exp(slow_excess_log_sd * zt)
w = logistic(logit(slow_weight) + WEIGHT_CONGESTION_LOGIT_LOADING*z
             + WEIGHT_INDEPENDENT_LOGIT_SD*zw)
g = OCCURRENCE_WEEK_LOG_GROWTH_MEAN + OCCURRENCE_WEEK_LOG_GROWTH_SD*zg
```

`WEIGHT_CONGESTION_LOGIT_LOADING=0.65` correlates longer delays with a larger slow-stream share; `WEIGHT_INDEPENDENT_LOGIT_SD=0.45` allows extra composition uncertainty. These are unmeasured prior judgments. `OCCURRENCE_WEEK_LOG_GROWTH_MEAN=0` and `...SD=0.35` give a flat central occurrence week but allow a central 90% start-to-end incidence ratio of approximately 0.562–1.778. Report-date growth is not substituted for occurrence-date growth. `DELAY_FAMILY=two_exponential_mixture` and `DELAY_STATIONARY_FOR_COHORT=True` are structural assumptions: weekday batching and abrupt future access changes are not explicitly modelled. `CONDITION_ON_EVENTUAL_REPORTING=True` excludes a never-reporting mass. Fractions are population expectations conditional on each scenario, with no finite-cohort binomial layer because the eventual cohort size is unknown.

Let A be occurrence age at the end of Sunday, with density proportional to exp(−g A/7) over [0,7]. Put J(x)=(1−exp(−x))/x, with J(0)=1. The survival of reports at the end of horizon k is:

```text
S_k = (1-w)*exp(-7*k/f)*J(7/f+g)/J(g)
    + w*exp(-7*k/s)*J(7/s+g)/J(g), k=0,1,2,3,4

unreported_this_week = S_0
late_report_fraction(+k) = S_(k-1) - S_k
still_unreported_fraction(+k) = S_k
```

Consequently, every joint scenario obeys S_0=sum(late_1..late_4)+S_4 and S_k=S_0−sum(late_1..late_k), with nonnegative increments and monotonically decreasing residuals. The +4 residual is the fraction arriving after November 15, not never arriving. This is a mixture of individual-event delay distributions averaged across occurrence times, not a direct assignment of forecast fractions.

`N_SCENARIOS=200000` per metric; fixed seeds are 20261020 and 20261021. Empirical quantiles use linear interpolation (type 7) at probabilities 0.05,0.10,...,0.95, mapped to lo90,...,lo10,median,hi10,...,hi90. Rounding to three decimals occurs only on CSV serialization. The audit retains all full-precision quantiles, model parameters, central coherent paths, input/output/code hashes, sensitivity results and validation errors. Quantile columns do not add because they summarize different scenario orderings; the predeclared `MEDIAN_BALANCE_TOLERANCE=0.05` applies only to approximate marginal-median balance, while scenario balance uses 1e-12.

## Count interpretation and limits

For any eventual occurrence-cohort denominator N, implied late counts are N times the scenario fractions. N is unobserved. The named `CONTEXT_SCALE_ASSUMPTION=latest_full_week_report_throughput_as_stationary_cohort_scale` supplies only illustrative scales of **486 case-equivalents and 221 death-equivalents**, computed from the reference's latest weekly additions. These are not estimated cohort denominators and are not divided by same-week completeness: current reports include older cohorts. Counts below multiply these scales by the coherent central-parameter path, so they balance exactly before rounding. They do not predict all reports arriving in future weeks.

The permitted evidence cannot measure current onset-to-report or death-to-report gaps, this occurrence week's observed denominator, the size or age of a national backlog, a latest-week national late fraction, or a separate delay effect of confirmation-capacity expansion. Capacity changes can accelerate recent reports while releasing older ones; incidence changes confound both. Restored reporting channels and changing denominator coverage further complicate comparisons. The unverified timing of actual public release means public-availability backfill cannot be separately identified. Historical mobility does not resolve these gaps. Neither the mounted prior nor current totals permits retrospective cohort scoring. Structural sensitivity below halves/doubles the central means (`SENSITIVITY_SPEED_FACTORS=0.5,1,2`), holding central mixture shares and slope fixed; those are alternative centers, not calibrated confidence limits.

## Computed outputs and validation

The following tables and checks are generated directly by the program, not manually entered forecast values.


CSV: [2026-10-20_full.csv](../forecasts/future_underreporting/2026-10-20_full.csv). Audit: [2026-10-20_reporting-delay-audit.json](2026-10-20_reporting-delay-audit.json).

| Report week ending | Case additions | Death additions |
|---|---:|---:|
| 2026-09-13 | 572 | 284 |
| 2026-09-20 | 475 | 222 |
| 2026-09-27 | 383 | 192 |
| 2026-10-04 | 487 | 224 |
| 2026-10-11 | 463 | 233 |
| 2026-10-18 | 486 | 221 |

| Metric | Initially missing: median (90% interval) | Late +1 / +2 / +3 / +4 medians | Residual +2 | Residual +4: median (90% interval) |
|---|---|---|---:|---|
| cases | **0.671 (0.343–0.890)** | 0.320 / 0.122 / 0.062 / 0.036 | 0.195 | 0.094 (0.003–0.434) |
| deaths | **0.790 (0.472–0.942)** | 0.277 / 0.135 / 0.083 / 0.057 | 0.353 | 0.199 (0.011–0.619) |

The median share of initially missing reports recovered, computed **within each scenario before taking the median**, is:
- cases: +1/+2/+4 = 0.511/0.706/0.858.
- deaths: +1/+2/+4 = 0.355/0.552/0.747.

Coherent central-parameter PMFs `[on time,+1,+2,+3,+4,after +4]` (these are **not** marginal medians):
- cases: `[0.331758, 0.343383, 0.131008, 0.062715, 0.037005, 0.094131]`.
- deaths: `[0.208951, 0.280241, 0.156173, 0.094070, 0.061386, 0.199179]`.

| Illustrative count scale | Initially missing | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
|---|---:|---:|---:|---:|---:|---:|
| 486 cases-equivalents | 324.8 | 166.9 | 63.7 | 30.5 | 18.0 | 45.7 |
| 221 deaths-equivalents | 174.8 | 61.9 | 34.5 | 20.8 | 13.6 | 44.0 |

| Metric | Half means: S0 / S4 | Central: S0 / S4 | Double means: S0 / S4 |
|---|---|---|---|
| cases | 0.497 / 0.025 | 0.668 / 0.094 | 0.805 / 0.215 |
| deaths | 0.651 / 0.073 | 0.791 / 0.199 | 0.884 / 0.384 |

All 400,000 joint scenarios pass the fraction bounds, survival ordering and accounting identities at every horizon. Maximum absolute scenario error: 1.8e-16. Independent midpoint quadrature maximum error: 8.03e-09 (tolerance 1e-07).

The serialized file passes the exact header, 18 unique rows, valid metric/quantity/horizon combinations, Sunday endpoints, three-decimal fractions, ascending quantile order, and non-increasing residuals at every quantile no larger than the initial missing fraction.
For cases, the unrounded median identity discrepancies at +1/+2/+3/+4 are 0.02369/0.03333/0.03499/0.03621; all are within the declared 0.05 tolerance. No quantile was altered to force marginal additivity.
For deaths, the unrounded median identity discrepancies at +1/+2/+3/+4 are 0.00375/0.02449/0.03489/0.03951; all are within the declared 0.05 tolerance. No quantile was altered to force marginal additivity.

The `--validate` mode recomputes every fraction from the fixed seeds and verifies all 342 serialized cells, input/code/template/CSV hashes, the joint identities and analytic integration. The audit preserves every unrounded quantile for exact tracing.
