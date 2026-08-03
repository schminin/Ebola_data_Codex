# Recoverable reporting-delay nowcast — 3 August 2026

## Scope and frame

The supplied run date is the forecast date, 2026-08-03. I define a reporting
week as Sunday–Saturday: the most recent report week ends **2026-08-01**, with
late-report horizons ending 2026-08-08, 2026-08-15, 2026-08-22 and 2026-08-29.
DRC's anchor is 2026-08-01 and Uganda's is 2026-07-28, the latest respective
observations actually used.

I include DRC and Uganda as the task directs. DRC is active: the country entry
in `data/spread-summaries/spread_summary.json` reports 74 new confirmed cases
through 31 July and ongoing transmission. Uganda is retained despite a source
qualification: the same file says its latest confirmed case was 21 June and
the Ministry of Health declared the outbreak over on 28 July. Thus Uganda's
fractions are conditional on any current-week cohort, not a claim of new
Ugandan transmission. France is excluded as an imported, no-secondary-
transmission event.

`unreported_this_week` is the fraction of the true cohort missing in its own
week's report. `late_report_fraction` is the incremental recovered share in
each later reporting week. `still_unreported_fraction` is its cumulative
remainder. This is a recoverable delay/backfill nowcast, not permanent
undercount; the +4 remainder is only the bridge to that separate tail.

## In-repository evidence and arithmetic

I read `data/processed/DRC_numerical_data_daily.csv` and
`data/processed/DRC_numerical_data_daily_metadata.json`. The metadata identifies
the latest INSP fallback as report 79, dated 1 August, with 3,748 confirmed
cases and 1,657 confirmed deaths. The data contain report-date cumulative totals
only: there is no onset-date column and no historical as-of-date revision series
for a fixed occurrence week. I therefore do **not** claim an empirically fitted
onset-to-report distribution; these report-date increments are the directly
observed batching/right-truncation signal:

| Calculation from the processed series | Cases | Deaths |
| --- | ---: | ---: |
| 18 Jul–25 Jul flow: 3,200−2,344; 1,405−930 | 856 | 475 |
| 25 Jul–1 Aug flow: 3,748−3,200; 1,657−1,405 | 548 | 252 |
| 21 Jul–22 Jul batch: 2,905−2,536; 1,269−1,033 | 369 | 236 |
| Batch / 18 Jul–25 Jul flow: 369/856; 236/475 | 43.1% | 49.7% |
| 31 Jul–1 Aug increment: 3,748−3,674; 1,657−1,621 | 74 | 36 |

The latest flow is sizeable rather than an all-zero endpoint, so I centre
current recoverable incompleteness below the earlier batch share: 0.420 for
cases and 0.480 for deaths. The larger death value reflects the observed death
batch and later retrospective attribution rather than a claim that deaths and
cases share a common delay.

The qualitative signal comes from files actually read:

* `data/context-summaries/context_summary.json` says DRC data remain provisional
  through laboratory investigation, reclassification, retrospective geographic
  allocation, harmonisation and batch reporting; it reports unresolved Tshopo,
  Ituri and Haut-Uélé inconsistencies on 1 August.
* The same file reports that one of 13 planned Haut-Uélé laboratories was
  operational on 30 July; Tshopo specimens/forms impaired timely testing;
  Tshopo current surveillance was incomplete (50% points-of-entry/control
  completeness); alerts investigated within 24 hours were 87.2% nationally but
  25.0% in Tshopo, with no Haut-Uélé alert indicators. It also documents
  post-mortem swab reluctance and ongoing retrospective/batch mechanisms.
* `data/npi-summaries/npi_summary.json` reports 19 diagnostic laboratories or
  testing units by late July and that the older North Kivu laboratory backlog
  was cleared by 5 July. It also documents retrospective reviews of community
  deaths. These offsetting signals support a largely +1/+2 recovery with a
  residual +3/+4 tail.

For Uganda I read `data/processed/uganda/numerical_data_uganda_cases.csv`,
`data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and its
metadata. The case series rises 19→20 on 21 June, then has 37 explicit daily
zeros from 22 June to 28 July. The snapshots are unchanged at 20 cases and 2
deaths on 17, 20, 21 and 28 July. The current-week reported flow is therefore
zero, so a count implied from on-time reports is undefined (not evidence of
zero true incidence). The low conditional delay centre is supported by the
long no-change run, Uganda's declared end, and the NPI summary's statement that
all contacts completed 21-day follow-up. Its wide intervals reflect its stale
dashboard and tiny/possibly empty denominator; death attribution retains a
slightly longer tail.

## Median PMF and mapping to CSV quantities

All quantities below are fractions of a true current-week cohort. “On time” is
the complement of `unreported_this_week`; “residual” is `still_unreported` at
+4.

| Country / metric | On time | +1 | +2 | +3 | +4 | Residual |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.580 | 0.200 | 0.100 | 0.060 | 0.030 | 0.030 |
| DRC deaths | 0.520 | 0.200 | 0.130 | 0.070 | 0.040 | 0.040 |
| Uganda cases, conditional | 0.900 | 0.045 | 0.025 | 0.015 | 0.007 | 0.008 |
| Uganda deaths, conditional | 0.870 | 0.055 | 0.035 | 0.025 | 0.010 | 0.005 |

Example arithmetic for DRC cases: `1−0.580=0.420` missing this week;
`0.420−0.200=0.220` still missing after +1;
`0.220−0.100=0.120` after +2; then 0.060 and 0.030. The accounting identities,
to three decimals, are: DRC cases `0.420=0.200+0.100+0.060+0.030+0.030`; DRC
deaths `0.480=0.200+0.130+0.070+0.040+0.040`; Uganda cases
`0.100=0.045+0.025+0.015+0.007+0.008`; Uganda deaths
`0.130=0.055+0.035+0.025+0.010+0.005`.

For context only, treating DRC's 25 July–1 August report-date flow as on-time
reports for this cohort yields `548/0.58=945` implied cases and
`252/0.52=485` implied deaths. The median late amounts would then be cases
189, 95, 57 and 28 in +1…+4 (about 28 residual), and deaths 97, 63, 34 and 19
(about 19 residual). This illustration does not reassign report-date flow to
occurrence date. Uganda has no meaningful analogous count because its observed
flow is zero.

## Self-check and uncertainty

`forecasts/future_underreporting/2026-08-03.csv` has the required header and
36 rows (18 per country). All values lie in [0,1], every interval is ordered
`lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`, and the median still-unreported values
are non-increasing and meet the stated accounting identities. The important
uncertainty is structural: batching mixes delayed confirmation, new
confirmation and reclassification, while no mounted onset-date or vintage
revision series can identify their separate delay distribution.
