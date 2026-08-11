# Recoverable reporting-delay nowcast — 11 August 2026

## Scope and frame

This offline, population-level nowcast estimates the reporting completion of a true **occurrence-week** cohort. It is not a four-week incidence forecast and it is not an estimate of permanent undercount. The run date is 2026-08-11. The most recent reporting week in the frozen numerical series ends Sunday **2026-08-09**; horizons +1 through +4 end 2026-08-16, 2026-08-23, 2026-08-30, and 2026-09-06.

DRC is anchored to 2026-08-09, the final DRC numerical-series date. Uganda is retained as the specified cross-border country, but has a country-specific anchor of 2026-07-28, its final dashboard observation. `data/spread-summaries/spread_summary.json` records Uganda's most recent confirmed case on 2026-06-21 and its outbreak declaration over on 2026-07-28. Thus Uganda rows are conditional reporting-completeness profiles if an August 3–9 occurrence were detected; they do not assert a non-zero August Uganda cohort. France is excluded because the source describes a single imported episode without secondary transmission.

## Evidence used and arithmetic

All source quantities below are from repository files actually inspected.

1. `data/processed/DRC_numerical_data_daily.csv` records DRC cumulative confirmed cases/deaths of 3,802/1,707 on 2026-08-02 and 4,381/2,011 on 2026-08-09. The observed report-date week increment is therefore `4,381 - 3,802 = 579` cases and `2,011 - 1,707 = 304` deaths. It is exceptionally revision-prone: cases changed from 4,120 on 6 August to 3,636 on 7 August (`-484`), then to 4,209 on 8 August (`+573`) and 4,381 on 9 August (`+172`). Deaths moved from 1,850 on 5 August to 1,551 on 7 August (`-299`), then 1,916 on 8 August (`+365`) and 2,011 on 9 August (`+95`). The 8-August increase is `573 / 579 = 0.990` of the observed weekly case increment and `365 / 304 = 1.201` of the death increment. These corrections are evidence of a highly right-truncated, revisable newest national point, not evidence that the adjusted reports all arose during 3–9 August.
2. `data/processed/DRC_numerical_data_daily_metadata.json` confirms 9 August as the most recent cases and deaths datum. There is no onset-date line list, testing-turnaround series, or multi-vintage occurrence-week series in the frozen data, so no empirical onset-to-report distribution is asserted. `data/processed/uganda/numerical_data_uganda_metadata.json` and `data/processed/uganda/numerical_data_uganda_cases.csv` give a 28 July last observation, 20 cumulative confirmed cases, and no later August report-date measurement.
3. `data/context-summaries/context_summary.json` says data are provisional because of laboratory investigation, reclassification, retrospective allocation, harmonisation, and batch reporting; on 7 August, only 68.8% of validated suspects had been investigated. It separately records incomplete North Kivu laboratory reporting, no Tshopo laboratory or IPC/burial transmission on 7 August, and Ituri burial reporting in only 10 of 29 health zones (34%), down from 46.8% on 4 August. These support both large current missingness and a longer death-attribution tail.
4. `data/npi-summaries/npi_summary.json` documents active case finding, retrospective case/community-death review, contact follow-up, mortality surveillance, and decentralized diagnostic capacity; laboratories analysed 400 samples on 8 August. These support recoverable, front-loaded catch-up in weeks +1 and +2. They do not identify its magnitude. Continuing access and reporting limitations justify the residual after four weeks.
5. `data/spread-summaries/spread_summary.json` records active DRC transmission: 89 new confirmed cases on 7 August across Ituri, North Kivu, and Haut-Uélé, with the national outbreak active. It also records the Uganda end declaration and no secondary transmission in the France imported episode. `data/raw/bdbv2026_mobility_data/data/cross-border-movements/README.md` describes seven Uganda-side points of entry (a static, incomplete mean-passenger snapshot rather than a delay series), supporting cross-border surveillance scope but supplying no numerical delay parameter.

## Chosen delay allocation and mapping

The chosen median allocations are fractions of the true 3–9 August cohort. `u` is the fraction unreported in the cohort week; +1 through +4 are incremental recoverable late-report fractions; the last number is the fraction still missing after four weeks.

| Country / metric | u | +1 | +2 | +3 | +4 | still missing +4 |
|---|---:|---:|---:|---:|---:|---:|
| DRC cases | 0.670 | 0.300 | 0.130 | 0.060 | 0.030 | 0.150 |
| DRC deaths | 0.780 | 0.250 | 0.180 | 0.120 | 0.060 | 0.170 |
| Uganda cases | 0.850 | 0.550 | 0.160 | 0.060 | 0.030 | 0.050 |
| Uganda deaths | 0.880 | 0.550 | 0.180 | 0.080 | 0.030 | 0.040 |

Arithmetic/coherence at the CSV precision:

- DRC cases: `0.300 + 0.130 + 0.060 + 0.030 + 0.150 = 0.670`; still missing = `0.370, 0.240, 0.180, 0.150`.
- DRC deaths: `0.250 + 0.180 + 0.120 + 0.060 + 0.170 = 0.780`; still missing = `0.530, 0.350, 0.230, 0.170`.
- Uganda cases: `0.550 + 0.160 + 0.060 + 0.030 + 0.050 = 0.850`; still missing = `0.300, 0.140, 0.080, 0.050`.
- Uganda deaths: `0.550 + 0.180 + 0.080 + 0.030 + 0.040 = 0.880`; still missing = `0.330, 0.150, 0.070, 0.040`.

The larger death `u` and slower DRC death allocation reflect the explicitly incomplete burial/community-death reporting and retrospective attribution signal. Uganda has a high conditional same-week `u` because its frozen dashboard is 12 days stale relative to the cohort week, while its resolved outbreak monitoring favours catch-up concentrated in +1; uncertainty is deliberately very wide because there is no August Uganda cohort observation.

## Count-scale context and uncertainty

For DRC only, a mechanical scale check using the observed report-date increments gives `579 / (1 - 0.670) = 1,755` implied cases and `304 / (1 - 0.780) = 1,382` implied deaths. On that scale, the median late reports would be approximately 527, 228, 105, and 53 cases and 345, 249, 166, and 83 deaths across weeks +1 to +4. These are not forecasts of counts: the observed increment demonstrably includes revisions/backlog and cannot identify the true occurrence-week cohort.

The primary uncertainty is the absence of a linked onset-date/report-date or multi-vintage dataset. Corrections can represent backlog release, reconciliation, deduplication, or reclassification, so their timing does not uniquely estimate a delay PMF. All CSV intervals are ordered and bounded in [0,1]; medians satisfy the stated accounting identity and cumulative still-missing shares fall monotonically. The +4 residual is the share still missing after four weeks—the bridge to, but not an estimate of, permanent undercount.
