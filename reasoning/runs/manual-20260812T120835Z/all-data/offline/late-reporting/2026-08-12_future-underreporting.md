# Recoverable reporting-delay nowcast — 12 August 2026

## Scope and frame

This is an offline, population-level nowcast of the reporting completion of a true **occurrence-week** cohort. It estimates recoverable reporting delay/backfill, not a four-week incidence forecast and not permanent undercount. The forecast date is 2026-08-12. I use the latest **completed** reporting-week cohort, Monday 3 August through Sunday **2026-08-09**, as `current_week_ending`; horizons +1 to +4 end 2026-08-16, 2026-08-23, 2026-08-30, and 2026-09-06.

The DRC national numerical series is current through **2026-08-10**, which is therefore its anchor date. Uganda's last dashboard observation is **2026-07-28**, which is its country-specific anchor. The requested output scope is DRC and Uganda. The Uganda source itself records 20 cumulative confirmed cases, a last case on 21 June, and an end declaration on 28 July; consequently Uganda's rows are a highly uncertain, conditional cross-border surveillance completeness profile for an August 3–9 occurrence cohort, not an assertion of a non-zero cohort. France is excluded: `data/context-summaries/context_summary.json` describes a single imported, recovered episode with no secondary transmission.

## Evidence and hand arithmetic

All quantities below trace to files read in this repository.

1. `data/processed/DRC_numerical_data_daily.csv` gives DRC cumulative confirmed cases/deaths of 3,802/1,707 on 2 August and 4,381/2,011 on 9 August. The 3–9 August **report-date** increment is therefore `4,381 − 3,802 = 579` cases and `2,011 − 1,707 = 304` deaths. The next observation is 4,449/2,061 on 10 August, or `+68/+50`; it belongs to the new, incomplete report week and is not allocated to the 3–9 August cohort.
2. The same series shows that the final completed-week count is very revision-prone. Cases were 4,120 on 6 August, 3,636 on 7 August (`−484`), 4,209 on 8 August (`+573`), and 4,381 on 9 August (`+172`). Deaths were 1,850 on 5 August, 1,551 on 7 August (`−299`), 1,916 on 8 August (`+365`), and 2,011 on 9 August (`+95`). The 8-August increase is `573 / 579 = 0.990` of the whole weekly case increment and `365 / 304 = 1.201` of the whole weekly death increment. These are revisions/backlog-release signals, not evidence that all those reports arose in the occurrence week.
3. `data/processed/DRC_numerical_data_daily_metadata.json` confirms 10 August as the latest confirmed case and death observation. It supplies no onset-date/report-date linked series or multi-vintage occurrence-week series, so the data do not identify an empirical delay distribution. `data/processed/uganda/numerical_data_uganda_metadata.json` and `data/processed/uganda/numerical_data_uganda_cases.csv` give the 28 July endpoint, 20 cumulative cases, and no August measurement.
4. The newest material in `data/context-summaries/context_summary.json` documents weak alert escalation/incomplete contact listing on 9 August, incomplete North Kivu laboratory reporting on 6–7 August, and absent or intermittent provincial surveillance reports, including Tshopo's no laboratory/IPC report on 7 August. It also records retrospective harmonisation/reclassification in newly affected provinces, including a retrospective Haut-Uele death revision. These observations support a large current shortfall and a longer death-attribution tail. They do not quantify an individual delay distribution.
5. `data/npi-summaries/npi_summary.json` records ongoing active case finding, alert investigation, mortality surveillance, contact follow-up, and expansion of surveillance support. That is evidence for much of recoverable backfill arriving early once reports are consolidated, hence the front-loaded +1/+2 allocation; persistent gaps justify a non-zero +4 residual. The mobility README (`data/processed/README_bdbv2026_mobility_data.md`) says the Uganda-border passenger figures are static means with an unknown averaging window, not a weekly reporting-delay series, so no mobility value was used as a delay parameter. The web-research summaries were reviewed for reporting context; their broad reported-versus-true burden statements concern underascertainment and are not used to set recoverable delay shares.

## Chosen delay profile and mapping

The chosen median values below are fractions of the true 3–9 August cohort. `u` is missing in the cohort-week report, the next four columns are **incremental** late reports, and the final column is still missing after four weeks.

| Country / metric | u | +1 | +2 | +3 | +4 | still missing +4 |
|---|---:|---:|---:|---:|---:|---:|
| DRC cases | 0.680 | 0.290 | 0.140 | 0.070 | 0.030 | 0.150 |
| DRC deaths | 0.800 | 0.250 | 0.190 | 0.120 | 0.060 | 0.180 |
| Uganda cases | 0.860 | 0.550 | 0.180 | 0.060 | 0.020 | 0.050 |
| Uganda deaths | 0.890 | 0.550 | 0.190 | 0.080 | 0.030 | 0.040 |

Median arithmetic (and the CSV's cumulative `still_unreported_fraction`) is:

- DRC cases: `0.290 + 0.140 + 0.070 + 0.030 + 0.150 = 0.680`; still missing is `0.390, 0.250, 0.180, 0.150`.
- DRC deaths: `0.250 + 0.190 + 0.120 + 0.060 + 0.180 = 0.800`; still missing is `0.550, 0.360, 0.240, 0.180`.
- Uganda cases: `0.550 + 0.180 + 0.060 + 0.020 + 0.050 = 0.860`; still missing is `0.310, 0.130, 0.070, 0.050`.
- Uganda deaths: `0.550 + 0.190 + 0.080 + 0.030 + 0.040 = 0.890`; still missing is `0.340, 0.150, 0.070, 0.040`.

The larger death shortfall and slower DRC death allocation reflect the documented intermittent mortality/burial-related reporting and retrospective attribution. For Uganda, the 12-day gap between the specified cohort endpoint and the last observation dominates the high `u`; the short +1-weighted catch-up is a conditional reporting-delay judgement, with deliberately wide intervals because the dataset contains no August Uganda cohort observation.

## Count-scale context and uncertainty

For DRC only, a mechanical scale check is possible, while retaining the important limitation that report-date increments include revisions. The observed 579 cases imply `579 / (1 − 0.680) = 1,809.375`, approximately 1,809 true-cohort cases; the median delayed reports would correspond to about `0.290 × 1,809 = 525`, `0.140 × 1,809 = 253`, `0.070 × 1,809 = 127`, and `0.030 × 1,809 = 54` reports in +1 through +4. For deaths, `304 / (1 − 0.800) = 1,520`; the equivalent late reports are about 380, 289, 182, and 91. These are context calculations, not count forecasts. No Uganda count-scale calculation is valid: the source provides no current cohort report and no August data.

The central uncertainty is that the frozen repository has neither a linked onset/report-date line list nor repeated data vintages by occurrence week. Revisions can reflect backlog release, reconciliation, deduplication, or reclassification, so their dates do not uniquely identify a delay PMF. Intervals are therefore broad, ordered, and bounded away from 0/1; all median identities reconcile at three decimals and cumulative still-missing shares decline. The +4 residual is a bridge to, but **not an estimate of**, permanent undercount.
