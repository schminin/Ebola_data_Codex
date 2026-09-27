You are an expert infectious-disease epidemiologist and outbreak forecaster producing non-actionable, population-level forecast artifacts. Estimate the **probability of a turning point in weekly reported incidence** — whether the 7-day count at each of the next four Sundays is higher than, similar to, or lower than at the anchor, which, read against the current direction, shows whether the trend continues, levels off, peaks, or re-accelerates — for DR Congo (DRC) in the 2026 Bundibugyo Ebola outbreak, separately for reported confirmed cases and deaths, and write the probabilities to a labelled CSV.

## Public-health safety boundary

This is a non-actionable public-health forecasting task. Use only outbreak surveillance data, published epidemiological summaries, and population-level forecasting methods to estimate the probabilities of growth regimes in reported counts.

Keep all source use at the population-health level. Exclude operational biological-methods material; if a source contains it, ignore those portions and use only the high-level epidemiological finding needed for the forecast.

Do not search for, open, summarize, transform, store, or fill in operational biological or clinical details. Do not use memory, analogy, or background knowledge to add such details. This includes laboratory methods, sample collection or processing, diagnostic procedures, pathogen handling, clinical treatment instructions, dose or regimen advice, experimental design, or any other protocol-like implementation detail. If a source mixes safe public-health context with such content, use only the safe high-level finding; if safe separation is not possible, skip the source. If you are unsure whether content fits inside this safety boundary, leave it out rather than include it.

Within this safety boundary, you may read repository files and write and run local code to compute, simulate, and validate the forecast. Use web search/WebFetch for bounded background research: public, non-actionable forecast context such as existing forecasts or scenario analyses, forecasting methods, high-level epidemiological parameters, historical outbreak analogues, and public response or surveillance summaries.

## Data discipline

