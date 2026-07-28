# Permanent-underreporting nowcast — 28 July 2026

## Scope, dates, and source discipline

This is a **present-state** estimate of permanent non-ascertainment: the part
of the true case/death total that will never enter the reported *confirmed*
total.  It is not a projection of incidence, transmission, spillover, or
late-reporting/backfill after the anchor.  `forecast_date` is 2026-07-28,
the run's UTC date; the country-specific `anchor_date` is the latest reliable
national count in the frozen repository.

| Country | anchor_date | confirmed cases | confirmed deaths | count source |
|---|---:|---:|---:|---|
| DRC | 2026-07-25 | 3,200 | 1,405 | `data/processed/DRC_numerical_data_daily.csv` (row dated 2026-07-25); provenance/INSP indicator metadata in `data/processed/DRC_numerical_data_daily_metadata.json` |
| Uganda | 2026-07-21 | 20 | 2 | `data/processed/uganda/numerical_data_uganda_numerical_values.csv` (row dated 2026-07-21); dashboard provenance in `data/processed/uganda/numerical_data_uganda_metadata.json` |

DRC and Uganda are included because the run contract identifies active/ongoing
reported transmission in both. Uganda is not a medevac-only inclusion: its
anchored dashboard row records 15 imported **and 5 local** cases. No other
country has an ongoing-transmission count series in the supplied data. A
single imported/recovered medevac-only country would be excluded; the 15
imported Ugandan cases do not make their countries of origin additional
affected countries.

I read the newest processed series, NPI and pharmaceutical summaries, and
the prior `reasoning/2026-07-27_underreporting-full.md`. The latter was treated
only as an uncertainty check, not as a source or a set of copied parameters.
`data/context-summaries`, `data/spread-summaries`, and `data/web_research` are
absent in this frozen workspace, so no missing current-outbreak figures were
reconstructed from the internet. External sources below supply only method and
historical-CFR calibration, never 2026 counts.

## Model and transformations

For each country and metric, let `R = reported / true`. I elicited a single
distribution for `R`, conditional on the surveillance signals below, and used
a logit-normal working distribution:

`logit(R) ~ Normal(mu, sigma^2)`.

The median and lower 5th-percentile reporting rate were chosen after
triangulating the signals; `mu = logit(median)` and
`sigma = [logit(median)-logit(p05)]/1.644854`. The remaining quantiles were
calculated from that fitted distribution, rather than separately elicited.
This makes the transformation exact before display rounding:

`U = 1 - R` and `F = 1/R`.

Their 5th/25th/50th/75th/95th percentiles use the reversed R percentile
(`q_p(U)=1-q_(1-p)(R)`, `q_p(F)=1/q_(1-p)(R)`). This is a
CFR-deconvolution-informed sensitivity nowcast, not capture--recapture:
there are no linkable, independent notification/laboratory/community lists in
the repository. Capture--recapture requires such lists and can be biased by
the positive dependence expected between notification, laboratory, and
hospital registers ([van Hest et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2870770/)).

The CFR identity used only as a relative-ascertainment check is

`D_r/C_r = p * (R_death/R_case)`, so `R_case/R_death = p/(D_r/C_r)`.

Same-date cumulative CFR is not an individual outcome CFR: unresolved cases
and unequal reporting/outcome delays bias it. This is why it is a soft check
rather than an inversion to a count estimate, consistent with the delay and
under-reporting cautions in [Lipsitch et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4707560/).

