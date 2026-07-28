# Turning-point forecast — 28 July 2026

## Scope and evidence

This offline, repository-only forecast estimates the probability that the *reported* case or death curve has a different **net** regime at each future Sunday endpoint than at its anchor. It does not forecast case/death counts, true burden, spillover, or under-ascertainment. I read the prior `reasoning/2026-07-27_turning-point-forecast.md` only as a prior and independently recalculated the numerical read from the frozen processed series and re-read the qualitative sources below.

The numerical sources were `data/processed/DRC_numerical_data_daily.csv` with its INSP provenance/recency in `data/processed/DRC_numerical_data_daily_metadata.json`, and `data/processed/uganda/numerical_data_uganda_cases.csv` plus `data/processed/uganda/numerical_data_uganda_numerical_values.csv` with recency in `data/processed/uganda/numerical_data_uganda_metadata.json`. Qualitative evidence came from `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, `data/pharma-summaries/pharma_summary.json`, and `data/web_research/{acceptance_summary,effectiveness_summary,flexible_summary,other_findings_summary}.json`.

I include **DRC** and **Uganda**. The spread summary records active DRC transmission through 25 July in five provinces and 48 health zones. It records Uganda's last confirmed case on 21 June and last patient discharge on 16 July, followed by its 42-day end-of-outbreak countdown: silent/contained but not formally closed, so it remains in scope. **France is excluded**: the spread summary describes one imported/recovered case, no secondary transmission and completed flight-contact follow-up, rather than an ongoing chain.

The latest WHO weekly situation-report dates recorded in the context summary are Sundays 5, 12 and 19 July. Thus the next weekly Sunday endpoints after the 28 July issue date are 2, 9, 16 and 23 August. Each is a point-in-time endpoint classification, not the probability that a change has occurred at any time by that date.

| Country | numerical anchor | reported cases | reported deaths | horizons (days from anchor) |
|---|---|---:|---:|---|
| DRC | 2026-07-25 | 3,200 | 1,405 | 2 Aug (8), 9 Aug (15), 16 Aug (22), 23 Aug (29) |
| Uganda | 2026-07-21 | 20 | 2 | 2 Aug (12), 9 Aug (19), 16 Aug (26), 23 Aug (33) |

## Manual numerical read

### DRC — accelerating reported curve, with a major reporting/detection caveat

**Cases.** The source gives 1,926 cumulative cases on 11 July, 2,344 on 18 July and 3,200 on 25 July. The weekly reported increments are `2,344 − 1,926 = 418` and `3,200 − 2,344 = 856`; their week-over-week ratio is `856 / 418 = 2.05`. Over 11–25 July, the cumulative ratio is `3,200 / 1,926 = 1.661`; `r = ln(1.661) / 14 = 0.508 / 14 = 0.036 day⁻¹`; doubling time `= ln(2) / 0.036 = 19.3 days`; and the 14-day-generation Rt proxy `= exp(14 × 0.036) = exp(0.508) = 1.66`. For the most recent week, `r = ln(3,200/2,344)/7 = 0.311/7 = 0.044 day⁻¹`, doubling time `0.693/0.044 = 15.8 days`, and Rt proxy `exp(0.616) = 1.85`. This is an accelerating reported case trajectory.

**Deaths.** The same series gives 702, 930 and 1,405 cumulative deaths on 11, 18 and 25 July. Increments are `930 − 702 = 228` and `1,405 − 930 = 475`; their ratio is `475 / 228 = 2.08`. Across 11–25 July, `1,405 / 702 = 2.001`; `r = ln(2.001)/14 = 0.693/14 = 0.050 day⁻¹`; doubling time `0.693/0.050 = 14.0 days`; Rt proxy `exp(14 × 0.050) = exp(0.693) = 2.00`. Most-recent-week values are `r = ln(1,405/930)/7 = 0.413/7 = 0.059 day⁻¹`, doubling time `0.693/0.059 = 11.8 days`, and proxy `exp(0.826) = 2.28`. Death reporting is likewise accelerating, but deaths lag infections by roughly 1–3 weeks, so it is not a contemporaneous transmission measure.

The source also jumps from 2,536 cases/1,033 deaths on 21 July to 2,905/1,269 on 22 July: `369` cases and `236` deaths in one report date. The context summary describes provisional/revised data, delayed results, weak data integration, incomplete investigations and limited laboratory logistics; the effectiveness summary reports authorities attributing late-July newly identified infections to improved detection/testing. Therefore the apparent steepening—and any short subsequent apparent plateau—may be a reporting/detection pulse rather than a biological inflection.

For continued growth/re-acceleration, the spread summary records active transmission and newly affected health zones through 25 July. The context summary records below-target contact follow-up (75.6% Ituri, 83.7% North Kivu, 64.8% Haut-Uélé, 90.9% Tshopo), only 32.4% of confirmed infections detected through contact follow-up, insecurity, and 65.4% of deaths outside designated treatment centres in 13–19 July. The web effectiveness summary independently reports roughly 77% known-contact monitoring and a late-July worker strike disrupting patient care.

For plateau/decline, the NPI and pharma summaries document expanded isolation/treatment capacity (22 operational facilities and about 841 beds by 19 July), 16 diagnostic units, screening/triage/IPC work, RCCE, treatment/post-exposure studies and an ongoing vaccine trial. These measures could bend the *reported* curve, but deployment, coverage and strike continuity are uncertain; trials are not assumed to have an immediate population-level effect.

### Uganda — continued quiescence, with reintroduction the salient regime change

The Uganda case series has 19 cumulative cases on 20 June and 20 on 21 June, then 0 newly confirmed cases on every supplied date from 22 June through its 21 July anchor: `20 − 20 = 0` cases over the last 30 complete days. The numerical snapshot reports 2 cumulative deaths, 0 current admissions, 0 active contacts under follow-up, 831 contacts ever listed and 821 completing 21-day follow-up. Fourteen-day changes in both cumulative cases and deaths are `0`. With zero incidence, week-over-week ratios (`0/0`), r, doubling/halving time and an Rt proxy are **not estimable**, rather than zero; the reported regime is silent/contained.

The upward force is reintroduction from the expanding DRC epidemic: the spread summary says Uganda's earlier chain began with DRC imports and then linked infections, while the context summary judges Uganda's reintroduction risk High as of 19 July given DRC transmission and border movement. The counterweight is direct: last patient discharged, completed contact follow-up, and the NPI/effectiveness summaries describe border screening, isolation, tracing, trained teams and pre-positioned supplies. The dashboard anchor is seven days behind issue date, so a very recent event could be absent. For a near-zero chain, reacceleration is the meaningful substantial change; small non-zero plateau/peak allocations simply retain the required exhaustive endpoint partition and reporting uncertainty.

## Endpoint probabilities and coherence

`continued_trend` means persistence of DRC's reported growth/acceleration or Uganda's reported quiescence. `any_substantial_change = plateau + peak_decline + reacceleration`, and `continued_trend = 1 − any_substantial_change`. All values below are endpoint probabilities (not cumulative), rounded to two decimals; death change probabilities do not exceed their matched case probabilities.

| Country / metric | +1: continued / any (P, D, R) | +2 | +3 | +4 |
|---|---|---|---|---|
| DRC cases | .79 / .21 (.09, .06, .06) | .72 / .28 (.12, .10, .06) | .66 / .34 (.14, .13, .07) | .61 / .39 (.15, .16, .08) |
| DRC deaths | .83 / .17 (.08, .05, .04) | .76 / .24 (.11, .08, .05) | .70 / .30 (.13, .11, .06) | .65 / .35 (.15, .13, .07) |
| Uganda cases | .92 / .08 (.01, .01, .06) | .89 / .11 (.01, .01, .09) | .85 / .15 (.01, .02, .12) | .81 / .19 (.01, .02, .16) |
| Uganda deaths | .96 / .04 (.01, .01, .02) | .94 / .06 (.01, .01, .04) | .91 / .09 (.01, .01, .07) | .88 / .12 (.01, .02, .09) |

Here P = plateau, D = peak_decline, and R = reacceleration. The DRC continued-growth regime remains modal at every endpoint; the distribution permits both true control-induced turning and apparent reporting-related turns. Uganda's continued-quiescence regime is strongly modal; its residual change probability is principally reacceleration, not a count forecast.

## Leading indicators and uncertainties

Prioritize onset- and confirmation-dated curves; report-date revisions; case detection through known contacts; contact follow-up completeness; admission delay, occupancy and out-of-facility deaths; safe-burial access; strike resolution; new health-zone alerts; and Uganda admissions, active contacts and border investigations. The core uncertainty is that reported DRC dynamics combine transmission with changing detection, delayed confirmation and reclassification. An apparent DRC plateau/peak without corroboration in these indicators is most likely a reporting artifact, not evidence that transmission has fallen.
