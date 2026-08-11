# Four-week reported-count forecast — 11 August 2026

## Scope, sources, and count basis

This offline forecast is issued on 2026-08-11 and forecasts **reported national confirmed counts** only.  The task-defined country scope is DRC and Uganda.  The DRC chain is active.  Uganda is retained because it is explicitly in the task scope, although the country-level spread summary records the previous Ugandan chain as declared over on 2026-07-28; its forecast is therefore a zero-centre, right-tailed reported-count forecast.

Files read:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json` — DRC national cumulative confirmed cases and deaths through 2026-08-09, with source metadata identifying the latest values.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json` — Uganda's confirmed case history through 2026-07-28 and its 20 confirmed cases / 2 deaths.
- `data/context-summaries/context_summary.json` — sustained DRC transmission, reporting/revision limitations, incomplete follow-up, and WHO's high Ugandan reintroduction risk despite no new reported Ugandan infections.
- `data/spread-summaries/spread_summary.json` — active DRC transmission on 2026-08-07 in 53 health zones across five provinces; recent DRC extensions/reintroductions; and the Ugandan chain status and last case date.
- `data/npi-summaries/npi_summary.json` — DRC national contact follow-up of 84.6% on 2026-08-08 and completed follow-up in Uganda.
- `data/pharma-summaries/pharma_summary.json` — reviewed only for high-level, population-level context; no clinical or operational material was used in the forecast.
- `reasoning/2026-08-11_numbers-forecast.md` and `prior_forecasts/numbers/2026-08-11.csv` — prior companion artifacts read solely for calibration comparison, not copied.  This note is versioned because the original companion reasoning file is mounted read-only.

## Anchors and reporting weeks

| Country | Anchor date | Confirmed cases | Confirmed deaths | Basis |
| --- | --- | ---: | ---: | --- |
| DRC | 2026-08-09 | 4,381 | 2,011 | Latest internally consistent national cumulative row |
| Uganda | 2026-07-28 | 20 | 2 | Latest Uganda dashboard update |

The DRC 2026-08-06 record has no death total, while its 2026-08-07 cumulative cases and deaths (3,636 and 1,551) fall below the adjacent reports.  These are treated as incomplete/revised reporting, not negative incidence.  The four reporting week-endings are Sundays: 2026-08-16, 2026-08-23, 2026-08-30, and 2026-09-06.  DRC `days_from_anchor` is 7, 14, 21, and 28; Uganda's is 19, 26, 33, and 40.

## Dynamics and arithmetic

### DRC

The two latest complete weekly comparisons are:

- Cases, 2026-07-26 to 2026-08-02: `3,802 - 3,262 = 540` reported confirmed cases, or `540 / 7 = 77.1` per day.
- Cases, 2026-08-02 to 2026-08-09: `4,381 - 3,802 = 579`, or `579 / 7 = 82.7` per day.  The weekly increase is `(579 - 540) / 540 = 0.0722`, or 7.2%.
- Deaths, 2026-07-26 to 2026-08-02: `1,707 - 1,437 = 270`, or `270 / 7 = 38.6` per day.
- Deaths, 2026-08-02 to 2026-08-09: `2,011 - 1,707 = 304`, or `304 / 7 = 43.4` per day.

The central case increments (580, 600, 620, 640) preserve the latest weekly reporting level and its modest upward movement without assuming acceleration beyond the short observed window.  There is no data-supported turning point: the spread summary still records active DRC transmission and recent geographic extensions.  The wide, expanding tails reflect the summary's documentation of provisional/revised reports, consolidation and batch reporting, gaps in surveillance data flow, incomplete contact follow-up, and continuing expansion.

The anchor cumulative CFR is `2,011 / 4,381 = 0.4590` (45.9%).  The latest matched weekly reported ratio is `304 / 579 = 0.5250` (52.5%), which is treated as delay/revision-sensitive.  Central death increments of 260, 270, 280, and 290 imply `260/580 = 44.8%`, `270/600 = 45.0%`, `280/620 = 45.2%`, and `290/640 = 45.3%`: near the cumulative data-supported CFR and below the short-run, reporting-sensitive ratio.  At the 90% cumulative upper path, the additional death-to-case ratio is `2,015 / 4,140 = 48.7%`; at the lower path it is `580 / 1,250 = 46.4%`, retaining the observed aggregate scale.

### Uganda

The final new confirmed case is dated 2026-06-21.  The case series then stays at 20 through the 2026-07-28 anchor: `20 - 20 = 0` reported cases over 37 days.  The anchor CFR is `2 / 20 = 0.10` (10%).  That supports a zero median weekly increment.  The non-zero, widening upper bounds represent uncertainty from the task-defined cross-border scope and the context summary's high reintroduction-risk assessment; they do not assert a current Ugandan resurgence.  Completed follow-up and the absence of later reported cases keep the 50% lower bounds and medians at zero.

## Construction and checks

For every quantile column, each cumulative result equals the anchor plus the running sum of that quantile's weekly-new values.  For example, DRC cumulative median cases at +3 are `4,381 + 580 + 600 + 620 = 6,181`; Uganda cumulative 90% upper cases at +4 are `20 + 4 + 7 + 10 + 14 = 55`.  All values are non-negative integers, all interval bounds are ordered `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`, and cumulative results are at least the relevant anchor.

The CSV has 32 rows: 16 per country (2 metrics × 2 types × 4 horizons).  Cumulative uncertainty widens with horizon, and Uganda retains non-zero upper bounds despite its zero median.  This is a forecast of reported counts only, not a forecast of curve-shape change, spillover, or under-ascertainment.
