# DRC reporting-delay / backfill nowcast — 2026-11-03

This estimates population reporting-delay fractions **conditional on eventual confirmed reporting**. Cases are assigned to symptom-onset week; deaths to date-of-death week. Never-reported events are excluded. The results are judgmental scenario quantiles, not an empirically calibrated posterior or confidence interval: the mounted data do not identify a reporting-delay distribution. This is not a forecast of four weeks of notification counts.

## Frame and reproduction

`run-context.json` fixes the forecast date at **2026-11-03** and shared information cutoff at **2026-11-03T00:50:55Z**; `bundle-metadata.json` agrees. The cohort is **October 26–November 1, 2026**, ending the latest Sunday, **2026-11-01**. The latest qualifying reference-series date is **2026-10-31**, with **10,467 cumulative confirmed cases and 5,103 cumulative confirmed deaths**; both metrics have their latest value on that date. The four reporting weeks end **November 8, 15, 22 and 29**. Horizon 0 is November 1, not the anchor or issue date. Its one-day extension beyond the anchor is missing observation, not evidence of zero notifications.

Run `python reasoning/code/2026-11-03_reporting_delay.py` from `/work`. The standard-library-only [program](code/2026-11-03_reporting_delay.py) computes all fractions and descriptive arithmetic, writes the CSV, this Markdown (using the adjacent [evidence template](code/2026-11-03_reporting_delay_evidence.md)), and a JSON audit, then checks the results. Outputs use the next jointly free `_vN` suffix without overwriting earlier forecasts. Reproduce all saved labels and cells without writing another forecast with `python reasoning/code/2026-11-03_reporting_delay.py --validate forecasts/future_underreporting/2026-11-03_full.csv`. The audit stores parameters, full-precision quantiles, sensitivity results, arithmetic, prior CSV rows, and input/code/template/output SHA-256 hashes.

## Evidence and source discipline

All outbreak case/death figures in the calculations come from **`data/processed/DRC_numerical_data_daily.csv`**. Metadata and summaries only interpret that reference. Current-outbreak figures seen in external pages are not used. Summary indices below are zero-based. Public-source URLs identify the underlying reports; those mixed-content outbreak reports were not opened. Only separable population surveillance, reporting completeness, public response status and publication metadata were read; no biological or clinical implementation details enter the forecast. Frozen summaries include publications through November 2, all before the issue cutoff; November 3 access dates are not publication dates.

