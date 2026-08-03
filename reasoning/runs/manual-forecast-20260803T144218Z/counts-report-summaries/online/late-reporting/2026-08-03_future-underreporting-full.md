# Reporting-delay/backfill nowcast — 3 August 2026

## Scope, dates, and sources

This is a recoverable reporting-delay nowcast, not a forecast of future
infections or a permanent-undercount estimate. `forecast_date` is 2026-08-03,
the common `anchor_date` is 2026-08-01, and the incomplete most-recent
Sunday-ending occurrence/reporting cohort is 2026-08-02 (the source only ran
through Saturday). Horizons +1 to +4 therefore end on 9, 16, 23, and 30
August. All fractions are conditional on a true current-week cohort.

The outbreak-count inputs are the frozen repository files, not web-derived
outbreak figures:

* `data/processed/DRC_numerical_data_daily.csv` and
  `data/processed/DRC_numerical_data_daily_metadata.json`, read 2026-08-03.
  The metadata identifies the official INSP processed-series base as
  <https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/>
  (latest raw-series observation 2026-07-31) and the official 1-August
  fallback SitRep 079 as <https://insp.cd/sitrep-n079-mve-b_01-08-2026/>
  (report date 2026-08-01). The latter is the authoritative augmentation used
  for the final 3,748 cases and 1,657 deaths; it takes precedence over the
  older raw-series last date.
* `data/processed/uganda/numerical_data_uganda_cases.csv` and
  `data/processed/uganda/numerical_data_uganda_metadata.json`, read
  2026-08-03. The linked dashboard snapshot is as of 2026-07-28 and records
  20 cumulative cases; `numerical_data_uganda_numerical_values.csv` records
  two deaths on 17, 20, 21, and 28 July. This is deliberately treated as a
  stale, zero-increment feed—not imputed from the web.
* `data/context-summaries/context_summary.json`,
  `data/spread-summaries/spread_summary.json`, and
  `data/npi-summaries/npi_summary.json`, read 2026-08-03. These summarize the
  supplied INSP, WHO AFRO, and Africa CDC reports. They identify DRC as active
  through 31 July and the Uganda imported outbreak as declared over on 28 July.
  Uganda is nevertheless retained because the task explicitly names DRC and
  Uganda as the countries to output. France (one import with no secondary
  cases) and Germany (a medevac patient) are excluded: neither is an ongoing
  in-country transmission cohort.
* Method source only (not a source of EVD delay parameters): McGough et al.,
  *Nowcasting by Bayesian Smoothing*, PLOS Computational Biology, published
  2020-03-04, <https://doi.org/10.1371/journal.pcbi.1007735>, accessed
  2026-08-03. It models time-stamped incomplete reports through a reporting
  delay distribution and temporally correlated incidence. No delay-distribution
  parameter was imported from that paper: the supplied data do not contain an
  onset/event-date by report-date revision triangle from which such a
  distribution could be fitted.

The calculation and mechanical checks were run with
`tmp/build_late_reporting_nowcast.py`; its only persistent output is
`forecasts/future_underreporting/2026-08-03_full.csv`.

## Evidence used to form the delay prior

DRC's official cumulative series rose from 3,262 cases / 1,437 deaths on
Sunday 26 July to 3,748 / 1,657 on Saturday 1 August: 486 cases and 220 deaths
already reported in the current, still-open week. The preceding completed week
(20–26 July) added 839 cases and 470 deaths. Within the final 11 observed
days, a 369-case and 236-death jump occurred on 22 July and a 245-case and
100-death jump occurred on 30 July. These concentrated report-date additions
are a direct backlog/catch-up signal, though the aggregate cumulative series
cannot identify the occurrence date of each addition.

