# Reporting-delay / backfill nowcast — 25 August 2026

## Scope and interpretation

- **Forecast date / frozen issue time:** 2026-08-25 / 2026-08-25T00:24:36Z.
- **Current occurrence-week cohort:** Monday 17 August--Sunday 23 August 2026 (`current_week_ending=2026-08-23`). Horizons +1 to +4 end on 30 August, 6 September, 13 September, and 20 September.
- **Countries:** DRC and Uganda, retained separately as specified by the task. The repository's Uganda spread record says its outbreak was declared ended on 28 July and contains no new case after 21 June. It is nevertheless included because the task explicitly names DRC and Uganda; its entries are conditional reporting-completeness distributions for a hypothetical current-week cohort, and do **not** assert a current Ugandan case count or a new introduction. Uganda is not a single imported/recovered medevac-only record (its historical series contains a wider, linked outbreak), but its episode is closed in the frozen source.
- **Meaning:** `unreported_this_week` is the share of the true occurrence-week cohort absent at that week's report. `late_report_fraction` is the incremental, recoverable share arriving in each succeeding week. `still_unreported_fraction` is the cumulative remainder. The +4 remainder is only the bridge to a longer/permanent undercount tail; it is not an estimate of permanent undercount.

## Sources and data handling

All outbreak figures and current-outbreak status below come from the frozen repository, not the web.

1. `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`, read 25 August. The metadata links the official INRB/UMIE [national confirmed-case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [national confirmed-death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), both through 20 August, and records INSP reports through 22 August. The latest internally coherent paired observation is **5,375 cases and 2,557 deaths on 20 August**; it is the DRC `anchor_date`.
2. The same DRC file has a case-only update on 21 August (5,458) with no death value. Its 22 August fallback (2,642 cases and 2,065 deaths) is not treated as a national cumulative revision: it sharply declines from the preceding cumulative series and the metadata identifies it as a fallback with several fields missing. It is excluded from the delay signal rather than converted into negative incidence.
3. `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`, read 25 August. The latest dashboard snapshot is **28 July**, 20 confirmed cases and no subsequent change; this is Uganda's `anchor_date` and makes its current-cohort estimate necessarily conditional and broad.
4. `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, and `data/npi-summaries/npi_summary.json`, screened through reports dated 22 August. The high-level signals used were incomplete provincial reporting (including missing health-zone submissions), low point-of-entry reporting completeness, access/security disruptions, and ongoing weak alert/contact-follow-up coverage in DRC. The spread summary records Uganda's 28 July end-of-outbreak declaration and no new transmission signal.
5. Method only, not outbreak figures: CDC's *Behind the Model: Nowcasting* (30 January 2026) explains that nowcasting adjusts right-truncated surveillance using historical delay patterns, and that reliable fitted distributions require archived event-date/report-date snapshots ([CDC source](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html)). The frozen repository has no cohort-level event/report dates or revision archive, so these are transparent evidence-weighted PMFs rather than fitted parameters.

The output was built and checked by `tmp/build_and_check_future_underreporting.py`. No external outbreak number or operational biological/clinical material was used.

## Reporting edge, truncation, and delay shape

### DRC

The latest reporting edge is incomplete but materially more observed than in the 18 August prior: the series shows coherent paired national totals through Thursday 20 August, within the 17--23 August cohort week. It increased from 4,945 cases and 2,325 deaths on 15 August to 5,375 and 2,557 on 20 August: +430 cases and +232 deaths across the available five-day reporting interval. The immediately prior complete-ish weekly span, 9--15 August, increased by +564 cases and +314 deaths. These are **report-date cumulative movements**, not occurrence-week counts, so they quantify an active reporting stream but cannot identify cohort completeness directly.

The edge remains sharply right-truncated: two days of the cohort weekend are unavailable, the latest case-only value lacks the paired death field, and the 22 August fallback is unusable. The series also had earlier malformed fallback values around 6--16 August, including implausible temporary drops and isolated placeholder values; the rebounds indicate aggregation/reconciliation instability, not measured incident cohorts. Qualitative summaries through 22 August add a plausible longer tail: several provinces had unsubmitted surveillance/health-zone reports, point-of-entry reporting was incomplete, and access constraints impeded alert investigation and response activity.

I therefore use lower missing-at-week-end shares than the 18 August run (five coherent reporting days rather than only the early part of the week), while retaining wide intervals and a substantial +1--+2 catch-up. Death attribution/reconciliation receives lower on-time completeness and more delayed mass than cases.

### Uganda

The source has no current reporting edge to fit: the 28 July dashboard is 26 days before the cohort week end, remains unchanged at 20 confirmed cases, and the spread record marks the episode ended. Its current-week PMF is thus a conditional sensitivity distribution rather than evidence of a non-zero cohort. The additional staleness relative to the prior run increases both the missing-at-week-end median and uncertainty. It puts most recoverable mass in +1--+2 but keeps broad +3--+4 and residual tails, with deaths longer-tailed than cases.

## Median delay PMFs and arithmetic

Each number is a fraction of the true 17--23 August cohort. `Residual` is `still_unreported_fraction` at +4.

| Country | Metric | Missing at week end | +1 | +2 | +3 | +4 | Residual after +4 |
|---|---|---:|---:|---:|---:|---:|---:|
| DRC | cases | 0.640 | 0.290 | 0.150 | 0.080 | 0.040 | 0.080 |
| DRC | deaths | 0.720 | 0.300 | 0.180 | 0.100 | 0.050 | 0.090 |
| Uganda* | cases | 0.550 | 0.200 | 0.120 | 0.070 | 0.040 | 0.120 |
| Uganda* | deaths | 0.650 | 0.220 | 0.150 | 0.090 | 0.050 | 0.140 |

For example, DRC cases satisfy `0.640 = 0.290 + 0.150 + 0.080 + 0.040 + 0.080`; cumulative still-missing values are 0.350, 0.200, 0.120, and 0.080. DRC deaths similarly yield 0.420, 0.240, 0.140, and 0.090. The CSV uses the same subtraction for all groups. `*` Uganda values are conditional and do not imply positive current-week burden.

## Implied late counts: scale check only

For DRC only, an intentionally strong illustrative assumption treats the +430 cases and +232 deaths reported from 15 to 20 August as if they were entirely on-time reports from the current cohort. With on-time fractions of 0.360 and 0.280, that would imply cohort scales of roughly **1,194 cases** and **829 deaths**. The median PMFs would then correspond to late arrivals of about 346, 179, 96, and 48 cases and 249, 149, 83, and 41 deaths at +1 through +4, with 96 cases and 75 deaths still absent after +4.

This is not a four-week count forecast: report-date cumulative changes can include older cohorts and reconciliation. Uganda has no defensible current-week count for this conversion, so no implied count is calculated.

## Validation and main uncertainty

`forecasts/future_underreporting/2026-08-25_full.csv` contains 36 data rows: 18 per country and nine per country-metric. The build script verifies the exact header, row structure, [0,1] bounds, interval ordering, median mass balance, subtraction identity, and non-increasing remaining fractions. The dominant uncertainty is the absence of linked occurrence/report dates and archived revisions, compounded by DRC's malformed fallback edge and Uganda's stale, closed-outbreak feed. These estimates separate recoverable four-week backfill from permanent undercount rather than silently treating the +4 residual as final non-ascertainment.
