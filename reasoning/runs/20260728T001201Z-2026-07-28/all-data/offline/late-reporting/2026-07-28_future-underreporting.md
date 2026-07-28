# Reporting-delay / late-report nowcast — 28 July 2026

## Scope and frame

- **Forecast date / frozen issue time:** 28 July 2026; 2026-07-28T00:25:52Z.
- **Current reporting week:** week ending **26 July 2026**. This is the most recent Sunday-ended reporting cohort at the issue date. DRC's daily series ends on Saturday 25 July; Uganda's ends Tuesday 21 July. Thus horizon 0 has one unobserved calendar day in the DRC extract and five in the Uganda extract.
- **Anchors:** DRC **25 July 2026**; Uganda **21 July 2026**. Horizons +1 to +4 end on 2, 9, 16, and 23 August respectively.
- **Countries:** DRC (active) and Uganda (silent, but not yet ended) only. `data/spread-summaries/spread_summary.json` records active DRC transmission through 25 July in five provinces/48 health zones and Uganda's last confirmed case on 21 June, after which it entered the 42-day countdown. France is a single imported clinician case with no secondary transmission, and Germany is a DRC-infected humanitarian worker medically evacuated for treatment (`data/spread-summaries/spread_summary.json`; `data/npi-summaries/npi_summary.json`); neither is an ongoing in-country transmission cohort.

This is a conditional occurrence-week **recoverable reporting-delay** nowcast. `unreported_this_week` is the fraction of the true 20–26 July cohort absent from reports by its own reporting week. The `late_report_fraction` rows are the incremental shares expected to arrive in the following week. The +4 `still_unreported_fraction` is a residual at four weeks: it is a bridge to, not an estimate of, the distinct permanent-undercount tail.

## Evidence read and how it bears on delay

1. `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json` are the latest national daily cumulative series and provenance. The latter identifies the 25 July endpoint as INSP-derived and gives **3,200 cases** and **1,405 deaths**. These are report-date cumulative totals, not an onset-date line list.
2. `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json` are the latest Uganda series. The metadata sets the endpoint at 21 July, while the numerical snapshot reports 20 cases, 2 deaths, 0 active contacts and 0 admissions; daily new cases are zero from 22 June through 21 July.
3. `data/context-summaries/context_summary.json` (WHO/INSP/Africa CDC summaries) says the latest epidemiological week in the 19 July WHO report was incomplete because of reporting delays and that data remain provisional, subject to laboratory investigation, reclassification, retrospective geographic allocation and harmonisation. It also records delayed results, weak data integration, laboratory-logistics constraints, and pending decentralisation; North Kivu's earlier residual laboratory backlog was cleared on 5 July. The 25 July contact-follow-up coverage was 75.6% (Ituri), 83.7% (North Kivu), 64.8% (Haut-Uélé), and 90.9% (Tshopo), all below the 95% target. Finally, 65.4% of deaths during 13–19 July occurred outside designated treatment centres—direct evidence for a longer death-attribution tail.
4. `data/npi-summaries/npi_summary.json` reports continuing retrospective review of cases and community deaths, mortality surveillance, and, by 19 July, 16 diagnostic laboratories/testing units in Ituri and North Kivu. This supports fast first-week laboratory catch-up alongside a persistent multi-week field/attribution tail. For Uganda it documents digital contact tracing, completed 21-day follow-up, and enhanced swabbing/reporting of non-trauma deaths.
5. `data/web_research/effectiveness_summary.json`, `data/web_research/other_findings_summary.json`, `data/web_research/acceptance_summary.json`, `data/web_research/flexible_summary.json`, and `data/pharma-summaries/pharma_summary.json` were reviewed as the available supplementary summaries. The applicable signal is improved DRC case detection/testing on 27 July and an unresolved Ituri response-worker remuneration dispute (the latter can prolong reporting operations); they do not supply an empirical onset-to-report delay distribution. The Uganda response summary reports its last patient discharged on 16 July after a rapid response, but it does not remove the five-day dashboard truncation.
6. I reviewed `reasoning/2026-07-27_future-underreporting.md` as the permitted prior. It was used only as a prior/check on scope; the PMF below is re-derived from the frozen series and source statements above. No historical vintages or onset-date series are present, so the data cannot identify a fitted occurrence-week delay distribution.

## Hand calculations from the numerical time series

### DRC right-truncation / backlog signal

From the DRC daily cumulative totals:

| Date | Cases | Daily reported change | Deaths | Daily reported change |
|---|---:|---:|---:|---:|
| 19 Jul | 2,423 | — | 967 | — |
| 20 Jul | 2,473 | 50 | 999 | 32 |
| 21 Jul | 2,536 | 63 | 1,033 | 34 |
| 22 Jul | 2,905 | 369 | 1,269 | 236 |
| 23 Jul | 2,973 | 68 | 1,309 | 40 |
| 24 Jul | 3,075 | 102 | 1,354 | 45 |
| 25 Jul | 3,200 | 125 | 1,405 | 51 |

