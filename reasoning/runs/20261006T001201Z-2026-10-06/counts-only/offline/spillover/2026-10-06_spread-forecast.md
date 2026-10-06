# BDBV cross-border spillover forecast — 2026-10-06

## Scope, definitions, and dates

This is a non-actionable, population-level forecast for officially confirmed Bundibugyo virus (BDBV) events in the nine land neighbours of the Democratic Republic of the Congo (DRC). DRC is the sole source country and is not a forecast target. `imported_case` means at least one new officially confirmed BDBV case of any origin reported after the information cutoff and by the horizon. `local_transmission` means at least one officially confirmed case acquired within the target country, with at least one onward generation beyond an imported case, reported in the same window. Both probabilities are cumulative from the information cutoff, including in countries with earlier cases.

The forecast date is **2026-10-06**. The shared information cutoff is **2026-10-06T14:39:38Z**. The latest DRC-series date on or before that cutoff with either cumulative confirmed cases or cumulative confirmed deaths is **2026-10-02**, so the anchor date is 2026-10-02. The anchor values are **8,442 cumulative confirmed cases** and **4,080 cumulative confirmed deaths**.

The first four Sundays strictly after the forecast date and the hand-counted offsets from the anchor are:

| Horizon | Horizon date | Days from anchor |
|---|---|---:|
| +1 | 2026-10-11 | 9 |
| +2 | 2026-10-18 | 16 |
| +3 | 2026-10-25 | 23 |
| +4 | 2026-11-01 | 30 |

## Repository evidence read

- `data/processed/DRC_numerical_data_daily.csv` was read through its latest row, 2026-10-02, which reports 8,442 cumulative confirmed cases and 4,080 cumulative confirmed deaths. The preceding comparable rows are 2026-09-25 (7,989 cases; 3,852 deaths) and 2026-09-18 (7,614 cases; 3,676 deaths). By hand, the latest seven-day additions are 8,442 − 7,989 = **453 confirmed cases** and 4,080 − 3,852 = **228 confirmed deaths**; the preceding seven-day additions are 7,989 − 7,614 = **375 cases** and 3,852 − 3,676 = **176 deaths**. The latest week therefore reaccelerated relative to the preceding week.
- `data/processed/DRC_numerical_data_daily_metadata.json` was read and identifies 2026-10-02 as the latest date with latest values 8,442 confirmed cases and 4,080 confirmed deaths, and identifies the combined processed CSV used here.
- `data/processed/uganda/numerical_data_uganda_cases.csv` was read through its 2026-07-28 endpoint. Its cumulative total reaches 20 on 2026-06-21 and has no further listed new cases through the endpoint.
- `data/processed/uganda/numerical_data_uganda_numerical_values.csv` was read. Its latest listed snapshot, 2026-07-28, reports 20 cumulative confirmed cases, including **15 imported cases and 5 local cases**. This is same-outbreak precedent, not a new post-cutoff event.
- `data/processed/uganda/numerical_data_uganda_metadata.json` was read and corroborates the 2026-07-28 endpoint and cumulative total of 20.
- The prior exact-setting reasoning file `reasoning/2026-09-29_spread-forecast.md` and mounted prior CSV `prior_forecasts/spread/2026-09-29.csv` were read. No newer neighbour-specific surveillance file is present in the repository.

No repository source provides subnational DRC case locations, a date of the last case near any particular border, measured cross-border traffic or displacement, country-specific point-of-entry performance, comparable preparedness measures, or a current WHO regional-risk rating. Those drivers are therefore qualitative only; I do not invent country-specific measurements. National DRC growth and the Uganda precedent set the overall level, while general population-level geographic and mobility knowledge supplies the relative ordering.

## Neighbour set

The required DRC land-border neighbours are **Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia**. DRC never appears as a `neighbour_country` row. Countries with only isolated imported or medevac cases and no DRC land border are outside scope.

## Prior forecast comparison and update

The prior forecast was issued on 2026-09-29 with a 2026-09-26 anchor. The repository does not contain neighbour surveillance after that issue time: the Uganda series still ends on 2026-07-28. Thus I cannot determine from repository data whether a neighbour reported a case after the prior issue and cannot score the prior forecast as a hit or miss; this is missing outcome data, not evidence of zero cases.

