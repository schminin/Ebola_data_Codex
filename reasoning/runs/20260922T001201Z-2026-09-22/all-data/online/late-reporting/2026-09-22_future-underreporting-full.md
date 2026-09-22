# Recoverable late-report nowcast — 22 September 2026

## Scope and frame

This is a population-level nowcast of recoverable reporting delay for the
latest occurrence-week cohort. It estimates fractions of that cohort, not
future incidence. `unreported_this_week` is the share absent from the cohort's
own weekly report; `late_report_fraction(+k)` is the incremental share recorded
in the subsequent reporting week; and `still_unreported_fraction(+k)` is the
cumulative remainder at the end of that week. The +4 remainder includes both
reports later than four weeks and events never captured by this reporting
stream. It is a bridge to permanent undercount, not an estimate of permanent
undercount.

- Forecast date: **2026-09-22**; frozen issue time:
  **2026-09-22T00:29:23Z**; source commit:
  `5d8c5f60beb980063a5fc21c652e4582461adfe0`.
- Current reporting week: **Monday 14 September through Sunday 20 September
  2026**. The latest DRC observation is 19 September, so the latest point is
  one day right-truncated. Uganda's latest observation is 28 July and does not
  cover the target week.
- DRC anchor: **2026-09-19**. Uganda anchor: **2026-07-28**, retained rather
  than relabelled as current data. The CSV uses the country-specific anchor in
  each row.
- Countries: **DRC** and **Uganda**, as specified for this run. No separate
  imported/recovered medevac-only country is included.

## Evidence and source handling

All outbreak counts and current-outbreak signals used for the estimates are
from the frozen repository. No current-outbreak count was taken from the web.

