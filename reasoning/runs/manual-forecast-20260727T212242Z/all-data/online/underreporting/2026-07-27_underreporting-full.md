# Present-state ascertainment nowcast — 27 July 2026

## Scope and anchors

This is a nowcast of **permanent under-ascertainment**—infections or deaths that
will never enter the confirmed tally—not a projection of incidence, a four-week
forecast, or an allowance for reports that are merely late. `forecast_date` is
2026-07-27. Country-specific anchors are necessary because the latest reliable
national series have different as-of dates.

| Country | anchor_date | reported confirmed cases | reported confirmed deaths | source |
|---|---:|---:|---:|---|
| DRC | 2026-07-25 | 3,200 | 1,405 | `data/processed/DRC_numerical_data_daily.csv`; metadata identifies INSP as primary national source |
| Uganda | 2026-07-21 | 20 | 2 | `data/processed/uganda/numerical_data_uganda_numerical_values.csv`; dashboard metadata |

Both DRC and Uganda are in scope as specified. DRC has active reported
transmission through 25 July. Uganda is still in its 42-day end-of-outbreak
countdown: its last confirmed case was 21 June and its last patient was
discharged on 16 July. It is not excluded as a single recovered medevac-only
event: the Uganda tally has 15 imported and five local linked cases. See
`data/spread-summaries/spread_summary.json`.

## Method

For each country and metric I elicited one distribution for reporting probability
`p = reported / true`. The listed values are its 5th, 25th, 50th, 75th, and 95th
percentiles; a piecewise-linear quantile function between those points defines a
coherent continuous distribution bounded inside (0,1). I then transformed this
same distribution exactly: `underreporting_rate = 1-p` and
`underreporting_factor = 1/p`. Thus their quoted tail bounds reverse the
reporting-probability tails.

I did not apply capture--recapture because the repository has no two independent,
record-linked case lists; alerts, testing, burial, and contact lists are plainly
dependent. CFR deconvolution is a cross-check only, consistent with Atkins et
al., [Under-reporting and case fatality estimates for emerging epidemics](https://pmc.ncbi.nlm.nih.gov/articles/PMC4707560/), which cautions that outbreak CFRs are affected by delay and different case/death ascertainment. Community-death evidence is relevant because non-hospitalized Ebola cases are more likely to go unreported and reporting varies in time and place (Dalziel et al., [2018](https://pubmed.ncbi.nlm.nih.gov/29357363/)).

Applied benchmark: BDBV CFR **32.8%**, the species result from the 42-outbreak
meta-analysis of Izudi & Bajunirwe (2024), as summarized by [HHS ASPR
TRACIE](https://asprtracie.hhs.gov/technical-resources/resource/13555/case-fatality-rate-for-ebola-disease-1976-2022-a-meta-analysis-of-global-data). It is a plausibility range rather than an assumed 2026 IFR: `data/web_research/flexible_summary.json` records WHO's historical reported BDBV CFRs of 30% (Uganda 2007) and 50% (DRC 2012).

Pending suspected cases and 12,010 DRC cases under investigation are deliberately
not added to the permanent-undercount numerator: they can be negative or may be
reported later. This output therefore excludes late-reporting backfill.

## DRC: evidence, arithmetic, and distribution

At the 25 July anchor, naïve confirmed CFR is `1,405 / 3,200 = 43.9%`; the
resolved confirmed CFR is `1,405 / (1,405 + 571) = 71.1%`, so neither alone is
an estimate of final infection severity.

| Metric | signal from repository | implication in combination |
|---|---|---|
| Cases | WHO-reported true scale could be 2--4 times official figures (`data/web_research/other_findings_summary.json`) | dominant quantitative signal; central case reporting 0.38 |
| Cases | only 32.4% of confirmed infections found through contact follow-up; 25 July follow-up was 75.6% Ituri, 83.7% North Kivu, 64.8% Haut-Uélé, 90.9% Tshopo (`data/context-summaries/context_summary.json`) | lowers case reporting and widens its lower tail |
| Cases | delayed results, weak integration, insufficient local diagnostics; earlier North Kivu backlog was cleared by 5 July (context summary) | supports missed/never-sampled cases, but does not count pending samples as permanent misses |
| Cases | distrust/delayed care, refusal or flight from isolation, insecurity restricting investigation, and mobility (context and `data/web_research/acceptance_summary.json`) | lower reporting with geographic heterogeneity |
| Deaths | 59.4% of deaths 24 June--19 July and 65.4% 13--19 July were outside designated treatment centres (context summary) | deaths materially missed, but severe events are more visible than mild infection |
| Deaths | post-mortem/safe-burial resistance, attacks on burial teams, and temporary burial-service paralysis (context and acceptance summaries) | central death reporting 0.50 and a broad lower tail |
| Both | provisional data, harmonization, access and insecurity (`context_summary.json`) | uncertainty, not a single nationwide fixed multiplier |

The combined reporting quantiles `[p05,p25,p50,p75,p95]` are cases
`[0.22,0.29,0.38,0.47,0.58]` and deaths `[0.35,0.43,0.50,0.60,0.72]`.
The paired median CFR check is
`CFR_true = CFR_reported * p_case / p_death = 0.439 * 0.38 / 0.50 = 0.334`,
close to the 32.8% BDBV benchmark. It explains why a high reported CFR can
coexist with many missed infections: deaths have a higher reporting probability
than less severe cases although about half may still remain unconfirmed.

For context, the median implied totals are `3,200 / 0.38 = 8,421` cases and
`1,405 / 0.50 = 2,810` deaths. These are model expectations, not forecast or
replacement official counts.

## Uganda: evidence, arithmetic, and distribution

| Metric | signal from repository | implication in combination |
|---|---|---|
| Cases | 821/831 listed contacts completed 21-day follow-up (98.8%), zero active contacts, 604 alerts verified and 2,482 persons tested at 21 July (`data/processed/uganda/numerical_data_uganda_numerical_values.csv`) | strong high-ascertainment signal; central case reporting 0.88 |
| Cases | last confirmed case 21 June, no admissions, 18 recoveries, silent but still-open countdown (`uganda` processed data and spread summary) | supports high reporting while retaining a mild/imported-case tail |
| Cases | continuing DRC mobility and informal crossings (`context_summary.json`) | rules out perfect ascertainment |
| Deaths | no repository signal of uninvestigated community deaths or burial resistance in Uganda; rapid established response (`data/web_research/effectiveness_summary.json`) | death reporting higher than case reporting; central 0.94 |
| Both | 20 cases and two deaths; reported CFR `2/20 = 10%` | too small and care-dependent to deconvolve against BDBV CFR; widens rather than re-centres the distribution |

The combined reporting quantiles are cases `[0.68,0.80,0.88,0.93,0.97]` and
deaths `[0.82,0.90,0.94,0.97,0.99]`. Median implied totals are
`20 / 0.88 = 22.7` cases and `2 / 0.94 = 2.13` deaths; non-integers are expected
values, not fractional events.

## Output checks

`forecasts/underreporting/2026-07-27_full.csv` contains 12 data rows: six per
country. It has the exact requested header and no horizon columns. All reporting
rates are in `(0,1]`, all underreporting rates in `[0,1)`, and all factors are at
least one. Every group passes `lo90 <= lo50 <= median <= hi50 <= hi90`; direct
unrounded transformations were used before rounding to three decimals for rates
and two for factors, so cross-quantity differences are rounding only.
