# 2026-09-15 reported-count forecast: DRC and Uganda

## Scope and evidence

This offline forecast estimates **reported confirmed cases** and **reported deaths** only. It does not estimate infection incidence, changes in epidemic-curve shape, spillover, or under-ascertainment. Per the task scope, the affected countries are the Democratic Republic of the Congo (DRC), with ongoing transmission, and Uganda, with a contained but not closed cross-border chain. Recovered medevac-only cases are excluded.

Repository sources read:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`;
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`;
- `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`; only safe high-level outbreak status, surveillance-quality, access, and response context was used; and
- `reasoning/2026-09-08_numbers-forecast.md` and `prior_forecasts/numbers/2026-09-08.csv`, used only to compare the prior forecast with newly available observations and not copied into this result.

The DRC daily series ends on 12 September 2026 at 7,200 confirmed cases and 3,475 confirmed deaths. The metadata's INSP fallback records the same date and values, so it is the authoritative anchor. Uganda's dashboard-derived series and numerical snapshot both end on 28 July 2026 at 20 confirmed cases and 2 deaths. Its processed case series records no new confirmed cases after 21 June through its 28 July endpoint. The qualitative summaries' latest safe, high-level information flags incomplete surveillance reporting and contact follow-up in several DRC areas, as well as access and response constraints; this supports broad DRC uncertainty rather than a data-free turning point. No qualitative summary supplies a newer Uganda count.

## Anchors and horizons

| Country | Anchor date | Confirmed cases | Reported deaths | Anchor basis |
| --- | --- | ---: | ---: | --- |
| DRC | 2026-09-12 | 7,200 | 3,475 | Matched final daily-series row and INSP metadata fallback |
| Uganda | 2026-07-28 | 20 | 2 | Final dashboard-derived numerical snapshot and processed case series |

The run date is Tuesday 15 September 2026. The prior companion uses Sunday reporting week-endings, and the current week ends after the run date; the four successive Sundays are 20 September, 27 September, 4 October, and 11 October. `+0` is the country-specific anchor date, giving `days_from_anchor` of 8, 15, 22, and 29 days for DRC, and 54, 61, 68, and 75 days for Uganda. Each cumulative endpoint equals the anchor plus the running sum of the matching weekly-new percentile endpoint.

## DRC dynamics, arithmetic, and projection

Recent matched Saturday rows in the DRC daily series are 4,945 cases / 2,325 deaths (15 August), 5,514 / 2,642 (22 August), 6,041 / 2,911 (29 August), 6,604 / 3,175 (5 September), and 7,200 / 3,475 (12 September).

- 15–22 August: cases `5,514 - 4,945 = 569`; deaths `2,642 - 2,325 = 317`; incremental reported death-to-case ratio `317 / 569 = 55.7%`.
- 22–29 August: cases `6,041 - 5,514 = 527`; deaths `2,911 - 2,642 = 269`; ratio `269 / 527 = 51.0%`.
- 29 August–5 September: cases `6,604 - 6,041 = 563`; deaths `3,175 - 2,911 = 264`; ratio `264 / 563 = 46.9%`.
- 5–12 September: cases `7,200 - 6,604 = 596`; deaths `3,475 - 3,175 = 300`; ratio `300 / 596 = 50.3%`.
- Anchor cumulative reported ratio: `3,475 / 7,200 = 48.3%`.

The +1 case median is the latest 7-day increase scaled to the 8-day horizon: `596 x 8 / 7 = 681.1`, rounded to 680. Weekly case medians of 650, 660, and 670 thereafter retain the observed recent reporting level without imposing a decline or acceleration. Median deaths are 345, 335, 340, and 345, allowing the recent reported death pattern to trail/track reported cases. The corresponding weekly median ratios are `345 / 680 = 50.7%`, `335 / 650 = 51.5%`, `340 / 660 = 51.5%`, and `345 / 670 = 51.5%`, within the directly observed 46.9–55.7% incremental range.

For example, DRC cases at `+2` are `7,200 + 680 + 650 = 8,530` at the median. The 90% endpoints at `+4` are cases `7,200 + 460 + 380 + 310 + 270 = 8,620` and `7,200 + 1,000 + 1,200 + 1,450 + 1,700 = 12,550`; deaths `3,475 + 220 + 180 + 145 + 115 = 4,135` and `3,475 + 540 + 650 + 780 + 930 = 6,375`. These give cumulative reported death-to-case ratios of `4,135 / 8,620 = 48.0%` and `6,375 / 12,550 = 50.8%`; the +4 median ratio is `4,840 / 9,860 = 49.1%`. All remain compatible with the anchored and recent reported ratios. The increasingly broad high tail reflects surveillance and access uncertainty in the summaries, not a claim about biological change or unreported infections.

## Uganda projection

The Uganda series has `20 - 20 = 0` confirmed-case change from 21 June to 28 July; its anchor reported death-to-case ratio is `2 / 20 = 10.0%`. The central weekly-new paths are therefore zero for both metrics. Because the chain remains in the assigned scope but the country data are 49 days old at issue time, case 90% weekly upper bounds are held above zero at 3, 5, 7, and 10; these quantify uncertainty in future **reported counts**, not transmission, spillover, or under-ascertainment.

The Uganda death upper tail is deliberately modest: one reported death per forecast week at the 90th percentile, with cumulative 90% endpoints of 3, 4, 5, and 6 deaths. Paired with case 90% cumulative endpoints of 23, 28, 35, and 45, the implied cumulative ratios are 13.0%, 14.3%, 14.3%, and 13.3%. With only 2 observed deaths, a wider country-specific fatality interval is not defensible; these small discrete departures from the 10.0% anchor are rounding/tail allowance, not an estimated change in fatality risk.

## Self-check

`forecasts/numbers/2026-09-15.csv` has the requested header and 16 rows per country (32 rows total). All values are non-negative integers and every row obeys `lo90 <= lo50 <= median <= hi50 <= hi90`. Cumulative values are at least their anchors and equal the anchor plus the running sum of their respective weekly-new percentile paths; their uncertainty bands widen with horizon. DRC cumulative implied ratios remain within the directly calculated range, and Uganda retains non-zero reporting upside despite a zero central path and stale evidence.
