# 2026-08-03 turning-point forecast (offline, counts-only)

## Scope, evidence, and frame

**Forecast date:** 2026-08-03, supplied in the run context (issue time
2026-08-03T14:42:20Z).  This is an offline, counts-only forecast.  No
external source, remembered outbreak number, or executed analytical code was
used.  All arithmetic below is hand calculation from the files named here.

I read the newest current-outbreak numerical series available under
`data/processed/`:

* `data/processed/DRC_numerical_data_daily.csv`, whose final row is 2026-08-01;
* `data/processed/uganda/numerical_data_uganda_cases.csv`, whose final row is
  2026-07-28; and
* `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, whose
  final row is also 2026-07-28 and supplies Uganda deaths.

I also read `reasoning/2026-07-28_turning-point-forecast.md` and the prior
CSV, only as prior forecasts for calibration; the present assessment and all
numeric inputs are re-derived from the newer frozen series.  The previous
reasoning file refers to a 2026-07-27 companion that is not present here, so
the actual available 2026-07-28 companion was used instead.

The countries assessed are **DRC** and **Uganda**, as specified in the task as
the ongoing affected countries.  Uganda is retained: it is a contained but
not formally closed cross-border chain, and the 2026-07-28 dashboard row
shows 15 imported cases and 5 local cases, so it is not a single
imported/recovered case to exclude.  No further affected country is present
in the numerical data.  There are no exclusions.

The latest reliable country anchors are DRC on **2026-08-01** (3,748 confirmed
cases, 1,657 confirmed deaths) and Uganda on **2026-07-28** (20 confirmed
cases, 2 deaths).  The DRC file contains observations on Sunday 2026-07-26,
and the Uganda file includes Sunday 2026-07-26; together with the task's
Sunday reporting-week convention, this supports the Sunday horizons.  The
next four Sunday week endings on or after the forecast date are 2026-08-09,
2026-08-16, 2026-08-23, and 2026-08-30.  Leads are respectively 8, 15, 22,
and 29 days from the DRC anchor and 12, 19, 26, and 33 days from the Uganda
anchor.

Every horizon is a point-in-time endpoint comparison with the current anchor
trajectory.  Thus the four probabilities are not cumulative and are not
forced to be monotonic.  `plateau`, `peak_decline`, and `reacceleration` are
mutually exclusive endpoint outcomes and sum to `any_substantial_change`.

## DRC

**Anchor:** 2026-08-01 — 3,748 cases and 1,657 deaths.

### Cases

Reported cases are still growing, but the latest weekly evidence is a clear
**deceleration** relative to the immediately preceding reported week, not a
plateau or decline yet.  From 2026-07-18 to 07-25, the cumulative increase
was `3,200 - 2,344 = 856`; from 07-25 to 08-01 it was
`3,748 - 3,200 = 548`.  The week-over-week increment ratio is
`548 / 856 = 0.64`.  In aligned Sunday-to-Sunday observations, the increase
was `3,262 - 2,423 = 839` on 07-19--07-26; the following six days add
`3,748 - 3,262 = 486`, equivalent to `486 x 7 / 6 = 567` per seven days,
also a ratio of approximately `567 / 839 = 0.68`.

Last-week cumulative-series growth is
`r = ln(3,748 / 3,200) / 7 = ln(1.1713) / 7 = 0.158 / 7 = 0.0226 per day`.
Its reported-series doubling time is `ln(2) / 0.0226 = 0.693 / 0.0226 =
30.7 days`; the deliberately crude 14-day generation-time Rt proxy is
`exp(14 x 0.0226) = exp(0.316) = 1.37`.  The preceding week was
`ln(3,200 / 2,344) / 7 = ln(1.365) / 7 = 0.311 / 7 = 0.0444 per day`,
a 15.6-day doubling time and proxy `exp(0.622) = 1.86`.  These are
reported-cumulative proxies, not biological Rt estimates.

The material confounder is the 2026-07-22 discontinuity: cases go from 2,536
on 07-21 to 2,905 on 07-22 (`+369`), followed by +68, +102, +125, +62, and
+98 through 07-27; the 07-30 observation then adds 245 over three days.
This can reflect genuine incidence, delayed confirmation/reporting, or both.
The absence of onset dates, testing denominators, positivity, and explicit
backfill flags means the recent soft inflection should not be treated as
direct evidence of a transmission peak.  The balance therefore leaves
continued decelerating growth modal, while assigning sizeable endpoint
probability to plateau/peak-decline if the high late-July rate was partly a
backlog and the slowdown persists.  Reacceleration retains a smaller tail
because all recent intervals remain positive.

### Deaths

Reported deaths are likewise still growing but **decelerating**.  The increase
was `1,405 - 930 = 475` on 07-18--07-25 and `1,657 - 1,405 = 252` on
07-25--08-01, giving `252 / 475 = 0.53`.  Last-week growth is
`r = ln(1,657 / 1,405) / 7 = ln(1.1794) / 7 = 0.165 / 7 = 0.0236 per day`,
with doubling time `0.693 / 0.0236 = 29.4 days` and proxy
`exp(14 x 0.0236) = exp(0.330) = 1.39`.  Previously it was
`ln(1,405 / 930) / 7 = ln(1.511) / 7 = 0.413 / 7 = 0.0590 per day`, a
11.7-day doubling time and proxy `exp(0.826) = 2.28`.

The same date is particularly vulnerable to a reporting artifact for deaths:
the file rises from 1,033 on 07-21 to 1,269 on 07-22 (`+236`), before smaller
subsequent increments.  Death backfill and right-truncation can mimic a
turn, and deaths normally lag the case curve by roughly 1--3 weeks.  I
therefore retain continued reported growth as the modal endpoint outcome and
keep every death-change probability below its matching case probability.

## Uganda

**Anchor:** 2026-07-28 — 20 confirmed cases and 2 deaths.

### Cases

The reported chain is **quiescent/near zero**, rather than growing.  The case
series reports its last new case as +1 on 2026-06-21 (cumulative 20), then
zero on every listed day from 06-22 through 07-28.  Across the 37-day span,
`20 - 20 = 0`; hence `r = ln(20 / 20) / 37 = 0`.  There is no finite
doubling or halving time; the mechanical proxy is `exp(14 x 0) = 1.00` and is
not an informative transmission estimate at zero observed incidence.

The numerical-values file is unchanged on 07-17, 07-20, 07-21, and 07-28:
the anchor row reports 0 active contacts under follow-up, 0 current
admissions, 20 cumulative cases, 2 deaths, 5 local cases, 15 imported cases,
and 18 recoveries.  That supports sustained observed quiescence, but the
repeated values make stale reporting a key uncertainty.  Continued quiescence
is consequently modal; the largest alternative is renewed sustained
transmission (`reacceleration`), with small plateau/peak components retained
for sparse-reporting or classification uncertainty.

### Deaths

The same numerical-values file is the available Uganda death series.  It has
2 deaths on 07-17, 07-20, 07-21, and 07-28.  Over the latest 11 days,
`2 - 2 = 0` and `r = ln(2 / 2) / 11 = 0`, again with no finite doubling or
halving time and a mechanical 14-day proxy of 1.00.  Sparse, repeated
snapshots and possible right-truncation limit the strength of this signal.
Accordingly, continued quiescence is modal and death regime-change
probabilities remain below the corresponding case values, consistent with
the case-to-death lag.

## Probability balance, leading indicators, and checks

For DRC, sustained positive reported growth supports `continued_trend` and a
small reacceleration tail.  The observed reduction in weekly increments shifts
substantial probability to plateau and peak-decline; its interpretation is
tempered by the 07-22 case/death jump and missing onset/testing data.  For
Uganda, the long zero-case run and zero contacts/admissions dominate, while
unresolved formal closure and repeated dashboard values preserve a small
reacceleration tail.  Leading indicators for revision are persistence of
DRC's post-07-22 daily/weekly increments, onset- and death-dated series,
testing totals and positivity, and fresh Uganda reports of contacts,
admissions, or local cases.

Manual checks of the CSV confirm 40 rows per country (80 total), the required
header, two-decimal interior probabilities within [0,1], and each requested
country/metric/event/horizon combination.  At every country/metric/horizon,
`continued_trend + any_substantial_change = 1.00` and
`plateau + peak_decline + reacceleration = any_substantial_change`; death
change probabilities do not exceed matching case probabilities.  The values
are probabilities of the net endpoint curve regime, not predicted count
levels, spillover probabilities, or estimates of under-ascertainment.
