# Turning-point forecast — 2026-09-01 (v2)

## Scope

This counts-only, population-level forecast estimates the probability that the **reported curve shape** at each future Sunday differs substantially from its anchor trajectory. It forecasts a regime classification, not reported case or death levels, under-ascertainment, spillover, or response operations. At each endpoint the mutually exclusive regimes are `continued_trend`, `plateau`, `peak_decline`, and `reacceleration`; `any_substantial_change` is the sum of the final three. A temporary movement that returns to the current regime by an endpoint is classified by that net endpoint state (usually `plateau`), so probabilities are not forced to be monotone across horizons.

Forecast date: 2026-09-01. Frozen issue time: `2026-09-01T16:01:42Z`. Frozen source commit: `db1d6c81512cfb49f3f95bc5558c64430c33bd41`. Task: `turning-points`; mode: online; setting: counts-only. The output is `forecasts/turning_points/2026-09-01_full.csv`, produced and validated with `tmp/turning_points_generate_2026-09-01.py`.

## Evidence, sources, and method

All current-outbreak figures and calculations come only from the frozen repository files, read on 2026-09-01:

* DRC cumulative daily cases and deaths: `data/processed/DRC_numerical_data_daily.csv`. Its final coherent row is 2026-08-30 (a Sunday), with 6,100 cumulative confirmed cases and 2,950 cumulative confirmed deaths. `data/processed/DRC_numerical_data_daily_metadata.json` identifies the upstream public series and URLs: <https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv> and <https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv>. These URLs document provenance only; no web outbreak counts were used.
* Uganda cases: `data/processed/uganda/numerical_data_uganda_cases.csv`; Uganda deaths and the dated dashboard snapshot: `data/processed/uganda/numerical_data_uganda_numerical_values.csv`. `data/processed/uganda/numerical_data_uganda_metadata.json` records that both series end on 2026-07-28 (the dashboard's as-of date).
* Method context only, accessed 2026-09-01: Gostic et al., [Practical considerations for measuring the effective reproductive number, Rt](https://doi.org/10.1371/journal.pcbi.1008409) (2020). It emphasizes that observation delays, right truncation, generation-interval uncertainty, and imperfect case observation can bias near-real-time interpretation. Therefore, the `exp(14r)` values below are deliberately rough 14-day generation-time proxies, not fitted Rt estimates.
* Reporting-caveat context only, accessed 2026-09-01: WHO, [Alert and Response](https://www.who.int/emergencies/alert-and-response). It notes that government situation-report counts can be retrospectively revised. This supports treating a late endpoint cautiously; it supplies no current-outbreak figure here.

I calculated endpoint log growth as `r = ln(C_t/C_0) / n`, where `n` is elapsed days; doubling/halving time is `ln(2)/r` when finite. Weekly increments are compared over equal seven-day intervals. Regime probabilities are an elicited distribution informed by the recent direction of reported increments, the point-in-time endpoint definition, case-to-death delay (roughly 1–3 weeks, as specified for this task), and data-quality uncertainty. They are not count predictions.

I reviewed the mounted same-setting prior reasoning and `prior_forecasts/turning_points/2026-09-01_full.csv` only for calibration and did not copy its values. Its DRC anchor predates the refreshed Sunday data now available.

## Countries, anchors, and horizons

Included countries are DRC and Uganda, as specified: both have active/ongoing transmission in the task frame. Uganda remains included because the repository snapshot records 20 confirmed cases, including five local cases, so it is not a single imported/recovered case. No other country has a time series in this frozen counts-only data setting. A country represented solely by a single imported/recovered case would be excluded.

The latest DRC observation is Sunday 2026-08-30; Uganda's most recent case row is Tuesday 2026-07-28, with the last complete Sunday case row on 2026-07-26. The coherent DRC reporting series therefore confirms Sunday as the outbreak reporting-week ending. The next four Sundays after the forecast date are 2026-09-06, 2026-09-13, 2026-09-20, and 2026-09-27.

| Country | Metric | Anchor (value; date) | +1 | +2 | +3 | +4 |
|---|---|---:|---:|---:|---:|---:|
| DRC | Cases | 6,100; 2026-08-30 | 7 days | 14 days | 21 days | 28 days |
| DRC | Deaths | 2,950; 2026-08-30 | 7 days | 14 days | 21 days | 28 days |
| Uganda | Cases | 20; 2026-07-28 | 40 days | 47 days | 54 days | 61 days |
| Uganda | Deaths | 2; 2026-07-28 | 40 days | 47 days | 54 days | 61 days |

## Dynamics assessment and probability balance

### DRC cases

The coherent Sunday values are 5,021 (2026-08-16), 5,584 (08-23), and 6,100 (08-30). The weekly increments fell from 563 (80.4/day) to 516 (73.7/day), an increment ratio of `516 / 563 = 0.92`. Across 14 days, `r = ln(6100/5021)/14 = 0.01390/day`, implying a 49.9-day doubling time and proxy `exp(14r) = 1.21`; in the final seven days, `r = ln(6100/5584)/7 = 0.01263/day`, a 54.9-day doubling time and proxy 1.19. The reported case curve is still growing, with modest deceleration rather than a plateau.

Positive reported growth keeps `continued_trend` most likely at +1 and +2. The lower latest weekly increment increasingly supports `plateau`, then `peak_decline`, at the longer endpoints; persistent growth and the short series leave a smaller `reacceleration` tail. Case `any_substantial_change` probabilities (+1 through +4) are 0.38, 0.48, 0.55, and 0.57; their components are chosen as endpoint states, not cumulative event probabilities.

### DRC deaths

The matching Sunday death values are 2,378 (2026-08-16), 2,680 (08-23), and 2,950 (08-30). Weekly increments decreased from 302 (43.1/day) to 270 (38.6/day), ratio `270 / 302 = 0.89`. The 14-day read is `r = ln(2950/2378)/14 = 0.01540/day`, a 45.0-day doubling time and proxy 1.24; the final-week read is `r = ln(2950/2680)/7 = 0.01371/day`, a 50.5-day doubling time and proxy 1.21. Deaths are also growing but decelerating.

The task's expected 1–3-week case-to-death delay shifts more mass to continued increase in the nearer weeks. A later death plateau or peak/decline becomes more plausible if the case slowdown persists, but every death `any_substantial_change` probability is kept no greater than its paired case probability: 0.30, 0.40, 0.49, and 0.53. Delayed consolidation retains a small apparent-reacceleration probability without interpreting it as a transmission signal.

### Uganda cases

The case anchor is 20 on 2026-07-28. The complete Sunday observations on 07-12, 07-19, and 07-26 are all 20; the last non-zero reported case is dated 2026-06-21. The 14-day endpoint comparison from 07-14 to 07-28 is `20 / 20`, so `r = 0.00000/day`; doubling/halving time is not finite and the simple proxy is 1.00. The reported curve is quiescent/flat. Here, `continued_trend` means continued zero reported incidence, and the substantive change state is predominantly `reacceleration`.

The long run of zero reports favours continued quiescence, while the 35-day gap between the latest surveillance snapshot and forecast date adds right-truncation and delayed-report uncertainty. Case `any_substantial_change` is 0.13, 0.16, 0.18, and 0.17. The small plateau and peak/decline values allow reporting/reclassification ambiguity without asserting that a zero-incidence cumulative curve is actively peaking.

### Uganda deaths

Deaths are 2 in each available snapshot on 07-17, 07-20, 07-21, and 07-28. The 11-day available comparison is `2 / 2`, so `r = 0.00000/day`, with no finite doubling/halving time and proxy 1.00. Continued zero new reported deaths is strongly favoured. Sparse dated death snapshots and the same stale anchor leave a modest delayed-report/reacceleration component, while the lag constraint places total death-change probability below cases at every endpoint: 0.07, 0.10, 0.12, and 0.11.

## Reporting artifacts, leading indicators, and uncertainties

There is no non-monotonicity or impossible decline in the current DRC primary cumulative path from 2026-08-16 through 08-30. However, the final one-week DRC increment is smaller than the preceding week and is susceptible to ordinary reporting timing, retrospective consolidation, and right truncation. It is evidence for modest deceleration, not proof of a peak: an apparent near-term turn from a partially reported week would likely be a reporting artifact.

For Uganda, the primary caution is not an observed turn but the long absence of refreshed dated data. Its recorded flat curve could be genuine continuing quiescence or could miss later notifications; the output represents that uncertainty as a reacceleration probability rather than as an estimate of unobserved counts. The highest-value leading indicators are a refreshed monotone DRC weekly series, the next valid DRC case increment, whether the death increment subsequently slows, and a current dated Uganda surveillance update. Key uncertainties are endpoint completeness, retrospective reconciliation, the short DRC slowing pattern, Uganda's 35-day data gap at issuance, and the fact that these probabilities describe the state at each Sunday rather than whether a transient change happened earlier.

## Self-check

`tmp/turning_points_generate_2026-09-01.py` generated 80 rows (40 per country) with the required header. It asserts, for every country × metric × horizon, values in [0,1], all five events present, `continued_trend + any_substantial_change = 1.00`, and `any_substantial_change = plateau + peak_decline + reacceleration` within 0.01. It also asserts each death change probability is no higher than the corresponding case probability. No monotonicity constraint is imposed across +1 to +4.
