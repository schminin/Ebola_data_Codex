# Reporting-delay/backfill nowcast — 12 August 2026

## Scope and dates

- **Forecast date:** 2026-08-12 (the supplied UTC run date).
- **Current reporting-week cohort:** week ending **2026-08-09**. This is the last completed Sunday-ending reporting week before the frozen national DRC update on 10 August; the subsequent one-day partial week is not treated as a completed cohort.
- **Anchors:** DRC 2026-08-10; Uganda 2026-07-28. The anchors are country-specific because those are the last dates actually present in their respective numerical series.
- **Countries:** DRC and Uganda, as specified for the active cross-border outbreak. Uganda is retained because its source records 5 local cases (not only imported/medevac cases); it also records 15 imported cases. It is not a single imported/recovered medevac-only observation.
- **Horizons:** +1, +2, +3 and +4 end on 2026-08-16, 2026-08-23, 2026-08-30 and 2026-09-06.

This is a population-level estimate of **recoverable reporting delay** for the 3–9 August cohort. It is not a forecast of future incidence, and it does not equate late reports with the permanent undercount. The residual `still_unreported_fraction` at +4 is only the bridge to the separately estimated permanent-undercount tail.

## Evidence read

1. `data/processed/DRC_numerical_data_daily.csv` (national cumulative report-date series). The latest values are 4,449 cases and 2,061 deaths on 2026-08-10. It gives 3,802/1,707 on 2026-08-02, 4,381/2,011 on 2026-08-09, and 3,262/1,437 on 2026-07-26.
2. `data/processed/DRC_numerical_data_daily_metadata.json` (latest-date provenance and the 2026-08-07 INSP fallback marker). The 7 August row in the combined series is 3,636 cases and 1,551 deaths, below both adjacent reporting totals, so it is treated as an irregular compilation/revision signal rather than negative incidence.
3. `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_cases.csv`; the metadata in `data/processed/uganda/numerical_data_uganda_metadata.json` says the dashboard is as of 2026-07-28. The numerical snapshot is unchanged at 20 confirmed cases, 2 deaths, 5 local cases, 15 imported cases, and zero active contacts on 17, 20, 21 and 28 July. The daily case series is also flat at 20 through 28 July.
4. `data/context-summaries/context_summary.json`, especially the records beginning at lines 18744, 18932, 19032, 19106, 19407 and 19543. These report delayed confirmation/under-estimation linked to access constraints; three Tshopo samples still awaiting results on 30 July; days with no Tshopo laboratory results or no provincial deck; divergence requiring surveillance/laboratory harmonisation; incomplete care monitoring in newly affected Haut-Uele; an identified need to assess delay in return of laboratory results; and the 9 August Africa CDC warning of weak alert escalation and incomplete contact listing. Only these high-level surveillance findings are used.
5. `prior_forecasts/future_underreporting/2026-08-11.csv` was inspected only as a prior forecast comparison. No same-setting prior reasoning file is mounted in `reasoning/`.

There is no onset-date-by-report-date line list or frozen vintage panel in this repository. Consequently, no empirical occurrence-cohort completion curve can be calculated directly; the delay allocations below are conservative, evidence-constrained judgments, with deliberately broad intervals.

## Arithmetic and interpretation of truncation

### DRC

The reported increment for the current week is:

- cases: 4,381 (9 Aug) − 3,802 (2 Aug) = **579**;
- deaths: 2,011 − 1,707 = **304**.

For comparison, the preceding weekly increments are 3,802 − 3,262 = **540 cases** and 1,707 − 1,437 = **270 deaths**. Thus current/preceding-week ratios are 579/540 = **1.072** for cases and 304/270 = **1.126** for deaths: a large and still-rising reported flow, rather than evidence that the latest cohort is complete.

The series also has a large reporting irregularity: from 6 to 7 August, cases fall from 4,120 to 3,636 (−484) and deaths from 1,850 on 5 August to 1,551 (−299); from 7 to 8 August they rise to 4,209 (+573) and 1,916 (+365), respectively. The metadata identifies a 7 August fallback. These are not interpreted as negative events, but they demonstrate that the near-real-time point can be revised/compiled irregularly. The qualitative summaries add a slow tail: missed or delayed alerts, intermittently absent provincial reports, outstanding results, and a need for data harmonisation. Delayed death attribution is given a larger and slower tail than case confirmation because death reporting is specifically affected by delayed confirmation and access-related under-estimation in the evidence.