* **Reference provenance and conflict:** `data/processed/DRC_numerical_data_daily_metadata.json` attributes the October 31 anchor to [INSP SitRep 170](https://insp.cd/sitrep-n170-mve-bdbv-31-10-2026/), as of October 31, published November 1 according to the frozen summary history. The metadata's old top-level July check time does not override the frozen runtime availability. Its October 30 fallback retains a conflicting **5,372** cumulative deaths, whereas the reference CSV deliberately has a blank. This is not substituted into the series: doing so would imply a decline of **269** to the next day's 5,103. The valid reference difference is **5,103−5,026=77 deaths across October 29–31**, with no allocation of the missing day's actual reports. Source attribution for the conflicting entry: [INSP SitRep 169](https://insp.cd/sitrep-n169-mve-bdbv-30-10-2026/), as of October 30, published October 31. The metadata's October 11 alternative case total of 9,065 also differs from the retained reference 9,066; the reference controls. Historical parsing artifacts are not backlog releases.
* **Alert processing fluctuates:** `data/context-summaries/context_summary.json`, record 181, reports investigation coverage of **57.0% October 25, 95.9% October 26, 98.4% October 28, 99.0% October 29, and 78.7% October 30**. The last movement is **−20.3 percentage points**, but the contributing provinces differ (five on October 29, six on October 30), so this is not a controlled national trend. Corresponding reporting histories were published October 26–31, including [SitRep 169](https://insp.cd/sitrep-n169-mve-bdbv-30-10-2026/). Record 134 still identifies unverified alerts on October 27, but says all notified North Kivu alerts were verified October 30, while some investigations remained outstanding. Its older **626/2,074 = 30.2%** unverified-alert statistic on October 23 includes carry-over; it is an alert backlog, not a confirmed-event missing fraction. Source: [SitRep 162](https://insp.cd/sitrep-n162-mve-bdbv-23-10-2026/), published October 24. This supports heterogeneous delays and possible short catch-up, without measuring the national case/death backlog.
* **Incomplete reporting channels persist:** context record 18 gives contact follow-up of **86.6% October 31**, against **87.1% October 24**, and attributes continuing Tshopo disruption to strikes and assaults. Record 19 gives point-of-entry/control reporting completeness **87.1% October 31** versus **94% October 24**, with different coverage. Record 206 gives Bas-Uele completeness **10/22=45.5% October 27**, **11/22=50.0% October 28**, **16/22≈73% October 30**, and **14/22≈64% October 31**, citing connectivity, mobility and strike constraints. Record 150 notes missing Wamba follow-up data October 28 and connectivity-related omissions October 29. These channel measures are not converted into eventual-confirmed-event completeness. Sources are frozen histories for [INSP SitRep 166](https://insp.cd/sitrep-n166-mve-bdbv-27-10-2026/), published October 28, [SitRep 169](https://insp.cd/sitrep-n169-mve-bdbv-30-10-2026/), published October 31, and [SitRep 170](https://insp.cd/sitrep-n170-mve-bdbv-31-10-2026/), published November 1; October 24 comparison: [SitRep 163](https://insp.cd/sitrep-n163-mve-bdbv-24-10-2026/), published October 25.
* **Death-specific signal is qualitative and older:** context record 240 identifies delayed community-death alerts in Bas-Uele on October 4, with subsequent history through October 12, published October 13. Sources: [INSP SitRep 143](https://insp.cd/sitrep-n143-mve-bdbv-04-10-2026/), published October 5, and [SitRep 151](https://insp.cd/sitrep-n151-mve-bdbv-12-10-2026/), published October 13. This supports retaining a longer death-attribution tail as a prior judgment. Neither this nor the death/case ratio measures a national death-delay distribution.
* **New disruption, with uncertain national reach:** `data/web_research/effectiveness_summary.json` record 56 describes response interruption and staff departure in Bafwasende; records 57–58 describe a Tchomia work stoppage from October 29 and information-access barriers in Ituri. Sources: [Actualite.cd, October 31](https://actualite.cd/2026/10/31/tshopo-le-cte-de-bafwasende-incendie-avant-son-inauguration), [Bunia Actualité, November 1](https://buniaactualite.cd/ebola-inquietude-a-nia-nia-apres-les-violences-a-bafwasende/), [Tchomia report, October 30](https://buniaactualite.cd/tchomia-4-mois-darrieres-les-prestataires-du-cte-suspendent-les-activites/), and [information-access report, October 30](https://buniaactualite.cd/ebola-en-ituri-les-medias-reclament-leur-place-dans-la-riposte/). Record 51 retains the Nia-Nia surveillance suspension reported [October 24 by Radio Okapi](https://www.radiookapi.net/2026/10/24/actualite/sante/les-prestataires-de-la-riposte-contre-ebola-en-greve-nia-nia-pour) and [October 25 by Actualite.cd](https://actualite.cd/index.php/2026/10/25/ebola-en-ituri-impayes-depuis-aout-les-agents-de-la-riposte-decretent-une-greve), with unresolved October 22/23 start dates. Later social reposts do not supply independent confirmations. These are reports of interruption, not measured national delay effects.
* **Acceptance and governance:** `acceptance_summary.json` record 94 and `other_findings_summary.json` record 65 describe another Bafwasende attack October 31; accounts disagree about time and damage, with perpetrators/motives unestablished. The October 31 Actualite.cd source above and [Bunia Actualité](https://buniaactualite.cd/ebola-un-centre-de-traitement-attaque-a-bafwasende-une-semaine-apres-le-meurtre-dun-infirmier/) are the sources. Acceptance record 95 also contains a favorable local Nia-Nia assessment in the November 1 report above; no measured national acceptance trend follows. Other-findings record 67 reports a review held October 28–30 and subsequent decisions, with implementation unestablished: [Actualite.cd, November 2](https://actualite.cd/2026/11/02/ebola-en-rdc-la-riposte-evaluee-de-nouvelles-decisions-prises-revue-intra-action). These mixed signals favor a probabilistic disruption change rather than uniformly lengthening every scenario.
* **Other requested summary families:** directories were inventoried, including older dated run files. Histories in the current context, spread, NPI and pharma summary JSONs extend through **November 1**. Only publication/location metadata were read from mixed pharma entries, and no implementation details were used. Spread records 87–88 identify heterogeneous geographic reporting, including a Mahagi notification history through October 21 and a Yakoma entry without a resolved occurrence date; they do not provide a delay series. NPI/pharma metadata do not identify a national reporting-speed effect. No coefficient is inferred from those entries.
* **Mobility:** read `data/processed/README_bdbv2026_mobility_data.md` and inspected schemas, dimensions and date coverage of all **28 processed CSVs** below `data/raw/bdbv2026_mobility_data/data/`. The IDP weekly series ends **December 22, 2025**; relocation matrices concern March/April 2026; subscriber-presence windows end June 8. Road access is static and border averages have no dated averaging window. They cannot quantify October reporting speed. `mobility_delay_coefficient=0`; missing/redacted mobility cells are not interpreted as zeros.
* **Published forecasting context:** frozen `flexible_summary.json` record 131 describes [Epistorm's October 31 round](https://epistorm.github.io/EBV2026/forecast.html), targeting eventual confirmed onset-week totals; no external count projection is imported. Record 132 describes [InsightNet's modeling hub](https://github.com/InsightNet-US/BDBV-Modeling-Hub), accessed November 3, publication date unspecified. Its live [auxiliary-data documentation](https://raw.githubusercontent.com/InsightNet-US/BDBV-Modeling-Hub/main/auxiliary-data/README.md), checked November 3, describes onset/report delay records, but those records are not mounted here and a pre-cutoff data vintage was not established. They were not downloaded or used to import current-outbreak observations. The hub's Saturday-ended weeks also differ from this task's Sunday-ended cohorts. Live documentation is discovery context only, not evidence of numerical pre-cutoff completeness.
* **Statistical method background:** McGough et al., [*Nowcasting by Bayesian Smoothing*](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735), published **April 6, 2020**, accessed **November 3, 2026**. Its statistical discussion supports explicitly representing uncertain, potentially changing reporting delays. This is not a fitted NobBS model: the required occurrence/reporting history is unavailable. No disease-specific numerical delay parameter is borrowed from that paper.

## Right-truncation and identifiability

The latest reference point precedes cohort end by one day. November 1 is unobserved, not zero; ordinary delay probabilities are integrated through Sunday rather than automatically classifying every Sunday event as missing. The six observed days contain no conspicuous large one-day case release; death data include one two-day interval because October 30 is missing. Earlier July 22 changes are compatible with batching or reconciliation, but cannot be assigned to an occurrence cohort. Report-date additions mix multiple occurrence weeks, so stable additions neither prove completeness nor rule out a backlog.

The permitted evidence does **not** quantify a latest-week incomplete-epi-week flag for this reference series, onset-to-report or death-to-report gaps, the size/age composition of a national confirmed-event backlog, or the eventual size of this cohort. It also does not identify how changing confirmation capacity separates faster recent reporting from discovery of older backlog. Recent reporting coverage is heterogeneous and sometimes changes denominator. These constraints prevent fitting the delay distribution from aggregate totals or treating alert-processing percentages as missing confirmed fractions.

The reporting clock is entry into confirmed surveillance totals as of the reference date. Publication often occurs the following day, but event-level public-availability dates are unknown. `extra_publication_delay_days=0` preserves that as-of convention; it does not assert zero web-publication lag. If the intended clock were first public availability, an additional publication lag would be needed and is not estimated here.

## Prior comparison and update

Mounted prior: `prior_forecasts/future_underreporting/2026-10-27_full.csv` and `reasoning/2026-10-27_future-underreporting-full.md`. Its October 19–25 cohort used the October 24 anchor of **9,964 cases/4,841 deaths**. That anchor and the earlier October 4/11/18 endpoints cited in the prior remain unchanged in the current reference. Additions since that anchor are **503 cases and 262 deaths**, including **96/46** on the now-visible October 25 and **407/216** on October 26–31. They are reports from unknown occurrence cohorts. The prior's +1 week ends November 1, still beyond the current anchor; there is no observed cohort-specific backfill with which to score it.

The prior predicted initial missing medians **0.688 cases / 0.804 deaths**, +1 late medians **0.317 / 0.268**, and +1 residual medians **0.349 / 0.533**. These cannot be validated by dividing aggregate additions by those fractions. No complete prior daily data vintage or occurrence-by-vintage triangle is mounted, so checking cited historical endpoints is the extent of the revision comparison.

The routine/slow delay centers, mixture uncertainty and occurrence-time uncertainty are retained as priors, reconstructed from the prior's documented model, not copied CSV cells. **`disruption_probability` rises from 0.20 to 0.35**, while severity stays **1.5×**. This is a modest judgmental update for continuing Tshopo interruptions, new Tchomia stoppage, and Bas-Uele reporting gaps. The 0.35 probability is not an estimated affected-population share. Improved alert processing on several days and regular aggregate additions argue against a universal slowdown. Same-draw sensitivities below include the prior 0.20 law, no disruption, and 0.50 disruption; lack of identified backfill gives no basis to narrow the intervals.

## Joint model and named judgments

For each metric and scenario, eventual-report delay D follows a two-exponential mixture: routine mean f, slow mean s, slow-stream weight w. Every component is proper and finite, so the survival tends to zero: the residual after four weeks means very late reporting, never a never-reported mass. Death delay begins at date of death; no preceding illness duration is added.

| Parameter | Cases | Deaths | Basis |
| --- | --- | --- | --- |
| `routine_mean_days` | 5.5 | 9.0 | Prior judgment; regular notifications support a faster stream, exact means unmeasured. |
| `slow_mean_days` | 24.0 | 34.0 | Prior judgment for persistent access/reconciliation delays; older delayed-death alerts support a longer death tail. |
| `slow_weight` | 0.34 | 0.46 | Prior central mixture weights; not observed national shares. |
| `duration_log_sd` | 0.60 | 0.65 | Broad uncertainty in overall speed, greater for deaths. |
| `slow_excess_log_sd` | 0.42 | 0.47 | Additional uncertainty in the slow stream. |

Independent standard normals z, zt, zw, zg and uniform u are drawn per scenario. Let b=1.5 if u<0.35 and b=1 otherwise:

```text
c = exp(duration_log_sd*z)
f = b*routine_mean_days*c
s = b*c*[routine_mean_days
         + (slow_mean_days-routine_mean_days)*exp(slow_excess_log_sd*zt)]
w = logistic(logit(slow_weight) + 0.65*z + 0.45*zw)
g = 0 + 0.35*zg
```

`weight_congestion_logit_loading=0.65` correlates slower overall reporting with a larger slow share; `weight_independent_logit_sd=0.45` allows independent share uncertainty. `disruption_changes_slow_weight=False` avoids separately imposing an additional share penalty. `occurrence_week_log_growth_mean=0` and `occurrence_week_log_growth_sd=0.35` give a flat central occurrence week with uncertain growth: a central 90% start-to-end incidence ratio approximately **exp(±1.645×0.35)=0.562–1.778**. Notification growth is not substituted for onset growth. All these coefficients are scenario judgments, not empirical estimates.

For age A at Sunday end, use density proportional to exp(−gA/7) on A∈[0,7]. Define J(x)=(1−exp(−x))/x, J(0)=1. The exact integrated survival for week k is:

```text
S_k = (1-w)*exp(-7*k/f)*J(7/f+g)/J(g)
      + w*exp(-7*k/s)*J(7/s+g)/J(g),  k=0,1,2,3,4.
unreported_this_week       = S_0
late_report_fraction(+k)   = S_(k-1) - S_k
still_unreported_fraction = S_k
```

Thus each path obeys S0=Σ late(+1..+4)+S4 and Sk=S0−Σ late(+1..+k). `delay_stationary_within_cohort=True` excludes explicit future recovery dates or weekday batching; scenarios absorb uncertainty about persistence instead. `finite_cohort_sampling=False` reports population fractions without an extra finite-N sampling layer, because N is unknown. Cross-metric dependence is unspecified; no combined cases-plus-deaths quantity is produced.

There are **200,000 scenarios per metric**, with seeds **20261103/20261104**. Quantiles use linear type-7 interpolation at 0.05, 0.10, …, 0.95; `lo10/hi10` are 45th/55th percentiles and `lo90/hi90` are 5th/95th. Rounding to three decimals occurs only at serialization. Exact path identities use `scenario_balance_tolerance=1e-12`; marginal-median accounting uses a declared **0.05 absolute tolerance**, since medians need not add. No marginal quantile is adjusted. Independent midpoint integration uses **20,000 age bins** on **12 scenarios per metric**, with **1e-7** tolerance. All numerical and judgmental parameters are in the code's `P` dictionary; sensitivity choices and the illustrative count-scale assumption are also named there.

## Computed results


CSV: [2026-11-03_full.csv](../forecasts/future_underreporting/2026-11-03_full.csv).

| Metric | Initially missing (90% interval) | Late +1 | Late +2 | Late +3 | Late +4 | After +4 (90% interval) |
| --- | --- | --- | --- | --- | --- | --- |
| cases | 0.701 (0.369–0.906) | 0.315 | 0.127 | 0.068 | 0.041 | 0.114 (0.005–0.480) |
| deaths | 0.814 (0.502–0.951) | 0.260 | 0.135 | 0.085 | 0.059 | 0.232 (0.016–0.662) |

| Metric | Still missing +1 | +2 | +3 | +4 |
| --- | --- | --- | --- | --- |
| cases | 0.367 | 0.226 | 0.155 | 0.114 |
| deaths | 0.552 | 0.396 | 0.298 | 0.232 |


## Reference-series arithmetic


| Metric | Week Oct 4 | Oct 11 | Oct 18 | Oct 25 | Oct 26–31 | Oct 19–24 | Matched change |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cases | 487 | 463 | 486 | 508 | 407 | 412 | -1.21% |
| deaths | 224 | 233 | 221 | 285 | 216 | 239 | -9.62% |

cases: anchor 10467 on 2026-10-31; since the prior October 24 anchor, +503, including +96 on October 25. Latest interval increments: `[{"start": "2026-10-25", "end": "2026-10-26", "days": 1, "change": 81, "daily_average": 81.0}, {"start": "2026-10-26", "end": "2026-10-27", "days": 1, "change": 52, "daily_average": 52.0}, {"start": "2026-10-27", "end": "2026-10-28", "days": 1, "change": 81, "daily_average": 81.0}, {"start": "2026-10-28", "end": "2026-10-29", "days": 1, "change": 77, "daily_average": 77.0}, {"start": "2026-10-29", "end": "2026-10-30", "days": 1, "change": 63, "daily_average": 63.0}, {"start": "2026-10-30", "end": "2026-10-31", "days": 1, "change": 53, "daily_average": 53.0}]`. Maximum/median daily rate = 1.157; a two-day interval is averaged only for this descriptive statistic, never treated as observed daily data. July 22 increment 369/839 of July 20–26 additions = 44.0%.

deaths: anchor 5103 on 2026-10-31; since the prior October 24 anchor, +262, including +46 on October 25. Latest interval increments: `[{"start": "2026-10-25", "end": "2026-10-26", "days": 1, "change": 41, "daily_average": 41.0}, {"start": "2026-10-26", "end": "2026-10-27", "days": 1, "change": 32, "daily_average": 32.0}, {"start": "2026-10-27", "end": "2026-10-28", "days": 1, "change": 32, "daily_average": 32.0}, {"start": "2026-10-28", "end": "2026-10-29", "days": 1, "change": 34, "daily_average": 34.0}, {"start": "2026-10-29", "end": "2026-10-31", "days": 2, "change": 77, "daily_average": 38.5}]`. Maximum/median daily rate = 1.131; a two-day interval is averaged only for this descriptive statistic, never treated as observed daily data. July 22 increment 236/470 of July 20–26 additions = 50.2%.


## Illustrative counts


For an eventual cohort of size N, multiply each fraction by N. N is not observed. For scale only, the following uses the latest six-day report throughput × 7/6, assuming approximately stationary throughput and balanced inflow/outflow across cohorts. It uses a coherent path at parameter centers, averaged over disruption state; it is not an estimated occurrence-cohort size, and does not divide notification increments by same-week completeness.

| Metric | Illustrative N | Initially missing | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cases | 474.83 | 331.5 | 157.3 | 66.0 | 33.3 | 19.8 | 55.1 |
| deaths | 252.00 | 204.6 | 65.8 | 38.8 | 24.4 | 16.4 | 59.2 |


## Sensitivity and validation


| Metric | Disruption probability | Missing median | After +4 median |
| --- | --- | --- | --- |
| cases | 0.0 | 0.669 | 0.094 |
| cases | 0.2 | 0.688 | 0.105 |
| cases | 0.35 | 0.701 | 0.114 |
| cases | 0.5 | 0.715 | 0.123 |
| deaths | 0.0 | 0.791 | 0.200 |
| deaths | 0.2 | 0.804 | 0.218 |
| deaths | 0.35 | 0.814 | 0.232 |
| deaths | 0.5 | 0.823 | 0.248 |

The 0.20 scenario recreates the prior parameter law using the current common random draws; it isolates the effect of changing disruption probability from Monte Carlo variation. Structural sensitivities below scale both delay means at parameter centers, without disruption:

| Metric | Duration multiplier | Missing | After +4 |
| --- | --- | --- | --- |
| cases | 0.5 | 0.497 | 0.025 |
| cases | 1.0 | 0.668 | 0.094 |
| cases | 2.0 | 0.805 | 0.215 |
| deaths | 0.5 | 0.651 | 0.073 |
| deaths | 1.0 | 0.791 | 0.199 |
| deaths | 2.0 | 0.884 | 0.384 |

cases: maximum scenario accounting error 9.71e-17; independent integration error 4.47e-10; unrounded marginal-median discrepancies at +1..+4: 0.01897, 0.03249, 0.03498, 0.03609.

deaths: maximum scenario accounting error 9.71e-17; independent integration error 3.47e-10; unrounded marginal-median discrepancies at +1..+4: 0.00220, 0.02255, 0.03529, 0.04176.

All 400,000 scenario paths pass bounds, survival monotonicity and accounting within 1e-12. The CSV passes exact header, 18 unique rows, date/horizon labels, three-decimal fractions, interval nesting, survival monotonicity at all 19 quantiles, and median accounting within the disclosed 0.05 tolerance. No quantile is adjusted to force additivity. `--validate` recomputes and compares every label and all 342 fraction cells.
