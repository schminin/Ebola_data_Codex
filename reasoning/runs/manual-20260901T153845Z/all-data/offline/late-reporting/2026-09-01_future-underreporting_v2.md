# Recoverable reporting-delay nowcast — 1 September 2026

## Scope and frame

This is a population-level nowcast of **recoverable reporting delay/backfill** for an occurrence-week cohort. It is not a four-week incidence forecast and does not estimate permanent undercount. `still_unreported_fraction` at +4 is the residual absent after four weeks: it bridges to, but is not itself an estimate of, permanently missed cases or deaths.

`forecast_date` is 2026-09-01 (the supplied run date). The frozen issue time is 2026-09-01T16:01:42Z. The most recent reporting cohort ends Sunday **2026-08-30** (24–30 August). The DRC numerical series is available through that date, so the common `anchor_date` is **2026-08-30**. Late-report weeks end 2026-09-06, 2026-09-13, 2026-09-20, and 2026-09-27.

The requested cross-border scope is DRC and Uganda. DRC has ongoing domestic transmission in the available reporting stream. Uganda is retained because the task explicitly specifies the current cross-border scope, but its profile is conditional on a true 24–30 August domestic cohort: its last dashboard observation is 28 July and the repository records its end-of-outbreak declaration. France is excluded because the repository describes one imported episode that recovered without secondary transmission, not ongoing domestic transmission.

## Sources read and evidence used

I used only repository files:

- `data/processed/DRC_numerical_data_daily.csv` and `DRC_numerical_data_daily_metadata.json` for the current DRC daily cumulative series and its source date; `data/processed/uganda/numerical_data_uganda_cases.csv`, `uganda/numerical_data_uganda_numerical_values.csv`, and `uganda/numerical_data_uganda_metadata.json` for Uganda.
- `data/context-summaries/context_summary.json` and `data/spread-summaries/spread_summary.json` for the high-level reporting-quality, reconciliation, and country-status evidence; `data/npi-summaries/npi_summary.json` and `data/pharma-summaries/pharma_summary.json` were checked for newer reporting-delay material but supplied no numerical occurrence-to-report delay distribution.
- `data/web_research/acceptance_summary.json`, `effectiveness_summary.json`, and `other_findings_summary.json`. The usable delay evidence is in `effectiveness_summary.json`: a single-outlet report of some results waiting more than four days and a responder statement that hundreds of samples awaited analysis. This widens uncertainty but is not treated as a full turnaround-time distribution.
- `data/processed/README_bdbv2026_mobility_data.md` and `data/raw/bdbv2026_mobility_data/data/cross-border-movements/README.md`. These describe static/historical exposure and connectivity products, not a report-date/onset-date time series. They support retaining the cross-border framing but are not assigned a numerical delay parameter.
- The supplied `reasoning/2026-09-01_future-underreporting.md` and `prior_forecasts/future_underreporting/2026-09-01.csv` were read only as the earlier solution for comparison. No parameters or output rows were copied.

### DRC: latest reporting-week movement and evidence of backfill

The daily series is report-date cumulative data, not an onset-date line list or a sequence of dated snapshots. Therefore its increments cannot identify a cohort delay distribution by themselves; they are used only to assess whether the current endpoint is present and whether it differs materially from recent report-week movement.

| Week ending | Cases cumulative | Cases weekly movement | Deaths cumulative | Deaths weekly movement |
|---|---:|---:|---:|---:|
| 09 Aug | 4,381 | `4,381 - 3,802 = 579` | 2,011 | `2,011 - 1,707 = 304` |
| 16 Aug | 5,021 | `5,021 - 4,381 = 640` | 2,378 | `2,378 - 2,011 = 367` |
| 23 Aug | 5,584 | `5,584 - 5,021 = 563` | 2,680 | `2,680 - 2,378 = 302` |
| 30 Aug | 6,100 | `6,100 - 5,584 = 516` | 2,950 | `2,950 - 2,680 = 270` |

For the three preceding weeks, the case mean is `(579 + 640 + 563) / 3 = 594`; the latest movement is lower by `594 - 516 = 78`, or `78 / 594 = 0.131`. The corresponding death mean is `(304 + 367 + 302) / 3 = 324.3`; the latest movement is lower by `324.3 - 270 = 54.3`, or `54.3 / 324.3 = 0.168`. This modest shortfall is compatible with right truncation, but also with a true change in reporting volume, so it is not converted mechanically into a missing fraction. The final two daily increments are present (`6,041 → 6,100`, +59 cases; `2,911 → 2,950`, +39 deaths), so the endpoint is not a simple missing-data day.

