# BDBV cross-border spillover forecast — 27 July 2026

## Scope and frame

This is a forecast of detection in countries neighbouring the two **currently affected source countries**, Democratic Republic of the Congo (DRC) and Uganda. It is not a forecast for the sources; neither DRC nor Uganda is a target row.

The land-neighbour union, excluding the two sources, is: Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya. France and Germany (medevac/importation examples in the task specification) are excluded: neither has a land border with either source. The set is a static-geography input permitted by the task.

`forecast_date` is 2026-07-27. The anchor is **2026-07-25**, the latest reliable affected-country observation: DRC reported 3,200 cumulative confirmed cases and 1,405 cumulative confirmed deaths on that date. Uganda's latest dashboard-derived data are 2026-07-21 (20 cumulative confirmed cases, 2 deaths, 15 imported cases, 5 local cases, zero active contacts under follow-up); its last new confirmed case was 2026-06-21. Thus, Uganda is 34 days past its last recorded case at the common anchor and 36 days past it at issue date, but remains a source because the task defines it as currently affected.

The available qualitative situation-report references include a 25 July DRC report (Saturday); `data/context-summaries/` is absent in this frozen repository, so no additional week-ending convention could be read there. Following the task's specified Sunday reporting week-end, the next four Sundays on or after 27 July are 2, 9, 16, and 23 August. They are 8, 15, 22, and 29 days from the anchor, respectively.

## Evidence read

* `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`: latest DRC observation on 25 July is 3,200 confirmed cases, 1,405 deaths, 571 recoveries, 340 suspected cases, 773 suspected cases in isolation, and 12,010 under investigation. The preceding 18 July observation was 2,344 confirmed cases and 930 deaths. This is an increase of **856 confirmed cases and 475 deaths in seven days**, supporting high and increasing export pressure.
* `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`: latest Uganda snapshot (21 July) shows 20 confirmed cases, 2 deaths, 15 imported and 5 local cases, 0 active contacts, 831 contacts ever listed and 821 completing follow-up; the case series last added one case on 21 June. This is realized importation precedent, coupled with evidence of no recently recorded Ugandan transmission.
* `data/npi-summaries/npi_summary.json`: DRC expanded traveller screening/points of entry and control across Ituri, North Kivu, and Tshopo by 25 July; it also had cross-border surveillance, treatment/isolation, and 16 diagnostic units in Ituri/North Kivu by 19 July. Uganda had cross-border cluster investigation, 21-day follow-up, high-risk-border surveillance, entry/exit screening at official and unofficial crossings, border patrols, and transport restrictions into July. Rwanda is specifically recorded as having applied travel restrictions to people recently in DRC, Uganda, or South Sudan. These measures reduce, but do not eliminate, risk.
* `data/pharma-summaries/pharma_summary.json`: DRC had 22 operational treatment/care facilities and about 841 beds by 19 July, including capacity in Ituri and North Kivu; shortages of essential medicines were also reported. The response therefore gives countervailing containment capacity but does not support assuming rapid control.
* `data/{context,spread}-summaries/`, `data/web_research/`, and a prior `reasoning/2026-07-27_spread-forecast.md` were not present in the frozen workspace. No claims from those unavailable sources were used.

## Probability approach and assessments

`imported_case` is a laboratory-confirmed BDBV case detected by the stated cumulative horizon. `local_transmission` requires at least one onward generation and is therefore constrained not to exceed importation.

The numerical source data establish the large, accelerating DRC hazard; the Uganda series establishes prior cross-border importations and apparently waning Ugandan source pressure. The repository supplies no comparable country-specific movement, preparedness, active-transmission location, or WHO regional-risk data for the nine target countries. The relative ordering below is consequently a **structural prior**, based only on the target's direct adjacency to the source union and its relative connection to the eastern active DRC/Uganda theatre versus more remote DRC borders. It must not be read as evidence that a particular country has (or lacks) a specific corridor, control, or preparedness capability.

