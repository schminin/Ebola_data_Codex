# BDBV cross-border spillover forecast — 2026-09-08

## Scope and framing

This is a population-level, non-actionable forecast of reported BDBV events in countries neighbouring the currently affected countries. The source countries are `DRC;Uganda`; they are not forecast targets and do not appear as `neighbour_country` rows. The forecast date is 2026-09-08, from `run-context.json`.

The anchor is 2026-09-05, the latest reliable DRC observation in `data/processed/DRC_numerical_data_daily.csv` and its metadata. Uganda’s newest available observation is older (2026-07-28), so it does not replace the later DRC anchor. The next Sunday reporting week-endings on or after the forecast date are:

| Horizon | Horizon date | Days from anchor |
|---|---|---:|
| +1 | 2026-09-13 | 8 |
| +2 | 2026-09-20 | 15 |
| +3 | 2026-09-27 | 22 |
| +4 | 2026-10-04 | 29 |

## Evidence read

- `data/processed/DRC_numerical_data_daily.csv`: DRC cumulative confirmed cases rise from 5,458 on 2026-08-21 to 6,604 on 2026-09-05; the 2026-09-05 row also reports 3,175 cumulative confirmed deaths, 1,548 recoveries, and 851 suspected cases in isolation. The series has a dated daily endpoint through 2026-09-05.
- `data/processed/DRC_numerical_data_daily_metadata.json`: identifies 2026-09-05 as the latest date for the confirmed-case, confirmed-death, recovery, and isolation series. It also records that some other DRC columns were unavailable on that date; those missing fields are not filled in here.
- `data/processed/uganda/numerical_data_uganda_cases.csv`: Uganda reaches 20 cumulative confirmed cases on 2026-06-21 and reports zero new confirmed cases for every listed date from 2026-06-22 through 2026-07-28.
- `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json`: the 2026-07-28 snapshot reports 20 cumulative confirmed cases, 0 active contacts under follow-up, 15 imported cases, 5 local cases, 18 recoveries, and 2 deaths; metadata gives 2026-07-28 as the snapshot endpoint. These are used only as reported surveillance context, not as a claim that later Uganda data exist.
- `prior_forecasts/spread/2026-08-25.csv`: read only as a previous forecast solution for calibration. It is not copied as the current output. No prior companion reasoning markdown was present in `reasoning/`.
- `data/processed/outdated_INSP_reports.csv`: read as a repository inventory; it contains only a superseded 2026-05-19 report pointer and adds no current numerical evidence.

No repository file supplied border-specific movement volumes, border-control performance, preparedness scores, geographic location of the active DRC transmission, or a WHO regional-risk rating. Those drivers are therefore not represented as observed facts below. Connectivity/distance ordering is an explicitly labelled structural prior based on the required static neighbour set; the absence of a repository importation record is treated as missing evidence, not as evidence of no importation.

## Neighbour set

The union of the land-border neighbours of DRC and Uganda, excluding the affected countries, is:

`Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya`.

France, Germany, and other countries with isolated imported or medevac cases are excluded because they are not land-border neighbours of the affected-country set. DRC and Uganda themselves are excluded because they are sources, not targets.

## Risk assessment and assigned probabilities

The DRC series shows ongoing reported transmission at the anchor, so it supplies the main upward pressure over the four-week horizon. Uganda’s last reported new case is 2026-06-21 and its latest available snapshot has zero active contacts under follow-up, which moderates the Uganda-origin component. Since the DRC file does not localize the active transmission, I do not claim that a particular DRC border is active.

The numerical probabilities are judgmental rare-event estimates, calibrated against the read prior forecast but re-anchored to the newer DRC endpoint and the unchanged, older Uganda endpoint. For each country, values are cumulative and increase across horizons. The `local_transmission` series is lower because it requires both an imported case and an onward generation; the difference is a structural conditional-propagation prior, not an observed country-specific transmission estimate.

