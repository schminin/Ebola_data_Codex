# BDBV cross-border spillover forecast

## Scope and frozen run

This is a non-actionable, population-level forecast of the cumulative probability that an officially confirmed Bundibugyo virus disease (BDBV) event is observed in a land neighbour of the Democratic Republic of the Congo (DRC). `imported_case` means at least one new confirmed case reported in the country after the information cutoff and by the horizon, regardless of where it was acquired. `local_transmission` means at least one confirmed case acquired within the country, requiring an onward generation beyond an imported case.

- Forecast date: **2026-09-29**.
- Shared issue time and information cutoff: **2026-09-29T08:48:40Z**.
- Source country: **DRC only**. DRC is not a target row.
- Neighbours: **Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, Zambia**.
- Output: [`forecasts/spread/2026-09-29_full.csv`](../forecasts/spread/2026-09-29_full.csv).
- Reproducibility code: [`reasoning/code/generate_spillover_forecast.py`](code/generate_spillover_forecast.py).

No operational biological or clinical material was used. The web evidence below is limited to high-level epidemiological risk, surveillance, mobility, and forecasting context.

## Repository evidence and anchor

The current-outbreak figures in the forecast come only from the repository:

- [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv) is the reference series. Its latest row on or before the cutoff is 2026-09-26: **8,067 cumulative confirmed cases** and **3,901 cumulative confirmed deaths**. The associated provenance is in [`data/processed/DRC_numerical_data_daily_metadata.json`](../data/processed/DRC_numerical_data_daily_metadata.json), which points to the INRB processed series and the DRC INSP sitrep source.
- The Uganda repository files [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv) and [`data/processed/uganda/numerical_data_uganda_numerical_values.csv`](../data/processed/uganda/numerical_data_uganda_numerical_values.csv) record 20 cumulative confirmed cases through 2026-07-28, with 15 imported and five local cases in the values snapshot. The latest new confirmed case in that series is 2026-06-21. This is used as realized importation/local-transmission precedent, not as a current case count at the forecast anchor.

The anchor is **2026-09-26** because it is the latest date on or before the cutoff with both cumulative confirmed cases and cumulative confirmed deaths reported. The anchor values are therefore `confirmed=8067` and `deaths=3901`.

The first four Sundays strictly after the forecast date are:

| Horizon | Horizon date | Days from anchor |
|---|---|---:|
| +1 | 2026-10-04 | 8 |
| +2 | 2026-10-11 | 15 |
| +3 | 2026-10-18 | 22 |
| +4 | 2026-10-25 | 29 |

## Public high-level context used

The following sources were read only for safe, population-level context; their current case/death figures were not substituted for the repository series.

