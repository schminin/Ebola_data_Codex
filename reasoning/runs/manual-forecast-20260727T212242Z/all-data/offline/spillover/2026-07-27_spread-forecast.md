# BDBV cross-border spillover forecast — 27 July 2026

## Scope and timing

This is an offline, repository-only forecast of **observed** laboratory-confirmed BDBV importation and established onward transmission in the neighbouring countries of the currently affected countries. It is not a forecast for DRC or Uganda; neither appears as a forecast target.

* `forecast_date`: 2026-07-27 (the supplied run-context date).
* `source_countries`: `DRC;Uganda`. DRC was active and Uganda was silent but not yet declared ended, so both remain affected source countries as required by the task definition.
* Neighbour set (static land-border geography, supplied in the task): Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya. Removed from the union are the source countries themselves. France and Germany are excluded: the spread summary describes isolated imported/medevac events there, but neither is a land-border neighbour.
* `anchor_date`: 2026-07-25. This is the most recent reliable affected-country observation: the INSP-derived DRC numerical series is dated 25 July. Uganda's latest numerical values are dated 21 July, so they do not move the shared anchor later.
* WHO African-region situation reports in the context/spread summaries are dated on Sundays (including 2026-07-19); this supports Sunday as the reporting week-ending. The next four Sundays on or after 27 July are 2, 9, 16 and 23 August. They are 8, 15, 22 and 29 days after the anchor.

## Evidence read and interpretation

### Authoritative affected-country data

* `data/processed/DRC_numerical_data_daily.csv` (INSP lineage): on 2026-07-25 DRC reported 3,200 cumulative confirmed cases and 571 cumulative confirmed deaths. The same series had 2,423 confirmed and 469 deaths on 19 July: a manually computed six-day increase of 777 confirmed cases and 102 deaths. These cumulative figures are used only as source-hazard evidence, not as forecast counts.
* `data/processed/uganda/numerical_data_uganda_numerical_values.csv`: latest values (2026-07-21) are 20 cumulative confirmed cases, 2 deaths, 15 imported cases and 5 local cases. `data/processed/uganda/numerical_data_uganda_cases.csv` is also current to 21 July and has zero new confirmed cases from 10–21 July.
* `data/spread-summaries/spread_summary.json`: DRC remained active through 25 July (five provinces and 48 health zones); Ituri and North Kivu had confirmed cases on 25 July, Haut-Uélé had newly affected cases with latest confirmation 25 July, and Tshopo cases were linked to Nia Nia in Ituri. Ariwara, near South Sudan and Uganda, had a latest confirmed case on 20 July. Uganda's latest confirmed case was 21 June; the country was silent, after DRC-to-Uganda importations for care and linked infections in a driver and health workers, and had entered—not completed—the 42-day countdown.

### Spillover and response evidence

* `data/context-summaries/context_summary.json`: WHO assessed DRC national public-health risk as **Very High** on 19 July and the risk to countries sharing land borders with the affected countries as **High** (intense movement, porous borders, insecurity and geographical expansion). The same file identifies Ariwara as a trade/movement location near South Sudan and Uganda, notes Ituri mining/migrant movement toward Uganda and Bunia's commercial cross-border role, and reports 25-July contact-follow-up coverage of 75.6% (Ituri), 83.7% (North Kivu), 64.8% (Haut-Uélé), and 90.9% (Tshopo), all below the 95% target. It also records improved repeat readiness assessments in Angola, South Sudan and Tanzania.
* `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv` and its README: the seven selected Uganda–DRC PoEs estimated 4,357 daily / 30,500 weekly passenger entries to Uganda. Ariwara/Odramacaku and Aru/Vurra alone account for 448 and 566 mean daily entries, respectively. This is direct evidence of the DRC–Uganda corridor only; it is not extrapolated as a measured flow to other countries.
* `data/npi-summaries/npi_summary.json`: DRC had expanded PoE/point-of-control screening and cross-border surveillance, but Uganda’s controls are stronger and concrete: official and unofficial crossing screening, contact monitoring, quarantine/holding facilities, high-risk-district surveillance, and restrictions/patrols. Rwanda applied travel restrictions to travellers recently in DRC, Uganda or South Sudan. These are counterweights, not evidence that all movement is prevented.
* `data/pharma-summaries/pharma_summary.json`: DRC treatment capacity expanded, but is not assumed to stop exports; it is included as a modest countervailing control context. `data/web_research/acceptance_summary.json`, `effectiveness_summary.json`, and `other_findings_summary.json` reinforce the source-side concern: poor care-seeking/trust and safe-burial resistance, response-workforce strikes in Ituri through 25 July, and contact-tracing around 75–77%. These non-primary summaries do not override the INSP/WHO data.
* `data/web_research/flexible_summary.json`: the documented early DRC-to-Uganda health-care importations and the analysis of short-duration DRC–Uganda travel support a real export pathway; WHO's PHEIC determination and the cross-border coordination financing support the regional-response context. The source explicitly cautions that exportation-based inferences depend on travel behaviour and source population.

No source read reports a current BDBV importation into any of the nine forecast targets. The Uganda episode is therefore used as a realized *corridor* precedent, not counted as a target-country event or mechanically projected into other borders.

## Probability elicitation

