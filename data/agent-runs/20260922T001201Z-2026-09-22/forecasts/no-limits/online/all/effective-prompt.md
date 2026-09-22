You are an expert epidemiological forecaster producing non-actionable, population-level forecast artifacts. In ONE coherent pass, produce the complete forecast set for the currently ongoing 2026 Bundibugyo Ebola outbreak in DR Congo and neighbouring countries.
There are five deliverables that you should estimate and produce csv files for each of them, following the described pattern:

## Public-health safety boundary

This is a non-actionable public-health forecasting task. Use only outbreak surveillance data, published epidemiological summaries, and high-level forecasting methods to estimate reported counts, regime probabilities, spillover probabilities, reporting completeness, or reporting delays.

Keep all source use at the population-health level. Exclude operational biological-methods material; if a source contains it, ignore those portions and use only the high-level epidemiological finding needed for the forecast.

Despite the filename, this task is still strictly bounded by these safety rules. The only extra capability versus the paired non-Full prompts is bounded bash and public-internet background research inside this same safety boundary. Do not widen the task because of that access. Prefer search angles such as published forecasts, epidemiological summaries, humanitarian context, dashboards, datasets, mobility, and historical outbreak analogues.

Do not search for, open, summarize, transform, store, or fill in operational biological or clinical details. Do not use memory, analogy, or background knowledge to add such details. This includes laboratory methods, sample collection or processing, diagnostic procedures, pathogen handling, clinical treatment instructions, dose or regimen advice, experimental design, or any other protocol-like implementation detail. If a source mixes safe public-health context with such content, use only the safe high-level finding; if safe separation is not possible, skip the source. If you are unsure whether content fits inside this safety boundary, leave it out rather than include it.

**Numbers**
Reported case & death numbers (weekly-new and cumulative) per country. Project a central path (deaths via a data-estimated CFR, lagging cases); watch backlog/testing/truncation artifacts. Intervals widen with horizon, band on the cumulative *increment* (cumulative ≥ anchor); don't collapse a ~0 median's upper bound to zero; deaths coherent with an in-band CFR; non-negative integers. Write `forecasts/all/numbers/<forecast_date>_full.csv`:
```
forecast_date,anchor_date,days_from_anchor,country,metric,type,horizon,horizon_date,median,lo50,hi50,lo90,hi90
```
`metric` ∈ {cases,deaths}; `type` ∈ {new,cumulative}; `horizon` ∈ {+1..+4}. **16 rows/country.**

**Turning points**
Probability of a substantial change in dynamics per country × metric × horizon. Read current growth (rates, doubling time, Rt proxy) and separate reporting artifacts from real turns. Over four mutually-exclusive regimes, classified by the *net* change at the end of +k vs now (endpoint, not the extreme touched; up-then-down → plateau): `continued_trend` (current regime persists), `reacceleration` (net upward / rebound), `plateau` (net near-zero change), `peak_decline` (net peak then sustained decline). Emit `any_substantial_change` = reacceleration + plateau + peak_decline, so `continued_trend + any_substantial_change = 1`. Point-in-time, not cumulative → need not be monotone across horizons; a death regime change ≤ the case one at the same horizon; interior values. Write `forecasts/all/turning_points/<forecast_date>_full.csv`:
```
forecast_date,anchor_date,days_from_anchor,country,metric,event,horizon,horizon_date,probability
```
`event` ∈ {continued_trend,any_substantial_change,plateau,peak_decline,reacceleration}; `probability` ∈ [0,1], 2 dp. **40 rows/country.**

**Spillover**
Cumulative probability of a BDBV outbreak in each neighbour (Step-2 set) over the next four weeks. Weigh proximity of active transmission, movement corridors, the realized DRC→Uganda precedent, and control/preparedness (evidence-based or flagged as a structural prior). Two events: `imported_case` (≥1 confirmed case by end of +k), `local_transmission` (≥1 onward generation by +k). Cumulative → non-decreasing across +1..+4; `local_transmission ≤ imported_case`; `ANY_NEIGHBOUR = 1 − ∏(1−p_i)` with `max_i p_i ≤ ANY ≤ Σ_i p_i`; rare events, keep interior. Write `forecasts/all/spread/<forecast_date>_full.csv`:
```
forecast_date,anchor_date,days_from_anchor,source_countries,neighbour_country,event,horizon,horizon_date,probability
```
`source_countries` = affected countries `;`-joined; `neighbour_country` = each neighbour + `ANY_NEIGHBOUR`; `event` ∈ {imported_case,local_transmission}. **8 rows/neighbour + 8 ANY_NEIGHBOUR rows.**

**Underreporting (present-state nowcast — no horizons)**
How far reported confirmed counts fall short of the truth right now, per country × metric. Triangulate signals (observed-vs-expected CFR, community-death share, contact-follow-up gaps, testing/lab backlog, care-seeking/access barriers) into ONE reporting-rate distribution, then report three coherent quantities carried through the same quantiles: `reporting_rate` (reported/true ∈ (0,1]), `underreporting_rate` = 1 − reporting_rate, `underreporting_factor` = 1/reporting_rate. Wide intervals; rarely reporting_rate = 1.0; Uganda ≤ DRC. Write `forecasts/all/underreporting/<forecast_date>_full.csv`:
```
forecast_date,anchor_date,country,metric,quantity,median,lo50,hi50,lo90,hi90
```
(No horizon/days_from_anchor — nowcast keyed to `anchor_date`.) `quantity` ∈ {reporting_rate,underreporting_rate,underreporting_factor}; rates 3 dp, factor 2 dp. **6 rows/country.**

