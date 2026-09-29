# BDBV cross-border spillover forecast — 2026-09-29

## Scope and interpretation

This is a four-week, population-level forecast of officially observed Bundibugyo virus disease (BDBV) events in DRC's land-border neighbours. It estimates spillover risk to neighbours only; DRC is the source country and is not a `neighbour_country` row.

`imported_case` means at least one new officially confirmed BDBV case reported in the neighbour after the information cutoff and by the listed Sunday, regardless of where infection was acquired. `local_transmission` means at least one officially confirmed case acquired within the neighbour, representing at least one onward generation beyond an imported case, reported in the same window. These are probabilities of official observation/reporting, not probabilities of all infections.

- Forecast date: **2026-09-29 UTC**.
- Shared issue time: **2026-09-29T08:48:40Z**.
- Information cutoff: the shared issue time above.
- Source country: **DRC**.
- Output: [`forecasts/spread/2026-09-29_full.csv`](../forecasts/spread/2026-09-29_full.csv).
- Generator: [`reasoning/code/generate_spillover_forecast_2026-09-29.py`](code/generate_spillover_forecast_2026-09-29.py).
- Validator: [`reasoning/code/validate_spillover_forecast_2026-09-29.py`](code/validate_spillover_forecast_2026-09-29.py).

## Evidence and cutoff

The current-outbreak numerical figures in the forecast come only from [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv), with provenance and the latest repository snapshot documented in [`data/processed/DRC_numerical_data_daily_metadata.json`](../data/processed/DRC_numerical_data_daily_metadata.json). The latest eligible DRC row is 2026-09-26. The series reports **8,067 cumulative confirmed cases** and **3,901 cumulative confirmed deaths** on that date. The last seven-day confirmed-case increment in the same series is **395** (7,672 on 2026-09-19 to 8,067 on 2026-09-26). The deaths are recorded as an anchor metric; the model uses the confirmed-case increment for the source-pressure multiplier.

The repository spread summary ([`data/spread-summaries/spread_summary.json`](../data/spread-summaries/spread_summary.json)) records DRC transmission as active on 2026-09-26. It records active transmission in border-relevant Ituri and North Kivu, active Haut-Uélé and Bas-Uélé, active Tshopo and Sud-Ubangi, and a newly affected Dungu health zone in Haut-Uélé on 2026-09-18; the Dungu entry notes the South Sudan border and the need for strengthened cross-border surveillance. The same summary records Uganda's outbreak as ended and its latest available case information as 2026-06-21. Uganda numerical files are [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv) and [`data/processed/uganda/numerical_data_uganda_numerical_values.csv`](../data/processed/uganda/numerical_data_uganda_numerical_values.csv); the latest snapshot is 2026-07-28 with 20 cumulative confirmed cases, 15 imported cases and 5 local cases. No newer Uganda numerical figures were reconstructed from the web.

Repository mobility evidence is treated as a relative exposure covariate, not as a complete infection-flow denominator. The review is in [`data/processed/README_bdbv2026_mobility_data.md`](../data/processed/README_bdbv2026_mobility_data.md). The static DRC–Uganda point-of-entry table covers seven mapped points and 4,357 mean daily passengers; it is [`cross_border__poe_passengers__static.csv`](../data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv). The short-trip snapshot ranks several Ituri/North Kivu locations with Uganda-linked destinations, but it does not provide comparable country denominators for all neighbours. I therefore use direct mobility evidence mainly for Uganda and treat movement for other countries as a structural, uncertain prior.

The repository context, NPI, acceptance and web-research summaries were reviewed. High-level context used in ranking includes active eastern/northern DRC transmission, displacement and mining/trade corridors, weak or interrupted surveillance in some newly affected northern provinces, point-of-control disruptions in Ituri, security/access constraints, and countervailing border surveillance or preparedness. Operational biological and clinical material was not used.

Bounded external public-health context, all published before the cutoff and used only qualitatively rather than as current case/death inputs:

