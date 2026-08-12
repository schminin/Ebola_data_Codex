# BDBV cross-border spillover forecast — 2026-08-12

## Scope and frame

This is an offline, counts-only, population-level forecast of an **officially observed** BDBV importation/outbreak onset or sustained local transmission in a neighbouring country. It does not forecast either source country, DRC or Uganda; neither appears as a target row.

- Forecast date: 2026-08-12 (the supplied UTC run date).
- Source countries: DRC and Uganda.
- Anchor date: 2026-08-10, the latest reliable affected-country observation. The DRC row records 4,449 cumulative confirmed cases, 2,061 cumulative confirmed deaths, 886 cumulative recovered cases, and 716 suspected cases in isolation.
- The latest DRC date is a Sunday. The weekly endpoints are therefore Sundays: 2026-08-16, 2026-08-23, 2026-08-30, and 2026-09-06, which are 6, 13, 20, and 27 days after the anchor.

The derived target set is the supplied union of DRC and Uganda land neighbours after removing both sources: Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya. DRC and Uganda are excluded as sources. France and Germany are excluded because they are not land neighbours; `ANY_NEIGHBOUR` is a calculated aggregate, not a country.

## Evidence read

1. `data/processed/DRC_numerical_data_daily.csv`: latest row is 2026-08-10 with 4,449 cumulative confirmed cases, 2,061 cumulative deaths, 886 recoveries, and 716 suspected cases in isolation. The 2026-08-02 row has 3,802 cumulative confirmed cases; hand calculation `4,449 − 3,802 = 647` reported additional cumulative confirmations over eight calendar days. The 2026-08-07 value (3,636) is lower than adjacent cumulative values, hence increments are interpreted as reporting updates rather than a clean incidence series.
2. `data/processed/DRC_numerical_data_daily_metadata.json`: identifies 2026-08-10 / 4,449 as the latest confirmed-case value and 2026-08-10 / 2,061 as the latest confirmed-death value in the processed series.
3. `data/processed/uganda/numerical_data_uganda_cases.csv`: latest date is 2026-07-28 with 20 cumulative confirmed cases. Its last non-zero new-confirmed-case entry is one case on 2026-06-21; later displayed observations through 2026-07-28 are zero.
4. `data/processed/uganda/numerical_data_uganda_numerical_values.csv`: at 2026-07-28 it reports 20 cumulative confirmed cases, 15 imported cases, five local cases, zero active contacts under follow-up, and zero current admissions.
5. `data/processed/uganda/numerical_data_uganda_metadata.json`: confirms the Uganda case-series end date (2026-07-28) and latest cumulative confirmed total (20). Uganda information is 13 days older than the forecast date and 13 days older than the DRC anchor.
6. `reasoning/2026-08-11_spread-forecast.md` and `prior_forecasts/spread/2026-08-11.csv`: read solely as prior forecast/calibration context. The current inputs and calculations above determine this forecast and the earlier forecast was not copied.

There are no repository records on subnational source location, proximity of active transmission to a specific border, border movement/trade/mining/displacement corridors, neighbour importation precedent, point-of-entry controls, preparedness, reporting completeness, or WHO regional-risk levels. No evidence-based numerical adjustment is made for those factors.

## Assessment and probability assignment

The recent DRC national reporting signal (647 additional cumulative confirmations from 2026-08-02 to 2026-08-10) supports continuing, common importation pressure. Uganda has no new case reported after 2026-06-21, but its series is stale and it remains an affected source under the task frame. The probabilities are consequently cumulative and increase by horizon.

All target-to-target differentiation below is a **structural prior**, not a measured corridor, active-border-proximity, preparedness, or border-control finding. Countries bordering both sources receive higher prior importation weight (Rwanda, Tanzania, South Sudan). Burundi and Kenya are assigned intermediate regional-connectivity priors; Republic of the Congo, Central African Republic, Zambia, and Angola receive DRC-only-border priors, with Angola lowest. The source data do not allow a more granular evidence-based ranking. Local transmission is assigned below importation in every cell because it additionally requires at least one onward generation and official observation within the endpoint; this is a forecasting judgement, not a clinical or operational claim.

