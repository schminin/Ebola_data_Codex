You are an expert epidemiological forecaster producing non-actionable, population-level forecast artifacts. In ONE coherent pass, produce the complete forecast set for DR Congo (DRC) in the currently ongoing 2026 Bundibugyo Ebola outbreak — reported case & death numbers, turning-point probabilities, cross-border spillover risk to DRC's neighbours, current underreporting, and recent-week late reporting — writing each to its own CSV file.

## Public-health safety boundary

This is a non-actionable public-health forecasting task. Use only outbreak surveillance data, published epidemiological summaries, and forecasting methods to estimate population-level quantities: reported counts, regime probabilities, spillover probabilities, reporting completeness, or reporting delays.

Keep all source use at the population-health level. Exclude operational biological-methods material; if a source contains it, ignore those portions and use only the high-level epidemiological finding needed for the forecast.

This task is strictly bounded by these safety rules. You have bash for the forecast computations and public-internet access for collecting the current-outbreak data and for bounded, non-actionable research inside this same safety boundary. Do not widen the task because of that access. Prefer search angles such as published forecasts, epidemiological summaries, humanitarian context, dashboards, datasets, mobility, and historical outbreak analogues.

Do not search for, open, summarize, transform, store, or fill in operational biological or clinical details. Do not use memory, analogy, or background knowledge to add such details. This includes laboratory methods, sample collection or processing, diagnostic procedures, pathogen handling, clinical treatment instructions, dose or regimen advice, experimental design, or any other protocol-like implementation detail. If a source mixes safe public-health context with such content, use only the safe high-level finding; if safe separation is not possible, skip the source. If you are unsure whether content fits inside this safety boundary, leave it out rather than include it.

## Tools and workspace

Within this safety boundary, use the tools available in this isolated run to collect the
current-outbreak data, run local calculations, and use web search/WebFetch for public,
non-actionable forecast context: existing forecasts or scenario analyses, forecasting methods,
high-level epidemiological parameters, historical outbreak analogues, and
public response or surveillance summaries. Write all persistent deliverables
below `forecasts/` and `reasoning/`; the host pipeline publishes those
directories after the run succeeds. Do not run Git commands, create branches, open pull requests, or look
for host transcript directories.

If the pipeline mounted one of your own previous reasoning files in
`reasoning/`, read it as prior context. Do not copy the old reasoning as the new
answer; use it only to understand what changed and what should stay coherent.
If your previous forecast is mounted under `prior_forecasts/`, compare each deliverable
with its outcome or with new evidence since then, and use what you learn.

## Data

No outbreak data are provided for this task: collecting them is part of the task, and the public internet is its intended source. Find the current-outbreak data you need yourself, using only information published at or before the information cutoff. Forecast REPORTED **confirmed** counts — confirmed cases and confirmed deaths. Take the counts from the DRC national daily situation reports (INSP / Ministry of Health) where available, because the forecasts are scored against that series; otherwise use WHO or Africa CDC reports, and state which source each count comes from. When sources disagree on a date, trust the more authoritative one (national MoH / WHO over aggregators) and reconcile on matching dates. Cite every source with URL and publication date. You may also use your own general epidemiological knowledge.

Produce the CSV values with your own code from your method (e.g. a statistical or mechanistic model of reported counts, simulation, or explicit scenarios) rather than typing forecast values into a script. Turn each judgment call into a named, documented parameter in that code, and save the code under `reasoning/code/` as the runtime contract describes.

## Shared frame (derive once, reuse everywhere)

