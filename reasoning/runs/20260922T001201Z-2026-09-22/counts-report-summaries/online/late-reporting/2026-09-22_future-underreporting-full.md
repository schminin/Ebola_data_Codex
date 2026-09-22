# Reporting-delay / backfill nowcast — 22 September 2026

## Scope and interpretation

- **Forecast date / frozen issue time / source commit:** 2026-09-22 / 2026-09-22T00:29:23Z / `5d8c5f60beb980063a5fc21c652e4582461adfe0`.
- **Current occurrence-week cohort:** Monday 14 September–Sunday 20 September 2026 (`current_week_ending=2026-09-20`). DRC reporting is present through Saturday 19 September only, so the cohort has six observed reporting days and is right-truncated by the missing Sunday. Thus its `anchor_date` is **2026-09-19**. Horizons +1 to +4 end on 27 September, 4 October, 11 October, and 18 October.
- **Countries:** DRC and Uganda are retained separately, as required for the currently affected-country scope. Germany is excluded: the repository characterizes it as a single imported medical-evacuation case rather than local transmission. Uganda's retained numerical snapshot is stale and has no current reporting edge; its estimates are therefore conditional sensitivity distributions, not an assertion of contemporaneous incidence.
- **Interpretation:** Every value is a fraction of the relevant true *occurrence-week* cohort. `unreported_this_week` is the fraction absent at the end of that week. `late_report_fraction` is the incremental, recoverable part expected to arrive in the succeeding week; `still_unreported_fraction` is the remaining cumulative fraction. The +4 residual is only a bridge to the separate longer/permanent-undercount tail—it is **not** a permanent-undercount estimate.

## Sources and reproducibility

All outbreak figures and outbreak-context facts below were drawn from the frozen repository, not the web.

