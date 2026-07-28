# BDBV cross-border spillover forecast — 28 July 2026

## Scope, date, and geography

This is a frozen-data, offline estimate of the probability that an **unaffected land-border neighbour** observes a laboratory-confirmed Bundibugyo virus disease (BDBV) importation, or established onward transmission, by each reporting week-ending. It is not a forecast for the source countries.

* `forecast_date`: 2026-07-28 (supplied run context).
* `source_countries`: `DRC;Uganda`. DRC is active. Uganda is silent but not yet ended, and is retained as an affected source country under the task definition.
* `anchor_date`: 2026-07-25. This is the latest reliable affected-country observation: the INSP-lineage DRC numerical series is current to this date; Uganda's is current to 2026-07-21.
* The WHO African-region reports represented in the context summary are weekly Sunday reports (including 2026-07-19). Therefore the next four week-endings on/after 28 July are Sundays 2026-08-02, 2026-08-09, 2026-08-16 and 2026-08-23: respectively 8, 15, 22 and 29 days after the anchor.
* Neighbour set, using the supplied static land geography: Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya. The union of DRC and Uganda neighbours excludes the two affected source countries. France and Germany are excluded: the spread summary records imported/medical-evacuation events, but they are not land-border neighbours.

## Repository evidence read

### Source hazard and outbreak status

