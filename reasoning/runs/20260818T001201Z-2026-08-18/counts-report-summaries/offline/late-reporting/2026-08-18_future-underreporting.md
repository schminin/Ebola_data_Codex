# Reporting-delay/backfill nowcast — 18 August 2026

## Scope and frame

- **Forecast date:** 2026-08-18, from the supplied run context.
- **Current reporting-week cohort:** week ending **2026-08-16**, the most recent completed Sunday-ending reporting week. Horizons +1 to +4 end on 2026-08-23, 2026-08-30, 2026-09-06, and 2026-09-13.
- **Anchors:** DRC **2026-08-15** for the latest dated qualitative surveillance evidence. The latest internally usable DRC national cumulative-count values are, however, from 2026-08-11; the later combined-series rows are unusable numerical revisions/extraction artefacts, documented below. Uganda's country-specific count anchor is **2026-07-28**, its latest dashboard snapshot.
- **Countries:** DRC and Uganda. Uganda remains included because its source records **5 local cases** as well as 15 imported cases; it is not a single imported/recovered medevac-only observation. France and Germany are excluded as imported/recovered medevac-only observations with no secondary transmission.

The estimate concerns only recoverable delay/backfill for the 10–16 August occurrence-week cohort. It is not a future-incidence forecast and does not identify permanent undercount. The `still_unreported_fraction` at +4 is only the residual bridge to that separate tail.

## Repository evidence read

1. `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`. The last coherent national values are 4,449 cases / 2,061 deaths on 10 August and 4,566 / 2,128 on 11 August. The preceding complete Sunday weeks give 3,802 / 1,707 on 2 August and 4,381 / 2,011 on 9 August. The 7 August fallback (3,636 cases / 1,551 deaths) is below adjacent totals. Rows dated 12–15 August contain impossible values (one case on each of 12–15 August, and 4,194 deaths on 15 August); metadata labels these as INSP fallbacks. They are therefore evidence of a reporting/compilation break, not count changes or incidence.
2. `data/context-summaries/context_summary.json`, especially the `surveillance_data_quality` records for Tshopo and nationally dated through 15 August. Tshopo had no laboratory results on 3–4 August, missing surveillance decks on several days, 57% reporting completeness on 11 August, 51% on 12 August, then unavailable alert reporting for the period ending 14 August and non-reporting on 15 August. The national record reports incomplete contact listing (estimated actual coverage 12–18% on data as of 10 August), fragile follow-up through 15 August, and four missing health zones in the Haut-Uele consolidation. The same file records access/supply constraints and delayed operational coordination in Haut-Uele.
3. `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`. The snapshot is flat at 20 cumulative cases, 2 deaths, 5 local cases, 15 imported cases, zero active contacts, and 831 contacts completing follow-up from 17 through 28 July; metadata states that 28 July is the dashboard as-of date. It is 21 days before the current-week end, so its flat signal lowers the median but does not establish contemporary completeness.
4. `reasoning/2026-08-12_future-underreporting.md` and `prior_forecasts/future_underreporting/2026-08-12.csv`, used only as prior calibration. The new date, changed cohort, count-series anomaly and post-12-August surveillance evidence were not copied forward.

There is no onset-date/report-date line list and no sequence of frozen surveillance vintages in this workspace. An empirical cohort-completion curve therefore cannot be calculated. The allocations below are conservative, evidence-constrained reporting-delay judgments with broad uncertainty intervals.

## Hand arithmetic for truncation and delay shape

### DRC

The last complete observed weekly increments are:

- 3–9 August cases: 4,381 − 3,802 = **579**.
- 3–9 August deaths: 2,011 − 1,707 = **304**.

Only two coherent count days are available in the 10–16 August cohort:

- 10–11 August cases: 4,566 − 4,449 = **117**.
- 10–11 August deaths: 2,128 − 2,061 = **67**.

At the previous week's daily average, two days would contain 579 × 2/7 = **165.4** case reports and 304 × 2/7 = **86.9** death reports. The available two-day flows are 117/165.4 = **0.707** and 67/86.9 = **0.771** of those simple reference amounts, while **five of seven report days** lack usable national cumulative values. These comparisons are a right-truncation diagnostic, not an estimate of the occurrence-week's true case count: growth, the fall-back revision and reporting-date/occurrence-date mismatch preclude that interpretation.

