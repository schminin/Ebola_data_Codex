# Reporting-delay / backfill nowcast — 15 September 2026

## Scope and interpretation

- **Forecast date / frozen issue time:** 2026-09-15 / 2026-09-15T00:49:06Z (frozen source commit `5f29e89228320ed3229b0a017fb1fe86389ee8e5`).
- **Current occurrence-week cohort:** Monday 7 September–Sunday 13 September 2026 (`current_week_ending=2026-09-13`). The latest frozen DRC report is for Saturday 12 September, so the current-week edge has six observed reporting days and is mechanically right-truncated by the missing Sunday; `anchor_date=2026-09-12`. Horizons +1 to +4 end on 20 and 27 September and 4 and 11 October.
- **Countries:** DRC and Uganda are retained separately because the task defines them as the countries with ongoing reported transmission. Germany is excluded: the repository describes a single imported medical-evacuation case with no local transmission.
- **Meaning:** `unreported_this_week` is the fraction of the true occurrence-week cohort absent at the end of its own reporting week. `late_report_fraction` is the incremental, recoverable share expected in each following reporting week. `still_unreported_fraction` is the cumulative fraction still missing. The +4 value is a bridge to a longer/permanent-undercount tail, **not** an estimate of permanent under-ascertainment.

## Sources, dates, and method

All outbreak counts and outbreak-context facts come from the frozen repository; no web outbreak counts were used.

