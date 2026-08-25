# 2026-08-25 reported-count forecast: DRC and Uganda

## Scope and evidence

This is a four-week forecast of **reported confirmed** cases and confirmed deaths, expressed as weekly-period increments and cumulative counts.  The run date is 2026-08-25.  The requested affected-country scope is DRC and Uganda; Uganda is retained because the task specifies the contained-but-not-closed cross-border chain, while recovered medevac-only cases are excluded.

I read the latest repository numerical sources:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`;
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`.

I also read the current qualitative summary files in `data/context-summaries/`, `data/spread-summaries/`, `data/npi-summaries/`, and `data/pharma-summaries/`, using only their high-level public-health context.  The prior companion file `reasoning/2026-08-18_numbers-forecast.md` and `prior_forecasts/numbers/2026-08-18.csv` were consulted for calibration only, not copied.  The qualitative evidence used here is that confirmed DRC cases continued in active health zones through 22 August, including a newly affected North Kivu health zone on 21 August; documented incomplete contact listing/follow-up and reporting gaps make the reported-count tail uncertain.  The Uganda numerical series remained unchanged after 28 July, so its outlook has a zero median but a growing cross-border reporting tail.

## Anchors and horizon frame

| Country | Reliable anchor date | Confirmed cases | Confirmed deaths | Basis |
| --- | --- | ---: | ---: | --- |
| DRC | 2026-08-20 | 5,375 | 2,557 | Latest matched case/death values in the DRC primary time series and metadata. |
| Uganda | 2026-07-28 | 20 | 2 | Latest dashboard-derived snapshot and final date of its case series. |

25 August 2026 is a Tuesday, and the numerical data’s weekly framing uses Sunday week endings.  The next four Sundays are 30 August, 6 September, 13 September, and 20 September.  Thus `days_from_anchor` is 10, 17, 24 and 31 for DRC, and 33, 40, 47 and 54 for Uganda.  `+0` is each anchor; therefore every cumulative value is its anchor plus the running sum of that quantile’s reported increment.

The DRC file contains internally inconsistent fallback-looking rows: cases are `1` on 12--14 August and 16 August, and the 22 August case/death pair is `2,642/2,065`, below the 20 August matched official-series values.  These cannot be a cumulative continuation and are excluded.  The 15--20 August readings (4,945/2,325 to 5,375/2,557) and the matched 20 August metadata values are retained.

## DRC dynamics, arithmetic, and forecast read

Recent, internally comparable changes in the retained DRC series are:

- 11--20 August cases: `5,375 - 4,566 = 809` in 9 days, or `809 × 7 / 9 = 629.2` per 7 days.
- 11--20 August deaths: `2,557 - 2,128 = 429` in 9 days, or `429 × 7 / 9 = 333.7` per 7 days.
- 15--20 August cases: `5,375 - 4,945 = 430` in 5 days, or `430 × 7 / 5 = 602.0` per 7 days.
- 15--20 August deaths: `2,557 - 2,325 = 232` in 5 days, or `232 × 7 / 5 = 324.8` per 7 days.

The matched recent increment fatality ratios are `429 / 809 = 53.0%` (11--20 August) and `232 / 430 = 54.0%` (15--20 August).  The anchor cumulative ratio is `2,557 / 5,375 = 47.6%`.  I use a central reported-case path of 900 (the first 10-day anchor-to-Sunday period), then 650, 675 and 700.  This is approximately 90, 93, 96 and 100 reported cases/day, a modest continuation above the retained recent 86--90/day pace, rather than an unsupported turning point; it is broadened substantially for incomplete surveillance, unstable late rows, and continuing geographical extension.  The central death increments are 475, 350, 365 and 380: `475/900 = 52.8%`, `350/650 = 53.8%`, `365/675 = 54.1%`, and `380/700 = 54.3%`.  They remain in the recent 53.0--54.0% reported-increment band to rounding, and preserve a lag-aware high reported-death burden without projecting clinical outcomes.

For example, DRC case cumulative median at `+2` is `5,375 + 900 + 650 = 6,925`; DRC death cumulative 90% upper endpoint at `+4` is `2,557 + 710 + 650 + 760 + 895 = 5,572`.  Interval endpoints were added column-wise in this way; bands widen with horizon and retain non-negative reported increments.

## Uganda dynamics and forecast read

Uganda’s case series reaches 20 confirmed cases on 21 June and is 20 on 28 July, so its available post-21-June reported change is `20 - 20 = 0`.  Its snapshot gives two deaths, yielding an anchor confirmed-death ratio of `2 / 20 = 10.0%`.  This is too little data for a defensible growth or delay estimate.

Consequently, Uganda’s median increment is zero at every horizon.  The 50% and 90% upper tails deliberately remain non-zero and grow through time (case 90% weekly-period upper bounds 3, 6, 9 and 12) to express residual reported-count uncertainty while DRC transmission is ongoing; they do not assert a known new Ugandan chain.  The integer death tail is small and is kept below the case tail, consistent with the very limited observed data and the 10.0% anchor ratio at longer horizons.

## Output checks

`forecasts/numbers/2026-08-25.csv` has the required header and 16 rows for each of the two countries: four horizons by two metrics by increment/cumulative type.  All values are non-negative integers and each row satisfies `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`.  Cumulative lower endpoints are at least their anchors; cumulative medians equal the anchor plus the running sum of median increments; and all cumulative intervals widen through the forecast horizon.