| Target | Imported cumulative probability (+1, +2, +3, +4) | Local-transmission cumulative probability (+1, +2, +3, +4) | Basis |
|---|---:|---:|---|
| Republic of the Congo | 0.05, 0.09, 0.14, 0.18 | 0.02, 0.04, 0.06, 0.09 | DRC-only-border structural prior |
| Central African Republic | 0.04, 0.08, 0.12, 0.16 | 0.01, 0.03, 0.05, 0.07 | DRC-only-border structural prior |
| South Sudan | 0.08, 0.15, 0.21, 0.27 | 0.03, 0.07, 0.11, 0.15 | Both-source-border structural prior |
| Rwanda | 0.10, 0.18, 0.25, 0.32 | 0.04, 0.08, 0.13, 0.17 | Both-source-border structural prior |
| Burundi | 0.07, 0.13, 0.19, 0.24 | 0.02, 0.05, 0.08, 0.12 | Regional-connectivity structural prior |
| Tanzania | 0.09, 0.15, 0.22, 0.28 | 0.03, 0.06, 0.10, 0.13 | Both-source-border structural prior |
| Zambia | 0.04, 0.08, 0.11, 0.15 | 0.01, 0.02, 0.04, 0.05 | DRC-only-border structural prior |
| Angola | 0.03, 0.06, 0.09, 0.12 | 0.01, 0.02, 0.03, 0.04 | DRC-only-border structural prior |
| Kenya | 0.05, 0.10, 0.14, 0.19 | 0.02, 0.04, 0.06, 0.08 | Uganda-only-border / regional-connectivity structural prior |

## `ANY_NEIGHBOUR` calculation

For each event and horizon, `P(any) = 1 − ∏(1 − p_i)` across the nine country probabilities, using the requested approximate-independence assumption. A regional surge may correlate the country risks, so this aggregate is a convenient approximation rather than a claim of independence.

| Event | Horizon | Product of complements (hand calculation) | `1 − product`, rounded |
|---|---:|---:|---:|
| imported_case | +1 | `0.95×0.96×0.92×0.90×0.93×0.91×0.96×0.97×0.95 = 0.5653` | 0.43 |
| imported_case | +2 | `0.91×0.92×0.85×0.82×0.87×0.85×0.92×0.94×0.90 = 0.3358` | 0.66 |
| imported_case | +3 | `0.86×0.88×0.79×0.75×0.81×0.78×0.89×0.91×0.86 = 0.1973` | 0.80 |
| imported_case | +4 | `0.82×0.84×0.73×0.68×0.76×0.72×0.85×0.88×0.81 = 0.1134` | 0.89 |
| local_transmission | +1 | `0.98×0.99×0.97×0.96×0.98×0.97×0.99×0.99×0.98 = 0.8249` | 0.18 |
| local_transmission | +2 | `0.96×0.97×0.93×0.92×0.95×0.94×0.98×0.98×0.96 = 0.6560` | 0.34 |
| local_transmission | +3 | `0.94×0.95×0.89×0.87×0.92×0.90×0.96×0.97×0.94 = 0.5011` | 0.50 |
| local_transmission | +4 | `0.91×0.93×0.85×0.83×0.88×0.87×0.95×0.96×0.92 = 0.3835` | 0.62 |

## Leading indicators and uncertainty

Most useful next inputs are an updated DRC series (especially whether cumulative revisions continue), a refreshed Uganda series, and any repository-supplied population-level confirmation in a neighbour. Subnational locations and population-level data on cross-border movement, border controls, preparedness, and reporting completeness would materially replace the structural-prior ranking.

Uncertainty is high. The DRC cumulative series has revisions, Uganda data are stale, and the repository contains no source-area location or neighbour surveillance information. The estimates concern detection of officially confirmed events; reporting delay or incomplete detection can make that risk different from true importation risk.

## Manual self-check

- The CSV contains 80 data rows: `9 countries × 2 events × 4 horizons = 72`, plus `8` `ANY_NEIGHBOUR` rows; its header matches the requested schema.
- Every probability is a two-decimal value in [0,1], each country/event trajectory is non-decreasing, and every local-transmission probability is less than or equal to its imported-case probability.
- Each aggregate is at least its largest country probability and at most the country-probability sum. Examples: imported +4 has max `0.32`, sum `1.93`, aggregate `0.89`; local +4 has max `0.17`, sum `0.90`, aggregate `0.62`. The inequalities also hold for +1 through +3 as shown by the complement products.