| Neighbour | Structural driver assessment | imported_case +1→+4 | local_transmission +1→+4 |
|---|---|---|---|
| Rwanda | Highest structural connectivity: borders both affected countries in the required set. The active DRC signal raises risk; Uganda’s quiet endpoint is a counterweight. | 0.10, 0.17, 0.24, 0.31 | 0.04, 0.07, 0.11, 0.15 |
| South Sudan | High structural connectivity to Uganda and DRC. The Uganda series is quiet at its endpoint, so this is below Rwanda despite adjacency. | 0.09, 0.15, 0.21, 0.27 | 0.03, 0.06, 0.09, 0.12 |
| Tanzania | High structural connectivity to Uganda and DRC in the required neighbour set; moderated by the absence of a current Tanzania-specific surveillance signal in the repository. | 0.08, 0.14, 0.20, 0.26 | 0.03, 0.06, 0.09, 0.13 |
| Burundi | Direct structural adjacency to DRC makes it a higher-risk DRC-facing neighbour; it has less direct support from the Uganda endpoint than Rwanda, South Sudan, or Tanzania. | 0.07, 0.12, 0.18, 0.23 | 0.02, 0.05, 0.08, 0.11 |
| Kenya | Structural adjacency to Uganda and regional connectivity, but more distant from the active DRC signal in this simple prior ordering. | 0.05, 0.09, 0.14, 0.18 | 0.02, 0.03, 0.05, 0.07 |
| Republic of the Congo | Direct DRC neighbour, but the repository does not identify whether active DRC transmission is near this border; therefore a moderate-low structural prior. | 0.05, 0.08, 0.11, 0.15 | 0.01, 0.02, 0.03, 0.05 |
| Zambia | Direct DRC neighbour, with a lower structural prior than the closer east/northeast neighbours because no border-localized DRC evidence is available. | 0.04, 0.07, 0.10, 0.13 | 0.01, 0.02, 0.03, 0.05 |
| Central African Republic | Direct DRC neighbour in the required set, but no repository evidence of a current cross-border signal or transmission near that border; low-to-moderate structural prior. | 0.04, 0.06, 0.09, 0.12 | 0.01, 0.02, 0.03, 0.04 |
| Angola | Direct DRC neighbour but lower in the structural connectivity ordering used here; no country-specific surveillance or control evidence was available in the repository. | 0.03, 0.05, 0.07, 0.09 | 0.01, 0.02, 0.03, 0.04 |

Border controls, points-of-entry screening, trade/mining/displacement corridors, and realized importation precedent were not quantified because no safe, relevant repository evidence for them was available. They are therefore neutral in the assignments rather than fabricated differentiators. The spread from highest to lowest is driven by the explicit structural prior plus the two affected-country surveillance regimes above.

## ANY_NEIGHBOUR calculation

For each event and horizon I used the requested approximate-independence calculation over the nine named neighbours:

`P(ANY) = 1 - product_i(1 - p_i)`.

Using the displayed country probabilities, the hand calculations (before rounding to two decimals in the CSV) are:

- `imported_case`: +1 `1-(.95×.96×.91×.90×.93×.92×.96×.97×.95) = .4347 → .43`; +2 `1-(.92×.94×.85×.83×.88×.86×.93×.95×.91) = .6362 → .64`; +3 `1-(.89×.91×.79×.76×.82×.80×.90×.93×.86) = .7704 → .77`; +4 `1-(.85×.88×.73×.69×.77×.74×.87×.91×.82) = .8606 → .86`.
- `local_transmission`: +1 `1-(.99×.99×.97×.96×.98×.97×.99×.99×.98) = .1667 → .17`; +2 `1-(.98×.98×.94×.93×.95×.94×.98×.98×.97) = .3015 → .30`; +3 `1-(.97×.97×.91×.89×.92×.91×.97×.97×.95) = .4297 → .43`; +4 `1-(.95×.96×.88×.85×.89×.87×.95×.96×.93) = .5520 → .55`.

The aggregate is an approximation: a regional surge could positively correlate neighbour risks, so the independence calculation should not be read as a calibrated joint model. It satisfies the requested bounds using the unrounded country values (and remains within those bounds after displayed rounding).

## Leading indicators to watch

- New confirmed cases or a renewed rise in cumulative cases in Uganda after its 2026-07-28 endpoint.
- Whether DRC’s daily confirmed-case series continues rising or shows a sustained decline after 2026-09-05.
- Any officially reported confirmed BDBV importation in one of the nine neighbours, especially Rwanda, South Sudan, Tanzania, or Burundi.
- New repository evidence on the location of DRC transmission, cross-border movement, points-of-entry measures, contact follow-up, or regional risk assessment; these could materially reorder the structural prior.

## Key uncertainties

The largest uncertainty is the 42-day gap between Uganda’s latest available data (2026-07-28) and the forecast date, followed by the lack of DRC subnational location data. Confirmed-case reporting is not the same as infection incidence, and the requested event is observation/detection, so surveillance completeness and reporting delay are unresolved. The country ranking, cross-border connectivity, and conditional propagation factors are structural priors because the repository did not contain directly measured values for those quantities. Finally, the `ANY_NEIGHBOUR` estimate assumes independence even though a regional surge would correlate risks.