* `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json` are the most current DRC numerical source. At the 25 July anchor DRC had **3,200 cumulative confirmed cases** and **1,405 cumulative confirmed deaths**. On 19 July the equivalent figures were 2,423 and 967; hand subtraction gives a six-day increase of **777 confirmed cases** and **438 confirmed deaths**. These are source-hazard indicators only, not projected counts.
* `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, `data/processed/uganda/numerical_data_uganda_cases.csv`, and its metadata are current to 21 July. They show 20 cumulative confirmed cases, two deaths, 15 imported and five local cases, with no newly confirmed case from 10--21 July.
* `data/spread-summaries/spread_summary.json` identifies DRC as active through 25 July in five provinces and 48 health zones. Active Ituri, North Kivu, and Haut-Uélé all have latest confirmations on 25 July. It also identifies active Ariwara in Ituri (last confirmation 20 July), while Uganda's last confirmed case was 21 June; Uganda had entered but not completed its 42-day end-of-outbreak countdown. Uganda's episode followed DRC-to-Uganda care-seeking importations, with linked driver and health-worker infections.

### Movement, controls, and regional assessment

* `data/context-summaries/context_summary.json` records WHO's 19 July assessment of Very High national risk in DRC and High risk for countries sharing land borders with DRC and Uganda, citing intense movement, porous borders, insecurity and the expanding outbreak. It reports that Ariwara is a strategic trade/movement location near South Sudan and Uganda; Ituri mining movement is toward Uganda; Bunia is a commercial/cross-border hub; and North Kivu transmission includes highly connected, border-adjacent centres.
* `data/raw/bdbv2026_mobility_data/data/cross-border-movements/README.md` and `processed/cross_border__poe_passengers__static.csv` document a measured DRC--Uganda corridor only: seven selected PoEs, not a complete crossing inventory. Ariwara/Odramacaku and Aru/Vurra average 448 and 566 passengers per day entering Uganda. This is direct support for the eastern corridor and is **not** extrapolated as a measured flow to other countries.
* The same context summary reports improved repeat readiness assessments in Angola, South Sudan and Tanzania, but an average operational readiness score of 58% for Priority 1/2 countries. It also reports delayed detection/access, insecurity, and below-target contact follow-up as reasons for DRC's Very High risk.
* `data/npi-summaries/npi_summary.json` records DRC PoE/point-of-control screening and cross-border surveillance. It documents stronger concrete controls in Uganda: entry/exit screening at official and unofficial crossings, targeted surveillance, restrictions on cross-border transport and increased patrols. It also records a Rwandan restriction for recent travellers from DRC, Uganda or South Sudan. These measures reduce, but do not eliminate, exposure through porous/informal crossings.
* `data/pharma-summaries/pharma_summary.json` describes expanding DRC isolation/treatment capacity. `data/web_research/acceptance_summary.json`, `effectiveness_summary.json`, and `other_findings_summary.json` identify countervailing source-side risks: low trust/avoidance of testing and safe-burial resistance; roughly 77% contact monitoring against a stated 95% need; and continued Ituri response-workforce disruption reported on 25 July. These secondary summaries inform uncertainty and do not replace INSP/WHO figures.
* `data/web_research/flexible_summary.json` independently supports that early DRC--Uganda cases were health-care-associated importations and cautions that exportation inference is sensitive to travel behaviour and the source population. It also records WHO's PHEIC determination and response financing/cross-border-coordination context.

No repository source read reports a current BDBV importation into any of the nine target countries. The Uganda episode is used only as a realized route/containment precedent; it is not a target-row event.

## Probability elicitation

The values are judgemental, cumulative probabilities of **detection by** each Sunday, not a fitted model. `local_transmission` requires at least one onward generation after an importation, so it is kept below `imported_case`. Where the data contain no country-specific corridor or preparedness evidence, the geography/connectivity statement is explicitly a **structural prior**.

| Target | Imported case +1/+2/+3/+4 | Local transmission +1/+2/+3/+4 | Drivers and counterweights |
|---|---|---|---|
| Republic of the Congo | .01/.02/.02/.03 | .01/.01/.01/.01 | **Structural prior:** DRC-border adjacency but no current western-focus, direct corridor, or target-control evidence in the files read; a small tail remains because DRC is expanding. |
| Central African Republic | .05/.08/.12/.16 | .01/.02/.03/.05 | Recent active Haut-Uélé confirmations raise northern exposure. **Structural prior:** its DRC adjacency is more direct than remote western/southern borders; no measured CAR corridor/readiness was supplied. |
| South Sudan | .09/.15/.21/.28 | .03/.05/.08/.12 | Highest: active Ariwara is explicitly near South Sudan/Uganda with trade and movement, alongside source surveillance/access failures. Improved South Sudan readiness is a moderating counterweight. |
| Rwanda | .08/.13/.18/.23 | .02/.04/.06/.08 | Active, highly connected North Kivu is the direct source-side concern. **Structural prior:** North-Kivu/Rwanda adjacency and connectivity support elevated exposure; Rwanda's reported traveller restriction moderates it. |
| Burundi | .03/.05/.07/.09 | .01/.02/.02/.03 | **Structural prior:** eastern-DRC adjacency provides exposure, but no current South Kivu focus or target-specific corridor/control evidence was found. |
| Tanzania | .04/.07/.10/.14 | .01/.02/.03/.05 | **Structural prior:** dual DRC/Uganda adjacency creates potential exposure; silent Uganda and Tanzania's improved repeat readiness reduce it. No direct current corridor is measured. |
| Zambia | .01/.02/.03/.04 | .01/.01/.01/.02 | **Structural prior:** DRC adjacency but the named active foci are distant from the southern border; no Zambia-specific corridor/readiness evidence was read. |
| Angola | .01/.02/.02/.03 | .01/.01/.01/.01 | **Structural prior:** remote western DRC border relative to the named active eastern/northeastern foci; improved Angola readiness is a counterweight. |
| Kenya | .02/.03/.05/.06 | .01/.01/.02/.03 | **Structural prior:** exposure is via Uganda only. Uganda is silent and controls are documented, so risk is below direct DRC-border targets but non-zero under WHO's regional High assessment. |

The pronounced DRC six-day increase, continuing geographic activity, and reported response disruption justify a somewhat higher short-horizon common baseline than a static adjacency-only assessment. The low onward-transmission probabilities reflect the extra generation required and Uganda's demonstrated containment capacity, while its five linked local cases demonstrate that onward spread cannot be treated as zero.

## Aggregate arithmetic — done by hand

I used the requested approximate-independence calculation across the nine target countries:

`P(ANY_NEIGHBOUR) = 1 - product_i(1 - p_i)`.

Independence is only an approximation: regional deterioration, shared corridors and response disruption correlate country risks. The complement products below were multiplied by hand before the CSV's two-decimal rounding.

| Event | +1 | +2 | +3 | +4 |
|---|---:|---:|---:|---:|
| imported_case complement product | .704251 | .548760 | .422276 | .309446 |
| imported_case, 1 - product | .295749 | .451240 | .577724 | .690554 |
| local_transmission complement product | .886021 | .824544 | .758258 | .660325 |
| local_transmission, 1 - product | .113979 | .175456 | .241742 | .339675 |

Worked example, imported +4: `(.97)(.84)(.72)(.77)(.91)(.86)(.96)(.97)(.94) = .309446`; consequently `1 - .309446 = .690554`, written as `0.69` in the CSV.

## Self-check

* The CSV has 80 data rows: nine neighbours × two events × four horizons (72), plus eight `ANY_NEIGHBOUR` rows; its header exactly matches the requested schema.
* All probabilities are in [0,1], are non-decreasing by horizon, and each local-transmission value is no greater than its corresponding imported-case value.
* The hand-computed aggregates lie between the maximum component and the component sum in each event/horizon; they use the unrounded product values above, then round to two decimals.
* There are no DRC or Uganda `neighbour_country` rows.

## Leading indicators and key uncertainties

Watch for: new confirmations or reduced days-since-last-case in Ariwara/Aru and North Kivu; changes in DRC contact follow-up, laboratory/reporting delay, safe-burial access, security, and workforce disruption; PoE volumes/alerts, informal-crossing detection and truck-route cases; and target-country testing, isolation and readiness updates, particularly in South Sudan, Rwanda, CAR and Tanzania.

The chief uncertainty is source under-ascertainment and operational disruption: access, trust, safety and contact follow-up are impaired. Country-specific cross-border volumes and operational readiness are sparse outside the documented Uganda corridor; all rankings based on relative distance from active foci, unmeasured connectivity, or adjacency are structural priors. These are probabilities of an **observed** case/transmission event, so target detection capacity affects the outcome as well as biological importation risk.
