# Cross-border BDBV spillover forecast — 11 August 2026

## Scope and time frame

This is a population-level forecast of the probability that a neighbour **officially observes** a confirmed BDBV importation, and that it observes sustained local transmission (at least one onward generation), by each weekly Sunday ending.  It is not a forecast for either source country and it does not make operational recommendations.

* Forecast date: **2026-08-11** (frozen issue time: 2026-08-11T20:16:00Z).
* Affected source countries: **DRC; Uganda**.  Uganda remains in the prescribed affected-country source set, although its completed outbreak episode was declared over on 28 July; this means it is a much weaker current source than DRC.
* Anchor: **2026-08-09**, the latest reliable affected-country surveillance date.  The DRC daily time series reports 4,381 cumulative confirmed cases, 2,011 cumulative deaths, and 704 people in isolation on that date.  Uganda's newest numerical update is 28 July (20 cumulative confirmed cases, zero active contacts under follow-up); the spread summary records the 28 July declaration that its prior imported-and-linked episode was over.
* Reporting week-endings: 16, 23 and 30 August, and 6 September 2026.  These are the next Sundays after issue date; the newest Africa CDC situation-report material in the context summaries is dated 8–9 August, consistent with a Sunday reporting-week convention.

The derived land-neighbour set is **Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya**: the union of DRC and Uganda land neighbours after removing DRC and Uganda themselves.  France and Germany are excluded because the repository records isolated medical-evacuation importations, not land adjacency; no non-neighbour is a forecast target.

## Evidence used

All current-outbreak quantities below come from the frozen repository, not from the web.

