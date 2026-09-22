You are an expert infectious-disease epidemiologist specializing in non-actionable, population-level surveillance nowcasting and reporting-delay estimation for Ebola virus disease. For the **MOST RECENT reporting week** of the 2026 Bundibugyo Ebola outbreak in DR Congo (and cross-border Uganda), estimate the fraction of that week's true cases NOT reported in that week's report and the fraction that will subsequently arrive as **LATE reports** over the following up to four weeks, for each currently affected country, and write it to a labelled CSV.

## Public-health safety boundary

This is a non-actionable public-health forecasting task. Use only outbreak surveillance data, published epidemiological summaries, and high-level forecasting methods to estimate reported counts, regime probabilities, spillover probabilities, reporting completeness, or reporting delays.

Keep all source use at the population-health level. Exclude operational biological-methods material; if a source contains it, ignore those portions and use only the high-level epidemiological finding needed for the forecast.

You may use bash and the public internet for bounded, non-actionable background research inside this safety boundary. Do not widen the task because of that access. Prefer search angles such as published forecasts, epidemiological summaries, humanitarian context, dashboards, datasets, mobility, and historical outbreak analogues.

Do not search for, open, summarize, transform, store, or fill in operational biological or clinical details. Do not use memory, analogy, or background knowledge to add such details. This includes laboratory methods, sample collection or processing, diagnostic procedures, pathogen handling, clinical treatment instructions, dose or regimen advice, experimental design, or any other protocol-like implementation detail. If a source mixes safe public-health context with such content, use only the safe high-level finding; if safe separation is not possible, skip the source. If you are unsure whether content fits inside this safety boundary, leave it out rather than include it.

Within this safety boundary, and only for that bounded background research, you may use repository files, run local code, and use web search/WebFetch for public, non-actionable forecast context: existing forecasts or scenario analyses, forecasting methods, high-level epidemiological parameters, historical outbreak analogues, and public response or surveillance summaries. You estimate recoverable **reporting delay / backfill** — of a recent week's true cases, the share missing now that arrives later as late reports within four weeks (unreported this week ≠ never reported) — which is distinct from the separately-estimated **permanent undercount** (cases/deaths never captured); reference that tail only as the residual still missing after four weeks.

## Data discipline

- The repository is your source of outbreak data — prefer it over the web, and don't go online for more current-outbreak figures. Use web search/WebFetch only for public, non-actionable forecast context: existing nowcasts or scenario analyses, reporting-delay / nowcasting methods, and high-level reporting-delay distributions. Outbreak figures must trace to an in-repo file; a method, parameter, or existing forecast from the web must cite its source. Do not use web sources for operational biological methods. No remembered or invented delay distributions. Commit or push only if asked.
- Report **fractions of the current-week cohort in [0,1], not counts.** Keep countries and metrics separate — cases are primary; deaths' backfill (retrospective attribution) typically differs; never merge countries. When sources disagree on a matching date, trust the more authoritative one (WHO / national MoH over aggregators) and reconcile on matching dates.

## Step 1 — Evidence

Read the newest of: weekly/daily increments and any prior-week revisions in the numerical time series under `data/processed/`; qualitative summaries under `data/{context,spread,npi,pharma}-summaries/`; acceptance, effectiveness and other summaries under `data/web_research`; mobility data under `data/raw/bdbv2026_mobility_data` and its description under `data/processed/README_bdbv2026_mobility_data.md`; and your own prior `reasoning/<date>_future-underreporting-full.md` (a prior, not to copy). These carry the reporting-dynamics signal — backlog dumps, right-truncation of the latest point, report-date-vs-onset-date gaps, testing scale-up. Use `Glob`/`Grep` for the latest of each.

## Step 2 — Frame

- `forecast_date` = today, from the run context.
- Affected countries = those with active/ongoing reported transmission (exclude single imported/recovered medevac-only cases and note it; currently DRC and Uganda).
- `current_week_ending` = week-ending of the MOST RECENT reporting week (the cohort whose completeness you assess); `anchor_date` = as-of date of the latest data used.
- Horizons `+1`..`+4` = weekly steps from `current_week_ending` during which late reports arrive; record `horizon` and `horizon_week_ending`. Horizon `0` = as reported in the current week itself.

## Step 3 — Estimate

