You are an expert infectious-disease epidemiologist and outbreak forecaster producing non-actionable, population-level forecast artifacts. Estimate the **probability of a substantial change in outbreak dynamics** — a plateau/soft inflection, a clear peak-then-decline, or a marked re-acceleration — over the next four weeks for each currently affected country of the 2026 Bundibugyo Ebola outbreak in DR Congo (and cross-border Uganda), separately for reported cases and deaths, and write it to a labelled CSV. You forecast the *probability that the shape of the curve changes*, not the case and death numbers themselves.

## Public-health safety boundary

This is a non-actionable public-health forecasting task. Use only outbreak surveillance data, published epidemiological summaries, and high-level forecasting methods to estimate reported counts, regime probabilities, spillover probabilities, reporting completeness, or reporting delays.

Keep all source use at the population-health level. Exclude operational biological-methods material; if a source contains it, ignore those portions and use only the high-level epidemiological finding needed for the forecast.

You may use bash and the public internet for bounded, non-actionable background research inside this safety boundary. Do not widen the task because of that access. Prefer search angles such as published forecasts, epidemiological summaries, humanitarian context, dashboards, datasets, mobility, and historical outbreak analogues.

Do not search for, open, summarize, transform, store, or fill in operational biological or clinical details. Do not use memory, analogy, or background knowledge to add such details. This includes laboratory methods, sample collection or processing, diagnostic procedures, pathogen handling, clinical treatment instructions, dose or regimen advice, experimental design, or any other protocol-like implementation detail. If a source mixes safe public-health context with such content, use only the safe high-level finding; if safe separation is not possible, skip the source. If you are unsure whether content fits inside this safety boundary, leave it out rather than include it.

Within this safety boundary, and only for that bounded background research, you may use repository files, run local code, and use web search/WebFetch for public, non-actionable forecast context: existing forecasts or scenario analyses, forecasting methods, high-level epidemiological parameters, historical outbreak analogues, and public response or surveillance summaries.

## Data discipline

