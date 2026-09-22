# BDBV cross-border spillover forecast — 2026-09-22

## Scope and frame

This is a non-actionable, population-level forecast of the chance that an officially confirmed Bundibugyo virus (BDBV) event is observed in countries land-neighbouring the currently affected countries. `DRC;Uganda` are the source countries, not forecast targets, and do not occur as `neighbour_country` values. The forecast date is 2026-09-22, provided by the run context.

The anchor is **2026-09-19**, the newest reliable observation among the affected-country inputs. The next reporting-week endings are Sundays; the newest DRC observations also fall on a Saturday, consistent with using Sunday as the weekly endpoint.

| Horizon | Horizon date | Days from anchor |
|---|---|---:|
| +1 | 2026-09-27 | 8 |
| +2 | 2026-10-04 | 15 |
| +3 | 2026-10-11 | 22 |
| +4 | 2026-10-18 | 29 |

All probabilities are cumulative: the probability the named event has been observed by the end of the stated week.

## Evidence read

- `data/processed/DRC_numerical_data_daily.csv`: cumulative confirmed DRC cases rise from 7,200 on 2026-09-12 to **7,672 on 2026-09-19**: a 472-case, seven-day increase. The 2026-09-19 row also reports 3,699 cumulative confirmed deaths, 1,879 recoveries, and 886 suspected cases in isolation. The confirmed-case series remains increasing, but it gives no subnational or border-localized location.
- `data/processed/DRC_numerical_data_daily_metadata.json`: identifies 2026-09-19 as the latest date/value for confirmed cases (7,672), deaths (3,699), recoveries (1,879), and suspected cases in isolation (886), and identifies the processed combined file used above.
- `data/processed/uganda/numerical_data_uganda_cases.csv`: Uganda has 20 cumulative confirmed cases by 2026-06-22 and has zero new confirmed cases on every listed date through the endpoint, 2026-07-28.
- `data/processed/uganda/numerical_data_uganda_numerical_values.csv`: the 2026-07-28 snapshot reports 20 cumulative confirmed cases, 2 deaths, 18 recoveries, 15 imported cases, 5 local cases, and zero active contacts under follow-up.
- `data/processed/uganda/numerical_data_uganda_metadata.json`: confirms 2026-07-28 as the Uganda dashboard/case-series endpoint and identifies both Uganda processed data files.
- `reasoning/2026-09-15_spread-forecast.md` and `prior_forecasts/spread/2026-09-15.csv`: read only as the immediately preceding offline forecast and calibration reference. They were not copied; the newer DRC evidence and the new dates are used here.

No repository input provides a measured cross-border movement, trade, mining, or displacement corridor; a realized importation to any of the nine targets; target-country points-of-entry performance or preparedness; subnational DRC case location; or a current WHO regional-risk level. These factors are therefore not asserted as observed facts.

## Derived target set and exclusions

The required union of land-border neighbours of DRC and Uganda, excluding the two affected source countries, is:

`Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya`.

DRC and Uganda are excluded as sources. France, Germany, and other non-adjacent countries with isolated imported or medevac cases are outside the land-neighbour target definition. Static border adjacency is used only to enumerate and apply the structural connectivity prior; it is not a movement-rate observation.

## Assessment and probability assignments

The observed, continuing DRC national rise is the principal evidence-based pressure on risk. Uganda's last available data are quiet but 56 days old at the forecast date; this is a weak, stale moderating signal, not evidence that current risk is absent. As the DRC data are not localized, the ranking below is a **structural prior**: shared adjacency to both source countries is ranked above adjacency to one, while no country-specific trade, corridor, border-control, preparedness, or target importation claim is made. Values are modestly above the prior 2026-09-15 forecast because the DRC series continued to rise through the newer anchor. `local_transmission` is kept below `imported_case` because it requires importation plus at least one onward generation; that conditional component is also a structural prior rather than a measured country-specific parameter.

