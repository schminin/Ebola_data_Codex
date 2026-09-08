# Reporting-delay / backfill nowcast — 8 September 2026

## Scope and interpretation

- **Forecast date / frozen issue time:** 2026-09-08 / 2026-09-08T00:39:10Z (frozen source commit `79d81d2ebb870673624d6aebb4733bad9988cfda`).
- **Current occurrence-week cohort:** Monday 31 August–Sunday 6 September 2026 (`current_week_ending=2026-09-06`). The latest frozen DRC report is for 5 September, so the current weekly reporting edge is observed through Saturday only; `anchor_date=2026-09-05`. Horizons +1 to +4 end on 13, 20 and 27 September and 4 October.
- **Countries:** DRC and Uganda are retained separately because this task defines them as the countries with ongoing reported transmission. Germany is excluded: the repository's spread summary describes a single imported medical-evacuation case with no local transmission.
- **Meaning:** `unreported_this_week` is the fraction of the true occurrence-week cohort missing at the end of its own reporting week. `late_report_fraction` is the incremental, recoverable share expected in each subsequent reporting week. `still_unreported_fraction` is the remaining cumulative share. Its +4 value is only the bridge to a longer/permanent-undercount tail; it is **not** an estimate of permanent under-ascertainment.

## Sources, dates, and method

All outbreak counts and outbreak-context facts below come from the frozen repository; no web outbreak figures were used.

