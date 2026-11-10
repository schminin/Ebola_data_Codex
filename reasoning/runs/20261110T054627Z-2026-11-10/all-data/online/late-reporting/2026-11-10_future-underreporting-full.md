# DRC reporting-delay / backfill nowcast — 2026-11-10

These are population fractions **conditional on eventual reporting as confirmed**. Cases belong to their symptom-onset week; deaths belong to their date-of-death week. Never-reported events are excluded. The intervals are central **judgmental scenario intervals**, not empirically calibrated confidence or posterior intervals. Aggregate notification totals do not identify an occurrence-to-report delay distribution.

**Frame and reproduction**

The runtime files `run-context.json` and `bundle-metadata.json` fix the forecast date at **2026-11-10** and information cutoff at **2026-11-10T06:09:12Z**. The target cohort is **November 2–8, 2026**, ending the latest Sunday, **2026-11-08**. The anchor is **2026-11-07**, with **10,920 cumulative confirmed cases and 5,323 cumulative confirmed deaths**, both observed on that date in `data/processed/DRC_numerical_data_daily.csv`. Reporting weeks +1 through +4 end **November 15, November 22, November 29 and December 6**. Horizon 0 refers to November 8, not the issue date or anchor.

Run `python reasoning/code/2026-11-10_reporting_delay.py` from `/work`. The [standard-library program](code/2026-11-10_reporting_delay.py) computes all fractions, reference arithmetic, sensitivities and illustrative counts, and generates the CSV, this reasoning file from its [evidence template](code/2026-11-10_reporting_delay_evidence.md), and a JSON audit. It uses the next jointly free `_vN` suffix on reruns. To reproduce every label and all 342 fraction cells without writing another forecast, run `python reasoning/code/2026-11-10_reporting_delay.py --validate forecasts/future_underreporting/2026-11-10_full.csv`. The audit contains full-precision quantiles, named parameters, prior CSV rows, arithmetic and SHA-256 hashes of inputs, code, template and outputs.

**Evidence, sources and cutoff discipline**

All current-outbreak case and death counts used in calculations come from `data/processed/DRC_numerical_data_daily.csv`. The summary files interpret the reference series; they never replace it. Only separable population-surveillance and response-access findings were used. Clinical or biological implementation content was excluded; original mixed-content outbreak reports were not opened. Zero-based indices identify summary records below.

The current context, spread, NPI and pharma summaries have dated report histories through **November 8**; effectiveness, acceptance and other findings include relevant publications through **November 9**. These publications precede the cutoff. November 10 access dates in frozen web-research records are access metadata, not publication dates; the runtime manifest establishes availability of the frozen inputs. Undated sources and live current-outbreak data were not used to supply numerical evidence.