The qualitative evidence supports substantial, heterogeneous DRC
right-truncation rather than a single stable reporting delay: on 1 August
Haut-Uélé supplied no alert-management indicators; Tshopo's point-of-entry and
control reporting was 50% complete and some indicators lagged to 30 July;
only 13/32 Ituri health zones supplied burial-pillar data; and North Kivu
reporting completeness covered only four of 11 health zones. Conversely,
national alerts investigated within 24 hours improved to 87.2% on 1 August and
19 diagnostic laboratories/testing units were operating by late July. I
therefore concentrate the recoverable mass in weeks +1 and +2 while retaining
a material +3/+4 tail. Death reporting is slower/more uncertain because burial
and post-mortem surveillance is incomplete, so its initial missing fraction
and delayed mass are larger.

Uganda's series has had no case increment since the single reported case in
the week ending 21 June and shows all contacts complete; its feed is four days
older than the DRC anchor and its outbreak is recorded as ended. Its conditional
PMF is consequently much faster and smaller, but uncertainty remains because
the dashboard is stale and death attribution can be retrospective. Since the
observed 26 July–2 August reported increment is zero for both metrics, the
Uganda fractions do **not** imply a positive count of late reports.

## Delay PMF and mapping

For each country and metric, I formed five internally coherent
evidence-elicited scenarios corresponding to the output `lo90`, `lo50`,
`median`, `hi50`, and `hi90` quantiles. In each scenario, `u` is the fraction
missing at week close; the four numbers are the incremental fraction reported
in +1, +2, +3, and +4; the final number is the residual after +4.

| country / metric | median `u` | median +1,+2,+3,+4 late PMF | median residual at +4 |
|---|---:|---:|---:|
| DRC cases | 0.350 | 0.200, 0.070, 0.030, 0.015 | 0.035 |
| DRC deaths | 0.480 | 0.250, 0.110, 0.060, 0.025 | 0.035 |
| Uganda cases | 0.120 | 0.060, 0.022, 0.009, 0.004 | 0.025 |
| Uganda deaths | 0.210 | 0.095, 0.045, 0.023, 0.011 | 0.036 |

For example, the DRC case median is `0.350 = 0.200 + 0.070 + 0.030 +
0.015 + 0.035`. For every quantile scenario, the script calculates
`still_unreported_fraction(+k) = u − sum(late[1:k])`; this makes it
non-increasing and makes +4 exactly the remaining residual. The CSV translates
the five scenarios to the requested `median`, 50%, and 90% interval columns.
This is a structured delay-PMF nowcast in the spirit of a Bayesian reporting-
delay model, but it is not presented as a fitted posterior because historic
vintages and onset/report dates are absent.

## Implied reported-cohort scale (context only)

Treating the observed DRC current-week report-date additions as the on-time
part of the same cohort gives 486 / (1 − 0.350) = about 748 true cases at the
median. The expected recoverable additions are then about 150, 52, 22, and 11
cases in +1…+4; about 26 remain after +4. Similarly, 220 / (1 − 0.480) = about
423 true deaths, with about 106, 47, 25, and 11 late death reports and 15
remaining after +4. These are scale checks, not a forecast of later incident
case counts. Uganda's observed current-week increments are zero, so the
corresponding implied counts are zero conditional on the stale feed.

The `still_unreported_fraction` at +4 is explicitly only the portion of this
four-week reporting-delay model still absent at that horizon. It is the bridge
to a separately estimated permanent undercount: it includes reports that may
arrive after four weeks as well as any never-captured fraction and must not be
read as an estimate of permanent under-ascertainment on its own.

## Validation

The script asserts 36 rows (18 per country), exact header/order, [0,1] bounds,
ordered uncertainty columns, nine rows per country-metric, the median closure
identity, and non-increasing `still_unreported_fraction`. The completed checks
were: DRC cases `0.350 = 0.315 + 0.035`; DRC deaths `0.480 = 0.445 + 0.035`;
Uganda cases `0.120 = 0.095 + 0.025`; Uganda deaths `0.210 = 0.174 + 0.036`.
