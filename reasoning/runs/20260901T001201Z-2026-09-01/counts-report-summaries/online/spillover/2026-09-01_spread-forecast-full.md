# Four-week cross-border spillover forecast — 1 September 2026

## Scope and frame

This is a population-level forecast of an **officially confirmed and observed**
BDBV importation or an observed sustained local transmission event in a land
neighbour of an affected source country. It is not a forecast for either source
country and it is not a forecast of case counts.

* Forecast date: **2026-09-01** (UTC).
* Source countries: **DRC; Uganda**. Uganda remains in the source set specified
  for this run, although the in-repo summaries record its outbreak as declared
  over on 2026-07-28; its historical DRC-linked importations still inform
  regional connectivity and observed-event detection.
* Anchor: **2026-08-28**. The DRC numerical metadata identifies this as the
  newest internally consistent national numerical update (5,945 cumulative
  confirmed cases and 2,862 confirmed deaths). The later 29–30 August fallback
  rows contain impossible reversals/misplaced values, so they were excluded as
  unreliable. Uganda's frozen dashboard series ends 2026-07-28 (20 confirmed
  cases); it supplies no newer active-source signal.
* Weekly Sunday horizons: +1 **2026-09-06** (9 days from anchor), +2
  **2026-09-13** (16), +3 **2026-09-20** (23), and +4 **2026-09-27** (30).
  The Sunday convention is consistent with the weekly WHO report dates
  represented in the context summaries.

The derived target set is the union of DRC and Uganda land neighbours less the
two sources: **Republic of the Congo, Central African Republic, South Sudan,
Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya**. France and Germany are
excluded because the summary records them as travel-related events, not
land-border neighbours. DRC and Uganda do not appear as targets.

## Evidence register

No current-outbreak figure was obtained from the web; this forecast uses the
frozen repository inputs only.

| Source and date | Use |
| --- | --- |
| `data/processed/DRC_numerical_data_daily.csv`, 2026-08-28; provenance in `data/processed/DRC_numerical_data_daily_metadata.json` | Anchor, continued high national activity, and rejection of the corrupted 29–30 August fallback values. The metadata gives the upstream processed-series URL: <https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv>. |
| `data/processed/uganda/numerical_data_uganda_cases.csv` and `numerical_data_uganda_metadata.json`, dashboard as-of 2026-07-28 | Historical DRC-linked importation in Uganda and the lack of a newer Ugandan active-case signal. |
| `data/spread-summaries/spread_summary.json`, reports through 2026-08-31 | Ongoing DRC activity through 28 August in the numerical narrative, late-August active North Kivu and Haut-Uélé, active Aru (28 August), Tchomia (27 August), and Tshopo (27 August), and the geographic-expansion pattern. It also records Uganda's declaration of outbreak end. |
| `data/context-summaries/context_summary.json`, reports through 2026-08-31 | High mobility and porous-crossing risk; the Ariwara–Aru–Mahagi corridor towards Uganda/West Nile and onward to South Sudan; transport/river concerns around Tshopo/Kisangani; and the stated need for cross-border coordination. |
| `data/npi-summaries/npi_summary.json`, reports through 2026-08-31 | Countervailing controls: Uganda point-of-entry and border/transit screening, and DRC control-point and cross-border-coordination activity. |
| `prior_forecasts/spread/2026-08-12_full.csv`, 2026-08-12 | Calibration comparison only; no probabilities were copied. Current levels reflect the newer evidence of ongoing late-August activity and border-proximate transmission. |

The upstream repository directory recorded in the numerical metadata is
<https://api.github.com/repos/INRB-UMIE/BDBV2026-Data/contents/data/insp_sitrep/processed?ref=main>.
All other named reports are frozen in-repository extracts; their report dates,
publisher names (INSP, WHO/AfroWHO, and Africa CDC), and filenames are retained
in the summaries' `report_history` fields.

## Method

