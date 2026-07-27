# Recoverable reporting-delay nowcast — 27 July 2026

## Scope and frame

This is a **reporting-delay/backfill** nowcast, not an estimate of eventual
ascertainment and not a four-week forecast of new cases.  It asks what fraction
of the occurrence-week cohort has not made the report for that same week and
how much of that fraction will arrive later.  The residual at +4 is therefore
only the part of this reporting channel still missing after four weeks; it is a
bridge to, but must not be interpreted as, the separately estimated permanent
undercount.

* Forecast date: 2026-07-27 (frozen issue time 2026-07-27T21:22:44Z; source
  commit `e75d169b634b586a52f02bfe843394b0b6bdab06`).
* Reporting week: Sunday 2026-07-19 through Saturday **2026-07-25**; Saturday
  is used as the week-end because it is the final observed DRC sitrep date.
* Anchors: DRC 2026-07-25; Uganda 2026-07-21 (the Uganda dashboard's stated
  as-of date, four days before the shared week-end).  Thus Uganda's estimates
  deliberately have substantially wider tails.
* Countries: DRC and Uganda.  Uganda is retained because the frozen dashboard
  records five *local* cases (as well as 15 imported cases); no additional
  medevac-only country is included.

`data/context-summaries`, `data/spread-summaries`, `data/web_research`, and a
prior `reasoning/*_future-underreporting-full.md` were absent in this isolated
workspace.  I used the available processed time series, metadata, NPI and
pharmaceutical summaries; no current-outbreak count was obtained from the web.

## Data and provenance

