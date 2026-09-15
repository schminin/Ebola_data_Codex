# BDBV cross-border spillover forecast — 2026-09-15

## Scope and framing

This is a non-actionable, population-level forecast of observing officially confirmed Bundibugyo virus (BDBV) events in countries neighbouring the currently affected countries. The source countries are `DRC;Uganda`; they are sources of spillover, not forecast targets, and therefore never appear as `neighbour_country` rows. The forecast date is 2026-09-15, supplied by the run context.

The anchor is 2026-09-12, the newest reliable DRC observation in `data/processed/DRC_numerical_data_daily.csv`, consistent with the endpoint recorded in `data/processed/DRC_numerical_data_daily_metadata.json`. Uganda’s newest available observation is older and does not replace the later DRC anchor. The next Sunday reporting week-endings on or after the forecast date are:

| Horizon | Horizon date | Days from anchor |
|---|---|---:|
| +1 | 2026-09-20 | 8 |
| +2 | 2026-09-27 | 15 |
| +3 | 2026-10-04 | 22 |
| +4 | 2026-10-11 | 29 |

Probabilities are cumulative: the chance the event has been observed by the end of that week.

## Evidence read

- `data/processed/DRC_numerical_data_daily.csv`: the DRC cumulative confirmed-case count is 6,604 on 2026-09-05 and 7,200 on 2026-09-12, an increase of 596 over seven days. On 2026-09-12 the same row reports 3,475 cumulative confirmed deaths, 1,712 recoveries, and 923 suspected cases in isolation. The country-level confirmed-case series is therefore still rising at the anchor; the file does not localize transmission to a particular border.
- `data/processed/DRC_numerical_data_daily_metadata.json`: records 2026-09-12 as the fallback endpoint for the DRC confirmed-case, death, recovery, and isolation series and identifies the processed combined file used here. Missing DRC fields are not filled in.
- `data/processed/uganda/numerical_data_uganda_cases.csv`: Uganda reaches 20 cumulative confirmed cases and lists zero new confirmed cases on every listed date from 2026-06-22 through 2026-07-28; the last listed date is 2026-07-28.
- `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json`: the 2026-07-28 snapshot reports 20 cumulative confirmed cases, 2 deaths, 18 recoveries, 15 imported cases, 5 local cases, and 0 active contacts under follow-up. The metadata identifies 2026-07-28 as the snapshot endpoint. No later Uganda observation is available here.
- `reasoning/2026-09-08_spread-forecast.md`: prior companion reasoning, read as a prior and recalibration reference only; it is not copied. `prior_forecasts/spread/2026-09-08.csv` was also read as the prior solution, not as current output.

No repository file supplied border-specific movement volumes, trade/mining/displacement corridor measures, realized importation precedent for the nine targets, points-of-entry control performance, preparedness scores, subnational DRC case location, or a current WHO regional-risk rating. These are not invented or inferred from mixed-content material. They are neutral or explicitly structural-prior components of the assignments below.

## Derived neighbour set and exclusions

Using the required union of land-border neighbours of DRC and Uganda, minus the affected countries, the target set is:

`Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya`.

DRC and Uganda are excluded because they are the affected source countries. France, Germany, and other countries with isolated imported or medevac cases are excluded because they are not land-border neighbours of the affected-country set. Static border adjacency is used only to enumerate and rank structural connectivity; it is not treated as a measured movement rate.

## Assessment and probabilities

The country-level DRC rise at the anchor is the main upward pressure. Uganda’s latest available series is quiet but has a 49-day gap to the forecast date, so it is a moderating, low-confidence signal. Since DRC transmission is not geolocated in the repository, no specific border is claimed to be active. Movement, border-control, preparedness, importation precedent, and regional-risk effects are not quantified because the repository contains no suitable evidence for them.

The estimates below are rare-event judgmental probabilities. The country ordering is a clearly labelled structural prior based on the required border set, with the active DRC signal increasing the DRC-facing component and the stale, quiet Uganda endpoint moderating Uganda-connected risk. Relative to the 2026-09-08 prior, values are modestly increased because the newer DRC endpoint continues to rise; the ordering is retained because no new border-localized evidence is present. `local_transmission` is lower than `imported_case` because it requires an imported case plus an onward generation; that conditional propagation component is also a structural prior, not a country-specific observed estimate.

