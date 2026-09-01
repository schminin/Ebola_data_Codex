# Recoverable reporting-delay nowcast — 1 September 2026

## Scope and frame

This is a population-level nowcast of **recoverable reporting delay/backfill** for an occurrence-week cohort. It is not a four-week incidence forecast and does not estimate permanent undercount. `still_unreported_fraction` at +4 is the residual expected to be absent after four weeks, which is a bridge to, but not an estimate of, permanently missed cases or deaths.

`forecast_date` is 2026-09-01; the frozen issue time is 2026-09-01T00:41:05Z. The latest reporting cohort ends Sunday **2026-08-30** (24–30 August). The late-report weeks end 2026-09-06, 2026-09-13, 2026-09-20, and 2026-09-27.

`anchor_date` is **2026-08-28**, the final date with mutually consistent DRC case and death values in the processed daily series; it is used consistently in the CSV. The rows dated 29 and 30 August are incompatible with adjacent cumulative totals and are not used as observations. Uganda's latest country-specific observation is **2026-07-28**. The requested cross-border scope retains DRC and Uganda. Uganda had declared the known outbreak over on 28 July and no August domestic cohort is observed; its profile is therefore explicitly conditional on a true 24–30 August cohort. France is excluded: the context summary records a single imported episode that recovered without secondary transmission, not ongoing domestic transmission.

## Sources inspected and usable evidence

I used only repository materials: `data/processed/DRC_numerical_data_daily.csv` and `DRC_numerical_data_daily_metadata.json`; both Uganda processed numerical series and `uganda/numerical_data_uganda_metadata.json`; the current context, spread, NPI and pharmaceutical summaries; `data/web_research/{acceptance,effectiveness,other_findings}_summary.json`; `data/processed/README_bdbv2026_mobility_data.md`; and the cross-border-movement README. I also read `reasoning/2026-08-25_future-underreporting.md` and `prior_forecasts/future_underreporting/2026-08-25.csv` solely as earlier estimates for calibration, not as current data or copied parameters.

The mobility materials are static or historical exposure/connectivity data rather than a report-date/onset-date series: their timing and coverage do not support a numerical reporting-delay parameter. They therefore only support the decision to retain Uganda in the requested cross-border scope, not the delay PMF.

### DRC: truncation and delay shape

1. The usable daily cumulative values are 5,656 cases / 2,715 deaths on 24 August; 5,713 / 2,755 on 25 August; 5,794 / 2,786 on 26 August; and 5,945 / 2,862 on 28 August. Thus the observed report-date movement across the usable part of the cohort is `5,945 - 5,656 = 289` case reports and `2,862 - 2,715 = 147` death reports. The 27 August row (`2,824` cases, `43` deaths), 29 August row (`2,911`, `61`), and 30 August row (`39`, `44`) conflict with adjacent cumulative values; the metadata describes a fallback extraction for 30 August, so none is interpreted as a genuine revision. Two final cohort days are beyond the common anchor, and one in-cohort date is invalid: direct right truncation.
2. The same series shows the earlier, internally consistent 17–20 August movement of `5,375 - 5,105 = 270` case reports and `2,557 - 2,420 = 137` death reports. This establishes continuing high report-date movement but cannot distinguish current events from backfill, so it is not converted into an onset-to-report distribution.
3. `data/context-summaries/context_summary.json` records that WHO shaded the most recent epidemic week as incomplete because of reporting delays. For the week to 26 July, 272 of 839 additional confirmed cases and 174 of 470 additional confirmed deaths were identified through retrospective reconciliation/batch reporting. Arithmetic: `272 / 839 = 0.324` and `174 / 470 = 0.370`. The same source describes continuous cleaning, reclassification, national–provincial harmonisation, and earlier-death attachment. These are direct evidence for a large first-two-week recoverable component and a death tail.
4. The qualitative summaries document continuing incomplete provincial reporting, weak alert escalation/contact listing, and access constraints. `effectiveness_summary.json` contains a high-level report of some results waiting more than four days and a reported analytical backlog; this supports delay uncertainty but is not treated as a complete turnaround distribution. The later context notes incomplete point-of-entry/control reporting on 28–30 August, reinforcing wide uncertainty rather than setting a numerical PMF.