Primary numerical inputs are the frozen
`data/processed/DRC_numerical_data_daily.csv` and
`data/processed/uganda/numerical_data_uganda_cases.csv`, with the corresponding
metadata.  The DRC metadata identifies the official INSP processed series and
the last source report as [INSP SitRep 72, 25 July 2026](https://insp.cd/sitrep-n072-mvb_25-07-2026/)
(and its [PDF](https://insp.cd/wp-content/uploads/2026/07/SitRep_MVE_RDC_N%C2%B0_72_25-07-2026.pdf));
it reports national cumulative totals of 3,200 confirmed cases and 1,405
confirmed deaths.  Uganda metadata identifies dashboard as-of 21 July 2026,
20 cumulative confirmed cases, two deaths and five local cases; the repository
does not preserve a source URL for that dashboard snapshot.

The newest available qualitative evidence was also read: `data/npi-summaries/npi_summary.json`
and `data/pharma-summaries/pharma_summary.json` (screened 27 July).  The NPI
summary records active DRC case finding, **retrospective reviews of cases and
community deaths**, and by 19 July 16 decentralized diagnostic laboratories or
testing units in Ituri/North Kivu.  These jointly support both a catch-up
channel and faster recent confirmation.  It also records the temporary May
field-deployment suspension in Nizi/Bambu due to insecurity.  Uganda's summary
records contact monitoring and cross-border cluster investigations; the
dashboard's later staleness remains a material uncertainty.  These summaries
are repository evidence, not externally refreshed information.

For the model form (not for numerical outbreak parameters), I used the
right-truncation/negative-binomial Bayesian-nowcast framing of [Höhle & an der
Heiden (2014)](https://doi.org/10.1111/biom.12194), and the delay-distribution
plus epidemic-trajectory framework of [McGough et al. (2020), NobBS](https://doi.org/10.1371/journal.pcbi.1007735), both accessed 27 July 2026.
The EVD-specific plausibility check was [Tariq et al. (2019)](https://doi.org/10.1016/j.epidem.2019.01.003),
accessed 27 July 2026: it documents material, time-varying reporting delay in
the 2018–19 DRC EVD epidemic.  It was **not** used to transplant a delay PMF
into this outbreak; all numeric PMF choices below are from the frozen current
repository evidence and explicitly widened for the missing reporting triangle.

## Reporting-dynamics evidence

The DRC daily file is a reporting-date cumulative series, not an onset-date
line list and not a sequence of vintage revisions.  It consequently cannot
identify an empirical onset-by-report delay triangle.  It does show strong
operational irregularity: in the selected week the cumulative increase was 856
cases and 475 deaths, versus 418 and 228 in the preceding Saturday-ended week.
On 22 July alone it jumped by 369 cases and 236 deaths, respectively 43.1% and
49.7% of that week's reporting-date increases.  The dates 19–21 July were
only +192/+103 and the following three days +295/+136, making the 22 July
release consistent with a substantial reconciliation/backlog dump rather than
a smooth same-day occurrence curve.  Death attribution is assigned a slower
and broader delay because confirmation/attribution can require retrospective
investigation, consistent with the observed death burst and the reported
retrospective community-death reviews.

The current DRC increase is nonetheless not directly an occurrence-week total:
some reports released that week belong to earlier cohorts.  That is why the
calculations are fractions and why the uncertainty is broad.  Uganda recorded
zero new cases through the last available date and its counts have been flat
since early July, but a four-day source gap means zero observed reports is not
evidence of zero cohort incompleteness.  Its lower central missing fraction
reflects contact-focused surveillance; its 90% interval is widened for the
stale dashboard and low denominator.

## Delay model and arithmetic

With no line list/vintage triangle, I used a data-informed, Dirichlet-style
elicitation of the conditional distribution of a cohort's as-yet-unreported
mass.  Let `U0` be `unreported_this_week`, `Lk` the incremental late fraction
in reporting week +k, and `Rk` still missing by that time.  For every country
and metric the median arithmetic is:

`Rk = U0 - sum(L1,...,Lk)`, and `U0 = sum(L1,...,L4) + R4`.

The resulting median PMFs (the last entry is the residual after +4) are:

| Country / metric | U0 | +1 | +2 | +3 | +4 | residual after +4 |
|---|---:|---:|---:|---:|---:|---:|
| DRC cases | 0.550 | 0.280 | 0.130 | 0.070 | 0.040 | 0.030 |
| DRC deaths | 0.660 | 0.260 | 0.170 | 0.110 | 0.070 | 0.050 |
| Uganda cases | 0.310 | 0.160 | 0.070 | 0.040 | 0.020 | 0.020 |
| Uganda deaths | 0.450 | 0.180 | 0.120 | 0.070 | 0.040 | 0.040 |

Thus DRC puts 51% (cases) and 54% (deaths) of the current cohort into the
first two late-report weeks; deaths retain more mass at weeks 3–4.  Uganda's
central PMFs put 74% of recoverable case backfill and 67% of recoverable death
backfill in +1/+2, while retaining a wide uncertainty interval due to the
low-count, stale source.

For scale only, if the DRC reporting-date increments 856 cases and 475 deaths
were treated as the on-time part of this cohort (a deliberately strong proxy),
the medians imply a true cohort of about 1,902 cases and 1,397 deaths.  The
corresponding later reports would be roughly 533/247/133/76 cases and
363/237/154/98 deaths in +1/+2/+3/+4, with residuals of about 57 and 70 after
+4.  This mechanical scaling is context, not a count forecast, because the
22 July release demonstrably mixes earlier cohorts.  Uganda has zero new
reports in the stale selected-week source, so no useful count scaling is shown.

## Output and checks

`tmp/late_reporting_nowcast.py` constructs
`forecasts/future_underreporting/2026-07-27_full.csv`.  It checks 36 rows (18
per country), strictly interior [0,1] interval values, ascending quantiles,
and median mass conservation.  The CSV itself contains all three quantities
and the +1 through +4 Saturday week endings (1, 8, 15 and 22 August).  Marginal
uncertainty intervals are elicited summaries rather than a joint posterior, so
the required mass-conservation check is applied to medians; the displayed
intervals remain individually ordered and avoid false precision.

Main uncertainty is structural: absence of onset dates and historic data
vintages means the observed DRC release burst cannot be partitioned exactly
between delayed and current infections.  Ongoing laboratory decentralization
can shorten the next delays, while retrospective review, insecurity and
community-death attribution can extend the tail.  These estimates should be
updated once a dated line list or at least successive weekly vintages become
available.