| Neighbour | Driver assessment (structural prior unless noted) | Imported case, +1/+2/+3/+4 | Local transmission, +1/+2/+3/+4 |
|---|---|---|---|
| South Sudan | Highest direct northern/eastern-border exposure class; no target-country control evidence available. | 0.09/0.14/0.18/0.22 | 0.03/0.05/0.07/0.09 |
| Rwanda | Direct exposure class to the eastern source area; recorded Rwanda travel restrictions are a countervailing observation. | 0.07/0.11/0.15/0.18 | 0.02/0.04/0.05/0.07 |
| Burundi | Direct eastern-border exposure class; no country-specific control evidence in the frozen data. | 0.06/0.09/0.12/0.15 | 0.02/0.03/0.04/0.06 |
| Tanzania | Direct exposure class to source-country borders but less proximal than the top three (structural ranking). | 0.05/0.08/0.11/0.14 | 0.02/0.03/0.04/0.05 |
| Kenya | Uganda-adjacent secondary exposure class; realized Uganda importations lift it above remote DRC-border countries, but Uganda's last case was 21 June and controls were substantial. | 0.04/0.06/0.08/0.10 | 0.01/0.02/0.03/0.04 |
| Zambia | DRC-adjacent but remote-from-eastern-active-theatre structural class. | 0.03/0.05/0.07/0.09 | 0.01/0.02/0.02/0.03 |
| Central African Republic | DRC-adjacent but remote-from-eastern-active-theatre structural class. | 0.03/0.04/0.06/0.08 | 0.01/0.02/0.03/0.04 |
| Republic of the Congo | Remote DRC-border structural class. | 0.02/0.03/0.04/0.05 | 0.01/0.01/0.02/0.02 |
| Angola | Remote DRC-border structural class; kept interior rather than zero because an unobserved route remains possible. | 0.02/0.03/0.04/0.05 | 0.01/0.01/0.01/0.02 |

The precise values are an elicited judgement, not an attack-rate extrapolation: the data do not identify denominators or country-specific cross-border flows. They rise cumulatively with time, give local establishment a smaller conditional opportunity than initial detection, and preserve the strong evidence of DRC expansion while discounting it for the containment measures above.

## Aggregate calculation — hand arithmetic

For each event and horizon, I used the requested approximate-independence calculation, `P(any) = 1 - product_i(1-p_i)`, over the nine countries. This is an aggregation device only: regional acceleration and common corridors make the events positively correlated, so the independence assumption is a material uncertainty.

Imported case products (countries in the table order) were calculated by hand:

* +1: `1 - (.91×.93×.94×.95×.96×.97×.97×.98×.98) = 1 - .6556 = .3444 → 0.34` (sum of country probabilities = 0.41).
* +2: `1 - (.86×.89×.91×.92×.94×.95×.96×.97×.97) = 1 - .5169 = .4831 → 0.48` (sum = 0.62).
* +3: `1 - (.82×.85×.88×.89×.92×.93×.94×.96×.96) = 1 - .4046 = .5954 → 0.60` (sum = 0.84).
* +4: `1 - (.78×.82×.85×.86×.90×.91×.92×.95×.95) = 1 - .3179 = .6821 → 0.68` (sum = 1.05).

Local-transmission products were likewise:

* +1: `1 - (.97×.98×.98×.98×.99×.99×.99×.99×.99) = 1 - .8682 = .1318 → 0.13` (sum = 0.14).
* +2: `1 - (.95×.96×.97×.97×.98×.98×.98×.99×.99) = 1 - .7916 = .2084 → 0.21` (sum = 0.23).
* +3: `1 - (.93×.95×.96×.96×.97×.98×.97×.98×.99) = 1 - .7284 = .2716 → 0.27` (sum = 0.31).
* +4: `1 - (.91×.93×.94×.95×.96×.97×.96×.98×.98) = 1 - .6488 = .3512 → 0.35` (sum = 0.42).

The rounded aggregates remain at least the largest individual probability and no greater than the corresponding sum.

## Leading indicators and uncertainty

Watch: (1) DRC weekly confirmed-case growth and whether activity remains/extends in Ituri, North Kivu, or Tshopo; (2) Uganda new confirmed cases, active contacts, and the imported/local split; (3) target-country laboratory-confirmed alerts and border screening referral data; and (4) documented changes in traveller controls, border routes, contact follow-up, and treatment/diagnostic capacity. The chief uncertainty is the absence of current target-country-specific mobility, preparedness, cross-border surveillance, and WHO regional-risk evidence in this offline snapshot, compounded by reporting lags and correlated regional risk.

## Self-check

The CSV has 80 data rows: 8 rows for each of 9 neighbours plus 8 `ANY_NEIGHBOUR` rows. Header fields match the requested schema. All values are in [0,1] and two-decimal probabilities; each country/event series is non-decreasing; every local-transmission probability is no larger than its imported-case probability; and the aggregate checks are shown above.
