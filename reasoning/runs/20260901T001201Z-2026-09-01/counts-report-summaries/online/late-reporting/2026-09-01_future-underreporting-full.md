# Reporting-delay / backfill nowcast — 1 September 2026

## Scope and interpretation

- **Forecast date / frozen issue time:** 2026-09-01 / 2026-09-01T00:41:05Z (frozen source commit `fea3e23421d22c399e9c3d8f8cdb382975fb66c0`).
- **Current occurrence-week cohort:** Monday 24 August--Sunday 30 August 2026 (`current_week_ending=2026-08-30`). Horizons +1 to +4 end on 6, 13, 20 and 27 September.
- **Countries:** DRC and Uganda are kept separate, following the task's currently-affected-country definition. Germany is excluded because the repository describes a single imported medical-evacuation case without local transmission. Uganda's frozen dashboard is stale and its historical record is effectively closed, so its values are conditional completeness distributions for the task-defined current cohort; they do not assert a new Ugandan case count or a new introduction.
- **Meaning:** `unreported_this_week` is the fraction of the true occurrence-week cohort absent at the current-week report. `late_report_fraction` is the incremental, recoverable fraction expected to arrive in each following week. `still_unreported_fraction` is the cumulative remainder. The +4 remainder is a bridge to the longer/permanent-undercount tail, **not** an estimate of permanent undercount.

## Sources, dates, and handling

All current-outbreak counts come from the frozen repository, not the web.

1. `data/processed/DRC_numerical_data_daily.csv`, read 2026-09-01; and `data/processed/DRC_numerical_data_daily_metadata.json`, whose official-source links are the INRB/UMIE [national confirmed-case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [national confirmed-death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv). Both have a last coherent official observation dated **2026-08-28**, 5,945 cases and 2,862 deaths; this is the DRC `anchor_date`.
2. The same metadata records later INSP fallback extractions. Values dated 29--30 August (for example, 2,911/61 and 39/44 for cumulative cases/deaths) conflict irreconcilably with the cumulative series and are not treated as negative incidence or as revisions. They are excluded from the reporting-edge calculation.
3. `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`, read 2026-09-01. The preserved dashboard snapshot is dated **2026-07-28** (20 cases, 2 deaths, zero active contacts); it supplies Uganda's `anchor_date`. No upstream URL is retained in the frozen Uganda metadata, so no URL is inferred or substituted.
4. `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, and `data/npi-summaries/npi_summary.json`, screened through summaries reporting 30 August. They provide the high-level surveillance and access context only: missed subnational submissions, incomplete contact follow-up, security/access disruption, and response strain. They also identify the Germany record as the non-transmitting medical evacuation and record the stale/end-of-outbreak context for Uganda.
5. Method only, not outbreak figures: CDC, [*Behind the Model: Nowcasting*](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html), 30 January 2026, explains that a nowcast corrects right-truncated surveillance using historical reporting-delay distributions and that event-date/report-date archives are key to estimating them. This repository has no linked event/report dates or revision snapshots, so the PMFs below are deliberately evidence-weighted elicited distributions, with broad uncertainty rather than falsely fitted parameters.

The output and checks were produced with `tmp/build_and_check_future_underreporting.py`.

## Reporting edge and delay-shape evidence

### DRC

The current week is materially right-truncated. The only coherent totals inside its reporting edge are 5,656/2,715 (24 August), 5,713/2,755 (25 August), 5,794/2,786 (26 August), and 5,945/2,862 (28 August): a visible **+289 cases and +147 deaths** from 24 to 28 August, but no usable 27, 29, or 30 August cumulative observation. The closest preceding usable span rose from 5,105/2,420 on 17 August to 5,514/2,642 on 22 August (+409/+222); it confirms an active report-date stream but cannot identify the occurrence-week cohort, because older cohorts and reconciliation can contribute.

The qualitative record supports a heavy but mostly early recoverable tail rather than a one-week closure. National contact follow-up was below its 85% operating threshold on 28 August (84.4%) and 29 August (82.4%), with notably low values in Bas-Uele, Haut-Uele and North Kivu; the summaries also report missing Ituri submissions, point-of-entry reporting gaps, insecurity, transport constraints, and response capacity saturation. Those features support substantial +1 and +2 catch-up and a thinner +3--+4 tail. Deaths are assigned lower on-time completeness and a larger +2--+4 share because national death totals show more intermittent missing observations and retrospective reconciliation than the case stream.

### Uganda

There is no current reporting edge from which to estimate a country-specific delay curve: the only preserved snapshot is 34 days before the current week end and has no active contacts. The wider interval is therefore driven by dashboard staleness and the absence of a current cohort/revision archive, not by an assertion of hidden active transmission. As a conditional sensitivity PMF, it places most recoverable mass in +1--+2 and leaves a relatively broad +3--+4/residual tail, particularly for deaths.

## Median reporting-delay PMFs and arithmetic

Every entry below is a fraction of its country's true 24--30 August cohort. `Residual` is `still_unreported_fraction` at +4.

| Country | Metric | Missing at week end | +1 | +2 | +3 | +4 | Residual after +4 |
|---|---|---:|---:|---:|---:|---:|---:|
| DRC | cases | 0.680 | 0.310 | 0.160 | 0.080 | 0.040 | 0.090 |
| DRC | deaths | 0.760 | 0.310 | 0.200 | 0.110 | 0.055 | 0.085 |
| Uganda* | cases | 0.600 | 0.220 | 0.130 | 0.075 | 0.045 | 0.130 |
| Uganda* | deaths | 0.700 | 0.230 | 0.170 | 0.100 | 0.055 | 0.145 |

For example, DRC cases obey `0.680 = 0.310 + 0.160 + 0.080 + 0.040 + 0.090`, yielding cumulative still-missing fractions 0.370, 0.210, 0.130, and 0.090. DRC deaths yield 0.450, 0.250, 0.140, and 0.085. The output uses the same subtraction identity for all four country-metric combinations. `*` Uganda values are conditional and do not imply a positive current-week burden.

## Implied late counts: deliberately limited scale check

For DRC only, a deliberately strong illustrative assumption attributes all observed 24--28 August report-date increments to on-time reports of the current cohort. With on-time fractions 0.320 for cases and 0.240 for deaths, +289 cases implies a cohort of about **903 cases**, and +147 deaths implies about **613 deaths**. The median PMFs would then translate to approximately 280, 145, 72 and 36 late case reports (+1--+4), with 81 still missing after +4; and 190, 123, 67 and 34 late death reports, with 52 still missing after +4.

This is only a scale check, not a four-week count forecast: daily cumulative movements mix reporting dates, prior occurrence cohorts, and reconciliation. Uganda has no defensible current-week count for this conversion.

## Validation and uncertainty

`forecasts/future_underreporting/2026-09-01_full.csv` contains 36 data rows (18 per country), with the exact requested header. The build script verifies row count/structure, every [0,1] bound, interval ordering, median mass balance, the cumulative subtraction identity, and monotonic non-increase of `still_unreported_fraction`.

The main uncertainty is structural: there are no case-linked occurrence/report dates or archived snapshots to fit a delay distribution. DRC additionally has a partially missing week and malformed fallback totals, while Uganda has a stale dashboard. Accordingly, this is a recoverable reporting-delay/backfill nowcast with wide predictive intervals, kept distinct from permanent under-ascertainment.
