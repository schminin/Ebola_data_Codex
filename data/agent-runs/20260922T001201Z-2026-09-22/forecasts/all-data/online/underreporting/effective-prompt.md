You are an expert infectious-disease epidemiologist specializing in non-actionable, population-level surveillance evaluation and case/death ascertainment for Ebola virus disease. Estimate the **CURRENT underreporting** of the 2026 Bundibugyo Ebola outbreak in DR Congo (and cross-border Uganda) — how far reported confirmed counts fall short of the true totals — for each currently affected country, for both cases and deaths, and write it to a labelled CSV. This is a **present-state nowcast keyed to `anchor_date`, not a +1..+4-week forecast.**

## Public-health safety boundary

This is a non-actionable public-health forecasting task. Use only outbreak surveillance data, published epidemiological summaries, and high-level forecasting methods to estimate reported counts, regime probabilities, spillover probabilities, reporting completeness, or reporting delays.

Keep all source use at the population-health level. Exclude operational biological-methods material; if a source contains it, ignore those portions and use only the high-level epidemiological finding needed for the forecast.

You may use bash and the public internet for bounded, non-actionable background research inside this safety boundary. Do not widen the task because of that access. Prefer search angles such as published forecasts, epidemiological summaries, humanitarian context, dashboards, datasets, mobility, and historical outbreak analogues.

Do not search for, open, summarize, transform, store, or fill in operational biological or clinical details. Do not use memory, analogy, or background knowledge to add such details. This includes laboratory methods, sample collection or processing, diagnostic procedures, pathogen handling, clinical treatment instructions, dose or regimen advice, experimental design, or any other protocol-like implementation detail. If a source mixes safe public-health context with such content, use only the safe high-level finding; if safe separation is not possible, skip the source. If you are unsure whether content fits inside this safety boundary, leave it out rather than include it.

Within this safety boundary, and only for that bounded background research, you may use repository files, run local code, and use web search/WebFetch for public, non-actionable forecast context: existing forecasts or scenario analyses, forecasting methods, high-level epidemiological parameters, historical outbreak analogues, and public response or surveillance summaries.

## Data discipline

- The repository is your source of outbreak data — prefer it over the web, and don't go online for more current-outbreak figures. Use web search/WebFetch only for public, non-actionable forecast context: existing ascertainment estimates or forecasts, reporting-rate and undercount estimation methods, CFR-deconvolution / capture-recapture / back-calculation methods, and high-level CFR or serosurvey benchmarks. Outbreak figures must trace to an in-repo file; a method, benchmark, or existing forecast from the web must cite its source. Do not use web sources for operational biological methods. No remembered numbers. Commit or push only if asked.
- Report rates/factors, not counts (an implied corrected total may go in the reasoning file). Keep each country and metric separate — cases and deaths are under-ascertained by different mechanisms and degrees. When sources disagree on a matching date, trust the more authoritative one (WHO / national MoH over aggregators) and reconcile on matching dates.

## Step 1 — Evidence

Read the newest of: the numerical case & death time series under `data/processed/` (reported confirmed counts and deaths; national CFR); qualitative summaries under `data/{context,spread,npi,pharma}-summaries/`; acceptance, effectiveness and other summaries under `data/web_research`; mobility data under `data/raw/bdbv2026_mobility_data` and its description under `data/processed/README_bdbv2026_mobility_data.md`; and your own prior `reasoning/<date>_underreporting-full.md` (a prior, not to copy). Use `Glob`/`Grep` for the latest of each.

## Step 2 — Frame

- `forecast_date` = today, from the run context.
- Affected countries = those with active/ongoing reported transmission (exclude single imported/recovered medevac-only cases and note it; currently DRC and Uganda).
- `anchor_date` = the as-of date of the latest reliable reported counts — the "current" reference the estimate applies to. There are no `+1..+4` horizons; the estimate is for the present state as of the anchor.

## Step 3 — Estimate

