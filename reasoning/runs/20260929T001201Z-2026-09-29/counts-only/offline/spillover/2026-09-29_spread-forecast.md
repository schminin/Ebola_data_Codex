# BDBV cross-border spillover forecast — 2026-09-29

## Scope, definitions, and dates

This is a non-actionable, population-level forecast for officially confirmed Bundibugyo virus (BDBV) events in the nine land neighbours of the Democratic Republic of the Congo (DRC). DRC is the sole source country and is not a forecast target. `imported_case` means at least one new officially confirmed BDBV case of any origin reported after the information cutoff and by the horizon. `local_transmission` means at least one officially confirmed case acquired within the target country (at least one onward generation beyond an imported case), reported in the same window. Both events are cumulative from the information cutoff, 2026-09-29T08:48:40Z.

The forecast date is 2026-09-29. The DRC series' latest date at or before the cutoff with either cumulative confirmed cases or deaths is **2026-09-26**, so that is the anchor date. On that date the anchors are **8,067 cumulative confirmed cases** and **3,901 cumulative confirmed deaths**. Both values come from the 2026-09-26 row of `data/processed/DRC_numerical_data_daily.csv` and are corroborated by `data/processed/DRC_numerical_data_daily_metadata.json`.

The first four Sundays strictly after the forecast date and the hand-counted offsets from 2026-09-26 are:

| Horizon | Horizon date | Days from anchor |
|---|---|---:|
| +1 | 2026-10-04 | 8 |
| +2 | 2026-10-11 | 15 |
| +3 | 2026-10-18 | 22 |
| +4 | 2026-10-25 | 29 |

## Repository evidence read

- `data/processed/DRC_numerical_data_daily.csv`: 7,672 cumulative confirmed cases and 3,699 cumulative confirmed deaths on 2026-09-19; 8,067 and 3,901 respectively on 2026-09-26. Thus the latest seven-day additions are 8,067 − 7,672 = **395 confirmed cases** and 3,901 − 3,699 = **202 confirmed deaths**. For context, confirmed cases rose from 7,200 on 2026-09-12 to 7,672 on 2026-09-19, or 472 over that prior seven-day interval. Growth therefore remains substantial but the latest weekly case addition is 77 lower than the preceding one. The national series contains no subnational location.
- `data/processed/DRC_numerical_data_daily_metadata.json`: identifies 2026-09-26 as the latest date and 8,067 and 3,901 as the latest confirmed-case and confirmed-death values. It also identifies the processed combined file used here.
- `data/processed/uganda/numerical_data_uganda_cases.csv`: Uganda's cumulative total reaches 20 on 2026-06-21 and every subsequently listed daily increment through the 2026-07-28 endpoint is zero.
- `data/processed/uganda/numerical_data_uganda_numerical_values.csv`: the latest, 2026-07-28 snapshot reports 20 cumulative confirmed cases, divided into **15 imported cases and 5 local cases**, plus zero active contacts under follow-up. These are used only as same-outbreak precedent; cases before the cutoff do not make the forecast event true.
- `data/processed/uganda/numerical_data_uganda_metadata.json`: identifies 2026-07-28 as the dashboard and case-series endpoint and corroborates the 20-case cumulative total.
- `reasoning/2026-09-22_spread-forecast.md` and `prior_forecasts/spread/2026-09-22.csv`: read as the prior forecast and calibration reference, not copied.

The information cutoff is later than the DRC anchor because no newer qualifying row exists in the series. No repository source provides subnational DRC case locations, a date of last case near any particular border, measured cross-border traffic or displacement, country-specific points-of-entry performance, preparedness scores, or a current WHO regional-risk rating. Those requested drivers cannot be measured from this repository. I therefore do not invent values for them: the country ordering uses general population-level geographic and mobility knowledge, while the numerical scale is anchored to continued national growth and the observed Uganda precedent. This lack of localized evidence is the largest limitation.

## Neighbour set

The required DRC land-border neighbours are **Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia**. DRC is excluded because it is the source. Kenya and non-African imported/medevac destinations are excluded because they do not share a land border with DRC.

## Prior forecast comparison

The prior forecast was issued on 2026-09-22 with a 2026-09-19 anchor. Its first horizon ended 2026-09-27. The mounted repository has no neighbour surveillance updated after that issue date: the only neighbour-specific series is Uganda's, and it ends on 2026-07-28. Consequently, I cannot establish from repository data whether any neighbour reported a new case after the prior issue time and cannot score the prior forecast as a hit or miss. This absence is treated as missing outcome data, not as evidence of zero events.