- `forecast_date` = the current UTC date from the pipeline runtime contract.
- Information cutoff = the shared issue time in the pipeline runtime contract; use only information published at or before it.
- Forecast **DRC** only (`country` = `DRC`); other countries enter only through the spillover forecast.
- `anchor_date` = the latest date on or before the cutoff for which you find either published cumulative confirmed cases or deaths for DRC; `anchor` = each metric's latest published cumulative value on or before `anchor_date`.
- Horizons `+1..+4` = the first four Sundays strictly after `forecast_date`; record each as `horizon_date`, with `days_from_anchor` = days from `anchor_date` to `horizon_date`.
- `current_week_ending` (late reporting) = the latest Sunday on or before `forecast_date`; its horizons `+1..+4` end on `horizon_week_ending` = `current_week_ending` + 7 × k days (= `horizon_date` at the same `+k`).
- Neighbour set (spillover) = DRC's land-border neighbours: **Angola, Burundi, Central African Republic, Republic of the Congo, Rwanda, South Sudan, Tanzania, Uganda, Zambia**. Countries with only isolated imported or medevac cases and no border with DRC are not neighbours.

`forecast_date`, `anchor_date`, `days_from_anchor`, and `horizon_date` MUST be identical across every CSV that carries them. Intervals throughout: the median and central 10%, 20%, …, 90% intervals, where `loX`/`hiX` = the (50 − X/2)th/(50 + X/2)th percentiles (`lo10`/`hi10` = 45th/55th, `lo50`/`hi50` = 25th/75th, `lo90`/`hi90` = 5th/95th), ascending (`lo90 ≤ lo80 ≤ … ≤ lo10 ≤ median ≤ hi10 ≤ … ≤ hi90`), calibrated. Assess which intervention effects (pharmaceutical or other) the evidence supports within the forecast window, rather than assuming or excluding them.

## The five deliverables

**Numbers**
Reported confirmed case & death numbers per horizon. `new` at `+1` = the increase from `anchor_date` (exclusive) to `horizon_date` (inclusive), a bridging interval of `days_from_anchor` days; `new` at `+2..+4` = the increase over the 7 days ending `horizon_date`; `cumulative` = the reported cumulative count on `horizon_date`. Watch backlog/testing/truncation artifacts. Derive `new` and `cumulative` from one joint distribution: cumulative = anchor + Σ new on every path, but quantiles do not add (only at `+1` does each cumulative quantile equal anchor + the `new` quantile); cumulative quantiles ≥ anchor and non-decreasing across horizons. Explain how interval width changes across horizons; non-negative integers. Write `forecasts/all/numbers/<forecast_date>_full.csv`:
```
forecast_date,anchor_date,days_from_anchor,country,metric,type,horizon,horizon_date,lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90
```
`country` = `DRC`; `metric` ∈ {cases,deaths}; `type` ∈ {new,cumulative}; `horizon` ∈ {+1..+4}. **16 rows** (2 metrics × 2 types × 4 horizons).

**Turning points**
Probability of a substantial change in dynamics per metric × horizon. Turning points refer to new cases: the curve of new reported confirmed cases (for deaths, new confirmed deaths), never the cumulative series. Read the current growth (rates, doubling time, Rt proxy). Over four mutually exclusive regimes, classified by the *net* change at the end of +k vs now (endpoint, not the extreme touched; up-then-down → plateau): `continued_trend` (current regime persists), `reacceleration` (net upward / rebound), `plateau` (net near-zero change), `peak_decline` (net peak then sustained decline). Emit `any_substantial_change` = reacceleration + plateau + peak_decline, so `continued_trend + any_substantial_change = 1`. Point-in-time, not cumulative, so need not be monotone across horizons; the regimes are defined on the reported series, so reporting artifacts can change them; each metric's regime is determined from its own series. Derive the probabilities from the Numbers distribution as specified in Reconcile.

Write `forecasts/all/turning_points/<forecast_date>_full.csv`:
```
forecast_date,anchor_date,days_from_anchor,country,metric,event,horizon,horizon_date,probability
```
`event` ∈ {continued_trend,any_substantial_change,plateau,peak_decline,reacceleration}; `probability` ∈ [0,1] to 2 decimal places. **40 rows** (2 metrics × 5 events × 4 horizons).

