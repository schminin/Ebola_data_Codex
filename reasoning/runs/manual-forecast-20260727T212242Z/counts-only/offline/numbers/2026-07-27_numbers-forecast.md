# Four-week reported-numbers forecast — 27 July 2026

## Scope and evidence

This offline, counts-only forecast uses only files present in this repository. It forecasts **reported confirmed cumulative and newly reported counts**, not infections, ascertainment, transmission changes, or spillover. The run date supplied in the task is 2026-07-27. Sunday is used as the reporting-week end, so the four horizons are 2026-08-02, 2026-08-09, 2026-08-16, and 2026-08-23. Because the anchors precede the first Sunday, the first new-count reporting interval is 8 days for DRC and 12 days for Uganda; later intervals are seven days.

Files read:

* `data/processed/DRC_numerical_data_daily.csv` — national confirmed cumulative cases and deaths through 2026-07-25.
* `data/processed/DRC_numerical_data_daily_metadata.json` — identifies the series as INSP-derived; its latest confirmed case/death values are 3,200 and 1,405 on 2026-07-25.
* `data/processed/uganda/numerical_data_uganda_cases.csv` — confirmed case series through 2026-07-21.
* `data/processed/uganda/numerical_data_uganda_numerical_values.csv` — snapshot series with 20 cumulative confirmed cases and 2 deaths on 2026-07-21.
* `data/processed/uganda/numerical_data_uganda_metadata.json` — confirms the Uganda dashboard date is 2026-07-21 and the case-series end is 2026-07-21.

No files were present under `data/context-summaries/`, `data/spread-summaries/`, `data/npi-summaries/`, `data/pharma-summaries/`, or `data/web_research/`; no matching prior `reasoning/2026-07-27_numbers-forecast.md` was present before this write. Thus no qualitative adjustment can be evidenced from this frozen repository.

On the only matching Uganda date, the case series and the numerical snapshot both report 20 cumulative confirmed cases on 2026-07-21, so there is no conflict to reconcile. The DRC daily series is treated as the reliable national/INSP anchor indicated by its metadata.

## Anchors and dates

| Country | Anchor date | Confirmed cases | Confirmed deaths | Days to +1, +2, +3, +4 |
|---|---:|---:|---:|---|
| DRC | 2026-07-25 | 3,200 | 1,405 | 8, 15, 22, 29 |
| Uganda | 2026-07-21 | 20 | 2 | 12, 19, 26, 33 |

DRC is nationally ongoing in the supplied series. Uganda remains in scope as the instructed cross-border, contained-but-not-closed chain: it has 5 local cases (`local_cases`) among 20 confirmed, even though the latest snapshot reports zero current admissions and zero active contacts. This excludes no country beyond the task's stated DRC and Uganda scope.

## DRC numerical read and projection

The table below is calculated directly from the DRC cumulative series. The first interval is eight days, so its weekly equivalent is shown explicitly.

| Interval | Cases added | Deaths added | Case weekly equivalent | Death weekly equivalent |
|---|---:|---:|---:|---:|
| 2026-06-27 to 2026-07-04 | 1,561 - 1,274 = 287 | 506 - 360 = 146 | 287 | 146 |
| 2026-07-04 to 2026-07-12 (8 days) | 1,963 - 1,561 = 402 | 719 - 506 = 213 | 402 x 7 / 8 = 351.75 | 213 x 7 / 8 = 186.38 |
| 2026-07-12 to 2026-07-19 | 2,423 - 1,963 = 460 | 967 - 719 = 248 | 460 | 248 |
| 2026-07-19 to 2026-07-25 (6 days) | 3,200 - 2,423 = 777 | 1,405 - 967 = 438 | 777 x 7 / 6 = 906.50 | 438 x 7 / 6 = 511.00 |

The last interval is especially sharp: the daily series adds 369 cases and 236 deaths on 22 July. This may include delayed confirmation/reporting, so it is not treated as evidence for a deterministic step-up; it does, however, support no near-term turning point. The selected median newly reported cases for the reporting intervals are 900, 850, 900, and 1,000. The first, 8-day value is 900 x 7 / 8 = 787.5 per seven days: below the last six-day weekly equivalent but above the earlier 287--460 observed weekly additions. The increasing uncertainty bands accommodate both the apparent acceleration/backlog risk and possible deceleration.

Deaths are lagged relative to cases; the death medians 450, 450, 500, and 525 (the first covering eight days) are therefore a lagged reporting projection, not a claim that every week's deaths arose from that week's new cases. The observed DRC death-to-case calculations are:

* cumulative anchor CFR = 1,405 / 3,200 = 0.4391 = **43.9%**;
* recent 27 June--25 July additions CFR = (1,405 - 360) / (3,200 - 1,274) = 1,045 / 1,926 = 0.5426 = **54.3%**;
* the four component interval ratios are 146/287 = 50.9%, 213/402 = 53.0%, 248/460 = 53.9%, and 438/777 = 56.4%.

The central prospective increment is (450 + 450 + 500 + 525) / (900 + 850 + 900 + 1,000) = 1,925 / 3,650 = **52.7%**, inside the recent 50.9--56.4% read and compatible with lag. At +4, the cumulative central ratio is 3,330 / 6,850 = **48.6%**, between the anchor and recent ratios. The paired 90% cumulative endpoints are 2,080/4,550 = 45.7% and 5,355/11,000 = 48.7%, likewise within the empirical cumulative/recent band.

## Uganda numerical read and projection

The Uganda cases series reaches 20 on 21 June (one new case) and stays at 20 for every recorded daily observation from 22 June through 21 July: 30 recorded zero-new days. The matching 21 July snapshot gives 20 confirmed cases, 2 deaths, 18 recoveries, 0 current admissions, 0 active contacts, 15 imported cases, and 5 local cases. The anchor CFR is 2 / 20 = **10.0%**.

Accordingly, the median is zero newly reported cases and deaths in each forecast week; there is no numerical evidence for a median resurgence. The 90% case upper tail is 2 in the first (12-day) interval, then 2, 2, and 3 in the seven-day intervals; it is retained for late reporting or a contained chain not yet formally closed. Death upper tails are one reported death per interval; these are deliberately non-zero because the observed data are too thin to exclude delayed reporting. At the +4 upper cumulative endpoints, 6 / 29 = **20.7%**, a conservative small-sample upper ratio rather than a central estimate; the median remains the observed 10.0% anchor ratio. No more precise death-lag model is defensible because Uganda provides only a final cumulative death snapshot, not a dated death series.

## Construction and checks

`new` rows are additions for each reporting interval (the first is 8 or 12 days as noted above; later rows are weekly). Every `cumulative` value is its country/metric anchor plus the running sum of the corresponding weekly-new quantile column. For example, DRC +4 cumulative median cases = 3,200 + 900 + 850 + 900 + 1,000 = 6,850; DRC +4 cumulative 90% upper deaths = 1,405 + 800 + 875 + 1,050 + 1,225 = 5,355. Uganda +4 cumulative 90% upper cases = 20 + 2 + 2 + 2 + 3 = 29.

Manual validation of `forecasts/numbers/2026-07-27.csv`: it has the specified 13-column header and 32 data rows (16 per country); all entries are non-negative integers; each row satisfies `lo90 <= lo50 <= median <= hi50 <= hi90`; cumulative medians and quantiles are no smaller than anchors; cumulative values equal anchors plus running new values; and cumulative interval widths do not decrease across horizons. The CSV contains reported counts only and does not predict a curve-shape change, spillover, or under-ascertainment.
