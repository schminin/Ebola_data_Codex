# Recoverable reporting-delay nowcast — 18 August 2026

## Scope and frame

This offline, population-level nowcast estimates the reporting completion of a true occurrence-week cohort. It is a reporting-delay/backfill assessment, not a four-week incidence forecast and not an estimate of permanent undercount.

`forecast_date` is 2026-08-18. The most recent reporting week ends Sunday **2026-08-16** (Monday 10 August to Sunday 16 August). Its late-report horizons end 2026-08-23, 2026-08-30, 2026-09-06, and 2026-09-13. The DRC anchor is **2026-08-11**; Uganda's last numerical-dashboard observation is **2026-07-28**. The requested country scope is DRC and Uganda. Uganda's reporting source says its outbreak was declared over on 28 July, with no new case since 22 June, so its profile is necessarily a conditional completeness profile for a possible August occurrence cohort, not a claim that a cohort occurred. France is excluded: the context summary records one imported, recovered episode and no secondary transmission.

## Evidence read and arithmetic

Sources reviewed were the current numerical series and metadata in `data/processed/`; the newest qualitative material in `data/context-summaries/`, `data/spread-summaries/`, `data/npi-summaries/`, and `data/pharma-summaries/`; `data/web_research/{acceptance,effectiveness,other_findings,flexible}_summary.json`; the mobility README and border-movement description; and `reasoning/2026-08-12_future-underreporting.md` as a prior only. The web summaries' broad reported-versus-true burden statements were not used as delay parameters because they concern total underascertainment, not recoverable reporting delay. The mobility material is static or historical rather than a reporting-delay series and was not used quantitatively.

1. `data/processed/DRC_numerical_data_daily_metadata.json` identifies 11 August as the latest valid upstream cumulative observation: 4,566 confirmed cases and 2,128 confirmed deaths. In `data/processed/DRC_numerical_data_daily.csv`, the 9 August values are 4,381 and 2,011. Thus the first two reporting days of the 10–16 August cohort week contributed `4,566 - 4,381 = 185` case reports and `2,128 - 2,011 = 117` death reports. The same file has 12–15 August fallback rows with a cumulative case value of `1` and internally incompatible values. The metadata identifies these as a fallback extraction and its own fields show the malformed mapping. I therefore do **not** treat those entries as real revisions; the anchor remains 11 August, leaving five of seven reporting days unobserved.
2. The preceding report week, 3–9 August, rose from 3,802 to 4,381 cases and from 1,707 to 2,011 deaths: `4,381 - 3,802 = 579` cases and `2,011 - 1,707 = 304` deaths. It also contains a material non-monotonic revision: the 7 August values are 3,636/1,551 after 4,120 cases on 6 August and 1,850 deaths on 5 August; the next displayed values are 4,209/1,916 on 8 August. The reported 8 August increases are `4,209 - 3,636 = 573` cases and `1,916 - 1,551 = 365` deaths, equal to `573/579 = 0.990` of the prior week's net case increment and `365/304 = 1.201` of its net death increment. This supports large revision/backfill uncertainty, but it cannot identify an onset-to-report distribution.
3. `data/context-summaries/context_summary.json` describes incomplete or absent provincial reporting, delayed confirmation/under-estimation associated with access constraints, and retrospective harmonisation/reclassification. It also records a large retrospective reconciliation before the week ending 2 August. The same file documents continued surveillance, alert-management and cross-border readiness, which supports a front-loaded recoverable component after reports resume, while its persistent incomplete reporting and access constraints support a non-zero three-to-four-week tail. Death attribution is given the slower profile because reconciliations include death totals and reporting gaps involve mortality-related surveillance; this is a high-level reporting judgment, not a clinical inference.
4. The Uganda metadata and numerical series (`data/processed/uganda/numerical_data_uganda_metadata.json`, `data/processed/uganda/numerical_data_uganda_cases.csv`, and `data/processed/uganda/numerical_data_uganda_numerical_values.csv`) end on 28 July at 20 cumulative cases and two deaths. The context summary records the 28 July end declaration but sustained cross-border surveillance because of DRC transmission. No August Uganda report, occurrence-date series, or revision series exists in the repository; hence the long 19-day data gap is the dominant reason for the deliberately very wide conditional Uganda intervals.
5. `data/processed/README_bdbv2026_mobility_data.md` and `data/raw/bdbv2026_mobility_data/data/cross-border-movements/README.md` say that the border passenger figures are static means over an unknown observation window, not a weekly reporting series. They were used only to confirm that no time-aligned delay measure is available.