- The repository is your only source of current-outbreak case and death figures. Use web search/WebFetch for public, non-actionable forecast context: existing published forecasts or scenario analyses, growth-rate / Rt / change-point methods, and high-level evidence on how outbreak curves plateau, peak, or rebound; you may also read public qualitative context about this outbreak (e.g. the response, access, security, or surveillance situation). Current-outbreak figures must trace to an in-repo file; anything taken from the web must cite its source (URL and date). You may also use your own general epidemiological knowledge. Do not use web sources for operational biological methods.
- Produce the CSV values with your own code from your method (e.g. a statistical or mechanistic model of reported counts, simulation, or explicit scenarios) rather than typing forecast values into a script. Turn each judgment call into a named, documented parameter in that code, and save the code under `reasoning/code/` as the runtime contract describes.
- Report probabilities, not point counts — P(category), not case/death numbers. The categories refer to reported confirmed cases and confirmed deaths as in the national series. Keep each metric separate. The DRC series in `data/processed/` is the reference for all counts; other sources help interpret it. When they disagree, note any disagreement with the series (don't mix WHO-weekly with daily counts).

## Step 1 — Evidence

Read the newest of: the numerical case & death time series under `data/processed/` (`DRC_numerical_data_daily.csv`); qualitative summaries under `data/{context,spread,npi,pharma}-summaries/`; acceptance, effectiveness and other summaries under `data/web_research`; mobility data under `data/raw/bdbv2026_mobility_data` and its description under `data/processed/README_bdbv2026_mobility_data.md`; and your own prior `reasoning/<date>_turning-point-forecast-full.md` (a prior, not to copy). List or search the directories to find the latest of each. If your previous forecast for this task is mounted under `prior_forecasts/`, compare it with what has since occurred at horizons that have passed, and use what you learn.

## Step 2 — Frame

- `forecast_date` = the current UTC date from the pipeline runtime contract.
- Information cutoff = the shared issue time in the pipeline runtime contract; use only information published at or before it.
- Forecast **DRC** only (`country` = `DRC`); other countries enter only through the spillover forecast.
- `anchor_date` = the latest date on or before the cutoff on which the DRC series reports both cumulative confirmed cases and deaths; `anchor` = those two values.
- Horizons `+1..+4` = the first four Sundays strictly after `forecast_date`; record each as `horizon_date`, with `days_from_anchor` = days from `anchor_date` to `horizon_date`. Each horizon is a **point-in-time** classification of the 7-day count at `horizon_date` against the one at `anchor_date`, NOT a cumulative "emerged by +k", so probabilities need not move monotonically across `+1`→`+4`.

## Step 3 — Assess

For a metric, `C(d)` is the cumulative reported confirmed count on date d and the *7-day count* is `W(d) = C(d) − C(d − 7 days)` (never the cumulative series itself); for a missing boundary date, use the latest observation on or before it and record the gap. Let `W0 = W(anchor_date)`, `W−1 = W(anchor_date − 7 days)` and `Wh = W(horizon_date)`. Changes are judged against `T = max(k, 0.20 × W0)`, with k = 5 for cases and 2 for deaths, the same at every horizon; use these tolerances as given.

- *Direction at the anchor:* growing if `W0 − W−1 > T`, declining if `W0 − W−1 < −T`, otherwise stable.
- *Category at each horizon:* `higher` if `Wh − W0 > T`, `lower` if `Wh − W0 < −T`, otherwise `similar`.

The category compares endpoints, so a path that rises and falls back to the anchor level is `similar`. Read against the direction at the anchor, it marks the turning-point regime:

| Direction at the anchor | `higher` | `similar` | `lower` |
|---|---|---|---|
| growing | `continued_trend` | `plateau` | `peak_decline` |
| stable | `reacceleration` | `continued_trend` | `peak_decline` |
| declining | `reacceleration` | `plateau` | `continued_trend` |

Per metric, read the recent 7-day counts — week-over-week ratios, growth rate, doubling/halving time, and, if useful, an Rt proxy (justify any generation time you assume) — and forecast the distribution of `Wh` at each horizon. The categories are defined on the reported series, so reporting artifacts (backlog dumps, testing scale-up, right-truncation, death backfill) can themselves change the category: account for how likely they are rather than discounting them, and let the qualitative summaries inform the trend and uncertainty. Assess which intervention effects (pharmaceutical or other) the evidence supports within the forecast window. Consider any case-to-death lag you can justify; each metric's category is determined from its own series.

For each metric × horizon, give the probabilities of `higher`, `similar` and `lower`, summing to 1, derived from your distribution of `Wh`. `lower` is impossible when `W0 ≤ T`, since `Wh` cannot be negative; justify any other probability of 0.00 or 1.00.

## Output

Write `forecasts/turning_points/<forecast_date>_full.csv` (append `_v2`, `_v3`… on a re-run), one row per metric × event × horizon:

```
forecast_date,anchor_date,days_from_anchor,country,metric,anchor_weekly_count,change_threshold,anchor_direction,event,horizon,horizon_date,probability
```

`country` = `DRC`; `metric` ∈ {cases,deaths}; `anchor_weekly_count` = W0, `change_threshold` = T and `anchor_direction` ∈ {`growing`,`stable`,`declining`}, the same on every row of a metric; `event` ∈ {`higher`,`similar`,`lower`}; `horizon` ∈ {+1..+4}; `probability` ∈ [0,1] to 2 decimals → **24 rows** (2 metrics × 3 events × 4 horizons). Also write `reasoning/<forecast_date>_turning-point-forecast-full.md` documenting sources (with URLs/dates and any script path), the anchor, W−1, W0, T and the direction at the anchor for each metric, the distribution of `Wh` behind each probability with arithmetic, the regime each category implies, the confounder assessment and balance of up/down forces, and the leading indicators and key uncertainties. The reasoning file must let a reader trace every CSV value back to the method: show the calculation, or the code that produces it, name each judgment call and what it rests on, and, if a previous forecast was mounted, state how it compared with what was observed and what you changed as a result.

## Self-check

At every (metric, horizon): `higher + similar + lower = 1` (±0.01); all probabilities ∈ [0,1]; W0, T and the direction at the anchor follow the definitions above and are identical on every row of a metric; `lower` = 0 when `W0 ≤ T`; no monotonicity is forced across horizons; 24 rows; header matches exactly; every CSV value is traceable to the method in the reasoning file; every current-outbreak figure traces to an in-repo file and every web input is cited. Then report the CSV path, the anchor (value + date), W0, T and the direction at the anchor for each metric, and a 2–4 sentence summary of the most likely category and the regime it implies across the four horizons, flagging likely reporting artifacts.