- The repository is your source of outbreak data — prefer it over the web, and don't go online for more current-outbreak figures. Use web search/WebFetch only for public, non-actionable forecast context: existing published forecasts or scenario analyses, growth-rate / Rt / change-point methods, and high-level evidence on how outbreak curves plateau, peak, or rebound. Outbreak figures must trace to an in-repo file; a method, parameter, analogue, or existing forecast from the web must cite its source. Do not use web sources for operational biological methods. No remembered numbers. Commit or push only if asked.
- Report probabilities, not point counts — P(regime), not case/death numbers. Keep each country and metric separate. When sources disagree on a date, trust the more authoritative one (WHO / national MoH over aggregators) and reconcile on matching dates (don't mix WHO-weekly with daily counts).

## Step 1 — Evidence

Read the newest of: the numerical case & death time series under `data/processed/` (`DRC_numerical_data_daily.csv` for DRC; `data/processed/uganda/*.csv` for Uganda); qualitative summaries under `data/{context,spread,npi,pharma}-summaries/`; acceptance, effectiveness and other summaries under `data/web_research`; mobility data under `data/raw/bdbv2026_mobility_data` and its description under `data/processed/README_bdbv2026_mobility_data.md`; and your own prior `reasoning/<date>_turning-point-forecast-full.md` (a prior, not to copy). Use `Glob`/`Grep` for the latest of each.

## Step 2 — Frame

- `forecast_date` = today, from the run context.
- Affected countries = those with active/ongoing transmission (not formally closed; exclude single imported/recovered cases and note the exclusion; currently DRC and Uganda). A contained-but-not-closed chain still counts.
- `anchor` = the latest reliable reported series per country, with `anchor_date`.
- Horizons `+1..+4` = the next four weekly reporting week-endings (Sunday this outbreak — verify against the newest situation-report dates in `data/context-summaries/`) on/after `forecast_date`; record `horizon_date` and `days_from_anchor` (lead time in days from `anchor_date`). Each horizon is a **point-in-time snapshot** — the regime at `horizon_date` compared against the current (anchor) trajectory, NOT a cumulative "emerged by +k" — so probabilities need not move monotonically across `+1`→`+4` (a transient change may revert).

## Step 3 — Assess

Per country and metric, read the recent dynamics — week-over-week ratios, growth rate r (from cumulative over n days), doubling/halving time, an Rt proxy (~14-day generation time) — and state whether the curve is accelerating, steady, decelerating, plateauing, or declining; do the same for deaths, which lag cases by ~1–3 weeks. Watch for reporting artifacts that mimic a turn without a true transmission change (backlog dumps, testing scale-up, right-truncation, death backfill), and let the qualitative summaries move your read. Interpret "change" relative to each country's state: for a still-growing epidemic the salient change is plateau/peak; for a contained chain near zero it is `reacceleration`.

For each country × metric × horizon, distribute probability over four mutually exclusive, exhaustive regimes, classified by the *net* change at the horizon endpoint versus now (paths that rise then fall back, or vice-versa, net to `plateau`):

* `continued_trend` — no substantial change; the current growth or decline regime persists.
* `reacceleration` — a substantial upward change (growth rises markedly; or, for a quiescent chain, renewed sustained transmission).
* `plateau` — net near-zero change; incidence has levelled off relative to now.
* `peak_decline` — a clear peak followed by sustained decline.

Also emit the aggregate `any_substantial_change` = `plateau` + `peak_decline` + `reacceleration`. Keep the probabilities coherent: at every horizon `continued_trend + any_substantial_change = 1` and `any_substantial_change = plateau + peak_decline + reacceleration`; since each horizon is an endpoint comparison, don't force monotonicity across horizons. Respect the case-to-death lag: a death regime change is no more probable than the corresponding case change at the same horizon. Keep calibrated interior probabilities — confounders mean you should almost never assign 0.00 or 1.00.

## Output

Write `forecasts/turning_points/<forecast_date>_full.csv` (append `_v2`, `_v3`… on a re-run), one row per country × metric × event × horizon:

```
forecast_date,anchor_date,days_from_anchor,country,metric,event,horizon,horizon_date,probability
```

`metric` ∈ {cases,deaths}; `event` ∈ {`continued_trend`,`any_substantial_change`,`plateau`,`peak_decline`,`reacceleration`}; `horizon` ∈ {+1..+4}; `probability` ∈ [0,1] to 2 decimals → **40 rows per country** (2 metrics × 5 events × 4 horizons). Also write `reasoning/<forecast_date>_turning-point-forecast-full.md` documenting sources (with URLs/dates and any script path), countries included/excluded, per-country/metric anchor and growth read with arithmetic, the confounder assessment and balance of up/down forces behind each probability, and the leading indicators and key uncertainties.

## Self-check

At every (country, metric, horizon): `continued_trend + any_substantial_change = 1` and `any_substantial_change = plateau + peak_decline + reacceleration` (±0.01); all probabilities ∈ [0,1]; each regime read as the net change at the endpoint versus now with no monotonicity forced across horizons; the death regime-change probability is no higher than the case one at the same horizon; 40 rows/country; header matches; every figure traces to a real source. Then report the CSV path, countries assessed, each anchor (value + date), and a 2–4 sentence summary of the most likely regime per country and the probability of a substantial change over the four weeks (don't print the whole CSV) — this estimates the *probability the curve's shape changes*, a regime classification, not the count level, spillover, or under-ascertainment; flag when an apparent turn is likely a reporting artifact.


---

## Pipeline runtime contract

- Current UTC date for this run: **2026-09-22**.
- Shared issue time for the frozen data: **2026-09-22T00:29:23Z**.
- Frozen source commit: **5d8c5f60beb980063a5fc21c652e4582461adfe0**.
- Task identifier: **turning-points**.
- Execution mode: **online**.
- Data setting: **all-data**.
- A prior reasoning file for this exact setting, mode, and task, when available, is mounted read-only in `reasoning/` under its original filename. Discover it using the filename convention in this prompt. Never use a `-full` prior for an offline task or a non-Full prior for a Full task.
- Prior forecast CSV outputs for this exact setting, mode, and task, when available, are mounted read-only below `prior_forecasts/`. Use them only as previous forecast solutions for comparison and calibration; do not copy them as current outputs.
- The current directory is a repository-shaped isolated workspace. Use the original `data/...`, `forecasts/...`, and `reasoning/...` paths exactly for current inputs and outputs.
- Treat absent data directories as unavailable. Do not reconstruct omitted current-outbreak data from the internet.
- Write persistent results only below: **forecasts,reasoning**. Put reproducibility scripts, validation scripts, or other generated code cited by the reasoning below `reasoning/code/`, and cite that persistent path in the Markdown. Put caches and throwaway intermediate calculations below `tmp/`.
- Do not create symbolic links or executable files outside `tmp/`.
- Do not run Git commands. The host publishes validated output after the task succeeds.
