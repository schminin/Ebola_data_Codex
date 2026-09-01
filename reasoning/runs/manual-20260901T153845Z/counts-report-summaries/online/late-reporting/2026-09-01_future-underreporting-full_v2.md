# Reporting-delay / backfill nowcast — 1 September 2026

## Scope and interpretation

- **Forecast date / frozen issue time:** 2026-09-01 / 2026-09-01T16:01:42Z (frozen source commit `db1d6c81512cfb49f3f95bc5558c64430c33bd41`).
- **Current occurrence-week cohort:** Monday 24 August–Sunday 30 August 2026 (`current_week_ending=2026-08-30`). Horizons +1 to +4 end on 6, 13, 20 and 27 September.
- **Countries:** DRC and Uganda are retained separately because both meet the task-defined active/ongoing-transmission scope. Germany is excluded: the repository’s qualitative record describes a single imported medical-evacuation case without local transmission.
- **Meaning:** `unreported_this_week` is the fraction of the true occurrence-week cohort absent at the end of its own reporting week. `late_report_fraction` is the incremental, recoverable share arriving in each later week. `still_unreported_fraction` is the cumulative remainder. Its +4 value is a bridge to the longer/permanent-undercount tail, not an estimate of permanent undercount.

## Sources, dates, and method

All outbreak figures are from the frozen repository; no web outbreak figures were used.

1. `data/processed/DRC_numerical_data_daily.csv`, read 2026-09-01, and `data/processed/DRC_numerical_data_daily_metadata.json`. The latter records the official INRB/UMIE national [confirmed-cases series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed-deaths series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), both current through **2026-08-30** (6,100 cases; 2,950 deaths). The metadata also links the 30-August national report: [INSP SitRep 108](https://insp.cd/sitrep-n108-mvebdb-30-08-2026/) (reporting day 2026-08-30; accessed in the frozen input).
2. `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`, read 2026-09-01. The preserved dashboard snapshot is dated **2026-07-28**, with 20 cases, 2 deaths and zero active contacts; the frozen metadata preserves no upstream URL, so none is substituted.
3. `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, and `data/npi-summaries/npi_summary.json`, read 2026-09-01. Safe high-level INSP/Africa CDC summaries through reporting day **2026-08-30** supply surveillance completeness, reporting and access context only.
4. Method source only, not outbreak figures: CDC, [*Behind the Model: Nowcasting*](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html), **2026-01-30**. CDC describes right-truncation correction from historical event/report-date archives, notes that delays vary between locations and metrics, and emphasizes prediction intervals. This repository has no linked event/report dates or serial vintage snapshots; consequently this is a transparent evidence-weighted elicitation, not a fitted empirical delay distribution.

No build script was used. Validation was performed by the inline read-only check documented below.

## Reporting edge and delay-shape evidence

### DRC

The complete 24–30 August report-date edge rose from 5,584 to **6,100 cases** (+516) and from 2,680 to **2,950 deaths** (+270). Daily reporting remained active through Sunday, but these increments mix occurrence cohorts, delayed reports and reconciliation, and therefore cannot be treated as occurrence-week incidence. The full Sunday anchor reduces the mechanical two-day truncation present in an earlier snapshot, but it does not remove same-week right truncation: events late in the week have had little or no time to be consolidated.

The qualitative summaries support a sizeable, front-loaded recoverable tail. National contact follow-up was 84.4% on 28 August and 82.4% on 29 August (below the stated 85% threshold), recovering to 86.3% on 30 August while remaining low in Haut-Uele (68.5%), Bas-Uele (63.3%), and North Kivu (84.8%); insufficient dedicated teams were reported in the first two provinces. Bas-Uele point-of-entry/control reporting completeness was only 45% on 29 August and 55% on 30 August; an Ituri control point was non-functional for security reasons. Newly affected zones and provinces continued to appear at the reporting edge. These conditions support fast +1/+2 catch-up with a persistent +3/+4 tail. Deaths receive lower on-time completeness and a comparatively more extended tail because retrospective attribution/consolidation can remain incomplete at the report edge; this is a reporting-data distinction, not a clinical claim.

### Uganda

No current reporting edge or revision archive is available. The latest snapshot is 33 days before the assessed week end and shows zero active contacts; it supplies neither a new current-week count nor evidence of current hidden burden. The Uganda PMFs are therefore **conditional sensitivity distributions** required by the task-defined affected-country scope. Their deliberately broad uncertainty reflects dashboard staleness and lack of a country-specific delay archive; most recoverable mass is still placed in +1/+2, with a broader +3/+4 and residual tail than can be directly measured.

## Median delay PMFs and arithmetic

Each value is a fraction of its country’s true 24–30 August cohort. `Residual` is the +4 `still_unreported_fraction`.

| Country | Metric | Missing at week end | +1 | +2 | +3 | +4 | Residual after +4 |
|---|---|---:|---:|---:|---:|---:|---:|
| DRC | cases | 0.640 | 0.285 | 0.150 | 0.075 | 0.035 | 0.095 |
| DRC | deaths | 0.720 | 0.285 | 0.190 | 0.100 | 0.050 | 0.095 |
| Uganda* | cases | 0.600 | 0.215 | 0.125 | 0.075 | 0.045 | 0.140 |
| Uganda* | deaths | 0.700 | 0.220 | 0.165 | 0.100 | 0.055 | 0.160 |

For example, DRC cases obey `0.640 = 0.285 + 0.150 + 0.075 + 0.035 + 0.095`, giving cumulative still-missing fractions of 0.355, 0.205, 0.130 and 0.095. DRC deaths similarly give 0.435, 0.245, 0.145 and 0.095. The CSV applies the same subtraction identity to every country-metric pair. `*` Uganda results are conditional and do not assert a positive current-week burden.

## Implied late counts: deliberately limited scale check

For DRC only, an intentionally strong illustrative assumption treats every 24–30 August report-date increment as an on-time report from that same occurrence-week cohort. With on-time fractions 0.360 (cases) and 0.280 (deaths), the +516 cases implies a cohort of about **1,433** and the +270 deaths about **964**. Applying the median PMFs gives roughly 408, 215, 107 and 50 later case reports (+1 to +4), with 136 still missing after +4; and 275, 183, 96 and 48 later death reports, with 92 still missing after +4.

This is a scale check, not a four-week count forecast: national daily movements mix report dates, older occurrence cohorts and reconciliation. Uganda has no defensible current-week count for a corresponding conversion.

## Validation and uncertainty

`forecasts/future_underreporting/2026-09-01_full.csv` has 36 data rows (18 per country), the requested header, and 3-decimal fractions. Read-only validation checked: all values are within [0,1]; interval ordering is `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`; each median satisfies mass balance to 0.001; and all median `still_unreported_fraction` sequences are non-increasing and equal the stated running subtraction.

The main uncertainty is structural: this frozen repository lacks case-linked event/report dates and revision vintages from which to estimate an empirical delay PMF. DRC’s active reporting stream and documented incomplete surveillance support the direction and early-tail shape, but not a narrow fit; Uganda’s stale snapshot warrants still wider intervals. These estimates concern recoverable reporting delay only and remain distinct from permanent under-ascertainment.