1. `data/processed/DRC_numerical_data_daily.csv`, read 2026-09-15: national cumulative totals are 6,686 cases / 3,226 deaths on 6 September and **7,200 / 3,475** on 12 September. `data/processed/DRC_numerical_data_daily_metadata.json`, read the same day, identifies the underlying INRB/UMIE [confirmed-case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed-death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), and records the fallback source as national [INSP SitRep 121](https://insp.cd/sitrep-n121-mvebdb-12-09-2026/) for reporting day 12 September (published 13 September 2026).
2. `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`, read 2026-09-15: the retained dashboard snapshot is dated **2026-07-28**, with 20 confirmed cases, two deaths, zero active contacts, and no preserved upstream URL. It contains no contemporary reporting edge or revision history.
3. `data/context-summaries/context_summary.json` and `data/spread-summaries/spread_summary.json`, read 2026-09-15, summarize INSP reports through 12 September. The newest high-level reporting signals are low entry of point-of-entry/control alerts into the DHIS2 Tracker in Ituri (11–12 September); only two of five intercepted bodies documented at two Ituri control points on 12 September; low reporting completeness/connectivity in Haut-Uele (six of 11 points reported on 11–12 September); below-threshold contact follow-up in several provinces; community refusals in North Kivu; a threatened community health worker after a death alert in Tshopo; and a newly affected Sud Ubangi province on 10 September. These are contextual reporting-completeness signals, not line-listed event/report dates.
4. Method only, not outbreak figures: CDC, [*Behind the Model: Nowcasting*](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html), published 2026-01-30 and accessed 2026-09-15. It describes right truncation, estimating report-delay distributions from event/report-date archives, location-specific variation, and prediction intervals. This repository has no linked event/report dates or serial vintage archive; the PMFs below are therefore transparent evidence-weighted elicitation rather than a fitted empirical distribution.

No build script was used. The CSV was written directly; its validation command was run from the shell and did not fetch or write external data.

## Reporting edge and delay-shape evidence

### DRC

The prior complete reporting week (31 August–6 September) added 586 cases and 276 deaths to the national report-date stream (6,100 to 6,686 cases; 2,950 to 3,226 deaths). In the six observed days of the current Monday–Sunday reporting week (7–12 September), the stream has already added **514 cases and 249 deaths** (to 7,200 and 3,475). These are report-date movements, not occurrence-week incidence: each blends contemporary reports, delayed confirmations, and reconciliation. The absent Sunday alone makes the last weekly point incomplete, and very recent occurrence-week events have had little time to enter the reported total.

The qualitative evidence supports a substantial front-loaded recoverable tail and a persistent later tail. On 11–12 September, low Ituri alert entry limited surveillance completeness; in Haut-Uele, only six of 11 point-of-entry/control sites reported due to poor connectivity; and contact follow-up remained below the 85% threshold in Haut-Uele (70.7%), Tshopo (82.0%), and Bas-Uele (83.4%). Newly affected Sud Ubangi and active reports in recently affected areas add geographic reporting heterogeneity. For deaths, 12 September documentation at the two Ituri control points captured only two of five intercepted bodies, while a threat following a community death alert in Tshopo and resistance in North Kivu point to a lower same-week death completeness and a longer reconciliation tail. These are surveillance/reporting-data considerations only.

### Uganda

The last Uganda snapshot is 49 days before the assessed week and shows no active contacts on 28 July. It contains no current-week count, data revision, onset/report pairing, or later report history. Uganda's PMFs are therefore wide **conditional sensitivity distributions** retained only for the task-defined country scope; they do not assert positive current-week incidence. Their central shape is front-loaded at +1/+2 weeks as an explicitly uncertain delay assumption, with a larger residual and substantially wider intervals than DRC because no current country-specific evidence can identify the delay.

## Median delay PMFs and arithmetic

Each entry is a fraction of the relevant country's true 7–13 September occurrence-week cohort. `Residual` is `still_unreported_fraction` at +4.

| Country | Metric | Missing at week end | +1 | +2 | +3 | +4 | Residual after +4 |
|---|---|---:|---:|---:|---:|---:|---:|
| DRC | cases | 0.700 | 0.310 | 0.165 | 0.080 | 0.045 | 0.100 |
| DRC | deaths | 0.800 | 0.310 | 0.215 | 0.115 | 0.065 | 0.095 |
| Uganda* | cases | 0.670 | 0.220 | 0.150 | 0.100 | 0.055 | 0.145 |
| Uganda* | deaths | 0.780 | 0.225 | 0.185 | 0.125 | 0.075 | 0.170 |

For DRC cases, `0.700 = 0.310 + 0.165 + 0.080 + 0.045 + 0.100`, so cumulative remaining fractions are 0.390, 0.225, 0.145, and 0.100. For DRC deaths, `0.800 = 0.310 + 0.215 + 0.115 + 0.065 + 0.095`, giving 0.490, 0.275, 0.160, and 0.095. The CSV applies the same subtraction identity to every country-metric pair. `*` Uganda's values are conditional and do not imply that a current cohort exists.

## Implied late counts: deliberately limited scale check

For DRC only, a deliberately strong illustrative assumption assigns all six-day report-date increment through 12 September to the current occurrence-week cohort and treats it as on-time. With on-time fractions of 0.300 for cases and 0.200 for deaths, 514 cases imply a cohort of roughly **1,713** and 249 deaths a cohort of roughly **1,245**. The median PMFs then correspond approximately to 531, 283, 137, and 77 late case reports at +1 through +4 (171 still absent after +4), and 386, 268, 143, and 81 late death reports (118 still absent after +4).

This is a scale check, not a four-week count forecast. It excludes the Sunday report; the observed increments include older occurrence cohorts and reconciliations, so they cannot identify a current-week true count. Uganda has no defensible contemporary count for conversion.

## Validation and uncertainty

`forecasts/future_underreporting/2026-09-15_full.csv` has the requested header, 36 data rows (18 per country), and three-decimal fractions. Validation checks: every fraction is in [0,1]; every interval obeys `lo90 <= lo50 <= median <= hi50 <= hi90`; each country-metric median satisfies mass balance to 0.001; and each still-unreported median is the non-increasing running subtraction from its late fractions.

The main uncertainty is structural: the frozen series records report-date cumulative totals, not linked occurrence/report dates or archived vintages. The DRC correction is supported by an unfinished week and contemporaneous surveillance gaps, but cannot be fit as a historical delay model. Uganda is much less identifiable because its snapshot is stale; its wide intervals and conditional wording reflect that limitation. These estimates describe recoverable reporting delay only; the +4 residual is merely the bridge to the separately estimated longer/permanent-undercount tail.
