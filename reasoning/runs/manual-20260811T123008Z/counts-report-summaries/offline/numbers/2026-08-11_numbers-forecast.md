# Four-week reported-count forecast — 11 August 2026

## Scope and evidence

This offline forecast is for **reported confirmed** Bundibugyo Ebola cases and deaths, issued 2026-08-11.  The required country scope is DRC and Uganda.  The country-level spread record describes Uganda's prior chain as ended on 2026-07-28, but this task explicitly retains Uganda as an affected cross-border country; its forecast therefore has a zero central increment and a right-tailed reintroduction/reporting uncertainty band.

Files read:

- `data/processed/DRC_numerical_data_daily.csv` — national DRC cumulative confirmed cases and deaths through 2026-08-09.
- `data/processed/uganda/numerical_data_uganda_cases.csv` and `data/processed/uganda/numerical_data_uganda_numerical_values.csv` — Uganda confirmed-case series through 2026-07-28 and its cumulative 20 confirmed cases / 2 deaths.
- `data/context-summaries/context_summary.json` — WHO's 2 August assessment of sustained DRC transmission and a very high DRC risk; the high Uganda reintroduction risk despite no new Ugandan infections and completed contact follow-up; and DRC investigation/reporting gaps.
- `data/spread-summaries/spread_summary.json` — active new/reintroduced DRC health-zone episodes through 5 August, and the dated Ugandan chain status and last confirmed case.
- `data/npi-summaries/npi_summary.json` — DRC national contact follow-up of 14,923/17,896 (83.4%) on 7 August and Uganda's completed 21-day contact follow-up / border surveillance measures.
- `data/pharma-summaries/pharma_summary.json` — high-level DRC treatment-facility occupancy and incomplete province reporting through 7 August. No operational biological or treatment detail was used.
- `prior_forecasts/numbers/2026-08-03.csv` — read only as a prior forecast-calibration comparator, not copied. No matching prior reasoning file was present.

## Anchors and reporting weeks

| Country | Anchor date | Confirmed cases | Confirmed deaths | Basis |
| --- | --- | ---: | ---: | --- |
| DRC | 2026-08-09 | 4,381 | 2,011 | Latest internally consistent cumulative row in the DRC numerical series |
| Uganda | 2026-07-28 | 20 | 2 | Latest Uganda numerical update |

The DRC 2026-08-06 row is incomplete for deaths and the 2026-08-07 row falls below the surrounding cumulative totals (3,636 cases and 1,551 deaths), so neither is used as an anchor or a negative-incidence observation. The later 8 and 9 August rows restore a higher cumulative series. The weekly end dates are Sundays: 16, 23 and 30 August, and 6 September. `days_from_anchor` is calculated from the country-specific anchor (DRC: 7, 14, 21, 28; Uganda: 19, 26, 33, 40).

## Numerical read and central paths

### DRC

The reliable 2-to-9 August change is `4,381 - 3,802 = 579` reported confirmed cases in seven days, or `579 / 7 = 82.7` per day. The matched death change is `2,011 - 1,707 = 304` in seven days, or `304 / 7 = 43.4` per day. These recent counts do not support a central turning point, so the central reported-case increments retain approximately one observed week per forecast week: 580, 590, 600 and 610.

The cumulative confirmed CFR at the anchor is `2,011 / 4,381 = 0.4590` (45.9%). The contemporaneous increment ratio is `304 / 579 = 0.5250` (52.5%), which is treated as reporting/lag-sensitive rather than as a stable cohort CFR. The central death increments (250, 260, 270, 280) give `250/580 = 43.1%`, `260/590 = 44.1%`, `270/600 = 45.0%`, and `280/610 = 45.9%`; they deliberately converge on the cumulative data-estimated CFR while allowing death reporting to lag cases.

The intervals widen by horizon. Their upper sides are broad because qualitative evidence records continuing extensions into new/reintroduced DRC health zones, incomplete case/suspect investigation and province-level reporting gaps; their lower sides do not assume elimination because those same sources document sustained transmission. For each quantile column, cumulative values are exactly the anchor plus the running sum of the corresponding weekly-new values.

### Uganda

The Uganda case series reports the final new case on 2026-06-21 and then zero new confirmed cases through the 2026-07-28 anchor: `20 - 20 = 0` cases over the final reported 37 days. Its observed cumulative CFR is `2 / 20 = 0.10` (10%). The central path is consequently zero weekly reported cases and deaths. The upper interval is non-zero and widens (rather than being collapsed to zero), because the qualitative evidence says DRC transmission persists along cross-border mobility corridors and WHO assessed a high risk of Ugandan reintroduction; completed contact follow-up and no new Ugandan infection support the zero median. The small death upper tail (cumulative 3, 4, 6, 8 against case upper tails 25, 32, 41, 53) retains a plausible reported CFR scale around the observed 10%, with additional uncertainty because the observed denominator is only 20 cases.

## Output checks

- 64 rows: 16 per country (2 metrics × 2 types × 4 horizons); header matches the requested schema.
- All entries are non-negative integers and every row satisfies `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`.
- Interval widths and cumulative uncertainty widen with horizon; near-zero Uganda medians retain non-zero upper bounds.
- Each cumulative quantile is the anchor plus the running sum of weekly-new values in that quantile, so all cumulative forecasts are at least their country anchor.
- The output forecasts reported counts only; it does not forecast biological mechanisms, curve-shape changes, or under-ascertainment.