The applied historical, species-relevant benchmark is the 2007 Bundibugyo
outbreak's 39 deaths among 116 confirmed/probable cases, `39/116 = 0.336`,
reported by [Towner et al., *Emerging Infectious Diseases*](https://wwwnc.cdc.gov/eid/article/16/7/10-0025_article).
It is a comparator, not a claim that current clinical CFR must equal 33.6%:
case definitions, care, and selection differ. Published reconstructions of
that outbreak vary (including 24.8%, 32.1%, and 33.6%), which supports broad
uncertainty ([Neglected filoviruses review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4931228/)). The WHO all-Ebola 25--90% historical range is deliberately
not substituted for the species-specific comparator ([WHO fact sheet](https://www.who.int/news-room/fact-sheets/detail/ebola-disease)).

| country / metric | elicited median R | elicited p05 R | mu | sigma | calculated R p05, p25, p50, p75, p95 |
|---|---:|---:|---:|---:|---|
| DRC cases | 0.600 | 0.350 | 0.405465 | 0.622854 | 0.350000, 0.496339, 0.600000, 0.695418, 0.806897 |
| DRC deaths | 0.800 | 0.550 | 1.386294 | 0.720808 | 0.550000, 0.710973, 0.800000, 0.866744, 0.929032 |
| Uganda cases | 0.900 | 0.700 | 2.197225 | 0.820697 | 0.700000, 0.838034, 0.900000, 0.939957, 0.972000 |
| Uganda deaths | 0.700 | 0.350 | 0.847298 | 0.891470 | 0.350000, 0.561194, 0.700000, 0.809781, 0.910000 |

## Country-by-metric evidence and calibration

### DRC — cases

* **CFR signal (downward R_case):** observed reported CFR is
  `1,405 / 3,200 = 0.4391`. Applying the historical BVD comparator solely to
  the relative-reporting identity gives `R_case/R_death = 0.336/0.4391 =
  0.765`. The selected median ratio is `0.600/0.800 = 0.750`, close to this
  check. There are 1,224 cases without a recorded recovered/dead outcome
  (`3,200 - 571 - 1,405`), so `1,405/(1,405+571)=0.711` is not used as an
  outcome-CFR estimate.
* **Unresolved investigation and access (downward R_case, wider lower tail):**
  the anchor records 340 cumulative suspected cases, 773 suspected cases in
  isolation, and 12,010 entries called suspected cases under investigation.
  Their uniqueness and eventual diagnostic disposition are unknown, so they
  are not added to true cases. They nevertheless show a large unresolved
  detection pipeline. Field deployment in Nizi and Bambu was suspended for
  insecurity (`data/npi-summaries/npi_summary.json`), plausibly leaving cases
  outside detection.
* **Countervailing ascertainment (upward R_case):** the same summary documents
  active case finding, retrospective case/community-death reviews, contact
  follow-up, cross-border/community surveillance, and 16 diagnostic
  laboratories/testing units in Ituri and North Kivu by 19 July. These make a
  very low median reporting rate less plausible.
* **Reporting instability (width only):** confirmed counts rose from 2,536 to
  2,905 (`+14.55%`) and deaths from 1,033 to 1,269 (`+22.85%`) between 21 and
  22 July. This is treated as cadence/reconciliation uncertainty, **not** as
  permanent missed cases/deaths.

Together these select case `R` median 0.600 and p05 0.350: material permanent
case loss is plausible, but active laboratory and field surveillance rule out
a central estimate of very poor capture. The median implied total is
`3,200/0.600 = 5,333` cases (context only).

### DRC — deaths

* **Fatal-event surveillance (upward R_death):** mortality surveillance,
  retrospective community-death review, and safe-and-dignified-burial (SDB)
  teams are documented nationally; an integrated Bunia centre dispatches both
  ambulances and SDB teams. Fatal cases are therefore more visible than mild
  community cases.
* **Residual missing deaths (downward R_death/wider tail):** insecurity
  suspended field deployment in Nizi and Bambu, and the reconciliation signal
  applies to death reporting as well. The repository has no numeric
  community-death share, unsafe-burial count, death-swabbing completeness, or
  laboratory turnaround/backlog; I do not invent any of these. Their absence
  leaves a substantial p05, rather than asserting near-perfect capture.
* **CFR consistency:** `R_case/R_death = 0.750` gives an expected reported CFR
  `0.336*(0.800/0.600)=0.448`, close to the observed 0.4391; this is only a
  consistency check, not evidence that all deaths were found.

These countervailing signals select death `R` median 0.800 and p05 0.550,
higher than case reporting because deaths trigger mortality and burial
systems. The median implied total is `1,405/0.800 = 1,756` deaths.

### Uganda — cases

* **Contact and alert performance (upward R_case):** the anchor dashboard
  records 831 contacts ever listed and 821 completing 21-day follow-up:
  `821/831 = 0.9880`; 594 of 604 alerts were verified:
  `594/604 = 0.9834`; and 2,482 people were tested. The NPI summary documents
  digital tracing, mandatory high-risk-contact follow-up, and strengthened
  screening at official and unofficial crossings.
* **Residual blind spot (downward R_case):** these denominators describe known
  contacts/alerts, not unlinked mild infections or movement through porous
  routes. The dashboard has 15 imported plus 5 local cases, so local
  transmission is real rather than a medevac artefact. This retains a 0.700
  lower reporting tail despite very strong known-contact follow-up.

The combination selects case `R` median 0.900 and p05 0.700; median implied
total is `20/0.900 = 22.2` cases. The 0.972 upper quantile deliberately stays
below perfect ascertainment.

### Uganda — deaths

* **Observed CFR and sparse numerator (downward R_death, very wide):** reported
  CFR is `2/20 = 0.100`. A literal historical-BVD inversion would require
  `R_death/R_case = 0.100/0.336 = 0.298`, but this would be unjustified with
  only two deaths, imported-case selection, 18 recorded recoveries, and
  potentially better care. It is therefore directionally informative (death
  capture could be lower relative to case capture) but not imposed.
* **Death-surveillance counterweight (upward R_death):** Uganda enhanced
  nationwide swabbing/reporting of non-trauma deaths, especially in border
  districts and Kampala, and had intensive contact follow-up. It has no
  supplied community-death share, unsafe-burial count, death-test completeness,
  or laboratory backlog, so the evidence cannot support a narrow interval.

The compromise is death `R` median 0.700 and p05 0.350. It is lower and much
less certain than Uganda case reporting, driven by the two-death denominator,
not a claim that the death-surveillance programme is weak. Median implied total
is `2/0.700 = 2.86` deaths.

## Output checks

`forecasts/underreporting/2026-07-28_full.csv` has the required header and 12
rows: six per country, with no horizon columns. Rates have three decimals and
factors two.

* Every unrounded `R` is in `(0,1]`, `U` in `[0,1)`, and `F >= 1`.
* For every country/metric and percentile, `U=1-R` and `F=1/R` before rounding;
  CSV bounds use the requisite reversed percentile under the decreasing
  transforms. Two-decimal factors and three-decimal rates agree within display
  rounding.
* Every row is ordered `lo90 <= lo50 <= median <= hi50 <= hi90`.
* Cases and deaths differ within country for the separately documented
  mechanisms above; DRC and Uganda differ for access versus contact-surveillance
  evidence. No reported figure depends on an untraceable current-outbreak web
  source.

The principal uncertainty is ascertainment outside surveillance, not cases
infected before the anchor that may be reported later. That distinction is why
this is a permanent-undercount nowcast rather than a four-week forecast.