The current anchor incorporates the DRC update through 2026-10-02, and the latest weekly increase (453 cases) is larger than the preceding weekly increase (375 cases). I raised the prior country ladders modestly and extended the horizons to 2026-11-01. Uganda remains highest because the repository directly documents 15 imported and 5 local cases in this outbreak; its old last-observation date is a counterweight, not current reassurance. Rwanda and Burundi remain next because of direct eastern-border connectivity; all other rankings are lower-confidence because no border-localized DRC data are available.

## Country driver assessment and probability assignment

These are structured expert judgments rather than outputs of a fitted model. The judgment sequence was:

1. Use the sustained and most recently reaccelerating national DRC series to set a material regional baseline.
2. Increase risk for direct, highly connected eastern corridors and for the country with observed same-outbreak importation and onward transmission (Uganda).
3. Apply qualitative counterweights for distance or less direct connectivity, likely points-of-entry controls, surveillance, and preparedness. Because the repository has no comparable measures, these are not separate numerical inputs.
4. Assign cumulative values by horizon, keeping each sequence non-decreasing and keeping local transmission below imported-case risk. The local-transmission values are direct lower judgments, not a multiplication by a falsely precise conditional rate.

The following table is the complete country-level calculation trail. In each cell, values are in +1, +2, +3, +4 order and are copied into the corresponding CSV rows.

| Neighbour | Population-level drivers and judgment call | `imported_case` | `local_transmission` |
|---|---|---|---|
| Uganda | Highest: direct DRC border and established regional movement, plus the repository's 15 imported and 5 local cases in this outbreak. The zero listed additions after 2026-06-21 through the stale 2026-07-28 endpoint moderates near-term confidence. | 0.145, 0.255, 0.370, 0.475 | 0.050, 0.100, 0.160, 0.225 |
| Rwanda | High: short, highly connected eastern DRC border and routine trade/mobility. Surveillance and border controls are qualitative counterweights, but no current performance data are available. | 0.110, 0.195, 0.285, 0.370 | 0.034, 0.072, 0.115, 0.165 |
| Burundi | High-moderate: direct eastern border, Lake Tanganyika links, and population movement. No repository evidence localizes current DRC transmission toward this border or measures controls. | 0.090, 0.155, 0.230, 0.300 | 0.028, 0.058, 0.092, 0.130 |
| Tanzania | Moderate: direct border and lake/transport links permit movement, with formal surveillance and border controls treated as qualitative counterweights. No DRC-border signal is available. | 0.072, 0.125, 0.185, 0.245 | 0.022, 0.045, 0.072, 0.105 |
| South Sudan | Moderate: northeastern border porosity and displacement/humanitarian movement can elevate exposure and complicate observation. No localized DRC evidence supports a higher tier. | 0.060, 0.105, 0.155, 0.210 | 0.017, 0.034, 0.056, 0.082 |
| Zambia | Moderate-low: southern mining and trade corridors provide connectivity, but no repository evidence places transmission near this border. | 0.050, 0.090, 0.135, 0.180 | 0.014, 0.028, 0.045, 0.068 |
| Republic of the Congo | Moderate-low: river and urban movement across the western border are plausible, but no subnational DRC signal points west. | 0.045, 0.080, 0.120, 0.160 | 0.013, 0.025, 0.040, 0.058 |
| Central African Republic | Lower: border porosity and displacement matter, offset by a less directly connected interface and no localized DRC signal. Surveillance limitations add uncertainty in both directions. | 0.040, 0.068, 0.100, 0.140 | 0.011, 0.022, 0.034, 0.050 |
| Angola | Lower: western/southwestern trade links permit exposure, but there is no repository evidence pointing to this corridor. | 0.034, 0.058, 0.085, 0.118 | 0.009, 0.017, 0.028, 0.042 |

The modest increase from the prior ladder is a judgment call resting on the 453-versus-375 latest/preceding weekly case additions and the longer four-Sunday window. The absence of subnational, movement, control, and WHO-risk data prevents a stronger country-specific adjustment.

## `ANY_NEIGHBOUR`: dependence assumption and hand calculation

The countries share common drivers: DRC epidemic intensity, regional mobility, border policy, and reporting conditions. I therefore do not assume independence. Let `S` be the hand-summed nine-country probabilities for a given event and horizon, and let `M` be the largest country probability. I use the positive-dependence shrinkage

