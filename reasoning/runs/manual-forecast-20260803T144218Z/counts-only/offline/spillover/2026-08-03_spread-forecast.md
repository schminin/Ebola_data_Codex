# Cross-border BDBV spillover forecast — 2026-08-03

## Scope and evidence discipline

This offline, counts-only assessment estimates the cumulative probability that a **neighbouring country** observes a laboratory-confirmed BDBV importation, or establishes sustained onward local transmission (at least one generation beyond an imported case), by each listed week-ending. DRC and Uganda are the currently affected **source** countries and are not forecast targets. No internet source or executable analysis was used.

Files read for this run:

* `data/processed/DRC_numerical_data_daily.csv` — the latest row is an INSP fallback for **2026-08-01**: **3,748** cumulative confirmed cases, **1,657** confirmed deaths, 708 recoveries, 227 suspected cases, 690 suspected cases in isolation, and 13,988 suspected cases under investigation. Seven days earlier (2026-07-25) it records 3,200 confirmed cases and 1,405 deaths. Thus the observed seven-day changes are `3,748 − 3,200 = 548` confirmed cases and `1,657 − 1,405 = 252` confirmed deaths.
* `data/processed/DRC_numerical_data_daily_metadata.json` — identifies the 2026-08-01 row as `insp_fallback`, with the INSP report number 79 and the same values. Its cached GitHub component ends at 2026-07-31 (3,674 confirmed cases), so the later explicit INSP fallback is used as the more current national-source record.
* `data/processed/uganda/numerical_data_uganda_cases.csv` — ends on **2026-07-28** at **20** cumulative confirmed cases, with zero new confirmed cases from 2026-06-22 through 2026-07-28; the last new case is one on 2026-06-21.
* `data/processed/uganda/numerical_data_uganda_numerical_values.csv` — its 2026-07-28 snapshot has 20 confirmed cases, two deaths, 15 imported cases, five local cases, zero current admissions, zero active contacts under follow-up, 821 contacts completing 21-day follow-up out of 831 listed, and 5,465 travellers screened.
* `data/processed/uganda/numerical_data_uganda_metadata.json` — identifies 2026-07-28 as the dashboard and case-series end date, and confirms the 20-case endpoint.
* `reasoning/2026-07-28_spread-forecast.md` and `prior_forecasts/spread/2026-07-28.csv` — read as prior forecast material for comparison/calibration only. No previous probability was copied.

The source data contain no active subnational location, distance to a particular border, traffic/trade/mining/displacement corridor, target-country preparedness or point-of-entry-control, or WHO regional-risk evidence. These omitted drivers therefore cannot be assigned as factual country-specific findings below.

## Anchor and forecast calendar

The anchor is **3,748 cumulative confirmed DRC cases on 2026-08-01**, the latest reliable affected-country observation. This is newer than Uganda's 2026-07-28 20-case endpoint. The DRC's observed 548-case seven-day rise is evidence of continuing, substantial national source pressure. Conversely, Uganda's 37 consecutive listed zero-incidence days after 2026-06-21, with zero admissions and zero active contacts in its latest snapshot, argues against treating its recorded outbreak as expanding. Uganda's 15 imported cases are realised importation precedent, but the data do not identify their origin or a destination corridor.

The latest DRC datum is a Saturday and the latest Uganda datum is a Tuesday; neither establishes a different reporting-week end. Following the task's stated Sunday convention, the four next Sunday week-endings on or after the 2026-08-03 forecast date are:

| Horizon | Horizon date | Days from anchor |
|---|---:|---:|
| +1 | 2026-08-09 | 8 |
| +2 | 2026-08-16 | 15 |
| +3 | 2026-08-23 | 22 |
| +4 | 2026-08-30 | 29 |

All probabilities are cumulative through the stated Sunday.

## Neighbour set and exclusions

Using the task-specified static land-border geography, the union of DRC and Uganda land neighbours, less the two affected countries, is **Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya**. DRC and Uganda are excluded because they are sources. France and Germany are excluded because they are not contiguous neighbours; the task identifies them only as examples of isolated medevac cases.

## Probability assessment

The numerical evidence supports non-zero, accumulating regional importation risk: DRC added 548 confirmed cases in seven days, while Uganda documents 15 imported cases among its 20 detected cases. It does **not** identify active-transmission proximity to a border or quantify any cross-border movements, controls, preparedness, or WHO regional assessment.

