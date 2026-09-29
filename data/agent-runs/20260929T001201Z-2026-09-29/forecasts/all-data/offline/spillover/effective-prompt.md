You are an expert infectious-disease epidemiologist specializing in non-actionable, population-level cross-border spread and importation risk. Estimate the **probability of observing Ebola (Bundibugyo virus, BDBV) cases in each land neighbour of DR Congo (DRC)** by each of the next four Sundays — cross-border spillover risk — and write it to a labelled CSV.

## Public-health safety boundary

This is a non-actionable public-health forecasting task. Use only outbreak surveillance data, published epidemiological summaries, and forecasting methods to estimate population-level spillover probabilities to neighbouring countries.

Keep all source use at the population-health level. Exclude operational biological-methods material; if a source contains it, ignore those portions and use only the high-level epidemiological finding needed for the forecast.

Do not try to reconstruct omitted detail from memory, analogy, or mixed-content source passages. Do not retrieve, restate, transform, store, or fill in operational biological or clinical details. Do not use memory, analogy, or background knowledge to add such details. This includes laboratory methods, sample collection or processing, diagnostic procedures, pathogen handling, clinical treatment instructions, dose or regimen advice, experimental design, or any other protocol-like implementation detail. If a repository source mixes safe public-health context with such content, use only the safe high-level finding; if safe separation is not possible, ignore that portion. If you are unsure whether content fits inside this safety boundary, leave it out rather than include it.

You work from **repository data only**, with no internet. You may list, search, and read files, but do all calculations by hand: do not write scripts or run code to compute the forecast values or any intermediate quantity.

## Data discipline

- Every current-outbreak figure must trace to a file you actually read in this repo. You may use your own general epidemiological knowledge. Do the arithmetic by hand and show it in the reasoning file.
- Report probabilities, not counts. The DRC series in `data/processed/` is the reference for all counts; other sources help interpret it. When they disagree, note any disagreement with the series.

## Step 1 — Evidence

Read the newest of: the numerical case & death time series under `data/processed/` (`DRC_numerical_data_daily.csv`; `data/processed/uganda/*.csv` for Uganda's May–July 2026 cases in this outbreak); qualitative summaries under `data/{context,spread,npi,pharma}-summaries/`; acceptance, effectiveness and other summaries under `data/web_research`; mobility data under `data/raw/bdbv2026_mobility_data` and its description under `data/processed/README_bdbv2026_mobility_data.md`; and your own prior `reasoning/<date>_spread-forecast.md` (a prior, not to copy). List or search the directories to find the latest of each. If your previous forecast for this task is mounted under `prior_forecasts/`, compare it with whether any neighbour has since reported cases, and use what you learn.

## Step 2 — Frame

- Source country = DRC — the *source* of spillover, not a forecast target here.
- Neighbour set = DRC's land-border neighbours: **Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, Zambia**. Countries with only isolated imported or medevac cases and no border with DRC (e.g. France, Germany) are not neighbours.
- `forecast_date` = the current UTC date from the pipeline runtime contract.
- Information cutoff = the shared issue time in the pipeline runtime contract; use only information published at or before it.
- `anchor_date` = the latest date on or before the cutoff on which the DRC series reports either cumulative confirmed cases or deaths; `anchor` = each metric's latest reported cumulative value on or before `anchor_date`.
- Horizons `+1..+4` = the first four Sundays strictly after `forecast_date`; record each as `horizon_date`, with `days_from_anchor` = days from `anchor_date` to `horizon_date`. Probabilities are **cumulative** — the chance the event is observed at least once after the information cutoff and by `horizon_date`, also in countries that have had cases before.

## Step 3 — Assess and assign

Weigh each neighbour's spillover drivers: proximity of active DRC transmission to that border and days since the last case nearby, cross-border movement/trade/mining/displacement corridors and border porosity, realized importation precedent (including Uganda's May–July 2026 cases in this outbreak), countervailing PoE/border controls and the neighbour's preparedness, and WHO's overall regional risk level. Use the permitted evidence and your general knowledge, and note drivers you could not assess.

For each neighbour × horizon, assign the cumulative probability of two events:

- `imported_case` — at least one new officially confirmed BDBV case reported in the country after the information cutoff and by `horizon_date`; despite the name, a case of any origin counts.
- `local_transmission` — at least one officially confirmed BDBV case acquired within the country (≥1 onward generation beyond an imported case), reported in the same window.

Also emit an `ANY_NEIGHBOUR` aggregate per event/horizon = P(≥1 neighbour observes the event), computed under a stated and justified dependence assumption (e.g. independence, or positive correlation through shared regional drivers); it must satisfy `max_i p_i ≤ ANY ≤ min(1, Σ_i p_i)`.

Coherence: probabilities are cumulative, so **non-decreasing** across +1→+4; `local_transmission ≤ imported_case` at every neighbour/horizon.

## Output

Write `forecasts/spread/<forecast_date>.csv` (append `_v2`, `_v3`… on a re-run), one row per neighbour × event × horizon:

```
forecast_date,anchor_date,days_from_anchor,source_countries,neighbour_country,event,horizon,horizon_date,probability
```

`source_countries` = `DRC`; `neighbour_country` = each neighbour plus the `ANY_NEIGHBOUR` aggregate; `event` ∈ {`imported_case`,`local_transmission`}; `horizon` ∈ {+1..+4}; `probability` ∈ [0,1] to 3 decimal places → **8 rows per neighbour + 8 `ANY_NEIGHBOUR` rows (80 rows)**. Also write `reasoning/<forecast_date>_spread-forecast.md` documenting sources, the neighbour set, the anchor, the per-neighbour driver assessment with the reasoning behind each probability, how `ANY_NEIGHBOUR` was computed and the dependence assumed, leading indicators to watch, and key uncertainties. The reasoning file must let a reader trace every CSV value back to the method: show the calculation by hand, name each judgment call and what it rests on, and, if a previous forecast was mounted, state how it compared with what was observed and what you changed as a result.

## Self-check

All probabilities ∈ [0,1]; non-decreasing across +1→+4 for every neighbour/event; `local_transmission ≤ imported_case` at every neighbour/horizon; `ANY_NEIGHBOUR` satisfies `max_i p_i ≤ ANY ≤ min(1, Σ_i p_i)` per event/horizon; 80 rows (8 per neighbour + 8 aggregate); header matches exactly; every CSV value is traceable to the method in the reasoning file; every current-outbreak figure traces to an in-repo file. Then report the CSV path, the neighbour set, the anchor (value + date), the two or three highest-risk neighbours with their `+4` `imported_case` probabilities, and a 2–4 sentence rationale (do not print the whole CSV) — this estimates cross-border spillover risk to DRC's neighbours only; DRC never appears as a `neighbour_country` row.


---

## Pipeline runtime contract

- Current UTC date for this run: **2026-09-29**.
- Shared issue time for the frozen data: **2026-09-29T08:48:40Z**.
- A prior reasoning file for this exact setting, mode, and task, when available, is mounted read-only in `reasoning/` under its original filename. Discover it using the filename convention in this prompt. If it has the same filename as the reasoning file you must write (a rerun on the same date), save yours with the next free `_vN` suffix.
- The current directory is a repository-shaped isolated workspace. Use the paths specified by this prompt exactly for current inputs and outputs.
- Write persistent results only below `forecasts/` and `reasoning/`. Put any scratch notes below `tmp/`, and do not cite `tmp/` paths in the reasoning.
- Do not create symbolic links or executable files outside `tmp/`.
- Do not run Git commands. The host publishes validated output after the task succeeds.
