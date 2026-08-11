# Four-week reported-numbers forecast — 11 August 2026

## Scope, evidence, and anchors

This is an offline, counts-only forecast of **reported cumulative confirmed cases and reported deaths**, with the accompanying reported increments. It does not estimate infections, under-ascertainment, spillover, or changes in epidemic shape. The supplied forecast date is 2026-08-11. The task scope identifies the two affected countries as DRC and Uganda; Uganda is retained because its source records five local cases, a contained-but-not-closed local chain, rather than a recovered medevac-only record.

Files read for this forecast:

* `data/processed/DRC_numerical_data_daily.csv` — DRC national cumulative confirmed cases and deaths through 8 August 2026.
* `data/processed/DRC_numerical_data_daily_metadata.json` — identifies the combined series as INSP-sitrep data and records the latest complete national indicators as 8 August: 4,209 cases and 1,916 deaths.
* `data/processed/uganda/numerical_data_uganda_cases.csv` — Uganda's confirmed-case series through 28 July 2026.
* `data/processed/uganda/numerical_data_uganda_numerical_values.csv` — the 28 July Uganda numerical snapshot, including 20 cumulative confirmed cases and two deaths.
* `data/processed/uganda/numerical_data_uganda_metadata.json` — confirms that 28 July is the dashboard and case-series end date.
* `reasoning/2026-08-04_numbers-forecast.md` and `prior_forecasts/numbers/2026-08-04.csv` — earlier offline/counts-only work read only for calibration context; no values were copied into this output.

The DRC series contains 7 August values of 3,636 cases and 1,551 deaths, which are lower than the preceding complete 5 August values (4,053 and 1,850) and thus cannot be a valid cumulative update. I treat that row as a reporting/source artifact. The subsequent 8 August complete values are monotonic and are also the metadata's latest complete national values, so the DRC anchor is **8 August, 4,209 cases and 1,916 deaths**. Uganda's two same-date sources agree on its **28 July, 20-case** anchor, and the numerical snapshot supplies the **two-death** anchor.

| Country | Anchor date | Confirmed cases | Reported deaths | Days from anchor at +1 / +2 / +3 / +4 |
|---|---:|---:|---:|---|
| DRC | 2026-08-08 | 4,209 | 1,916 | 8 / 15 / 22 / 29 |
| Uganda | 2026-07-28 | 20 | 2 | 19 / 26 / 33 / 40 |

The reporting week-ending convention is Sunday: the next four Sundays on or after the 11 August forecast date are 16, 23, and 30 August and 6 September. `+0` is the country-specific anchor. The first DRC increment consequently spans eight calendar days from its Saturday anchor; subsequent increments span seven days. Uganda's first increment includes the 19-day source-to-horizon gap, so its uncertainty is retained despite a zero median.

## DRC numerical read and projection

All calculations below are direct differences of the national cumulative values in `DRC_numerical_data_daily.csv`:

| Interval | Cases arithmetic | Deaths arithmetic | Case rate expressed per 7 days | Death rate expressed per 7 days |
|---|---|---|---:|---:|
| 19–25 Jul (6 days) | `3,200 - 2,423 = 777` | `1,405 - 967 = 438` | `777 x 7 / 6 = 906.5` | `438 x 7 / 6 = 511.0` |
| 25 Jul–2 Aug (8 days) | `3,802 - 3,200 = 602` | `1,707 - 1,405 = 302` | `602 x 7 / 8 = 526.75` | `302 x 7 / 8 = 264.25` |
| 2–8 Aug (6 days) | `4,209 - 3,802 = 407` | `1,916 - 1,707 = 209` | `407 x 7 / 6 = 474.83` | `209 x 7 / 6 = 243.83` |
| 25 Jul–8 Aug (14 days) | `4,209 - 3,200 = 1,009` | `1,916 - 1,405 = 511` | `1,009 x 7 / 14 = 504.5` | `511 x 7 / 14 = 255.5` |

The 19–25 July acceleration includes a one-day reporting jump on 22 July: `2,905 - 2,536 = 369` reported cases and `1,269 - 1,033 = 236` reported deaths. The 25 July–8 August read is markedly lower but still substantial. Accordingly, the central reported-case increments are 540 (the eight-day first interval), then 510, 480, and 450; this is a modest extrapolation of the recent lower reporting rate, not an unsupported abrupt turning point. The growing, asymmetric upper intervals retain scope for backlog, testing-scale, and reporting-date effects visible in the series, while the lower intervals remain above the cumulative anchor.

Reported CFR calculations are:

* anchor CFR: `1,916 / 4,209 = 0.4552 = 45.5%`;
* 2–8 August added-count CFR: `209 / 407 = 0.5135 = 51.4%`;
* 25 July–8 August added-count CFR: `511 / 1,009 = 0.5064 = 50.6%`;
* 19–25 July added-count CFR: `438 / 777 = 0.5637 = 56.4%`.

Deaths retain the same gradual reported-count pattern: 280, 260, 245, and 230. The central four-period increment CFR is `(280 + 260 + 245 + 230) / (540 + 510 + 480 + 450) = 1,015 / 1,980 = 51.3%`, within the observed 45.5%–56.4% read. At +4, the paired low, central, and high cumulative endpoints imply `2,246 / 4,939 = 45.5%`, `2,931 / 6,189 = 47.4%`, and `4,566 / 8,909 = 51.3%`, respectively. Thus the death bands are consistent with the cumulative case bands and observed reported CFR range.

## Uganda numerical read and projection

The Uganda case series reaches 20 on 21 June (`20 - 19 = 1`) and has zero new confirmed cases in every listed daily record from 22 June through 28 July: 37 zero-new observations. The 28 July numerical snapshot independently records 20 cumulative confirmed cases, two deaths, 18 recoveries, zero current admissions, zero active contacts, 15 imported cases, and five local cases. The observed reported CFR is `2 / 20 = 0.10 = 10.0%`.

There is no numerical support for a positive median of new reported cases or deaths, so both medians remain zero and cumulative medians stay at the anchors. The case 50% upper allowance is one report per interval and the 90% allowance is 2, 2, 2, and 3, preventing a zero median from falsely implying zero upside. The data are too sparse to fit a death-delay distribution; a one-death 90% weekly reporting tail is retained. These are marginal, deliberately conservative reporting allowances, not a central estimate of renewed transmission; the central reported CFR remains the source-supported 10.0%.

## Construction and self-check

For every country, metric, and quantile, each cumulative value equals the anchor plus the running sum of its corresponding `new` values. For example, DRC +4 central cases are `4,209 + 540 + 510 + 480 + 450 = 6,189`; DRC +4 90% upper deaths are `1,916 + 515 + 620 + 720 + 795 = 4,566`; and Uganda +4 90% upper cases are `20 + 2 + 2 + 2 + 3 = 29`.

Manual review of `forecasts/numbers/2026-08-11.csv` finds its required 13-column header and 32 data rows (16 per country). All forecast values are non-negative integers; every row obeys `lo90 <= lo50 <= median <= hi50 <= hi90`; cumulative quantiles are at least their anchor and satisfy the running-sum identity. Cumulative interval widths are non-decreasing with horizon (strictly widening for DRC and Uganda cases); the Uganda death tail is held to one report per interval because the source has zero current admissions and active contacts. The file forecasts reported counts only, not curve-shape change, spillover, or under-ascertainment.
