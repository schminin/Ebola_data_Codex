# Turning-point forecast — 2026-08-25

## Scope and output

This is a counts-only, population-level forecast of the probability that the *reported curve shape* at each future Sunday differs substantially from its anchor trajectory. It forecasts a regime classification, not case or death levels, under-ascertainment, spillover, or operational response. The mutually exclusive endpoint regimes are continued trend, plateau, peak-then-decline, and reacceleration; `any_substantial_change` is the sum of the three change regimes. A temporary change that returns to the anchor trajectory is classified from its net endpoint state (generally plateau); probabilities across horizons are therefore not constrained to be monotone.

The CSV was generated and validated by [`tmp/turning_points_generate_2026-08-25.py`](/work/tmp/turning_points_generate_2026-08-25.py), producing [`forecasts/turning_points/2026-08-25_full.csv`](/work/forecasts/turning_points/2026-08-25_full.csv). Forecast date is 2026-08-25; frozen-data issue time is `2026-08-25T00:24:36Z`; source commit is `ba6be5703853bc3ad61de0b043758df6e326a461`; execution mode is online and the data setting is counts-only.

## Countries

Included: DRC and Uganda, the specified active/ongoing-transmission outbreak settings. Uganda is retained because the repository records 20 confirmed cases including 5 local cases, so it is not a single imported/recovered case; its recorded chain is nevertheless quiescent and its snapshot is stale. No other country has a repository time series or meets this affected-country definition. Countries represented only by a single imported/recovered case are excluded.

The prior same-setting reasoning file, [`reasoning/2026-08-18_turning-point-forecast-full.md`](/work/reasoning/2026-08-18_turning-point-forecast-full.md), and read-only prior forecast [`prior_forecasts/turning_points/2026-08-18_full.csv`](/work/prior_forecasts/turning_points/2026-08-18_full.csv) were consulted only for calibration; no previous probability was copied.

## Sources and method

All current-outbreak figures, anchors, and arithmetic below come only from the frozen repository:

* DRC daily cumulative cases and deaths: [`data/processed/DRC_numerical_data_daily.csv`](/work/data/processed/DRC_numerical_data_daily.csv), with provenance and primary-series end dates in [`data/processed/DRC_numerical_data_daily_metadata.json`](/work/data/processed/DRC_numerical_data_daily_metadata.json), read 2026-08-25. The metadata identifies 2026-08-20 as the latest primary case and death series date and 5,375 / 2,557 as the respective values. It also records the upstream public source URLs for the case and death series: <https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv> and <https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv>.
* Uganda cases: [`data/processed/uganda/numerical_data_uganda_cases.csv`](/work/data/processed/uganda/numerical_data_uganda_cases.csv); Uganda deaths and final surveillance snapshot: [`data/processed/uganda/numerical_data_uganda_numerical_values.csv`](/work/data/processed/uganda/numerical_data_uganda_numerical_values.csv). Associated metadata says the dashboard is as of 2026-07-28: [`data/processed/uganda/numerical_data_uganda_metadata.json`](/work/data/processed/uganda/numerical_data_uganda_metadata.json), read 2026-08-25.
* High-level method context only (no counts, parameters, or current-outbreak information imported): Cori et al., [A new framework and software to estimate time-varying reproduction numbers during epidemics](https://pmc.ncbi.nlm.nih.gov/articles/PMC3816335/), 2013, accessed 2026-08-25. Rolling log growth is reported transparently and `exp(14r)` is used only as an indicative 14-day generation-time proxy, not a formal reproduction-number estimate.
* High-level reporting-caveat context only (no figures imported): WHO, [Alert and Response](https://www.who.int/emergencies/alert-and-response), accessed 2026-08-25. The page notes that government situation-report data can be retrospectively revised. This supports treating the observed non-monotonic cumulative values as a reporting/reconciliation uncertainty rather than transmission evidence.

## Anchor and horizon convention

The coherent weekly observations in both national series include Sunday endpoints (DRC through 2026-08-09; Uganda through 2026-07-26), confirming Sunday as the reporting-week endpoint. Later DRC rows at 2026-08-16 and 2026-08-22 are not coherent cumulative updates and are not used as anchors. The first four Sundays on or after the 2026-08-25 forecast date are 2026-08-30, 2026-09-06, 2026-09-13, and 2026-09-20.

| Country | Metric | Reliable anchor (value, date) | Leads to +1 / +2 / +3 / +4 (days) |
|---|---|---:|---:|
| DRC | Cases | 5,375; 2026-08-20 | 10 / 17 / 24 / 31 |
| DRC | Deaths | 2,557; 2026-08-20 | 10 / 17 / 24 / 31 |
| Uganda | Cases | 20; 2026-07-28 | 33 / 40 / 47 / 54 |
| Uganda | Deaths | 2; 2026-07-28 | 33 / 40 / 47 / 54 |

## Evidence and regime assessment

### DRC cases

The coherent Sunday cumulative values are 1,963 (2026-07-12), 2,423 (07-19), 3,262 (07-26), 3,802 (08-02), and 4,381 (08-09): reported weekly increments of 460, 839, 540, and 579, with latest week-over-week increment ratio `579 / 540 = 1.07`. Across the robust 11-day comparison from 4,381 on 08-09 to the 5,375 anchor, `r = ln(5375 / 4381) / 11 = 0.0187/day`; doubling time is `ln(2) / r = 37.1 days`; the indicative proxy is `exp(14r) = 1.30`. The uncorrupted final segment from 4,945 on 08-15 to 5,375 on 08-20 gives `r = 0.0167/day`, 41.5-day doubling, and proxy 1.26.

Read: reported cases remain positively growing, with mild deceleration from the final segment rather than a demonstrated plateau. The probability mass balances the persistent positive growth (continued trend and a small reacceleration component) against lower post-surge increment growth (plateau, then peak-decline increasingly plausible at longer endpoints). Case `any_substantial_change` is 0.43, 0.49, 0.52, and 0.51 at +1 through +4; continued trend is most likely at +1/+2, while plateau is the single largest change component at +3 and plateau/peak-decline are tied at +4.

### DRC deaths

Coherent Sunday cumulative deaths are 719 (2026-07-12), 967 (07-19), 1,437 (07-26), 1,707 (08-02), and 2,011 (08-09), yielding weekly increments 248, 470, 270, and 304 and ratio `304 / 270 = 1.13`. From 2,011 on 08-09 to 2,557 on 08-20, `r = ln(2557 / 2011) / 11 = 0.0215/day`, 32.3-day doubling, and an indicative proxy of 1.35. In the final valid 08-15 to 08-20 segment, `r = ln(2557 / 2325) / 5 = 0.0190/day`, 36.5-day doubling, and proxy 1.30.

Read: reported deaths continue to rise and show recent deceleration, but are lagged by roughly 1–3 weeks relative to cases and more prone to delayed consolidation. Death `any_substantial_change` is deliberately no higher than the corresponding case probability at every horizon: 0.35, 0.42, 0.46, and 0.49. Continued rise remains the largest individual regime through +4; among changes, peak-decline becomes comparatively more plausible at the longer endpoint, without being treated as an observed transmission turn.

### Uganda cases

The case anchor is 20 on 2026-07-28. Complete Sunday values are 19 (07-12), 19 (07-19), and 20 (07-26), giving weekly increments 0, 1, and 0. The final reported new case is dated 2026-06-21. Across the available 2026-07-14 to 07-28 comparison, `20 / 20 = 1.00`, so `r = 0.0000/day`; no finite doubling/halving time is defined and the indicative proxy is 1.00.

Read: quiescent/flat; continued trend means continued zero reported incidence, not cumulative growth. The long zero run is the dominant force. The 28-day gap from the data date to the frozen issue date increases right-truncation uncertainty, leaving modest, mostly reacceleration change mass: case `any_substantial_change` is 0.11, 0.14, 0.16, and 0.15.

### Uganda deaths

The final snapshots show two cumulative deaths on 2026-07-17, 07-20, 07-21, and 07-28. Thus `2 / 2 = 1.00` across the 11 available days, `r = 0.0000/day`, no finite doubling/halving time, and an indicative proxy of 1.00.

Read: continued zero new reported deaths is strongly favoured. Sparse/stale snapshots permit delayed reporting or a later reacceleration endpoint, but the lag constraint keeps death change probability below the case change probability: 0.06, 0.08, 0.10, and 0.10.

## Reporting artifacts, balance, and uncertainties

The combined DRC file is non-monotone around the anchor: cases are 4,120 on 08-06, 3,636 on 08-07, then 4,209 on 08-08; deaths are missing on 08-06, 1,551 on 08-07, then 1,916 on 08-08. Subsequent fallback rows include impossible cumulative values (one case on 08-12–08-14; 4,257 deaths on 08-16; and lower 2,642 / 2,065 values on 08-22). The metadata identifies 08-20 as the last primary series date. These are treated as parser/backfill/reconciliation artifacts rather than a peak, decline, or reacceleration signal. The 08-21 case-only row is likewise excluded because it is beyond the documented primary-series end and lacks a paired death update.

The leading indicators are a refreshed monotone DRC cumulative series, the next valid Sunday-to-Sunday case increment, and whether deaths decelerate after the observed case trajectory. For Uganda, a refreshed dated series matters more than the existing flat pattern. Key uncertainties are DRC reporting reconciliation/backfill, right truncation at both country anchors, the 28-day Uganda data gap, sparse Uganda death observations, and the endpoint rule: probabilities describe the regime *at* each Sunday, not the chance that any temporary change occurred before it.

## Self-check

The generation script verifies the requested header; 80 rows (40 per country); all probabilities with two decimals and strictly inside [0,1]; every country × metric × horizon has five events; `continued_trend + any_substantial_change = 1.00`; and `plateau + peak_decline + reacceleration = any_substantial_change` (within 0.01). It also asserts that death `any_substantial_change` never exceeds the corresponding case probability and applies no cross-horizon monotonicity constraint.
