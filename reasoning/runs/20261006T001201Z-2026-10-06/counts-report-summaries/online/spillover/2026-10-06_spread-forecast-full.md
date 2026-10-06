# Four-week BDBV cross-border spillover forecast — 6 October 2026

This is a non-actionable, population-level forecast of officially observed
Bundibugyo virus disease (BDBV) in DRC's land neighbours. It estimates the
probability of at least one reported event after the shared information cutoff,
not latent infections or case counts. DRC is the source country and is never a
forecast target.

## Frame

- `forecast_date`: **2026-10-06 UTC**.
- Shared issue time: **2026-10-06T14:39:38Z**.
- Source country: **DRC**.
- Neighbours: **Angola, Burundi, Central African Republic, Republic of the
  Congo, Rwanda, South Sudan, Tanzania, Uganda, Zambia**.
- First four Sundays strictly after the forecast date: **2026-10-11,
  2026-10-18, 2026-10-25, 2026-11-01**.
- `days_from_anchor`: **9, 16, 23, 30**.
- The CSV probabilities are cumulative: the chance that the event is observed
  at least once after the information cutoff and by the stated Sunday,
  including countries with earlier cases.

The output is [`forecasts/spread/2026-10-06_full.csv`](../forecasts/spread/2026-10-06_full.csv).
The reproducible generator and validator are
[`reasoning/code/generate_2026-10-06_spillover.py`](code/generate_2026-10-06_spillover.py).

## Evidence and source discipline

Current-outbreak counts were taken only from repository files, as required:

| Repository source | Use in this forecast |
| --- | --- |
| [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv) and [`DRC_numerical_data_daily_metadata.json`](../data/processed/DRC_numerical_data_daily_metadata.json) | DRC cumulative confirmed cases/deaths, anchor and recent reporting pressure |
| [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv), [`numerical_data_uganda_numerical_values.csv`](../data/processed/uganda/numerical_data_uganda_numerical_values.csv), and [`numerical_data_uganda_metadata.json`](../data/processed/uganda/numerical_data_uganda_metadata.json) | Uganda's realized importation/secondary-transmission precedent and last numerical endpoint |
| [`data/spread-summaries/spread_summary.json`](../data/spread-summaries/spread_summary.json), [`run_output_2026-09-28.json`](../data/spread-summaries/run_output_2026-09-28.json), and [`screened_reports.json`](../data/spread-summaries/screened_reports.json) | Latest high-level geographic spread and international-risk context in the repository |
| [`data/context-summaries/context_summary.json`](../data/context-summaries/context_summary.json) and [`context_run_2026-09-26.json`](../data/context-summaries/context_run_2026-09-26.json) | High-level mobility, displacement, access, surveillance and response context |
| [`data/npi-summaries/npi_summary.json`](../data/npi-summaries/npi_summary.json) | High-level preparedness, surveillance and point-of-entry context |
| [`data/pharma-summaries/pharma_summary.json`](../data/pharma-summaries/pharma_summary.json) and latest run outputs | Checked for contextual consistency; no pharmaceutical or clinical details were used |
| [`reasoning/2026-09-29_spread-forecast-full.md`](2026-09-29_spread-forecast-full.md) and [`prior_forecasts/spread/2026-09-29_full.csv`](../prior_forecasts/spread/2026-09-29_full.csv) | Prior forecast comparison |

The repository spread summary describes continuing active transmission in
Ituri and North Kivu and active spread signals in Haut-Uélé, Tshopo, Bas-Uélé
and Sud Ubangi. Border-relevant entries include Dungu in Haut-Uélé (latest
confirmed-case date recorded as 2026-09-18), Bulu in Sud Ubangi (2026-09-22),
and active North Kivu locations including Beni, Oicha, Kyondo, Mutwanga and
Alimbongo through the latest screened reports. These are repository summary
facts used qualitatively; no country-level border-flow denominator was
available.

Permitted public, non-actionable context used:

- WHO Disease Outbreak News, **25 September 2026**, [DON618](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON618): identifies Dungu in Haut-Uélé as bordering South Sudan, notes the additional geographic expansion, and assesses risk as high for countries sharing DRC's land borders. It supports qualitative regional-risk weighting only; no DRC count from this page was used.
- WHO Disease Outbreak News, **1 August 2026**, [DON614](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON614): describes high risk for countries sharing land borders with countries reporting BDBV, citing sustained mobility linked to cross-border trade/mining, variable response capacity and variable readiness. It supports the mobility/readiness modifier only.
- WHO Disease Outbreak News, **17 July 2026**, [DON613](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON613): records Uganda's DRC-linked imported infections and secondary transmission at the high level. The Uganda numerical values used here still come from the repository.
- WHO Disease Outbreak News, **19 June 2026**, [DON608](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON608): provides the high-level regional-risk framing and the Uganda importation/secondary-transmission precedent. No current DRC figure from this page was used.

Only surveillance, geographic spread, mobility, preparedness and high-level
response context were used. Operational biological and clinical material was
excluded.

## Anchor

The latest DRC date on or before the issue cutoff reporting either requested
cumulative metric is **2026-10-02**. The repository row gives:

- cumulative confirmed cases: **8,442**;
- cumulative confirmed deaths: **4,080**.

The series has no later usable row before the cutoff. The generator uses the
latest 14 reporting intervals ending at the anchor, from 2026-09-18 through
2026-10-02. The non-negative daily-increment reporting-pressure rates are:

- confirmed cases: **59.142857/day**;
- confirmed deaths: **28.857143/day**.

These are reporting-pressure inputs, not estimates of newly acquired
infections; the repository summaries and WHO context note that reported
increases can include delayed reconciliation/backlog effects.

## Method and calculation

Run with:

```text
python3 reasoning/code/generate_2026-10-06_spillover.py
```

The script reads the repository series, derives the anchor, computes the four
Sundays, writes the CSV, and validates all constraints. It selected the first
available output name, `forecasts/spread/2026-10-06_full.csv`.

Named parameters in the script are:

- `RECENT_WINDOW_DAYS = 14`;
- `CASE_RATE_REFERENCE = 60`, `DEATH_RATE_REFERENCE = 20`;
- `DEATH_PRESSURE_CAP = 2.0`;
- `CASE_PRESSURE_WEIGHT = 0.75`, `DEATH_PRESSURE_WEIGHT = 0.25`;
- `BASE_HAZARD_FRACTION = 0.10`;
- `LOCAL_RAMP_DAYS = 14.0`;
- one `import_multiplier` and one `local_establishment` judgment parameter
  for each neighbour, listed below.

The 14-day pressure index and base daily hazard are calculated as:

```text
death_pressure = min(2.0, death_rate / 20.0)
pressure_index = 0.75 * (case_rate / 60.0)
                 + 0.25 * death_pressure
base_daily_hazard = (case_rate / 1000.0) * 0.10 * pressure_index
```

For this run:

```text
death_pressure = 1.4428571429
pressure_index = 1.1000000000
base_daily_hazard = 0.0065057143 per day
```

The exposure durations after the issue date are **5, 12, 19 and 26 days**.
For neighbour `c` and horizon `h`:

```text
import_hazard(c,h) = base_daily_hazard * import_multiplier(c) * exposure_days(h)
imported_case(c,h) = 1 - exp(-import_hazard(c,h))
local_ramp(h) = 1 - exp(-exposure_days(h) / 14.0)
local_transmission(c,h) = imported_case(c,h)
                         * local_establishment(c) * local_ramp(h)
```

`imported_case` means at least one new officially confirmed BDBV case reported
in the neighbour after the cutoff and by the horizon; a case of any origin
counts despite the event name. `local_transmission` means at least one
officially confirmed case acquired within the neighbour, with at least one
onward generation beyond an imported case, reported in the same window. The
formula makes both events cumulative and ensures local transmission is never
greater than imported case.

### Country driver assessment and judgment parameters

`import_multiplier` is a compact prior for cross-border opportunity and
observed detection, combining proximity of active DRC transmission, movement
and trade corridors, realized importation precedent, and countervailing
border/surveillance preparedness. `local_establishment` is a conditional
population-level prior for an observed onward generation after an observed
imported event, before the time ramp. These are expert judgment parameters,
not fitted country-specific estimates.

| Neighbour | Import multiplier | Local establishment | Assessment supporting the parameter |
| --- | ---: | ---: | --- |
| South Sudan | 3.00 | 0.45 | Highest import opportunity: the repository records active Haut-Uélé transmission and Dungu, while WHO identifies Dungu as bordering South Sudan. Northern movement and uneven surveillance raise risk; border controls and uncertainty temper local establishment. |
| Uganda | 2.70 | 0.55 | Direct eastern corridor, active DRC locations near the Ugandan frontier, and the realized 2026 DRC-linked imported/secondary-transmission precedent. Uganda's episode is ended in the repository, which lowers immediate momentum; its preparedness tempers but does not remove re-introduction risk. |
| Rwanda | 1.70 | 0.42 | Direct Great Lakes connectivity with eastern DRC and substantial movement opportunity; no new Rwandan case signal is recorded, and preparedness/surveillance are counterweights. |
| Central African Republic | 1.70 | 0.38 | Northern DRC activity in Haut-Uélé/Bas-Uélé and Sud Ubangi creates a northern corridor; no realized CAR importation is recorded, and route-specific intensity is uncertain. |
| Burundi | 1.40 | 0.35 | Great Lakes/eastern DRC movement connection; no realized Burundi case signal and stronger preparedness are counterweights. |
| Tanzania | 1.15 | 0.30 | Regional lake/Great Lakes mobility and indirect Uganda/eastern-DRC pathways; no directly adjacent active DRC focus is documented in the evidence used. |
| Republic of the Congo | 1.05 | 0.30 | Western river/trade connectivity and a northern DRC tail; current active foci are not directly adjacent in the available summary and no realized importation is recorded. |
| Zambia | 0.45 | 0.25 | Land-border adjacency and regional mobility remain possible, but the southern route is distant from the newest active foci and no realized importation is recorded. |
| Angola | 0.32 | 0.22 | Land-border adjacency remains a pathway, but the newest active foci are distant, and no target-specific pathway or realized importation is recorded. |