1. WHO, *Disease Outbreak News 616*, **2026-08-28**, [Ebola disease caused by Bundibugyo virus – DRC](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON616). WHO assessed risk as high for countries sharing a DRC land border and identified Uganda, Central African Republic, and South Sudan as particular importation concerns because of proximity, mobility/connectivity, humanitarian needs, displacement, insecurity, and health-system capacity. It also described official-crossing screening and surveillance alongside continuing movement through informal routes.
2. WHO, *Rapid Risk Assessment v4*, **2026-08-20**, [Ebola disease caused by Bundibugyo virus – DRC](https://www.who.int/publications/m/item/who-rapid-risk-assessment-ebola-disease-caused-by-bundibugyo-virus--democratic-republic-of-the-congo-v4). It provides the high-level regional risk framing: very high in DRC, high in neighbouring countries, and lower beyond the region; it also records international importation precedent without sustained transmission outside DRC in the assessment period.
3. WHO, *Disease Outbreak News 617*, **2026-09-10**, [Ebola disease caused by Bundibugyo virus – DRC](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON617). It describes continuing DRC transmission, geographic expansion, persistent informal-crossing risk, and the countervailing role of cross-border surveillance and preparedness.
4. ECDC, *Estimation of the importation risk of Bundibugyo virus into the EU/EEA in June 2026*, assessment **2026-06-15**, [publication page](https://www.ecdc.europa.eu/en/publications-data/estimation-importation-risk-bundibugyo-virus-eueea-june-2026). This is used only as methodological context that importation risk depends on outbreak intensity, travel behaviour, and travel volume, and that short-horizon rare-event hazards can be expressed transparently. Its EU/EEA air-travel estimates are not transferred to DRC land neighbours.
5. ECDC, [Ebola disease outbreak in the DRC](https://www.ecdc.europa.eu/en/ebola-outbreak-democratic-republic-congo-and-uganda), page updated **2026-09-27** and accessed before the shared cutoff. Its high-level status summary reports Uganda as the affected land neighbour with completed outbreak status and does not identify a new affected DRC land neighbour. I did not use its case/death numbers; the Uganda and DRC numbers in this forecast remain repository-derived.

## Prior forecast comparison

The mounted prior was [`reasoning/2026-09-22_spread-forecast-full.md`](2026-09-22_spread-forecast-full.md), with [`prior_forecasts/spread/2026-09-22_full.csv`](../prior_forecasts/spread/2026-09-22_full.csv). It used `DRC;Uganda` as source countries and included Kenya, which is outside this task's prescribed DRC land-neighbour set, while excluding Uganda as a target. This run follows the requested DRC-only source framing and includes Uganda as a target.

The prior forecast was compared with evidence available through this cutoff. The repository Uganda series shows no additional case after 2026-06-21, and the public status context identifies no newly reported specified DRC land neighbour after the prior run. Thus there was no observed new target-country event to use for calibration. I retained Uganda's realized 2026 importation/local-transmission precedent as a risk driver, but its completed-outbreak surveillance is a counterweight; I did not mechanically copy the prior probabilities. The anchor moved from 2026-09-19 to 2026-09-26, and the pressure signal was recomputed from the two latest complete DRC seven-day increments.

## Forecast method

This is a transparent, expert-elicited cumulative rare-event hazard model implemented in the cited Python script. The common DRC pressure signal is computed from confirmed-case increments only:

```text
2026-09-12 -> 2026-09-19: 7672 - 7200 = 472
2026-09-19 -> 2026-09-26: 8067 - 7672 = 395
mean recent weekly increment = (472 + 395) / 2 = 433.5
pressure = clip(433.5 / 450, 0.75, 1.50) = 0.963333
```

The named judgment parameters are `BASE_WEEKLY_IMPORT_HAZARD=0.130`, `PRESSURE_REFERENCE_WEEKLY_CASES=450`, `PRESSURE_MIN=0.75`, and `PRESSURE_MAX=1.50` in the script. For neighbour `i`, with country weight `w_i`, local factor `f_i`, and horizon length `d` days:

```text
import_hazard_i = 0.130 * w_i * 0.963333
P(imported_case by d) = 1 - exp(-import_hazard_i * d / 7)
local_hazard_i = import_hazard_i * f_i
P(local_transmission by d) = 1 - exp(-local_hazard_i * d / 7)
```

The local factor is explicitly the ratio of local-event hazard to imported-case hazard, incorporating the possibility of an onward generation and its detection. Every factor is at most one, so local-transmission probability is at most imported-case probability at every horizon. Probabilities are calculated at full precision and rounded to three decimals only when written to CSV.

### Country driver parameters

The weights are structured expert priors, not measured movement volumes. They combine DRC-border proximity to the currently affected eastern/northeastern geography, cross-border mobility/trade/mining or displacement connectivity, the WHO concern designations, realized Uganda precedent, and countervailing border surveillance/preparedness. No border-level incidence, target-country line list, movement matrix, point-of-entry performance series, or reporting-completeness estimate was available in the repository.

| Neighbour | Import weight `w_i` | Local factor `f_i` | Driver assessment |
|---|---:|---:|---|
| Uganda | 1.05 | 0.24 | Highest importation prior: direct eastern DRC connectivity, WHO particular-concern designation, and realized 2026 precedent of 15 imported and five local cases in the repository. Completed outbreak status and surveillance/preparedness reduce the local factor. |
| South Sudan | 1.00 | 0.38 | WHO particular concern; proximity and connectivity to northeastern DRC, with displacement, insecurity, humanitarian need, and capacity constraints supporting both importation and onward spread. |
| Central African Republic | 0.82 | 0.34 | WHO particular concern, with humanitarian/displacement and capacity concerns. The lower weight than Uganda/South Sudan is a structural distance/connectivity prior because border-level current incidence is unavailable. |
| Rwanda | 0.80 | 0.30 | Direct border with active eastern DRC geography and substantial regional connectivity; preparedness and surveillance are countervailing factors, so the local factor is below the highest-risk humanitarian settings. |
| Burundi | 0.58 | 0.30 | Direct South Kivu-border route and regional mobility retain material risk; lower import weight reflects the absence of target-specific evidence placing current marginal transmission on this corridor. |
| Republic of the Congo | 0.52 | 0.26 | Long DRC border, but the repository cannot locate marginal current transmission on the western corridor; the lower weight is a structural distance/connectivity judgment. |
| Tanzania | 0.50 | 0.25 | Eastern/Lake Tanganyika and regional connections provide a route; greater distance from the reported eastern/northeastern DRC burden and lack of target-specific incidence data lower the prior. |
| Zambia | 0.34 | 0.22 | Direct southern DRC border retains a non-zero route, but it is structurally farther from the current reported eastern/northeastern concentration and no border-specific signal was available. |
| Angola | 0.25 | 0.20 | Direct border means risk is not zero, but the current geography and available public context provide the weakest direct corridor signal among these neighbours; controls and preparedness are not quantified. |

The most uncertain judgements are relative country connectivity, the location of marginal DRC transmission, and differences in detection/reporting. I have not inferred a zero probability from the absence of target-country data.

## CSV values generated by the method

The following sequences are in `+1,+2,+3,+4` order and reproduce the CSV after three-decimal rounding:

| Neighbour | `imported_case` | `local_transmission` |
|---|---|---|
| Uganda | 0.140, 0.246, 0.339, 0.420 | 0.035, 0.065, 0.094, 0.123 |
| South Sudan | 0.133, 0.235, 0.325, 0.405 | 0.053, 0.097, 0.139, 0.179 |
| Central African Republic | 0.111, 0.198, 0.276, 0.347 | 0.039, 0.072, 0.104, 0.135 |
| Rwanda | 0.108, 0.193, 0.270, 0.340 | 0.034, 0.062, 0.090, 0.117 |
| Burundi | 0.080, 0.144, 0.204, 0.260 | 0.025, 0.046, 0.066, 0.086 |
| Republic of the Congo | 0.072, 0.130, 0.185, 0.236 | 0.019, 0.036, 0.052, 0.068 |
| Tanzania | 0.069, 0.126, 0.179, 0.228 | 0.018, 0.033, 0.048, 0.063 |
| Zambia | 0.047, 0.087, 0.125, 0.162 | 0.011, 0.020, 0.029, 0.038 |
| Angola | 0.035, 0.065, 0.094, 0.122 | 0.007, 0.013, 0.019, 0.026 |

## `ANY_NEIGHBOUR` aggregate

For each event and horizon, the script computes the aggregate from the unrounded country probabilities using conditional residual independence:

```text
P(any neighbour) = 1 - product_i (1 - P_i)
```

This assumes that, after conditioning on the common DRC pressure signal, country-specific residual importation/reporting events are approximately independent. Shared regional surges and correlated surveillance changes could make events positively correlated, in which case this aggregate is more precise-looking than warranted and may differ from a fully correlated scenario. The aggregate values are:

| Event | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|
| imported_case | 0.568 | 0.792 | 0.900 | 0.952 |
| local_transmission | 0.217 | 0.368 | 0.490 | 0.588 |

The script checks the aggregate bounds after CSV rounding: it is at least the largest country probability and no greater than the sum of country probabilities (capped at one). It also checks 80 rows, the exact header, bounds, horizon monotonicity, local ≤ imported, DRC exclusion from target rows, and `source_countries=DRC`.

## Leading indicators and key uncertainties

Watch for a new confirmed case or cluster in any specified neighbour; a geographic update placing DRC transmission closer to a particular border; a renewed or persistent rise in DRC weekly confirmed increments; refreshed Uganda surveillance; and high-level reports on cross-border mobility, displacement, informal routes, border surveillance, or preparedness.

The main uncertainties are the lack of border-level DRC counts, country-specific mobility volumes, target-country detection/reporting completeness, and comparable point-of-entry performance data. The DRC national series also includes surveillance expansion and retrospective reconciliation, so its recent increment is an outbreak-pressure proxy rather than a pure incidence estimate. A common regional driver means the independence aggregate should not be read as a calibrated regional posterior.
