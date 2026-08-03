# 2026-08-03 Bundibugyo Ebola underreporting nowcast (Full, counts-only)

## Scope, issue date, and anchors

This is a **present-state nowcast of permanent non-ascertainment**: the
proportion of infections and Ebola deaths that exist by each national data
anchor but will never enter the confirmed national totals.  It is issued on
2026-08-03, using the frozen source commit `81c55f87c85c782fa63c2a8875e43b2a1ddbf311`
at `2026-08-03T14:42:20Z`.  It is not a count forecast, a four-week forecast,
or an allowance for ordinary notification delay/backfill.

The included countries are DRC and Uganda: the task specification identifies
both as having active/ongoing reported transmission.  Uganda is not excluded
as a medevac-only setting: its dashboard records 5 local cases in addition to
15 imported cases.  No other country is included; a single imported,
recovered, medevac-only case would be outside the stated scope.

| Country | anchor_date | reported confirmed cases | reported confirmed deaths | Repository source |
|---|---:|---:|---:|---|
| DRC | 2026-08-01 | 3,748 | 1,657 | final row of `data/processed/DRC_numerical_data_daily.csv`; the fallback record and INSP SitRep 079 provenance are in `data/processed/DRC_numerical_data_daily_metadata.json` |
| Uganda | 2026-07-28 | 20 | 2 | final row of `data/processed/uganda/numerical_data_uganda_numerical_values.csv`; as-of date/provenance in `data/processed/uganda/numerical_data_uganda_metadata.json` |

The anchors differ because these are the latest reliable country records in
the frozen repository; forcing a common date would manufacture timeliness.
I read those numerical series and metadata, the mounted prior
`reasoning/2026-07-28_underreporting-full.md`, and the prior forecast only for
calibration.  The prior is not copied.  No current-outbreak count or
qualitative claim was obtained online.

## Estimand and method

For each country and metric, `R = reported / true` is permanent reporting
completeness.  I elicit one beta distribution for `R`, then publish its 5th,
25th, 50th, 75th, and 95th percentiles.  The three output quantities are
transforms of the **same draws**:

```
reporting_rate       = R
underreporting_rate  = 1 - R
underreporting_factor = 1 / R
```

Thus low/upper quantiles reverse for the latter two quantities.  For integer
Beta(a,b), quantiles were computed by bisection of
`P(Beta(a,b) <= x) = sum[k=a..a+b-1] C(a+b-1,k)x^k(1-x)^(a+b-1-k)`.