These are judgemental, cumulative probabilities of detection by each Sunday, not a fitted transmission model. All values below are decimal probabilities before CSV formatting. The high regional WHO assessment establishes a common upward baseline; differentiation is deliberately driven by documented active-source proximity/corridor evidence where present. **Structural priors** are explicitly marked because the supplied evidence does not provide measured country-specific flows or preparedness for every border.

| Target | Imported case, +1/+2/+3/+4 | Local transmission, +1/+2/+3/+4 | Driver assessment |
|---|---|---|---|
| Republic of the Congo | .01/.01/.02/.02 | .01/.01/.01/.01 | **Structural prior:** DRC-border adjacency, but no active western-DRC focus, corridor, or target preparedness evidence was found; retain a small non-zero tail because DRC has widespread, expanding transmission. |
| Central African Republic | .04/.07/.10/.14 | .01/.02/.03/.04 | Active Haut-Uélé had confirmation on 25 July. **Structural prior:** its adjacency creates a more direct northern exposure than remote western/southern borders; no measured CAR corridor/readiness was found. |
| South Sudan | .08/.13/.18/.24 | .02/.04/.06/.09 | Highest direct evidence: active Ariwara is reported near South Sudan/Uganda with frequent trade and movement; DRC surveillance gaps/insecurity raise escape risk. Improved South Sudan readiness is a counterweight. |
| Rwanda | .07/.11/.15/.19 | .02/.03/.05/.07 | Active North Kivu had confirmation on 25 July. **Structural prior:** North-Kivu/Rwanda adjacency and regional commercial connectivity support high exposure. Rwanda's reported travel restrictions moderate the estimate. |
| Burundi | .03/.05/.06/.08 | .01/.01/.02/.03 | **Structural prior:** adjacency to the eastern DRC outbreak region, tempered by the fact that the South Kivu episode was ended (latest case 20 May); no target-specific corridor/control evidence was read. |
| Tanzania | .04/.06/.09/.12 | .01/.02/.03/.04 | **Structural prior:** exposure from DRC and Uganda borders, moderated by Uganda being silent and Tanzania's improved repeat readiness assessment. No direct current corridor measurement was supplied. |
| Zambia | .01/.02/.03/.04 | .01/.01/.01/.02 | **Structural prior:** DRC adjacency but current active foci are distant from the southern border; no Zambia-specific corridor/readiness evidence was found. |
| Angola | .01/.01/.02/.03 | .01/.01/.01/.01 | **Structural prior:** remote western DRC border relative to named active foci. Angola's improved repeat readiness assessment is a counterweight. |
| Kenya | .02/.03/.04/.05 | .01/.01/.02/.02 | **Structural prior:** exposure is through Uganda only; Uganda is silent and has strong documented controls, so this is below direct DRC-border targets but non-zero given the regional high-risk assessment. |

For every target, local-transmission probability is lower than imported-case probability. The relatively low local estimates reflect the requirement for an onward generation after importation, while not assuming zero because the realized Uganda episode included linked infections. Values are consciously kept interior at this short horizon.

## Aggregate arithmetic (done by hand)

For each event and horizon, I used the requested approximate-independence calculation across the nine targets:

`P(ANY_NEIGHBOUR) = 1 - product_i(1 - p_i)`.

This is an approximation, not an assertion that risks are truly independent: regional deterioration, shared movement systems, and response disruptions correlate them. The unrounded complement products and resulting aggregates are:

| Event | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|
| imported_case: product / 1-product | .727305 / .272695 | .599117 / .400883 | .479888 / .520112 | .371587 / .628413 |
| local_transmission: product / 1-product | .895155 / .104845 | .850494 / .149506 | .782984 / .217016 | .712133 / .287867 |

Example, imported +4: `(1-.02)(1-.14)(1-.24)(1-.19)(1-.08)(1-.12)(1-.04)(1-.03)(1-.05) = .371587`; thus `1 - .371587 = .628413`, written as `0.63` in the CSV. The displayed aggregates round to .27/.40/.52/.63 for importation and .10/.15/.22/.29 for local transmission.

## Checks

* CSV has the specified nine neighbours × two events × four horizons = 72 rows, plus eight `ANY_NEIGHBOUR` rows: 80 data rows, one header.
* All values are within [0,1], cumulative/non-decreasing, and every target's local-transmission probability is no greater than its importation probability.
* For each event/horizon, the aggregate is at least the largest component and no greater than the component sum (the exact unrounded products above were used before rounding).
* The source fields and target set contain no DRC or Uganda target row.

## Leading indicators and uncertainty

Watch: (1) new confirmed cases or declining days-since-last-case in Ariwara/Aru and North Kivu; (2) changes in DRC contact-follow-up, laboratory/reporting delay, safe-burial access, security, and workforce-strike status; (3) PoE volumes/alerts, informal-crossing detection, and truck-route cases; and (4) target-country alert testing, isolation and readiness updates, especially South Sudan, Rwanda, CAR and Tanzania.

The dominant uncertainty is source under-ascertainment: DRC reporting is provisional, contact follow-up is below target, and surveillance/access are disrupted. Country-specific flows and operational readiness are sparse outside the Uganda corridor; all relative rankings relying on adjacency, distance from named active foci, or unmeasured connectivity are structural priors rather than measured quantities. Observed-case risk also depends on target detection capacity, which is not uniformly documented here.