| Neighbour | Structural driver assessment | imported_case +1→+4 | local_transmission +1→+4 |
|---|---|---|---|
| Rwanda | Structural highest: adjacency to both affected countries in the required set. It receives the strongest combined connectivity prior while the quiet Uganda endpoint prevents a larger increase. | 0.11, 0.18, 0.26, 0.34 | 0.04, 0.08, 0.12, 0.17 |
| South Sudan | Adjacency to both affected countries gives high structural connectivity. It is below Rwanda because the current evidence is DRC-wide rather than border-localized and Uganda’s signal is quiet/stale. | 0.10, 0.16, 0.23, 0.29 | 0.03, 0.06, 0.10, 0.14 |
| Tanzania | Adjacency to both affected countries gives high connectivity, with no repository-specific movement or importation evidence to lift it above South Sudan. | 0.09, 0.15, 0.22, 0.28 | 0.03, 0.06, 0.10, 0.14 |
| Burundi | Direct DRC adjacency supports a higher DRC-origin prior; it has less direct support from the Uganda endpoint than the top three structural targets. | 0.08, 0.13, 0.19, 0.25 | 0.02, 0.05, 0.08, 0.12 |
| Kenya | Uganda adjacency and regional connectivity support moderate risk, but it is lower in this structural ordering because the current DRC signal is not border-localized to Kenya-facing routes. | 0.06, 0.10, 0.15, 0.20 | 0.02, 0.04, 0.06, 0.08 |
| Republic of the Congo | Direct DRC adjacency supports a moderate-low prior, but there is no repository evidence that the rising DRC transmission is near this border. | 0.06, 0.09, 0.13, 0.17 | 0.01, 0.02, 0.04, 0.06 |
| Zambia | Direct DRC adjacency supports a low-to-moderate prior; absence of border-localized or movement evidence keeps it below the east/northeast structural group. | 0.05, 0.08, 0.11, 0.15 | 0.01, 0.02, 0.04, 0.06 |
| Central African Republic | Direct DRC adjacency is the main driver, but there is no repository cross-border signal or border-localized DRC evidence. | 0.05, 0.07, 0.10, 0.13 | 0.01, 0.02, 0.03, 0.05 |
| Angola | Direct DRC adjacency gives a non-zero structural prior, but it is lowest in this connectivity ordering and has no country-specific surveillance or control evidence in the repository. | 0.03, 0.05, 0.08, 0.10 | 0.01, 0.02, 0.03, 0.04 |

## ANY_NEIGHBOUR calculation

For each event and horizon, I used the requested approximate-independence calculation over the nine named neighbours:

`P(ANY_NEIGHBOUR) = 1 - product_i(1 - p_i)`.

The following are hand calculations using the displayed country probabilities (before writing the two-decimal aggregate values):

- `imported_case`: +1 `1-(.94×.95×.90×.89×.92×.91×.95×.97×.94) = .4813 → .48`; +2 `1-(.91×.93×.84×.82×.87×.85×.92×.95×.90) = .6609 → .66`; +3 `1-(.87×.90×.77×.74×.81×.78×.89×.92×.85) = .8038 → .80`; +4 `1-(.83×.87×.71×.66×.75×.72×.85×.90×.80) = .8882 → .89`.
- `local_transmission`: +1 `1-(.99×.99×.97×.96×.98×.97×.99×.99×.98) = .1667 → .17`; +2 `1-(.98×.98×.94×.92×.95×.94×.98×.98×.96) = .3162 → .32`; +3 `1-(.96×.97×.90×.88×.92×.90×.96×.97×.94) = .4655 → .47`; +4 `1-(.94×.95×.86×.83×.88×.86×.94×.96×.92) = .5995 → .60`.

This independence calculation is an approximation: a regional surge could positively correlate risks and make the aggregate differ from the product estimate. For each event/horizon, the aggregate is at least the largest country probability and no larger than the sum of country probabilities; these bounds hold for the displayed values.

## Leading indicators to watch

- New confirmed cases or renewed cumulative growth in Uganda after its 2026-07-28 endpoint.
- Whether DRC’s daily confirmed-case increase persists or begins a sustained decline after 2026-09-12.
- Any officially confirmed BDBV importation in one of the nine neighbours, especially Rwanda, South Sudan, Tanzania, or Burundi.
- New repository evidence on the geographic location of DRC cases, cross-border movement, points-of-entry measures, contact follow-up, reporting completeness, or regional risk; these could materially reorder the structural prior.

## Key uncertainties

The largest uncertainties are the 49-day gap since Uganda’s latest available observation and the absence of subnational DRC location data. Confirmed counts are observed surveillance outputs rather than complete infection incidence, and reporting completeness and delay are unresolved. The neighbour ranking, border connectivity effects, and imported-to-local propagation factors are structural priors where direct repository evidence is absent. Finally, the `ANY_NEIGHBOUR` result uses approximate independence despite likely regional correlation.