`P_ANY = M + 0.40 × (min(1, S) − M)`.

This treats 40% of the gap above the largest risk as exposure-specific diversification and 60% as common regional movement. It is an explicit transparent judgment, not a fitted correlation estimate. It always lies between `M` and `min(1,S)`, so it satisfies the required lower and upper bounds. The hand sums, maxima, and calculations are:

### Imported case

- +1: `S = 0.145+0.110+0.090+0.072+0.060+0.050+0.045+0.040+0.034 = 0.646`; `M = 0.145`; `P_ANY = 0.145 + 0.40×(0.646−0.145) = 0.3454 → 0.345`.
- +2: `S = 0.255+0.195+0.155+0.125+0.105+0.090+0.080+0.068+0.058 = 1.131`; `M = 0.255`; `P_ANY = 0.255 + 0.40×(1−0.255) = 0.5530 → 0.553`.
- +3: `S = 0.370+0.285+0.230+0.185+0.155+0.135+0.120+0.100+0.085 = 1.665`; `M = 0.370`; `P_ANY = 0.370 + 0.40×(1−0.370) = 0.6220 → 0.622`.
- +4: `S = 0.475+0.370+0.300+0.245+0.210+0.180+0.160+0.140+0.118 = 2.198`; `M = 0.475`; `P_ANY = 0.475 + 0.40×(1−0.475) = 0.6850 → 0.685`.

### Local transmission

- +1: `S = 0.050+0.034+0.028+0.022+0.017+0.014+0.013+0.011+0.009 = 0.198`; `M = 0.050`; `P_ANY = 0.050 + 0.40×(0.198−0.050) = 0.1092 → 0.109`.
- +2: `S = 0.100+0.072+0.058+0.045+0.034+0.028+0.025+0.022+0.017 = 0.401`; `M = 0.100`; `P_ANY = 0.100 + 0.40×(0.401−0.100) = 0.2204 → 0.220`.
- +3: `S = 0.160+0.115+0.092+0.072+0.056+0.045+0.040+0.034+0.028 = 0.642`; `M = 0.160`; `P_ANY = 0.160 + 0.40×(0.642−0.160) = 0.3528 → 0.353`.
- +4: `S = 0.225+0.165+0.130+0.105+0.082+0.068+0.058+0.050+0.042 = 0.925`; `M = 0.225`; `P_ANY = 0.225 + 0.40×(0.925−0.225) = 0.5050 → 0.505`.

The aggregate series are non-decreasing. The aggregate values are between their listed maxima and union upper bounds: imported maxima are 0.145, 0.255, 0.370, 0.475 and local maxima are 0.050, 0.100, 0.160, 0.225. The corresponding sums are listed above.

## Leading indicators to watch

- Whether DRC's weekly confirmed-case additions continue to reaccelerate, stabilize, or decelerate after 2026-10-02.
- Any update localizing active DRC transmission toward a particular border or giving a last-case date near a border.
- A newly confirmed case in Uganda, Rwanda, or Burundi, with special attention to Uganda because of its documented importation and local-transmission precedent.
- A current Uganda update after the stale 2026-07-28 endpoint.
- Comparable repository evidence on cross-border flows, displacement, points-of-entry performance, preparedness, and WHO regional risk.
- Reporting delays, retrospective revisions, or missing rows in the DRC cumulative series.

## Key uncertainties and manual self-check

The forecast is dominated by missing subnational geography and target-country surveillance data. National confirmed counts measure reported cases rather than all infections, and reporting delay and detection differences affect the event being forecast. Uganda's precedent is informative but old at this forecast date. The lack of repository evidence on current WHO risk, corridor volumes, border controls, and preparedness prevents quantitative adjustment for those factors.

The CSV uses the exact requested header and has 80 data rows: 9 neighbours × 2 events × 4 horizons = 72, plus 8 `ANY_NEIGHBOUR` rows. Every probability is between 0 and 1 and is formatted to three decimal places. The country ladders in the table are non-decreasing; each local-transmission value is no larger than its paired imported-case value; the aggregate calculations show the required bounds. `source_countries` is always `DRC`, and DRC is never a `neighbour_country`.