* `data/processed/DRC_numerical_data_daily.csv`, latest row 2026-08-09; `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, latest row 2026-07-28; and `data/processed/uganda/numerical_data_uganda_cases.csv`.  These establish the anchor and current source-country status.
* `data/spread-summaries/spread_summary.json`, reports through 9 August.  DRC was active in 53 health zones in five provinces by 7 August, with active recent cases in Ituri, North Kivu, Haut-Uélé and Tshopo; Uganda's latest case was 21 June and its episode was declared over 28 July.
* `data/context-summaries/context_summary.json` and `data/npi-summaries/npi_summary.json`, reports through 9 August.  WHO assessed DRC's national risk as Very High (2 August), border-sharing countries as High (7–14 June), and South Sudan as High for importation along the Eastern Equatoria corridor (26 July).  The same evidence records dense Ituri/North Kivu mobility, porous and uncontrolled crossings, insecurity, and incomplete surveillance and contact follow-up, alongside DRC screening and cross-border surveillance activity.  It also records readiness reassessments and improvements for Angola, Kenya, Rwanda, South Sudan, Tanzania and Zambia as of 2 August.
* `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv` and `data/processed/README_bdbv2026_mobility_data.md`.  The seven observed Uganda-entry PoEs total 4,357 mean daily passengers (30,500 weekly); Kamango (1,308/day) and Mutwanga (1,047/day), plus Ariwara, Aru and Mahagi, directly locate substantial DRC–Uganda corridor exposure.  These are static, partial PoE estimates, not a contemporaneous forcing series or a complete border census.
* The same README and Flowminder short-trip files identify the Bunia/Mongbwalu/Rwampara and Beni/Butembo/Katwa connected corridors and their limitations (privacy-protected estimates, non-exhaustive destination shares, and no individual trajectories).
* `data/web_research/effectiveness_summary.json` and `data/web_research/flexible_summary.json` provide contextual calibration only: Uganda's earlier containment and ongoing surveillance temper onward-transmission risk, while its porous unofficial crossings keep reintroduction plausible.

External high-level contextual sources already catalogued in the repository (not used for current-outbreak counts):

* Flowminder Foundation, *Population movements to and from affected health zones*, published 29 June 2026, accessed 27 July 2026: https://www.flowminder.org/resources/publications-reports/drc-reports-publications/population-movements-to-and-from-affected-health-zones-based-on-privacy-secure-analysis-of-mobile-operator-data-from-vodacom-congo-drc-29-june-2026
* Imperial College London MRC GIDA, *Report on the DRC Ebola outbreak*, 18 May 2026, retrieved 18 May 2026: https://www.imperial.ac.uk/mrc-global-infectious-disease-analysis/research-themes/preparedness-and-response-to-emerging-threats/report-ebola-18-05-2026/
* Nature Health geographic-spread analysis, published 17 July 2026, accessed 27 July 2026: https://www.nature.com/articles/s44360-026-00178-y.  It supports treating travel duration and source-population assumptions as material uncertainty rather than converting mobility directly into case probability.
* WHO IHR Emergency Committee temporary recommendations, published 22 May 2026, accessed in the repository: https://www.who.int/news/item/22-05-2026-first-meeting-of-the-ihr-emergency-committee-regarding-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo-and-uganda-2026-temporary-recommendations

No model script was used.  This is an evidence-informed, transparent judgement forecast: a common rising four-week cumulative curve was scaled by documented source proximity and corridor exposure, then reduced for distance from recent active transmission and reported readiness/PoE controls.  The multipliers and probability levels are **structural priors**, not fitted epidemiological parameters.

## Country-level assessment and assigned probabilities

Probabilities below are cumulative from the anchor through +1, +2, +3 and +4 weeks, respectively, in the order in the CSV as `imported_case / local_transmission`.

| Neighbour | Importation | Local transmission | Main drivers |
|---|---:|---:|---|
| Republic of the Congo | 0.01, 0.02, 0.03, 0.04 | 0.01, 0.01, 0.01, 0.02 | **Structural prior:** a DRC land border but geographically remote from the currently active eastern/northeastern foci; no repository evidence of a current linked corridor. |
| Central African Republic | 0.02, 0.04, 0.06, 0.08 | 0.01, 0.01, 0.02, 0.03 | **Structural prior:** northern DRC border is closer to Haut-Uélé than western/southern borders, but no documented active cross-border corridor to CAR; recent Haut-Uélé extension makes risk non-zero. |
| South Sudan | 0.11, 0.20, 0.29, 0.37 | 0.04, 0.08, 0.12, 0.16 | Highest risk.  WHO specifically assessed High importation risk along the DRC–Eastern Equatoria corridor; Ariwara is a strategic trade/movement location near South Sudan and Uganda, and active Ituri/Haut-Uélé transmission and mobility raise exposure.  Readiness is a partial counterweight. |
| Rwanda | 0.09, 0.17, 0.24, 0.31 | 0.03, 0.06, 0.09, 0.12 | Active, highly connected North Kivu (Beni/Butembo/Katwa) and documented eastern-DRC mobility support a high corridor prior.  It is lower than South Sudan because the current most intense documented Ituri corridor is more directly oriented to Uganda/South Sudan; improved readiness and restrictions temper establishment. |
| Burundi | 0.05, 0.10, 0.14, 0.18 | 0.02, 0.03, 0.05, 0.07 | Direct DRC-border structural exposure and regional corridor connectivity, but the documented South Kivu episode is ended and there is no current repository evidence of a Burundi-directed active corridor.  UNHCR preparedness coverage is a counterweight. |
| Tanzania | 0.07, 0.13, 0.19, 0.25 | 0.02, 0.05, 0.07, 0.10 | Direct regional exposure to both source-country network and eastern-DRC travel corridors; no documented current Tanzania-specific active-focus linkage.  Repeat readiness assessment is a counterweight. |
| Zambia | 0.03, 0.05, 0.08, 0.10 | 0.01, 0.02, 0.03, 0.04 | **Structural prior:** DRC land border but far from the documented active eastern/northeastern foci; limited current route evidence.  Improved readiness lowers establishment relative to importation. |
| Angola | 0.01, 0.02, 0.03, 0.04 | 0.01, 0.01, 0.01, 0.02 | **Structural prior:** DRC land border, but remote from current active foci and no documented current linked mobility corridor.  Readiness reassessment is a modest counterweight. |
| Kenya | 0.04, 0.07, 0.10, 0.13 | 0.01, 0.02, 0.03, 0.05 | Exposure is chiefly indirect through Uganda, whose own episode is over but which remains at High reintroduction risk and has high-volume DRC entry corridors.  This two-step route and Uganda's surveillance/containment history keep Kenya well below direct eastern-DRC neighbours. |

The `local_transmission` curves are deliberately below importation everywhere.  They reflect the further conditions required after detection and the documented response/readiness counterweights; they do not imply that an imported case has a fixed conditional probability of onward spread.

## Aggregate, checks, and uncertainty

For each event and horizon, `ANY_NEIGHBOUR` is calculated from unrounded country values as `1 - product(1 - p_i)`, assuming approximate independence across country observations.  The output values (rounded to two decimals) are 0.36, 0.58, 0.72 and 0.82 for importation, and 0.15, 0.26, 0.36 and 0.47 for local transmission.  This calculation is mechanically within the maximum individual probability and the sum of individual probabilities at every horizon.  Independence is only an approximation: a regional surge, changes in movement restrictions, or correlated surveillance failures would positively correlate country risks, so this aggregate should not be interpreted as a calibrated regional probability.

Validation of `forecasts/spread/2026-08-11_full.csv`: 80 rows = 9 neighbours × 2 events × 4 horizons plus 8 aggregate rows; exact required header; probabilities are in [0,1] and two-decimal; each country/event curve is non-decreasing; local transmission never exceeds importation; and the aggregate passes the stated bounds.

Leading indicators to watch are: newly confirmed cases or newly affected zones in Aru/Ariwara/Mahagi and the North Kivu corridor; the direction and completeness of alerts, contact follow-up, and community-death reporting; changes in cross-border traveller screening/alerts and market or corridor restrictions; and new official reports from South Sudan, Rwanda, Tanzania, Burundi, or Kenya.  Key uncertainties are substantial under-ascertainment and revisions in DRC data, incomplete and static mobility coverage, undocumented informal crossings, spatial imprecision of mapped PoEs, and the fact that a reported event depends on detection as well as occurrence.
