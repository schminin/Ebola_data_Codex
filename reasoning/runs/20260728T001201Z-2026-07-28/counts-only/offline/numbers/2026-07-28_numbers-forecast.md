# Four-week reported-numbers forecast — 28 July 2026

## Scope, basis, and sources read

This is an offline, counts-only forecast of **reported confirmed cases and reported deaths**. It is not a forecast of infections, ascertainment, transmission changes, spillover, or the epidemic curve absent reporting. `forecast_date` is the supplied run date, 2026-07-28. The four reporting week-endings are Sundays: 2026-08-02, 2026-08-09, 2026-08-16, and 2026-08-23.

Files actually read:

* `data/processed/DRC_numerical_data_daily.csv` — national cumulative confirmed cases and deaths, ending 2026-07-25.
* `data/processed/DRC_numerical_data_daily_metadata.json` — describes the combined series and identifies the latest 25 July confirmed values as 3,200 cases and 1,405 deaths from the INSP-derived source.
* `data/processed/uganda/numerical_data_uganda_cases.csv` — daily reported confirmed case series, ending 2026-07-21.
* `data/processed/uganda/numerical_data_uganda_numerical_values.csv` — reported snapshot, including cumulative cases and deaths, ending 2026-07-21.
* `data/processed/uganda/numerical_data_uganda_metadata.json` — confirms the Uganda dashboard-as-of date and series end of 2026-07-21.
* `reasoning/2026-07-27_numbers-forecast.md` — prior for the same offline/counts-only task; used as a prior check, not copied.

Repository file discovery found no files under `data/context-summaries/`, `data/spread-summaries/`, `data/npi-summaries/`, `data/pharma-summaries/`, or `data/web_research/`; qualitative evidence is therefore unavailable in this frozen workspace. On the matching Uganda date (21 July), both Uganda numerical files report 20 cumulative confirmed cases, so there is no source conflict. The DRC INSP-derived series is the more authoritative national source and is used directly.

The task identifies the affected countries as DRC and cross-border Uganda. Uganda remains included: its snapshot reports 5 local cases among 20 confirmed, so it is a contained-but-not-closed chain; the 15 imported cases are not treated as a reason to exclude the country.

## Anchors and reporting intervals

| Country | Anchor date | Confirmed cases | Reported deaths | Days from anchor at +1/+2/+3/+4 |
|---|---:|---:|---:|---|
| DRC | 2026-07-25 | 3,200 | 1,405 | 8 / 15 / 22 / 29 |
| Uganda | 2026-07-21 | 20 | 2 | 12 / 19 / 26 / 33 |

`+0` is each anchor date. The first new-count interval is consequently 8 days for DRC and 12 days for Uganda; subsequent intervals are seven days. The CSV's cumulative bands are constructed as anchor plus the running sum of each matching new-count quantile.

## DRC: numerical read, arithmetic, and projection

Recent confirmed additions, read from the cumulative series, are:

| Interval | Case arithmetic | Death arithmetic | Case weekly equivalent | Death weekly equivalent |
|---|---|---|---:|---:|
| 27 Jun–4 Jul | 1,561 − 1,274 = 287 | 506 − 360 = 146 | 287 | 146 |
| 4–12 Jul (8 days) | 1,963 − 1,561 = 402 | 719 − 506 = 213 | 402 × 7 / 8 = 351.75 | 213 × 7 / 8 = 186.38 |
| 12–19 Jul | 2,423 − 1,963 = 460 | 967 − 719 = 248 | 460 | 248 |
| 19–25 Jul (6 days) | 3,200 − 2,423 = 777 | 1,405 − 967 = 438 | 777 × 7 / 6 = 906.50 | 438 × 7 / 6 = 511.00 |

The last interval contains a one-day 22 July increase of `2,905 − 2,536 = 369` cases and `1,269 − 1,033 = 236` deaths. That is compatible with delayed confirmation or a reporting backlog, so it supports a wide upper tail rather than a deterministic permanent step-up. There is no data-supported turning point. The selected central newly reported case path is 900, 850, 900, 1,000; its first, eight-day value has a weekly equivalent of `900 × 7 / 8 = 787.5`, below the most recent six-day equivalent and above the preceding 287–460 weekly additions.

The observed death-to-case calculations are:

* anchor CFR = `1,405 / 3,200 = 0.4391 = 43.9%`;
* 27 June–25 July additions CFR = `(1,405 − 360) / (3,200 − 1,274) = 1,045 / 1,926 = 0.5426 = 54.3%`;
* component ratios = `146/287 = 50.9%`, `213/402 = 53.0%`, `248/460 = 53.9%`, and `438/777 = 56.4%`.

Deaths are projected as lagged reported outcomes, with medians 450, 450, 500, 525. The prospective central increment CFR is `(450 + 450 + 500 + 525) / (900 + 850 + 900 + 1,000) = 1,925 / 3,650 = 52.7%`, inside the recent component range. At +4, the central cumulative ratio is `3,330 / 6,850 = 48.6%`; the paired 90% endpoints are `2,205 / 4,500 = 49.0%` and `5,355 / 9,900 = 54.1%`. These remain compatible with the anchor and recent reported ratios; individual death and case quantiles need not be contemporaneous because deaths lag cases.

## Uganda: numerical read, arithmetic, and projection

The Uganda case series first reaches 20 on 21 June (`20 − 19 = 1` reported new case) and records zero new confirmed cases on every reported day from 22 June through 21 July: 30 zero-new days. The matching 21 July snapshot reports 20 cumulative confirmed cases, 2 deaths, 18 recoveries, 0 current admissions, 0 active contacts, 15 imported cases, and 5 local cases. Its anchor CFR is `2 / 20 = 0.10 = 10.0%`.

The median is consequently zero newly reported cases and deaths in every interval. The non-zero upper case tail (2, 2, 2, 3 across the four intervals) reflects late reporting and the remaining contained local chain; it does not assert a median resurgence. A one-death 90% upper tail is retained in every interval for lagged reporting. At +4 the upper cumulative pair is 6 deaths and 29 cases: `6 / 29 = 20.7%`, a deliberately conservative small-sample reporting tail around the observed 10.0%, not a central CFR estimate. The data are too thin to support a more detailed Uganda death-lag model.

## Construction and manual checks

Examples of cumulative construction: DRC +4 median cases = `3,200 + 900 + 850 + 900 + 1,000 = 6,850`; DRC +4 90% upper deaths = `1,405 + 800 + 875 + 1,050 + 1,225 = 5,355`; Uganda +4 90% upper cases = `20 + 2 + 2 + 2 + 3 = 29`.

Manual validation of `forecasts/numbers/2026-07-28.csv`: it has the required 13-column header and 32 data rows (16 per country); all forecast figures are non-negative integers; every row obeys `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`; cumulative values are at least their anchors and equal anchor plus running quantile-specific new values. Cumulative uncertainty widths widen at every horizon. The small Uganda central intervals remain narrow because of 30 zero-new observations, while their non-zero upper tails avoid treating a contained chain as certain zero risk.
