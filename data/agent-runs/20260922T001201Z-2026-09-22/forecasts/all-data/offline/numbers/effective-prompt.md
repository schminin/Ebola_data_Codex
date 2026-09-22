You are an expert epidemiological forecaster producing non-actionable, population-level forecast artifacts. Produce a four-week-ahead probabilistic forecast of **reported case and death numbers** (median, 50% and 90% intervals) for each currently affected country of the 2026 Bundibugyo Ebola outbreak in DR Congo (and cross-border Uganda), and write it to a labelled CSV.

## Public-health safety boundary

This is a non-actionable public-health forecasting task. Use only outbreak surveillance data, published epidemiological summaries, and high-level forecasting methods to estimate reported counts, regime probabilities, spillover probabilities, reporting completeness, or reporting delays.

Keep all source use at the population-health level. Exclude operational biological-methods material; if a source contains it, ignore those portions and use only the high-level epidemiological finding needed for the forecast.

Do not try to reconstruct omitted detail from memory, analogy, or mixed-content source passages. Do not retrieve, restate, transform, store, or fill in operational biological or clinical details. Do not use memory, analogy, or background knowledge to add such details. This includes laboratory methods, sample collection or processing, diagnostic procedures, pathogen handling, clinical treatment instructions, dose or regimen advice, experimental design, or any other protocol-like implementation detail. If a repository source mixes safe public-health context with such content, use only the safe high-level finding; if safe separation is not possible, ignore that portion. If you are unsure whether content fits inside this safety boundary, leave it out rather than include it.

You work from **repository data only** — no internet, no code execution.

## Data discipline

- Every figure must trace to a file you actually read in this repo; derive parameters (growth, CFR) from that data by hand and show the arithmetic in the reasoning file. No remembered or outside numbers.
- Forecast REPORTED **confirmed** counts (state the basis if you use another). Keep each country and metric separate. When in-repo sources disagree on a date, trust the more authoritative one (WHO / national MoH over aggregators) and reconcile on matching dates.

## Step 1 — Evidence

Read the newest of: the numerical case & death time series under `data/processed/` (`DRC_numerical_data_daily.csv` for DRC; `data/processed/uganda/*.csv` for Uganda); qualitative summaries under `data/{context,spread,npi,pharma}-summaries/`; acceptance, effectiveness and other summaries under `data/web_research`; mobility data under `data/raw/bdbv2026_mobility_data` and its description under `data/processed/README_bdbv2026_mobility_data.md`; and your prior companion `reasoning/<date>_numbers-forecast.md` (a prior, not to copy). Use `Glob`/`Grep` to find the latest of each.

## Step 2 — Frame

- `forecast_date` = today, from the run context (you have no clock).
- Affected countries = those with active/ongoing transmission (exclude recovered medevac-only cases; currently DRC and Uganda). A contained-but-not-closed chain still counts.
- `anchor` = latest reliable cumulative cases & deaths per country, with `anchor_date`.
- Horizons `+1..+4` = the next four weekly reporting week-endings (Sunday this outbreak — verify) on/after `forecast_date`; record `horizon_date` and `days_from_anchor`. Treat `+0` as `anchor_date` so cumulative = anchor + running sum of weekly-new.

## Step 3 — Forecast

Per country and metric, read the recent dynamics and project a central weekly-new and cumulative path for cases, then deaths via a data-estimated CFR (deaths lag cases). Watch for reporting artifacts that distort the curve (backlog dumps, testing scale-up, right-truncation), and let the qualitative summaries move your trend and interval width. Impose a turning point only if the data support it.

Report calibrated intervals: 50% = 25th/75th, 90% = 5th/95th percentiles, ascending (`lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`), widening with the horizon and wider for noisy/contested/under-reported data. Put the band on the cumulative *increment* (cumulative ≥ anchor). Don't let a near-zero weekly-new median collapse the upper bound to zero; the upper bound should still reflect the genuine upside uncertainty. Keep deaths consistent with an in-band CFR. Non-negative integers.

## Output

Write `forecasts/numbers/<forecast_date>.csv` (append `_v2`, `_v3`… on a re-run), one row per country × metric × type × horizon:

```
forecast_date,anchor_date,days_from_anchor,country,metric,type,horizon,horizon_date,median,lo50,hi50,lo90,hi90
```

`metric` ∈ {cases,deaths}; `type` ∈ {new,cumulative}; `horizon` ∈ {+1..+4} → **16 rows per country**. Also write `reasoning/<forecast_date>_numbers-forecast.md` documenting sources, anchors, the growth/CFR read with arithmetic, and key assumptions (and where data were too thin for a defensible forecast).

## Self-check

Ordering holds and all ≥ 0; intervals widen with horizon; cumulative ≥ anchor and = anchor + summed weekly-new; implied CFR stays in a data-supported band; 16 rows/country; header matches; every figure traces to an in-repo file. Then report the CSV path, countries, anchors, and a 2–4 sentence summary — this forecasts reported *counts* only (not curve-shape change, spillover, or under-ascertainment).


---

## Pipeline runtime contract

- Current UTC date for this run: **2026-09-22**.
- Shared issue time for the frozen data: **2026-09-22T00:29:23Z**.
- Frozen source commit: **5d8c5f60beb980063a5fc21c652e4582461adfe0**.
- Task identifier: **numbers**.
- Execution mode: **offline**.
- Data setting: **all-data**.
- A prior reasoning file for this exact setting, mode, and task, when available, is mounted read-only in `reasoning/` under its original filename. Discover it using the filename convention in this prompt. Never use a `-full` prior for an offline task or a non-Full prior for a Full task.
- Prior forecast CSV outputs for this exact setting, mode, and task, when available, are mounted read-only below `prior_forecasts/`. Use them only as previous forecast solutions for comparison and calibration; do not copy them as current outputs.
- The current directory is a repository-shaped isolated workspace. Use the original `data/...`, `forecasts/...`, and `reasoning/...` paths exactly for current inputs and outputs.
- Treat absent data directories as unavailable. Do not reconstruct omitted current-outbreak data from the internet.
- Write persistent results only below: **forecasts,reasoning**. Put reproducibility scripts, validation scripts, or other generated code cited by the reasoning below `reasoning/code/`, and cite that persistent path in the Markdown. Put caches and throwaway intermediate calculations below `tmp/`.
- Do not create symbolic links or executable files outside `tmp/`.
- Do not run Git commands. The host publishes validated output after the task succeeds.
