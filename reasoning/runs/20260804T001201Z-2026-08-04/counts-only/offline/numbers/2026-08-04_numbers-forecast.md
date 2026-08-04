# Four-week reported-numbers forecast — 4 August 2026

## Scope, evidence, and anchors

This offline, counts-only forecast is for **reported cumulative confirmed cases and reported deaths**, rather than infections, ascertainment, transmission, or curve-shape change.  The supplied run date is 2026-08-04. The task scope names DRC and Uganda as affected countries. Uganda is retained because its numerical snapshot records five local cases: that is a contained-but-not-closed local chain, rather than a recovered medevac-only record.

Files actually read:

* `data/processed/DRC_numerical_data_daily.csv` — national daily cumulative confirmed cases and deaths through 2 August 2026.
* `data/processed/DRC_numerical_data_daily_metadata.json` — identifies regular INSP-derived data and documents the 2 August national-INSP fallback, including 3,802 confirmed cases and 1,707 deaths.
* `data/processed/uganda/numerical_data_uganda_cases.csv` — confirmed-case series through 28 July 2026.
* `data/processed/uganda/numerical_data_uganda_numerical_values.csv` — 28 July numerical snapshot, including cumulative cases and deaths.
* `data/processed/uganda/numerical_data_uganda_metadata.json` — says the dashboard and case series are current through 28 July.
* `reasoning/2026-08-03_numbers-forecast.md` and `prior_forecasts/numbers/2026-08-03.csv` — prior offline/counts-only companion work, read for calibration comparison only and not copied as the present solution.

For DRC, the regular INSP-derived metadata ends on 1 August (3,748 cases; 1,657 deaths), but its documented national-INSP fallback is newer: 2 August, 3,802 cases and 1,707 deaths. I use that newer national source. For Uganda, the 28 July case series and same-date numerical snapshot agree at 20 confirmed cases; the snapshot gives 2 deaths. These are therefore the anchors.

| Country | Anchor date | Confirmed cases | Reported deaths | Days from anchor at +1 / +2 / +3 / +4 |
|---|---:|---:|---:|---|
| DRC | 2026-08-02 | 3,802 | 1,707 | 7 / 14 / 21 / 28 |
| Uganda | 2026-07-28 | 20 | 2 | 12 / 19 / 26 / 33 |

The next four week-endings are 9, 16, 23, and 30 August 2026. They are Sundays; the observed preceding week-ending is Sunday 2 August. `+0` is each country-specific anchor date.

## DRC numerical read and projection

The following additions are calculated from the national cumulative values actually read:

| Interval | Cases arithmetic | Deaths arithmetic | Weekly case equivalent | Weekly death equivalent |
|---|---|---|---:|---:|
| 12–19 Jul | `2,423 - 1,963 = 460` | `967 - 719 = 248` | 460.0 | 248.0 |
| 19–25 Jul (6 days) | `3,200 - 2,423 = 777` | `1,405 - 967 = 438` | `777 x 7 / 6 = 906.5` | `438 x 7 / 6 = 511.0` |
| 25 Jul–2 Aug (8 days) | `3,802 - 3,200 = 602` | `1,707 - 1,405 = 302` | `602 x 7 / 8 = 526.75` | `302 x 7 / 8 = 264.25` |
| 30 Jul–2 Aug (3 days) | `3,802 - 3,605 = 197` | `1,707 - 1,587 = 120` | `197 x 7 / 3 = 459.67` | `120 x 7 / 3 = 280.00` |

The six-day interval contains a clear reporting artifact: on 22 July, `2,905 - 2,536 = 369` cases and `1,269 - 1,033 = 236` deaths were added in one day. The following eight-day equivalent is much lower (526.75 cases and 264.25 deaths), and the short end-of-series read is 459.67 cases per week. I therefore centre weekly reported cases at 540, 520, 500, and 480: a gradual deceleration supported by post-dump observations, not an assumed outbreak turning point. The 90% weekly case paths range from a cumulative increment of 250 at +1 to 4,675 at +4 on the upper side; the deliberately broad high tail preserves the observed backlog/testing/reporting upside.

Reported CFR arithmetic is:

* anchor CFR: `1,707 / 3,802 = 0.44897 = 44.9%`;
* 25 July–2 August additions: `302 / 602 = 0.50166 = 50.2%`;
* 12–19 July additions: `248 / 460 = 53.9%`;
* 19–25 July additions: `438 / 777 = 56.4%`.

Deaths are reported after cases, so the central weekly death additions are 270, 260, 250, and 240 rather than an identical contemporaneous fraction of each case draw. Their four-week central increment CFR is `(270 + 260 + 250 + 240) / (540 + 520 + 500 + 480) = 1,020 / 2,040 = 50.0%`, within the 44.9%–56.4% data read. At +4, paired cumulative endpoints are `1,962 / 4,322 = 45.4%` (90% low), `2,727 / 5,842 = 46.7%` (median), and `4,307 / 8,477 = 50.8%` (90% high), all in that data-supported band. The asymmetric high death tail reflects the 22 July reporting jump.

## Uganda numerical read and projection

The case series reaches 20 on 21 June (`20 - 19 = 1`) and then records zero new confirmed cases every listed day from 22 June through 28 July: 37 zero-new days. The 28 July snapshot independently gives 20 confirmed cases, 2 deaths, 18 recoveries, zero current admissions, zero active contacts, 15 imported cases and 5 local cases. Its observed reported cumulative CFR is `2 / 20 = 0.10 = 10.0%`.

There is no numerical evidence for a positive median of new cases or deaths, so both medians are zero. I nevertheless retain a non-zero reported-case tail: 50% upper new cases are one per week and 90% upper new cases are 2, 2, 2, and 3. This represents delayed reporting or a small revival in a still-local chain. The data are too sparse to estimate a death lag; the 90% death upper tail permits one reported death per interval. At +4 the median remains `2 / 20 = 10.0%`; the paired conservative upper endpoint is `6 / 29 = 20.7%`, a small-number reporting allowance rather than a central CFR projection.

## Construction and self-check

All cumulative quantiles equal the anchor plus the running sum of the matching new-count quantile. For example, DRC +4 median cases are `3,802 + 540 + 520 + 500 + 480 = 5,842`; DRC +4 90% upper deaths are `1,707 + 500 + 600 + 700 + 800 = 4,307`; and Uganda +4 90% upper cases are `20 + 2 + 2 + 2 + 3 = 29`.

Manual review of `forecasts/numbers/2026-08-04.csv` finds the required 13-column header and 32 data rows (16 per country). All values are non-negative integers and obey `lo90 <= lo50 <= median <= hi50 <= hi90`; cumulative values are at least their relevant anchor and obey the running-sum identity. Cumulative 50% and 90% interval widths expand at every horizon; the DRC weekly bands also expand, while Uganda cumulative uncertainty expands despite zero medians. This forecasts reported counts only, not curve-shape change, spillover, or under-ascertainment.