1. `data/processed/DRC_numerical_data_daily.csv`, read 2026-09-22, together with `data/processed/DRC_numerical_data_daily_metadata.json`. The latter identifies the upstream INRB/UMIE [national confirmed-case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [national confirmed-death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv). The frozen series ends on 19 September 2026 at **7,672 cases and 3,699 deaths**.
2. `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`, read 2026-09-22. The latest dashboard snapshot is **28 July 2026**, recording 20 confirmed cases, two deaths, and zero active contacts; it preserves neither an upstream URL nor a contemporary event/report-date or revision series.
3. `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`, read 2026-09-22. Their newest INSP-derived entries (reports through 19 September, published through 20 September) were reviewed; the context and spread summaries provide the qualitative DRC reporting signals described below, while the NPI/pharma summaries added no numerical event-to-report delay information. `reasoning/2026-09-15_future-underreporting-full.md` and `prior_forecasts/future_underreporting/2026-09-15_full.csv` were read as prior calibration only and were not copied.
4. Method only (no outbreak figures): CDC, [*Behind the Model: Nowcasting*](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html), published 30 January 2026 and accessed 22 September 2026. It explains that nowcasting adjusts right-truncated data using delay distributions estimated from archived event-date/report-date records and that delay can vary by location and time. This repository lacks those linked records and serial data vintages; the PMFs below are consequently transparent evidence-weighted elicitation with wide intervals, not a fitted empirical delay model.

The reproducibility and validation script is [`reasoning/code/2026-09-22_future_underreporting_full.py`](code/2026-09-22_future_underreporting_full.py). It writes the CSV and checks row count, ranges, interval ordering, median mass balance, and monotonic remaining fractions. It was run with `python reasoning/code/2026-09-22_future_underreporting_full.py`.

## Reporting edge and delay-shape evidence

### DRC

The last complete week (7–13 September) added **572 cases** (6,686 to 7,258) and **284 deaths** (3,226 to 3,510) in the national report-date series. In the six observed days of the current Monday–Sunday week (14–19 September), it added **414 cases** and **189 deaths** (to 7,672 and 3,699). A simple seven-day-rate extrapolation is about 483 cases and 221 deaths, but this is not an occurrence-week estimate: daily cumulative movements mix new occurrence cohorts, delayed confirmations/attribution, and reconciliation. The unreported-week fraction is consequently kept high, especially for deaths, because Sunday is absent and the most recent events have little time to enter the national stream.

The qualitative data support a front-loaded 1–2-week catch-up with a material 3–4-week tail. On 19 September national contact follow-up fell to 79.9%, attributed to reduced reporting completeness in health zones, with weak follow-up in Haut-Uele (73.6%), Ituri (79.2%), and North Kivu (81.4%). Low entry of point-of-entry/control alerts into DHIS2 Tracker was again recorded in Rwampara and Bunia on 19 September; Haut-Uele point-of-entry/control reporting was only 7 of 11 sites on 14–15 September because of connectivity. In Ituri, an intercepted body lacked documentation on 14 September and ten bodies were not documented on 15 September because of constraints and refusals. In Tshopo, refusals of contact listing and suspect investigation were still reported on 19 September. These are population-level surveillance-completeness signals; they motivate a longer death-attribution tail than for cases.

### Uganda

The source snapshot ends 54 days before the assessed week. It supplies no current-week count, data revision history, event/report-date pairing, or contemporary reporting-completeness indicator. The retained Uganda PMFs are therefore deliberately broad conditional distributions based only on the task-defined affected-country scope and the generic nowcasting principle that recent data are right-truncated; their central mass is placed at +1/+2 weeks, with a larger residual and much wider uncertainty than DRC. They should not be interpreted as evidence of positive current-week transmission.

## Median delay PMFs and arithmetic

Each table entry is a fraction of that country-metric's true 14–20 September cohort. `Residual` equals `still_unreported_fraction` at +4.

| Country | Metric | Missing at week end | +1 | +2 | +3 | +4 | Residual after +4 |
|---|---|---:|---:|---:|---:|---:|---:|
| DRC | cases | 0.680 | 0.300 | 0.160 | 0.085 | 0.050 | 0.085 |
| DRC | deaths | 0.790 | 0.300 | 0.210 | 0.115 | 0.070 | 0.095 |
| Uganda* | cases | 0.700 | 0.225 | 0.160 | 0.105 | 0.060 | 0.150 |
| Uganda* | deaths | 0.800 | 0.225 | 0.190 | 0.130 | 0.080 | 0.175 |

For example, DRC cases satisfy `0.680 = 0.300 + 0.160 + 0.085 + 0.050 + 0.085`; the cumulative fractions still missing are therefore 0.380, 0.220, 0.135, and 0.085. DRC deaths similarly satisfy `0.790 = 0.300 + 0.210 + 0.115 + 0.070 + 0.095`, yielding 0.490, 0.280, 0.165, and 0.095 remaining. The generated CSV applies the same subtraction identity separately to Uganda cases and deaths. `*` denotes conditional estimates under the stale-data limitation.

## Implied late counts: limited scale check only

For DRC only, an intentionally strong illustrative assumption assigns all of the observed six-day current report-date increment to the current occurrence-week cohort and treats it as on-time. At on-time shares of 0.320 for cases and 0.210 for deaths, 414 case reports imply roughly **1,294** cohort cases and 189 death reports roughly **900** cohort deaths. The median PMFs then imply approximately **388, 207, 110, and 65** late case reports at +1 to +4 (110 still absent after +4), and **270, 189, 104, and 63** late death reports (86 still absent after +4).

This is a consistency scale check, not a four-week count forecast: it omits Sunday and the report-date increments can contain earlier cohorts and corrections. Uganda has no defensible contemporary count for conversion.

## Validation and uncertainty

[`forecasts/future_underreporting/2026-09-22_full.csv`](../forecasts/future_underreporting/2026-09-22_full.csv) has the requested header and 36 data rows (18 per country). The script confirmed all fractions lie in [0,1], all intervals follow `lo90 <= lo50 <= median <= hi50 <= hi90`, each country-metric median obeys mass balance within 0.001, and remaining fractions are non-increasing.

The core limitation is structural: DRC offers report-date cumulative totals but no linked event/report dates or archived vintage panel, while Uganda has no contemporary surveillance edge at all. DRC's unfinished week and recent surveillance gaps support substantial recoverable backfill, but the precise split across weeks cannot be empirically identified here; the displayed intervals reflect that. The estimates are exclusively a reporting-delay/backfill nowcast, distinct from permanent undercount; the +4 residual is only the handoff point to that separately estimated tail.
