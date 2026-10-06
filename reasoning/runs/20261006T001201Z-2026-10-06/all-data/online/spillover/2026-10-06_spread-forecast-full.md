# BDBV cross-border spillover forecast — 2026-10-06

## Scope and interpretation

This is a four-week, population-level forecast of officially observed Bundibugyo virus disease (BDBV) events in the nine land-border neighbours of the Democratic Republic of the Congo (DRC). DRC is the source country and is not a forecast target.

`imported_case` is the probability that at least one new officially confirmed BDBV case is reported in the neighbour after the information cutoff and by the listed Sunday; despite the label, a case of any origin counts. `local_transmission` is the probability that at least one officially confirmed BDBV case acquired within the neighbour (at least one onward generation beyond an imported case) is reported in the same window. These are probabilities of observed/reportable events, not probabilities of all infections.

- Forecast date: **2026-10-06 UTC**.
- Shared issue time and information cutoff: **2026-10-06T14:39:38Z**.
- Source country: **DRC**.
- Output: [`forecasts/spread/2026-10-06_full.csv`](../forecasts/spread/2026-10-06_full.csv).
- Generator: [`reasoning/code/generate_spillover_forecast_2026-10-06.py`](code/generate_spillover_forecast_2026-10-06.py).
- Validator: [`reasoning/code/validate_spillover_forecast_2026-10-06.py`](code/validate_spillover_forecast_2026-10-06.py).

Only population-health evidence was used. Operational biological or clinical implementation material was excluded.

## Evidence and data discipline

Current-outbreak numbers are from the repository only:

- [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv) is the source for all DRC case and death figures used in the calculation. Its latest eligible row is 2026-10-02: **8,442 cumulative confirmed cases** and **4,080 cumulative confirmed deaths**. The seven-day confirmed-case increment used as the source-pressure covariate is **453** (8,442 on 2026-10-02 minus 7,989 on 2026-09-25).
- [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv) and [`data/processed/uganda/numerical_data_uganda_numerical_values.csv`](../data/processed/uganda/numerical_data_uganda_numerical_values.csv) record the realized Ugandan episode used as qualitative calibration: the available snapshot ends in July 2026 at 20 cumulative confirmed cases, 15 imported and 5 local. I did not substitute web case figures.
- I reviewed the newest repository spread, context, NPI, pharma and web-research summaries, the mobility README and processed mobility files, and the mounted prior forecast. The spread summary records active DRC transmission across multiple affected provinces, including Ituri, North Kivu, Haut-Uélé, Tshopo, Bas-Uélé and Sud-Ubangi on the latest available records, with a newly affected Alimbongo health zone in North Kivu; Uganda's episode is ended with its last confirmed case on 2026-06-21.
- The mobility files provide direct Uganda-facing point-of-entry context only: seven mapped points and 4,357 mean daily passengers. They do not provide comparable, current country-level denominators for the other neighbours, so those countries use structural exposure judgements rather than treating missing data as zero movement.

Bounded external public-health context, all published before the cutoff, was used qualitatively or for parameter ranking, not as a substitute for repository case/death figures:

- WHO, **20 August 2026**, [Rapid Risk Assessment v4](https://www.who.int/publications/m/item/who-rapid-risk-assessment-ebola-disease-caused-by-bundibugyo-virus--democratic-republic-of-the-congo-v4): DRC risk very high and neighbouring-country risk high; geographic expansion, mobility, insecurity and surveillance limitations support a nonzero regional spillover hazard.
- WHO IHR Emergency Committee, **28 August 2026**, [meeting report](https://www.who.int/pitcairnislands/news/detail-global/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo---meeting-report): South Sudan was identified as the highest-risk neighbour because of connectivity; the report gives readiness scores of CAR 38%, Republic of Congo 50%, Tanzania 53%, Angola 64%, South Sudan 65%, Zambia 70% and Rwanda 94%, with no comparable value for Burundi. It also records Uganda's importation-linked cases and limited onward transmission followed by control.
- WHO Disease Outbreak News, **25 September 2026**, [DON618](https://www.who.int/emergencies/disease-outbreak/news/item/2026-DON618): the high regional risk assessment remained in place and the DRC expansion to Dungu, bordering South Sudan, and Bulu in Sud-Ubangi was described as increasing cross-border risk. This page's case numbers were not used as current inputs.
- Chamla et al., *The Lancet Infectious Diseases*, **25 June 2026**, [stochastic cross-border modelling study](https://doi.org/10.1016/S1473-3099(26)00320-8): used only as a directional calibration that Uganda and South Sudan were the leading importation concerns, with lower modelled probabilities for Rwanda and Burundi in the earlier period; its numerical estimates were not copied into this forecast.
- Mobility provenance in [`data/processed/README_bdbv2026_mobility_data.md`](../data/processed/README_bdbv2026_mobility_data.md) cites the Imperial College London MRC GIDA report, **18 May 2026**, [Population movements and Ebola report](https://www.imperial.ac.uk/mrc-global-infectious-disease-analysis/research-themes/preparedness-and-response-to-emerging-threats/report-ebola-18-05-2026/). I used the repository's processed point-of-entry table and its limitations, not any operational detail.

## Anchor and horizons

The anchor is the latest date on or before the cutoff with a reported cumulative confirmed-case or confirmed-death value in the DRC series. It is **2026-10-02**, with `anchor` values of **8,442 confirmed cases** and **4,080 confirmed deaths**. The 7-day source-pressure comparison uses 2026-09-25 as the prior available date.

| horizon | horizon date | days from anchor | days after cutoff used in probability |
|---|---:|---:|---:|
| +1 | 2026-10-11 | 9 | 5 |
| +2 | 2026-10-18 | 16 | 12 |
| +3 | 2026-10-25 | 23 | 19 |
| +4 | 2026-11-01 | 30 | 26 |

## Forecast method and calculation

The generator is a transparent rare-event calibration with three layers.

1. The repository DRC series supplies the anchor and the recent seven-day confirmed-case increment. The common source-pressure multiplier is

   `source_pressure = clamp(1 + 0.25 × (recent_7d_cases / 400 − 1), 0.85, 1.20)`.

   Here `recent_7d_cases = 453`, so `source_pressure = 1.033125`. The reference 400, damping 0.25 and bounds are named parameters in the generator. This deliberately dampens reporting/backlog noise and does not interpret the national cumulative series as a clean incidence denominator.

2. For neighbour `i`, the cumulative imported-case probability at `t` days after the cutoff is

   `p_imported(i,t) = 1 − exp(−hazard_per_day_i × source_pressure × t)`.

   `hazard_per_day_i` is a documented judgement parameter combining proximity of active DRC transmission, recentness of nearby activity, cross-border mobility/trade/displacement/mining links, realized importation precedent, and countervailing controls/readiness. It is not fitted to web case counts.

3. Local transmission is generated as a conditional onward-transmission multiplier:

   `p_local(i,t) = p_imported(i,t) × local_multiplier_i`.

   The multiplier incorporates the realized Uganda precedent, surveillance/reporting conditions, and readiness; it is constrained below 1. The CSV is generated from these formulas, rounded to three decimals, and the aggregate is computed from those rounded country probabilities.

### Per-neighbour judgements and resulting probabilities

The parameter values and drivers below are the exact values used by the generator. The sequences are in horizon order `+1, +2, +3, +4`; they are included so every country-level CSV value can be traced to the calculation.

| neighbour | hazard/day | local multiplier | imported probabilities | local-transmission probabilities | driver assessment |
|---|---:|---:|---|---|---|
| South Sudan | 0.0330 | 0.40 | 0.157, 0.336, 0.477, **0.588** | 0.063, 0.134, 0.191, **0.235** | Highest risk. Dungu/Haut-Uélé is on the South Sudan-facing side, and WHO identifies South Sudan as the highest-risk neighbour because of connectivity. Humanitarian need and the 65% readiness score are counterweights. |
| Uganda | 0.0280 | 0.50 | 0.135, 0.293, 0.423, **0.529** | 0.067, 0.147, 0.211, **0.264** | High risk with the strongest direct repository mobility evidence: seven mapped Uganda-facing PoEs and 4,357 mean daily passengers. The in-repository 2026 episode supplies a realized DRC-linked importation and local-transmission precedent; its ended status and controls are counterweights. |
| Rwanda | 0.0210 | 0.35 | 0.103, 0.229, 0.338, **0.431** | 0.036, 0.080, 0.118, **0.151** | High eastern-border risk because North Kivu remains active and WHO identified high-risk DRC zones on the Uganda/South Sudan/Rwanda interfaces. Rwanda's 94% readiness score materially lowers the local-transmission multiplier. |
| Tanzania | 0.0120 | 0.30 | 0.060, 0.138, 0.210, **0.276** | 0.018, 0.041, 0.063, **0.083** | Moderate structural Great Lakes risk, but South Kivu has had no recent confirmed case and there is no comparable country-level movement denominator or realized Tanzanian importation. WHO readiness is 53%. |
| Central African Republic | 0.0105 | 0.35 | 0.053, 0.122, 0.186, **0.246** | 0.018, 0.043, 0.065, **0.086** | The newer Sud-Ubangi/Bulu signal is nearer the CAR interface than the southern borders. Displacement, insecurity and the low 38% readiness score raise uncertainty; no comparable direct flow denominator or realized importation is recorded. |
| Burundi | 0.0090 | 0.30 | 0.045, 0.106, 0.162, **0.215** | 0.014, 0.032, 0.049, **0.064** | Great Lakes trade, family and displacement links keep structural risk nonzero, but no active South-Kivu signal or realized 2026 importation is recorded. WHO readiness data are unavailable, so the estimate is conservative. |
| Zambia | 0.0045 | 0.25 | 0.023, 0.054, 0.085, **0.114** | 0.006, 0.014, 0.021, **0.028** | Low direct-border risk because current repository activity is concentrated in the east and north rather than the Zambia interface. No realized importation is recorded; WHO readiness is 70%. |
| Angola | 0.0026 | 0.22 | 0.013, 0.032, 0.050, **0.067** | 0.003, 0.007, 0.011, **0.015** | Low structural risk from adjacency, with no current western/southern DRC pressure signal, comparable flow denominator or realized importation. WHO readiness is 64%. |
| Republic of the Congo | 0.0026 | 0.28 | 0.013, 0.032, 0.050, **0.067** | 0.004, 0.009, 0.014, **0.019** | Low structural risk from adjacency; current DRC activity and available mobility evidence are far to the east and northeast. No realized importation is recorded; WHO readiness is 50%. |

Worked example for the highest-risk country at +4:

`p_imported(South Sudan,+4) = 1 − exp(−0.0330 × 1.033125 × 26) = 0.588` after rounding, and `p_local = 0.588 × 0.40 = 0.235` after rounding.

## ANY_NEIGHBOUR aggregate

The aggregate uses conditional independence across neighbours:

`P(ANY_NEIGHBOUR event by h) = 1 − product_i (1 − p_i,event(h))`.

This is an auditable working assumption, not a claim that risks are independent. Shared DRC pressure, regional mobility, coordinated controls, insecurity, funding and reporting conditions can create positive correlation, so the aggregate may understate a common regional surge. The generator computes the aggregate from the rounded country probabilities and the validator checks the required bound `max_i p_i ≤ ANY_NEIGHBOUR ≤ min(1, sum_i p_i)`.

| event | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|
| imported_case | 0.471 | 0.783 | 0.911 | **0.964** |
| local_transmission | 0.209 | 0.414 | 0.552 | **0.648** |

## Previous forecast comparison

The mounted prior for the same task is [`reasoning/2026-09-29_spread-forecast-full.md`](2026-09-29_spread-forecast-full.md), with its prior CSV at [`prior_forecasts/spread/2026-09-29_full.csv`](../prior_forecasts/spread/2026-09-29_full.csv). Repository target-country records show no new neighbour case after that prior's issue date; Uganda remains an ended episode with the last confirmed case on 2026-06-21. Thus there is no newly observed target-country event to score against the prior forecast.

At the comparable +4 duration of 26 days after each issue cutoff, this run raises imported-case probabilities modestly: South Sudan 0.578→0.588, Uganda 0.503→0.529, Rwanda 0.410→0.431, Tanzania 0.260→0.276, Central African Republic 0.231→0.246, Burundi 0.204→0.215, Zambia 0.107→0.114, and Angola and Republic of the Congo 0.063→0.067. The changes reflect the newer anchor, the 453 seven-day DRC increment versus the model's 400-case reference, and the current repository signal of active transmission including Dungu/Haut-Uélé and Alimbongo/North Kivu; the source-country definition and nine-country neighbour set remain fixed to this task.

## Leading indicators to watch

- Any officially confirmed neighbour case with a documented DRC travel, care-seeking, trucking, mining, displacement or named point-of-entry link, especially in Uganda, South Sudan or Rwanda.
- New confirmed cases or newly affected health zones in DRC locations facing South Sudan, Uganda, Rwanda or CAR, especially Dungu/Haut-Uélé, Ituri, North Kivu, Bas-Uélé and Sud-Ubangi.
- The next DRC seven-day confirmed-case increment and the number of days since the last case in border-facing zones, interpreted cautiously because reporting delay, harmonisation and backlog can change the observed curve.
- Continuity of border surveillance and response access in Ituri, North Kivu, Haut-Uélé and Bas-Uélé, including any further control-point disruptions, security incidents or displacement surges.
- Contact follow-up, alert reporting and response reach in newly affected northern provinces, and any official change in neighbour readiness, border policy or outbreak status.

## Key uncertainties and limitations

- This is an elicited rare-event calibration, not a validated predictive distribution. The hazard levels, source-pressure reference/damping, and local multipliers are judgement parameters.
- The DRC cumulative series is a source-pressure indicator, not a clean incidence series; backlog reconciliation, reclassification and access can change daily increments.
- Mobility coverage is sparse and heterogeneous. Direct country-linked flow evidence is available for Uganda but not comparably for the other neighbours; missing flow data were not treated as zero.
- Uganda's repository numerical snapshot is older than the DRC anchor. Its realized importation/local-transmission precedent is retained as historical calibration, while its ended status is a counterweight.
- The outcome is official observation/reporting. Lower detection can reduce observed imported-case probability while allowing unobserved spread; this model does not separately estimate under-ascertainment.
- Independence does not represent common-cause regional correlation. Coordinated controls could lower the union probability; a shared surge or surveillance disruption could raise it.
- The four horizons are cumulative and rounded to three decimals. A newly reported neighbour case, a major DRC geographic expansion, or a material change in border surveillance should trigger re-estimation.

## Self-check

[`validate_spillover_forecast_2026-10-06.py`](code/validate_spillover_forecast_2026-10-06.py) passes the generated file: **80 rows**, exact required header, nine neighbours plus `ANY_NEIGHBOUR`, DRC absent as a target, all probabilities in [0,1], cumulative non-decreasing sequences, `local_transmission ≤ imported_case`, and aggregate bounds for every event and horizon.
