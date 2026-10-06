# BDBV cross-border spillover forecast

## Scope and frozen run

This is a non-actionable, population-level forecast of the cumulative probability that an officially confirmed Bundibugyo virus disease (BDBV) event will be observed in a land neighbour of the Democratic Republic of the Congo (DRC). `imported_case` means one or more new confirmed cases reported after the cutoff, whatever the origin of infection. `local_transmission` means one or more confirmed cases acquired in that country after an imported case (at least one onward generation), reported in the same period.

- Forecast date: **2026-10-06**.
- Shared issue time and information cutoff: **2026-10-06T14:39:38Z**.
- Source country: **DRC only**; it is never a forecast target.
- Neighbours: **Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, and Zambia**.
- Output: [`forecasts/spread/2026-10-06_full.csv`](../forecasts/spread/2026-10-06_full.csv).
- Runtime contract and calculation: [`reasoning/code/generate_spillover_forecast.py`](code/generate_spillover_forecast.py).
- Independent structural validation: [`reasoning/code/validate_spillover_forecast.py`](code/validate_spillover_forecast.py).

No operational biological, diagnostic, or clinical material was used. Web evidence was restricted to high-level epidemiological, geographic, mobility, preparedness, and forecasting context.

## Frozen repository evidence and anchor

All current-outbreak counts used in the calculation are from the repository, not the web.

- [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv) is the DRC reference series. The latest row at or before the cutoff with both required metrics is **2026-10-02**, with **8,442 cumulative confirmed cases** and **4,080 cumulative confirmed deaths**. That is the anchor. Provenance for the series is recorded in [`data/processed/DRC_numerical_data_daily_metadata.json`](../data/processed/DRC_numerical_data_daily_metadata.json).
- [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv) and [`data/processed/uganda/numerical_data_uganda_numerical_values.csv`](../data/processed/uganda/numerical_data_uganda_numerical_values.csv) end on 2026-07-28 with 20 confirmed Uganda cases, including 15 imported and five local. The last new case in its daily series is 2026-06-21. These are realized importation/onward-transmission precedent only; they do not replace the DRC anchor.

The first four Sundays strictly after the forecast date are:

| Horizon | Date | Days from anchor |
|---|---|---:|
| +1 | 2026-10-11 | 9 |
| +2 | 2026-10-18 | 16 |
| +3 | 2026-10-25 | 23 |
| +4 | 2026-11-01 | 30 |

## Public high-level context used

The following were accessed by the cutoff and used only for qualitative risk framing or methodology. Their case/death figures were not inserted into the model or substituted for the repository series.

