# BDBV cross-border spillover forecast — 2026-09-29

This is a non-actionable, population-level forecast of officially observed Bundibugyo virus (BDBV) events in DRC's land-border neighbours. It estimates post-cutoff observation risk, not biological or clinical outcomes. I used only high-level epidemiological, surveillance, mobility, preparedness and response information; mixed-content sources were used only for their safe public-health findings.

## Frame, cutoff, anchor and horizons

- Forecast date: **2026-09-29** (UTC).
- Shared issue time/information cutoff: **2026-09-29T08:48:40Z**.
- Source country: **DRC** only. It is the source of spillover and does not appear as a target row.
- Neighbours: **Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda and Zambia**.
- `imported_case`: at least one new officially confirmed BDBV case reported in the country after the cutoff and by the horizon, regardless of origin.
- `local_transmission`: at least one officially confirmed BDBV case acquired within the country, with at least one onward generation beyond an imported case, reported in the same window.

The latest DRC series row on or before the cutoff is **2026-09-26**: **8,067 cumulative confirmed cases** and **3,901 cumulative confirmed deaths**. This is the anchor date and the two anchor values used here, read from `data/processed/DRC_numerical_data_daily.csv` and corroborated by `data/processed/DRC_numerical_data_daily_metadata.json`. The latest row of the DRC series is also consistent with the 26 September INSP report recorded in `data/spread-summaries/run_output_2026-09-28.json`.

The first four Sundays strictly after 2026-09-29 are:

| Horizon | Horizon date | Days from anchor |
|---|---|---:|
| +1 | 2026-10-04 | 8 |
| +2 | 2026-10-11 | 15 |
| +3 | 2026-10-18 | 22 |
| +4 | 2026-10-25 | 29 |

Probabilities are cumulative: each horizon is the chance of observing the event at least once after the cutoff and by that Sunday, including countries with an earlier BDBV episode.

## Evidence read and used

1. `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`: the DRC anchor.
2. `data/spread-summaries/run_output_2026-09-28.json`: the newest spread update. Its 25–26 September reports record new confirmations in existing episodes, including Beni and Mutwanga in North Kivu, Pawa and Wamba in Haut-Uélé, and other Ituri locations; no new health zone was reported in those two reports. `data/spread-summaries/spread_summary.json` records Mutwanga and Beni as active through 2026-09-26, Pawa and Wamba as active through 2026-09-26, Dungu as a newly affected active zone on the South Sudan border with a last case on 2026-09-18, and the Uganda-facing zones Aru, Ariwara and Mahagi as silent or ended after earlier episodes.
3. `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json`: Uganda's older but relevant realized precedent. The numerical snapshot ends 2026-07-28 at **20 cumulative confirmed cases**, including **15 imported cases and 5 local cases**; the case series has no new case after its last listed case on 2026-06-21. The spread summary records Uganda's national outbreak declaration as ended on 2026-07-28. Uganda is nevertheless a target here because the requested source country is DRC alone and Uganda shares a land border with DRC.
4. `data/context-summaries/context_summary.json` and the newest screening record `data/context-summaries/context_run_2026-09-26.json`: high-level evidence of intense cross-border movement with Uganda and South Sudan, mining- and trade-linked mobility, displacement and insecurity, porous or informal crossings, uneven alert investigation, and a WHO assessment of high regional risk. The same material records strengthened points-of-entry and cross-border preparedness as countervailing factors.
5. `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv`, its `README.md`, and `data/processed/README_bdbv2026_mobility_data.md`: a static Uganda-entry exposure covariate, not a current forcing series. Mapped mean weekly passenger volumes are Mahagi/Goli **4,150**, Ariwara/Odramacaku **3,137**, Aru/Vurra **3,964**, Mutwanga/Mpondwe **7,326**, Kamango/Busunga **9,158**, Boga/Ntoroko Main **1,846**, and Binza/Busanza **919**. The README states that these are Uganda-side passenger estimates from a sparse seven-PoE extract, with unknown observation averaging dates and no claim of complete crossing coverage.
6. `data/web_research/flexible_summary.json`: the published WHO stochastic-model calibration gives 12-week importation probabilities of **94.2% for Uganda, 69.3% for South Sudan, 8.6% for Rwanda and 2.0% for Burundi**. I used these as broad calibration anchors only; I did not convert them mechanically to four weeks because the model was calibrated earlier in the outbreak and the current question is a post-cutoff, observed-case endpoint. The same file describes mining, trade and the Goli–Mahagi–Bunia corridor as important movement context.
7. `data/npi-summaries/npi_summary.json`, `data/web_research/effectiveness_summary.json`, `data/web_research/acceptance_summary.json` and `data/web_research/other_findings_summary.json`: high-level counterweights and uncertainties. They describe strengthened screening, border controls, cross-border coordination and preparedness, but also informal movement, incomplete access, insecurity and uneven community acceptance. The pharma summaries were inspected for relevance; clinical, laboratory, treatment and protocol-like details were excluded and were not used to assign probabilities.

