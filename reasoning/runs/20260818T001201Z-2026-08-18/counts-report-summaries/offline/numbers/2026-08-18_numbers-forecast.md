# 2026-08-18 reported-count forecast: DRC and Uganda

## Scope and evidence

This is a forecast of reported **confirmed** cumulative and weekly-new cases and confirmed deaths only. The run date is 2026-08-18. The requested affected-country scope is DRC and Uganda. No companion reasoning file for this date was mounted. The prior CSV, `prior_forecasts/numbers/2026-08-11.csv`, was inspected only for calibration context and was not copied.

Primary numerical sources read:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`.

Qualitative sources read:

- `data/spread-summaries/spread_summary.json` documents continuing new DRC health zones and active transmission in several locations through 14 August, including recent geographic extension along the Niania axis.
- `data/context-summaries/context_summary.json` documents incomplete contact listing/follow-up, access and supply constraints, and other factors that increase uncertainty around reported DRC counts.
- `data/npi-summaries/npi_summary.json` documents response activities, including cross-border preparedness; the Uganda records describe continued surveillance/readiness.
- `data/pharma-summaries/pharma_summary.json` was read for high-level context only; no clinical or operational detail is used in this forecast.

The DRC metadata identifies 11 August as the latest reliable official-source value: 4,566 cumulative confirmed cases and 2,128 cumulative confirmed deaths. The internally inconsistent 7 August row (cases fall to 3,636) and the 12--15 August fallback rows (cases fall to 1) are excluded; the 8--11 August values are retained for the recent-dynamics read. The metadata explicitly records 11 August as the latest official-source case and death dates. Uganda's dashboard-derived series is unchanged at 20 confirmed cases through 28 July; its numerical snapshot gives 2 cumulative deaths on that date.

## Anchors and horizon frame

| Country | Reliable anchor date | Confirmed cases | Confirmed deaths |
| --- | --- | ---: | ---: |
| DRC | 2026-08-11 | 4,566 | 2,128 |
| Uganda | 2026-07-28 | 20 | 2 |

18 August 2026 is a Tuesday, so the next four Sunday reporting week-endings are 23 August, 30 August, 6 September, and 13 September. Their `days_from_anchor` values are 12, 19, 26 and 33 for DRC, and 26, 33, 40 and 47 for Uganda. `+0` is each country's anchor date.

## DRC arithmetic and forecast read

The two directly comparable weekly readings are:

- Cases, 4--11 August: `4,566 - 3,973 = 593`, or `593 / 7 = 84.7` reported cases/day.
- Deaths, 4--11 August: `2,128 - 1,801 = 327`, or `327 / 7 = 46.7` reported deaths/day.
- Cases, 31 July--11 August: `4,566 - 3,674 = 892`; weekly equivalent `892 × 7 / 11 = 567.6`.
- Deaths, 31 July--11 August: `2,128 - 1,621 = 507`; weekly equivalent `507 × 7 / 11 = 322.6`.

The more recent case/death increment ratio is `327 / 593 = 55.1%`; the 31 July--11 August increment ratio is `507 / 892 = 56.8%`; the anchor cumulative ratio is `2,128 / 4,566 = 46.6%`. The central case path (750, 800, 850 and 900 weekly reported cases) is above the trailing weekly equivalent but close to the very recent pace, reflecting the documented geographic expansion and incomplete surveillance. Its death path (415, 440, 465 and 490) uses ratios of `415/750 = 55.3%`, `440/800 = 55.0%`, `465/850 = 54.7%`, and `490/900 = 54.4%`. This holds near the recent reported increment CFR, slightly declining with horizon to allow for the reporting lag between cases and deaths; the data contain no line list with which to estimate that lag directly.

The wide, increasing bands allow for reporting backlogs, the invalid late rows, ongoing geographic spread, and documented surveillance constraints. Each cumulative interval is formed as the anchor plus the running sum of that column's weekly-new values; for example the DRC case median at `+2` is `4,566 + 750 + 800 = 6,116`.

## Uganda arithmetic and forecast read

The Uganda confirmed-case series records one case on 21 June to reach 20, then zero new confirmed cases through 28 July: `20 - 20 = 0` additional reported confirmed cases over the available post-21-June interval. The anchor confirmed-death ratio is `2 / 20 = 10.0%`.

The spread summary says Uganda's earlier episode was declared over on 28 July, but the task requires retaining Uganda in scope and the same source describes persistent exposure from cross-border movement while DRC transmission continues. Therefore the median remains zero new reports and the upper intervals retain a non-zero reintroduction tail that grows with horizon; they are not a claim of a known ongoing Ugandan chain. Death medians remain zero; small integer death tails are constrained by the observed 10.0% reported CFR and the small number of potential case reports. Data are too thin to defensibly estimate a Uganda growth rate or a reporting delay.

## Output construction and checks

The CSV is `forecasts/numbers/2026-08-18.csv`. It has 16 rows per country (4 horizons × 2 metrics × new/cumulative), the requested header, non-negative integer values, and ordered quantiles (`lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`). New and cumulative uncertainty bands increase with horizon; all cumulative lower bounds remain at or above their country anchor; and median cumulative values equal the anchor plus the running sum of weekly-new medians. The stated DRC central death ratios remain within the 46.6--56.8% observed cumulative/recent-increment range; Uganda's zero-median path preserves its 10.0% observed confirmed-death ratio.