1. WHO, [*Disease Outbreak News 618: Ebola disease caused by Bundibugyo virus – DRC*](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON618), **25 September 2026**. It documents geographic expansion, including Dungu health zone in Haut-Uélé bordering South Sudan, continuing high national reporting, current activity in Ituri, North Kivu, Haut-Uélé, and Tshopo, and no recent South Kivu transmission as of its reporting date. It rates risk to countries sharing a DRC land border as high and notes informal-route risk alongside cross-border response measures.
2. WHO, [*Rapid Risk Assessment v4*](https://www.who.int/publications/m/item/who-rapid-risk-assessment-ebola-disease-caused-by-bundibugyo-virus--democratic-republic-of-the-congo-v4), **20 August 2026**. This supports the high overall risk framing for DRC land neighbours, the presence of cross-border importation precedent, and the importance of preparedness as a counterweight; it is not a source of model counts.
3. WHO AFRO, [*Uganda ends Ebola outbreak following completion of 42-day countdown*](https://www.afro.who.int/countries/uganda/news/uganda-ends-ebola-outbreak-following-completion-42-day-countdown), **27 August 2026**. This supplies qualitative confirmation that Uganda's event ended and that surveillance and border preparedness continued, a reason its onward-transmission multiplier is lower despite its realized precedent.
4. ECDC, [*Overview of available modelling evidence to inform the scale and potential spread of Bundibugyo virus*](https://www.ecdc.europa.eu/en/publications-data/overview-available-modelling-evidence-inform-scale-and-potential-spread), **17 June 2026**. It describes substantial uncertainty in available models and reports one early relative-risk model that ranked Rwanda and Tanzania highly. I use that only as a directional mobility/geographic prior, not as a probability or a transfer of the model's values.
5. ECDC, [*Estimation of the importation risk of Bundibugyo virus into the EU/EEA in June 2026*](https://www.ecdc.europa.eu/en/publications-data/estimation-importation-risk-bundibugyo-virus-eueea-june-2026), **15 June 2026**. This motivates expressing a short-horizon, traveller/movement-linked risk as a cumulative rare-event hazard. Its EU/EEA air-travel numerical estimates are not transferred to DRC land neighbours.

## Prior forecast comparison

The mounted prior is [`reasoning/2026-09-29_spread-forecast-full.md`](2026-09-29_spread-forecast-full.md), with [`prior_forecasts/spread/2026-09-29_full.csv`](../prior_forecasts/spread/2026-09-29_full.csv). It had the same prescribed target set and used a 2026-09-26 DRC anchor.

Between runs, the DRC anchor advanced by six days and its recent pressure signal was recomputed, rather than copying the prior forecast. The in-repository Uganda series still contains no case after 2026-06-21. WHO's 25 September update describes the later geographic expansion as occurring within DRC; no permitted source reviewed before cutoff reported a newly affected DRC land neighbour. This is not proof of negative surveillance in all nine targets—the repository does not supply a complete target-country line list—so no forecast error was scored as a true zero-event observation. The important qualitative change is Dungu's location at the South Sudan border, which lifts South Sudan above Uganda and Rwanda; the lack of recent South Kivu transmission lowers the Burundi prior.

## Method

The model is an explicit expert-elicited, reported-event hazard model. It is not a fitted mobility model and must not be read as a calibrated posterior. The code computes a common DRC pressure multiplier from two complete seven-day increments in the frozen DRC series:

```text
2026-09-18 to 2026-09-25: 7,989 - 7,614 = 375
2026-09-25 to 2026-10-02: 8,442 - 7,989 = 453
mean recent weekly reported increment = (375 + 453) / 2 = 414
pressure = clip(414 / 450, 0.75, 1.50) = 0.920000
```

The named judgment parameters in the script are:

```text
BASE_WEEKLY_IMPORT_HAZARD = 0.115
PRESSURE_REFERENCE_WEEKLY_CASES = 450
PRESSURE_MIN = 0.75
PRESSURE_MAX = 1.50
RECENT_WEEKS = 2
```

For country `i`, with import weight `w_i`, local multiplier `f_i`, and `d` days from the anchor:

```text
import_hazard_i = 0.115 * w_i * 0.920000
P(imported_case by d) = 1 - exp(-import_hazard_i * d / 7)
P(local_transmission by d) = 1 - exp(-(import_hazard_i * f_i) * d / 7)
```

`f_i` is the relative hazard for an officially observed onward-generation event. It includes the additional opportunity for such an event and the qualitative effects of detection and preparedness. Every `f_i` is at most one; consequently local-transmission probability cannot exceed imported-case probability. Full-precision probabilities are calculated by the script and rounded to three decimals only in the CSV.

### Neighbour-specific judgments

Weights are structured expert priors, not measured border volumes. They combine proximity of known active DRC transmission, high-level cross-border mobility/trade/displacement connectivity, reporting/observation likelihood, realized Uganda precedent, and known preparedness counterweights. There is no current border-level DRC incidence series, target-country surveillance line list, border-flow matrix, or comparable measure of point-of-entry performance in the repository; none was imputed.

| Neighbour | `w_i` | `f_i` | Rationale |
|---|---:|---:|---|
| South Sudan | 1.20 | 0.38 | Highest import weight: the newest DRC geographic signal is Dungu in Haut-Uélé, bordering South Sudan. The WHO context also identifies insecurity, displacement, and constrained access as risks to rapid interruption, giving the highest local multiplier. |
| Uganda | 1.15 | 0.20 | Active Ituri/North Kivu connectivity and the in-repository 2026 precedent support a high import weight. Its outbreak ended and its strengthened surveillance/preparedness are a substantial counterweight to onward transmission. |
| Rwanda | 1.05 | 0.30 | North Kivu is active and geographically connected to Rwanda; the ECDC review's directional relative-risk result also supports an elevated mobility prior. Preparedness reduces the local multiplier below South Sudan's. |
| Tanzania | 0.80 | 0.28 | Lake/cross-border regional connectivity and the same ECDC directional result retain a material risk, but no current target-specific or immediate-border transmission signal was available. |
| Central African Republic | 0.55 | 0.34 | Recent north-west expansion to Sud Ubangi and the long northern corridor create a non-zero route; a lower weight reflects that the newest signal was limited and active burden was concentrated farther east. Humanitarian and access constraints keep the local multiplier comparatively high. |
| Burundi | 0.50 | 0.28 | A direct border and regional movement create risk, but WHO's latest high-level update reported no recent South Kivu transmission, so the import weight is reduced from the prior. |
| Republic of the Congo | 0.40 | 0.27 | Its long border is a route, but no ongoing western-border transmission signal or country-specific movement measure was available; the weight is therefore lower and explicitly uncertain. |
| Zambia | 0.30 | 0.22 | The direct southern border prevents a zero risk, but the documented active geography offers no current southern-corridor signal. |
| Angola | 0.22 | 0.20 | A direct border remains a possible route, but available context gives the weakest connection to current active DRC geography; no quantified control-performance data were available. |

### Generated probabilities

The following CSV-equivalent sequences are `+1, +2, +3, +4` and provide a compact audit trail for each output value.

| Neighbour | `imported_case` | `local_transmission` |
|---|---|---|
| South Sudan | 0.151, 0.252, 0.341, 0.420 | 0.060, 0.104, 0.147, 0.187 |
| Uganda | 0.145, 0.243, 0.330, 0.406 | 0.031, 0.054, 0.077, 0.099 |
| Rwanda | 0.133, 0.224, 0.306, 0.379 | 0.042, 0.073, 0.104, 0.133 |
| Tanzania | 0.103, 0.176, 0.243, 0.304 | 0.030, 0.053, 0.075, 0.097 |
| Central African Republic | 0.072, 0.125, 0.174, 0.221 | 0.025, 0.044, 0.063, 0.081 |
| Burundi | 0.066, 0.114, 0.160, 0.203 | 0.019, 0.033, 0.048, 0.062 |
| Republic of the Congo | 0.053, 0.092, 0.130, 0.166 | 0.015, 0.026, 0.037, 0.048 |
| Zambia | 0.040, 0.070, 0.099, 0.127 | 0.009, 0.016, 0.023, 0.029 |
| Angola | 0.029, 0.052, 0.074, 0.095 | 0.006, 0.011, 0.015, 0.020 |

## `ANY_NEIGHBOUR` aggregate and dependence

The aggregate conditions on the common DRC pressure signal and assumes **conditional residual independence** of country-specific importation/reporting events:

```text
P(ANY_NEIGHBOUR) = 1 - product_i(1 - P_i)
```

This is an explicit simplifying assumption, not an assertion that countries are uncorrelated. Shared regional surges, displacement, and reporting changes can create positive dependence. Under stronger positive correlation the independent aggregate can overstate the number of distinct routes, although it remains within the required Fréchet bounds. The generated aggregate values are:

| Event | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|
| imported_case | 0.568 | 0.775 | 0.883 | 0.939 |
| local_transmission | 0.214 | 0.348 | 0.460 | 0.552 |

The generator and the independent validation script check: exact header; 80 rows; target exclusion of DRC; probability bounds; monotonic horizons; local probability no greater than import probability; and `max_i(p_i) <= ANY_NEIGHBOUR <= min(1, sum_i(p_i))` after rounding. Both completed successfully for this file.

## Leading indicators and uncertainties

The most informative leading indicators are a confirmed event in any target country; a DRC geographic update locating active transmission nearer a named border; changes in the recent DRC weekly reported increment; high-level changes in cross-border movement/displacement and informal-route access; and evidence of changed target-country surveillance or preparedness.

Key uncertainty comes from the absence of border-level DRC incidence, country-specific crossing volumes, completeness of target-country observation, and comparable performance data for border measures. National reported increments also mix changing surveillance intensity and reconciliation with transmission, so the 414-per-week signal is only a common pressure proxy. Consequently the country weights and dependence assumption are the dominant judgment calls, not empirical estimates of individual travel risk.
