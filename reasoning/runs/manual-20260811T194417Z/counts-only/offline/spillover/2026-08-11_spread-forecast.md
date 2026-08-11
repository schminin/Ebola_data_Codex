# BDBV cross-border spillover forecast — 2026-08-11

## Scope and frame

This is an offline, counts-only, population-level forecast of *observed* BDBV importation or local transmission in neighbouring countries. It is not a forecast for DRC or Uganda, which are the affected source countries and do not appear as targets.

- Forecast date: 2026-08-11.
- Source countries: DRC and Uganda.
- Anchor date: 2026-08-09, the latest reliable affected-country observation available. The latest DRC row reports 4,381 cumulative confirmed cases, 2,011 cumulative confirmed deaths, 869 recoveries, and 704 suspected cases in isolation.
- Reporting weeks: the newest DRC observation is Sunday 2026-08-09, so weekly endpoints are treated as Sundays. The four forecast endpoints are 2026-08-16, 2026-08-23, 2026-08-30, and 2026-09-06: 7, 14, 21, and 28 days after the anchor.

The land-neighbour union supplied in the task, after excluding the two sources, is: Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya. DRC and Uganda are excluded because they are sources; France and Germany are excluded because they are not land neighbours. `ANY_NEIGHBOUR` is an aggregate, not a country.

## Evidence read

1. `data/processed/DRC_numerical_data_daily.csv`: the 2026-08-01 row has 3,748 cumulative confirmed cases and the 2026-08-09 row has 4,381. The hand difference is `4,381 - 3,748 = 633` reported cumulative confirmations over eight calendar days. The file also contains a 2026-08-07 lower cumulative value (3,636), so cumulative increments are treated as reporting updates rather than a clean incidence series.
2. `data/processed/DRC_numerical_data_daily_metadata.json`: identifies 2026-08-09 and 4,381 as the latest case-series date/value and identifies the source as the combined processed DRC series.
3. `data/processed/uganda/numerical_data_uganda_cases.csv`: latest date is 2026-07-28 with 20 cumulative confirmed cases. The last non-zero new-confirmed entry is one case on 2026-06-21; all later displayed entries through 2026-07-28 are zero.
4. `data/processed/uganda/numerical_data_uganda_numerical_values.csv`: its 2026-07-28 row reports 20 cumulative confirmed cases, 15 imported cases, five local cases, zero active contacts under follow-up, and zero current admissions.
5. `data/processed/uganda/numerical_data_uganda_metadata.json`: confirms the Uganda case-series end date of 2026-07-28, the latest cumulative value of 20, and the dashboard as-of date. Uganda information is therefore 12 days older than the forecast date and 12 days older than the DRC anchor.
6. `prior_forecasts/spread/2026-08-03.csv`: inspected only as a prior-solution calibration reference, not copied. No matching prior companion file was present under `reasoning/`.

There are no country-level border-control, preparedness, cross-border-movement, subnational source-location, realized neighbour-importation, or WHO regional-risk records in the supplied repository. No numerical claim about those factors is made below.

## Assessment and probability assignment

The continuing DRC national reporting signal (633 additional cumulative confirmations between 2026-08-01 and 2026-08-09) increases the common four-week importation pressure relative to a stationary outbreak. Uganda's observed series instead shows no newly reported case after 2026-06-21, but it is stale, so it is retained as a source with lower, uncertain contemporaneous contribution. The risk targets are consequently assigned interior cumulative probabilities that rise with time.

All country differentiation is a **structural prior**, not an observation about active transmission near a particular border: countries bordering both sources or placed in the directly connected Great Lakes/northern-border set receive higher prior importation weight (Rwanda, Tanzania, South Sudan); countries bordering DRC only receive lower weights, with Angola and Zambia lowest because they have only one source border and no supporting movement evidence in this dataset. Burundi and Kenya are intermediate single-source/double-regional-connectivity priors. The repository contains no data to distinguish formal versus informal crossings, trade/mining/displacement corridors, point-of-entry controls, preparedness, or WHO regional-risk ratings; those factors are assigned no evidence-based country-specific adjustment.

For local transmission, the assigned probability is below the corresponding importation probability at every endpoint. This is a modelling judgement: it requires the importation/outbreak-onset event plus an onward generation and official observation within the short horizon. It is not a clinical or operational claim.