### Uganda

The relevant numerical series is **15 days stale** at the forecast date: 12 Aug − 28 Jul = 15 days. Within its last 11 calendar days represented by snapshots (17–28 July), all four snapshots remain 20 cases and 2 deaths, and the last daily series date remains 20 cases. The snapshot also has zero active contacts and 831 contacts completing follow-up. This supports a low central recoverable-delay fraction conditional on a current-week case/death, rather than evidence of a continuing growing backlog.

The age of the dashboard means that very recent reporting cannot be observed, so the 90% bounds are materially wider than the flat counts alone suggest. There is no observed Uganda revision/backlog dump in the available series with which to estimate a long empirical tail. The estimate therefore concentrates recoverable delay in +1 and +2 while retaining a small +4 residual.

## Chosen delay PMFs and mapping to CSV quantities

All figures below are fractions of the true occurrence-week cohort. `unreported_this_week` is the total initially missing fraction. Each subsequent `late` value is an incremental arrival fraction; `still` is what remains missing after that horizon.

| Country / metric | Initial missing | +1 late | +2 late | +3 late | +4 late | Still at +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.520 | 0.235 | 0.145 | 0.085 | 0.035 | 0.020 |
| DRC deaths | 0.610 | 0.225 | 0.170 | 0.125 | 0.055 | 0.035 |
| Uganda cases | 0.060 | 0.032 | 0.015 | 0.007 | 0.002 | 0.004 |
| Uganda deaths | 0.080 | 0.038 | 0.020 | 0.011 | 0.005 | 0.006 |

Median coherence arithmetic:

- DRC cases: 0.235 + 0.145 + 0.085 + 0.035 + 0.020 = **0.520**; still = 0.285, 0.140, 0.055, 0.020.
- DRC deaths: 0.225 + 0.170 + 0.125 + 0.055 + 0.035 = **0.610**; still = 0.385, 0.215, 0.090, 0.035.
- Uganda cases: 0.032 + 0.015 + 0.007 + 0.002 + 0.004 = **0.060**; still = 0.028, 0.013, 0.006, 0.004.
- Uganda deaths: 0.038 + 0.020 + 0.011 + 0.005 + 0.006 = **0.080**; still = 0.042, 0.022, 0.011, 0.006.

## Implied DRC late-report counts for scale only

These are not an incidence forecast and do not appear in the CSV. They merely translate the fraction model using the reported current-week flows as a denominator proxy.

- Cases: on-time share = 1 − 0.520 = 0.480; implied true cohort ≈ 579/0.480 = **1,206**. Implied late arrivals are about **283, 175, 103, and 42** in +1 to +4, leaving about **24** still absent at +4.
- Deaths: on-time share = 1 − 0.610 = 0.390; implied true cohort ≈ 304/0.390 = **779**. Implied late arrivals are about **175, 132, 97, and 43**, leaving about **27** still absent at +4.

Uganda's last observed totals are too small, stale, and flat to make an informative count translation; using them as an occurrence-week denominator would falsely imply current incidence. Its output is therefore kept strictly fractional.

## Uncertainty and checks

- The largest uncertainty is that the repository lacks a dated occurrence/report linkage and lacks successive frozen vintages, so the exact completion curve is not identifiable.
- For DRC, the direction of uncertainty is toward a slower tail if intermittent provincial reporting, access constraints, or record harmonisation persist; a faster +1–+2 catch-up remains plausible if pending reports are consolidated quickly.
- For Uganda, the dominant uncertainty is dashboard staleness versus genuinely quiet transmission; the flat last series and completed contacts lower the median, while the stale anchor widens the upper tail.
- CSV checks: 36 data rows (18 per country); all fractions are strictly between 0 and 1; every row has `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`; median still-missing fractions are non-increasing; and the median identities above hold exactly to three decimals.
