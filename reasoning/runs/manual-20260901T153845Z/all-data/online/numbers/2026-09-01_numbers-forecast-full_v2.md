# 2026-09-01 reported-numbers forecast (Full, online; v2)

## Scope and artifact

This is a four-week, population-level probabilistic forecast of **reported confirmed** case and death counts. It covers the two currently affected countries specified by the run: Democratic Republic of the Congo (DRC) and Uganda. It forecasts reported counts only, and does not make a forecast of transmission mechanisms, curve-shape change, under-ascertainment, or spillover probability.

The output is `forecasts/numbers/2026-09-01_full.csv`: 16 rows per country (case/death × new/cumulative × four horizons). The weekly reporting cut-off is Sunday: 2026-09-06, 2026-09-13, 2026-09-20, and 2026-09-27. The forecast date is 2026-09-01.

The same-date non-v2 reasoning file was mounted as a read-only prior. It was reviewed only as a prior and not copied. This v2 file is the current audit trail because the source series now contains valid 29–30 August DRC observations.

## Evidence register and anchors

| Country | Repository numerical source | Anchor used | Basis |
|---|---|---:|---|
| DRC | `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json` | 2026-08-30: 6,100 confirmed cases; 2,950 confirmed deaths | The metadata identifies 30 August as the most recent source observation for both indicators and records its INSP report source. |
| Uganda | `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, `data/processed/uganda/numerical_data_uganda_cases.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json` | 2026-07-28: 20 confirmed cases; 2 deaths | The local Ministry of Health dashboard snapshot is explicitly as-of 28 July; its final snapshot has zero active contacts and admissions. No more recent country figure was filled from the web. |

The DRC metadata records the national INSP series URLs, source date 2026-08-30: <https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv>, <https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv>, and the [INSP SitRep 108, 30 August 2026](https://insp.cd/sitrep-n108-mvebdb-30-08-2026/). These are provenance links only: all forecasted outbreak counts are taken from the frozen repository series.

For population-level calibration, I read the repository’s `data/{context,spread,npi,pharma}-summaries/`, `data/web_research/{effectiveness,acceptance,other_findings,flexible}_summary.json`, and `data/processed/README_bdbv2026_mobility_data.md`. The qualitative evidence documents late-August response disruption, incomplete/variable contact follow-up and reporting gaps in DRC; that evidence widens the DRC upper tail rather than replacing the numerical anchor. The mobility README says the local cross-border PoE table is static, non-time-aligned, and totals 30,500 mean weekly passengers across seven Uganda-facing PoEs; it is used only to avoid a literal zero upper tail for the stale Uganda series.

The high-level external source used for calibration, not for case counts, is WHO’s [IHR Emergency Committee meeting report](https://www.who.int/news/item/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo---meeting-report), published 2026-08-28 and indexed in `data/web_research/flexible_summary.json`. Its surveillance-adjusted growth discussion and ascertainment caution support retaining an asymmetric DRC upside range. No operational biological, clinical, laboratory, or treatment material was used.

## Read of the reporting series and forecast arithmetic

### DRC

The valid reported confirmed-case changes for the three most recent complete seven-day comparisons are +640 (2026-08-09 to 2026-08-16), +563 (2026-08-16 to 2026-08-23), and +516 (2026-08-23 to 2026-08-30). Death changes over the same comparisons are +367, +302, and +270. This is sustained high reporting incidence with some recent deceleration and day-to-day reporting variation, not evidence for an abrupt turning point. I therefore use weekly case medians of 550, 575, 600 and 625: near the latest observed weekly increment with modest continuation rather than a forced decline. Corresponding death medians of 285, 300, 315 and 330 retain the observed lag-aware death-to-case increment scale.

The anchor crude reported CFR is 2,950 / 6,100 = 48.36%. At +4, the median reported CFR is 4,180 / 8,450 = 49.47%. The paired cumulative 90% endpoints are 3,325 / 6,810 = 48.83% and 5,930 / 12,500 = 47.44%. Thus the forecast uses a roughly 47–50% reported-CFR band, supported by the observed recent cumulative ratio and retaining an incidence/reporting uncertainty tail.

For every percentile, cumulative values equal its anchor plus the running sum of weekly-new values. For example, DRC case median at +2 is 6,100 + 550 + 575 = 7,225; its +4 90% upper endpoint is 6,100 + 1,100 + 1,400 + 1,750 + 2,150 = 12,500. Intervals are right-skewed and widen by horizon because surveillance reach, revisions, and affected-area reporting remain uncertain.

### Uganda

The final repository dashboard observation is 20 confirmed cases and 2 deaths on 2026-07-28, with zero active contacts and admissions. Its age means a point projection of current reported incidence is not defensible. The median is therefore zero newly reported cases and deaths, while the 90% cumulative upper paths allow 30 cases and 10 deaths above anchor by +4. This is a deliberately broad sparse-count/reporting tail, informed only by the stale anchor, the country’s continued inclusion in scope, and the static local cross-border context; it is not a claimed estimate of unobserved incidence. The +4 upper reported CFR is 12 / 50 = 24%, within the broad sparse-count range around the 10% anchor CFR.

## Validation

Validation script: `tmp/validate_numbers_forecast_2026-09-01.awk`.

It checks the exact header; 32 data rows and 16 per country; horizon dates/days; non-negative integer ordered quantiles; cumulative monotonicity and widening; and the identity `cumulative = anchor + running sum(new)` for every quantile. It also checks the DRC median and 90% cumulative-CFR bands used above.
