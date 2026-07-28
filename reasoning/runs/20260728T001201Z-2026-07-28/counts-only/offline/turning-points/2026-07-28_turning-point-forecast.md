# 2026-07-28 turning-point forecast (offline, counts-only)

## Scope, frozen evidence, and time frame

**Forecast date:** 2026-07-28, from the supplied run context.  This is an
offline, counts-only assessment: no internet source, external number, or
code-derived calculation was used.  Arithmetic below was performed directly
from the files listed.

I used the newest available current-outbreak numerical files:

* `data/processed/DRC_numerical_data_daily.csv`, and its
  `DRC_numerical_data_daily_metadata.json`; the metadata identifies the
  2026-07-25 values as 3,200 confirmed cases and 1,405 confirmed deaths and
  describes the inputs as INSP sitrep processing.
* `data/processed/uganda/numerical_data_uganda_cases.csv`, ending 2026-07-21
  at 20 confirmed cases; `data/processed/uganda/numerical_data_uganda_numerical_values.csv`,
  whose 2026-07-21 row records 20 cases and 2 deaths; and its metadata, which
  confirms that date as the dashboard and case-series end date.
* `reasoning/2026-07-27_turning-point-forecast.md`, treated as a prior only.
  I re-read the frozen series and recomputed this issue-date assessment rather
  than copying its probabilities.

Searches found no `data/context-summaries/`, `data/spread-summaries/`,
`data/npi-summaries/`, `data/pharma-summaries/`, or `data/web_research/`
directory in this workspace.  Thus there is no repository evidence here on
interventions, acceptance, effectiveness, onset dates, testing policy, or
formal closure.  The DRC metadata's sitrep dates establish daily reporting
through 2026-07-25, while the Uganda dashboard and case series agree exactly
on 2026-07-21; I therefore do not mix their differing reporting cadences.

Countries assessed are **DRC** and **Uganda**, the currently affected
countries specified in the task.  Uganda is retained as a contained-but-not-
closed cross-border chain.  It is not excluded as a single imported/recovered
case: its 2026-07-21 dashboard row has 15 imported cases, 5 local cases, and
18 recoveries.  No other current affected country is represented in the
available repository data.

The requested week endings are Sundays.  With no context summary available to
independently check cadence, I use the prompt's Sunday convention: 2026-08-02,
08-09, 08-16, and 08-23.  DRC leads from its 2026-07-25 anchor are 8, 15, 22,
and 29 days; Uganda leads from its 2026-07-21 anchor are 12, 19, 26, and 33
days.

Every horizon is a point-in-time endpoint comparison with the anchor
trajectory.  `plateau`, `peak_decline`, and `reacceleration` are mutually
exclusive net endpoint regimes and sum to `any_substantial_change`; the four
horizons are not cumulative chances and are not forced to be monotonic.

## DRC

**Anchor (2026-07-25):** 3,200 cumulative confirmed cases; 1,405 cumulative
confirmed deaths.

### Cases

The reported case trajectory is accelerating.  The cumulative increase from
2026-07-11 to 07-18 was `2,344 - 1,926 = 418`; from 07-18 to 07-25 it was
`3,200 - 2,344 = 856`.  The week-over-week increment ratio is
`856 / 418 = 2.05`.

Over the last seven days, the cumulative-series growth calculation is
`r = ln(3,200 / 2,344) / 7 = ln(1.365) / 7 = 0.311 / 7 = 0.0444 per day`.
The corresponding doubling time is `ln(2) / 0.0444 = 0.693 / 0.0444 = 15.6
days`; the deliberately crude 14-day generation-time Rt proxy is
`exp(14 x 0.0444) = exp(0.622) = 1.86`.  For the preceding week, the matching
calculation is `ln(2,344 / 1,926) / 7 = ln(1.217) / 7 = 0.196 / 7 = 0.0280
per day`, a 24.8-day doubling time and proxy `exp(14 x 0.0280) = 1.48`.
These are reported-cumulative proxies, not biological Rt estimates.

The major confounder is the 07-22 reporting discontinuity: cumulative cases
rise from 2,536 on 07-21 to 2,905 on 07-22 (`+369`), then by +68, +102, and
+125 on 07-23--25.  The same file records cases under investigation of
10,765 on 07-21, 11,459 on 07-22, and 12,010 on 07-25, and isolation counts
of 738, 722, and 773.  In the absence of onset dates, testing denominators,
positivity, or qualitative situation reports, the apparent acceleration can
be genuine growth, reporting catch-up, changing ascertainment, or a mixture.

