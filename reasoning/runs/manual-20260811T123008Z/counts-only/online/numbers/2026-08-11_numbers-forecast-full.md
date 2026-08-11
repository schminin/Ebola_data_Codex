# Four-week reported-numbers forecast — 11 August 2026

## Scope and frame

This is a population-level forecast of **reported confirmed cumulative and weekly-new counts**, not infections, transmission-curve change, spillover probability, or under-ascertainment.  Issue time is 2026-08-11T12:54:48Z; `forecast_date` is 2026-08-11.  The affected countries specified for this run are DRC and Uganda.  The weekly reporting end day is Sunday: the four horizon dates (all Sundays) are 2026-08-16, 2026-08-23, 2026-08-30, and 2026-09-06.

## Sources and data handling

Outbreak numbers were read only from the frozen repository at commit `a4c3addf743740108407d3f95c872b15bcb3e7c1`:

* `data/processed/DRC_numerical_data_daily.csv`, latest reported confirmed cases/deaths 2026-08-09.  Its metadata records the INRB-UMIE processed case and death source URLs, respectively: <https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv> and <https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv> (both repository metadata dated/latest through 2026-08-09).
* `data/processed/uganda/numerical_data_uganda_cases.csv` and `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, with `data/processed/uganda/numerical_data_uganda_metadata.json` identifying the dashboard snapshot as of 2026-07-28 (and its case series as ending 2026-07-28).  The frozen Uganda metadata does not retain a public dashboard URL, so no URL is asserted here; all Uganda figures trace to these two repository files.
* `prior_forecasts/numbers/2026-08-03_full.csv` was consulted only for retrospective calibration, not copied.  Its DRC +1 case median was 650 versus the observed 633 cases from 2026-08-01 to 2026-08-09, providing a useful short-horizon check.

For high-level method context only (not current-outbreak counts), I used [Meakin et al., 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6386417/) (accessed 2026-08-11), which found that short-horizon Ebola forecasts could be calibrated but became less reliable with horizon, and [Taylor et al., 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC4707560/) (accessed 2026-08-11), which explains why reported case/death ratios can be distorted by reporting delays and differential ascertainment.  These support horizon-widening bands and treating the observed ratio as a reported-count relationship, not a biological severity estimate.

## Anchors

| Country | anchor date | confirmed cases | confirmed deaths | days to +1 / +4 |
| --- | --- | ---: | ---: | --- |
| DRC | 2026-08-09 | 4,381 | 2,011 | 7 / 28 |
| Uganda | 2026-07-28 | 20 | 2 | 19 / 40 |

The DRC 2026-08-07 observation (3,636 cases, 1,551 deaths) is below both surrounding observations and is treated as a revision/artifact rather than a real decline.  The later 2026-08-08 and 2026-08-09 values restore a monotone, internally consistent series and define the anchor.  Uganda recorded its last new confirmed case on 2026-06-21 and remained at 20 cases/2 deaths in each displayed 17, 20, 21, and 28 July snapshot; its stale 28 July anchor materially widens the upper tail.

## Projection arithmetic and judgement

For DRC, Sunday-to-Sunday reported increments were: 460 cases/248 deaths (12–19 July), 1,299/718 (19–26 July; includes the 22 July reporting jump), 540/270 (26 July–2 August), and 579/304 (2–9 August).  The last two weeks give 1,119 cases and 574 deaths, or a reported death-to-case ratio of `574 / 1,119 = 51.3%`; the anchor cumulative ratio is `2,011 / 4,381 = 45.9%`.  The median case path uses weekly-new 820, 1,000, 1,220, and 1,500: continued growth is supported by the recent series, but the rate is deliberately below the 19–26 July backlog-affected week.  Median deaths are 410, 500, 610, and 750, i.e. a 50% reported, lag-aware weekly death-to-case mapping; with no onset-level data, a separately identifiable death lag cannot be estimated, so its uncertainty is represented in the broad death bands.  The median end-horizon cumulative reported ratio is `(2,011 + 2,270) / (4,381 + 4,540) = 48.0%`, within the observed recent/cumulative 45.9–51.3% band.

For Uganda, the central path is zero new reports at every horizon because the confirmed series has been flat for 38 days before the last snapshot, contacts under follow-up and current admissions were both zero in that snapshot, and there is no later numerical update.  The 50% and 90% upper tails remain nonzero and widen (weekly cases to 3 and 13 at +4) to reflect the stale snapshot and ongoing cross-border context; paired end-horizon upper-tail cumulative death-to-case ratios remain 14.8% (50%) and 17.3% (90%), close enough to the 10.0% historical reported ratio to avoid introducing an unsupported mortality escalation.  The data are too thin to support a more specific trend or turning point.

Each quantile column is propagated arithmetically: `cumulative(q, h) = anchor + sum(new(q, 1..h))`.  Thus cumulative values are at least their anchor and are exactly consistent with the weekly-new rows at the same quantile.  DRC new-count 50% and 90% interval widths increase by horizon, and all cumulative interval widths increase; Uganda retains zero lower bounds because its observed chain is flat, while its nonzero upper tail grows rather than collapsing.

## Output and checks

Output: `forecasts/numbers/2026-08-11_full.csv`.  It has the required header and 32 rows: 16 per country (2 metrics × 2 types × 4 horizons).  Checks performed: all values are non-negative integers; `lo90 <= lo50 <= median <= hi50 <= hi90`; cumulative values respect anchors; every cumulative quantile equals anchor plus the running same-quantile weekly-new sum; horizon dates are Sundays; and interval widths widen as described above.  No forecast-generation script was used; the calculations are documented explicitly in this note.