The prior task treated `DRC;Uganda` as sources, excluded Uganda as a target, and included Kenya. The current contract instead makes DRC the only source, adds Uganda as a target, and excludes Kenya. I changed the ranking accordingly: Uganda is now highest because its processed series directly demonstrates importation and onward transmission in this outbreak; risks for Rwanda, South Sudan, and Tanzania are lower than in the prior forecast because adjacency to Uganda is no longer a second-source exposure. The modest slowing from 472 to 395 new DRC confirmations across consecutive seven-day intervals also argues against raising the whole ladder, although continuing national growth keeps the cumulative risks material.

## Country assessment and probability assignment

These are structured expert judgments, not outputs of a fitted model. I used four steps by hand:

1. Set the overall scale from sustained DRC national growth (395 additional confirmations in the latest seven days), tempered by the decrease from the preceding seven-day addition of 472.
2. Rank countries by direct-border population movement and connectivity using general epidemiological/geographic knowledge. Because the repository does not localize active transmission, no country is elevated on a claimed border-near cluster or recency signal.
3. Put Uganda first because repository evidence records 15 imported and 5 locally acquired cases in this outbreak. Its long quiet interval through the stale 2026-07-28 endpoint is a counterweight, not current reassurance.
4. Assign increasing cumulative values across the four horizons. For each country, local-transmission risk is a lower judgment conditional on the extra step of onward spread. Preparedness and border controls can reduce transmission while stronger surveillance can increase observation; without comparable repository measurements, I avoid a separate numerical adjustment for either.

The following table contains every country-level probability used in the CSV. Values are in +1, +2, +3, +4 order.

| Neighbour | Driver assessment and judgment call | `imported_case` | `local_transmission` |
|---|---|---|---|
| Uganda | Highest: the repository documents realized same-outbreak precedent (15 imported and 5 local of 20 total). Direct DRC border and routine cross-border movement support continued exposure; zero listed additions after 2026-06-21 through 2026-07-28 moderates the near term, but the data are stale. | 0.130, 0.230, 0.340, 0.440 | 0.045, 0.090, 0.145, 0.205 |
| Rwanda | High: a short, highly connected eastern DRC border and routine trade/mobility create exposure. Relatively organized surveillance and border measures are a counterweight, but no current performance data are available. | 0.100, 0.180, 0.260, 0.340 | 0.030, 0.065, 0.105, 0.150 |
| Burundi | High-moderate: direct eastern border, Lake Tanganyika links, and routine population movement. No repository evidence localizes DRC transmission toward this border or measures controls. | 0.080, 0.140, 0.210, 0.280 | 0.025, 0.050, 0.080, 0.115 |
| Tanzania | Moderate: direct border and lake/transport links permit cross-border movement, but the DRC series gives no Tanzanian-border signal. Formal surveillance and border controls are treated as a qualitative counterweight only. | 0.065, 0.115, 0.170, 0.225 | 0.020, 0.040, 0.065, 0.095 |
| South Sudan | Moderate: a porous northeastern border and displacement/humanitarian movement can elevate exposure and complicate observation. No localized DRC evidence supports a higher tier. | 0.055, 0.095, 0.140, 0.190 | 0.015, 0.030, 0.050, 0.075 |
| Zambia | Moderate-low: southern mining and trade corridors provide connectivity, but there is no repository evidence of transmission near the border. | 0.045, 0.080, 0.120, 0.160 | 0.012, 0.025, 0.040, 0.060 |
| Republic of the Congo | Moderate-low: river and urban movement across the western border is plausible, but no subnational DRC signal points west. | 0.040, 0.070, 0.110, 0.150 | 0.012, 0.022, 0.035, 0.052 |
| Central African Republic | Lower: border porosity and displacement are relevant, offset by a comparatively less connected northern interface and no localized signal in the repository. Surveillance limitations add uncertainty in both directions. | 0.035, 0.060, 0.090, 0.125 | 0.010, 0.020, 0.030, 0.045 |
| Angola | Lower: a long western/southwestern border and trade links allow exposure, but there is no repository evidence pointing to this corridor; therefore it receives the lowest ladder values. | 0.030, 0.050, 0.075, 0.105 | 0.008, 0.015, 0.025, 0.038 |

The imported-case values are direct cumulative judgments. The local-transmission values are also direct judgments rather than imported risk multiplied by a falsely precise conditional rate. This allows differences in population movement, surveillance, and likely containment while ensuring `local_transmission ≤ imported_case` everywhere.

## `ANY_NEIGHBOUR`: dependence assumption and hand calculation

Country risks are not independent: the same DRC epidemic trajectory, regional mobility changes, and shared reporting environment can raise or lower several together. Pure independence would overstate diversification. I therefore use a transparent positive-dependence adjustment that lies between complete co-movement and independence:

`P_ind = 1 − product_i(1 − p_i)`

`P_ANY = p_max + 0.75 × (P_ind − p_max)`

Here `p_max` is the largest country probability at that event/horizon. The 0.75 is an explicit judgment call: retain three quarters of the independence diversification above the largest risk, while assigning one quarter to common regional dependence. Because `p_max ≤ P_ind ≤ sum(p_i)`, this convex combination necessarily satisfies the required bounds.

All products below are hand calculations. Complements are ordered Uganda, Rwanda, Burundi, Tanzania, South Sudan, Zambia, Republic of the Congo, Central African Republic, Angola.

### Imported case

- +1: complement product `0.870×0.900×0.920×0.935×0.945×0.955×0.960×0.965×0.970 = 0.546219`; hence `P_ind = 0.453781`. With `p_max = 0.130`, `P_ANY = 0.130 + 0.75×(0.453781−0.130) = 0.372836 → 0.373`.
- +2: `0.770×0.820×0.860×0.885×0.905×0.920×0.930×0.940×0.950 = 0.331827`; `P_ind = 0.668173`; `0.230 + 0.75×(0.668173−0.230) = 0.558630 → 0.559`.
- +3: `0.660×0.740×0.790×0.830×0.860×0.880×0.890×0.910×0.925 = 0.181566`; `P_ind = 0.818434`; `0.340 + 0.75×(0.818434−0.340) = 0.698826 → 0.699`.
- +4: `0.560×0.660×0.720×0.775×0.810×0.840×0.850×0.875×0.895 = 0.093407`; `P_ind = 0.906593`; `0.440 + 0.75×(0.906593−0.440) = 0.789945 → 0.790`.

### Local transmission

- +1: `0.955×0.970×0.975×0.980×0.985×0.988×0.988×0.990×0.992 = 0.835801`; `P_ind = 0.164199`; `0.045 + 0.75×(0.164199−0.045) = 0.134399 → 0.134`.
- +2: `0.910×0.935×0.950×0.960×0.970×0.975×0.978×0.980×0.985 = 0.692828`; `P_ind = 0.307172`; `0.090 + 0.75×(0.307172−0.090) = 0.252879 → 0.253`.
- +3: `0.855×0.895×0.920×0.935×0.950×0.960×0.965×0.970×0.975 = 0.547865`; `P_ind = 0.452135`; `0.145 + 0.75×(0.452135−0.145) = 0.375351 → 0.375`.
- +4: `0.795×0.850×0.885×0.905×0.925×0.940×0.948×0.955×0.962 = 0.409888`; `P_ind = 0.590112`; `0.205 + 0.75×(0.590112−0.205) = 0.493834 → 0.494`.

For an explicit bound check, the country-probability sums by +1 through +4 are 0.580, 1.020, 1.515, 2.015 for imported case and 0.177, 0.357, 0.575, 0.835 for local transmission. The corresponding maxima are 0.130, 0.230, 0.340, 0.440 and 0.045, 0.090, 0.145, 0.205. Each reported aggregate lies between its maximum and `min(1, sum)`.

## Leading indicators to watch

- Whether DRC's confirmed-case additions continue to decelerate, stabilize, or re-accelerate after the 2026-09-26 anchor.
- Any repository update localizing active DRC transmission toward a particular border or providing a last-case date near that border.
- A new officially confirmed case in Uganda, especially given its documented importation and local-transmission precedent, or a new case in Rwanda or Burundi.
- Updated Uganda surveillance after the stale 2026-07-28 endpoint.
- Comparable evidence on cross-border flows, displacement, points-of-entry performance, target-country preparedness, or WHO's current regional-risk assessment.
- Reporting delays or retrospective revisions in the DRC cumulative series.

## Key uncertainties and self-check

The forecast is dominated by missing subnational geography and target-country surveillance data. National confirmed counts measure observed reports, not all infections, and both reporting delays and differential detection affect the event being forecast. Uganda's precedent is informative but more than two months old at the forecast date. The absence of a repository WHO risk assessment, measured corridor flows, and comparable border-control/preparedness data prevents quantitative adjustment for those requested factors.

Manual self-check: the CSV has the exact requested header and 80 data rows: nine neighbours × two events × four horizons = 72, plus eight aggregate rows. Every probability is between 0 and 1 and shown to three decimal places. Each neighbour/event sequence is non-decreasing across +1 to +4. Every local-transmission probability is no larger than the paired imported-case probability. The aggregate bounds are demonstrated above. DRC appears only as `source_countries`, never as `neighbour_country`.
