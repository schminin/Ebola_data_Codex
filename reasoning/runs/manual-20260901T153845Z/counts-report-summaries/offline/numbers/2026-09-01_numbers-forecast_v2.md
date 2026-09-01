# 2026-09-01 reported-count forecast: DRC and Uganda

## Scope and evidence

This offline forecast covers **reported confirmed** cases and reported deaths, at four weekly horizons. It forecasts reported counts only—not infection incidence, outbreak-curve change, spillover, or under-ascertainment. Per the task scope, the affected countries are the Democratic Republic of the Congo (DRC), which has ongoing transmission, and Uganda, the specified contained-but-not-closed cross-border chain. Recovered medevac-only cases are excluded.

Repository evidence read:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`;
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`;
- the current `context`, `spread`, `npi`, and `pharma` summary JSON files; only high-level transmission, surveillance-quality, and status information was used; and
- the mounted prior companion `reasoning/2026-09-01_numbers-forecast.md` and calibration-only `prior_forecasts/numbers/2026-09-01.csv`, as priors for comparison only, not as current output.

The DRC metadata identifies 30 August as the latest date for both directly sourced national cumulative series: 6,100 confirmed cases and 2,950 reported deaths. These match the 30 August row in the combined daily CSV, so they supersede the older prior's 28 August anchor. The current spread summary records active DRC locations with confirmed cases through 30 August. The qualitative summaries also identify incomplete contact-follow-up and point-of-entry/control reporting in several affected provinces. Those safe, population-level findings widen the upper uncertainty tail; they do not support a turning point.

For Uganda, the dashboard-derived numerical snapshot and processed case series end on 28 July at 20 confirmed cases and 2 deaths. The case series records its last new confirmed case on 21 June and zero new confirmed cases from 22 June through 28 July. There is no newer in-repository Ugandan count, so the data are too stale to estimate a non-zero central growth rate, reporting delay, or a death lag defensibly.

## Anchors and horizons

| Country | Anchor date | Confirmed cases | Reported deaths | Anchor basis |
| --- | --- | ---: | ---: | --- |
| DRC | 2026-08-30 | 6,100 | 2,950 | Latest matched values in the DRC daily series and metadata. |
| Uganda | 2026-07-28 | 20 | 2 | Latest dashboard snapshot and end of processed Uganda case series. |

The run date, 1 September 2026, is a Tuesday. The prior companion documents Sunday reporting week endings; the next four Sundays are 6, 13, 20, and 27 September. `+0` is each country anchor. Thus `days_from_anchor` is 7, 14, 21, and 28 for DRC, and 40, 47, 54, and 61 for Uganda. Every cumulative column is its anchor plus the running sum of the corresponding weekly-new column.

## DRC dynamics, arithmetic, and projection

Recent matched DRC readings in the daily CSV are 5,375 cases / 2,557 deaths (20 August), 5,656 / 2,715 (24 August), 5,945 / 2,862 (28 August), and 6,100 / 2,950 (30 August).

- Cases, 20–30 August: `6,100 - 5,375 = 725` in 10 days; `725 x 7 / 10 = 507.5` reported cases per 7 days.
- Deaths, 20–30 August: `2,950 - 2,557 = 393` in 10 days; `393 x 7 / 10 = 275.1` reported deaths per 7 days.
- Cases, 24–30 August: `6,100 - 5,656 = 444` in 6 days; `444 x 7 / 6 = 518.0` per 7 days.
- Deaths, 24–30 August: `2,950 - 2,715 = 235` in 6 days; `235 x 7 / 6 = 274.2` per 7 days.
- Cases, 28–30 August: `6,100 - 5,945 = 155` in 2 days; `155 x 7 / 2 = 542.5` per 7 days.
- Deaths, 28–30 August: `2,950 - 2,862 = 88` in 2 days; `88 x 7 / 2 = 308.0` per 7 days.
- Matched incremental reported fatality ratios: `393 / 725 = 54.2%` (20–30 August), `235 / 444 = 52.9%` (24–30 August), and `88 / 155 = 56.8%` (28–30 August). The anchor cumulative ratio is `2,950 / 6,100 = 48.4%`.

The central reported-new case path is 450, 550, 575, and 600. The first value covers six days (30 August to 6 September) and is near the 24–30 August pace scaled to six days: `518.0 x 6 / 7 = 444.0`; it is rounded to 450. The remaining values modestly continue the 508–543 per-seven-day recent read, without asserting a rapid acceleration. The central reported-death path is 245, 290, 305, and 320. Its incremental ratios are `245/450 = 54.4%`, `290/550 = 52.7%`, `305/575 = 53.0%`, and `320/600 = 53.3%`, within the recent 52.9–56.8% incremental range and compatible with deaths being reported after cases.

For example, DRC case cumulative median at `+2` is `6,100 + 450 + 550 = 7,100`. The DRC death cumulative 90% upper endpoint at `+4` is `2,950 + 410 + 600 + 780 + 960 = 5,700`. Cumulative endpoints are formed by separately accumulating each new-count endpoint, so they remain non-negative and uncertainty widens by horizon. At `+4`, the central cumulative reported ratio is `4,110 / 8,275 = 49.7%`, between the anchor ratio and the recent incremental ratios.

## Uganda projection

The processed series gives `20 - 20 = 0` confirmed-case change from 21 June through 28 July. Its anchor reported ratio is `2 / 20 = 10.0%`. The median new-count path is therefore zero for both metrics. The upper intervals remain positive (case 90% weekly-new upper endpoints 3, 6, 9, and 12) to represent residual uncertainty in future **reported counts** during the specified contained-but-not-closed period; they are not a projected transmission or spillover estimate. Small discrete death tails represent delayed-report uncertainty and are kept below the corresponding case tails.

## Self-check

`forecasts/numbers/2026-09-01.csv` has the requested header and 16 rows per country (four horizons × two metrics × new/cumulative), 32 rows total. All entries are non-negative integers and satisfy `lo90 <= lo50 <= median <= hi50 <= hi90`. Cumulative medians equal anchor plus the running sum of median weekly-new values; cumulative bands widen over the four horizons, and all cumulative values are at least their country anchor. DRC central fatality ratios follow the directly calculated range above; Uganda's thin, stale evidence is explicitly retained as uncertainty rather than converted to a growth forecast.
