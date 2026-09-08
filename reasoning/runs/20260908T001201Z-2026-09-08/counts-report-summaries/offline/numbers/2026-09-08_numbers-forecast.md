# 2026-09-08 reported-count forecast: DRC and Uganda

## Scope and evidence

This offline forecast is for **reported confirmed cases** and **reported deaths** only.  It does not forecast infection incidence, the future shape of the transmission curve, spillover, or under-ascertainment.  The affected countries in the task scope are the Democratic Republic of the Congo (DRC), with active ongoing transmission, and Uganda, the contained-but-not-closed cross-border chain.  Recovered medevac-only cases are not included.

Repository files read:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`;
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`;
- `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`; only safe, high-level outbreak-status, surveillance, and response-capacity context was used; and
- `reasoning/2026-09-01_numbers-forecast_v2.md` and `prior_forecasts/numbers/2026-09-01.csv`, used only as prior comparison/calibration material, not copied as current results.

The DRC metadata identifies 5 September 2026 as the latest date for both national cumulative confirmed series, with 6,604 cases and 3,175 deaths; these values match the final row of the daily file.  The Uganda metadata and numerical-value snapshot end on 28 July 2026 with 20 confirmed cases and 2 deaths.  The Uganda processed case series records its last new confirmed case on 21 June and zeros from 22 June through 28 July.

The qualitative summaries support retaining a wide DRC upper tail: `spread_summary.json` records active DRC health zones with new confirmations through early September, while `context_summary.json` records incomplete contact follow-up, incomplete point-of-control reporting, constrained access, and saturated response capacity in affected areas through 5 September.  High-level response activity in the NPI and pharma summaries does not establish a numerical turning point in the national reported-count series.  Because Uganda has no newer in-repository count or qualitative total after 28 July, its data are too stale to defensibly estimate a positive central growth rate, reporting delay, or case-to-death lag.

## Anchors and horizons

| Country | Anchor date | Confirmed cases | Reported deaths | Anchor basis |
| --- | --- | ---: | ---: | --- |
| DRC | 2026-09-05 | 6,604 | 3,175 | Latest matched national daily-series and metadata values |
| Uganda | 2026-07-28 | 20 | 2 | Latest dashboard-derived numerical snapshot and end of processed case series |

The run date is Tuesday 8 September 2026.  Sunday is the reporting week-ending convention in the prior companion, and the successive Sundays on or after the run date are 13 September, 20 September, 27 September, and 4 October.  `+0` is each country's anchor date.  Therefore `days_from_anchor` is 8, 15, 22, and 29 for DRC and 47, 54, 61, and 68 for Uganda.  Each cumulative value is the anchor plus the running sum of its corresponding weekly-new values.

## DRC dynamics, arithmetic, and projection

Recent matched rows in the DRC daily series are 4,945 cases / 2,325 deaths (15 August), 5,514 / 2,642 (22 August), 6,041 / 2,911 (29 August), and 6,604 / 3,175 (5 September).

- 15–22 August: cases `5,514 - 4,945 = 569` per 7 days; deaths `2,642 - 2,325 = 317` per 7 days; incremental reported death-to-case ratio `317 / 569 = 55.7%`.
- 22–29 August: cases `6,041 - 5,514 = 527`; deaths `2,911 - 2,642 = 269`; ratio `269 / 527 = 51.0%`.
- 29 August–5 September: cases `6,604 - 6,041 = 563`; deaths `3,175 - 2,911 = 264`; ratio `264 / 563 = 46.9%`.
- Anchor cumulative reported ratio: `3,175 / 6,604 = 48.1%`.

The median new-case path is 640, 570, 590, and 610.  The first 8-day value is `563 x 8 / 7 = 643.4`, rounded to 640; later weekly medians stay close to the 527–569 weekly read rather than impose a turning point.  The median death path is 320, 290, 305, and 320, allowing for reporting lag.  Its weekly reported death-to-case ratios are `320 / 640 = 50.0%`, `290 / 570 = 50.9%`, `305 / 590 = 51.7%`, and `320 / 610 = 52.5%`, within the data-supported recent 46.9–55.7% band.

For example, the DRC case cumulative median at `+2` is `6,604 + 640 + 570 = 7,814`.  The DRC death cumulative 90% upper endpoint at `+4` is `3,175 + 500 + 580 + 690 + 840 = 5,785`.  Cumulative endpoints separately accumulate the weekly-new endpoint of the same percentile, so uncertainty expands over time.  The `+4` central cumulative reported ratio is `4,410 / 9,014 = 48.9%`; the 90% endpoints are `3,735 / 7,794 = 47.9%` and `5,785 / 11,324 = 51.1%`, all compatible with the observed cumulative and recent incremental ratios.

## Uganda projection

The country-specific series gives `20 - 20 = 0` confirmed-case change between 21 June and 28 July; the anchor reported death-to-case ratio is `2 / 20 = 10.0%`.  The central weekly-new path is therefore zero for both metrics.  Because the chain is in scope as contained but not closed and its last count is stale, the case 90% weekly-new upper endpoints remain positive at 3, 5, 7, and 10 rather than collapsing to zero.  These are uncertainty for future **reported counts**, not an estimate of transmission, spillover, or under-ascertainment.  Death upper endpoints are discrete and lower than corresponding case tails (at `+4`, cumulative 90% endpoints are 12 deaths and 45 cases, `12 / 45 = 26.7%`), preserving a conservative in-band reported fatality relationship.

## Self-check

`forecasts/numbers/2026-09-08.csv` has the requested header and 16 rows per country (32 rows total).  All values are non-negative integers and every row satisfies `lo90 <= lo50 <= median <= hi50 <= hi90`.  Cumulative median and interval endpoints equal their anchor plus the running sums of the equivalent weekly-new endpoints, are at least the anchor, and have widening bands across horizons.  The central DRC reported fatality ratios remain within the directly calculated recent range; Uganda uncertainty is explicitly retained rather than converted into an unsupported growth forecast.
