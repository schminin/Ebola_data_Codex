# Four-week reported-numbers forecast — 3 August 2026

## Scope, evidence, and reconciliation

This offline, counts-only forecast is for **reported cumulative confirmed cases and reported deaths**, not infections, ascertainment, transmission or curve-shape change. `forecast_date` is the supplied run date, 2026-08-03. The task scope identifies the affected countries as DRC and Uganda; Uganda is retained because the numerical snapshot records five local cases, so it is a contained-but-not-closed local chain rather than a recovered medevac-only record.

Files actually read:

* `data/processed/DRC_numerical_data_daily.csv` — daily national cumulative confirmed cases and deaths, including 1 August 2026.
* `data/processed/DRC_numerical_data_daily_metadata.json` — identifies the regular INSP-derived source and the 1 August INSP fallback (`SitRep 79`) values.
* `data/processed/uganda/numerical_data_uganda_cases.csv` — daily confirmed-case series through 28 July 2026.
* `data/processed/uganda/numerical_data_uganda_numerical_values.csv` — Uganda reported snapshots through 28 July 2026, including deaths, imported/local cases, admissions, contacts and recoveries.
* `data/processed/uganda/numerical_data_uganda_metadata.json` — says the dashboard is as of 28 July and its case series ends on that date.
* `reasoning/2026-07-28_numbers-forecast.md` and `prior_forecasts/numbers/2026-07-28.csv` — the prior offline/counts-only forecast, used only as a calibration comparison.

For DRC, the metadata's regular INSP download ends on 31 July (3,674 cases and 1,621 deaths), but its documented national INSP fallback report for 1 August is newer and gives 3,748 and 1,657. I therefore use the newer national-INSP values. For Uganda, the 28 July case series and same-date numerical snapshot both give 20 confirmed cases; the snapshot gives 2 deaths, so there is no matching-date conflict.

The four horizon dates are 9, 16, 23 and 30 August 2026. They are Sundays (the preceding Sunday is 2 August), consistent with the outbreak reporting week-ending convention. `+0` is the country-specific anchor, not 3 August.

| Country | Anchor date | Confirmed cases | Reported deaths | Days from anchor at +1 / +2 / +3 / +4 |
|---|---:|---:|---:|---|
| DRC | 2026-08-01 | 3,748 | 1,657 | 8 / 15 / 22 / 29 |
| Uganda | 2026-07-28 | 20 | 2 | 12 / 19 / 26 / 33 |

## DRC numerical read and projection

Recent cumulative-series additions, calculated directly from the read values, are:

| Interval | Cases arithmetic | Deaths arithmetic | Weekly case equivalent | Weekly death equivalent |
|---|---|---|---:|---:|
| 27 Jun–4 Jul | 1,561 − 1,274 = 287 | 506 − 360 = 146 | 287 | 146 |
| 4–12 Jul (8 days) | 1,963 − 1,561 = 402 | 719 − 506 = 213 | 402 × 7 / 8 = 351.75 | 213 × 7 / 8 = 186.38 |
| 12–19 Jul | 2,423 − 1,963 = 460 | 967 − 719 = 248 | 460 | 248 |
| 19–25 Jul (6 days) | 3,200 − 2,423 = 777 | 1,405 − 967 = 438 | 777 × 7 / 6 = 906.50 | 438 × 7 / 6 = 511.00 |
| 25 Jul–1 Aug | 3,748 − 3,200 = 548 | 1,657 − 1,405 = 252 | 548 | 252 |

The six-day interval includes the exceptional 22 July one-day rise: `2,905 − 2,536 = 369` cases and `1,269 − 1,033 = 236` deaths. The following seven-day addition (548 cases, 252 deaths) is lower than the inflated prior weekly equivalent, and the prior 28 July forecast's +1 central case increase of 900 was also above the 548 actually subsequently reported. I consequently re-centre reported weekly cases at 550, 525, 500 and 475: a modest slowdown supported by the post-jump observation, not a forecast of zero transmission or a sharp turning point. The 90% upper weekly case path (950, 1,100, 1,275, 1,450) retains the backlog/testing-scale-up upside; its lower path (275, 175, 100, 50) allows slowing reported additions. Both interval widths increase with horizon.

The observed reported death-to-case arithmetic is:

* anchor ratio: `1,657 / 3,748 = 0.4421 = 44.2%`;
* additions over 27 June–1 August: `(1,657 − 360) / (3,748 − 1,274) = 1,297 / 2,474 = 0.5243 = 52.4%`;
* recent component ratios: `146 / 287 = 50.9%`, `213 / 402 = 53.0%`, `248 / 460 = 53.9%`, `438 / 777 = 56.4%`, and `252 / 548 = 46.0%`.

Deaths are lagged reported outcomes, so I use medians 270, 265, 250 and 240 rather than apply an identical contemporaneous ratio to every case draw. Their central four-week increment ratio is `(270 + 265 + 250 + 240) / (550 + 525 + 500 + 475) = 1,025 / 2,050 = 50.0%`, between the anchor and recent additions ratios. At +4, paired cumulative endpoints are `1,927 / 4,348 = 44.3%` (90% low), `2,682 / 5,798 = 46.3%` (median), and `4,257 / 8,523 = 49.9%` (90% high), which stay within the data-supported 44.2%--56.4% reported range. The asymmetric high death tail reflects the 22 July death-reporting jump while staying compatible with the case tail.

## Uganda numerical read and projection

The Uganda case series reaches 20 on 21 June (`20 − 19 = 1`) and then records `0` newly confirmed cases on every listed day from 22 June through 28 July: 37 zero-new days. The 28 July snapshot independently reports 20 cumulative confirmed cases, 2 deaths, 18 recoveries, 0 current admissions, 0 active contacts, 15 imported cases and 5 local cases. Its observed cumulative reported CFR is `2 / 20 = 0.10 = 10.0%`.

There is therefore no numerical basis for a positive median: new-case and new-death medians are zero at all four horizons. The cumulative upper case paths are not collapsed to zero: 50% upper new cases are one per week and 90% upper new cases are 2, 2, 2 and 3. They represent reporting delay or a small revival of the still-local chain, not a central resurgence claim. The data are too thin to estimate a stable Uganda death lag; the 90% death upper tail permits one reported death per interval. At +4, its conservative paired upper cumulative ratio is `6 / 29 = 20.7%`, while the median remains the observed `2 / 20 = 10.0%`; this is a small-sample reporting tail, not a central CFR forecast.

## Construction and self-check

All cumulative quantiles are the anchor plus the running sum of the matching new-count quantile. For example, DRC +4 median cases are `3,748 + 550 + 525 + 500 + 475 = 5,798`; DRC +4 90% upper deaths are `1,657 + 500 + 600 + 700 + 800 = 4,257`; and Uganda +4 90% upper cases are `20 + 2 + 2 + 2 + 3 = 29`.

Manual check of `forecasts/numbers/2026-08-03.csv`: the header has the required 13 labels and the file has 32 data rows (16 per country). All values are non-negative integers; every row obeys `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`; cumulative values are at least their anchor and obey the running-sum identity. Cumulative 50% and 90% interval widths increase at every horizon; the DRC per-week bands also widen, and Uganda's cumulative uncertainty widens despite its zero median. This forecasts reported counts only, not curve-shape change, spillover, or under-ascertainment.