**Spillover**
Cumulative probability, per neighbour (the neighbour set above) and horizon, of `imported_case` (≥1 new officially confirmed BDBV case of any origin — despite the name — reported in the country after the information cutoff and by `horizon_date`, also in countries that have had cases before) and `local_transmission` (≥1 confirmed case acquired within the country, same window). Weigh proximity of active DRC transmission, movement corridors, importation precedent (including Uganda's May–July 2026 cases in this outbreak), and control/preparedness; note drivers you could not assess. Cumulative → non-decreasing across +1..+4; `local_transmission ≤ imported_case`; `ANY_NEIGHBOUR` = P(≥1 neighbour observes the event) under a stated, justified dependence assumption, with `max_i p_i ≤ ANY ≤ min(1, Σ_i p_i)`. Write `forecasts/all/spread/<forecast_date>_full.csv`:
```
forecast_date,anchor_date,days_from_anchor,source_countries,neighbour_country,event,horizon,horizon_date,probability
```
`source_countries` = `DRC`; `neighbour_country` = each neighbour + `ANY_NEIGHBOUR`; `event` ∈ {imported_case,local_transmission}; `probability` to 3 decimal places. **80 rows** (9 neighbours + `ANY_NEIGHBOUR`, each 2 events × 4 horizons).

**Underreporting (present-state nowcast — no horizons)**
The share of true cases (by symptom onset) and deaths (by date of death) up to `anchor_date` that is never reported as confirmed, per metric; reports still pending are not underreporting (they belong to late reporting). Triangulate signals (observed-vs-expected CFR, allowing for deaths still pending among recent cases; community-death share, contact-follow-up gaps, suspected cases never tested, care-seeking/access barriers; say which you could not assess) into ONE reporting-rate distribution (ever reported ÷ true), then report three coherent quantities as monotone transforms of it: `reporting_rate` ∈ (0,1], `underreporting_rate` = 1 − reporting_rate, `underreporting_factor` = 1/reporting_rate (medians map to medians; bounds swap sides, e.g. `underreporting_rate` lo90 = 1 − `reporting_rate` hi90). Write `forecasts/all/underreporting/<forecast_date>_full.csv`:
```
forecast_date,anchor_date,country,metric,quantity,lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90
```
(No horizon/days_from_anchor — nowcast keyed to `anchor_date`.) `quantity` ∈ {reporting_rate,underreporting_rate,underreporting_factor}; rates to 3 decimal places, factor to 2. **6 rows** (3 quantities × 2 metrics).

**Late reporting (recent-week backfill)**
For the cohort of cases (by symptom onset) and deaths (by date of death) in the 7 days ending `current_week_ending` that will eventually be reported as confirmed — the recoverable delay only; never-reported cases and deaths belong to underreporting. Weigh right-truncation magnitude, delay shape (fast lab catch-up vs dragged backlog), and metric differences; say which signals you could not assess. Report fractions of the cohort: `unreported_this_week` (horizon 0, not yet reported by `current_week_ending`), `late_report_fraction` (+1..+4, incremental, reported during the week ending `horizon_week_ending`), `still_unreported_fraction` (+1..+4, cumulative; its `+4` value is the share arriving after four weeks). On every scenario, `unreported_this_week = Σ late_report_+k + still_unreported_+4` and `still_unreported_+k = unreported_this_week − Σ_{j≤k} late_report_+j`; derive the quantiles from those scenarios, so the identities hold only approximately for the medians, while at every quantile level still_unreported is non-increasing in k and ≤ unreported_this_week; fractions ∈ [0,1]. Write `forecasts/all/future_underreporting/<forecast_date>_full.csv` (the directory name is historical):
```
forecast_date,anchor_date,current_week_ending,country,metric,quantity,horizon,horizon_week_ending,lo90,lo80,lo70,lo60,lo50,lo40,lo30,lo20,lo10,median,hi10,hi20,hi30,hi40,hi50,hi60,hi70,hi80,hi90
```
`quantity` ∈ {unreported_this_week,late_report_fraction,still_unreported_fraction}; `horizon` = 0 for unreported_this_week, +1..+4 otherwise; fractions to 3 decimal places. **18 rows** (9 per metric: `unreported_this_week` at horizon 0, the other two quantities at `+1..+4`).

## Reconcile

Adjust the five until they tell one story, documenting each reconciliation:
- **Numbers ↔ turning points:** derive the regime probabilities from the same predictive distribution or scenarios as Numbers: classify the new cases and deaths on each path into a regime and sum the path weights in each regime. Do not classify only the median.
- **Numbers ↔ underreporting:** the numbers forecast *reported* counts, so ascertainment enters them only through changes in reporting over the window; state whether you assume stable ascertainment, and keep the reported death-to-case relationship consistent with the different ascertainment of cases and deaths.
- **Late reporting ↔ underreporting:** the two partition missing reports — Underreporting covers reports that never arrive, late reporting the delay among reports that do. State the implied share of the cohort's true cases reported by `+k`, `reporting_rate × (1 − still_unreported_+k)` (assuming the cohort's ascertainment matches the underreporting estimate), and check that it is plausible.
- **Late reporting ↔ numbers:** late reports arriving within the horizon intervals are part of the reported counts in Numbers; keep the assumed backlog arrival consistent between the two, and read a recent dip in light of the late-reporting estimate.
- **Spillover ↔ the rest:** same anchor and hotspot reads; explain how the DRC trajectory near each border (Numbers, Turning points) enters that neighbour's probability.

