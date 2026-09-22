# 2026-09-22 reported-count forecast: DRC and Uganda

## Scope and evidence

This offline forecast is for **reported, confirmed cumulative and weekly-new case and death counts** only. It is not an estimate of infections, under-ascertainment, epidemic-curve change, or spillover. The affected countries required by the task are DRC, which has active transmission, and Uganda, whose cross-border chain is contained but not formally closed. Recovered medevac-only cases are not included.

Repository files read:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`;
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`;
- `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`. Only safe, high-level information on outbreak status, reporting quality, response access, and population movement informed the uncertainty judgment; and
- `reasoning/2026-09-15_numbers-forecast.md` and `prior_forecasts/numbers/2026-09-15.csv`, used only to compare the prior projection with subsequent reported observations, not copied as the current forecast.

The DRC series ends on 19 September 2026 at 7,672 confirmed cases and 3,699 confirmed deaths. Its metadata identifies the same latest values from the INSP-derived daily components, so this is the reliable anchor. Uganda's processed case series and numerical snapshot both end on 28 July 2026 at 20 confirmed cases and 2 deaths; the case series has zero new confirmations from 21 June through that endpoint. The qualitative summaries document continuing active DRC locations, including new locations during September, alongside uneven alert reporting and access constraints. They support a broad reported-count upper tail, not a data-free claim about a change in transmission.

## Anchors and horizons

| Country | Anchor date | Confirmed cases | Reported deaths | Anchor basis |
| --- | --- | ---: | ---: | --- |
| DRC | 2026-09-19 | 7,672 | 3,699 | Final daily-series row, matched by metadata |
| Uganda | 2026-07-28 | 20 | 2 | Final processed dashboard snapshot and case-series endpoint |

The forecast date is Tuesday 22 September 2026. The weekly reporting endpoints are Sunday 27 September, 4 October, 11 October, and 18 October. Relative to the respective anchors, `days_from_anchor` is 8, 15, 22, and 29 for DRC, and 61, 68, 75, and 82 for Uganda. In every cumulative row, each percentile endpoint is the anchor plus the running sum of that percentile's weekly-new values.

## DRC dynamics, arithmetic, and projection

Matched Saturday rows in the DRC daily series are 6,041 cases / 2,911 deaths (29 August), 6,604 / 3,175 (5 September), 7,200 / 3,475 (12 September), and 7,672 / 3,699 (19 September).

- 29 August–5 September: cases `6,604 - 6,041 = 563`; deaths `3,175 - 2,911 = 264`; incremental reported ratio `264 / 563 = 46.9%`.
- 5–12 September: cases `7,200 - 6,604 = 596`; deaths `3,475 - 3,175 = 300`; ratio `300 / 596 = 50.3%`.
- 12–19 September: cases `7,672 - 7,200 = 472`; deaths `3,699 - 3,475 = 224`; ratio `224 / 472 = 47.5%`.
- Anchor cumulative reported ratio: `3,699 / 7,672 = 48.2%`.

The immediate central case increment is the most recent seven-day change scaled to the eight-day first horizon: `472 x 8 / 7 = 539.4`, rounded to 540. Subsequent weekly case medians are 500, 480, and 460: a modest continuation of the latest observed slowing, rather than a forced endpoint. Median death increments are 255, 240, 230, and 220. Their weekly reported ratios are `255 / 540 = 47.2%`, `240 / 500 = 48.0%`, `230 / 480 = 47.9%`, and `220 / 460 = 47.8%`, within the directly observed 46.9–50.3% recent range.

For example, the DRC +2 median cumulative cases are `7,672 + 540 + 500 = 8,712`; the matching deaths are `3,699 + 255 + 240 = 4,194`. At +4, the cumulative 90% endpoints are cases `7,672 + 160 + 210 + 280 + 350 = 8,672` and `7,672 + 800 + 1,000 + 1,250 + 1,550 = 12,272`; deaths `3,699 + 85 + 105 + 130 + 165 = 4,184` and `3,699 + 400 + 500 + 625 + 775 = 5,999`. The corresponding ratios are `4,184 / 8,672 = 48.2%` and `5,999 / 12,272 = 48.9%`; the +4 median is `4,644 / 9,652 = 48.1%`. Thus the broadening reported-count band remains consistent with observed reported fatality ratios.

## Uganda projection and evidence limitation

The Uganda case series has `20 - 20 = 0` confirmed-case change from 21 June to 28 July, and the anchor reported death-to-case ratio is `2 / 20 = 10.0%`. Its central weekly-new paths are therefore zero. The country record is stale by 56 days at the forecast date and contains no newer numerical update, so it is too thin to infer a positive central growth rate. Since this contained-but-not-closed chain is in scope, the 90% weekly case upper values remain above zero (3, 5, 7, and 10), representing uncertainty in future **reported** counts only.

Uganda's death upper tail allows one reported death per week at the 90th percentile, yielding cumulative 90% endpoints of 3, 4, 5, and 6. Against the case 90% endpoints of 23, 28, 35, and 45, these correspond to reported ratios of `3 / 23 = 13.0%`, `4 / 28 = 14.3%`, `5 / 35 = 14.3%`, and `6 / 45 = 13.3%`. With only two observed deaths, broader fatality assumptions would not be data-supported; these discrete upper-tail values are a conservative reporting allowance.

## Self-check

`forecasts/numbers/2026-09-22.csv` has the requested header and 16 rows per country (32 total). All values are non-negative integers and satisfy `lo90 <= lo50 <= median <= hi50 <= hi90`. Cumulative values are never below their anchors, equal the matching running sums plus anchors, and have widening uncertainty with horizon. The DRC implied cumulative ratios stay within the anchored and recent reported range; Uganda retains a non-zero reporting upper tail despite its zero central path and stale numerical evidence.
