# 2026-07-28 Bundibugyo Ebola underreporting nowcast (Full, counts-only)

## Scope, issue date, and anchors

This is a **present-state** estimate of permanent non-ascertainment: it asks
what fraction of infections and Ebola deaths existing by the national data
anchor will never be captured in the confirmed totals.  It is issued on
2026-07-28 and is neither a count forecast nor an allowance for ordinary
notification delay/backfill.

The included countries are DRC and Uganda.  The task specification identifies
them as having active/ongoing reported transmission.  Uganda has five recorded
local cases as well as 15 imported cases, so it is not treated as a
medevac-only country.  No other country is included: a single imported,
recovered medevac-only case would be excluded under the stated scope rule.

The latest reliable official series dates differ, so `anchor_date` is recorded
country-by-country in the CSV rather than pretending that one country has data
through the other's date.

| Country | anchor_date | reported confirmed cases | reported confirmed deaths | Frozen repository source |
|---|---:|---:|---:|---|
| DRC | 2026-07-25 | 3,200 | 1,405 | final row of `data/processed/DRC_numerical_data_daily.csv`; provenance, INRB URLs, and matching latest dates are in `data/processed/DRC_numerical_data_daily_metadata.json` |
| Uganda | 2026-07-21 | 20 | 2 | final row of `data/processed/uganda/numerical_data_uganda_numerical_values.csv`; dashboard as-of date and provenance are in `data/processed/uganda/numerical_data_uganda_metadata.json` |

I read the newest numerical files above, the mounted prior
`reasoning/2026-07-27_underreporting-full.md`, and searched the requested
`data/{context,spread,npi,pharma}-summaries/` and `data/web_research/`
locations.  Those qualitative/research directories are not present in this
counts-only workspace.  No online current-outbreak count or qualitative claim
is used; outbreak counts and surveillance quantities below trace only to the
frozen repository.

## Estimand and method

For country `c` and metric `m`, let `R[c,m] = reported / true` be permanent
reporting completeness.  I elicit one beta distribution for each `R`, then
publish its 5th, 25th, 50th, 75th, and 95th percentiles.  The three CSV
quantities are *exact transforms of the same draws*: `reporting_rate = R`,
`underreporting_rate = 1-R`, and `underreporting_factor = 1/R`.  Thus the low
tail of an underreporting rate/factor uses the high reporting-rate percentile,
and conversely.

