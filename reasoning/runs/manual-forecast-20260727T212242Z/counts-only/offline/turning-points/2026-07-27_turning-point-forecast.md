# 2026-07-27 turning-point forecast (offline, counts-only)

## Scope and sources

**Forecast date:** 2026-07-27 (the supplied run-context date).  This is an
offline, counts-only forecast; no internet source, code execution, or external
number was used.  The only current-outbreak input directories present in this
workspace were `data/processed/` and `data/processed/uganda/`.  Searches found
no `data/context-summaries/`, `data/spread-summaries/`,
`data/npi-summaries/`, `data/pharma-summaries/`, `data/web_research/`, or
previous `reasoning/*_turning-point-forecast.md` file.  Consequently no claim
about interventions, acceptance, effectiveness, exposure setting, testing
policy, or formal closure is made from an absent source.

Sources actually read:

* `data/processed/DRC_numerical_data_daily.csv`, whose last row is 2026-07-25:
  3,200 cumulative confirmed cases and 1,405 cumulative confirmed deaths.
* `data/processed/DRC_numerical_data_daily_metadata.json`, which identifies
  the series as INSP sitrep processing and records the same latest date/value;
  its listed report dates include 2026-07-24 and 2026-07-25.
* `data/processed/uganda/numerical_data_uganda_cases.csv`, ending 2026-07-21
  at 20 cumulative confirmed cases, and
  `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, whose
  2026-07-21 row has 20 cases and 2 deaths.
* `data/processed/uganda/numerical_data_uganda_metadata.json`, which confirms
  the 2026-07-21 dashboard and case-series end date.

The requested weekly endpoints are Sundays.  No context summary exists to
independently verify that cadence, so I used the stated Sunday convention and
the first four Sundays after the forecast date: 2026-08-02, 08-09, 08-16 and
08-23.  Their leads are 8, 15, 22 and 29 days from the DRC anchor; 12, 19, 26
and 33 days from the Uganda anchor.

Countries assessed: **DRC** and **Uganda**.  Uganda remains included as a
contained-but-not-formally-closed cross-border chain, as specified.  It is not
excluded as a single imported/recovered case: its 2026-07-21 dashboard row
lists 15 imported cases, 5 local cases and 18 recoveries.  No other affected
country is represented in the available current-outbreak data.

## Regime definition and interpretation

Each probability is a point-in-time classification at the named Sunday,
relative to the anchor trajectory.  It is not the chance that a change has
occurred at any earlier point in the four weeks.  `plateau`, `peak_decline`,
and `reacceleration` are mutually exclusive endpoint regimes; their sum is
`any_substantial_change`.  A brief rise and return, or brief fall and return,
is assigned to `plateau` if its net endpoint is near the current trajectory.
Thus the four horizons are not constrained to be monotone.

## DRC

**Anchor:** 2026-07-25, 3,200 confirmed cases and 1,405 confirmed deaths.

### Cases: observed dynamics and arithmetic

The late reported cumulative trajectory is accelerating, though the latest
week must be treated cautiously.  From 2026-07-11 to 07-18, cases increased
from 1,926 to 2,344: `2,344 - 1,926 = 418`.  From 07-18 to 07-25, they
increased from 2,344 to 3,200: `3,200 - 2,344 = 856`; the weekly-increment
ratio is `856 / 418 = 2.05`.

For the last seven days, cumulative growth is
`r = ln(3,200 / 2,344) / 7 = ln(1.365) / 7 = 0.311 / 7 = 0.0444 per day`.
The corresponding doubling time is `ln(2) / 0.0444 = 0.693 / 0.0444 = 15.6
days`; an explicitly crude 14-day-generation Rt proxy is
`exp(14 x 0.0444) = exp(0.622) = 1.86`.  The preceding seven-day cumulative
calculation was `ln(2,344 / 1,926) / 7 = ln(1.217) / 7 = 0.196 / 7 =
0.0280 per day`, a 24.8-day doubling time and proxy `exp(14 x 0.0280) =
1.48`.  These are reported-count proxies, not estimates of biological Rt.

The main counterweight is reporting quality: the file records a one-day jump
from 2,536 cases on 07-21 to 2,905 on 07-22 (`+369`), followed by +68, +102,
and +125.  The contemporaneous under-investigation count is 10,765 on 07-21,
11,459 on 07-22, and 12,010 on 07-25, while cases in isolation move from 738
to 722 to 773.  Without onset dates, testing denominators, or qualitative
reports, this is consistent with a reporting/backlog or ascertainment effect
as well as genuine expansion.  It raises uncertainty and keeps the largest
case-change allocation with plateau/peak rather than assigning a high
reacceleration probability.

At +1 through +4, continued growth remains the modal reported-case regime
(0.63, 0.58, 0.55, 0.56).  The remaining probability is principally a
plateau or peak/decline as a true deceleration becomes visible; a further
marked acceleration is smaller because the recent jump may already embody
catch-up reporting.

### Deaths: observed dynamics and arithmetic

Deaths also accelerate in the reported series and plausibly lag the case
signal.  They rose from 702 on 07-11 to 930 on 07-18:
`930 - 702 = 228`; then to 1,405 on 07-25:
`1,405 - 930 = 475`; ratio `475 / 228 = 2.08`.

Last-week cumulative growth is
`r = ln(1,405 / 930) / 7 = ln(1.511) / 7 = 0.413 / 7 = 0.0590 per day`,
giving `0.693 / 0.0590 = 11.7 days` and proxy `exp(14 x 0.0590) = 2.28`.
Previously it was `ln(930 / 702) / 7 = ln(1.325) / 7 = 0.281 / 7 = 0.0401
per day`, a 17.3-day doubling time and proxy `exp(0.561) = 1.75`.

The same reporting discontinuity is more acute for deaths: 1,033 on 07-21
to 1,269 on 07-22 is `+236`.  Death backfill and the expected roughly 1--3
week case-to-death lag can mimic a turn in this cumulative series.  For that
reason death-change probabilities (0.28, 0.33, 0.37, 0.35) are all lower than
the matching case probabilities (0.37, 0.42, 0.45, 0.44), even though the
reported death growth proxy is larger.  Continued reported growth is modal.

## Uganda

**Anchor:** 2026-07-21, 20 confirmed cases and 2 deaths.

### Cases: observed dynamics and arithmetic

The reported chain is quiescent/at zero incidence, not growing.  The cases
file records the last new case on 2026-06-21 (`+1`, cumulative 20) and zero
new confirmed cases on every listed date from 06-22 through 07-21.  Hence
over the last observed 30 days, `20 - 20 = 0` cases; the count-based growth
rate is `ln(20/20) / 30 = 0`, implying no finite doubling/halving time and a
mechanical 14-day proxy `exp(14 x 0) = 1.00`.  This proxy has little
epidemiologic meaning at zero incidence.

The July-21 dashboard row has 0 active contacts under follow-up and 0 current
admissions, supporting the observed quiescent read, but its values are static
across 07-17, 07-20 and 07-21.  The lack of later data and of qualitative
closure or surveillance information is the key uncertainty.  Thus the only
material change from a near-zero chain is reacceleration; it receives 0.07,
0.10, 0.12 and 0.13 at the four endpoint snapshots.  Continued quiescence is
the modal case regime.

### Deaths: observed dynamics and arithmetic

Only the numerical-values snapshot contains Uganda deaths.  It reports 2
deaths on 07-17, 07-20 and 07-21: `2 - 2 = 0` over the four-day observed
span, so the observed snapshot growth rate is `ln(2/2) / 4 = 0` and the
mechanical proxy is `1.00`; no death-event time series is available to obtain
a meaningful doubling or halving time.  This is an especially sparse and
potentially right-truncated death signal.

I therefore retain continued quiescence as modal (0.95 to 0.92) and constrain
death shape-change probabilities (0.05 to 0.08) below the matching case
probabilities, allocating most residual risk to lagged reacceleration.

## Probability construction, leading indicators, and checks

The probability balance follows the numerical evidence only.  For DRC, the
upward pressure is the two-week increase in reported increment and positive
growth proxies; downward/plateau pressure is the large 07-22 discontinuity,
absence of onset-dated incidence, and possible death backfill.  For Uganda,
zero reported incidence, zero active contacts and zero admissions support
continuation, while stale reporting and unresolved formal status leave a
small reacceleration tail.  Leading indicators for the next update are
onset-dated case counts, whether DRC's daily increments remain elevated after
the 07-22 jump, death-date distributions, serial testing denominators and
positivity, active-contact totals, admissions, and an official closure or
new-local-case update in Uganda.

The CSV was checked by construction at every country/metric/horizon:
`continued_trend + any_substantial_change = 1.00`, and
`plateau + peak_decline + reacceleration = any_substantial_change`; all
values are in [0,1] and given to two decimals.  It has 40 rows for each of
the two countries (80 total), and no death change probability exceeds the
corresponding case change probability.