* **Reference provenance and disagreements.** `data/processed/DRC_numerical_data_daily_metadata.json` identifies the anchor's [INSP SitRep 177](https://insp.cd/sitrep-n177-mve-bdbv-07-11-2026/), as of November 7, published November 8 according to the frozen summary history. Metadata retains a November 6 parser alternative of 10,879 cases versus the reference's **10,878**; the reference controls. Source: [INSP SitRep 176](https://insp.cd/sitrep-n176-mve-bdbv-06-11-2026/), as of November 6, published November 7. The October 30 death field, described as missing in the prior reasoning, now has **5,058** in the reference; the metadata's rejected parser value is **5,372**. The current series therefore supplies 32 deaths on October 30 and 45 on October 31, adding to the previously visible two-day difference of 77. This is a repaired historical daily field, not evidence of 314 delayed deaths. Source: [INSP SitRep 169](https://insp.cd/sitrep-n169-mve-bdbv-30-10-2026/), as of October 30, published October 31. The retained October 11 case value of 9,066 versus parser alternative 9,065 is also a parsing disagreement, not cohort backfill. The metadata's old top-level July timestamp does not override its newer dated entries or the runtime manifest.
* **Worsening surveillance coverage, with changing denominators.** `data/context-summaries/context_summary.json` record 18 gives contact follow-up of **86.6% October 31**, **82.6% November 5**, **75.4% November 6** and **69.8% November 7**. Changes are −16.8 percentage points from October 31 and −12.8 from November 5. South Ubangi is missing on the latest dates; Bafwasende remains excluded because activities are suspended for insecurity. These are heterogeneous channel indicators, not the fraction of eventual confirmed events already reported. November 7 coverage varies substantially across reporting provinces. Sources: [SitRep 170](https://insp.cd/sitrep-n170-mve-bdbv-31-10-2026/), published November 1, and SitReps [176](https://insp.cd/sitrep-n176-mve-bdbv-06-11-2026/) and [177](https://insp.cd/sitrep-n177-mve-bdbv-07-11-2026/), published November 7 and 8.
* **Some processing continues promptly, while reporting channels remain incomplete.** Context record 181 says **92.3% of notified alerts were verified on November 6**, a 7.7 percentage-point verification gap, while the surveillance narrative says all validated suspected events were investigated. This supports a functioning routine stream alongside delays, not a national confirmed-event completeness estimate. Context record 206 reports Bas-Uele point-of-control completeness of **59% November 3, 55% November 4 and 50% November 5**, with persistent strike, connectivity and mobility constraints. Record 134 reports incomplete North Kivu data submission on November 3–4. These findings are in the frozen INSP histories published November 4–7; the latest national verification finding is in [SitRep 176](https://insp.cd/sitrep-n176-mve-bdbv-06-11-2026/), published November 7. Point-of-entry completeness is a reporting-channel proxy with a different denominator from confirmed cases; its percentage is never substituted for the requested fraction.
* **Death attribution deserves a longer tail, but its size remains a judgment.** Context record 156 explicitly identifies weak death-alert notification in Tshopo on **November 6**; record 234 describes threats against response teams in the same report. Source: [SitRep 176](https://insp.cd/sitrep-n176-mve-bdbv-06-11-2026/), published November 7. Context record 240 retains an earlier finding of delayed community-death alerts in Bas-Uele on October 4: [SitRep 143](https://insp.cd/sitrep-n143-mve-bdbv-04-10-2026/), published October 5. Weak notification can affect both delay and permanent ascertainment. Here it supports uncertainty about timing only among eventual confirmed reports; no never-reported mass is added.
* **Additional interruption during the target week.** `data/web_research/effectiveness_summary.json` record 65 reports that violence displaced residents, including monitored contacts, and suspended planned response activities on **November 6**; resumption was not established. The sources relay the same WHO account and are not independent confirmations: [Actualite.cd, November 8](https://actualite.cd/index.php/2026/11/08/ebola-en-rdc-le-meilleur-remede-cest-la-paix-le-dg-de-loms-alerte-sur-les-consequences) and [CongoJournal, November 9](https://congojournal.com/articles/11543/ebola-loms-sinquiete-des-attaques-armees-contre-les-structures-sanitaires-dans-les-zones-touchees-par-lepidemie). `other_findings_summary.json` records 73–75 retain timing discrepancies and uncertain attribution of related security incidents; none is converted into Ebola death counts. Context record 543 provides a contemporaneous disruption signal in [SitRep 176](https://insp.cd/sitrep-n176-mve-bdbv-06-11-2026/), published November 7.
* **Acceptance, governance and conflicting scope.** `acceptance_summary.json` record 101 reports a localized resistance/security incident, with perpetrators unresolved; it does not measure national sentiment. Source: [Actualite.cd, November 7](https://actualite.cd/index.php/2026/11/07/rdc-des-tirs-darmes-entendus-lors-dune-tentative-dincendie-dun-centre-de-traitement). `other_findings_summary.json` record 67 and effectiveness record 60 describe decisions from the October 28–30 response review, without established implementation or measured reporting-speed improvement: [Actualite.cd, November 2](https://actualite.cd/2026/11/02/ebola-en-rdc-la-riposte-evaluee-de-nouvelles-decisions-prises-revue-intra-action). Other-findings records 80–81 describe unresolved geography/cutoff and case-status differences in external tallies: [Scoop Afrique, November 4](https://www.scoop-afrique.com/articles/ebola-en-rdc-saturation-a-beni-deces-communautaires-a-bunia). Those tallies are omitted and cannot override the DRC reference.
* **Other requested summary families.** Directory inventories included older dated run files as well as the current summary JSONs. Permitted portions and metadata of `data/spread-summaries/spread_summary.json` and `data/npi-summaries/npi_summary.json` were inspected. Geographic histories and ongoing surveillance activity do not provide an occurrence/report triangle or quantified national speed change. `data/pharma-summaries/pharma_summary.json` was inspected at publication/location-metadata level only, including its newest November 8 entry; no implementation content or delay coefficient was extracted. A high-level capacity statement in NPI record 5 has undated WHO publication metadata, and does not establish realized turnaround or backlog clearance. It is not used quantitatively. No safe, dated, comparable series identifies how capacity expansion separates faster recent reporting from discovery of old backlog.
* **Mobility has no current delay calibration.** Read `data/processed/README_bdbv2026_mobility_data.md` and inspected schemas, dimensions and date coverage of all **28 processed CSVs** under `data/raw/bdbv2026_mobility_data/data/`. IDP weekly observations end December 22, 2025; relocation snapshots concern March/April 2026; subscriber-presence windows end June 8. Road access is static and border averages lack a dated averaging window. These cannot quantify November reporting speed. `mobility_delay_coefficient=0`; missing/redacted values are not zeros and no cross-border projection is included.
* **Forecasting context.** Frozen `data/web_research/flexible_summary.json` record 131 describes [Epistorm's October 31 round](https://epistorm.github.io/EBV2026/forecast.html), published October 31 and accessed November 3, with eventual confirmed onset-week totals as its target. This supports distinguishing cohort totals from notification counts; no forecast count or numerical delay estimate is imported. Record 132 describes an auxiliary-data hub with unspecified publication date; those current-outbreak data were not fetched or substituted for the repository.
* **Public statistical-method research.** A bounded web search and the [PubMed abstract of McGough et al., *Nowcasting by Bayesian Smoothing*](https://pubmed.ncbi.nlm.nih.gov/32251464/) were consulted on **November 10, 2026**; publication date **April 6, 2020**, DOI [10.1371/journal.pcbi.1007735](https://doi.org/10.1371/journal.pcbi.1007735). The paper supports explicitly representing reporting delays and allowing their distribution to vary. This is not a fitted NobBS analysis: the required occurrence/report history is unavailable. No disease-specific numerical parameter is borrowed from the paper.

**Right-truncation and observed arithmetic**

The reference stops one day before the target Sunday. The missing November 8 observation is not zero notifications. November 2 is also absent, so November 1–3 supplies a two-day interval; no daily values are fabricated. Differences between cumulative endpoints below are report-date additions, not occurrence-week incidence.

Cases: **10,920−10,532=388** additions during November 2–7, compared with **10,467−10,060=407** during October 26–31. Deaths: **5,323−5,126=197**, versus **5,103−4,887=216**. The matched changes are approximately **−4.67% and −8.80%**. The two-day November 1–3 differences are **136 cases and 72 deaths**, averaging 68 and 36 per day only for descriptive comparison. The remaining observed daily differences are 73, 62, 75 and 42 cases, and 32, 37, 35 and 21 deaths. There is no conspicuous recent one-day release relative to this throughput. Regular additions neither prove completeness nor rule out a persistent backlog.

The permitted evidence does not identify a latest-week incomplete-epi-week flag, an occurrence-to-report gap distribution, the magnitude or age of a confirmed-event backlog, a cohort-specific backlog dump, or the eventual target-cohort size. No count-series likelihood can separate changing incidence from changing reporting delays here. Recent coverage deteriorates, but population and channel denominators change. These gaps drive broad uncertainty rather than a falsely precise fitted estimate.

The reporting clock is **entry into confirmed surveillance totals as of the reference date**. Sources often publish the following day. `extra_publication_delay_days=0` preserves the reference's as-of convention; it is not a claim that public release has no lag. Event-level public-availability times are absent, so a separate public-release delay is not estimated. Horizon 0 still integrates through Sunday even though the last observed cumulative point is Saturday.

**Prior comparison and update**

Mounted prior: `prior_forecasts/future_underreporting/2026-11-03_full.csv` and `reasoning/2026-11-03_future-underreporting-full.md`. Its October 26–November 1 cohort used the October 31 anchor **10,467 cases / 5,103 deaths**. Both anchor values remain unchanged, as do the earlier October 11, 18 and 25 endpoints cited in that reasoning. October 30's missing death field has been filled without changing the October 29–31 net addition, as described above. A complete previous daily data vintage is not mounted; endpoint checks cannot establish that every historical row is unchanged.

Since that prior anchor the reference adds **453 cases and 220 deaths**: **65/23** on the now-visible November 1, plus **388/197** during November 2–7. The prior forecast's +1 reporting week ends November 8, still beyond this anchor. These additions cannot be allocated to the prior occurrence cohort, so its backfill cannot be scored, and they provide no empirical confirmation or rejection of its intervals. Prior initial-missing medians were **0.701 cases / 0.814 deaths**, +1 late medians **0.315 / 0.260**, and +1 residual medians **0.367 / 0.552**.

The previous model supplies a **prior**, not copied forecast cells. Its delay centers and uncertainty parameters are retained, while `disruption_probability` rises from **0.35 to 0.50** for the new cohort because of the documented follow-up deterioration, continuing reporting gaps and additional interruptions during November 2–8. The disruption duration multiplier remains **1.5**. This probability is a scenario belief about system-wide slowdown, not an observed affected-population share; its numerical magnitude is not estimated from the 16.8-point coverage drop. Continuing routine notifications and alert processing argue against assuming universal slowdown. Same-draw sensitivities below include the old 0.35 law, no disruption and 0.65; intervals are not narrowed in the absence of identified backfill observations.

**Joint model and named judgments**

For each metric, eventual reporting delay D follows a two-exponential mixture: routine mean f, slow mean s, and slow-stream weight w. Both components have finite means and survival tending to zero, so the residual after four weeks represents very late reports, never a never-reported category. Death delay starts at date of death, without adding any preceding illness time.

| Named parameter | Cases | Deaths | Basis |
| --- | --- | --- | --- |
| `routine_mean_days` | 5.5 | 9.0 | Prior judgment for regular notifications; absolute means unmeasured. |
| `slow_mean_days` | 24.0 | 34.0 | Prior judgment for access and retrospective reconciliation delays; death-alert evidence supports a longer death tail. |
| `slow_weight` | 0.34 | 0.46 | Prior central mixture weights, not observed population shares. |
| `duration_log_sd` | 0.60 | 0.65 | Broad uncertainty in speed, greater for death attribution. |
| `slow_excess_log_sd` | 0.42 | 0.47 | Additional uncertainty in the slow stream. |

For each scenario independently draw standard normals z, zt, zw, zg and a uniform u. With b=1.5 if u<0.50 and b=1 otherwise:

```text
c = exp(duration_log_sd*z)
f = b*routine_mean_days*c
s = b*c*(routine_mean_days
         + (slow_mean_days-routine_mean_days)*exp(slow_excess_log_sd*zt))
w = logistic(logit(slow_weight) + 0.65*z + 0.45*zw)
g = 0 + 0.35*zg
```

`weight_congestion_logit_loading=0.65` correlates slower reporting with greater slow-stream weight; `weight_independent_logit_sd=0.45` adds independent share uncertainty. `disruption_changes_slow_weight=False` avoids an additional penalty on top of longer delays. `occurrence_week_log_growth_mean=0` and `occurrence_week_log_growth_sd=0.35` center the occurrence week on flat incidence, with an uncertain end/start ratio whose central 90% range is approximately exp(±1.645×0.35)=**0.562–1.778**. Notification growth is not substituted for occurrence growth. These are explicit prior judgments, not measured coefficients.

At Sunday end, occurrence age A has density proportional to exp(−gA/7) on **A∈[0,7] days**. This allows any day in the cohort, including events late on Sunday. Let J(x)=(1−exp(−x))/x, with J(0)=1. Exact averaging over occurrence time gives:

```text
S_k = [(1-w)*exp(-7*k/f)*J(7/f+g)
       + w*exp(-7*k/s)*J(7/s+g)] / J(g), k=0,1,2,3,4
unreported_this_week(0)       = S_0
late_report_fraction(+k)      = S_(k-1) - S_k
still_unreported_fraction(+k)= S_k
```

Every scenario therefore obeys S0=Σ late(+1..+4)+S4 and Sk=S0−Σ late(+1..+k), with bounded, non-increasing residuals. The two streams allow fast catch-up over weeks 1–2 and a persistent 3–4+ week tail. They do not identify a specific date on which a backlog will clear.

`delay_stationary_within_cohort=True` holds each scenario's mixture fixed across the cohort's future reporting; there is no assumed future recovery date or explicit weekday batching. Parameter uncertainty represents uncertain persistence, but does not remove this structural limitation. `finite_cohort_sampling=False` estimates population fractions without extra finite-N binomial variation because N is unidentified. Cross-metric dependence is unspecified; no combined cases-plus-deaths statistic is issued. `mobility_delay_coefficient=0` and `extra_publication_delay_days=0` have the evidential and clock meanings given above.

The model draws **200,000 scenarios per metric**, with seeds **20261110** and **20261111**. It uses linear type-7 quantiles at probabilities 0.05, 0.10, …, 0.95. Thus lo10/hi10 are the 45th/55th percentiles, and lo90/hi90 the 5th/95th. Rounding to **three decimals** occurs only on serialization. `scenario_balance_tolerance=1e-12`; `median_balance_tolerance=0.05` acknowledges that marginal medians need not add. The actual discrepancies are reported below. Independent midpoint integration uses **20,000 age bins** on **12 scenarios per metric**, at k=0,1,4, with tolerance **1e-7**. The numerical settings and all scenario judgments appear in the code's `P` dictionary.

For count context only, `illustrative_cohort_scale` uses the latest six-day notification additions ×7/6, assuming approximately stationary occurrence and balanced cross-cohort reporting throughput. This is **not an estimated occurrence-cohort size** and does not divide mixed-cohort notifications by same-week completeness. `illustrative_delay_path` uses parameter-center survival averaged over the two disruption states; multiplying it by this scale produces coherent additive counts. These illustrative counts are not products of marginal medians and are not an additional four-week notification forecast. For any other eventual cohort size N, the fractions scale directly by N.

CSV: [2026-11-10_full.csv](../forecasts/future_underreporting/2026-11-10_full.csv). Audit: [2026-11-10_reporting_delay_audit.json](code/2026-11-10_reporting_delay_audit.json).

| Metric | Missing at week end (90% interval) | Late +1 | Late +2 | Late +3 | Late +4 | After +4 (90% interval) |
| --- | --- | --- | --- | --- | --- | --- |
| cases | 0.716 (0.386–0.912) | 0.313 | 0.130 | 0.071 | 0.043 | 0.124 (0.006–0.499) |
| deaths | 0.824 (0.519–0.954) | 0.252 | 0.136 | 0.086 | 0.060 | 0.249 (0.019–0.678) |

| Metric | Still missing +1 | +2 | +3 | +4 |
| --- | --- | --- | --- | --- |
| cases | 0.388 | 0.242 | 0.168 | 0.124 |
| deaths | 0.570 | 0.415 | 0.316 | 0.249 |

**Computed report-date arithmetic**

| Metric | Week Oct 11 | Oct 18 | Oct 25 | Nov 1 | Nov 2–7 | Oct 26–31 | Matched change |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cases | 463 | 486 | 508 | 472 | 388 | 407 | -4.67% |
| deaths | 233 | 221 | 285 | 239 | 197 | 216 | -8.80% |

cases: intervals = `[{"start": "2026-11-01", "end": "2026-11-03", "days": 2, "change": 136, "daily_average": 68.0}, {"start": "2026-11-03", "end": "2026-11-04", "days": 1, "change": 73, "daily_average": 73.0}, {"start": "2026-11-04", "end": "2026-11-05", "days": 1, "change": 62, "daily_average": 62.0}, {"start": "2026-11-05", "end": "2026-11-06", "days": 1, "change": 75, "daily_average": 75.0}, {"start": "2026-11-06", "end": "2026-11-07", "days": 1, "change": 42, "daily_average": 42.0}]`. Maximum/median interval-normalized daily rate = 1.103.

deaths: intervals = `[{"start": "2026-11-01", "end": "2026-11-03", "days": 2, "change": 72, "daily_average": 36.0}, {"start": "2026-11-03", "end": "2026-11-04", "days": 1, "change": 32, "daily_average": 32.0}, {"start": "2026-11-04", "end": "2026-11-05", "days": 1, "change": 37, "daily_average": 37.0}, {"start": "2026-11-05", "end": "2026-11-06", "days": 1, "change": 35, "daily_average": 35.0}, {"start": "2026-11-06", "end": "2026-11-07", "days": 1, "change": 21, "daily_average": 21.0}]`. Maximum/median interval-normalized daily rate = 1.057.

**Illustrative counts, conditional on a throughput-scale cohort**

| Metric | Illustrative N | Initially missing | Late +1 | Late +2 | Late +3 | Late +4 | After +4 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cases | 452.67 | 321.9 | 147.7 | 64.5 | 33.1 | 19.8 | 56.8 |
| deaths | 229.83 | 188.7 | 58.1 | 35.1 | 22.6 | 15.4 | 57.5 |

**Same-draw sensitivity to disruption probability**

| Metric | Disruption probability | Missing median | After +4 median |
| --- | --- | --- | --- |
| cases | 0.0 | 0.670 | 0.095 |
| cases | 0.35 | 0.702 | 0.115 |
| cases | 0.5 | 0.716 | 0.124 |
| cases | 0.65 | 0.729 | 0.134 |
| deaths | 0.0 | 0.791 | 0.200 |
| deaths | 0.35 | 0.814 | 0.233 |
| deaths | 0.5 | 0.824 | 0.249 |
| deaths | 0.65 | 0.833 | 0.264 |

**Structural sensitivity at parameter centers without disruption**

| Metric | Duration multiplier | Missing | After +4 |
| --- | --- | --- | --- |
| cases | 0.5 | 0.497 | 0.025 |
| cases | 1.0 | 0.668 | 0.094 |
| cases | 2.0 | 0.805 | 0.215 |
| deaths | 0.5 | 0.651 | 0.073 |
| deaths | 1.0 | 0.791 | 0.199 |
| deaths | 2.0 | 0.884 | 0.384 |

**Validation results**

cases: maximum path accounting error 9.71e-17; midpoint-integration error 2.23e-10; marginal-median accounting discrepancies (+1 through +4) 0.01561, 0.03105, 0.03435, 0.03550.

deaths: maximum path accounting error 9.71e-17; midpoint-integration error 4.52e-10; marginal-median accounting discrepancies (+1 through +4) 0.00175, 0.02088, 0.03433, 0.04136.

All 400,000 scenario paths pass bounds, monotonicity and accounting. The serialized CSV passes the exact header, 18 unique rows, dates and horizons, three-decimal fractions, interval nesting, residual monotonicity at all 19 quantiles and median accounting within 0.05. No quantile was adjusted to enforce additivity.

The principal uncertainties are the unidentified absolute delay distribution, the unknown national reach and persistence of local interruptions, changing surveillance denominators, the unobserved Sunday, unmeasured capacity-related catch-up, and the distinction between delayed and permanently absent reports. The latter is deliberately outside this denominator. The wider death tail is supported qualitatively, but neither its center nor the case/death difference can be estimated directly from the mounted data.
