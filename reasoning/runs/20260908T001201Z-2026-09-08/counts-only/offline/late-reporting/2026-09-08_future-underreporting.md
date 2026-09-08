# Recoverable reporting-delay nowcast — 8 September 2026

## Scope and frame

This offline, counts-only nowcast estimates **recoverable reporting delay** for the 31 August--6 September 2026 occurrence-week cohort. It is not a forecast of future infections or counts, and it is not an estimate of permanent undercount. The run context fixes `forecast_date = 2026-09-08`, issue time `2026-09-08T00:39:10Z`, frozen source commit `79d81d2ebb870673624d6aebb4733bad9988cfda`, and task `late-reporting`.

I read the prior companion `reasoning/2026-09-01_future-underreporting_v2.md` and `prior_forecasts/future_underreporting/2026-09-01.csv` only as prior calibration. The values below were re-derived from the current processed files. DRC and Uganda are included because the supplied Uganda snapshot records both 5 local and 15 imported confirmed cases; this is not a single imported/recovered medevac-only observation.

`current_week_ending` is Sunday 6 September. The four late-report weeks end 13, 20, and 27 September and 4 October. The latest DRC observation used is 5 September (`anchor_date = 2026-09-05`); the latest Uganda observation used is 28 July (`anchor_date = 2026-07-28`). Thus the DRC target-week endpoint is one calendar day unavailable, while Uganda has no observation for the target week at all.

## Evidence and hand arithmetic

### DRC

Sources read: `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`. The metadata identifies the latest confirmed case and death values as 6,604 and 3,175 on 5 September. It flags `fallback_changed_output = true` and identifies a 5 September fallback report, but the daily series contains matching case/death values; I use the published series values and retain the fallback flag as endpoint uncertainty.

For the six observed days of the target week, confirmed-case reports are `6,604 - 6,100 = 504` and confirmed-death reports are `3,175 - 2,950 = 225` (5 September minus 30 August). The analogous first six days of the preceding complete week are cases `6,041 - 5,584 = 457` and deaths `2,911 - 2,680 = 231` (29 August minus 23 August). The target-to-analogous ratios are therefore `504 / 457 = 1.103` for cases and `225 / 231 = 0.974` for deaths. This supports regular current publication through the available endpoint, while leaving one unobserved report day.

The full preceding complete week (24--30 August) adds cases `6,100 - 5,584 = 516` and deaths `2,950 - 2,680 = 270`. The preceding week adds cases `5,584 - 5,021 = 563` and deaths `2,680 - 2,378 = 302`; ratios are `516 / 563 = 0.916` and `270 / 302 = 0.894`. The series also shows a direct backlog/revision signal on 22 July: cases rose `2,905 - 2,536 = 369` and deaths `1,269 - 1,033 = 236`, against the following-day additions of 68 cases and 40 deaths. Those spikes equal about `369 / 68 = 5.4` and `236 / 40 = 5.9` such adjacent report-days. This justifies a non-zero three-to-four-week tail, larger for deaths. No historical as-of snapshots or onset-date/report-date linkage are supplied, so a cohort delay distribution cannot be identified mechanically.

### Uganda

Sources read: `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`. The metadata and numerical snapshot end on 28 July with 20 cumulative confirmed cases, 2 deaths, 5 local cases, 15 imported cases, and 3,525 total persons tested. The snapshot shows 2,482 persons tested on 17 July, so the reported testing total rose `3,525 - 2,482 = 1,043` by 28 July without a new confirmed case. The case series records zero new confirmed cases from 22 June through 28 July (the last non-zero entry is one case on 21 June).

The target week ends `2026-09-06 - 2026-07-28 = 40` calendar days after Uganda's anchor, and the issue date is 42 days after it. There is consequently no target-week report, prior-week revision, or onset/report-date linkage from which to estimate current-week completeness. Conditional on true target-week events, I set a very high missing share with wide intervals and retain a broad, multi-week catch-up allocation. This says nothing about target-week incidence.

## Median delay PMF and mapping

Each `+k` entry is the incremental fraction of the true 31 August--6 September cohort expected to arrive in that subsequent report week. `still_unreported_fraction` is cumulative absence after each horizon.

| Country / metric | missing in week report | +1 | +2 | +3 | +4 | residual after +4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.240 | 0.115 | 0.055 | 0.025 | 0.012 | 0.033 |
| DRC deaths | 0.300 | 0.130 | 0.075 | 0.035 | 0.018 | 0.042 |
| Uganda cases | 0.960 | 0.190 | 0.205 | 0.170 | 0.130 | 0.265 |
| Uganda deaths | 0.975 | 0.165 | 0.205 | 0.190 | 0.145 | 0.270 |

Hand checks: DRC cases: `0.115 + 0.055 + 0.025 + 0.012 + 0.033 = 0.240`; still missing is `0.125, 0.070, 0.045, 0.033`. DRC deaths: `0.130 + 0.075 + 0.035 + 0.018 + 0.042 = 0.300`; still missing is `0.170, 0.095, 0.060, 0.042`. Uganda cases: `0.190 + 0.205 + 0.170 + 0.130 + 0.265 = 0.960`; still missing is `0.770, 0.565, 0.395, 0.265`. Uganda deaths: `0.165 + 0.205 + 0.190 + 0.145 + 0.270 = 0.975`; still missing is `0.810, 0.605, 0.415, 0.270`.

For scale only, dividing DRC's six-day observed reports by the implied on-time shares gives approximately `504 / 0.760 = 663` true case events and `225 / 0.700 = 321` true death events. This gives rough subsequent late-report illustrations of cases `663 × (0.115, 0.055, 0.025, 0.012) = (76, 36, 17, 8)` and deaths `321 × (0.130, 0.075, 0.035, 0.018) = (42, 24, 11, 6)`. These are not future-count forecasts and omit the unavailable 6 September report day. Uganda has no target-week reported count, so per 100 true events the corresponding late reports are cases `(19, 21, 17, 13)` and deaths `(17, 21, 19, 15)`.

## Uncertainty and self-check

DRC's regular recent daily additions support materially faster catch-up than Uganda, but one missing endpoint day, a metadata fallback flag, and the 22 July dump justify broad intervals and a residual tail. Uganda's 40-day stale endpoint dominates its uncertainty: it cannot separate no current events from non-publication, hence the intentionally very high, wide missing share conditional on a true event. Deaths retain a longer/slower tail than cases in DRC because the observed historical death dump is relatively larger; Uganda's sparse death total makes its allocation especially uncertain.

The CSV has the required 13-column header and 36 rows (18 per country). Every value is in `[0,1]`; each row has `lo90 <= lo50 <= median <= hi50 <= hi90`; median still-missing values are non-increasing; and the displayed arithmetic verifies median conservation to 0.001. The `+4` residual is a bridge to later reporting and ultimately uncaptured events, not an estimate of permanent undercount.
