# Four-week reported-numbers forecast — 2026-09-08

## Scope and sources

This offline, counts-only forecast is for reported **confirmed** cumulative cases and confirmed deaths.  The run date is 2026-09-08.  The affected-country scope prescribed for this run is DRC and Uganda; no medevac-only country is included.  `+0` is each country's last reliable source date.  The target week-ending is Sunday: both daily series contain Sunday observations (for example, DRC 2026-08-30 and Uganda 2026-07-26), and the four targets after the issue date are 2026-09-13, 2026-09-20, 2026-09-27, and 2026-10-04.

Files read:

| File | Use |
|---|---|
| `data/processed/DRC_numerical_data_daily.csv` | DRC daily national cumulative confirmed cases and confirmed deaths, 2026-05-14 through 2026-09-05. |
| `data/processed/uganda/numerical_data_uganda_cases.csv` | Uganda daily new and cumulative confirmed cases, through 2026-07-28. |
| `data/processed/uganda/numerical_data_uganda_numerical_values.csv` | Uganda cumulative confirmed cases and deaths; its 2026-07-28 row agrees with the case file. |
| `prior_forecasts/numbers/2026-09-01_v2.csv` | Read only as the previous issued solution for calibration; it was not copied. |

No eligible `reasoning/*_numbers-forecast.md` companion prior was present in this workspace.  The two Uganda data files do not conflict at their common latest date: each reports 20 cumulative confirmed cases, and the numerical-values file reports 2 cumulative deaths.

## Anchors and horizons

| Country | Anchor date | Confirmed cases | Confirmed deaths | Days from anchor to +1/+2/+3/+4 |
|---|---:|---:|---:|---|
| DRC | 2026-09-05 | 6,604 | 3,175 | 8 / 15 / 22 / 29 |
| Uganda | 2026-07-28 | 20 | 2 | 47 / 54 / 61 / 68 |

## Data read and arithmetic

### DRC

Recent Sunday-to-Sunday confirmed case changes, taken from the DRC cumulative columns, were:

* 2026-08-02 to 2026-08-09: `4,381 - 3,802 = 579` cases; `2,011 - 1,707 = 304` deaths; increment CFR `304 / 579 = 52.50%`.
* 2026-08-09 to 2026-08-16: `5,021 - 4,381 = 640` cases; `2,378 - 2,011 = 367` deaths; `367 / 640 = 57.34%`.
* 2026-08-16 to 2026-08-23: `5,584 - 5,021 = 563` cases; `2,680 - 2,378 = 302` deaths; `302 / 563 = 53.64%`.
* 2026-08-23 to 2026-08-30: `6,100 - 5,584 = 516` cases; `2,950 - 2,680 = 270` deaths; `270 / 516 = 52.33%`.
* The right-truncated final observation window, 2026-08-30 to 2026-09-05, is six days: `6,604 - 6,100 = 504` cases and `3,175 - 2,950 = 225` deaths; `225 / 504 = 44.64%`.  Its case rate is `504 / 6 = 84` reported cases/day, or `84 × 7 = 588` per seven days.

Overall observed confirmed CFR at the anchor is `3,175 / 6,604 = 48.08%`.  The first forecast interval contains eight days (the Saturday anchor through the following Sunday): the recent rate gives `84 × 8 = 672`, rounded to a 670 central case count.  The remaining central weekly case counts are 585, 580, and 575, following the recent 516–640 weekly range without imposing a turning point.  The central death projection (330, 305, 300, 295) has implied reported CFRs of `330/670 = 49.25%`, `305/585 = 52.14%`, `300/580 = 51.72%`, and `295/575 = 51.30%`, within the observed recent 44.64%–57.34% range.  Deaths are kept close to this delayed, recent reported-CFR range rather than using the lower all-history CFR alone.

The last DRC report is three days before the issue date, so the final six-day observation interval is right-truncated and the first forecast segment is eight days.  The 50% and 90% bands consequently cover recent volatility and increasingly allow for reporting backlogs or continued higher reporting; all cumulative bounds were built by adding the running same-quantile weekly-new totals to the anchor.  For example, the +4 case median is `6,604 + 670 + 585 + 580 + 575 = 9,014`, and its 90% upper bound is `6,604 + 880 + 840 + 950 + 1,070 = 10,344`.

### Uganda

Uganda's case file shows `20 - 20 = 0` newly reported confirmed cases from 2026-06-21 through 2026-07-28.  The numerical-values file shows 20 confirmed cases and 2 deaths at 2026-07-28, giving observed cumulative CFR `2 / 20 = 10%`.  This is a thin and stale evidence base (47 days from its latest observation to the first target); it supports a zero central weekly-new path, but not a zero upper tail for an ongoing, not-closed country chain.  Upper intervals rise gradually from 5 to 10 weekly cases and retain up to one reported death per week, with cumulative upper-tail case/death increments staying compatible with a broad, data-supported low-count CFR range around the observed 10% (up to 4 deaths for 29 upper-tail cases by +4).

## Construction and checks

`new` rows are interval forecasts for each target week.  For every country, metric, and quantile, `cumulative = anchor + running sum(new)`, so cumulative forecasts never fall below their anchor.  All values are non-negative integers and each row satisfies `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`.  Cumulative interval widths expand at each horizon.  The CSV has the specified header and 16 rows per country (32 rows total): four horizons × two metrics × new/cumulative.

This artifact forecasts reported confirmed counts only.  It does not forecast curve-shape change, spillover, or under-ascertainment.