Capture-recapture is a valid way to estimate EVD under-reporting when there
are independent case-investigation and treatment-unit lists; this was applied
in Liberia by [Gignoux et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4672419/).
This repository supplies only one reconciled national stream and no linked
lists, so a capture-recapture estimate is not identifiable here.  Nor are
onset/death dates and individual outcomes available for a fitted
delay-to-death model.  The CFR comparison is therefore a diagnostic, not a
mechanical deconvolution: [Atkins et al.](https://www.bmj.com/content/350/bmj.h1115)
show that epidemic CFR calculations are distorted by outcome delay and by
country-specific case/death under-reporting.

Applied benchmark: WHO reports that the two prior Bundibugyo-virus outbreaks
had CFRs of approximately 30--50% ([WHO disease-outbreak news,
DON603](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON603)).
It is a broad historical severity benchmark, not a fixed biological CFR or a
source of contemporary counts.  I use it only to test whether the *relative*
case/death completeness assumptions imply an implausible reported CFR.

## Evidence, arithmetic, and combination

### DRC — anchor 2026-07-25

The final national row records 3,200 confirmed cases, 1,405 confirmed deaths,
571 recoveries, 340 suspected cases, 773 people in isolation, and 12,010
people/cases under investigation.  Arithmetic: the reported crude CFR is
`1,405 / 3,200 = 0.439` (43.9%); among the 1,976 recorded resolved outcomes,
`1,405 / (1,405 + 571) = 0.711` (71.1%) are deaths, and `3,200 - 1,405 - 571 =
1,224` reported cases have no recorded terminal outcome.  The resolved-outcome
ratio is not an estimate of final CFR.

| Metric | Signal and arithmetic | Direction / rough implication for R | Combination |
|---|---|---|---|
| Cases | Confirmed-only numerator; 12,010 under investigation, 773 isolated, and 340 currently suspected.  These are a large unresolved surveillance funnel, but cannot be added to confirmed Ebola totals because no disposition/linkage is supplied. | Pulls completeness down and creates a broad lower tail; it is evidence of workload, not a numeric case multiplier. | `R_cases ~ Beta(7,3)`: central completeness about 0.71, with substantial 5th-percentile tail to 0.450. |
| Cases | Crude CFR 43.9% lies within the 30--50% historical BDBV range. | Compatible with some preferential detection of severe/fatal disease, but does **not** identify a large CFR-only correction. | Prevents selecting an extremely low central case R; retained in the moderate `Beta(7,3)` centre. |
| Cases | Testing/lab turnaround/backlog, contact-follow-up gaps, distrust, abscondments, access/insecurity/M23-zone coverage, and count-harmonization audit are absent from the frozen files. | Direction could be downward for R, but magnitude is unmeasured. | Represented by width rather than fabricated numeric offsets. |
| Deaths | Deaths are generally more visible than mild infections, but the last populated `national_cumulative_suspected_deaths` value is 91 on 2026-07-11; it is missing at the 25 July anchor.  No community-death share, unsafe-burial coverage, or death-list comparison is supplied. | Higher central death completeness than cases, but a material low-R tail remains for uncaptured community/unsafe-burial deaths. | `R_deaths ~ Beta(7,2)`: central completeness about 0.80 and 5th-percentile 0.529. |

The median relative completeness is `0.714 / 0.799 = 0.893`; as a diagnostic,
the reported crude CFR adjusted only for this relative completeness is
`43.9% * 0.893 = 39.2%`, inside the historical 30--50% benchmark.  Median
implied permanent totals (context only) are `3,200 / 0.714 = 4,481` cases and
`1,405 / 0.799 = 1,758` deaths.

### Uganda — anchor 2026-07-21

The final dashboard snapshot records 20 confirmed cases, two deaths, 18
recoveries, zero current admissions, 15 imported cases, five local cases,
2,482 people tested, and zero active contacts.  Contact follow-up is
`821 / 831 = 0.988` (98.8%) and alerts verified is `594 / 604 = 0.983`
(98.3%).  Reported outcomes reconcile exactly: `2 + 18 = 20`; crude reported
CFR is `2 / 20 = 10%`.

| Metric | Signal and arithmetic | Direction / rough implication for R | Combination |
|---|---|---|---|
| Cases | High completion/verification (98.8% contacts; 98.3% alerts), 2,482 tested, no active contacts or admissions, and five observed local cases. | Strongly supports high case capture after the recorded chain resolved; the 20-case denominator cannot rule out a small unlinked/mild chain. | `R_cases ~ Beta(12,2)`: median 0.874; 5th percentile 0.684 keeps small-outbreak uncertainty. |
| Cases | No laboratory backlog, care-seeking/distrust/abscondment measure, community-event sensitivity, or count-harmonization audit is available. | No defensible numeric penalty beyond the lower tail. | The upper tail remains below 1 rather than asserting perfect capture. |
| Deaths | Exact outcome reconciliation, zero current admissions/contacts, and a surveillance system that verified 594 alerts. | Fatal-event notification is likely more complete than case notification; an unlinked community death remains possible with only two reported deaths. | `R_deaths ~ Beta(20,2)`: median 0.921, 5th percentile 0.793, and never perfect completeness. |

The 10% observed CFR is below the 30--50% historical benchmark, but only two
deaths are observed and the cohort is mostly imported with all reported
outcomes resolved.  Treating the benchmark as a death multiplier would
contradict the 18 observed recoveries, so it is non-identifying rather than
evidence for a large death undercount.  Median implied permanent totals
(context only) are `20 / 0.874 = 22.9` cases and `2 / 0.921 = 2.17` deaths.

## Quantiles, output, and self-check

For reproducibility, integer-parameter beta CDFs were evaluated as the
equivalent binomial-tail polynomial and inverted by bisection.  Unrounded
reporting-rate percentiles were:

| Country, metric | Beta(a,b) | p05 | p25 | p50 | p75 | p95 |
|---|---:|---:|---:|---:|---:|---:|
| DRC, cases | (7,3) | 0.450358 | 0.609459 | 0.713763 | 0.804493 | 0.902253 |
| DRC, deaths | (7,2) | 0.529321 | 0.697300 | 0.798869 | 0.879371 | 0.953611 |
| Uganda, cases | (12,2) | 0.683660 | 0.805946 | 0.874209 | 0.925905 | 0.971947 |
| Uganda, deaths | (20,2) | 0.793275 | 0.876847 | 0.921356 | 0.954173 | 0.982809 |

Output is `forecasts/underreporting/2026-07-28_full.csv`.  It has the required
header and 12 rows: six per country (three quantities for each of cases and
deaths), no horizon columns, rates to three decimals and factors to two.  On
every unrounded row, `0 < R <= 1`, `0 <= 1-R < 1`, and `1/R >= 1`; every
interval obeys `lo90 <= lo50 <= median <= hi50 <= hi90`.  Cross-quantity
coherence was checked before rounding by calculating `1-R` and `1/R` on the
same quantile draws with reversed tail order.  Apparent tiny departures after
publication are only the requested independent rounding (three decimals for
rates, two for factors).

The dominant uncertainty is permanent ascertainment, especially the DRC
community/severe-case funnel; it is not late-reporting backfill.  The missing
qualitative measures prevent a more data-determined split of community deaths,
unsafe burials, laboratory delay, access barriers, and reconciliation error.
