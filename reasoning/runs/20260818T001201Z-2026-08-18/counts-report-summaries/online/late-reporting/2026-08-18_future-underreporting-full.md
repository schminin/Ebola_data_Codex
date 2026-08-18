# Reporting-delay / backfill nowcast — 18 August 2026

## Scope, dates, and interpretation

- **Forecast date / frozen issue time:** 2026-08-18 / 2026-08-18T00:22:18Z.
- **Current reporting cohort:** the most recent completed Monday--Sunday reporting week, **10--16 August 2026** (`current_week_ending=2026-08-16`).  Late-report horizons end on 23 and 30 August and 6 and 13 September.
- **Anchors:** DRC is anchored on **11 August 2026**, the latest internally consistent national case and death observations. Uganda is anchored on **28 July 2026**, the date of its last dashboard snapshot. The country rows are kept separate as required: DRC and Uganda. The Uganda fractions are conditional reporting-completeness estimates: the frozen Uganda series has no observed current-week cases, so there is no defensible non-zero current-week count to nowcast.
- **Meaning:** all outputs are fractions of the true occurrence-week cohort. `unreported_this_week` is the fraction absent by the end of the cohort week; `late_report_fraction` is the incremental recoverable share arriving in each later week; and `still_unreported_fraction` is the cumulative remainder. The +4 remainder is a bridge to permanent undercount, **not** an estimate of permanent undercount itself.

## Sources and data handling

Outbreak numbers and status come only from the frozen repository.

1. `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`, read 18 August. The metadata identifies the official INRB/UMIE processed [national confirmed-case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [national confirmed-death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), and national INSP situation reports through 15 August. Values dated 12--15 August in the combined file are unusable for national totals (`1` cases on 12--15 August and 4,194 deaths on 15 August); the metadata labels them as fallbacks. They are excluded rather than treated as revisions. The last coherent pair is 4,566 cases and 2,128 deaths on 11 August.
2. `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`, read 18 August. The latest snapshot is 28 July: 20 confirmed cases, two deaths, zero active contacts, and zero admissions. The historical series is stale relative to this forecast date.
3. `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, and `data/npi-summaries/npi_summary.json`, screened for the newest entries (through 16 August). Safe population-level signals used were continued access constraints in Ituri, North Kivu, Tshopo, and Haut-Uele; surveillance-data-quality entries through 16 August; and reports of new active DRC locations through 15 August. The frozen spread summary also records Uganda's 28 July end-of-outbreak declaration and no new confirmed case since 22 June; this is why Uganda is conditional and has broad intervals.
4. Method framing only: CDC explains that nowcasting corrects right-truncated surveillance using historical report-delay patterns and that paired event/report dates plus archived snapshots are important for estimating the delay distribution ([CDC, *Behind the Model: Nowcasting*, 30 January 2026](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html)). This repository has neither a cohort-level event-date/report-date file nor successive frozen revisions, so this is an evidence-weighted delay judgement, not a fitted delay model.

The calculation and validation are in `tmp/build_and_check_future_underreporting.py` (written for this run). No web outbreak figure was used.

## Reporting-edge evidence and chosen delay shapes

### DRC

The national cumulative series is visibly unstable at the reporting edge. From 2 to 9 August it rose from 3,802 to 4,381 cases (+579) and from 1,707 to 2,011 deaths (+304), but the 7 August fallback snapshot temporarily falls to 3,636 cases and 1,551 deaths before the 8 August values rebound to 4,209 and 1,916. The two reliable in-cohort updates then rise from the 9 August value to 4,566 cases (+185) and 2,128 deaths (+117) by 11 August. Since the current 10--16 August cohort has only its first two days covered by consistent numerics, its right truncation is materially worse than the 12 August prior cohort.

The qualitative summaries support a tail beyond the first catch-up week: active expansion across several provinces, contemporaneous surveillance-data-quality entries, and ongoing access constraints can defer aggregation and reconciliation. The large rebound after the 7 August low point is treated as evidence of unstable reporting/reconciliation, not as a directly measurable occurrence-week backlog. Deaths receive lower current-week completeness and more +2--+4 mass because the case/death series revisions are both large and retrospective death attribution/reconciliation can lag case confirmations.

### Uganda

Uganda is retained in the requested country scope, but its data cannot identify a contemporaneous delay distribution: the final 28 July dashboard observation is already 19 days before the cohort week end, while its reported 20 cases and two deaths are unchanged and the outbreak is recorded as ended. Thus the PMF answers the conditional question, “if a current-week Uganda cohort existed in this stale feed, how much would be absent and subsequently recoverable?”, rather than implying a positive current-week burden. The stale feed and absence of revision history widen all intervals; deaths have a longer tail than cases.

## Median PMFs and arithmetic

Each row is a fraction of the true 10--16 August occurrence-week cohort. The +1--+4 cells are incremental arrival fractions. `Residual` equals `still_unreported_fraction` at +4.

| Country | Metric | Missing at week end | +1 | +2 | +3 | +4 | Residual after +4 |
|---|---|---:|---:|---:|---:|---:|---:|
| DRC | cases | 0.710 | 0.320 | 0.150 | 0.075 | 0.035 | 0.130 |
| DRC | deaths | 0.790 | 0.335 | 0.180 | 0.105 | 0.055 | 0.115 |
| Uganda | cases | 0.430 | 0.160 | 0.080 | 0.045 | 0.025 | 0.120 |
| Uganda | deaths | 0.520 | 0.180 | 0.105 | 0.065 | 0.040 | 0.130 |

For example, DRC cases obey `0.710 = 0.320 + 0.150 + 0.075 + 0.035 + 0.130`; the cumulative still-missing fractions are 0.390, 0.240, 0.165, and 0.130. DRC deaths analogously give 0.455, 0.275, 0.170, and 0.115. All other groups use the same subtraction, and the CSV records the associated marginal 50% and 90% uncertainty intervals.

## Observed-scale context, not a count forecast

If the net 9-to-11 August DRC movements (+185 cases and +117 deaths) were treated, unrealistically, as entirely on-time reports from the current cohort, the median on-time shares (0.290 cases, 0.210 deaths) imply cohort scales of roughly 638 cases and 557 deaths. Applying the selected PMFs gives rough late arrivals of 204, 96, 48, and 22 cases and 187, 100, 58, and 31 deaths at +1 through +4, with about 83 cases and 64 deaths still absent after +4. This is only an arithmetic context check: report-date cumulative changes can include older cohorts and reconciliation, so it is not a four-week count forecast.

## Validation and uncertainties

`forecasts/future_underreporting/2026-08-18_full.csv` has 36 data rows: 18 per country and nine per country-metric. The validation script checks the exact header; country/metric/quantity/horizon structure; [0,1] bounds; interval order; median mass balance; and non-increasing remaining medians.

The primary uncertainty is that the repository lacks a reporting-snapshot archive with event and report dates, while the DRC combined edge has malformed fallback values. The forecast therefore reflects a sharply right-truncated latest cohort rather than treating corrupted values as observations. It also does not identify permanent undercount: only recoverable late reports over four weeks are allocated, and the residual remains explicitly separate.
