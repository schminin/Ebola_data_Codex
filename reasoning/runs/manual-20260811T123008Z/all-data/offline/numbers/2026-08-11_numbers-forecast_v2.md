# 2026-08-11 reported-numbers forecast

## Scope and frame

This offline, all-data forecast uses repository files only. It forecasts reported **confirmed** cases and deaths, separately for DRC and Uganda; it is not an estimate of infections, under-ascertainment, an intervention effect, curve-shape change, or spillover probability. The task defines DRC and Uganda as the countries in scope. Uganda's spread summary separately reports an official outbreak-end declaration on 28 July; that is why its central forecast is zero despite being retained in the task-defined output.

The DRC anchor observations at 19 July, 26 July, 2 August and 9 August are seven days apart and fall on Sundays; Sunday is therefore the reporting-week ending used. The next four Sundays are 16 August, 23 August, 30 August and 6 September. `+0` is the anchor date and `new` is the increase since the preceding forecast point.

| Country | Anchor date | Confirmed-case anchor | Confirmed-death anchor | Days from anchor at +1/+2/+3/+4 |
|---|---:|---:|---:|---|
| DRC | 2026-08-09 | 4,381 | 2,011 | 7 / 14 / 21 / 28 |
| Uganda | 2026-07-28 | 20 | 2 | 19 / 26 / 33 / 40 |

## Evidence read

- `data/processed/DRC_numerical_data_daily.csv` supplies the DRC series. Its final paired row is 9 August: 4,381 confirmed cases and 2,011 confirmed deaths. `data/processed/DRC_numerical_data_daily_metadata.json` identifies both as the latest INSP-linked series values. The 7 August fall (3,636 cases, 1,551 deaths) is a revision/reporting artefact, not an epidemic decline.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json` end on 28 July with 20 confirmed cases, 2 deaths, 18 recoveries, and zero active contacts. The case series reports no new confirmed cases from 22 June through 28 July.
- The latest usable entries in `data/{context,spread,npi,pharma}-summaries/` and `data/web_research/{acceptance,effectiveness,other_findings,flexible}_summary.json` were reviewed. `context_summary.json` records provisional DRC data subject to reclassification, retrospective allocation, harmonisation, batch reporting and progressive consolidation (line 520); only 32.4% of confirmed infections had been detected through contact follow-up (line 762); and WHO assessed national DRC risk as very high with sustained transmission and expansion into new health zones (line 1340). `spread_summary.json` reports Uganda's last confirmed case on 21 June and national outbreak-end declaration on 28 July (lines 3114--3122), while `npi_summary.json` says all Ugandan contacts completed follow-up (line 874).
- `data/processed/README_bdbv2026_mobility_data.md` and `data/raw/bdbv2026_mobility_data/data/cross-border-movements/{README.md,processed/cross_border__poe_passengers__static.csv}` were read. They are static, sparse means for seven Uganda-side PoEs, not a current incidence series or complete crossing inventory. They only justify retaining a small non-zero Uganda upper tail.
- The mounted companion `reasoning/2026-08-11_numbers-forecast.md` and `prior_forecasts/numbers/2026-08-11.csv` were inspected as priors/comparators, not copied. The current DRC anchor advances from their 8 August value to the newer 9 August paired observation above. This `_v2` reasoning filename is used because that mounted companion is read-only.

## Arithmetic and central paths

### DRC cases

All differences are from `DRC_numerical_data_daily.csv`:

- 19--26 July: `3,262 - 2,423 = 839` reported confirmed cases.
- 26 July--2 August: `3,802 - 3,262 = 540` cases.
- 2--9 August: `4,381 - 3,802 = 579` cases.

The central weekly-new sequence is **560, 540, 520, 500**: it follows the most recent roughly 500--600 reported cases/week while allowing a gradual reduction, rather than imposing an abrupt turning point. Median cumulative cases are `4,381 + 560 = 4,941; + 540 = 5,481; + 520 = 6,001; + 500 = 6,501`.

The 90% weekly-new case ranges (250--950, 160--1,100, 100--1,250, and 60--1,400) expand with horizon. Their breadth reflects active spread and documented reporting/revision noise; the lower tails do not imply that transmission has ended. Cumulative endpoints are the anchor plus the running sum of the corresponding percentile new-count endpoints; e.g. the +4 90% interval is `4,381 + (250 + 160 + 100 + 60) = 4,951` to `4,381 + (950 + 1,100 + 1,250 + 1,400) = 9,081`.

### DRC deaths and CFR

- Anchor reported CFR: `2,011 / 4,381 = 0.4590`, or **45.9%**.
- 19--26 July incremental reported CFR: `(1,437 - 967) / (3,262 - 2,423) = 470 / 839 = 56.0%`.
- 26 July--2 August: `(1,707 - 1,437) / (3,802 - 3,262) = 270 / 540 = 50.0%`.
- 2--9 August: `(2,011 - 1,707) / (4,381 - 3,802) = 304 / 579 = 52.5%`.

Death medians **300, 290, 280, 270** are lag-tolerant values near the recent 50.0--56.0% incremental reported-CFR read. Median cumulative deaths are `2,011 + 300 = 2,311; + 290 = 2,601; + 280 = 2,881; + 270 = 3,151`. At +4, the median cumulative CFR is `3,151 / 6,501 = 48.5%`; the +4 same-percentile cumulative endpoints imply 46.8% (`2,316 / 4,951`) to 51.8% (`4,701 / 9,081`), within the anchor/recent observed 45.9--56.0% reported range.

### Uganda and thin-data treatment

`20 - 20 = 0` new confirmed cases over the 37 days from 22 June to the 28 July anchor. The anchor reported CFR is `2 / 20 = 10.0%`, based on only 20 cases. The median remains zero new reports and 20 cases/2 deaths cumulatively. The small non-zero upper tails account only for the 14-day data staleness at issue and static border-exposure context, not for an assumed active Ugandan epidemic. At +4, the paired 90% cumulative endpoints are 41 cases and 7 deaths (`7 / 41 = 17.1%`); this deliberately broad small-number allowance remains close enough to the thin 10% observed basis to avoid a mechanically zero death tail.

## Interval construction and checks

`lo50`/`hi50` are the 25th/75th percentiles and `lo90`/`hi90` are the 5th/95th percentiles. All values are non-negative integers and each row satisfies `lo90 <= lo50 <= median <= hi50 <= hi90`. Cumulative values use anchor-plus-running-sum arithmetic on the matching new-count percentile paths, so they are at least the anchor, exactly reconcile with new counts, and their interval widths widen by horizon. The CSV has 16 rows per country and the requested header.