## Assignment method

These are transparent expert-judgement probabilities rather than outputs of a fitted model. For each country I weighted:

1. recency and proximity of active DRC transmission to that border;
2. documented movement, trade, mining, displacement and border-corridor exposure;
3. the realized Uganda importation and onward-transmission precedent;
4. regional risk and readiness evidence; and
5. screening, border controls, preparedness, response access and likely ascertainment.

The country probabilities below were assigned directly on the cumulative four-horizon scale, then rounded to three decimals in the CSV. The main judgment calls were:

- **Uganda** is the highest imported-case risk because it has the strongest realized precedent (15 imported and 5 local cases in the processed snapshot), the largest and most numerous mapped DRC–Uganda exposure corridors, and current activity in Mutwanga and Beni. Its previous chain ended and Uganda had strengthened border and surveillance measures, so the estimate is materially below simply carrying forward the published 12-week 94.2% model value. Local-transmission risk is kept below importation risk because the prior Ugandan chain was contained and no new case appears in the processed series after June.
- **South Sudan** is the second-highest imported-case risk. Dungu is an active DRC zone explicitly recorded as bordering South Sudan, with a confirmed case on 18 September, while Pawa and Wamba remained active on 26 September and the repository describes the northeastern corridor as connected to South Sudan. The 69.3% published 12-week calibration and documented readiness concerns support a high but not near-certain four-week value.
- **Central African Republic** receives the next-highest western/northern structural estimate. DRC transmission remains geographically broad and regional risk is high, but the repository provides no current CAR-specific passenger series or realized BDBV importation. Its values therefore reflect adjacency and regional spread potential moderated by distance from the freshest named eastern corridors and preparedness uncertainty.
- **Rwanda** is directly adjacent to active eastern DRC transmission and has a published 12-week calibration of 8.6%, but the latest active cases in the repository are concentrated farther north and northeast: Goma ended in May, while Beni and Mutwanga are current. This supports a moderate estimate rather than the top tier.
- **Burundi** has direct regional adjacency and prior transboundary VHF signals in the web-research summary, but the latest South Kivu episode ended in May and no current Burundi-facing flow is quantified. Its readiness concern supports a non-zero value, but the estimate stays below Rwanda.
- **Tanzania** is connected to the wider Great Lakes movement network, but the repository gives no current Tanzania-facing DRC flow and South Kivu has no recent active episode in the spread summary. It is a lower structural prior.
- **Zambia** is a DRC land neighbour, but no current southern DRC border-facing activity or Zambia-specific flow is documented in the permitted evidence. The estimate is low and regional rather than corridor-specific.
- **Angola** is also a DRC land neighbour without a current Angola-facing flow or recent adjacent active zone in the repository. It remains above zero because DRC transmission is ongoing and movement is incompletely observed, but is kept in the lowest tier.
- **Republic of the Congo** has the weakest evidence of a current route from the active eastern and northeastern DRC zones. Its estimate is the lowest structural prior, retained above zero because national transmission remains active and the regional risk assessment is high.

The resulting country values are:

| Neighbour | Imported +1,+2,+3,+4 | Local transmission +1,+2,+3,+4 |
|---|---|---|
| Angola | 0.010, 0.020, 0.035, 0.050 | 0.005, 0.010, 0.015, 0.025 |
| Burundi | 0.015, 0.030, 0.055, 0.080 | 0.005, 0.010, 0.020, 0.035 |
| Central African Republic | 0.060, 0.110, 0.170, 0.230 | 0.015, 0.030, 0.050, 0.080 |
| Republic of the Congo | 0.010, 0.020, 0.030, 0.045 | 0.005, 0.010, 0.015, 0.025 |
| Rwanda | 0.055, 0.100, 0.155, 0.205 | 0.015, 0.025, 0.045, 0.070 |
| South Sudan | 0.180, 0.300, 0.415, 0.520 | 0.060, 0.105, 0.160, 0.230 |
| Tanzania | 0.025, 0.050, 0.085, 0.120 | 0.010, 0.020, 0.035, 0.055 |
| Uganda | 0.220, 0.340, 0.455, 0.560 | 0.040, 0.075, 0.120, 0.175 |
| Zambia | 0.015, 0.030, 0.055, 0.085 | 0.005, 0.010, 0.020, 0.035 |

Each sequence is cumulative and non-decreasing. Each local-transmission value is no greater than its corresponding imported-case value.

## ANY_NEIGHBOUR calculation

I used an approximate independence assumption across the nine neighbours:

`P(ANY_NEIGHBOUR) = 1 - product_i(1 - p_i)`.

