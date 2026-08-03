# BDBV cross-border spillover forecast — 3 August 2026

## Scope, geography, and timing

This is an offline, frozen-repository estimate of the **cumulative probability of observing** a laboratory-confirmed Bundibugyo virus disease (BDBV) imported case, or sustained local transmission (at least one onward generation), in each unaffected land-border neighbour. It does not forecast either source country.

* `forecast_date`: 2026-08-03 (the supplied UTC run date).
* `source_countries`: `DRC;Uganda`, as prescribed by the task's affected-country frame. The latest spread summary reports that Uganda declared its episode over on 28 July; this sharply downweights Uganda-mediated routes, but the prescribed source/target union is retained for this run.
* `anchor_date`: 2026-08-01. This is the latest reliable affected-country numeric observation: the DRC INSP-lineage daily series has 3,748 cumulative confirmed cases and 1,657 cumulative confirmed deaths on that date. Uganda's latest numeric update is 28 July (20 cumulative confirmed cases and two deaths), unchanged from 17 July, and is older.
* The newest WHO African-region situation-report date represented in the context summary is Sunday 26 July. That establishes Sunday as the reporting week-ending convention. The four next Sundays after 3 August are 9, 16, 23 and 30 August, at 8, 15, 22 and 29 days from the anchor.
* The land-neighbour union supplied in the task, excluding source countries, is: Republic of the Congo, Central African Republic (CAR), South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya. France and Germany are excluded: the spread summary describes an imported physician and a medical evacuation, respectively, but neither is a land-border neighbour. DRC and Uganda never appear as target rows.

## Evidence read and how it was used

All figures below are from repository files read for this run.

* `data/processed/DRC_numerical_data_daily.csv`: DRC increased from 3,200 confirmed cases and 1,405 deaths on 25 July to 3,748 and 1,657 on 1 August. Hand subtraction gives 548 additional confirmed cases and 252 deaths in seven days; this is a source-hazard indicator, not a case projection.
* `data/processed/uganda/numerical_data_uganda_cases.csv` and `data/processed/uganda/numerical_data_uganda_numerical_values.csv`: 20 cumulative confirmed cases, two deaths, 15 imported and five local cases, with no updated increase through 28 July. `data/spread-summaries/spread_summary.json` states Uganda's last confirmed case was 21 June (a truck driver on the DRC--Uganda international route) and its Ministry of Health declared the episode over on 28 July. This is a realized DRC-to-Uganda importation and onward-transmission precedent, but also evidence of containment.
* `data/spread-summaries/spread_summary.json`: DRC remained active, with 74 new confirmed cases in Ituri, North Kivu and Haut-Uélé in reporting cumulative through 31 July. It records active Ariwara (last explicitly supported confirmation 20 July) and Aru (22 July), while the country-level latest confirmation is 31 July.
* `data/context-summaries/context_summary.json`: WHO's 26 July assessment was Very High risk in DRC, owing to sustained transmission, rising mortality, five-province expansion, and the Bunia--Rwampara--Mongbwalu--Nizi corridor extending into Haut-Uélé. WHO assessed land-border countries High risk because of intense movement, porous borders, insecurity and expanding distribution; it separately rated South Sudan High risk through DRC--Eastern Equatoria mobility corridors. The file identifies Ariwara near South Sudan and Uganda as a trade/movement location, mining-linked movement towards Uganda, uncontrolled movement of ill people/bodies and border points, and severe source surveillance gaps (Haut-Uélé alert data unavailable on 1 August; Ituri burial data reported by only 13 of 32 zones).
* `data/raw/bdbv2026_mobility_data/data/cross-border-movements/README.md` and `processed/cross_border__poe_passengers__static.csv`: the selected Uganda-side PoEs, which are not a complete inventory or a time series, record mean daily entrants to Uganda of 448 from Ariwara, 566 from Aru, 264 from Boga, 1,308 from Kamango, 593 from Mahagi and 1,047 from Mutwanga. They substantiate a large DRC--Uganda exposure corridor only; they are not assumed to measure flow into another country.
* `data/npi-summaries/npi_summary.json` and `data/pharma-summaries/pharma_summary.json`: DRC had PoE screening/cross-border surveillance and 80.1% contact follow-up on 1 August (13,988/17,472). However, source response limitations persist: in North Kivu occupancy was 128.4% on 1 August, despite overall DRC occupancy of 65.7%. Uganda used entry/exit screening including unofficial crossings, contact follow-up, isolation and cross-border transport restrictions; Rwanda applied a recent-travel restriction. These are counterweights, not zero-risk guarantees.
* `data/web_research/acceptance_summary.json`, `effectiveness_summary.json`, `other_findings_summary.json`, and `flexible_summary.json`: secondary supporting summaries describe DRC care avoidance/safe-burial resistance, about 77% monitored contacts in late July, response-workforce disruption, and Uganda's rapid containment capacity. They inform uncertainty and are not used to supersede INSP/WHO source figures.
* `data/processed/README_bdbv2026_mobility_data.md`: the wider mobility products are internal DRC relocation/connectivity data or static routing, not target-country cross-border volumes; their stated coverage limitation is why unmeasured country rankings below are structural priors.