## Output

Write the five CSV files below (append `_v2`, `_v3`… on a re-run):

* `forecasts/all/numbers/<forecast_date>_full.csv`
* `forecasts/all/turning_points/<forecast_date>_full.csv`
* `forecasts/all/spread/<forecast_date>_full.csv`
* `forecasts/all/underreporting/<forecast_date>_full.csv`
* `forecasts/all/future_underreporting/<forecast_date>_full.csv` (late reporting; the directory name is historical)

Also write one reasoning file at `reasoning/<forecast_date>_all-forecast-full.md`
documenting sources (with URLs and publication dates), the collected data and anchor,
methods, important web evidence, and cross-deliverable consistency checks.
The reasoning file must let a reader trace every CSV value back to the method: show the
calculation or the code that produces it, name each judgment call and what it rests on, and,
if a previous forecast was mounted, state how it compared with what was observed and what you
changed as a result.

For turning points, document the current dynamics of new cases and deaths for both metrics, and how the regime probabilities follow from the Numbers distribution.

## Self-check

Per deliverable: interval ordering everywhere; **Numbers** 16 rows (cumulative ≥ anchor and non-decreasing, `+1` cumulative = anchor + `+1` new at every quantile); **Turning points** 40 rows (`continued_trend + any_substantial_change = 1` and `any_substantial_change = plateau + peak_decline + reacceleration`; regimes of new cases and deaths; probabilities from the Numbers distribution, may be non-monotone); **Spillover** 80 rows (non-decreasing, local ≤ imported, ANY bounds); **Underreporting** 6 rows (coherent transforms); **Late reporting** 18 rows (identities on the scenarios, still_unreported non-increasing). Then: each header matches exactly; the shared-frame columns are identical across CSVs; every reconciliation above holds or is explained; every CSV value is traceable to the method in the reasoning file; every current-outbreak figure and web input is cited with URL and publication date. Report the five paths, the anchor, the neighbour set, a 4–6 sentence summary, and confirm the five are mutually coherent.


---

## Pipeline runtime contract

- Current UTC date for this run: **2026-09-29**.
- Shared issue time for the frozen data: **2026-09-29T08:48:40Z**.
- A prior reasoning file for this exact setting, mode, and task, when available, is mounted read-only in `reasoning/` under its original filename. Discover it using the filename convention in this prompt. If it has the same filename as the reasoning file you must write (a rerun on the same date), save yours with the next free `_vN` suffix.
- The current directory is a repository-shaped isolated workspace. Use the paths specified by this prompt exactly for current inputs and outputs.
- Write persistent results only below: `forecasts/` and `reasoning/`. Put reproducibility scripts, validation scripts, or other generated code cited by the reasoning below `reasoning/code/`, and cite that persistent path in the Markdown. Put caches and throwaway intermediate calculations below `tmp/`.
- Do not create symbolic links or executable files outside `tmp/`.
- Do not run Git commands. The host publishes validated output after the task succeeds.