This is a transparent calculation, not a claim that risks are independent. Shared DRC transmission, common corridors and regional controls probably create positive dependence, so the aggregate should be treated as an approximation and not as a narrow confidence statement.

The products below are calculated from the displayed three-decimal country probabilities, in the order Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, Zambia.

### Imported case

- +1: `1 - (0.990×0.985×0.940×0.990×0.945×0.820×0.975×0.780×0.985) = 1 - 0.526763 = 0.473237 → 0.473`.
- +2: `1 - (0.980×0.970×0.890×0.980×0.900×0.700×0.950×0.660×0.970) = 1 - 0.317682 = 0.682318 → 0.682`.
- +3: `1 - (0.965×0.945×0.830×0.970×0.845×0.585×0.915×0.545×0.945) = 1 - 0.171029 = 0.828971 → 0.829`.
- +4: `1 - (0.950×0.920×0.770×0.955×0.795×0.480×0.880×0.440×0.915) = 1 - 0.086890 = 0.913110 → 0.913`.

The corresponding country-probability sums are 0.590, 1.000, 1.455 and 1.895; the largest country probabilities are 0.220, 0.340, 0.455 and 0.560. Thus each aggregate is between the maximum country probability and `min(1, sum)`.

### Local transmission

- +1: `1 - (0.995×0.995×0.985×0.995×0.985×0.940×0.990×0.960×0.995) = 1 - 0.849569 = 0.150431 → 0.150`.
- +2: `1 - (0.990×0.990×0.970×0.990×0.975×0.895×0.980×0.925×0.990) = 1 - 0.737069 = 0.262931 → 0.263`.
- +3: `1 - (0.985×0.980×0.950×0.985×0.955×0.840×0.965×0.880×0.980) = 1 - 0.603033 = 0.396967 → 0.397`.
- +4: `1 - (0.975×0.965×0.920×0.975×0.930×0.770×0.945×0.825×0.965) = 1 - 0.454686 = 0.545314 → 0.545`.

The corresponding country-probability sums are 0.160, 0.295, 0.480 and 0.730; the largest country probabilities are 0.060, 0.105, 0.160 and 0.230. The aggregate bounds therefore hold at every horizon.

## Prior forecast comparison and revision

The mounted prior is `reasoning/2026-09-22_spread-forecast.md` with `prior_forecasts/spread/2026-09-22.csv`. By the present cutoff, no confirmed BDBV case is recorded in any of the nine requested DRC neighbours. This is a limited comparison because the prior's later horizons extended beyond this cutoff. The prior treated Uganda as a source and included Kenya in a source-country union; this run follows the present instruction literally: DRC is the only source, Uganda is a target neighbour, and Kenya is not a DRC land neighbour.

Relative to the prior's common-country judgements, South Sudan was raised modestly because Dungu and Pawa/Wamba provide newer northeastern activity, while the western and southern structural priors were held flat or reduced because no neighbour case has appeared and no current source-facing corridor is quantified. Uganda was newly assigned using its observed 2026 importation/local-transmission precedent, current DRC–Uganda border activity, mapped passenger exposure and the countervailing record of containment and border preparedness.

## Leading indicators to watch

- New confirmed cases and the days since the last case in Mutwanga, Beni, Aru, Ariwara, Mahagi, Dungu, Pawa, Wamba and other DRC zones facing Uganda, South Sudan or the northern Great Lakes corridor.
- Confirmed cases or alerts among travellers, displaced people, market or mining-linked populations, and any re-introduction signal in Uganda after its end-of-outbreak declaration.
- Changes in movement through the mapped Uganda-facing crossings, while treating the static passenger file as an exposure covariate rather than a current time series.
- Point-of-entry reporting completeness, alert investigation, contact follow-up, response access, community acceptance and preparedness changes in each neighbour.
- Any first confirmed case in South Sudan, Rwanda, Burundi, CAR, Tanzania, Zambia, Angola or Republic of the Congo.

## Key uncertainties and self-check

The DRC series is current only through 26 September while Uganda's processed numerical snapshot ends 28 July. Spread summaries contain reporting delays, harmonisation and silent-versus-ended classifications. The mobility evidence is static, sparse, Uganda-entry oriented and has unknown observation dates. Country-specific evidence is strongest for Uganda and South Sudan; values for CAR, Rwanda, Burundi, Tanzania, Zambia, Angola and Republic of the Congo rely more on structural priors. Official observation also depends on access, ascertainment and reporting, so these are probabilities of reported events, not latent infection probabilities.

The CSV contains 80 data rows: 9 neighbours × 2 events × 4 horizons = 72, plus 8 `ANY_NEIGHBOUR` rows. The header is exactly the requested header; `source_countries` is `DRC`; no DRC target row is present; all probabilities are printed in [0,1] to three decimal places; horizons are cumulative; local transmission never exceeds imported case; and the aggregate bounds are shown above.