Thus continued reported growth remains modal at all endpoints (0.62, 0.57,
0.54, 0.55 at +1 through +4).  The case probability of a substantial endpoint
change is 0.38, 0.43, 0.46, and 0.45 respectively.  The balance favors
plateau/peak-decline over further reacceleration because the unusually large
07-22 jump might be a backlog, while the positive two-week increment evidence
keeps continued growth as the modal regime.

### Deaths

Deaths are also accelerating in the reported cumulative series and may lag
cases by roughly 1--3 weeks.  They increase from 702 on 07-11 to 930 on
07-18: `930 - 702 = 228`; then to 1,405 on 07-25:
`1,405 - 930 = 475`; the increment ratio is `475 / 228 = 2.08`.

Last-week reported cumulative growth is
`r = ln(1,405 / 930) / 7 = ln(1.511) / 7 = 0.413 / 7 = 0.0590 per day`, so
the doubling time is `0.693 / 0.0590 = 11.7 days` and the 14-day proxy is
`exp(14 x 0.0590) = exp(0.826) = 2.28`.  Previously it was
`ln(930 / 702) / 7 = ln(1.325) / 7 = 0.281 / 7 = 0.0401 per day`, a
17.3-day doubling time and `exp(14 x 0.0401) = 1.75` proxy.

The 07-22 jump is still more problematic for deaths: 1,033 to 1,269 is
`+236` in one reported day.  Death backfill, right-truncation, and the
case-to-death lag can therefore produce an apparent turning signal that is
not a contemporaneous transmission change.  Continued reported growth is
modal (0.73, 0.68, 0.64, 0.66); death-change probabilities are constrained
below their corresponding case probabilities (0.27, 0.32, 0.36, 0.34).

## Uganda

**Anchor (2026-07-21):** 20 cumulative confirmed cases; 2 cumulative deaths.

### Cases

The reported chain is quiescent at zero observed incidence, rather than
growing.  The case file records the last new confirmed case on 2026-06-21
(`+1`, cumulative 20) and zero new confirmed cases for every listed date from
06-22 through 07-21.  Over the last 30 observed days,
`20 - 20 = 0` cases and `r = ln(20 / 20) / 30 = 0`; this gives no finite
doubling/halving time and a mechanical proxy `exp(14 x 0) = 1.00`, which has
little epidemiological meaning at zero incidence.

The 07-21 dashboard row has 0 active contacts under follow-up and 0 current
admissions.  It is static across 07-17, 07-20, and 07-21, so it supports the
observed quiescent reading but also exposes a stale-reporting uncertainty.
With no local qualitative or formal-closure evidence, continued quiescence is
modal (0.92, 0.89, 0.87, 0.86); the main alternative is reacceleration at
0.06, 0.08, 0.09, and 0.10.  The total case-shape-change probabilities are
0.08, 0.11, 0.13, and 0.14.

### Deaths

The numerical-values snapshot, the only repository death series for Uganda,
records 2 deaths on 07-17, 07-20, and 07-21.  Hence over its four-day observed
span, `2 - 2 = 0`, and `r = ln(2 / 2) / 4 = 0`, with mechanical proxy 1.00;
there is no event-dated death series from which to compute a meaningful
doubling or halving time.  The signal is sparse and potentially
right-truncated.

Continued quiescence is consequently modal (0.95, 0.93, 0.92, 0.91).  Total
death-regime-change probabilities (0.05, 0.07, 0.08, 0.09) are all below the
matching case probabilities, with most residual probability assigned to a
lagged reacceleration rather than a peak in a presently zero-incidence chain.

## Probability balance, uncertainties, and checks

The CSV uses the following allocation logic.  For DRC, observed positive
growth and faster weekly increments raise the continued-growth and small
reacceleration components; the case/death discontinuities, absent onset data,
and possible death backfill shift material probability to plateau and
peak-decline.  For Uganda, observed zero incidence, zero active contacts, and
zero admissions dominate; stale data and its unresolved formal status retain
a small reacceleration tail.  Leading indicators for a future update are
onset-dated DRC incidence, persistence of DRC increments after the 07-22
jump, death-date distributions, testing denominator/positivity trends,
active-contact and admission trends, and an official Uganda closure or new
local-case report.

I checked the output directly at every country/metric/horizon: each
`continued_trend + any_substantial_change = 1.00`, each
`plateau + peak_decline + reacceleration = any_substantial_change`, all
probabilities are interior values in [0,1] reported to two decimals, and no
death change probability exceeds the matching case probability.  The CSV has
40 rows for each country (80 total) and the required header.  The reported
probabilities classify the net curve shape at each endpoint, not count level,
spillover likelihood, or under-ascertainment.
