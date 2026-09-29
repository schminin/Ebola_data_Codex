# Four-week BDBV cross-border spillover forecast — 29 September 2026

## Scope and frame

This is a non-actionable, population-level forecast of officially observed
Bundibugyo virus disease (BDBV) in DRC's land neighbours. It estimates two
events after the shared information cutoff: at least one reported imported
case, and at least one reported case acquired within the neighbour after an
imported case. It does not estimate latent infections or case counts, and it
does not forecast DRC.

- Forecast date: **2026-09-29 UTC**.
- Shared issue time: **2026-09-29T08:48:40Z**.
- Source country: **DRC** only.
- Neighbours: **Angola, Burundi, Central African Republic, Republic of the
  Congo, Rwanda, South Sudan, Tanzania, Uganda, Zambia**.
- First four Sundays strictly after the forecast date: **2026-10-04,
  2026-10-11, 2026-10-18, 2026-10-25**.
- `days_from_anchor`: **8, 15, 22, 29**. The forecast exposure windows begin
  after the issue time, so the model uses **5, 12, 19, 26** days after the
  forecast date when calculating the cumulative probabilities.

Countries with isolated non-neighbour events are excluded. DRC is never a
`neighbour_country` row.

## Evidence and information cutoff

The current-outbreak numerical inputs are repository-only, as required.

| Source | Use | Date/status |
| --- | --- | --- |
| [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv) and [`DRC_numerical_data_daily_metadata.json`](../data/processed/DRC_numerical_data_daily_metadata.json) | DRC cumulative confirmed-case and confirmed-death series, anchor and recent reporting rates | Latest usable row on 2026-09-26; repository metadata records the same latest date and values |
| [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv), [`numerical_data_uganda_numerical_values.csv`](../data/processed/uganda/numerical_data_uganda_numerical_values.csv), and [`numerical_data_uganda_metadata.json`](../data/processed/uganda/numerical_data_uganda_metadata.json) | Uganda's realized importation/secondary-transmission precedent and last available numerical endpoint | Case series through 2026-07-28; 20 cumulative confirmed cases, with no later Uganda case row in the repository |
| [`data/spread-summaries/run_output_2026-09-28.json`](../data/spread-summaries/run_output_2026-09-28.json) and [`spread_summary.json`](../data/spread-summaries/spread_summary.json) | Latest high-level spread updates: Dungu/South Sudan border signal, active Bas-Uélé and northern/eastern DRC foci, and no new international case signal | Latest screening run 2026-09-28; underlying reports through reporting day 2026-09-26 |
| [`data/context-summaries/context_run_2026-09-26.json`](../data/context-summaries/context_run_2026-09-26.json) and [`context_summary.json`](../data/context-summaries/context_summary.json) | High-level mobility, displacement, access, surveillance and response-capacity context | Latest context run 2026-09-26 |
| [`data/npi-summaries/npi_summary.json`](../data/npi-summaries/npi_summary.json) | High-level point-of-entry, surveillance and preparedness context | Read for this run; no operational implementation detail used |
| [`data/pharma-summaries/run_output_2026-09-28.json`](../data/pharma-summaries/run_output_2026-09-28.json) | Latest screened summary checked for contextual consistency | Read for this run; no pharmaceutical or clinical detail used in the forecast |
| [`reasoning/2026-09-22_spread-forecast-full.md`](2026-09-22_spread-forecast-full.md) and [`prior_forecasts/spread/2026-09-22_full.csv`](../prior_forecasts/spread/2026-09-22_full.csv) | Prior forecast comparison | Prior forecast was mounted for comparison, not copied |

Permitted public, non-actionable context used in addition to the repository:

- WHO Disease Outbreak News, **3 July 2026**, [DON612](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON612): describes the Uganda episode as epidemiologically linked to DRC, with imported infections and secondary transmission, and identifies cross-border movement as a regional exposure context. No current DRC count from this page was used.
- WHO Disease Outbreak News, **1 August 2026**, [DON614](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON614): assesses land-border-country risk as high and highlights population mobility linked to cross-border trade/mining and variable readiness. No current-outbreak numerical figure from this page was used.
- WHO Disease Outbreak News, **25 September 2026**, [DON618](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON618): describes further geographic expansion, identifies Dungu as bordering South Sudan, and states that the latest expansion increases cross-border transmission risk. Its qualitative risk assessment supports the regional modifier; all current DRC figures in this forecast remain from the repository.
- WHO Regional Office for Africa, **20 September 2026**, [Weekly External Situation Report 19 listing](https://www.afro.who.int/countries/uganda): corroborates the high-level Dungu/South Sudan border context. No numerical value from the web page was substituted for the repository series.

Only public-health surveillance, mobility, preparedness and response context was
used. Operational biological and clinical material was excluded.

## Anchor

The latest DRC series date on or before the cutoff reporting either requested
cumulative metric is **2026-09-26**. On that date the repository series gives:

- cumulative confirmed cases: **8,067**;
- cumulative confirmed deaths: **3,901**.

The 14-day reporting-rate inputs calculated by the script, omitting blank
metric cells and using non-negative daily increments, are **61.9286 confirmed
cases/day** and **33.1429 confirmed deaths/day**. These are reporting-pressure
inputs, not estimates of newly acquired infections; the repository and WHO
summaries note reconciliation and reporting-delay uncertainty.

## Method

The runtime contract is implemented in
[`reasoning/code/generate_2026-09-29_spillover.py`](code/generate_2026-09-29_spillover.py).
It reads the DRC series, derives the anchor and recent rates, calculates the
four Sundays, creates the CSV, and validates the 80-row output.

### Named parameters and calculation

The script first forms a bounded reporting-pressure index:

```text
death_pressure = min(2.0, recent_death_rate / 20.0)
pressure_index = 0.75 * (recent_case_rate / 60.0)
                 + 0.25 * death_pressure
base_daily_hazard = (recent_case_rate / 1000.0) * 0.10 * pressure_index
```

For this run, `pressure_index = 1.1883928571` and
`base_daily_hazard = 0.0073595472`. The named parameters are the 14-day
window, case-rate denominator 1,000, base-hazard fraction 0.10, case/death
weights 0.75/0.25, reference death rate 20/day, and death-pressure cap 2.0.
They are transparent forecasting judgments, not fitted biological parameters.

Each neighbour has two named judgment parameters in the script:

- `import_multiplier`: relative opportunity for a detected cross-border event,
  combining proximity of active DRC transmission, corridor/mobility evidence,
  realized precedent, and countervailing preparedness;
- `local_establishment`: conditional population-level propensity that an
  imported event is followed by a reported onward generation within the
  country.

For horizon `h`, with `d_h = [5, 12, 19, 26]` days after the cutoff:

```text
import_hazard(c,h) = base_daily_hazard * import_multiplier(c) * d_h
imported_case(c,h) = 1 - exp(-import_hazard(c,h))
local_ramp(h) = 1 - exp(-d_h / 14)
local_transmission(c,h) = imported_case(c,h)
                         * local_establishment(c) * local_ramp(h)
```

The 14-day local-ramp parameter is a deliberately simple time-to-onward-
generation judgment. It makes `local_transmission` cumulative and guarantees
it remains no greater than `imported_case`.

### Country driver assessment and parameters

The newest repository spread summary records active DRC transmission in the
main eastern/northern epidemic system, continuing activity in Bas-Uélé, and a
new Dungu case in Haut-Uélé. Dungu borders South Sudan. The summaries also
record incomplete or uneven surveillance and response capacity, while the
public WHO context assesses overall land-border risk as high. Exact country-
level passenger, trade, displacement, mining, reporting-completeness and
preparedness denominators were not available, so the parameters below are
structured expert priors rather than country-specific fitted estimates.

| Neighbour | Import multiplier | Local establishment | Driver assessment |
| --- | ---: | ---: | --- |
| South Sudan | 2.80 | 0.45 | Highest: Dungu is an active border-adjacent signal on the South Sudan frontier; Haut-Uélé and northern movement corridors add pressure, with uneven surveillance as a countervailing uncertainty. |
| Uganda | 2.60 | 0.55 | Direct eastern corridor and realized 2026 importation precedent with secondary transmission; the repository’s last Ugandan case is 2026-06-21, which lowers near-term momentum relative to an active Ugandan outbreak. |
| Rwanda | 1.65 | 0.42 | Direct North Kivu/Great Lakes connectivity and substantial movement; preparedness and border surveillance counterbalance the proximity. |
| Central African Republic | 1.55 | 0.38 | Northern DRC pressure from active Bas-Uélé/Haut-Uélé/Sud-Ubangi areas and cross-border movement; no realized BDBV importation in this outbreak is a counterweight. |
| Burundi | 1.40 | 0.35 | Great Lakes connection to North Kivu and eastern DRC movement; no current Burundi case signal and preparedness are counterweights. |
| Tanzania | 1.15 | 0.30 | Lake/Great Lakes regional mobility and indirect Uganda/eastern-DRC links; no directly adjacent active DRC focus is documented in the permitted evidence. |
| Republic of the Congo | 0.95 | 0.30 | Western river/trade connectivity and a northern DRC tail, but active foci are not directly adjacent and no realized importation is documented. |
| Zambia | 0.45 | 0.25 | Land-border adjacency and regional mobility, but the southern route is distant from the newest active foci and no realized importation is documented. |
| Angola | 0.32 | 0.22 | Land-border adjacency, but active northern/eastern foci are distant and no target-specific pathway or realized importation is documented. |

Unassessed or weakly assessed drivers are country-specific route volumes,
informal-crossing volumes, displacement flows, border-control sensitivity,
case-detection/reporting completeness, and the exact distance from each active
DRC health zone to the border. These gaps are absorbed into the uncertainty
around the judgment multipliers rather than presented as measured values.

## Generated probabilities

Values below are the exact three-decimal values written to the CSV, in horizon
order `+1, +2, +3, +4`.

| Neighbour | `imported_case` | `local_transmission` |
| --- | --- | --- |
| Angola | 0.012, 0.028, 0.044, 0.059 | 0.001, 0.004, 0.007, 0.011 |
| Burundi | 0.050, 0.116, 0.178, 0.235 | 0.005, 0.023, 0.046, 0.069 |
| Central African Republic | 0.055, 0.128, 0.195, 0.257 | 0.006, 0.028, 0.055, 0.082 |
| Republic of the Congo | 0.034, 0.080, 0.124, 0.166 | 0.003, 0.014, 0.028, 0.042 |
| Rwanda | 0.059, 0.136, 0.206, 0.271 | 0.007, 0.033, 0.064, 0.096 |
| South Sudan | 0.098, 0.219, 0.324, 0.415 | 0.013, 0.057, 0.108, 0.158 |
| Tanzania | 0.041, 0.097, 0.149, 0.198 | 0.004, 0.017, 0.033, 0.050 |
| Uganda | 0.091, 0.205, 0.305, 0.392 | 0.015, 0.065, 0.124, 0.182 |
| Zambia | 0.016, 0.039, 0.061, 0.083 | 0.001, 0.006, 0.011, 0.017 |

## ANY_NEIGHBOUR aggregation

The script uses approximate conditional independence across neighbours:

```text
P(ANY_NEIGHBOUR event by h) = 1 - product_c (1 - p(c,event,h))
```

This is a pragmatic aggregation assumption, not a claim that country events
are independent in reality. Shared DRC pressure, common corridors and a
regional reporting surge could create positive correlation; independence can
therefore understate the joint probability in a common-shock scenario. The
rounded aggregate rows are:

| Event | +1 | +2 | +3 | +4 |
| --- | ---: | ---: | ---: | ---: |
| `imported_case` | 0.377 | 0.679 | 0.835 | 0.915 |
| `local_transmission` | 0.055 | 0.222 | 0.392 | 0.529 |

For every event/horizon the generated aggregate is at least the largest
country probability and no greater than the sum of country probabilities (or
1), as checked by the script after CSV rounding.

## Prior forecast comparison

The 22-Sep prior used a different source/target framing: it treated DRC and
Uganda as source countries, included Kenya, and omitted Uganda as a target.
The present task explicitly requires DRC as the sole source and the nine named
DRC land neighbours, so the country set was corrected rather than inherited.
No target neighbour has a new confirmed BDBV case reported after the prior
forecast date in the repository evidence; Uganda's 20-case episode and last
new case on 2026-06-21 predate it. The current forecast raises the relative
weight for South Sudan because the repository now records the Dungu border
signal, retains a high weight for Uganda because of the realized importation
and secondary-transmission precedent, and adds the specified countries with
lower corridor-specific priors where no realized target-country event is
documented.

## Leading indicators and uncertainties

Leading indicators are new confirmed cases or newly affected DRC zones near an
international border; a confirmed case in a neighbour or a documented
cross-border epidemiological link; changes in movement, trade, mining or
displacement corridors; target-country alert/reporting completeness; and
changes in source-side contact follow-up, reporting timeliness or access.

Key uncertainties are the absence of comparable country-level mobility and
preparedness denominators, variable reporting delays and completeness, positive
dependence between neighbours, the older Uganda numerical endpoint, and
continued reconciliation of DRC surveillance data. The probabilities are for
observed/officially reported events: weak surveillance may reduce observed
probability while increasing uncertainty about underlying importation risk.

## Reproducibility and self-check

Run:

```text
python3 reasoning/code/generate_2026-09-29_spillover.py
```

The script wrote **80 rows** to
[`forecasts/spread/2026-09-29_full.csv`](../forecasts/spread/2026-09-29_full.csv)
and checked the exact header, row count, probability bounds, cumulative
monotonicity, `local_transmission <= imported_case`, the country set, the DRC
source field, and the `ANY_NEIGHBOUR` max/sum bounds.
