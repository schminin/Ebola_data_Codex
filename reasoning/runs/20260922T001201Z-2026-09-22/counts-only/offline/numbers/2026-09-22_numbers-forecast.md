# Four-week reported-numbers forecast — 2026-09-22

## Scope and sources

This offline, counts-only forecast covers reported **confirmed** cases and deaths. The issue date is 2026-09-22. The prescribed active/ongoing-transmission scope is Democratic Republic of the Congo (DRC) and Uganda; no medevac-only country is included. `+0` is the last reliable country observation.

Sunday is used as the reporting week-ending: the DRC file contains Sunday records (including 2026-08-30, 2026-09-06, and 2026-09-13), and the Uganda cases file contains a Sunday record (2026-07-26). The Sunday targets on or after the issue date are 2026-09-27, 2026-10-04, 2026-10-11, and 2026-10-18.

Files actually read:

| File | Use |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` | DRC national cumulative confirmed cases and confirmed deaths, through 2026-09-19. |
| `data/processed/uganda/numerical_data_uganda_cases.csv` | Uganda daily new and cumulative confirmed cases, through 2026-07-28. |
| `data/processed/uganda/numerical_data_uganda_numerical_values.csv` | Uganda cumulative confirmed cases and deaths, through 2026-07-28. |
| `reasoning/2026-09-15_numbers-forecast.md` | Prior companion reasoning, read as a prior only and not copied. |
| `prior_forecasts/numbers/2026-09-15.csv` | Previous forecast, read only for comparison/calibration and not copied. |

The two Uganda files agree at their common last date: 20 cumulative confirmed cases. The numerical-values file records 2 cumulative deaths. The DRC daily numerical series is the most recent supplied DRC evidence.

## Anchors and horizons

| Country | Anchor date | Confirmed cases | Confirmed deaths | Days to +1 / +2 / +3 / +4 |
|---|---:|---:|---:|---:|
| DRC | 2026-09-19 | 7,672 | 3,699 | 8 / 15 / 22 / 29 |
| Uganda | 2026-07-28 | 20 | 2 | 61 / 68 / 75 / 82 |

## Data read and arithmetic

### DRC

Recent Sunday-to-Sunday changes from the cumulative-confirmed columns are:

* 2026-08-16 to 2026-08-23: cases `5,584 - 5,021 = 563`; deaths `2,680 - 2,378 = 302`; increment CFR `302 / 563 = 53.64%`.
* 2026-08-23 to 2026-08-30: cases `6,100 - 5,584 = 516`; deaths `2,950 - 2,680 = 270`; increment CFR `270 / 516 = 52.33%`.
* 2026-08-30 to 2026-09-06: cases `6,686 - 6,100 = 586`; deaths `3,226 - 2,950 = 276`; increment CFR `276 / 586 = 47.10%`.
* 2026-09-06 to 2026-09-13: cases `7,258 - 6,686 = 572`; deaths `3,510 - 3,226 = 284`; increment CFR `284 / 572 = 49.65%`.
* 2026-09-13 to 2026-09-19 is six days: cases `7,672 - 7,258 = 414`, or `414 / 6 × 7 = 483.00` cases per seven days; deaths `3,699 - 3,510 = 189`, or `189 / 6 × 7 = 220.50` deaths per seven days. Its increment CFR is `189 / 414 = 45.65%`.

The consecutive weekly case-increment changes are `(516 / 563 - 1) × 100 = -8.35%`, `(586 / 516 - 1) × 100 = 13.57%`, `(572 / 586 - 1) × 100 = -2.39%`, and `(483 / 572 - 1) × 100 = -15.56%`. Their arithmetic mean is `(-8.35 + 13.57 - 2.39 - 15.56) / 4 = -3.18%` per reporting week. The latest cumulative confirmed CFR is `3,699 / 7,672 = 48.21%`.

The last interval is six rather than seven days, and the aggregate series cannot separate reporting delay from occurrence. I therefore use a modest, evidence-supported decline rather than a sharp turning point. The +1 case median uses the last six-day rate over the eight-day anchor-to-Sunday span: `414 / 6 × 8 = 552`; rounded to 555. Later central increments are 515, 480, and 450. Death medians are 260, 245, 230, and 215; their implied increment CFRs are `260 / 555 = 46.85%`, `245 / 515 = 47.57%`, `230 / 480 = 47.92%`, and `215 / 450 = 47.78%`, within the recent 45.65%–53.64% range and near the cumulative 48.21% level. No separate death lag is imposed because the supplied aggregate data do not identify one.

For example, the +4 median cumulative cases are `7,672 + 555 + 515 + 480 + 450 = 9,672`; median cumulative deaths are `3,699 + 260 + 245 + 230 + 215 = 4,649`. The cumulative 50% and 90% bands widen at each horizon to reflect the observed weekly variation, the short final DRC interval, and reporting/backlog uncertainty. At each matching DRC quantile, cumulative deaths divided by cumulative cases stay close to 48% (for example, +4: `4,249 / 8,857 = 47.97%`, `4,649 / 9,672 = 48.07%`, and `5,284 / 10,972 = 48.16%`).

### Uganda

The Uganda cases file reports no new confirmed cases from 2026-06-21 through 2026-07-28: `20 - 20 = 0`; the numerical-values file reports 2 deaths at the same 20-case anchor, an observed cumulative CFR of `2 / 20 = 10.00%`. The source is both thin and stale: 61 days separate the last observation from the first forecast target. It supports a zero median weekly-new path, but not a zero upper tail for a country defined in the task scope as ongoing.

The high 90% case increments are 7, 10, 14, and 18, accumulating to `20 + 7 + 10 + 14 + 18 = 69` cumulative cases at +4. The high 90% death increments are 1, 1, 1, and 2, accumulating to `2 + 1 + 1 + 1 + 2 = 7` deaths, for `7 / 69 = 10.14%`. The smaller 50% upper tail accumulates to 27 cases and 3 deaths at +4 (`3 / 27 = 11.11%`). These wide low-count tails reflect data staleness and do not assert a detected rise.

## Construction and self-check

`new` rows forecast the interval ending on each target Sunday. For every country, metric, and quantile, cumulative values equal the anchor plus the running sum of same-quantile new values, so all cumulative forecasts are at least their country anchor. All entries are non-negative integers; every row has `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`; and cumulative 50% and 90% interval widths widen by horizon. The CSV header exactly matches the requested schema and contains 16 rows per country (32 forecast rows total).

This artifact forecasts reported confirmed counts only. It does not forecast curve-shape change, spillover, or under-ascertainment.
