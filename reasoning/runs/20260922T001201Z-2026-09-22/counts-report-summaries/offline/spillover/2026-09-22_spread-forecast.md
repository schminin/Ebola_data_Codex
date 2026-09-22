# BDBV cross-border spillover forecast — 2026-09-22

## Scope and definitions

This is a non-actionable, population-level forecast of **observed** cross-border spillover of Bundibugyo virus disease (BDBV). The stipulated affected source countries are `DRC;Uganda`; they are not targets and do not appear in `neighbour_country` rows. `imported_case` is the cumulative probability of at least one officially confirmed BDBV case being detected in the named neighbour by the horizon. `local_transmission` is the cumulative probability that an importation has established at least one onward generation by then.

The values are evidence-adjusted structural priors, not fitted transmission parameters. No operational biological, diagnostic, clinical, or treatment material was used.

## Evidence read and anchor

All epidemiological inputs below trace to repository files read for this run.

* `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`: latest reliable DRC observation is **2026-09-19**, with **7,672 cumulative confirmed cases**, 3,699 confirmed deaths, 1,879 recoveries, and 886 suspected cases in isolation. Confirmed cases increased from 7,200 on 12 September to 7,672 on 19 September: hand subtraction, `7,672 − 7,200 = 472` in seven reporting intervals. Metadata identifies the INSP-backed series and confirms 19 September as its latest date/value.
* `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`: the latest Uganda entry is 28 July, with 20 confirmed cases and two deaths; the numerical snapshot records 15 imported and five local cases. The repository context records that Uganda's outbreak was declared over on 28 July. Per the task frame, Uganda is nevertheless retained as a source country, as regional precedent/source context rather than a current source-side incidence signal.
* `data/spread-summaries/spread_summary.json` and `data/spread-summaries/screened_reports.json`: screened through the INSP 19 September report. Active spread includes a first reported Dungu health-zone case in Haut-Uélé on 18 September; the summary states that Dungu borders South Sudan and calls for strengthened cross-border surveillance. It also records continuing active North Kivu locations, a recent new Sud Ubangi province event associated with extensive public river travel through active provinces, and sustained geographic expansion.
* `data/context-summaries/context_summary.json` and `data/context-summaries/screened_reports.json`: among the countervailing and uncertainty evidence, 19 September national contact follow-up was 79.9%, below the cited 85% threshold, with weak performance in Haut-Uélé (73.6%), Ituri (79.2%), and North Kivu (81.4%). The summary records low point-of-entry/control coverage in Bas-Uélé (16 of 41 active on 16 September) and repeated low entry of alerts at Rwampara and Bunia on 19 September.
* `data/npi-summaries/npi_summary.json` and `data/npi-summaries/screened_reports.json`: recent counterweights include North Kivu triage and WASH support, risk communication and community outreach in Sud Ubangi, and two pre-triage units installed in Bas-Uélé on 19 September. These measures lower the local-establishment priors relative to importation; uneven coverage and reporting prevent treating them as complete protection.
* `data/pharma-summaries/pharma_summary.json` and its screened-report index were read for completeness; no material from them is used in the risk assessment.
* `reasoning/2026-09-15_spread-forecast.md` and `prior_forecasts/spread/2026-09-15.csv` were read solely as prior solutions for calibration. Their probabilities were not copied; this forecast uses the newer 19 September anchor and the new Dungu evidence.

`anchor_date = 2026-09-19`. The context-summary report history includes WHO weekly periods ending Sunday (including 7–13 September), consistent with the task's Sunday reporting-week convention. With `forecast_date = 2026-09-22`, the next four Sunday week-endings are:

| Horizon | Horizon date | Days from anchor |
|---|---|---:|
| +1 | 2026-09-27 | 8 |
| +2 | 2026-10-04 | 15 |
| +3 | 2026-10-11 | 22 |
| +4 | 2026-10-18 | 29 |

## Neighbour set

The union of DRC and Uganda land-border neighbours, excluding the source countries, is:

`Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya`.

`ANY_NEIGHBOUR` is an aggregate target only. DRC and Uganda are excluded from target rows because they are sources. France and Germany are excluded because they are not land-border neighbours; isolated imported or medically evacuated cases do not alter this geographic set. Geography is used only to enumerate the set; the risk ordering below uses the repository evidence or a labelled structural prior.

## Country assessment and assigned probabilities

Values are ordered `+1, +2, +3, +4`. Every country-specific value is an evidence-adjusted **structural prior** because the reviewed repository summaries contain no current confirmed event series for these nine target countries.