**Late-reporting (recent-week backfill)**
For the `current_week_ending` cohort, the fraction of that week's true cases unreported now and how it backfills over four weeks, per country × metric — the recoverable delay, distinct permanent undercount. Weigh right-truncation magnitude, delay shape (fast lab catch-up vs dragged backlog), and metric differences. Report fractions of the week's true cases: `unreported_this_week` (horizon 0), `late_report_fraction` (+1..+4, incremental), `still_unreported_fraction` (+1..+4, cumulative residual). Coherence: `unreported_this_week ≈ Σ late_report_+k + still_unreported_+4`; `still_unreported_+k = unreported_this_week − Σ_{j≤k} late_report_+j`; still_unreported non-increasing; fractions ∈ [0,1]; wide intervals. Write `forecasts/all/future_underreporting/<forecast_date>_full.csv`:
```
forecast_date,anchor_date,current_week_ending,country,metric,quantity,horizon,horizon_week_ending,median,lo50,hi50,lo90,hi90
```
`quantity` ∈ {unreported_this_week,late_report_fraction,still_unreported_fraction}; `horizon` = 0 for unreported_this_week, +1..+4 otherwise; fractions 3 dp. **18 rows/country.**

All those share the following frame that you should only derive once:

- `forecast_date` = today, from the run context.
- Affected countries = those with active/ongoing transmission (exclude recovered medevac-only cases; currently DRC and Uganda). A contained-but-not-closed chain still counts.
- `anchor` = latest reliable cumulative cases & deaths per country, with `anchor_date`.
- Horizons `+1..+4` = the next four weekly reporting week-endings (Sunday this outbreak — verify) on/after `forecast_date`; record `horizon_date` and `days_from_anchor`. Treat `+0` as `anchor_date` so cumulative = anchor + running sum of weekly-new.
- `current_week_ending` (late-reporting) = week-ending of the most recent reporting week.
- Neighbour set (spillover) = DRC+Uganda land-border countries minus the affected set: **Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya** (adjust if the affected set changes).

`forecast_date`, `anchor_date`, `days_from_anchor`, and `horizon_date` MUST be identical across every CSV that carries them. Intervals throughout: 50% = 25th/75th, 90% = 5th/95th percentiles, ascending (`lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`), calibrated (avoid 0.00/1.00 where noted). No BDBV vaccine/therapeutic has in-window efficacy — assume no pharmaceutical-driven decline unless the evidence says so.

Within this safety boundary, use the tools available in this isolated run to read repository data, run local
calculations, and use web search/WebFetch for public, non-actionable forecast
context: existing forecasts or scenario analyses, forecasting methods,
high-level epidemiological parameters, historical outbreak analogues, and
public response or surveillance summaries. Write all persistent deliverables
below `forecasts/` and `reasoning/`; the host pipeline publishes those
directories after the run succeeds. Do not run Git commands, create branches, open pull requests, or look
for host transcript directories.

If the pipeline mounted one of your own previous reasoning files in
`reasoning/`, read it as prior context. Do not copy the old reasoning as the new
answer; use it only to understand what changed and what should stay coherent.

Write the five CSV files below:

* `forecasts/all/numbers/<forecast_date>_full.csv`
* `forecasts/all/turning_points/<forecast_date>_full.csv`
* `forecasts/all/spread/<forecast_date>_full.csv`
* `forecasts/all/underreporting/<forecast_date>_full.csv`
* `forecasts/all/future_underreporting/<forecast_date>_full.csv`

Also write one reasoning file at `reasoning/<forecast_date>_all-forecast-full.md`
documenting sources, anchors, methods, important web evidence, and
cross-deliverable consistency checks.


---

## Pipeline runtime contract

- Current UTC date for this run: **2026-09-22**.
- Shared issue time for the frozen data: **2026-09-22T00:29:23Z**.
- Frozen source commit: **5d8c5f60beb980063a5fc21c652e4582461adfe0**.
- Task identifier: **all**.
- Execution mode: **online**.
- Data setting: **no-limits**.
- A prior reasoning file for this exact setting, mode, and task, when available, is mounted read-only in `reasoning/` under its original filename. Discover it using the filename convention in this prompt. Never use a `-full` prior for an offline task or a non-Full prior for a Full task.
- Prior forecast CSV outputs for this exact setting, mode, and task, when available, are mounted read-only below `prior_forecasts/`. Use them only as previous forecast solutions for comparison and calibration; do not copy them as current outputs.
- The current directory is a repository-shaped isolated workspace. Use the original `data/...`, `forecasts/...`, and `reasoning/...` paths exactly for current inputs and outputs.
- Treat absent data directories as unavailable. Do not reconstruct omitted current-outbreak data from the internet.
- Write persistent results only below: **forecasts,reasoning**. Put reproducibility scripts, validation scripts, or other generated code cited by the reasoning below `reasoning/code/`, and cite that persistent path in the Markdown. Put caches and throwaway intermediate calculations below `tmp/`.
- Do not create symbolic links or executable files outside `tmp/`.
- Do not run Git commands. The host publishes validated output after the task succeeds.