1. The primary DRC series is
   [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv),
   with provenance in
   [`DRC_numerical_data_daily_metadata.json`](../data/processed/DRC_numerical_data_daily_metadata.json).
   The metadata identifies the INRB/INSP daily confirmed-case and confirmed-
   death streams and links to the [INSP report page for the 19 September
   observation](https://insp.cd/sitrep-n128-mvebdb-19-09-2026/) and its
   [PDF](https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_128_19_09_2026.pdf),
   published 20 September 2026. The latest row is 7,672 cumulative confirmed
   cases and 3,699 cumulative confirmed deaths on 19 September.
2. Uganda is represented by
   [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv),
   [`numerical_data_uganda_numerical_values.csv`](../data/processed/uganda/numerical_data_uganda_numerical_values.csv),
   and [`numerical_data_uganda_metadata.json`](../data/processed/uganda/numerical_data_uganda_metadata.json).
   The frozen series ends 28 July at 20 cumulative confirmed cases and two
   cumulative deaths, with no new confirmed case after 21 June in the case
   series. The metadata preserves no canonical dashboard URL, so none is
   inferred. For high-level status context only, the repository's screened
   summary records the 28 July declaration in [Al Jazeera](https://www.aljazeera.com/news/2026/7/28/uganda-declares-end-to-ebola-outbreak)
   and [AP](https://apnews.com/article/uganda-ebola-outbreak-064e8686c420e194638cd095e0bf89f2),
   both published 28 July 2026.
3. The newest qualitative surveillance signals are in
   [`data/context-summaries/context_summary.json`](../data/context-summaries/context_summary.json)
   and [`data/spread-summaries/spread_summary.json`](../data/spread-summaries/spread_summary.json).
   The late-September INSP entries describe constrained response access and
   workforce capacity in Ituri, Tshopo and Haut-Uele, community resistance or
   incomplete handling of community deaths, and a newly affected Dungu health
   zone in Haut-Uele on 18 September. These are used only as high-level signals
   for a longer and more uncertain delay tail, especially for deaths; they are
   not converted into case counts.
4. The repository's web-research summaries provide method context, not current
   outbreak counts. A [medRxiv real-time nowcast validation](https://www.medrxiv.org/content/10.64898/2026.09.05.26362336v1),
   published 8 September 2026 and retained in
   `data/web_research/flexible_summary.json`, reports that official figures
   four to six days old can still materially benefit from nowcasting and that
   fast-growth settings have an asymmetric downside tail. A [Preprints.org
   surveillance reconstruction](https://doi.org/10.20944/preprints202608.0100.v1),
   published 3 August 2026, documents historical pending-sample and multi-day
   reporting delays; it does not supply a current linked delay PMF and is not
   copied as one. The repository also records the [BVDOutbreakSize
   analysis](https://epiforecasts.io/BVDOutbreakSize/stable/analysis) as an
   external nowcast that uses fewer streams after some series froze; it is a
   cross-check on the existence of right-truncation, not an input to these
   fractions.
5. `data/processed/README_bdbv2026_mobility_data.md` and the raw mobility
   files were reviewed. They contain movement/access covariates but no linked
   occurrence-date/report-date revision history, so they were not turned into
   delay probabilities. No operational biological or clinical material was
   used.

## Truncation and delay-shape evidence

The latest DRC reporting point covers six of the seven days in the target
reporting week. Relative to the 13 September cumulative row, the six-day
report-date increment through 19 September is:

- cases: `7,672 - 7,258 = 414`;
- deaths: `3,699 - 3,510 = 189` (the daily death field is missing on 16
  September, so the cumulative difference is used).

For comparison, the two preceding complete report-date weeks are:

- 7--13 September: cases `7,258 - 6,686 = 572`; deaths `3,510 - 3,226 =
  284`;
- 31 August--6 September: cases `6,686 - 6,100 = 586`; deaths `3,226 -
  2,950 = 276`.

These are report-date additions, not occurrence-week counts. The series has no
linked report-date/onset-date revisions and no explicit backlog-dump marker, so
it cannot identify same-week completeness directly. The one absent day at the
right edge, the latest observation being three days before the shared issue
time, continuing geographic expansion, and current access/community-death
signals justify a substantial right-truncation allowance. Cases are given a
front-loaded +1/+2 catch-up; deaths have a lower on-time share and a longer
tail because retrospective death attribution is more exposed to community
access and documentation delays.

Uganda has no contemporaneous target-week report. Its last frozen series is
flat at 20 cumulative cases and two deaths, with zero active contacts and a
28 July dashboard endpoint. That is evidence of a stale/closed surveillance
stream, not evidence that a hypothetical target-week cohort is zero. Therefore
the Uganda rows are conditional on a true target-week event, use very broad
intervals, and retain a large residual after +4.

## Delay PMFs and mapping

The central PMF is `[on time, +1, +2, +3, +4, after +4]`, with all entries
expressed as fractions of the true occurrence-week cohort:

| country / metric | central PMF | `unreported_this_week` |
|---|---:|---:|
| DRC cases | `[0.340, 0.290, 0.170, 0.100, 0.060, 0.040]` | `0.660` |
| DRC deaths | `[0.200, 0.270, 0.210, 0.140, 0.100, 0.080]` | `0.800` |
| Uganda cases | `[0.050, 0.150, 0.160, 0.120, 0.090, 0.430]` | `0.950` |
| Uganda deaths | `[0.030, 0.120, 0.140, 0.120, 0.090, 0.500]` | `0.970` |

For each row, `unreported_this_week = 1 - on_time`,
`late_report_fraction(+k) = PMF(+k)`, and
`still_unreported_fraction(+k) = unreported_this_week - sum(PMF(+1...+k))`.
Thus, for example, DRC cases have `0.660 - (0.290 + 0.170 + 0.100 + 0.060)
= 0.040` still unreported at +4. Central medians are coherent by
construction. The intervals are deliberately broad marginal uncertainty
intervals for the delay shape; their endpoints are not intended to be summed
as an alternative coherent PMF.

## Implied late counts for scale only

If the six-day DRC report-date additions were counterfactually treated as the
on-time component of the target cohort, the PMFs imply approximately:

- cases: `414 / 0.340 = 1,218` case-equivalents in the cohort, followed by
  about **353, 207, 122, and 73** late case-equivalents at +1 to +4, with **49**
  after +4;
- deaths: `189 / 0.200 = 945` death-equivalents, followed by about **255, 198,
  132, and 95** late death-equivalents at +1 to +4, with **76** after +4.

These are arithmetic diagnostics only: the numerator is a report-date total,
not a linked occurrence-week count and not a four-week count forecast. No
Uganda count translation is made because its frozen data contain no target-week
numerator.

## Uncertainty and permanent undercount boundary

The dominant uncertainty is the missing linkage between occurrence date and
report date. For DRC, the current week is only one day short at the right edge,
but the national series mixes administrative reporting with changing geography,
access and death documentation. For Uganda, the latest stream is 53 days
behind the DRC anchor, so the conditional delay distribution is largely
unidentified and its intervals are correspondingly wide. A report arriving
after +4 remains recoverable if it is eventually captured; an event that never
enters this stream is permanent undercount. The `still_unreported_fraction(+4)`
row is the bridge between those concepts and must not be read as a separately
estimated permanent undercount rate.

## Output and reproducibility

The CSV is [`forecasts/future_underreporting/2026-09-22_full.csv`](../forecasts/future_underreporting/2026-09-22_full.csv).
The builder and validation logic are in
[`reasoning/code/build_late_reporting_forecast.py`](code/build_late_reporting_forecast.py).
It writes 36 rows (18 per country), formats fractions to three decimals, and
checks bounds, interval ordering, horizon dates, row counts and the median
coherence identities.