| Neighbour | Imported case | Local transmission | Assessment |
|---|---|---|---|
| South Sudan | 0.15, 0.24, 0.33, 0.40 | 0.04, 0.09, 0.15, 0.22 | Highest prior. A newly affected Dungu zone borders South Sudan, and current Haut-Uélé surveillance/control gaps increase the chance that a crossing would be missed or detected late. Local establishment remains lower because it requires onward spread and border preparedness is a counterweight. |
| Rwanda | 0.11, 0.18, 0.26, 0.33 | 0.03, 0.06, 0.11, 0.16 | High direct-adjacency structural prior supported by active North Kivu transmission and continuing regional movement. Recent North Kivu response measures reduce, but do not remove, local-establishment risk. |
| Central African Republic | 0.08, 0.14, 0.20, 0.26 | 0.02, 0.04, 0.07, 0.10 | Northern DRC spread and observed multi-province movement support an elevated structural prior. The current evidence is less direct for a CAR-facing route than for South Sudan, so it is lower. |
| Burundi | 0.07, 0.12, 0.17, 0.22 | 0.02, 0.03, 0.05, 0.08 | Direct-adjacency and regional-movement prior, but current documented activity is concentrated farther north/east than a Burundi-facing focus. |
| Tanzania | 0.05, 0.09, 0.14, 0.18 | 0.01, 0.02, 0.04, 0.06 | Moderate connectivity prior; no current Tanzanian event or direct active route is recorded in the reviewed summaries. |
| Kenya | 0.05, 0.09, 0.13, 0.17 | 0.01, 0.02, 0.04, 0.06 | Moderate connectivity through the Uganda/eastern regional network, counterbalanced by preparedness and no current Kenyan event. |
| Zambia | 0.03, 0.06, 0.09, 0.12 | 0.01, 0.02, 0.03, 0.04 | Lower structural prior: there is land adjacency but no current Zambia-facing transmission route or target event in the evidence read. |
| Angola | 0.02, 0.04, 0.07, 0.09 | 0.01, 0.01, 0.02, 0.03 | Low prior because current active evidence is concentrated in northern/eastern DRC, without an Angola-facing event or named route. |
| Republic of the Congo | 0.02, 0.04, 0.06, 0.08 | 0.01, 0.01, 0.02, 0.03 | Lowest prior: no direct current Republic of the Congo-facing route or target event is recorded. The non-zero value is a structural allowance for regional movement, westward multi-province spread, and incomplete surveillance. |

The sequences are cumulative and non-decreasing. Local transmission is below imported-case probability in every corresponding cell.

## ANY_NEIGHBOUR calculation (hand arithmetic)

For each event/horizon, the requested approximate-independence convention is applied across the nine country probabilities:

`ANY_NEIGHBOUR = 1 − product(1 − p_i)`.

This is a calculation convention, not an assumption that risks are truly independent. A shared surge, common mobility corridor, or common reporting failure would positively correlate country risks.

| Event/horizon | Hand-calculated no-event product | 1 − product | CSV value | Max p / sum p |
|---|---:|---:|---:|---:|
| imported +1 | 0.98×0.92×0.85×0.89×0.93×0.95×0.97×0.98×0.95 = 0.5442 | 0.4558 | 0.46 | 0.15 / 0.58 |
| imported +2 | 0.96×0.86×0.76×0.82×0.88×0.91×0.94×0.96×0.91 = 0.3383 | 0.6617 | 0.66 | 0.24 / 1.00 |
| imported +3 | 0.94×0.80×0.67×0.74×0.83×0.86×0.91×0.93×0.87 = 0.1959 | 0.8041 | 0.80 | 0.33 / 1.45 |
| imported +4 | 0.92×0.74×0.60×0.67×0.78×0.82×0.88×0.91×0.83 = 0.1163 | 0.8837 | 0.88 | 0.40 / 1.85 |
| local +1 | 0.99×0.98×0.96×0.97×0.98×0.99×0.99×0.99×0.99 = 0.8505 | 0.1495 | 0.15 | 0.04 / 0.16 |
| local +2 | 0.99×0.96×0.91×0.94×0.97×0.98×0.98×0.99×0.98 = 0.7348 | 0.2652 | 0.27 | 0.09 / 0.29 |
| local +3 | 0.98×0.93×0.85×0.89×0.95×0.96×0.97×0.98×0.96 = 0.5738 | 0.4262 | 0.43 | 0.15 / 0.49 |
| local +4 | 0.97×0.90×0.78×0.84×0.92×0.94×0.96×0.97×0.94 = 0.4330 | 0.5670 | 0.57 | 0.22 / 0.73 |

Products are rounded to four decimal places for display; CSV probabilities are rounded to two decimals.

## Leading indicators and uncertainty

Watch for officially confirmed cases and last-case dates in Dungu/Haut-Uélé and other northern/eastern DRC zones, newly affected DRC health zones, public river/overland movement linked to affected areas, and whether point-of-entry alerts and contact-follow-up completeness recover. Also watch for any confirmed target-country case, which would constitute the observed imported-case event rather than a forecast revision.

Key uncertainty is that target countries have no current event series in the reviewed repository data, so country values are structural priors rather than fitted rates. National DRC counts do not resolve border-specific exposure; late reports may be revised; and incomplete point-of-entry/control reporting means both source-side movement and target-side detection can be under-observed. The aggregate can understate joint risk when a common regional shock raises several country risks together.

## Self-check

The CSV has the requested header, nine neighbours plus `ANY_NEIGHBOUR`, 80 data rows (8 per target), and two-decimal probabilities within [0,1]. Every country/event sequence is non-decreasing; `local_transmission ≤ imported_case` throughout; and every aggregate lies between the corresponding country maximum and sum, including after rounding. DRC and Uganda occur only as source countries, never as `neighbour_country` rows.
