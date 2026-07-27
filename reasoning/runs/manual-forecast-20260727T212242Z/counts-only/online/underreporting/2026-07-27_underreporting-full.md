# 2026-07-27 Bundibugyo Ebola underreporting nowcast (Full, counts-only)

## Scope and anchor

This is a present-state estimate of permanent non-ascertainment, issued on
2026-07-27.  It is not a projection and does not add temporary notification
delay/backfill to the permanent undercount.

Included countries are DRC and Uganda: the task specification identifies both
as countries with active/ongoing reported transmission.  No other country is
included; an imported, recovered medevac-only case would not meet that rule.

The anchor is country-specific because the two official national feeds have
different latest reliable dates:

| Country | Anchor | reported confirmed cases | reported deaths | Data source |
|---|---:|---:|---:|---|
| DRC | 2026-07-25 | 3,200 | 1,405 | `data/processed/DRC_numerical_data_daily.csv`, final row; provenance and INRB source URL in `DRC_numerical_data_daily_metadata.json` |
| Uganda | 2026-07-21 | 20 | 2 | `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, final row; dashboard provenance in `uganda/numerical_data_uganda_metadata.json` |

The DRC feed reports INRB cumulative **confirmed** cases and deaths (and its
metadata records both series as latest on 25 July).  The Uganda metadata calls
its source a dashboard as of 21 July.  I did not use any online contemporary
outbreak total, qualitative report, or news count.  The requested
`data/{context,spread,npi,pharma}-summaries/`, `data/web_research/`, and a
prior `reasoning/*_underreporting-full.md` were absent in this isolated
counts-only workspace.

## Method and external benchmark

The estimand is a country- and metric-specific reporting rate `R = reported /
true`.  I specified one bounded beta distribution for each `R`; the CSV is its
5th, 25th, 50th, 75th and 95th percentiles.  This is a signal-weighted
elicitation, not a claim that the underlying cases are beta-distributed.
It is appropriate here because there is only one observed reporting stream per
country/metric: no independent list exists for a capture-recapture estimator,
and the files lack onset-to-death/linkage data for a fitted delay model.

For the CFR diagnostic, I used the historical Bundibugyo-virus CFR range
30% (Uganda, 2007) to 50% (DRC, 2012) reported by WHO in its disease-outbreak
news [DON606](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON606).
It is an uncertain benchmark, not a fixed biological constant.  The
delay/ascertainment safeguard follows L. Ghani et al.,
["Under-reporting and case fatality estimates for emerging epidemics"](https://www.bmj.com/content/350/bmj.h1115): a crude deaths/cases ratio during an epidemic is biased by outcome delay and by differential reporting of cases and deaths.  Consequently, I use it to check the *relative* case/death reporting choices, never to divide deaths by a fixed CFR.  WHO's
[safe and dignified burial guidance](https://www.who.int/publications/i/item/WHO-EVD-Guidance-Burials-14.2)
supports the direction of the death-ascertainment mechanism (unreported deaths
and unsafe burials can evade surveillance), but the repository contains no
current community-death share or safe-burial coverage with which to quantify it.

For every distribution, the published quantities are exact monotone transforms:
`underreporting_rate = 1 - R` and `underreporting_factor = 1/R`.  Thus an upper
reporting-rate quantile becomes a lower underreporting/factor quantile.

## Country and metric evidence, arithmetic, and combination

### DRC (anchor 2026-07-25)

The final row has 3,200 confirmed cases, 1,405 deaths, 571 recoveries, 340
current suspected cases, 773 suspected people in isolation, and 12,010
suspected cases under investigation.  Arithmetic: crude reported CFR =
1,405/3,200 = **43.9%**; the resolved-outcome ratio is
1,405/(1,405 + 571) = **71.1%**, with 1,224 reported confirmed cases not yet
in either outcome.  The latter is expressly not an estimate of final CFR.

* **Cases — downward pressure on R.** Confirmed-only counting excludes any
  infections that never receive confirmation.  The 12,010 under-investigation
  workload and 773 in isolation are a strong signal of a wide unresolved
  surveillance funnel, but cannot be added as Ebola cases; 340 is the only
  current suspected-case count and the feed provides no disposition/linkage.
  The high crude CFR relative to the 30–50% historical benchmark is compatible
  with preferential detection of severe/fatal cases, while its placement inside
  that broad range prevents a large CFR-only correction.  I combine these
  signals into **R_cases ~ Beta(7,3)**: median 0.714, 90% 0.450–0.902.
* **Deaths — higher R, but a nontrivial low tail.** Fatal events are more
  visible than mild infections, so their central reporting rate is set higher.
  However, the latest DRC `national_cumulative_suspected_deaths` field is
  missing (the last populated value is older), so community-death capture
  cannot be measured from the current anchor.  I retain a broad low tail for
  unobserved community deaths/unsafe burials rather than assume complete death
  notification: **R_deaths ~ Beta(7,2)**, median 0.799, 90% 0.529–0.954.

The median relative reporting is 0.714/0.799 = 0.893.  Applied only as a
sanity check, it maps the reported crude CFR to 43.9% × 0.893 = **39.2%**,
inside the 30–50% Bundibugyo benchmark.  Median implied permanent corrected
totals (context only, not forecast output) are 3,200/0.714 ≈ **4,481 cases**
and 1,405/0.799 ≈ **1,758 deaths**.

### Uganda (anchor 2026-07-21)

The final dashboard snapshot has 20 confirmed cases, 2 deaths, 18 recoveries,
0 current admissions, 15 imported cases and 5 local cases.  Its recorded
surveillance completion is 821/831 = **98.8%** contacts completing 21-day
follow-up and 594/604 = **98.3%** alerts verified; it also records 2,482 people
tested and zero active contacts.  These are direct signals for high case and
death capture, particularly after the recorded chain has resolved.

* **Cases — high R with small-number uncertainty.** The 20-case denominator,
  five local cases, and completed follow-up support high ascertainment, but do
  not prove no mild unlinked infection.  I combine this as **R_cases ~
  Beta(12,2)**: median 0.874, 90% 0.684–0.972.
* **Deaths — still higher R.** Reported outcomes exactly reconcile
  (2 deaths + 18 recoveries = 20 cases), and no current admission/contact is
  recorded.  Death notification can still miss an unlinked community death, so
  the upper reporting tail is below one and the lower tail remains material:
  **R_deaths ~ Beta(20,2)**, median 0.921, 90% 0.793–0.983.

The crude reported CFR is 2/20 = **10%**.  It is far below the historical
Bundibugyo 30–50% range, but is based on two deaths, a mostly imported case mix
and fully resolved reported outcomes; applying the historical CFR as a death
multiplier would conflict with the observed 18 recoveries.  It is therefore a
non-identifying diagnostic here, not evidence for a large unobserved-death
correction.  Median implied permanent corrected totals are 20/0.874 ≈
**22.9 cases** and 2/0.921 ≈ **2.17 deaths**.

## Signals unavailable and uncertainty

No frozen qualitative summary supplies an actual community-death share, unsafe
burial rate, laboratory turnaround/backlog, abscondment count, care-seeking
survey, insecurity/M23 access metric, or count-harmonization audit.  I make no
numeric claim about any of them.  Their absence is why the DRC distribution is
wide and why its death low tail is retained, rather than falsely treating
reported deaths as complete.  Recent changes in reported cumulative counts are
not used as a permanent-undercount factor: they can represent legitimate
notification delay/backfill, which is outside this nowcast's estimand.

## Reproducibility and checks

For integer beta parameters I evaluated the beta CDF exactly as a binomial-tail
polynomial and inverted it by bisection.  The unrounded reporting-rate
percentiles were:

| Country, metric | Beta(a,b) | p05 | p25 | p50 | p75 | p95 |
|---|---:|---:|---:|---:|---:|---:|
| DRC, cases | (7,3) | 0.450358 | 0.609459 | 0.713763 | 0.804493 | 0.902253 |
| DRC, deaths | (7,2) | 0.529321 | 0.697300 | 0.798869 | 0.879371 | 0.953611 |
| Uganda, cases | (12,2) | 0.683660 | 0.805946 | 0.874209 | 0.925905 | 0.971947 |
| Uganda, deaths | (20,2) | 0.793275 | 0.876847 | 0.921356 | 0.954173 | 0.982809 |

The CSV has the required header and six rows per country.  All reporting rates
are in (0,1], all underreporting rates are in [0,1), and all factors are at
least one.  For each country/metric, transformed unrounded quantiles satisfy
`U=1-R` and `F=1/R`; inverse quantile ordering is used for U and F.  The
published values are rounded to three decimals (rates) or two decimals
(factors), so the identities hold within the requested rounding precision.