## Probability assessment

Values are expert-elicited, cumulative probabilities of **detection by** each listed Sunday, not fitted-model outputs. They rise with time and local transmission stays below importation because an onward generation must occur and be observed. A country-specific connection/distance judgment not directly supported by the evidence above is explicitly labelled a **structural prior**.

| Target | Imported +1 / +2 / +3 / +4 | Local transmission +1 / +2 / +3 / +4 | Assessment |
|---|---|---|---|
| Republic of the Congo | .01 / .02 / .02 / .03 | .01 / .01 / .01 / .01 | **Structural prior:** DRC adjacency but no current western focus, measured corridor, or target-control information in the files; only a low tail from the growing source outbreak. |
| CAR | .06 / .10 / .15 / .20 | .01 / .02 / .04 / .06 | Current Haut-Uélé transmission/surveillance gaps increase northern exposure. **Structural prior:** proximity to that northern/eastern DRC activity is greater than for western/southern borders; no measured CAR corridor or specific readiness evidence was supplied. |
| South Sudan | .12 / .20 / .28 / .36 | .03 / .06 / .10 / .15 | Highest: WHO specifically calls South Sudan High risk via affected DRC--Eastern Equatoria corridors; active Ariwara is near South Sudan/Uganda and has trade/movement. Improved South Sudan repeat readiness is a counterweight. |
| Rwanda | .10 / .16 / .23 / .30 | .02 / .04 / .07 / .10 | Source evidence identifies highly connected, border-adjacent North Kivu transmission and severe IPC gaps. **Structural prior:** this supports elevated Rwanda exposure; Rwanda's reported recent-travel restriction moderates it. |
| Burundi | .03 / .05 / .08 / .11 | .01 / .01 / .02 / .03 | **Structural prior:** eastern DRC adjacency confers a non-zero route, but no currently active South Kivu focus, Burundi-specific flow or preparedness evidence was read. |
| Tanzania | .05 / .08 / .12 / .17 | .01 / .02 / .04 / .06 | **Structural prior:** adjacency to both source-country frame members creates more pathways than Burundi, while Uganda's ended episode and Tanzania's improved repeat readiness reduce risk. No direct contemporaneous corridor is measured. |
| Zambia | .01 / .02 / .03 / .05 | .01 / .01 / .01 / .02 | **Structural prior:** DRC adjacency but named active foci are remote from the southern border; no Zambia-specific corridor/readiness input was found. |
| Angola | .01 / .01 / .02 / .03 | .01 / .01 / .01 / .01 | **Structural prior:** the western border is remote from named eastern/northeastern foci; improved Angolan repeat readiness is a further counterweight. |
| Kenya | .02 / .04 / .06 / .09 | .01 / .01 / .02 / .03 | **Structural prior:** Kenya's route is via Uganda rather than DRC. Uganda's declaration of outbreak end and documented controls keep this below direct DRC-border targets, despite WHO's border-region risk assessment. |

## Aggregate arithmetic (manual)

For each event and horizon, the CSV uses the requested approximate-independence calculation over the nine targets: `P(ANY_NEIGHBOUR) = 1 - product(1 - p_i)`. This is only an approximation: a regional worsening, shared routes, and common response constraints make risks correlated.

| Event | +1 complement product | +2 complement product | +3 complement product | +4 complement product |
|---|---:|---:|---:|---:|
| imported_case | .652349050 | .477609191 | .334090700 | .215349846 |
| local_transmission | .886021320 | .824189754 | .718829115 | .610881644 |

Thus the unrounded aggregates are `.347650950, .522390809, .665909300, .784650154` for imported case and `.113978680, .175810246, .281170885, .389118356` for local transmission; the CSV rounds them to `.35, .52, .67, .78` and `.11, .18, .28, .39`.

Worked imported +4 calculation by hand: `(.97)(.80)(.64)(.70)(.89)(.83)(.95)(.97)(.91) = .215349846`; `1 - .215349846 = .784650154`, written as `0.78`.

## Self-check and monitoring

The CSV contains 80 data rows: nine neighbours x two events x four horizons (72) plus eight `ANY_NEIGHBOUR` rows. Every value is in [0,1], each series is non-decreasing, and local transmission never exceeds imported case. Each aggregate is between the maximum component probability and the component sum at its event/horizon; its displayed two-decimal result comes after the hand calculation above.

Leading indicators: new or more recent cases in Ariwara/Aru, Haut-Uélé and North Kivu; DRC contact follow-up, alert/investigation and burial-reporting completeness; PoE alerts, informal-crossing and truck-route signals; and target-country testing/isolation/readiness updates, especially in South Sudan, Rwanda, CAR and Tanzania. The key uncertainty is under-ascertainment in an insecure, mistrust-affected source outbreak plus sparse target-specific flow and readiness data. Consequently, distance, adjacency and unmeasured corridor rankings are structural priors; these estimates concern an **observed** event, so target surveillance affects the probability as well as infection importation.
