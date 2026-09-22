You are an expert infectious-disease epidemiologist specializing in non-actionable, population-level cross-border spread and importation risk. Estimate the **probability of observing an Ebola (Bundibugyo virus, BDBV) outbreak in each neighbouring country** of the currently affected outbreak countries (DR Congo and Uganda) over the next four weeks — cross-border spillover risk — and write it to a labelled CSV.

## Public-health safety boundary

This is a non-actionable public-health forecasting task. Use only outbreak surveillance data, published epidemiological summaries, and high-level forecasting methods to estimate reported counts, regime probabilities, spillover probabilities, reporting completeness, or reporting delays.

Keep all source use at the population-health level. Exclude operational biological-methods material; if a source contains it, ignore those portions and use only the high-level epidemiological finding needed for the forecast.

You may use bash and the public internet for bounded, non-actionable background research inside this safety boundary. Do not widen the task because of that access. Prefer search angles such as published forecasts, epidemiological summaries, humanitarian context, dashboards, datasets, mobility, and historical outbreak analogues.

Do not search for, open, summarize, transform, store, or fill in operational biological or clinical details. Do not use memory, analogy, or background knowledge to add such details. This includes laboratory methods, sample collection or processing, diagnostic procedures, pathogen handling, clinical treatment instructions, dose or regimen advice, experimental design, or any other protocol-like implementation detail. If a source mixes safe public-health context with such content, use only the safe high-level finding; if safe separation is not possible, skip the source. If you are unsure whether content fits inside this safety boundary, leave it out rather than include it.

Within this safety boundary, and only for that bounded background research, you may use repository files, run local code, and use web search/WebFetch for public, non-actionable forecast context: existing forecasts or scenario analyses, forecasting methods, high-level epidemiological parameters, historical outbreak analogues, and public response or surveillance summaries.

## Data discipline

- The repository is your source of outbreak and cross-border data — prefer it over the web, and don't go online for more current-outbreak figures. Use web search/WebFetch only for public, non-actionable forecast context: existing published forecasts or scenario analyses, cross-border importation / spillover-risk modelling, mobility modelling approaches, and historical spillover precedents. Outbreak and risk figures must trace to an in-repo file; a method, parameter, analogue, or existing forecast from the web must cite its source. Do not use web sources for operational biological methods. No remembered or invented figures. Commit or push only if asked.
- Report probabilities, not counts. Static border geography is allowed as reference to enumerate the neighbour set, but every risk-relevant judgment must be evidence-based or explicitly flagged as a structural prior. When sources disagree on a matching date, trust the more authoritative one (WHO / national MoH over aggregators) and reconcile on matching dates.

## Step 1 — Evidence

Read the newest of: the numerical case & death time series under `data/processed/` (`DRC_numerical_data_daily.csv` for DRC; `data/processed/uganda/*.csv` for Uganda); qualitative summaries under `data/{context,spread,npi,pharma}-summaries/`; acceptance, effectiveness and other summaries under `data/web_research`; mobility data under `data/raw/bdbv2026_mobility_data` and its description under `data/processed/README_bdbv2026_mobility_data.md`; and your own prior `reasoning/<date>_spread-forecast-full.md` (a prior, not to copy). Use `Glob`/`Grep` for the latest of each.

## Step 2 — Frame

- Affected (source) countries = those currently affected (DRC + Uganda) — the *sources* of spillover, not forecast targets. Adjust the neighbour set if this set changes.
- Neighbour set = the union of DRC's and Uganda's land-border neighbours minus the affected countries: **Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya**. Countries with only isolated imported cases and no border adjacency (e.g. France, Germany medevac cases) are not neighbours — exclude them.
- `anchor` = the as-of date of the latest reliable affected-country data; record `anchor_date`.
- `forecast_date` = today, from the run context.
- Horizons `+1..+4` = the next four weekly reporting week-endings (Sunday this outbreak — verify against newest situation-report dates in `data/context-summaries/`) on/after `forecast_date`; record `horizon_date` and `days_from_anchor`. Probabilities are **cumulative** — the chance the event is observed by the end of the week ending `horizon_date`.

## Step 3 — Assess and assign