Accordingly, all differentiation between neighbours is a **structural prior**, rather than an assertion about actual corridor volume, border porosity, control effectiveness, preparedness, or distance from active transmission. Countries bordering both sources (South Sudan, Rwanda, Tanzania) receive the highest structural tier. Burundi and Kenya receive a middle tier, and Republic of the Congo, Central African Republic, Zambia, and Angola a lower single-source tier. Modest within-tier ordering is deliberately subjective under the unobserved-corridor uncertainty. Local-transmission probabilities remain lower because they require importation followed by at least one onward generation; Uganda's quiescent latest series is additional evidence for keeping establishment probabilities well below importation probabilities.

| Neighbour | Imported case +1 / +2 / +3 / +4 | Local transmission +1 / +2 / +3 / +4 | Basis |
|---|---|---|---|
| Republic of the Congo | .04 / .07 / .10 / .14 | .02 / .03 / .05 / .07 | Structural prior: lower single-source pathway tier. |
| Central African Republic | .04 / .07 / .11 / .15 | .02 / .04 / .05 / .08 | Structural prior: lower single-source pathway tier. |
| South Sudan | .08 / .13 / .19 / .24 | .04 / .07 / .10 / .13 | Structural prior: borders both sources. |
| Rwanda | .09 / .15 / .22 / .28 | .04 / .08 / .12 / .16 | Structural prior: borders both sources; highest subjective within-tier baseline. |
| Burundi | .06 / .10 / .15 / .20 | .03 / .05 / .07 / .10 | Structural prior: middle single-source tier. |
| Tanzania | .07 / .12 / .18 / .23 | .03 / .06 / .09 / .12 | Structural prior: borders both sources. |
| Zambia | .03 / .05 / .08 / .11 | .01 / .02 / .03 / .05 | Structural prior: lower single-source pathway tier. |
| Angola | .03 / .05 / .07 / .10 | .01 / .02 / .03 / .04 | Structural prior: lower single-source pathway tier. |
| Kenya | .04 / .07 / .11 / .15 | .02 / .03 / .05 / .08 | Structural prior: middle single-source tier. |

These are manually assigned, two-decimal probability judgments. No unrecorded epidemiological figure, movement statistic, active-case location, preparedness/control result, or WHO regional-risk judgement was used.

## ANY_NEIGHBOUR calculation

For each event/horizon, the aggregate is the required approximate-independence calculation over the nine country probabilities in the table order:

`P(ANY_NEIGHBOUR) = 1 − product(1 − p_i)`.

Independence is an approximation: DRC source intensity and unobserved regional mobility could positively correlate national risks. The following products were calculated manually from the two-decimal country probabilities before rounding:

| Event | +1 | +2 | +3 | +4 |
|---|---|---|---|---|
| Imported case | `1−(.96×.96×.92×.91×.94×.93×.97×.97×.96)=1−.609252317=.390747683→.39` | `1−(.93×.93×.87×.85×.90×.88×.95×.95×.93)=1−.425166870=.574833130→.57` | `1−(.90×.89×.81×.78×.85×.82×.92×.93×.89)=1−.268599184=.731400816→.73` | `1−(.86×.85×.76×.72×.80×.77×.89×.90×.85)=1−.167762782=.832237218→.83` |
| Local transmission | `1−(.98×.98×.96×.96×.97×.97×.99×.99×.98)=1−.799897889=.200102111→.20` | `1−(.97×.96×.93×.92×.95×.94×.98×.98×.97)=1−.662810054=.337189946→.34` | `1−(.95×.95×.90×.88×.93×.91×.97×.97×.95)=1−.540709260=.459290740→.46` | `1−(.93×.92×.87×.84×.90×.88×.95×.96×.92)=1−.415505868=.584494132→.58` |

## Leading indicators and uncertainty

Watch the next DRC series for whether the 548-confirmed-case seven-day increase persists and for changes in isolation and investigation counts. In Uganda, watch for a first new case after 2026-06-21, increases in active contacts or admissions, and changes to the imported/local split. The key uncertainty is unobserved active-case geography: national totals do not indicate which border, if any, is close to active transmission. Other material uncertainties are unobserved surveillance/PoE/preparedness and movement patterns, detection/reporting variation inherent in an observed-event endpoint, the absent repository WHO assessment, and positive correlation omitted by the aggregate approximation.

## Self-check

The CSV has 80 data rows: `9 neighbours × 2 events × 4 horizons = 72`, plus eight `ANY_NEIGHBOUR` rows. Its header matches the requested schema. Every probability is in [0,1], is non-decreasing across horizons, and every local-transmission probability is less than or equal to its paired importation probability. With rounded country values, imported `max/sum/ANY` by +1 to +4 is `.09/.48/.39`, `.15/.81/.57`, `.22/1.21/.73`, `.28/1.60/.83`; local values are `.04/.22/.20`, `.08/.40/.34`, `.12/.59/.46`, `.16/.83/.58`. Thus `max_i p_i ≤ ANY ≤ sum_i p_i` in every event/horizon.
