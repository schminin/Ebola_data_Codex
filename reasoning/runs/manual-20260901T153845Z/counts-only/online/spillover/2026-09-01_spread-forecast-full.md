# BDBV cross-border spillover forecast

## Scope and run metadata

This is a population-level forecast of the probability that an officially confirmed BDBV event is observed in a neighbouring country by each weekly horizon. It covers spillover from the affected source countries only; DRC and Uganda are not forecast-target rows. The run used the frozen online/counts-only setting: forecast date `2026-09-01`, shared issue time `2026-09-01T16:01:42Z`, frozen source commit `db1d6c81512cfb49f3f95bc5558c64430c33bd41`, task `spillover`.

Source countries: `DRC;Uganda`.

The derived neighbour set is: Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya. This is the supplied union of the DRC and Uganda land-border neighbours, less the two affected countries. Countries with only isolated imported or medevac cases and no land-border adjacency, such as France and Germany, are excluded.

## Repository evidence and anchor

- DRC: [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv) and its metadata [`data/processed/DRC_numerical_data_daily_metadata.json`](../data/processed/DRC_numerical_data_daily_metadata.json). The newest row is 2026-08-30: 6,100 cumulative confirmed cases, 2,950 cumulative confirmed deaths, 1,383 cumulative recovered cases, and 814 suspected cases in isolation. The series increased from 3,802 confirmed cases on 2026-08-02 to 6,100 on 2026-08-30; these are reported cumulative values and may include reporting/backlog effects.
- Uganda: [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv), [`data/processed/uganda/numerical_data_uganda_numerical_values.csv`](../data/processed/uganda/numerical_data_uganda_numerical_values.csv), and [`data/processed/uganda/numerical_data_uganda_metadata.json`](../data/processed/uganda/numerical_data_uganda_metadata.json). The newest available dashboard snapshot is 2026-07-28, with 20 cumulative confirmed cases and 2 cumulative deaths; the daily case series has no new confirmed case after 2026-06-21. This is a surveillance lag, not evidence that Uganda is current through the forecast date.
- The newest reliable affected-country date available in the repository is the DRC row dated 2026-08-30, so `anchor_date=2026-08-30`. Uganda's older endpoint is retained as an explicit uncertainty.
- The prior solution [`prior_forecasts/spread/2026-08-25_full.csv`](../prior_forecasts/spread/2026-08-25_full.csv) was used only as a calibration comparison. No prior reasoning markdown matching the requested filename convention was present.

Weekly reporting horizons are the next four Sundays on or after the forecast date: +1 = 2026-09-06, +2 = 2026-09-13, +3 = 2026-09-20, and +4 = 2026-09-27. Their `days_from_anchor` values are 7, 14, 21, and 28.

## Public-health context sources

The following sources were used only for high-level epidemiological and preparedness context, not for replacing the repository's current outbreak figures:

- WHO Disease Outbreak News, 14 August 2026, [BDBV in DRC](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON616). WHO assessed DRC risk as very high and neighbouring-country risk as high; it specifically identified Uganda, the Central African Republic, and South Sudan as particular importation concerns because of proximity, mobility, and connectivity, with additional displacement, insecurity, and health-system-capacity concerns for CAR and South Sudan.
- WHO Rapid Risk Assessment v4, 20 August 2026, [BDBV in DRC](https://www.who.int/publications/m/item/who-rapid-risk-assessment-ebola-disease-caused-by-bundibugyo-virus--democratic-republic-of-the-congo-v4). This was used for the high-level regional-risk framing and the description of continued geographic extension and regional spread risk.
- WHO Rapid Risk Assessment v3, 6 June 2026, [countries adjoining DRC and Uganda](https://cdn.who.int/media/docs/default-source/_sage-2026/who-rapid-risk-assessment-ebola-bundibugyo-virus-disease--democratic-republic-of-the-congo--uganda--and-countries-with-land-borders-adjoining-countries-with-documented-bdbv-detection-v3.pdf). This was used for the high-level findings that adjoining-country risk was high, that mobility included cross-border trade, mining, displacement and informal crossings, that Uganda had documented importation-linked transmission, and that neighbouring countries had strengthened surveillance and point-of-entry readiness with variable implementation.
- WHO Disease Outbreak News, 17 July 2026, [BDBV in DRC and Uganda](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON613). This provided high-level context on Uganda's reported period without new cases and the continuing DRC-to-Uganda epidemiological link; the numeric current series used for this run remains the repository series above.

## Forecast method

I used a transparent expert-calibrated rare-event hazard prior, not a mechanistic transmission model. The starting frame was WHO's high regional risk for countries sharing a land border with an affected country. The relative country scores then increased with directness/proximity to the active eastern-DRC corridor, documented DRC-to-Uganda importation precedent, likely cross-border mobility and displacement corridors, and lower response capacity; they were tempered by distance from the active eastern areas, the available period without new Uganda cases, and high-level surveillance/point-of-entry preparedness. Where the repository did not provide subnational case geography, country-to-country traffic volumes, or comparable border-control measurements, the relative ranking is an explicitly labelled structural prior rather than an observed country-specific rate.

The probabilities are for an *observed confirmed* event. Thus, a country with high underlying exposure but weaker detection can have a lower observed-case probability than its infection risk; conversely, stronger surveillance can raise the chance that an importation is detected. The imported-case values are cumulative by horizon. Local-transmission values are also cumulative and represent establishment of at least one onward generation after an imported case; they are constrained below the corresponding imported-case value.

## Per-neighbour assessment and assigned probabilities

Values in each sequence are +1, +2, +3, +4 respectively. These are probabilities, not expected counts.

| Neighbour | Imported case | Local transmission | Driver assessment |
|---|---:|---:|---|
| South Sudan | 0.18, 0.28, 0.38, 0.47 | 0.06, 0.10, 0.15, 0.20 | Highest structural risk: close to the Ituri/DRC source corridor, direct regional connectivity, and WHO's particular-concern designation; displacement, insecurity and capacity constraints raise onward-spread risk, while under-detection tempers the observed-event estimate. |
| Central African Republic | 0.15, 0.24, 0.33, 0.41 | 0.04, 0.08, 0.12, 0.16 | WHO's particular-concern designation and direct DRC adjacency support a high score; humanitarian mobility and weaker capacity increase persistence risk, but the country is less directly connected to the eastern epicentre than South Sudan and Rwanda. |
| Rwanda | 0.13, 0.22, 0.31, 0.39 | 0.04, 0.08, 0.12, 0.16 | Direct adjacency to the North Kivu corridor and substantial cross-border movement support high importation risk. Preparedness and border surveillance are counterweights, so the score is below South Sudan/CAR despite stronger detection potential. |
| Republic of the Congo | 0.11, 0.19, 0.27, 0.35 | 0.03, 0.06, 0.10, 0.14 | Direct DRC border and regional trade connectivity support non-trivial risk, but the supplied evidence does not place it on the most connected eastern-DRC corridor; the lower score is therefore partly a structural distance/connectivity prior. |
| Tanzania | 0.10, 0.17, 0.25, 0.32 | 0.03, 0.06, 0.09, 0.13 | Uganda/DRC regional movement and a direct Uganda border support importation potential. Distance from the active eastern-DRC focus and preparedness measures temper the estimate. |
| Burundi | 0.09, 0.16, 0.23, 0.30 | 0.03, 0.06, 0.09, 0.12 | Direct South Kivu-area adjacency and regional movement support risk; lower score than Rwanda reflects less direct linkage in the available evidence plus preparedness/detection counterweights. |
| Kenya | 0.08, 0.14, 0.20, 0.27 | 0.02, 0.04, 0.07, 0.10 | Important Uganda-linked travel and trade connectivity, but no direct DRC land-border source route and no recent Uganda growth in the available series. Preparedness and point-of-entry measures temper local-transmission risk. |
| Zambia | 0.06, 0.11, 0.16, 0.21 | 0.02, 0.04, 0.06, 0.08 | DRC adjacency creates a route, but the southern position is farther from the active eastern corridor; the score is a lower structural connectivity prior. |
| Angola | 0.04, 0.08, 0.12, 0.16 | 0.01, 0.02, 0.04, 0.06 | DRC adjacency gives a non-zero route, but geographic distance from the active eastern focus and no cited importation precedent in the evidence used here support the lowest estimate. |

These assignments are intentionally interior and differentiated, but uncertainty is wide. They should be interpreted as probabilities of detection/reporting under the current surveillance regime, not as precise infection probabilities.

## ANY_NEIGHBOUR aggregate

For each event and horizon I used the requested approximate-independence calculation on the nine country probabilities:

`P(ANY) = 1 - product_i(1 - p_i)`.

The resulting aggregate rows are:

| Event | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|
| imported_case | 0.63 | 0.83 | 0.93 | 0.97 |
| local_transmission | 0.25 | 0.43 | 0.59 | 0.71 |

This independence assumption is only an approximation: a regional surge, shared corridors, or simultaneous changes in border surveillance would positively correlate country risks. The aggregate therefore should not be read as a fully calibrated regional posterior.

## Leading indicators to watch

- New confirmed DRC reports and geographic expansion toward border-connected areas, especially changes involving the eastern corridors highlighted by WHO.
- Any alert, imported case, or contact linkage in South Sudan, CAR, Rwanda, Burundi, Tanzania, Kenya, or the other listed neighbours.
- Uganda updates after 2026-07-28, including whether the quiet period persists or the surveillance backlog changes.
- Point-of-entry alerts, cross-border travel-linked investigations, displacement/refugee movements, and changes in implementation of neighbouring-country surveillance and readiness measures.
- Delays between symptom/alert investigation, confirmation, and public reporting, because the target event is an officially observed case.

## Key uncertainties

1. Uganda's repository snapshot is 33 days older than the DRC anchor (and 35 days before the forecast date); this is the largest data-timeliness uncertainty.
2. The DRC input is national cumulative surveillance data and does not provide a current subnational line list in the files used here, so proximity to individual borders cannot be estimated directly.
3. Reported cumulative increments can reflect delayed reporting, backlog clearance, or improved detection as well as recent acquisition; the forecast uses the trend as a pressure signal, not as a direct incidence estimate.
4. Country-specific mobility, border porosity, preparedness, and reporting completeness are not quantitatively measured in the repository. Their relative effects outside the WHO-highlighted countries are structural priors.
5. The aggregate assumes approximate independence even though correlated regional conditions are plausible; this is required for the requested simple aggregate and is a major source of uncertainty.

Model/generation script: [`tmp/generate_spillover_forecast.py`](../tmp/generate_spillover_forecast.py). Output: [`forecasts/spread/2026-09-01_full.csv`](../forecasts/spread/2026-09-01_full.csv).