`tmp/generate_spillover_forecast.py` contains the input curves, calculation,
and assertions. For each country and horizon I assigned a cumulative,
judgemental marginal probability using five evidence dimensions: proximity to
recent active DRC transmission, named movement/corridor evidence, realized
DRC-to-Uganda importation precedent, controls/readiness, and the documented
regional-risk context. The target event is observation of a confirmed event,
so the judgement also incorporates reporting/detection uncertainty; no numeric
reporting-completeness estimate is available in the frozen inputs.

All country-specific probabilities are structural-prior judgements constrained
by those inputs, rather than estimates fit to a historical statistical sample.
They are deliberately small but non-zero where the record does not rule out
movement. `local_transmission` is lower because it requires an onward generation
after importation. Values are cumulative, not four separate weekly risks.

For each event and horizon, the aggregate uses the requested approximation:

`P(ANY_NEIGHBOUR) = 1 - product_i (1 - p_i)`.

This treats marginal events as independent for calculation only. A regional
surge, shared transport networks, and shared surveillance conditions would
correlate them, so the aggregate should not be read as a precisely calibrated
regional frequency.

## Country driver assessment

| Neighbour | Importation at +4 | Local transmission at +4 | Driver assessment |
| --- | ---: | ---: | --- |
| South Sudan | 0.14 | 0.06 | Highest: active Haut-Uélé and the documented Ariwara–Aru–Mahagi/West Nile route onward to Eastern Equatoria. Border-control capacity is treated as a **structural prior** and uncertainty is high. |
| Rwanda | 0.11 | 0.05 | High: sustained late-August North Kivu activity creates short-distance Great Lakes connectivity. No named Rwanda-specific late-August seeding event is in the repository; readiness is a counterweight and is a **structural prior**. |
| Burundi | 0.09 | 0.04 | Elevated regional connectivity to eastern DRC (including the South/North Kivu setting), but no direct recent border focus is documented. Border connectivity and readiness are **structural priors**. |
| Central African Republic | 0.08 | 0.04 | Active Haut-Uélé/northern DRC expansion and documented porous-crossing concern support a moderate risk; no named CAR-bound recent corridor is recorded. The final distance/readiness adjustment is a **structural prior**. |
| Tanzania | 0.08 | 0.03 | Great Lakes and eastern-DRC connectivity justify a moderate tail risk, but the active reported DRC focus is not immediately at this border. Connectivity/readiness adjustment is a **structural prior**. |
| Republic of the Congo | 0.05 | 0.02 | Tshopo/Kisangani transport and riverine-diffusion concern supports a non-zero risk, countered by the absence of a direct, recent border-proximate transmission report. The geography adjustment is a **structural prior**. |
| Zambia | 0.04 | 0.02 | Distant from named current foci; only broad regional movement supports the low tail. This is chiefly a **structural prior**. |
| Kenya | 0.04 | 0.02 | It borders source-country Uganda and has documented preparedness assessment; Uganda's realised DRC importation supports a low regional route risk, but its outbreak is ended and no Kenyan event is reported. Connectivity is a **structural prior**. |
| Angola | 0.03 | 0.01 | Most distant from the named eastern/northern active foci; a low non-zero risk is retained solely for broad DRC connectivity. This is a **structural prior**. |

## Checks and indicators

The script verifies 80 forecast rows (72 country-event-horizon rows plus 8
aggregate rows), the exact header, [0,1] bounds, non-decreasing cumulative
curves, `local_transmission <= imported_case`, and the aggregate bounds after
two-decimal rounding. The resulting +4 aggregates are 0.50 for an observed
importation in at least one neighbour and 0.26 for observed local transmission
in at least one neighbour, under the stated independence approximation.

Leading indicators are: newly confirmed DRC activity in Aru, Tchomia,
Haut-Uélé, North Kivu and Tshopo; newly affected health zones or explicit
cross-border epidemiological links; movement and displacement changes on the
named corridors; and changes in point-of-entry coverage, surveillance alerts,
or preparedness reporting in the target countries. Key uncertainty is that the
numerical DRC feed has late fallback extraction errors and frozen reporting
cadence differs by country; also, informal movement and detection completeness
are not directly quantified here.