The qualitative evidence provides the actual delay signal. WHO's reporting-period summary to 26 July says that 272 of 839 additional confirmed cases and 174 of 470 additional confirmed deaths were identified by retrospective data reconciliation/batch reporting: `272 / 839 = 0.324` and `174 / 470 = 0.370`. WHO also shaded the most recent epidemiological week as incomplete because of reporting delays. The context summary records continuous cleaning, reclassification, and national–provincial harmonisation, including retrospective addition/attachment of deaths; it also records incomplete provincial surveillance submissions late in August (for example, point-of-entry/control reporting in Haut-Uele was 7 of 11 on 29 August and 4 of 11 on 30 August). These sources support a substantial first two-week recoverable component and a longer death tail, rather than a claim that all current-week reports are absent.

### Uganda: conditional, stale-observation profile

The Uganda metadata gives 2026-07-28 as the dashboard date. The case series has no confirmed case after 22 June through 28 July; the numerical snapshot records 20 cumulative confirmed cases and two deaths on 28 July. The context summary records that Uganda declared the outbreak over on 28 July. Consequently the gap from the last observation to the current cohort end is `33` days (`30 Aug - 28 Jul`), with no August occurrence-date, report-date, revision, or backlog series available. This is not evidence that an August Ugandan cohort occurred. It means a conditional current cohort would be almost wholly unobserved in the frozen national data, with especially wide uncertainty and a persistent residual.

## Chosen median delay PMF and mapping

All entries are fractions of the true 24–30 August cohort. `u` is the fraction absent from the current-week report, `+k` is the incremental fraction arriving in that later reporting week, and the final column is the fraction still absent after four weeks.

| Country / metric | u | +1 | +2 | +3 | +4 | residual at +4 |
|---|---:|---:|---:|---:|---:|---:|
| DRC cases | 0.550 | 0.270 | 0.120 | 0.060 | 0.035 | 0.065 |
| DRC deaths | 0.620 | 0.250 | 0.160 | 0.080 | 0.050 | 0.080 |
| Uganda cases (conditional) | 0.960 | 0.400 | 0.230 | 0.140 | 0.075 | 0.115 |
| Uganda deaths (conditional) | 0.980 | 0.340 | 0.220 | 0.160 | 0.100 | 0.160 |

Median coherence arithmetic:

- DRC cases: `0.270 + 0.120 + 0.060 + 0.035 + 0.065 = 0.550`; still missing after +1 to +4 is `0.280, 0.160, 0.100, 0.065`.
- DRC deaths: `0.250 + 0.160 + 0.080 + 0.050 + 0.080 = 0.620`; still missing is `0.370, 0.210, 0.130, 0.080`.
- Uganda cases: `0.400 + 0.230 + 0.140 + 0.075 + 0.115 = 0.960`; still missing is `0.560, 0.330, 0.190, 0.115`.
- Uganda deaths: `0.340 + 0.220 + 0.160 + 0.100 + 0.160 = 0.980`; still missing is `0.640, 0.420, 0.260, 0.160`.

The complete DRC 30 August endpoint reduces the DRC current-week missing fraction relative to an anchor that stopped before the final weekend. The first two post-week steps still receive most of the recoverable share because of the documented batch reconciliation and ongoing consolidation. Deaths receive a somewhat larger initial missing share and slower tail because retrospective death attribution/harmonisation is explicitly documented. Uganda's conditional parameters deliberately remain high and broad because the frozen country series does not observe the cohort at all, not because the data establish new transmission.

## Implied counts for context only

These are mechanical scale illustrations, not independent count forecasts. If the 516 DRC case reports and 270 DRC death reports in the report-week movement were each treated as on-time reports for the current occurrence cohort, the medians imply `516 / (1 - 0.550) = 1,147` true cases and `270 / (1 - 0.620) = 711` true deaths. The PMF would then imply about 310, 138, 69, and 40 late case reports at +1 through +4 (75 residual) and 178, 114, 57, and 36 late death reports (57 residual). Since weekly report-date movement combines contemporaneous reports, older backfill, and reclassification, these numbers are only contextual illustrations. No Uganda count illustration is warranted because there is no observed August cohort.

## Uncertainty and self-checks

The major DRC uncertainty is the unobserved mapping from report date to occurrence date: no onset-to-report or vintage series is present. It is compounded by variable provincial completeness, reconciliation, and the possible mixture of current cases with older backfill. Uganda’s uncertainty is wider still because the dashboard is 33 days stale and the profile is conditional. The CSV has 18 rows per country, all values are in `[0,1]`, every interval is ordered `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`, median residuals are non-increasing, and each median PMF sums exactly to `unreported_this_week`. This is recoverable reporting-delay/backfill nowcasting; it does not estimate permanent undercount.