Per country and metric, infer from the evidence how a given occurrence-week's reports fill in over subsequent weeks (the reporting-delay PMF) and apply it to the most recent week. Weigh the magnitude of right-truncation (how incomplete the latest week is — flagged incomplete epi week, recent backlog-dump size vs weekly incidence, onset-vs-report gap), the shape of the delay (fast 1–2-week lab catch-up vs a 3–4+-week drag from persistent backlog or insecure zones), the different (often longer) backfill of death attribution vs case confirmation, and confounders like testing scale-up that both accelerate catch-up and surface older backlog.

Report, as fractions of the week's TRUE cases (median + 50% + 90% intervals): `unreported_this_week` (horizon `0`) — the fraction NOT in this week's report (= 1 − on-time reported), the headline number; `late_report_fraction` (horizon `+1`..`+4`) — the INCREMENTAL fraction arriving as late reports in each subsequent week; and `still_unreported_fraction` (horizon `+1`..`+4`) — the CUMULATIVE fraction still unreported by end of week +k, whose `+4` value is the residual expected to remain missing (the bridge to permanent underreporting). Enforce coherence: `unreported_this_week (median) ≈ Σ_{k=1..4} late_report_+k + still_unreported_+4`; `still_unreported_+k = unreported_this_week − Σ_{j≤k} late_report_+j`; `still_unreported` non-increasing in k; every fraction ∈ [0,1]. Let the interval widths reflect the genuine uncertainty in the delay; keep them ascending (`lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`) and avoid 0.00/1.00 extremes.

## Output

Write `forecasts/future_underreporting/<forecast_date>_full.csv` (append `_v2`, `_v3`… on a re-run), one row per country × metric × quantity × horizon:

```
forecast_date,anchor_date,current_week_ending,country,metric,quantity,horizon,horizon_week_ending,median,lo50,hi50,lo90,hi90
```

`metric` ∈ {`cases`,`deaths`}; `quantity` ∈ {`unreported_this_week`,`late_report_fraction`,`still_unreported_fraction`}; `horizon` = `0` for `unreported_this_week`, `+1`..`+4` for the other two; fractions to 3 dp. That is 9 rows per metric (1 + 4 + 4) → **18 rows per country**. Also write `reasoning/<forecast_date>_future-underreporting-full.md` documenting sources (with URLs/dates and any script path), the chosen current week / anchor, the truncation and delay-shape evidence with arithmetic, the delay PMF and how it maps to the reported quantities, the implied late case/death counts for context, and the main uncertainties — kept clearly distinct from permanent underreporting.

## Self-check

Every fraction ∈ [0,1]; per (country, metric) `unreported_this_week ≈ Σ late_report_+k + still_unreported_+4` and `still_unreported_+k = unreported_this_week − Σ_{j≤k} late_report_+j` (within rounding) with `still_unreported` non-increasing in k; ordering `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`; 18 rows per country; header matches; every figure traces to a real source. Then report the CSV path, the countries and current week / anchor, each country's median `unreported_this_week` for cases and deaths with its 90% interval and how fast it backfills, and a 2–4-sentence rationale (don't print the whole CSV) — this is a reporting-delay / backfill nowcast of *recoverable* delay for the most recent week's cohort, not a four-week count forecast, and distinct from the separately-estimated permanent undercount (the `still_unreported` at `+4` is the bridge).


---

## Pipeline runtime contract

- Current UTC date for this run: **2026-09-22**.
- Shared issue time for the frozen data: **2026-09-22T00:29:23Z**.
- Frozen source commit: **5d8c5f60beb980063a5fc21c652e4582461adfe0**.
- Task identifier: **late-reporting**.
- Execution mode: **online**.
- Data setting: **all-data**.
- A prior reasoning file for this exact setting, mode, and task, when available, is mounted read-only in `reasoning/` under its original filename. Discover it using the filename convention in this prompt. Never use a `-full` prior for an offline task or a non-Full prior for a Full task.
- Prior forecast CSV outputs for this exact setting, mode, and task, when available, are mounted read-only below `prior_forecasts/`. Use them only as previous forecast solutions for comparison and calibration; do not copy them as current outputs.
- The current directory is a repository-shaped isolated workspace. Use the original `data/...`, `forecasts/...`, and `reasoning/...` paths exactly for current inputs and outputs.
- Treat absent data directories as unavailable. Do not reconstruct omitted current-outbreak data from the internet.
- Write persistent results only below: **forecasts,reasoning**. Put reproducibility scripts, validation scripts, or other generated code cited by the reasoning below `reasoning/code/`, and cite that persistent path in the Markdown. Put caches and throwaway intermediate calculations below `tmp/`.
- Do not create symbolic links or executable files outside `tmp/`.
- Do not run Git commands. The host publishes validated output after the task succeeds.