### Uganda: data gap

`uganda/numerical_data_uganda_metadata.json` identifies 28 July as the dashboard date; `numerical_data_uganda_cases.csv` reports no confirmed cases after 22 June through 28 July; and `numerical_data_uganda_numerical_values.csv` records 20 cumulative cases and two deaths on 28 July. The context and acceptance summaries record Uganda's 28 July end declaration, while the task explicitly keeps the cross-border country in scope. There is no Uganda August occurrence-date, report-date, revision, or backlog series in the repository. The 33-day gap from 28 July to the 30 August cohort end makes current-week observation very unlikely under the conditional-cohort framing and justifies much wider, higher estimates than DRC; it is not evidence that an August Ugandan cohort occurred.

## Chosen median delay PMF and mapping

All quantities are fractions of the true 24–30 August cohort. `u` is the share absent from the current-week report; `+k` is the incremental share reported late in that later reporting week. The final column is the four-week residual.

| Country / metric | u | +1 | +2 | +3 | +4 | residual at +4 |
|---|---:|---:|---:|---:|---:|---:|
| DRC cases | 0.620 | 0.300 | 0.140 | 0.075 | 0.040 | 0.065 |
| DRC deaths | 0.680 | 0.280 | 0.170 | 0.100 | 0.055 | 0.075 |
| Uganda cases (conditional) | 0.960 | 0.400 | 0.240 | 0.140 | 0.080 | 0.100 |
| Uganda deaths (conditional) | 0.980 | 0.340 | 0.230 | 0.170 | 0.100 | 0.140 |

Median coherence arithmetic:

- DRC cases: `0.300 + 0.140 + 0.075 + 0.040 + 0.065 = 0.620`; remaining shares are `0.320, 0.180, 0.105, 0.065`.
- DRC deaths: `0.280 + 0.170 + 0.100 + 0.055 + 0.075 = 0.680`; remaining shares are `0.400, 0.230, 0.130, 0.075`.
- Uganda cases: `0.400 + 0.240 + 0.140 + 0.080 + 0.100 = 0.960`; remaining shares are `0.560, 0.320, 0.180, 0.100`.
- Uganda deaths: `0.340 + 0.230 + 0.170 + 0.100 + 0.140 = 0.980`; remaining shares are `0.640, 0.410, 0.240, 0.140`.

The DRC on-time fractions (0.380 for cases and 0.320 for deaths) are higher than the prior issue because the anchor has advanced from 20 to 28 August, leaving two, rather than four, unobserved end-week days. The profile still places most recoverable missing reports into +1 and +2 because of measured batch reconciliation, while maintaining a larger and longer death tail because earlier deaths were retrospectively attached.

## Implied counts for context only

These are mechanical illustrations, not independent count forecasts. If the 289 cases and 147 deaths observed between 24 and 28 August were treated as on-time reports for the current cohort, the medians imply `289 / (1 - 0.620) = 761` true cases and `147 / (1 - 0.680) = 459` true deaths. Applying the PMF gives approximately 228, 107, 57, and 30 late case reports in +1 to +4 (49 residual), and 129, 78, 46, and 25 late death reports (34 residual). Because those observed increments include an invalid-date gap and can contain older backfill, these are only scale illustrations.

No corresponding Uganda count calculation is justified: there is no observed August cohort and no August report-date series. The CSV reports fractions only.

## Uncertainty and checks

The dominant DRC uncertainty is the unresolved mixture of contemporaneous reports, late reports, reclassification, and the two days after the common anchor. Uganda's uncertainty is much larger because the dashboard is stale and the conditional cohort itself is unobserved. The CSV uses ordered 50% and 90% intervals, all fractions are in `[0,1]`, each median PMF sums to `u`, and median still-unreported fractions are non-increasing. It remains a recoverable reporting-delay/backfill nowcast, not a permanent-underreporting estimate or a forecast of four-week counts.
