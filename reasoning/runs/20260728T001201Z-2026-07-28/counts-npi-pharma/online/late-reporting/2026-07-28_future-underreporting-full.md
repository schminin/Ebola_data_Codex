# Recoverable reporting-delay nowcast — 28 July 2026

## Scope and reporting frame

This is a nowcast of **recoverable reporting delay/backfill** for the most
recent assessable occurrence-week cohort.  It is not a forecast of future
incident cases and is not an estimate of permanent ascertainment.  In
particular, `still_unreported_fraction` at +4 is the portion that remains
outside this reporting channel after four weeks; it is only the bridge to, and
must not be read as, the separately estimated permanent undercount.

* Forecast date / frozen issue time: **2026-07-28** /
  `2026-07-28T00:25:52Z`; frozen source commit
  `0fe099e30011f6ac1285ae08b2fdf51756523198`.
* Current reporting-week cohort: Sunday 19 July through Saturday
  **2026-07-25**.  Saturday is the common completed-week end and is the last
  DRC observation.  This avoids labelling the partly observed 26 July–1 August
  interval as a completed reporting week.
* Anchors: DRC **2026-07-25**; Uganda **2026-07-21**.  The latter is four days
  before the selected week end and is explicitly reflected in wider
  uncertainty.
* Included countries: **DRC** and **Uganda**, the countries specified as
  currently affected with ongoing reported transmission.  Uganda is retained:
  its frozen dashboard records five local cases in addition to 15 imported
  cases, so it is not merely a single imported/recovered medevac record.  No
  other country is included.

## Inputs and provenance

All current-outbreak numbers come only from the frozen repository:

* `data/processed/DRC_numerical_data_daily.csv` and
  `data/processed/DRC_numerical_data_daily_metadata.json`.  The metadata
  identifies the official INSP series and gives the underlying source links:
  [INSP SitRep 72, 25 July 2026](https://insp.cd/sitrep-n072-mvb_25-07-2026/)
  and [its PDF](https://insp.cd/wp-content/uploads/2026/07/SitRep_MVE_RDC_N%C2%B0_72_25-07-2026.pdf).
  Accessed in the frozen pipeline on 28 July; latest values are 3,200
  confirmed cases and 1,405 confirmed deaths on 25 July.
* `data/processed/uganda/numerical_data_uganda_cases.csv`,
  `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and
  `data/processed/uganda/numerical_data_uganda_metadata.json`.  The frozen
  dashboard snapshot says “Tuesday, 21 July 2026,” with 20 confirmed cases,
  two deaths, 15 imported cases and five local cases.  It contains no original
  dashboard URL, so none is asserted here.
* `data/npi-summaries/npi_summary.json` and
  `data/pharma-summaries/pharma_summary.json` (newest screened content dated
  27 July).  The former records DRC retrospective reviews of cases and
  community deaths; 16 decentralized diagnostic laboratories/testing units by
  19 July; and a suspension of field deployment to Nizi/Bambu due to
  insecurity.  It records Uganda contact monitoring and cross-border cluster
  investigation, with all contacts completing follow-up.  The latter confirms
  continuing DRC treatment capacity expansion.  `data/context-summaries`,
  `data/spread-summaries`, and `data/web_research` are absent in this isolated
  workspace.
* The prior `reasoning/2026-07-27_future-underreporting-full.md` was read as a
  prior only.  This run recalculates the weekly arithmetic and constructs new
  estimates and intervals; it does not copy the prior output.

For method only—not for current-outbreak figures—the model follows the
right-truncation treatment of [Höhle & an der Heiden (2014)](https://doi.org/10.1111/biom.12194)
and the delay-distribution plus epidemic-trajectory logic in
[McGough et al. (2020), NobBS](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735),
both accessed 28 July 2026.  As an EVD plausibility check, the 2018–19 DRC
literature describes material time-varying delay ([Tariq et al., 2019](https://doi.org/10.1016/j.epidem.2019.01.003))
and a six-day median alert-to-confirmed-report interval (IQR 3–9) in a
strengthened response ([WHO/NEJM review](https://www.nejm.org/doi/full/10.1056/NEJMsr1904253)).
Those historical figures are *not* transplanted as this outbreak's PMF: their
definitions differ and the frozen repository has no onset-by-report line list
or reporting-vintage triangle.

## Observed reporting dynamics

The DRC file is a reporting-date cumulative series, not an onset-date series
and not successive revisions of the same onset cohort.  For the selected
Sunday–Saturday reporting week:

| Quantity | 12–18 Jul | 19–25 Jul | Change | 22 Jul increment / latest weekly increment |
|---|---:|---:|---:|---:|
| Confirmed cases | `2,344 - 1,926 = 418` | `3,200 - 2,344 = 856` | +104.8% | `2,905 - 2,536 = 369` / 856 = **43.1%** |
| Confirmed deaths | `930 - 702 = 228` | `1,405 - 930 = 475` | +108.3% | `1,269 - 1,033 = 236` / 475 = **49.7%** |

The single-day 22 July release is too large and concentrated to treat the
latest weekly reporting-date total as a clean occurrence cohort.  It supports
a high current right-truncation/backlog component, particularly for deaths.
Retrospective community-death review supports a later death-attribution tail;
laboratory decentralization supports substantial early (+1/+2) catch-up;
insecurity supports retaining a non-zero later tail.  Testing expansion can
also surface older backlog, so it does not prove that all new reports are
recent occurrence.

Uganda has zero new cases in the available 19–21 July rows and has been flat
at 20 cases since 21 June, but there are no observations for 22–25 July.  The
flat series and contact-focused response lower its central delay estimate
relative to DRC; the four-day source gap and very small denominator make its
90% interval much wider.  Zero reports cannot be interpreted as evidence that
the occurrence cohort is complete.

## Model, PMF, and arithmetic

Because no historic reporting triangle is available, the calculation is an
evidence-elicited Bayesian nowcast, not a fitted line-list delay model.  The
observed current release concentration sets the DRC high-incompleteness
centres (on-time mass 0.420 for cases and 0.320 for deaths); qualitative
evidence allocates most recoverable mass to +1/+2 but keeps a +3/+4 tail.
Uganda's source gap raises its current missing fraction and lowers the
effective evidence strength.  The *central full cohort PMF* below lists
on-time report, then late reports at +1…+4, then the residual after +4.

| Country / metric | on-time | +1 | +2 | +3 | +4 | still missing after +4 |
|---|---:|---:|---:|---:|---:|---:|
| DRC cases | 0.420 | 0.290 | 0.140 | 0.070 | 0.040 | 0.040 |
| DRC deaths | 0.320 | 0.270 | 0.180 | 0.110 | 0.070 | 0.050 |
| Uganda cases | 0.620 | 0.190 | 0.090 | 0.050 | 0.025 | 0.025 |
| Uganda deaths | 0.500 | 0.200 | 0.130 | 0.080 | 0.050 | 0.040 |

Thus, for example, DRC cases have `U0 = 0.580` and
`R1 = 0.580 - 0.290 = 0.290`, `R2 = 0.150`, `R3 = 0.080`, and
`R4 = 0.040`.  In every group, `U0 = sum(L1:L4) + R4`.  Deaths have both a
higher U0 and a slower residual allocation than cases.  The first two late
weeks contain 0.430/0.580 = 74% of DRC case backfill and 0.450/0.680 = 66% of
DRC death backfill; the analogous shares are 74% and 66% for Uganda.

`tmp/late_reporting_nowcast.py` is the reproducible implementation.  For each
country/metric it holds the table's coherence-preserving central vector fixed,
draws `U0 ~ Beta(U0*s, (1-U0)*s)`, and draws the conditional five-part
late/residual allocation from `Dirichlet((L1,...,L4,R4)/U0 * d)`.  Strengths
`(s,d)` are (18,52), (17,46), (8,25), and (7,22), respectively in table order:
the lower Uganda values encode its stale, low-count evidence.  Sixty thousand
seeded draws provide marginal 50% and 90% intervals.  CSV medians use the
fixed central vectors so the required arithmetic remains exact after three
decimal rounding; intervals are marginal and therefore are not a joint
mass-conserving draw.

For scale only, treating the latest DRC reporting-date totals as on-time
counts—a deliberately strong and invalid-if-backlog-mixed proxy—would give
856 / 0.420 = about 2,038 true cohort cases and 475 / 0.320 = about 1,484 true
cohort deaths.  The central late-report components would then be approximately
591/286/143/82 cases and 401/267/163/104 deaths at +1/+2/+3/+4, leaving about
82 cases and 74 deaths after +4.  These are contextual mechanical conversions,
not a four-week count forecast.  Uganda has zero observed selected-week
increments in its incomplete/stale series, so a count conversion would be
uninformative and is intentionally omitted.

## Output and checks

`forecasts/future_underreporting/2026-07-28_full.csv` contains 36 data rows:
18 per country (nine per metric) and the required header.  `horizon=0` is the
current week and +1…+4 end on 1, 8, 15, and 22 August 2026.  The script checks:

* each fraction is in [0,1] and each interval obeys
  `lo90 <= lo50 <= median <= hi50 <= hi90`;
* exactly 18 rows per country and 36 total;
* `U0 = sum(L1:L4) + R4` within 0.001 after rounding;
* `Rk = U0 - sum(L1...Lk)` and non-increasing `Rk`.

The principal uncertainty is structural: cumulative reporting-date data cannot
identify a real occurrence-by-report delay distribution or distinguish older
backlog from a current surge.  A dated line list or successive weekly vintage
snapshots would replace this elicitation with an empirical reporting triangle;
until then, dynamic testing capacity, access/insecurity, retrospective death
review, and Uganda dashboard staleness all warrant broad uncertainty.  None of
these recoverable-delay estimates should be used as a permanent-undercount
estimate.