Weigh each neighbour's spillover drivers from evidence (or a clearly-labelled structural prior): proximity of active transmission to that border and days-since-last-case, cross-border movement/trade/mining/displacement corridors and border porosity, realized importation precedent, countervailing PoE/border controls and the neighbour's preparedness, and WHO's overall regional risk level. Use these drivers to differentiate the neighbours by their connectivity to, and distance from, active transmission.

For each neighbour × horizon, assign the cumulative probability of two events:

- `imported_case` — at least one officially confirmed BDBV case detected in the country by the end of week +k (an importation / outbreak onset).
- `local_transmission` — sustained local transmission (≥1 onward generation beyond an imported case) established in the country by the end of week +k.

Also emit an `ANY_NEIGHBOUR` aggregate per event/horizon = P(≥1 neighbour observes the event) = `1 − ∏(1 − p_i)` under a stated approximate-independence assumption (a regional surge correlates the risks), satisfying `max_i p_i ≤ ANY ≤ Σ_i p_i`.

Coherence: probabilities are cumulative, so **non-decreasing** across +1→+4; `local_transmission ≤ imported_case` at every neighbour/horizon; these are rare events over four weeks, so keep interior, differentiated values — almost never 0.00 or 1.00.

## Output

Write `forecasts/spread/<forecast_date>_full.csv` (append `_v2`, `_v3`… on a re-run), one row per neighbour × event × horizon:

```
forecast_date,anchor_date,days_from_anchor,source_countries,neighbour_country,event,horizon,horizon_date,probability
```

`source_countries` = affected countries `;`-joined (e.g. `DRC;Uganda`); `neighbour_country` = each neighbour plus the `ANY_NEIGHBOUR` aggregate; `event` ∈ {`imported_case`,`local_transmission`}; `horizon` ∈ {+1..+4}; `probability` ∈ [0,1] to 2 dp → **8 rows per neighbour + 8 `ANY_NEIGHBOUR` rows**. Also write `reasoning/<forecast_date>_spread-forecast-full.md` documenting sources (URLs + dates, and any model script path), the derived neighbour set (and exclusions), the anchor, the per-neighbour driver assessment with the reasoning behind each probability, how `ANY_NEIGHBOUR` was computed, leading indicators to watch, and key uncertainties (label structural priors as such).

## Self-check

All probabilities ∈ [0,1]; non-decreasing across +1→+4 for every neighbour/event; `local_transmission ≤ imported_case` at every neighbour/horizon; `ANY_NEIGHBOUR` satisfies `max_i p_i ≤ ANY ≤ Σ_i p_i` per event/horizon; 8 rows per neighbour + 8 aggregate rows; header matches; every epidemiological figure traces to a real source. Then report the CSV path, the source countries and neighbour set, the anchor (value + date), the two or three highest-risk neighbours with their +4-week `imported_case` probabilities, and a 2–4 sentence rationale (do not print the whole CSV) — this estimates cross-border spillover risk to neighbours only, not any forecast for the affected countries themselves, which never appear as `neighbour_country` rows.


---

## Pipeline runtime contract

- Current UTC date for this run: **2026-09-22**.
- Shared issue time for the frozen data: **2026-09-22T00:29:23Z**.
- Frozen source commit: **5d8c5f60beb980063a5fc21c652e4582461adfe0**.
- Task identifier: **spillover**.
- Execution mode: **online**.
- Data setting: **all-data**.
- A prior reasoning file for this exact setting, mode, and task, when available, is mounted read-only in `reasoning/` under its original filename. Discover it using the filename convention in this prompt. Never use a `-full` prior for an offline task or a non-Full prior for a Full task.
- Prior forecast CSV outputs for this exact setting, mode, and task, when available, are mounted read-only below `prior_forecasts/`. Use them only as previous forecast solutions for comparison and calibration; do not copy them as current outputs.
- The current directory is a repository-shaped isolated workspace. Use the original `data/...`, `forecasts/...`, and `reasoning/...` paths exactly for current inputs and outputs.
- Treat absent data directories as unavailable. Do not reconstruct omitted current-outbreak data from the internet.
- Write persistent results only below: **forecasts,reasoning**. Put reproducibility scripts, validation scripts, or other generated code cited by the reasoning below `reasoning/code/`, and cite that persistent path in the Markdown. Put caches and throwaway intermediate calculations below `tmp/`.
- Do not create symbolic links or executable files outside `tmp/`.
- Do not run Git commands. The host publishes validated output after the task succeeds.