1. `data/processed/DRC_numerical_data_daily.csv`, read 2026-09-08: official national cumulative reports are 6,100 cases / 2,950 deaths on 30 August and **6,604 / 3,175** on 5 September. `data/processed/DRC_numerical_data_daily_metadata.json`, read the same day, identifies the underlying INRB/UMIE [confirmed-case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed-death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), both current through 2026-09-05, and links the latest national [INSP SitRep 114](https://insp.cd/sitrep-n114-mvebdb-06-09-2026/) (reporting day 5 September; publication 6 September 2026).
2. `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`, read 2026-09-08: the retained dashboard snapshot is dated **2026-07-28**, with 20 confirmed cases, 2 deaths and zero active contacts. The frozen metadata does not preserve an upstream URL, so none is substituted.
3. `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, and `data/npi-summaries/npi_summary.json`, read 2026-09-08. Their latest INSP/Africa CDC source histories run to 2026-09-06; they supply only high-level surveillance, access and geographic-expansion context. In particular, the DRC surveillance-quality record last updated 5 September records national contact follow-up of 85.7%, with North Kivu 83.5%, Bas-Uele 70.4%, Haut-Uele 70.1% and Tshopo 69.6%; insufficient dedicated surveillance teams remained cited for Bas-Uele.
4. Method source only, not outbreak figures: CDC, [*Behind the Model: Nowcasting*](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html), published **2026-01-30** and accessed 2026-09-08. It explains right truncation and the use of historical event/report-date archives to estimate delay distributions, metric- and location-specific uncertainty, and the need for prediction intervals. This repository has neither case-linked event/report dates nor a serial-vintage archive, so the delay PMFs here are transparent evidence-weighted elicitation, not fitted empirical distributions.

No build script was used. The CSV was written directly and then read-only validated with `awk` (row count) and a short `python3 -c` check (range, interval order, mass balance and cumulative subtraction); no external data were fetched by the check.

## Reporting edge and delay-shape evidence

### DRC

For the prior complete reporting week (24–30 August), the national report-date totals rose by 516 cases and 270 deaths (5,584 to 6,100; 2,680 to 2,950). In the six observed days of the current Monday–Sunday reporting week (31 August–5 September), they have already risen by **504 cases and 225 deaths**. These are report-date movements, not occurrence-week incidence: they mix new reports, delayed confirmations and reconciliation. The current week's Sunday report is absent, making the newest weekly point mechanically right-truncated by at least one day; even the Saturday reports have had little time to include events near the end of their occurrence week.

The qualitative evidence supports a large, front-loaded recoverable tail rather than treating the observed increment as final. The national daily contact-follow-up rate was only just above its 85% threshold on 5 September, with markedly weaker performance in four affected provinces and continued staff shortfalls in Bas-Uele. The summaries also record newly affected North Kivu health zones at the reporting edge (including Kayna on 4 September and recent reports from Biena and Manguredjipa), incomplete surveillance in Haut-Uele, and access/community constraints in several provinces. These features favour substantial +1/+2-week consolidation and a persistent +3/+4 tail. Deaths are assigned lower same-week completeness and a somewhat longer tail because the repository's surveillance-quality summary explicitly notes that confirmed-death totals can be underestimated while late confirmation and data harmonisation proceed; this is a reporting-data distinction, not a clinical statement.

### Uganda

There is no contemporary Uganda reporting edge or revision archive: the latest country snapshot predates the assessed week by 40 days, ends on 28 July and records no active contacts. It therefore supplies neither a new current-week count nor evidence that current hidden burden is positive. Uganda's four PMFs are consequently **conditional sensitivity distributions** retained for the task-defined country scope. They have broader intervals and a modestly larger residual than DRC because there is no country-specific current delay evidence; the central shape remains front-loaded in +1/+2 weeks solely as an explicit, uncertain reporting-delay assumption.

## Median delay PMFs and arithmetic

Each number is a fraction of its country's true 31 August–6 September occurrence-week cohort. `Residual` is the +4 `still_unreported_fraction`.

| Country | Metric | Missing at week end | +1 | +2 | +3 | +4 | Residual after +4 |
|---|---|---:|---:|---:|---:|---:|---:|
| DRC | cases | 0.680 | 0.300 | 0.155 | 0.080 | 0.040 | 0.105 |
| DRC | deaths | 0.760 | 0.300 | 0.200 | 0.105 | 0.055 | 0.100 |
| Uganda* | cases | 0.650 | 0.215 | 0.140 | 0.095 | 0.055 | 0.145 |
| Uganda* | deaths | 0.750 | 0.220 | 0.180 | 0.120 | 0.075 | 0.155 |

For example, DRC cases obey `0.680 = 0.300 + 0.155 + 0.080 + 0.040 + 0.105`, giving remaining missing fractions of 0.380, 0.225, 0.145 and 0.105. DRC deaths analogously give 0.460, 0.260, 0.155 and 0.100. The CSV uses this same subtraction identity for all country-metric combinations. `*` Uganda results are conditional and do not assert positive current-week incidence.

## Implied late counts: intentionally limited scale check

For DRC only, a deliberately strong illustrative assumption assigns every report-date increment observed through 5 September to the current occurrence-week cohort and treats it as on-time. With on-time fractions of 0.320 for cases and 0.240 for deaths, the 504 recorded cases imply a cohort of about **1,575** and the 225 recorded deaths about **938**. Applying the median PMFs would correspond to about 472, 244, 126 and 63 later case reports (+1 to +4), with 165 still absent after +4; for deaths, about 281, 188, 98 and 52 later reports, with 94 still absent after +4.

This is a scale check, not a four-week count forecast: it excludes the unobserved Sunday report and report-date increments inherently include older occurrence cohorts and reconciliation. Uganda has no defensible current-week count for a similar conversion.

## Validation and uncertainty

`forecasts/future_underreporting/2026-09-08_full.csv` has the requested header, 36 data rows (18 per country), and three-decimal fractions. Validation checked that all fractions are in [0,1], all intervals satisfy `lo90 <= lo50 <= median <= hi50 <= hi90`, each median satisfies the stated mass balance to 0.001, and each median still-unreported sequence is non-increasing and equals the running subtraction from its associated late fractions.

The main uncertainty is structural: the frozen data do not contain linked occurrence/report dates or serial report vintages, and the national DRC cumulative stream cannot identify which week produced a later report. DRC's unfinished report week, active reporting, provincial surveillance gaps and ongoing expansion support a higher right-truncation correction than last week, but cannot justify a narrow fitted PMF. Uganda's stale snapshot warrants materially wider uncertainty. These estimates describe recoverable reporting delay only; the remaining +4 fraction is merely the bridge to the separately estimated longer/permanent-undercount tail.