For the available 20–25 July portion of the current week, reported increases are **3,200 − 2,423 = 777 cases** and **1,405 − 967 = 438 deaths**. The 22 July report alone accounts for **369 / 777 = 0.475** of the case increase and **236 / 438 = 0.539** of the death increase. The preceding 13–19 July reported increase was **2,423 − 1,963 = 460 cases** and **967 − 719 = 248 deaths**; 6–12 July was **1,963 − 1,624 = 339 cases** and **719 − 521 = 198 deaths**. Thus the latest partial-week report-date increase is 777/460 = **1.689** times the immediately preceding weekly case increase and 438/248 = **1.766** times the death increase, with more than half of the increase landing in one report date for deaths.

These are **not** onset-week counts: the dump cannot be allocated to the 20–26 July occurrence cohort. Together with the explicit incomplete-week warning and one missing endpoint day, it supports a large current-cohort missing fraction. The 16 testing units and cleared earlier North Kivu backlog shift much recoverable confirmation to +1/+2; persistent delayed results, incomplete tracing, reclassification, and community deaths retain a +3/+4 tail. Deaths receive both a higher initial deficit and larger residual than cases because attribution may follow retrospective community-death review.

### Uganda current-cohort signal

The Uganda daily case file records **0** new cases on every day 22 June–21 July. The last three numerical snapshots (17, 20, 21 July) all retain 20 cumulative cases, 2 deaths, zero active contacts and zero admissions. Therefore the observed on-time current-week numerator is zero and cannot be used to infer a fraction from a count denominator. The Uganda PMFs are conditional completeness judgments: relatively lower delay from completed follow-up and enhanced surveillance, but with wide intervals because the dashboard is five days short of the current reporting week and continued DRC-border exposure means a delayed import cannot be excluded. Death attribution retains a somewhat longer tail despite enhanced non-trauma-death swabbing.

## Chosen PMFs and translation to CSV medians

All values below are fractions of the true 20–26 July country/metric cohort. They are deliberately separate from permanent undercount.

| Country | Metric | Missing in week 0 | Late +1 | Late +2 | Late +3 | Late +4 | Still missing after +4 |
|---|---|---:|---:|---:|---:|---:|---:|
| DRC | cases | 0.620 | 0.250 | 0.160 | 0.090 | 0.050 | 0.070 |
| DRC | deaths | 0.720 | 0.210 | 0.170 | 0.120 | 0.080 | 0.140 |
| Uganda | cases | 0.260 | 0.130 | 0.060 | 0.030 | 0.010 | 0.030 |
| Uganda | deaths | 0.350 | 0.140 | 0.090 | 0.050 | 0.030 | 0.040 |

The explicit arithmetic mapping is:

- **DRC cases:** 0.620 − 0.250 = 0.370; −0.160 = 0.210; −0.090 = 0.120; −0.050 = **0.070**. Equivalently, 0.250 + 0.160 + 0.090 + 0.050 + 0.070 = **0.620**.
- **DRC deaths:** 0.720 − 0.210 = 0.510; −0.170 = 0.340; −0.120 = 0.220; −0.080 = **0.140**. Sum check: 0.210 + 0.170 + 0.120 + 0.080 + 0.140 = **0.720**.
- **Uganda cases:** 0.260 − 0.130 = 0.130; −0.060 = 0.070; −0.030 = 0.040; −0.010 = **0.030**. Sum check: 0.130 + 0.060 + 0.030 + 0.010 + 0.030 = **0.260**.
- **Uganda deaths:** 0.350 − 0.140 = 0.210; −0.090 = 0.120; −0.050 = 0.070; −0.030 = **0.040**. Sum check: 0.140 + 0.090 + 0.050 + 0.030 + 0.040 = **0.350**.

The 50% and 90% intervals in the CSV are judgmental uncertainty ranges around both the total right truncation and the allocation of catch-up over time. They widen materially for DRC, especially deaths, because the 22 July dump cannot be assigned to onset weeks. Each endpoint is strictly within (0,1) and ordered `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`.

## Implied numbers for scale only (not a count forecast)

For DRC only, use the partial-week **report-date** totals as an intentionally strong illustrative assumption that they equal the on-time numerator. Then the median cohort sizes are 777/(1−0.620) = **2,044.7 ≈ 2,045 cases** and 438/(1−0.720) = **1,564.3 ≈ 1,564 deaths**. Applying the PMFs gives approximately:

| Metric | Late +1 | Late +2 | Late +3 | Late +4 | Still missing after +4 |
|---|---:|---:|---:|---:|---:|
| Cases | 2,044.7×0.250 = 511 | ×0.160 = 327 | ×0.090 = 184 | ×0.050 = 102 | ×0.070 = 143 |
| Deaths | 1,564.3×0.210 = 328 | ×0.170 = 266 | ×0.120 = 188 | ×0.080 = 125 | ×0.140 = 219 |

The numerical increments contain prior occurrence cohorts and perhaps revisions, so these figures are explanatory scales only, **not forecasts of report counts**. Uganda has zero observed current-week reports, making the analogous division undefined; no count is inferred.

## Validation and uncertainty

The CSV contains 36 rows: 18 per country (nine per metric). All values are within [0,1], every median PMF identity is shown above, and the four median `still_unreported_fraction` values decrease in every country/metric. The primary uncertainty is non-identifiability of an occurrence-week delay distribution from report-date cumulative totals: a single dump can represent actual contemporaneous diagnoses, older backlog, or both. The +4 residual is not called permanent undercount; it is the recoverable-delay model's unfilled tail at four weeks and is deliberately kept distinct from a separately estimated never-captured component.