## Chosen delay profile and mapping

All figures below are fractions of the true 10–16 August occurrence-week cohort. `u` is missing from that cohort-week's report. `+1` through `+4` are incremental late reports; the final column is still missing after four weeks.

| Country / metric | u | +1 | +2 | +3 | +4 | still missing +4 |
|---|---:|---:|---:|---:|---:|---:|
| DRC cases | 0.840 | 0.350 | 0.200 | 0.100 | 0.050 | 0.140 |
| DRC deaths | 0.900 | 0.300 | 0.220 | 0.120 | 0.070 | 0.190 |
| Uganda cases | 0.930 | 0.500 | 0.200 | 0.100 | 0.070 | 0.060 |
| Uganda deaths | 0.950 | 0.490 | 0.220 | 0.110 | 0.080 | 0.050 |

Median coherence arithmetic:

- DRC cases: `0.350 + 0.200 + 0.100 + 0.050 + 0.140 = 0.840`; cumulative still missing is `0.490, 0.290, 0.190, 0.140`.
- DRC deaths: `0.300 + 0.220 + 0.120 + 0.070 + 0.190 = 0.900`; cumulative still missing is `0.600, 0.380, 0.260, 0.190`.
- Uganda cases: `0.500 + 0.200 + 0.100 + 0.070 + 0.060 = 0.930`; cumulative still missing is `0.430, 0.230, 0.130, 0.060`.
- Uganda deaths: `0.490 + 0.220 + 0.110 + 0.080 + 0.050 = 0.950`; cumulative still missing is `0.460, 0.240, 0.130, 0.050`.

The additional DRC right truncation raises the medians above the 12 August prior's completed-week profile (0.680 cases and 0.800 deaths). The distribution remains front-loaded in +1 and +2 because consolidation activity can release recoverable reports quickly, but the malformed fallback and reported access/data-quality problems require a sizable residual. Uganda is even more right-truncated because the frozen numerical source is 19 days earlier than the cohort endpoint; its distribution is conditional and has no valid count-scale denominator.

## Count-scale context and uncertainty

The DRC scale check is explicitly conditional. If the 185 cases displayed on 10–11 August were all on-time reports from the 10–16 August occurrence cohort (an assumption that is unlikely, because report-date totals can include older cohorts), then `185 / (1 - 0.840) = 1,156.25` is a mechanical cohort scale. The median incremental late reports would be about `0.350 × 1,156 = 405`, `0.200 × 1,156 = 231`, `0.100 × 1,156 = 116`, and `0.050 × 1,156 = 58`. On the identical conditional calculation for deaths, `117 / (1 - 0.900) = 1,170`; the four increments are about 351, 257, 140, and 82. These are not count forecasts and should not be used operationally. No corresponding Uganda calculation is valid because there is no August Uganda cohort report.

The dominant uncertainty is structural: the repository contains no linked onset/report-date records and no multi-vintage occurrence-week series. A change in a cumulative total can reflect late reporting, reconciliation, or reclassification, rather than a uniquely attributable occurrence cohort. The interval bounds therefore express substantial uncertainty and are ordered and bounded away from exact zero and one. `still_unreported_fraction` at +4 is the residual after four weeks of recoverable backfill; it is a bridge to, but not an estimate of, permanent undercount.
