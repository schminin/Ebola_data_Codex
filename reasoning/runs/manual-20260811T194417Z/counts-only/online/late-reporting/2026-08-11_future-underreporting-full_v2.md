# Recoverable reporting-delay nowcast — 2026-08-11

## Scope and frame

This is a population-level **reporting-delay/backfill** assessment of the occurrence-week cohort, not a four-week incidence forecast and not an estimate of permanent ascertainment. The frozen issue time is 2026-08-11T20:16:00Z. I use Sunday-ended reporting weeks; the most recent cohort is the week ending **2026-08-09**. The DRC anchor is 2026-08-09 and the Uganda anchor is 2026-07-28. DRC and Uganda are retained as the active/ongoing-transmission countries specified for this task. No additional medevac-only country is included.

`unreported_this_week` is the share of the 2026-08-09 cohort absent from the contemporaneous report. `late_report_fraction` is the incremental share of that same cohort expected to be added in each of the next four Sunday-ended reports. `still_unreported_fraction` is the cumulative remainder at the end of each horizon. Its +4 value is a bridge to a separate permanent-undercount assessment, **not** a claim that it is the permanent undercount.

## Sources and extraction

Outbreak figures come only from the frozen repository, as required:

- `data/processed/DRC_numerical_data_daily.csv` (through 2026-08-09) and `data/processed/DRC_numerical_data_daily_metadata.json`, read 2026-08-11. The metadata identifies the upstream INRB/UMIE processed daily series for [confirmed cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed deaths](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), each with latest repository value dated 2026-08-09. It also records the [INSP 7 August situation report](https://insp.cd/sitrep-n085-mvebdb-07-08-2026/). Those URLs are provenance only; no web current-outbreak count was substituted.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`, read 2026-08-11. The repository metadata dates the dashboard snapshot 2026-07-28 and reports 20 cumulative confirmed cases and 2 deaths; its source URL is not retained in this counts-only bundle, so no external replacement was used.
- `reasoning/2026-08-11_future-underreporting-full.md` and `prior_forecasts/future_underreporting/2026-08-11_full.csv`, read as prior calibration only, not copied into this output. The independent reading of the frozen series below did not identify a reason to change the calibrated central delay allocation.
- `tmp/check_future_underreporting.py`, run 2026-08-11, checks file schema, fractions, interval ordering, row counts, and the median backfill arithmetic. Report-date increments below were calculated directly from the repository cumulative values.
- Method context only: McGough et al. (2020), [Nowcasting by Bayesian Smoothing](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735), accessed 2026-08-11. It supports treating the incomplete reporting triangle and time-varying delay distribution explicitly. The mounted data have no onset-by-report-date line list or historical revision triangle, so a fitted delay model would not be identified; this is a documented conservative discrete-PMF elicitation rather than a claimed fitted NobBS result.

## Truncation and delay-shape evidence

For DRC, the report-date cumulative values imply endpoint increments of 579 cases (`4,381 - 3,802`) and 304 deaths (`2,011 - 1,707`) in the week ending 2026-08-09. The raw series has gaps (for example, no DRC values for 28–29 July), a 22 July jump of 369 cases and 236 deaths, and an anomalous 7 August downward revision (cases 4,120 to 3,636; deaths, after the 6 August missing death value, 1,850 to 1,551), followed by 8–9 August increases to 4,381 and 2,011. The final-week totals are therefore right-truncated and the sequence demonstrates short-lag catch-up/revision, but the artificial down-and-up movement is not interpreted as a one-day outbreak surge. Deaths receive a larger, longer tail because the recent death series contains a missing value and retrospective attribution can lag case confirmation.

Uganda has no count update after the 28 July dashboard snapshot, yet the target cohort is 3–9 August. Conditional on retaining Uganda as an active affected-country cohort, the zero increment reflects severe publication right-truncation rather than identified zero occurrence. The stale snapshot makes the Ugandan uncertainty deliberately much wider and moves appreciable recovery to +2 through +4.

## Delay PMF, mapping, and arithmetic

The median missing mass is allocated to four later reporting weeks and a residual tail:

| Country / metric | Missing now | +1 | +2 | +3 | +4 | Still missing after +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.360 | 0.170 | 0.090 | 0.055 | 0.025 | 0.020 |
| DRC deaths | 0.460 | 0.190 | 0.120 | 0.075 | 0.040 | 0.035 |
| Uganda cases | 0.840 | 0.270 | 0.220 | 0.140 | 0.080 | 0.130 |
| Uganda deaths | 0.890 | 0.260 | 0.230 | 0.160 | 0.100 | 0.140 |

Thus, for example, DRC cases satisfy `0.360 = 0.170 + 0.090 + 0.055 + 0.025 + 0.020`; their cumulative still-unreported medians are 0.190, 0.100, 0.045, and 0.020. The same identity holds for every country-metric pair in the CSV. The central allocations are concentrated in +1/+2 for DRC, while Uganda is spread through +4 because an entire target week follows the last available snapshot. Intervals are elicited to be wider for the Uganda publication outage and for deaths; they are bounded away from exact 0 and 1 and are not probability distributions over outcomes.

For DRC only, a contextual conversion is possible from the report-date endpoint flow. Cases: `579 / (1 - 0.360)` gives about 905 eventual cohort reports, implying about 154, 81, 50, and 23 late reports in +1...+4, with about 18 still missing after +4. Deaths: `304 / (1 - 0.460)` gives about 563 eventual cohort reports, implying about 107, 68, 42, and 23 late reports, with about 20 still missing after +4. These are conditional arithmetic context, not a four-week count forecast. Uganda has no observed target-week increment from which to derive an absolute count; per 100 true cohort events, the late masses are 27/22/14/8 for cases and 26/23/16/10 for deaths.

## Main uncertainties

The key limitation is that this counts-only bundle contains report-date cumulative values rather than a linked occurrence-date/report-date revision triangle. Growth in true occurrence and backfill of older events cannot be separately identified, and the DRC 7 August discontinuity may be a source correction rather than ordinary backlog. For Uganda, the snapshot outage could represent publication delay or genuinely quiet reporting; that unresolved alternative drives the very broad 90% intervals. These estimates therefore quantify recoverable reporting delay only and keep the residual after +4 explicitly separate from permanent undercount.
