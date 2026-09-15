# Four-week reported-numbers forecast — 2026-09-15

## Scope and sources

This offline, counts-only forecast covers reported **confirmed** cases and deaths.  The issue date is 2026-09-15.  The prescribed active/ongoing-transmission country scope is Democratic Republic of the Congo (DRC) and Uganda; no medevac-only country is included.  `+0` is the last reliable country observation.  Sunday is used as the reporting week-ending: the DRC file includes Sunday records (for example 2026-08-30 and 2026-09-06), as does the Uganda cases file (for example 2026-07-26).  The four Sunday targets on or after the issue date are 2026-09-20, 2026-09-27, 2026-10-04, and 2026-10-11.

Files read:

| File | Use |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` | DRC national cumulative confirmed cases and confirmed deaths, through 2026-09-12. |
| `data/processed/uganda/numerical_data_uganda_cases.csv` | Uganda daily new and cumulative confirmed cases, through 2026-07-28. |
| `data/processed/uganda/numerical_data_uganda_numerical_values.csv` | Uganda cumulative confirmed cases and deaths, through 2026-07-28. |
| `reasoning/2026-09-08_numbers-forecast.md` | Prior companion reasoning, read as a prior only and not copied. |
| `prior_forecasts/numbers/2026-09-08.csv` | Previous issued forecast, read only for comparison/calibration and not copied. |

The two Uganda files agree on their common last date: 20 cumulative confirmed cases; the numerical-values file records 2 cumulative deaths.  The DRC numerical series is the current anchor source because it is the only supplied DRC daily series and has observations through 2026-09-12.

## Anchors and horizons

| Country | Anchor date | Confirmed cases | Confirmed deaths | Days to +1 / +2 / +3 / +4 |
|---|---:|---:|---:|---:|
| DRC | 2026-09-12 | 7,200 | 3,475 | 8 / 15 / 22 / 29 |
| Uganda | 2026-07-28 | 20 | 2 | 54 / 61 / 68 / 75 |

## Data read and arithmetic

### DRC

Recent Sunday-to-Sunday changes calculated directly from the cumulative-confirmed columns are:

* 2026-08-09 to 2026-08-16: cases `5,021 - 4,381 = 640`; deaths `2,378 - 2,011 = 367`; increment CFR `367 / 640 = 57.34%`.
* 2026-08-16 to 2026-08-23: cases `5,584 - 5,021 = 563`; deaths `2,680 - 2,378 = 302`; increment CFR `302 / 563 = 53.64%`.
* 2026-08-23 to 2026-08-30: cases `6,100 - 5,584 = 516`; deaths `2,950 - 2,680 = 270`; increment CFR `270 / 516 = 52.33%`.
* 2026-08-30 to 2026-09-06: cases `6,686 - 6,100 = 586`; deaths `3,226 - 2,950 = 276`; increment CFR `276 / 586 = 47.10%`.
* The final 2026-09-06 to 2026-09-12 interval is six days: cases `7,200 - 6,686 = 514`, so `514 / 6 × 7 = 599.67` reported cases per seven days; deaths `3,475 - 3,226 = 249`, so `249 / 6 × 7 = 290.50` reported deaths per seven days.  Its observed increment CFR is `249 / 514 = 48.44%`.

The anchor cumulative confirmed CFR is `3,475 / 7,200 = 48.26%`.  The week-to-week growth read is `(563 / 640 - 1) × 100 = -12.03%`, `(516 / 563 - 1) × 100 = -8.35%`, `(586 / 516 - 1) × 100 = 13.57%`, and `(599.67 / 586 - 1) × 100 = 2.39%`; the arithmetic mean is `(-12.03 - 8.35 + 13.57 + 2.39) / 4 = -1.11%` per reporting week.  This variable, near-level recent evidence does not support a sharp turning point, so I used central case increments of 600, 590, 580, and 570.  Death increments use the observed recent reported CFR and follow case reporting rather than lead it.  The aggregate source has no event-level dates from which to estimate a separate fixed death lag, so none is imposed.  The central death increments of 290, 285, 280, and 275 correspond to `290/600 = 48.33%`, `285/590 = 48.31%`, `280/580 = 48.28%`, and `275/570 = 48.25%`, consistent with the latest observed reported-CFR level.

The final anchor falls on a Saturday, so the first target covers eight days.  The 50% and 90% bands widen cumulatively with horizon and admit both the observed weekly variation and reporting-delay/backlog uncertainty; the six-day last interval is not treated as a full observed week.  For example, the +4 DRC case median is `7,200 + 600 + 590 + 580 + 570 = 9,540`; its 90% upper bound is `7,200 + 790 + 850 + 925 + 1,000 = 10,765`.  At the 90% bounds, the projected weekly death-to-case ratios range from about 44% (`140/315`) to 53% (`530/1,000`), within and close to the recent 47.10%–57.34% observed range.

### Uganda

The Uganda cases file reports no new confirmed cases for 2026-06-21 through 2026-07-28: `20 - 20 = 0` over that interval.  The numerical-values file gives 20 confirmed cases and 2 deaths at the anchor, for an observed cumulative CFR of `2 / 20 = 10%`.  This is a materially stale and thin series: 54 days separate its last observation from the first target.  It supports a zero central weekly-new path, but it does not defensibly support a zero upper tail for a chain that the task scope identifies as ongoing.

The Uganda 90% case upper increments are therefore 5, 7, 9, and 12, accumulating to 33; the death upper increments are 1, 1, 1, and 2, accumulating to 5.  At +4 that gives an upper-tail total-CFR check of `(2 + 5) / (20 + 33) = 7 / 53 = 13.21%`, a deliberately broad low-count uncertainty allowance around the sole observed 10% level.  Lower quantiles retain the observed zero-incidence path.  This uncertainty is driven by reporting staleness, not by evidence of a newly observed increase.

## Construction and self-check

`new` rows forecast the interval ending on each target Sunday.  For every country, metric, and quantile, cumulative values equal the anchor plus the running sum of same-quantile new values; hence all cumulative forecasts are at least their anchor.  All entries are non-negative integers, every row has `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`, and cumulative interval widths widen at each horizon.  The CSV contains the required header and 16 rows per country (32 forecast rows total).

This artifact forecasts reported confirmed counts only.  It does not forecast curve-shape change, spillover, or under-ascertainment.
