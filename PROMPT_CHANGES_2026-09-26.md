# Forecast prompt changes, 2026-09-26

**Scope:** the 36 `agents/Forecast*.md` prompts, `agents/NoLimitsAll.md`, and the runtime contract (`make_prompt` in `SETUP_AgentOrchestration.md`).
**Baseline:** prompts at `fc1977b` (2026-08-11); `SETUP_AgentOrchestration.md` at `HEAD`.
**Status:** in the repository only, not yet deployed (see the last section).
**Latest revision:** 2026-09-27: turning points defined on 7-day counts with a fixed tolerance (anchor direction plus endpoint category), in all 13 prompts that forecast them.

## Why

1. **Forecasts were not derived.** None of the 224 saved agent scripts fits a model. Since mid-August they hard-code the forecast values and only write the CSV. The reasoning files state results instead of deriving them: the 22 Sept Numbers medians "500, 485, 470, 455" were chosen because they "allow modest deceleration". Likely causes:
   - prompts that prescribed simple propagation (deaths via a CFR, growth from cumulative counts, a fixed 14-day generation time)
   - anchoring on last week's files
   - thin data
2. **The outbreak changed.** Uganda's episode was declared over on 28 July.
3. **Estimands overlapped.** Underreporting and late reporting both counted pending reports.
4. **Contradictions and repetition** had built up across settings, tasks and the runtime contract.

## All forecast prompts

| Change | Why |
|---|---|
| DRC only (`country` = `DRC`); Uganda becomes a spillover neighbour | Uganda's episode ended on 28 July |
| Shared frame: `forecast_date` = UTC date from the contract; information cutoff = shared issue time; anchor = latest date with both DRC cumulative confirmed cases and deaths; horizons = the first four Sundays strictly after `forecast_date` | The cutoff was undefined; "on/after … verify" horizons were ambiguous |
| Confirmed counts as in the national series; "The DRC series in `data/processed/` is the reference … note any disagreement" | "Trust the more authoritative source" invited overriding the anchor with a figure from a summary |
| Online: "The repository is your only source of current-outbreak case and death figures". The web is for methods, parameters, published forecasts and qualitative context, cited with URL and date | Current counts taken from the web would undo the data setting |
| Online: CSV values come from the agent's own code ("e.g. a statistical or mechanistic model of reported counts, simulation, or explicit scenarios"), with each judgment call a named parameter, saved under `reasoning/code/` | Values were typed in (Why 1) |
| Safety paragraph: "high-level forecasting methods" → "population-level forecasting methods" | It ruled out real forecasting models (Why 1) |
| Offline: no internet, no scripts; shell commands only to find and read files; calculations by hand | "Use `Glob`/`Grep`" named tools Codex does not have |
| Every CSV value must be traceable to the method, with judgment calls named | Reasoning asserted rather than derived |
| Compare the mounted previous forecast (`prior_forecasts/`) with what was observed, and state what changed | Agents adjusted last week's numbers without checking them |
| Agents may use general epidemiological knowledge | Offline Counts Only had no CFR benchmark at all |
| 0/1 probabilities and degenerate intervals need a justification instead of being banned | A blanket ban can contradict the evidence |
| Counts Only prompts no longer name outbreak facts (e.g. "M23-zone gaps"); Underreporting and Late reporting state which signals the evidence cannot assess | The setting must not leak context it withholds |
| One wording per task; data settings differ only in the Evidence list, offline/online only in tool and source rules | The settings had drifted apart |
| Removed: the Full prompts' second access sentence, the "From web sources take …" sentence, the "trust the more authoritative one" clause, "Commit or push only if asked" | Repeated elsewhere, or conflicted with another rule ("no Git") |

## Quantiles (Numbers, Underreporting, Late reporting)

- **Change:** the median plus central 10%, 20%, …, 90% intervals, instead of 50% and 90% only. Columns `lo90,lo80,…,lo10,median,hi10,…,hi90`, ordered `lo90 ≤ … ≤ median ≤ … ≤ hi90`.
- **Why:** scores more of the predictive distribution.
- Each prompt defines `loX`/`hiX` = the (50 − X/2)th/(50 + X/2)th percentiles, with examples, because `lo10` reads like the 10th percentile.

## Per task

**Numbers**
- `new` at `+1` = the increase from `anchor_date` to the first Sunday, the bridging interval the evaluation scores. `+2..+4` = 7-day increases. `cumulative` = the value on `horizon_date`.
- `new` and `cumulative` come from one joint distribution. The cumulative identity holds on each path, but for quantiles only at `+1`. The old rule required it for every quantile, which cannot hold because quantiles do not add.
- Deaths: no prescribed method (was "deaths via a data-estimated CFR"). Agents explain how deaths relate to cases (timing and dependence).
- Intervals are calibrated, and agents explain how their width changes across horizons (was "widening with the horizon").

**Turning points**
- **Definition:** 7-day counts `W(d) = C(d) − C(d − 7 days)` and a tolerance `T = max(k, 0.20 × W0)` (k = 5 cases, 2 deaths), the same at every horizon.
  - Direction at the anchor: `W0` against the week before (`W−1`): growing, stable or declining.
  - Category at each horizon: `Wh` against `W0`: `higher`, `similar` or `lower`.
  - Together they give the regime (`continued_trend`, `plateau`, `peak_decline`, `reacceleration`); the mapping table is in the prompt.