| Neighbour | Driver assessment | imported_case +1 to +4 | local_transmission +1 to +4 |
|---|---|---|---|
| Rwanda | Structural highest: required adjacency to both source countries. | 0.12, 0.21, 0.31, 0.40 | 0.05, 0.10, 0.15, 0.21 |
| South Sudan | Structural high: required adjacency to both sources; below Rwanda within this prior. | 0.11, 0.18, 0.26, 0.34 | 0.04, 0.08, 0.12, 0.17 |
| Tanzania | Structural high: required adjacency to both sources; no repository evidence to distinguish it from the leading group beyond this ordering prior. | 0.10, 0.17, 0.25, 0.32 | 0.04, 0.08, 0.12, 0.16 |
| Burundi | Direct DRC adjacency; assigned below the dual-adjacency group. | 0.09, 0.15, 0.22, 0.29 | 0.03, 0.06, 0.10, 0.14 |
| Kenya | Uganda adjacency; current DRC-wide evidence is not localized to Kenya-facing routes. | 0.07, 0.12, 0.18, 0.24 | 0.02, 0.04, 0.07, 0.10 |
| Republic of the Congo | Direct DRC adjacency, with no evidence that DRC transmission is near this border. | 0.07, 0.11, 0.16, 0.21 | 0.02, 0.04, 0.06, 0.08 |
| Zambia | Direct DRC adjacency; no location or movement evidence to elevate it. | 0.06, 0.10, 0.14, 0.19 | 0.02, 0.03, 0.05, 0.08 |
| Central African Republic | Direct DRC adjacency; no country-specific cross-border signal in the repository. | 0.06, 0.09, 0.13, 0.17 | 0.02, 0.03, 0.05, 0.07 |
| Angola | Direct DRC adjacency, but lowest in this structural connectivity ordering. | 0.04, 0.06, 0.10, 0.13 | 0.01, 0.02, 0.04, 0.05 |

## ANY_NEIGHBOUR calculation

For each event and horizon, `ANY_NEIGHBOUR` uses the requested approximate-independence calculation across the nine named neighbours:

`P(ANY_NEIGHBOUR) = 1 − product_i(1 − p_i)`.

Hand calculations from the displayed unrounded country probabilities are:

- `imported_case`: +1 `1−(.93×.94×.89×.88×.91×.90×.94×.96×.93)=.5294 → .53`; +2 `1−(.89×.91×.82×.79×.85×.83×.90×.94×.88)=.7244 → .72`; +3 `1−(.84×.87×.74×.69×.78×.75×.86×.90×.82)=.8614 → .86`; +4 `1−(.79×.83×.66×.60×.71×.68×.81×.87×.76)=.9328 → .93`.
- `local_transmission`: +1 `1−(.98×.98×.96×.95×.97×.96×.98×.99×.98)=.2245 → .22`; +2 `1−(.96×.97×.92×.90×.94×.92×.97×.98×.96)=.3915 → .39`; +3 `1−(.94×.95×.88×.85×.90×.88×.95×.96×.93)=.5513 → .55`; +4 `1−(.92×.93×.83×.79×.86×.84×.92×.95×.90)=.6812 → .68`.

The product calculation is an approximation: a common regional change could correlate the country risks. The rounded aggregate is at least the maximum single-country probability and no more than the sum of the country probabilities in every event/horizon.

## Leading indicators to watch

- Whether DRC confirmed-case increases persist, accelerate, or decline after the 2026-09-19 anchor.
- Any new Uganda data after its 2026-07-28 endpoint, particularly renewed confirmed-case growth or non-zero active contacts.
- An officially confirmed BDBV event in any of the nine targets, especially Rwanda, South Sudan, Tanzania, or Burundi.
- New repository evidence that localizes DRC cases or documents cross-border movement, reporting delay/completeness, points-of-entry measures, preparedness, or a regional risk assessment; it could materially reorder the structural-prior ranking.

## Key uncertainties and self-check

The central limitations are missing subnational DRC locations, the 56-day Uganda data gap, and no measured target-country cross-border or surveillance-control inputs. Confirmed counts reflect observed surveillance rather than complete incidence, so reporting completeness and delay remain unresolved. All probabilities are in [0,1], are non-decreasing within each neighbour/event series, and satisfy `local_transmission ≤ imported_case`. There are eight rows for each of nine neighbours plus eight aggregate rows (80 data rows total); the CSV header matches the specified schema, and the aggregate bounds hold as stated above.
