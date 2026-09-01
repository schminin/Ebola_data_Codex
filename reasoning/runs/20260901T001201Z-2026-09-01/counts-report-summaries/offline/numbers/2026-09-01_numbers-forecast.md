# 2026-09-01 reported-count forecast: DRC and Uganda

## Scope and evidence

This is an offline, four-week probabilistic forecast of **reported confirmed** cases and reported confirmed deaths. It forecasts reportable counts only, not actual infections, outbreak shape change, spillover probability, or under-ascertainment. The run date is 2026-09-01. The requested affected-country scope is DRC and Uganda: DRC has ongoing transmission, and Uganda is retained as the specified contained-but-not-closed cross-border chain; recovered medevac-only cases are not used.

I read these repository sources:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`;
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`;
- the current qualitative summary collections under `data/context-summaries/`, `data/spread-summaries/`, `data/npi-summaries/`, and `data/pharma-summaries/`, using only high-level surveillance and transmission context; and
- the prior companion `reasoning/2026-08-25_numbers-forecast.md` and calibration-only `prior_forecasts/numbers/2026-08-25.csv`.

The DRC metadata identifies the 28 August values (5,945 cases and 2,862 deaths) as the latest values from the INSP cumulative daily series. The later 29--30 August rows in the combined CSV are fallback values (`2,911/61` and `39/44`) which regress sharply and the metadata explicitly marks the 30 August fallback output as changed. They are not a cumulative continuation and are excluded. The qualitative summaries record continuing confirmed cases into 30 August and continued geographic extension, while documenting weak or incomplete surveillance in several provinces: on 30 August national contact follow-up was 86.3%, but remained low in Haut-Uele (68.5%), Bas-Uele (63.3%), and North Kivu (84.8%); several treatment/isolation sites remained saturated; and point-of-entry/control reporting was incomplete in some areas. These conditions support a broad upper tail, not a data-supported end of transmission. The NPI and pharma summary collections were read as context only; no operational or clinical detail is used here.

Uganda's processed case series and dashboard snapshot both end on 28 July at 20 confirmed cases and 2 deaths, with the case series showing zero new confirmed cases from 21 June through 28 July. The context summary describes the last Uganda case as 21 June and continued cross-border exposure from movement out of eastern DRC, but supplies no newer Ugandan case/death count. That data gap makes any non-zero central growth estimate indefensible.

## Anchors and horizons

| Country | Anchor date | Confirmed cases | Confirmed deaths | Anchor basis |
| --- | --- | ---: | ---: | --- |
| DRC | 2026-08-28 | 5,945 | 2,862 | Latest matched INSP-series values identified in DRC metadata. |
| Uganda | 2026-07-28 | 20 | 2 | Latest dashboard-derived snapshot and end date of the Uganda case series. |

1 September 2026 is a Tuesday. The prior forecast's documented reporting framing uses Sunday week endings, so the next four Sundays are 6, 13, 20, and 27 September. `+0` is the country anchor. The `days_from_anchor` values are 9, 16, 23, and 30 for DRC, and 40, 47, 54, and 61 for Uganda. Each cumulative column is the anchor plus the running sum of that same column's weekly-new increments.

## DRC dynamics, arithmetic, and projection

The retained recent matched readings are 5,290 cases / 2,516 deaths on 19 August, 5,656 / 2,715 on 24 August, 5,713 / 2,755 on 25 August, 5,794 / 2,786 on 26 August, and 5,945 / 2,862 on 28 August.

- Cases, 19--28 August: `5,945 - 5,290 = 655` in 9 days; `655 x 7 / 9 = 509.4` reported cases per 7 days.
- Deaths, 19--28 August: `2,862 - 2,516 = 346` in 9 days; `346 x 7 / 9 = 269.1` reported deaths per 7 days.
- Cases, 24--28 August: `5,945 - 5,656 = 289` in 4 days; `289 x 7 / 4 = 505.8` reported cases per 7 days.
- Deaths, 24--28 August: `2,862 - 2,715 = 147` in 4 days; `147 x 7 / 4 = 257.3` reported deaths per 7 days.
- Recent matched incremental reported fatality ratios: `346 / 655 = 52.8%` (19--28 August) and `147 / 289 = 50.9%` (24--28 August). The anchor cumulative ratio is `2,862 / 5,945 = 48.1%`.

The central weekly-new case path is 650 for the initial 9-day partial period, then 550, 575, and 600. This is a conservative continuation around the retained recent 506--509 per-seven-day read, allowing a small upward drift because late confirmed cases and geographic extension continue, while avoiding an unsupported rapid acceleration. The central death path is 340, 290, 305, and 320. Its implied weekly incremental ratios are `340/650 = 52.3%`, `290/550 = 52.7%`, `305/575 = 53.0%`, and `320/600 = 53.3%`: consistent with the recent 50.9--52.8% range to integer rounding and with deaths being reported after cases.

For example, DRC case cumulative median at `+2` is `5,945 + 650 + 550 = 7,145`. DRC death cumulative 90% upper endpoint at `+4` is `2,862 + 565 + 680 + 820 + 985 = 5,912`. Interval endpoints were accumulated column-by-column, preserving non-negative increments and widening cumulative uncertainty.

## Uganda projection

The available confirmed-case series has no change after 21 June: `20 - 20 = 0` through its 28 July end date. The anchor reported death ratio is `2 / 20 = 10.0%`. The evidence is too thin and too stale to estimate a growth rate, reporting delay, or a death lag defensibly. Therefore every weekly median is zero. The 50% and 90% upper tails remain positive and grow at longer horizons (case 90% weekly-period upper endpoints of 3, 6, 9, and 12) to represent a residual reported-count tail in the specified ongoing cross-border setting, not a forecasted Ugandan transmission change. Small discrete death-tail endpoints allow delayed report uncertainty while remaining below case-tail endpoints; the anchor cumulative death-to-case ratio remains the only directly observed country-specific ratio.

## Self-check

`forecasts/numbers/2026-09-01.csv` has the specified header and 16 rows for each country (four horizons x two metrics x new/cumulative). All values are non-negative integers and every row satisfies `lo90 <= lo50 <= median <= hi50 <= hi90`. Cumulative values are at least their country anchor, cumulative medians equal the anchor plus the running sum of median weekly-new values, and cumulative uncertainty intervals widen through horizon. DRC central incremental CFRs are data-supported as shown above; Uganda's absence of new country data is explicitly carried as uncertainty rather than converted into a growth estimate.