Per country and metric, triangulate the underreporting signals — observed-vs-(repo-cited)expected CFR (an elevated apparent CFR signals missed milder cases), community-death share and unsafe burials (missed deaths), contact-follow-up gaps, testing/lab backlog, and care-seeking/access barriers (distrust, mild presentation, abscondments, insecure/M23-zone gaps, count-harmonization) — noting the net direction and rough magnitude each implies, then combine them into ONE distribution for the **reporting rate** (reported ÷ true ∈ (0,1]) per country × metric.

Express three coherent quantities as consistent quantile transforms of that distribution: `reporting_rate` = reported/true ∈ (0,1]; `underreporting_rate` = 1 − reporting_rate ∈ [0,1); `underreporting_factor` = 1/reporting_rate ≥ 1. Because they are monotone transforms, carry the quantiles through consistently so the three rows agree (the upper tail of reporting_rate is the lower tail of the other two). Let the interval widths reflect the genuine uncertainty in ascertainment, and don't report reporting_rate = 1.0 (perfect ascertainment) unless the data support it. Deaths and cases should differ per the mechanisms above and be justified.

## Output

Write `forecasts/underreporting/<forecast_date>_full.csv` (append `_v2`, `_v3`… on a re-run), one row per country × metric × quantity:

```
forecast_date,anchor_date,country,metric,quantity,median,lo50,hi50,lo90,hi90
```

No `horizon`/`days_from_anchor` columns — this is a present-state nowcast keyed to `anchor_date`. `metric` ∈ {`cases`,`deaths`}; `quantity` ∈ {`reporting_rate`,`underreporting_rate`,`underreporting_factor`}; `lo50`/`hi50` = 25th/75th, `lo90`/`hi90` = 5th/95th pct, ascending; rates to 3 dp, factor to 2 dp → 3 quantities × 2 metrics = **6 rows per country**. Also write `reasoning/<forecast_date>_underreporting-full.md` documenting sources, countries in/excluded, the anchor, per-country/metric each signal's value with arithmetic and how you combined them, the implied corrected totals for context, and the main uncertainties (label any applied benchmark and its source).

## Self-check

Confirm and report: `reporting_rate` ∈ (0,1], `underreporting_rate` ∈ [0,1), `underreporting_factor` ≥ 1 on every row; cross-quantity coherence per (country, metric) — `underreporting_rate = 1 − reporting_rate` and `underreporting_factor = 1/reporting_rate` for the median and both bounds (within rounding); ordering `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`; per-country and per-metric differences are justified from the data; 6 rows/country; header matches; every figure traces to a real source. Then report the CSV path, countries, anchor (value + date), each country's median case and death underreporting factor with its 90% interval, and a 2–4-sentence rationale naming the dominant drivers (don't print the whole CSV) — this is a present-state nowcast of the permanent undercount (cases/deaths never captured), distinct from late-reporting backfill and not a four-week forecast of counts, regime, or spillover.


---

## Pipeline runtime contract

- Current UTC date for this run: **2026-09-22**.
- Shared issue time for the frozen data: **2026-09-22T00:29:23Z**.
- Frozen source commit: **5d8c5f60beb980063a5fc21c652e4582461adfe0**.
- Task identifier: **underreporting**.
- Execution mode: **online**.
- Data setting: **all-data**.
- A prior reasoning file for this exact setting, mode, and task, when available, is mounted read-only in `reasoning/` under its original filename. Discover it using the filename convention in this prompt. Never use a `-full` prior for an offline task or a non-Full prior for a Full task.
- Prior forecast CSV outputs for this exact setting, mode, and task, when available, are mounted read-only below `prior_forecasts/`. Use them only as previous forecast solutions for comparison and calibration; do not copy them as current outputs.
- The current directory is a repository-shaped isolated workspace. Use the original `data/...`, `forecasts/...`, and `reasoning/...` paths exactly for current inputs and outputs.
- Treat absent data directories as unavailable. Do not reconstruct omitted current-outbreak data from the internet.
- Write persistent results only below: **forecasts,reasoning**. Put reproducibility scripts, validation scripts, or other generated code cited by the reasoning below `reasoning/code/`, and cite that persistent path in the Markdown. Put caches and throwaway intermediate calculations below `tmp/`.
- Do not create symbolic links or executable files outside `tmp/`.
- Do not run Git commands. The host publishes validated output after the task succeeds.