Capture-recapture is a suitable under-ascertainment method when independently
linkable case-investigation and treatment-unit lists exist; it was used for
EVD in Liberia by [Gignoux et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4672419/).
This repository provides one reconciled national count stream, not linked
lists, so it is not identifiable here.  Nor does it provide onset/death dates
or person-level outcomes for a fitted delay-to-death back-calculation.  The
CFR diagnostic is deliberately not a mechanical deconvolution: [Atkins et
al.](https://www.bmj.com/content/350/bmj.h1115) show that crude epidemic CFRs
are biased by outcome/reporting lags and severity-dependent ascertainment.

Applied external benchmark (not a current-outbreak count): WHO reports a
30--50% CFR range in the two prior Bundibugyo-virus outbreaks
([WHO DON602](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON602)).
It is a broad historical severity check, not a fixed biological CFR and not a
source for this outbreak's figures.

## Evidence, arithmetic, and combination

### DRC — anchor 2026-08-01

The final national row records 3,748 confirmed cases, 1,657 confirmed deaths,
708 recoveries, 227 cumulative suspected cases, 690 people in isolation, and
13,988 cases/people under investigation.  The apparent crude CFR is
`1,657 / 3,748 = 0.442` (44.2%), within the 30--50% historical BDBV check.
Of the 2,365 recorded resolved outcomes, `1,657 / (1,657 + 708) = 0.701`
(70.1%) are deaths; `3,748 - 1,657 - 708 = 1,383` reported cases lack a
recorded terminal outcome.  Neither calculation is a final-CFR estimate.

| Metric | Signal, value and interpretation | Net implication for completeness R | Elicited distribution |
|---|---|---|---|
| Cases | The live surveillance funnel is large: `13,988 / 3,748 = 3.73` under investigation per confirmed case, plus 690 isolated and 227 cumulative suspected.  These cannot be added to confirmed Ebola totals without test disposition/linkage. | Workload and unresolved classification support a lower case R and a wide low-R tail; they do not identify a numeric multiplier. | `Beta(6,3)`: median R 0.679, 5th percentile 0.400.  The wider/lower case distribution than the prior is a modest response to the larger current funnel. |
| Cases | The 44.2% crude CFR is inside the WHO historical 30--50% range. | It permits preferential capture of severe disease but does not support an extreme CFR-only correction. | Keeps the central R moderate rather than extremely low. |
| Cases | No repository measure reports laboratory turnaround/backlog, missed-contact fraction, care-seeking/distrust, abscondments, insecurity/M23-zone coverage, or count-harmonization discrepancies. | Each could reduce R, but its magnitude is unmeasured. | Accounted for as uncertainty width, not invented numeric offsets. |
| Deaths | Deaths are more observable than mild infections.  The last populated cumulative suspected-death value is 91 on 2026-07-11, absent at the anchor; no community-death share, unsafe-burial coverage, or matched death list is available. | Higher central death R than case R, with material uncertainty for community/unsafe-burial deaths. | `Beta(7,2)`: median R 0.799, 5th percentile 0.529. |

The median relative completeness is `0.679481 / 0.798869 = 0.8506`; applying
only that relative change gives a CFR diagnostic of `44.2% * 0.8506 = 37.6%`,
inside the historical 30--50% range.  Median implied permanent totals (context
only, not forecast outputs) are `3,748 / 0.679481 = 5,516` cases and
`1,657 / 0.798869 = 2,074` deaths.

### Uganda — anchor 2026-07-28

The final dashboard snapshot records 20 confirmed cases, two deaths, 18
recoveries, no current admissions or active contacts, 15 imported and 5 local
cases, 2,482 persons tested, 821/831 contacts completing 21-day follow-up,
and 594/604 alerts verified.  Thus follow-up is `821 / 831 = 0.988` (98.8%)
and alert verification is `594 / 604 = 0.983` (98.3%).  Reported outcomes
reconcile exactly (`2 + 18 = 20`) and the apparent CFR is `2 / 20 = 0.100`
(10.0%).

| Metric | Signal, value and interpretation | Net implication for completeness R | Elicited distribution |
|---|---|---|---|
| Cases | High completed follow-up/alert verification, 2,482 tests, and zero active contacts/admissions support sensitive completed-chain surveillance.  Five local cases establish local transmission, so this is not a medevac-only population. | High case R; small denominator cannot exclude a small unlinked/mild chain. | `Beta(12,2)`: median R 0.874, 5th percentile 0.684. |
| Cases | No repository laboratory backlog, community-event sensitivity, care-seeking/distrust, abscondment, or reconciliation measure. | Direction is downward but no credible numeric penalty is identifiable. | Retained as a lower tail; upper tail remains below 1. |
| Deaths | Outcomes reconcile, and the contact/alert system is near complete.  With only two reported deaths, an unlinked community death remains possible. | Fatal events should be more visible than cases, but uncertainty is not zero. | `Beta(20,2)`: median R 0.921, 5th percentile 0.793. |

The apparent 10% CFR is below the historical 30--50% BDBV benchmark, but two
deaths and a mostly imported, resolved cohort make the benchmark
non-identifying: using it as a death multiplier would conflict with the 18
observed recoveries.  Median implied permanent totals (context only) are
`20 / 0.874209 = 22.9` cases and `2 / 0.921356 = 2.17` deaths.

## Quantiles, output, and self-check

Unrounded reporting-rate quantiles were:

| Country, metric | Beta(a,b) | p05 | p25 | p50 | p75 | p95 |
|---|---:|---:|---:|---:|---:|---:|
| DRC, cases | (6,3) | 0.400311 | 0.566795 | 0.679481 | 0.779423 | 0.888887 |
| DRC, deaths | (7,2) | 0.529321 | 0.697300 | 0.798869 | 0.879371 | 0.953611 |
| Uganda, cases | (12,2) | 0.683660 | 0.805946 | 0.874209 | 0.925905 | 0.971947 |
| Uganda, deaths | (20,2) | 0.793275 | 0.876847 | 0.921356 | 0.954173 | 0.982809 |

The output is `forecasts/underreporting/2026-08-03_full.csv`.  It has the
required header and 12 rows: six per country, with no horizon fields.  Before
rounding, every `R` is in `(0,1]`, every `1-R` in `[0,1)`, and every `1/R` is
at least one.  For every country/metric, all reporting, underreporting, and
factor bounds come from the same quantile draws with tail reversal, so
`underreporting_rate = 1 - reporting_rate` and `underreporting_factor =
1/reporting_rate`.  All rows obey `lo90 <= lo50 <= median <= hi50 <= hi90`;
any tiny transform difference after publication is only independent requested
rounding (rates three decimals, factors two).  Country and metric differences
are supported by the surveillance funnel versus completed tracing evidence,
and by the greater visibility of deaths.  The key remaining uncertainty is
permanent ascertainment, especially DRC community/investigation coverage—not
late-reporting backfill.