- **Output:** the three category probabilities (24 rows, replacing 40) plus `anchor_weekly_count` (W0), `change_threshold` (T) and `anchor_direction`. The evaluation derives the regime. `any_substantial_change` is gone.
- **Why:**
  - The baseline measured growth of the cumulative series, which cannot turn negative. It also left "substantial" and the regime boundaries undefined.
  - Comparing 7-day counts directly needs no logs or pseudocounts and handles zero counts. On DRC since August, week-to-week changes of 7–17% fall inside the band, so anchors read "stable" and horizons "similar" (the plateau). From 26 July, growth followed by `lower` at every horizon marks the real peak.
  - The anchor direction keeps the turning-point meaning, because a fall after growth is a peak. Without it the categories would only be a coarser Numbers forecast.
  - The tolerances are in the prompt because forecasters need the category boundaries; FluSight also publishes its thresholds.
- **Combined prompts:** category probabilities come from the Numbers distribution. At `+2..+4`, `Wh` is the Numbers `new`; at `+1` it is a full 7-day count.
- **Known limit:** the category compares endpoints, so a turn inside the window that ends near the anchor level (e.g. 100 → 300 → 200 → 100) is `similar`.
- Removed prescribed assumptions: a death change no more likely than a case change, a fixed generation time, a fixed death lag, and a prescribed most likely regime for a contained chain.

**Spillover**
- DRC is the only source. The neighbours are DRC's 9 land neighbours: Uganda in; Kenya and non-bordering medevac countries out.
- Event window: after the cutoff and by `horizon_date`, also for countries that had cases before. `imported_case` = at least one confirmed case of any origin, so `local_transmission ≤ imported_case`. "Sustained" was dropped because it conflicted with "≥1 onward generation".
- `ANY_NEIGHBOUR` may use any justified dependence within `max p_i ≤ ANY ≤ min(1, Σ p_i)`. Before, it assumed independence.
- Probabilities have 3 decimals instead of 2, so rare events no longer round to 0.00.

**Underreporting**
- Estimand: the share of true cases (by onset) or deaths (by date of death) up to `anchor_date` that is never reported. Pending reports belong to late reporting. Before, two readings were mixed.
- The CFR signal must allow for deaths still pending. "Testing backlog", which is a delay, became "suspected cases never tested".
- The quantile mapping between the three quantities is explicit.

**Late reporting**
- The denominator is the cohort's cases or deaths that will eventually be reported. "The week's true cases" had included never-reported ones: on 22 Sept, 6.5% were still missing after 4 weeks while only 26% were ever reported.
- `current_week_ending` = the latest Sunday on or before `forecast_date`, so `horizon_week_ending` = `horizon_date` at each `+k`.
- `still_unreported_+4` = the share arriving after four weeks (was "the bridge to permanent underreporting").

**Combined (`All`) prompts and NoLimits**
- Pharmaceutical effects: agents assess what the evidence supports within the window (was "assume no pharmaceutical-driven decline"). The standalone Numbers and Turning-points prompts now ask this too.
- Reconciliation was rewritten so the tasks share one trajectory and split missing reports between them (implied share reported by `+k` = `reporting_rate × (1 − still_unreported_+k)`).
- NoLimits collects its own data from public sources published by the cutoff, preferring the DRC national sitreps because they are the scored series. It keeps the source-ranking rule and the "dashboards, datasets" search angles. Its structure now matches `ForecastAllDataAllFull.md` apart from data collection.
- Dropped the design rationale "coherence that cannot be enforced when the deliverables are produced independently".

## Runtime contract (`make_prompt`)

- **Shortened to what agents act on:** date, issue time, the prior reasoning file (`_vN` on a same-date rerun, so it does not collide with the read-only prior), workspace paths, write rule, no symlinks, no Git.
- **Offline forecasts:** scratch notes go in `tmp/` and are never cited, because the validator rejects cited `tmp/` paths. Before, the contract told offline agents to save scripts under `reasoning/code/`, contradicting their no-code rule.
- **Removed:**
  - the commit, task, mode and setting lines, which `run-context.json` and `phase-manifest.json` already record
  - the moot `-full` prior rule
  - the `prior_forecasts/` bullet, which Step 1 covers
  - the data line for all agents: it repeated the forecast prompts, contradicted NoLimits and the online web-research agents, and was moot for offline agents
- The unused `task` and `source_commit` arguments were removed.

## Unchanged

- File paths, reasoning-file names, and "append `_v2`, `_v3`… on a re-run" for CSVs. The evaluation loaders read `_vN` suffixes.
- The safety paragraphs, apart from "population-level" and the removed access sentence.

## Risks and follow-ups

- **Web figures.** Under the old wording, the 15 Sept spillover run cited WHO DON612/DON614 for Uganda's cases. If online runs still take neighbour or sitrep counts from the web, add back an explicit sentence.
- **Comparability.** Rounds from now on differ from earlier ones in the country set, the spillover neighbours and window, the turning-point target and schema, the underreporting and late-reporting estimands, and the quantile levels.
- **Tolerances.** The 20% band and the 5-case/2-death floors are provisional. Check their sensitivity before interpreting scores, and fix any change before scoring, not after.
- **Offline load.** Offline agents compute 19 quantiles per row by hand. Watch for ordering slips.
- **Deployment.** Copy `agents/*.md` to `/opt/pipeline/agents/`, and update `/opt/pipeline/orchestrate.py` from the embedded block in `SETUP_AgentOrchestration.md`.