| Target | Imported cumulative probability (+1, +2, +3, +4) | Local-transmission cumulative probability (+1, +2, +3, +4) | Basis |
|---|---:|---:|---|
| Republic of the Congo | 0.05, 0.09, 0.13, 0.17 | 0.02, 0.04, 0.06, 0.08 | DRC-only border structural prior |
| Central African Republic | 0.04, 0.07, 0.11, 0.15 | 0.02, 0.03, 0.05, 0.07 | DRC-only border structural prior |
| South Sudan | 0.08, 0.14, 0.20, 0.25 | 0.04, 0.07, 0.11, 0.14 | Borders both sources; higher structural prior |
| Rwanda | 0.10, 0.17, 0.24, 0.30 | 0.04, 0.08, 0.12, 0.16 | Borders both sources; highest structural prior |
| Burundi | 0.07, 0.12, 0.17, 0.22 | 0.03, 0.05, 0.08, 0.11 | Regional-connectivity structural prior |
| Tanzania | 0.08, 0.14, 0.20, 0.26 | 0.03, 0.06, 0.09, 0.12 | Borders both sources; higher structural prior |
| Zambia | 0.04, 0.07, 0.10, 0.14 | 0.01, 0.02, 0.03, 0.05 | DRC-only border structural prior |
| Angola | 0.04, 0.06, 0.09, 0.12 | 0.01, 0.02, 0.03, 0.04 | DRC-only border structural prior |
| Kenya | 0.05, 0.09, 0.13, 0.18 | 0.02, 0.03, 0.05, 0.07 | Uganda-only border / regional-connectivity structural prior |

## `ANY_NEIGHBOUR` hand calculation

For each event and endpoint, I used the requested approximate-independence calculation `P(any) = 1 - product(1 - p_i)` across the nine country probabilities. This is only an approximation: a regional reporting or transmission surge would correlate risks.

| Event | Horizon | Product of complements (hand calculation) | `1 - product`, rounded to 2 dp |
|---|---:|---:|---:|
| imported_case | +1 | `0.95×0.96×0.92×0.90×0.93×0.92×0.96×0.96×0.95 = 0.5657` | 0.43 |
| imported_case | +2 | `0.91×0.93×0.86×0.83×0.88×0.86×0.93×0.94×0.91 = 0.3637` | 0.64 |
| imported_case | +3 | `0.87×0.89×0.80×0.76×0.83×0.80×0.90×0.91×0.87 = 0.2227` | 0.78 |
| imported_case | +4 | `0.83×0.85×0.75×0.70×0.78×0.74×0.86×0.88×0.82 = 0.1327` | 0.87 |
| local_transmission | +1 | `0.98×0.98×0.96×0.96×0.97×0.97×0.99×0.99×0.98 = 0.7999` | 0.20 |
| local_transmission | +2 | `0.96×0.97×0.93×0.92×0.95×0.94×0.98×0.98×0.97 = 0.6628` | 0.34 |
| local_transmission | +3 | `0.94×0.95×0.89×0.88×0.92×0.91×0.97×0.97×0.95 = 0.5234` | 0.48 |
| local_transmission | +4 | `0.92×0.93×0.86×0.84×0.89×0.88×0.95×0.96×0.93 = 0.4106` | 0.59 |

## Leading indicators and uncertainty

The most informative next inputs would be updated DRC cumulative reports (including whether revisions persist), a refreshed Uganda case/contact series, and any repository-supplied population-level reports of confirmed cases in a neighbour. Country-specific border-movement, point-of-entry, preparedness, and source-area proximity data would materially change the structural-prior ranking if made available.

Principal uncertainty is high: the DRC series has retrospective/revised cumulative values; Uganda data are stale; there is no subnational location information to establish proximity to any border; and no neighbour surveillance-completeness data exist. The forecast concerns officially confirmed, detected events, so incomplete or delayed reporting may make observed-event risk differ from true infection-importation risk. Approximate independence likely overstates the precision of the `ANY_NEIGHBOUR` aggregate under shared regional drivers.

## Manual self-check

- The CSV has 80 data rows: `9 countries × 2 events × 4 horizons = 72`, plus `8` aggregate rows; the header matches the requested schema.
- All probabilities are two-decimal values in [0, 1]. Each country/event sequence is non-decreasing; every local-transmission value is less than or equal to its imported-case counterpart.
- For every aggregate, the displayed value is at least the largest country probability and no greater than the country-probability sum. For example, imported +4 has max `0.30`, sum `1.63`, and aggregate `0.87`; local +4 has max `0.16`, sum `0.84`, and aggregate `0.59`. The same inequalities hold at +1 through +3 by the complement products shown above.