Drivers that could not be separately assessed were country-specific route
volumes, informal-crossing volumes, displacement flows, border-control
sensitivity, reporting completeness, and exact distances from each active
health zone to the border. They are absorbed into the judgment parameters,
not treated as measured inputs.

## Generated probabilities

The following are the exact three-decimal country values written to the CSV,
with horizons in order **+1, +2, +3, +4**. The same code-generated rows
contain the corresponding horizon dates and `days_from_anchor` values.

| Neighbour | imported_case | local_transmission |
| --- | --- | --- |
| Angola | 0.010, 0.025, 0.039, 0.053 | 0.001, 0.003, 0.006, 0.010 |
| Burundi | 0.045, 0.104, 0.159, 0.211 | 0.005, 0.021, 0.040, 0.062 |
| Central African Republic | 0.054, 0.124, 0.190, 0.250 | 0.006, 0.027, 0.054, 0.080 |
| Republic of the Congo | 0.034, 0.079, 0.122, 0.163 | 0.003, 0.014, 0.027, 0.041 |
| Rwanda | 0.054, 0.124, 0.190, 0.250 | 0.006, 0.030, 0.059, 0.089 |
| South Sudan | 0.093, 0.209, 0.310, 0.398 | 0.013, 0.058, 0.112, 0.151 |
| Tanzania | 0.037, 0.086, 0.133, 0.177 | 0.004, 0.018, 0.036, 0.045 |
| Uganda | 0.084, 0.190, 0.284, 0.367 | 0.014, 0.063, 0.124, 0.170 |
| Zambia | 0.015, 0.035, 0.054, 0.073 | 0.001, 0.005, 0.010, 0.015 |

## ANY_NEIGHBOUR aggregation

The aggregate uses conditional independence across neighbours:

```text
P(ANY_NEIGHBOUR event by h) = 1 - product_c (1 - p(c,event,h))
```

This is a pragmatic approximation. Shared DRC transmission pressure, common
regional mobility and synchronized reporting could create positive dependence,
so the independence aggregate may understate a common-shock joint probability.
Conversely, country-specific controls can reduce co-occurrence. The
code-generated rounded aggregate values are:

| Event | +1 | +2 | +3 | +4 |
| --- | ---: | ---: | ---: | ---: |
| imported_case | 0.355 | 0.651 | 0.811 | 0.898 |
| local_transmission | 0.051 | 0.208 | 0.372 | 0.506 |

The validator checks, for every event/horizon, that the aggregate is at least
the largest country probability and no greater than `min(1, sum(country
probabilities))`, in addition to checking the rounded CSV bounds.

## Prior forecast comparison

The prior exact-setting forecast is [`reasoning/2026-09-29_spread-forecast-full.md`](2026-09-29_spread-forecast-full.md).
The repository evidence through the current cutoff shows no new officially
reported BDBV case in any DRC land neighbour after that prior forecast; Uganda
remains at its in-repo endpoint of 20 cumulative confirmed cases, with its last
new case dated 2026-06-21 and the episode later recorded as ended. Therefore no
neighbour-specific realized event was used to add a new target-country case
term.

Relative to the prior run, the current DRC reporting-pressure rates are lower
(59.142857 vs 61.928571 cases/day and 28.857143 vs 33.142857 deaths/day), while
the repository's newer geographic signals support retaining or modestly
raising northern/eastern opportunity multipliers (South Sudan 2.80 to 3.00,
Uganda 2.60 to 2.70, Central African Republic 1.55 to 1.70, and Rwanda 1.65
to 1.70). The lower base pressure dominates, so the +4 imported probabilities
are modestly lower overall: South Sudan **0.415 to 0.398**, Uganda **0.392 to
0.367**, and the independence aggregate **0.915 to 0.898**. The horizon dates
also roll forward with the new forecast date, while the model keeps a
five-to-26-day post-cutoff exposure window.

## Leading indicators and key uncertainties

Leading indicators to watch are: newly confirmed DRC cases or newly affected
health zones near an international border; a confirmed case in a neighbour or
a documented cross-border epidemiological link; changes in movement, trade,
mining or displacement corridors; neighbour alert/reporting completeness;
border-surveillance and preparedness changes; and changes in DRC reporting
timeliness or access.

Key uncertainties are the lack of comparable country-level mobility and
preparedness denominators, variable reporting delay and completeness, possible
positive dependence between neighbours, the older Uganda numerical endpoint,
and continued reconciliation of DRC surveillance data. These probabilities
are for observed officially reported events: weak surveillance may lower the
chance of observation while increasing uncertainty about underlying
importation.

## Self-check

The generator reported:

```text
validation=PASS rows=80 bounds=PASS monotonicity=PASS local_le_imported=PASS aggregate_bounds=PASS
```

The CSV has the exact requested header, 80 rows, nine named neighbours plus
`ANY_NEIGHBOUR`, two events, four cumulative horizons, `source_countries=DRC`,
and no DRC `neighbour_country` row.
