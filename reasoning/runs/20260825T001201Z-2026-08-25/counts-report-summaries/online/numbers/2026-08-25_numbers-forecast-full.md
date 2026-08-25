# Reported-count forecast — 2026-08-25

## Scope and issue time

This is a four-week probabilistic forecast of **reported weekly-new-period and cumulative confirmed cases and confirmed deaths**. It forecasts reported counts only; it does not estimate total infections, curve-shape change, spillover probability, or under-ascertainment. The forecast date is 2026-08-25, the frozen issue time is 2026-08-25T00:24:36Z, and the supplied frozen source commit is `ba6be5703853bc3ad61de0b043758df6e326a461`. Per the task definition, affected countries are DRC and Uganda.

The reporting week-endings are Sundays: 2026-08-30, 2026-09-06, 2026-09-13, and 2026-09-20. `+0` is the country-specific anchor. Accordingly, `days_from_anchor` is 10, 17, 24, and 31 for DRC, and 33, 40, 47, and 54 for Uganda. The first forecast increment covers the elapsed days from its anchor to the first Sunday; subsequent increments cover seven days. Every cumulative row is the anchor plus the running sum of the corresponding new-increment quantile.

## Evidence and anchors

| Country | Anchor date | Confirmed cases | Confirmed deaths | Basis |
|---|---:|---:|---:|---|
| DRC | 2026-08-20 | 5,375 | 2,557 | `data/processed/DRC_numerical_data_daily.csv`, with provenance in `data/processed/DRC_numerical_data_daily_metadata.json`. The retained upstream INSP series URLs are [confirmed cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed deaths](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), both latest dated 2026-08-20 in the frozen metadata. |
| Uganda | 2026-07-28 | 20 | 2 | `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`. The frozen metadata records the dashboard as-of date as 2026-07-28 (the associated public dashboard is [Uganda MoH Ebola Updates](https://evd-daily.health.go.ug/), accessed only as source provenance; all forecast figures use the in-repository frozen files). |

The DRC combined table has malformed or incompatible fallback entries after the reliable 20 August matched series: confirmed cases are `1` on 12--14 August and 16 August, and the 22 August fallback is 2,642 cases / 2,065 deaths, below the immediately preceding cumulative series. The metadata labels this fallback as `fallback_changed_output`, while independently identifying 20 August and 5,375/2,557 as the latest values in both upstream daily series. Therefore the 22 August row is excluded as a parsing/reconciliation artifact, rather than treated as a real cumulative decrease.

All four current qualitative files were reviewed: `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`. Only their population-level surveillance and response context was used. The spread summary still records active DRC transmission in multiple provinces through 2026-08-22; the NPI summary records recent community-engagement, triage, and prevention activity through 2026-08-21. The context summary documents substantial access, community-acceptance, and surveillance-timeliness constraints. These facts support no abrupt turning point in the DRC median and broad predictive bands. Uganda’s frozen numerical series has no reported new confirmed cases after 21 June and its contact-follow-up fields are zero by the 28 July anchor; its contained status and stale series support a zero median, while the task-defined inclusion and the continuing DRC outbreak justify a deliberately non-zero upper tail. No operational biological, diagnostic, or clinical content was used.

The prior 2026-08-18 Full reasoning and CSV were read only as a calibration comparator, not copied. Its DRC anchor is superseded by the valid 20 August data.

## Quantitative read and construction

For DRC, valid matched cumulative confirmed counts rose from 4,566 cases and 2,128 deaths on 11 August to 5,375 cases and 2,557 deaths on 20 August. This is `(5,375 - 4,566) / 9 = 89.9` reported cases per calendar day and `(2,557 - 2,128) / 9 = 47.7` reported deaths per calendar day. The case rate eased across the two recent usable sub-periods (379 cases over 11--15 August, then 430 over 15--20 August), so the central path uses 820 cases to the first target (82/day over ten days), then 570, 540, and 510 per seven-day period. It is a modest decline in reporting pace, not an asserted epidemiological turning point.

The matched anchor reported CFR is `2,557 / 5,375 = 47.6%`; the 11--20 August matched increment ratio is `429 / 809 = 53.0%`, recognizing timing and reporting lags. The DRC central death increments are 430, 300, 280, and 265. At +4, the cumulative-increment case/death ratios are: 350/760 = 46.1% (90% lower), 835/1,640 = 50.9% (50% lower), 1,275/2,440 = 52.3% (median), 1,890/3,560 = 53.1% (50% upper), and 3,140/5,950 = 52.8% (90% upper). Thus the cumulative total-CFR range is 47.4--50.3%, consistent with the anchor and recent matched reported increments. Wider later DRC bands reflect missing report dates, malformed fallback values, and the qualitative uncertainty rather than a zero-risk assumption.

Uganda's in-repository case series is 20 cumulative confirmed cases from 21 June through 28 July; the latest numerical snapshot is 20 cases and 2 deaths, for an anchor reported CFR of `2 / 20 = 10%`. Median new reports are zero for all horizons. The case 90% upper path nevertheless adds 5, 7, 10, and 13 reports; the death 90% upper path adds one report in each period. At +4 this implies 55 cases and 6 deaths, or 10.9% total reported CFR. The small upper tail expresses forecast/reporting uncertainty under the assigned country scope, not a claim that a new chain has occurred.

The standard-library script `tmp/numbers_forecast_2026-08-25.py` contains the quantiles and arithmetic, and writes `forecasts/numbers/2026-08-25_full.csv`.

## Checks

The script asserts the exact requested header; 32 rows total and 16 rows per country; integer, non-negative values; `lo90 <= lo50 <= median <= hi50 <= hi90`; non-decreasing cumulative 90% widths; cumulative values no less than their anchors; and exact anchor-plus-running-new arithmetic at every horizon. It completed successfully for the CSV delivered with this note.