- WHO Rapid Risk Assessment v4, **20 August 2026**: [WHO RRA v4](https://www.who.int/publications/m/item/who-rapid-risk-assessment-ebola-disease-caused-by-bundibugyo-virus--democratic-republic-of-the-congo-v4). Used for the high-level assessment that DRC risk was very high, neighbouring-country risk high, and that insecurity, limited capacity and funding gaps complicate control.
- WHO IHR Emergency Committee report, **28 August 2026**: [WHO meeting report](https://www.who.int/news/item/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo---meeting-report). Used for the qualitative ranking signal that South Sudan had the highest risk among neighbouring African states because of connectivity, and for the published readiness comparison: Rwanda high, South Sudan/Zambia/Angola intermediate-to-high, Tanzania/Republic of the Congo intermediate, and Central African Republic lower; Burundi had no comparable readiness value in that assessment.
- WHO Disease Outbreak News DON606, **8 June 2026**: [WHO DON606](https://www.who.int/emergencies/disease-outbreak/news/item/2026-DON606). Used for the high-level finding that cross-border trade, mining and population mobility make land-border neighbours a high-risk group, and that Uganda had a realized DRC-linked importation episode with limited onward transmission earlier in the outbreak. No DON numerical figure was used as a current anchor.
- Chamla et al., *The Lancet Infectious Diseases*, **25 June 2026**, [doi:10.1016/S1473-3099(26)00320-8](https://doi.org/10.1016/S1473-3099(26)00320-8). The repository's screened summary records a 12-week scenario benchmark of Uganda 94.2%, South Sudan 69.3%, Rwanda 8.6% and Burundi 2.0%; this was used only as directional historical calibration, not copied into the four-week forecast.
- Walekhwa et al., medRxiv version 2, **7 July 2026**, [network-based modelling study](https://www.medrxiv.org/content/10.64898/2026.06.22.26356210v2). Used only for the high-level methodological point that directed mobility networks can identify importation hubs; it was not used to fit the country probabilities.
- The repository's mobility provenance also records the Imperial College London MRC GIDA report, **18 May 2026**, [BDBV mobility report](https://www.imperial.ac.uk/mrc-global-infectious-disease-analysis/research-themes/preparedness-and-response-to-emerging-threats/report-ebola-18-05-2026/). It supports interpreting the local point-of-entry table as relative movement context rather than a complete flow matrix.

No web source supplied current-outbreak case or death figures to the CSV. Web information was limited to the high-level public-health findings listed above.

## Horizons and anchor

The latest eligible anchor date is **2026-09-26**. The anchor is **8,067 cumulative confirmed cases** and **3,901 cumulative confirmed deaths**. The first four Sundays strictly after the forecast date are:

| horizon | horizon date | days from anchor | days after cutoff used in probability calculation |
|---|---:|---:|---:|
| +1 | 2026-10-04 | 8 | 5 |
| +2 | 2026-10-11 | 15 | 12 |
| +3 | 2026-10-18 | 22 | 19 |
| +4 | 2026-10-25 | 29 | 26 |

The CSV reports `days_from_anchor` as required. Because the event window starts after the information cutoff, the probability exposure time is the number of days from 2026-09-29 to each horizon, not the elapsed time from the anchor to the horizon.

## Forecast method and calculation

This is an elicited rare-event hazard model rather than a fitted country-level transmission model. The repository has no comparable current DRC-to-country infection-flow denominator for all nine neighbours. The method is explicit and reproducible in the generator script.

For country (i), event (e), and horizon (h):

```text
M = clip(recent_7_day_confirmed_increment / 400, 0.75, 1.25)
H_i,imported = 0.005 * exp(0.70 * exposure_score_i) * M
H_i,local    = H_i,imported * local_hazard_multiplier_i
p_i,e(h)     = 1 - exp(-H_i,e * days_after_cutoff(h) / 7)
```

For this run, `recent_7_day_confirmed_increment = 395`, so `M = 0.9875`. The baseline weekly hazard, score coefficient, 400-case reference increment, floor, ceiling, country scores and local multipliers are named constants in the generator. They are judgment parameters, not estimates of biological transmissibility.

The `exposure_score` synthesizes the requested drivers: current source activity near the border, movement/trade/mining/displacement connectivity, realized importation precedent, WHO/regional risk framing, and a countervailing readiness/surveillance adjustment. The local multiplier represents the lower chance that an importation produces an officially observed onward generation under country preparedness, detection and containment; it is highest for Uganda because the repository documents a realized imported-plus-local episode in this outbreak. All scores are population-level judgments and are uncertain where direct country-specific mobility evidence is absent.

### Per-neighbour assessment and generated probabilities

The sequences below are in order **+1, +2, +3, +4**. They are the rounded output of the equations above; no forecast probability was typed into the CSV.

| neighbour | exposure score | local multiplier | imported_case | local_transmission | driver assessment |
|---|---:|---:|---|---|---|
| South Sudan | 5.5 | 0.35 | 0.153, 0.328, 0.467, **0.578** | 0.056, 0.130, 0.198, **0.260** | Highest risk. Active DRC transmission has reached Haut-Uélé, including Dungu on the South Sudan-facing side, while WHO's committee identifies South Sudan as the highest-risk neighbour because of connectivity. The direct current flow denominator is not available, so the score combines strong border pressure with uncertain movement and moderate readiness. |
| Uganda | 5.2 | 0.45 | 0.126, 0.276, 0.400, **0.503** | 0.059, 0.135, 0.205, **0.270** | High risk with the strongest direct mobility evidence: active Ituri/North Kivu fronts connect to the seven mapped Uganda-facing points of entry, and the repository documents 15 imported and 5 local cases earlier in this outbreak. The ended Ugandan episode and ongoing border controls are counterweights, but the realized precedent raises the onward multiplier. |
| Rwanda | 4.8 | 0.32 | 0.097, 0.216, 0.320, **0.410** | 0.032, 0.075, 0.116, **0.155** | High eastern-border risk because North Kivu remains active and has dense regional movement, despite the earlier Goma episode being ended. WHO's readiness assessment gives Rwanda a strong counterweight, so the local-transmission probability is materially below importation. Country-level current DRC-to-Rwanda flow volume is not measured in the repository. |
| Tanzania | 4.0 | 0.28 | 0.056, 0.130, 0.198, **0.260** | 0.016, 0.038, 0.060, **0.081** | Moderate risk through the Great Lakes/eastern movement system and DRC adjacency. South Kivu transmission is not current in the repository, and no Tanzanian importation precedent is recorded, so the score is below Rwanda/Uganda/South Sudan. Preparedness is a counterweight. |
| Central African Republic | 3.8 | 0.33 | 0.049, 0.114, 0.174, **0.231** | 0.017, 0.039, 0.061, **0.083** | Moderate structural risk: DRC has active northern provinces, including Sud-Ubangi, but the repository has no comparable DRC–CAR flow denominator or recorded CAR importation. The lower readiness signal in the WHO assessment raises the conditional local-transmission multiplier relative to better-prepared neighbours, while the uncertain interface keeps absolute risk moderate. |
| Burundi | 3.6 | 0.30 | 0.043, 0.100, 0.153, **0.204** | 0.013, 0.031, 0.049, **0.066** | Meaningful Great Lakes connectivity and direct adjacency, but no current South Kivu transmission or Burundi importation is recorded. The readiness value is unavailable in the WHO comparison, so the score is conservative and uncertainty is high. |
| Zambia | 2.6 | 0.25 | 0.022, 0.051, 0.079, **0.107** | 0.005, 0.013, 0.020, **0.028** | Low but nonzero direct-border risk. Current DRC activity and repository mobility evidence are concentrated in the east and north rather than the Zambia interface; no Zambian importation precedent is recorded. Better readiness lowers the onward-transmission multiplier. |
| Angola | 1.8 | 0.22 | 0.012, 0.029, 0.046, **0.063** | 0.003, 0.007, 0.010, **0.014** | Low structural risk from direct adjacency, with no current southern/western DRC pressure signal, no comparable flow data and no recorded Angolan importation. The model leaves a nonzero floor because border adjacency and regional spread are not equivalent to zero risk. |
| Republic of the Congo | 1.8 | 0.22 | 0.012, 0.029, 0.046, **0.063** | 0.003, 0.007, 0.010, **0.014** | Low structural risk from direct adjacency, but the active source geography and available mobility evidence are far to the east and northeast. No current western DRC-to-Republic-of-the-Congo importation signal is recorded, and no comparable flow denominator is available. |

Controls and readiness are not assumed to eliminate importation. The repository's qualitative records include border-control and point-of-entry activity, but also trade disruption and intermittent point-of-control operations. This supports reducing, rather than zeroing, the importation and onward-transmission hazards.

## ANY_NEIGHBOUR aggregate

The aggregate uses approximate independence across neighbours:

```text
P(ANY_NEIGHBOUR event by h) = 1 - product_i (1 - p_i,event(h))
```

This is a practical assumption for an auditable aggregate, not a claim that risks are independent. Shared DRC transmission pressure, regional mobility, coordinated controls, funding, insecurity and reporting conditions can create positive correlation; therefore the aggregate is uncertain and may understate a common regional surge. The script computes the aggregate from the rounded country values written to the CSV and checks the required bounds.

| event | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|
| imported_case | 0.452 | 0.763 | 0.898 | **0.956** |
| local_transmission | 0.188 | 0.393 | 0.546 | **0.660** |

## Previous forecast comparison

The mounted prior is [`reasoning/2026-09-22_spread-forecast-full.md`](2026-09-22_spread-forecast-full.md), with prior CSVs under [`prior_forecasts/spread/`](../prior_forecasts/spread/). It was not copied. It used `DRC;Uganda` as source countries, included Kenya in a union neighbour set, and did not include Uganda as a target. The current task fixes DRC as the only source and fixes the nine DRC land neighbours, so the comparison is not like-for-like.

In the repository evidence available at this cutoff, none of the nine target neighbours has a newly reported case after the prior forecast's issue date; the repository's Uganda numerical data are older and its spread record remains ended. Among common targets, the current +4 imported probabilities are close to the prior for South Sudan (0.578 versus 0.58), lower for Rwanda (0.410 versus 0.42), Tanzania (0.260 versus 0.31), Central African Republic (0.231 versus 0.28), Burundi (0.204 versus 0.25), Zambia (0.107 versus 0.11), and essentially unchanged for Angola (0.063 versus 0.06) and Republic of the Congo (0.063 versus 0.06). The changes reflect the narrower DRC-only source definition, the new DRC anchor and active Dungu/Haut-Uélé signal, and the present calculation's use of days after the cutoff rather than days from the anchor. Uganda is newly added as a target at 0.503 because the repository documents a realized DRC-linked importation/local-transmission precedent, while its ended status and border controls prevent the score from being the highest.

## Leading indicators to watch

- New confirmed cases or newly affected health zones in DRC locations facing South Sudan, Uganda, Rwanda or CAR, especially Dungu/Haut-Uélé, Ituri, North Kivu, Bas-Uélé and Sud-Ubangi.
- Any officially confirmed neighbour case with a documented DRC travel, care-seeking, trucking, mining, displacement or named-point-of-entry link.
- The next DRC weekly confirmed-case increment and days since the last confirmed case in border-facing zones, interpreted cautiously because reporting delay, harmonisation and backlog can change the observed curve.
- Continuity of point-of-entry and border surveillance in Ituri, North Kivu, Haut-Uélé and Bas-Uélé, including any further non-functioning control points or security incidents.
- Contact follow-up, alert reporting and response access in newly affected northern provinces, where the repository records weak/intermittent reporting and constrained access.
- Any change in neighbour readiness, border policy, trade restrictions or official declarations of a new case or local chain.

## Key uncertainties and limitations

- The model is an elicited rare-event calibration, not a validated predictive distribution. The baseline hazard, score coefficient, exposure scores and local multipliers are judgment parameters.
- The DRC cumulative series is a source-pressure indicator, not a clean incidence series; backlog, harmonisation, reclassification and reporting access can change daily increments.
- Mobility coverage is sparse and heterogeneous. Only the Uganda-facing point-of-entry table has a direct country-linked volume; other neighbours use structural priors.
- Uganda's numerical snapshot ends on 2026-07-28, so its post-cutoff surveillance state is less current than DRC's. No web case figures were substituted.
- The event is official observation, so surveillance sensitivity and reporting completeness affect the outcome. Lower detection can reduce observed imported-case probability while increasing unobserved spread.
- The independence aggregate does not represent common-cause correlation. A shared regional surge or shared response disruption could make the aggregate higher than this calculation; coordinated controls could make it lower.
- Probabilities are cumulative by horizon and rounded to three decimals. The next DRC situation report, any named neighbour importation, or a material change in border surveillance should trigger an update.

## Self-check

[`validate_spillover_forecast_2026-09-29.py`](code/validate_spillover_forecast_2026-09-29.py) passes the generated file: **80 rows**, exact required header, 9 neighbours plus `ANY_NEIGHBOUR`, `DRC` absent as a target, all probabilities in [0,1], cumulative non-decreasing sequences, `local_transmission ≤ imported_case`, and aggregate bounds `max_i p_i ≤ ANY_NEIGHBOUR ≤ min(1, Σ_i p_i)` for every event and horizon.