The 7 August fallback followed by a +573 case rise (3,636 to 4,209) and a +365 death rise (1,551 to 1,916) by 8 August demonstrates irregular consolidation. The later unusable 12–15 August values extend this warning. Missing provincial decks, no reported laboratory results on several Tshopo days, low and lagged reporting completeness, incomplete national contact listing, and access constraints support a high initial missing fraction and a tail extending through four weeks. Deaths receive a larger/slower allocation than cases because delayed confirmation/attribution around deaths is explicitly associated with access constraints in the summary evidence and because their latest numerical flow is equally right-truncated.

### Uganda

The contemporaneous series supplies no revision or backlog dump. It is unchanged at 20/2 across the last four snapshots, and the daily case series is unchanged through 28 July. This supports a low conditional recoverable-delay median, with the arrival mass concentrated in +1 and +2. But the 21-day gap to 16 August makes a current-week completion curve unobservable, so the upper intervals are deliberately broad and larger than in the 12 August prior.

## Selected reporting-delay PMFs and mapping

All numbers are fractions of the true occurrence-week cohort. `unreported_this_week` is initial missingness; each `late` value is the incremental fraction first reported in that later week; `still` is the cumulative fraction remaining after that horizon.

| Country / metric | Initial missing | +1 late | +2 late | +3 late | +4 late | Still at +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.780 | 0.280 | 0.200 | 0.140 | 0.090 | 0.070 |
| DRC deaths | 0.830 | 0.270 | 0.220 | 0.150 | 0.100 | 0.090 |
| Uganda cases | 0.120 | 0.065 | 0.030 | 0.012 | 0.005 | 0.008 |
| Uganda deaths | 0.160 | 0.075 | 0.045 | 0.020 | 0.008 | 0.012 |

Median coherence arithmetic:

- DRC cases: 0.280 + 0.200 + 0.140 + 0.090 + 0.070 = **0.780**; still = 0.500, 0.300, 0.160, 0.070.
- DRC deaths: 0.270 + 0.220 + 0.150 + 0.100 + 0.090 = **0.830**; still = 0.560, 0.340, 0.190, 0.090.
- Uganda cases: 0.065 + 0.030 + 0.012 + 0.005 + 0.008 = **0.120**; still = 0.055, 0.025, 0.013, 0.008.
- Uganda deaths: 0.075 + 0.045 + 0.020 + 0.008 + 0.012 = **0.160**; still = 0.085, 0.040, 0.020, 0.012.

## Implied DRC late-report counts for scale only

These are not a count forecast. They use the partial 10–11 August flow as an on-time denominator proxy, which is especially uncertain because five current-week count days are unusable.

- Cases: on-time share = 1 − 0.780 = 0.220. Implied cohort proxy = 117/0.220 = **532**. The fractional allocation corresponds to about **149, 106, 74 and 48** late reports in +1 to +4, with about **37** still absent at +4.
- Deaths: on-time share = 1 − 0.830 = 0.170. Implied cohort proxy = 67/0.170 = **394**. The allocation corresponds to about **106, 87, 59 and 39** later reports, with about **35** still absent at +4.

Uganda's observed count base is old and flat; translating its fractions to counts would imply contemporary incidence from a stale cumulative total, so no Uganda count translation is made.

## Uncertainty and checks

- The primary limitation is absent report-date-to-occurrence-date linkage and absent frozen vintages; exact completion fractions are not identifiable from this repository.
- DRC uncertainty is asymmetric toward a slower tail if missing provincial reporting, insecure access or record harmonisation persist. A prompt consolidated catch-up remains plausible, hence substantial +1/+2 mass.
- Uganda uncertainty is driven by dashboard staleness versus genuinely quiet transmission: the flat/no-active-contact evidence lowers the median, while it cannot validate current-week completeness.
- The CSV has 36 rows (18 per country), the prescribed header and 3-decimal fractions. All fractions are in [0,1]; interval ordering holds in every row; median still fractions are non-increasing; and the four median identities above hold exactly to three decimals.
