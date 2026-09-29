# Present-state underreporting nowcast — 29 September 2026

## Scope and timing

This is a present-state nowcast of **permanent non-ascertainment** in the
Democratic Republic of the Congo (DRC): among true Bundibugyo Ebola cases with
onset, and true deaths with date of death, on or before the anchor date, the
fraction that will never be reported as confirmed. It is not a forecast of
future counts. Reports that will eventually enter the series but are currently
pending are reporting delay and are deliberately excluded.

* Forecast date: **2026-09-29**.
* Frozen information cutoff: **2026-09-29T08:48:40Z**.
* Anchor date: **2026-09-26**.
* Anchor: **8,067 cumulative confirmed cases and 3,901 cumulative confirmed
  deaths**.

The anchor rule was applied in code to
`data/processed/DRC_numerical_data_daily.csv`: 26 September is the latest date
on or before the cutoff with a reported cumulative case or death value, and
both metric-specific latest values are on that date. The associated
`data/processed/DRC_numerical_data_daily_metadata.json` identifies 8,067 and
3,901 as the latest values. No web source was used for the current-outbreak
case or death counts.

## Repository evidence reviewed

The newest available processed series, prior, and qualitative compilations were
reviewed:

* `data/processed/DRC_numerical_data_daily.csv` and its metadata;
* `data/context-summaries/context_summary.json`, containing records published
  through 27 September and observations through 26 September;
* `data/spread-summaries/spread_summary.json` and
  `run_output_2026-09-28.json`, updated from reports published through 27
  September;
* `data/npi-summaries/npi_summary.json`, with interventions reported through
  27 September;
* `data/pharma-summaries/pharma_summary.json` and
  `run_output_2026-09-28.json`, updated through reports published on 27
  September; these contained no direct ascertainment-rate measurement and were
  not used quantitatively; and
* the prior `reasoning/2026-09-22_underreporting-full.md` and mounted
  `prior_forecasts/underreporting/2026-09-22_full.csv`.

The spread file added geographical context but no independent capture
denominator. The NPI file supplied useful counterevidence that surveillance and
burial response remained active. Pharmaceutical entries did not identify case
or death ascertainment and therefore did not alter the distribution.

## External population-level benchmarks

Only high-level epidemiological findings were used:

1. WHO reported historical CFRs of **30%** in the 2007 Uganda Bundibugyo
   outbreak and **50%** in the 2012 DRC Bundibugyo outbreak. This is a broad
   plausibility range, not an assumed CFR for the current outbreak. Source:
   [WHO Disease Outbreak News, 10 September 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON617).
2. A two-source capture-recapture analysis in Montserrado found 301 unique
   observed cases (227 in one source plus 99 in the other, with 25 overlapping)
   against an estimated total of 876, an observed-union reporting fraction of
   `301 / 876 = 0.344`; the authors described the burden as at least threefold
   the reported count. That early West African setting is an uncertainty
   benchmark, not a direct prior for DRC in 2026. Source: [Gignoux et al.,
   *Emerging Infectious Diseases*, December 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4672419/).
3. A retrospective Sierra Leone analysis emphasized that non-hospitalized
   cases were less likely to be reported, that ascertainment varied materially
   across place and time, and summarized prior Ebola reporting-rate estimates
   ranging from **0.33 to 0.83**. The wide range supports broad rather than
   overconfident intervals. Source: [Dalziel et al., *PLOS Neglected Tropical
   Diseases*, 22 January 2018](https://pubmed.ncbi.nlm.nih.gov/29357363/).
4. A post-outbreak DRC contact serosurvey found 33 of 180 contacts with evidence
   of prior infection, including unrecognized symptomatic and asymptomatic
   infections. Because it concerned a different Ebola species, a small 2017
   outbreak, and infections rather than this target's current symptomatic-case
   denominator, it is used only as qualitative evidence for a lower-tail risk
   of missed mild illness—not as a numeric multiplier. Source: [Mbaya et al.,
   *Open Forum Infectious Diseases*, 7 July 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13371754/).

All four web sources were published before the frozen issue time. No clinical,
laboratory-protocol, or other implementation details from them were used.

## Anchor arithmetic and the CFR constraint

The crude confirmed-count CFR at the anchor is

`3,901 / 8,067 = 0.483576` (**48.4%**).

It was similarly 48.3% on 12 September (`3,475 / 7,200 = 0.482639`). From 12 to
26 September the series added `8,067 - 7,200 = 867` cases and
`3,901 - 3,475 = 426` deaths. Thus recent unresolved cohorts are material even
though the aggregate crude CFR was stable. The series also shows 2,070
cumulative recoveries at the anchor, leaving
`8,067 - 3,901 - 2,070 = 2,096` confirmed cases without a recorded death or
recovery in these three cumulative fields. Recovery completeness and event-date
linkage are not supplied, so this is evidence of outcome censoring/recording
uncertainty, not an estimate of future deaths.

If `r_c` and `r_d` are the permanent reporting rates for cases and deaths, the
implied corrected CFR is

`(3,901 / r_d) / (8,067 / r_c) = 0.483576 × (r_c / r_d)`.

The historical 30–50% range alone would permit
`r_c / r_d = 0.30/0.483576` to `0.50/0.483576`, or **0.620–1.034**. It is only a
constraint on the relative corrections. I did not invert the crude CFR into a
case reporting rate, because deaths among recent confirmed cases have not all
occurred or been reported and the current true CFR is unknown. At the chosen
medians below, the corrected CFR is 38.5%, comfortably within the broad
historical range.

## Ascertainment signals

### Cases

* **Incomplete contact listing and follow-up — strong downward pressure.** The
  national context record reports about eight contacts listed per confirmed
  case versus 40–60 expected. From the rounded counts that is only
  `8/60 = 13.3%` to `8/40 = 20.0%`; the source's own estimate is 12–18% actual
  tracing coverage. Follow-up among people who did make the lists was 84.5% on
  21 September, while the 14–20 September weekly average was 85.8%, below the
  95% target. The high conditional follow-up percentage therefore cannot be
  read as high coverage of all potentially exposed people.
* **Community alert gaps — moderate-to-strong downward pressure.** In North
  Kivu, community actors reported only 50.4%, 47.6%, and 42.0% of expected
  suspect-case and death alerts on 22, 23, and 24 September. Bas-Uele had weak
  community-alert reporting and impassable-road/communication constraints; on
  16 September only 16 of 41 priority control/entry sites were active. These
  percentages are not case-reporting rates, but their roughly 40–50% scale is
  consistent with substantial detection loss outside known chains.
* **Data entry and geographic access — downward pressure and extra
  heterogeneity.** Ituri continued to report low entry of control-site alerts
  and inadequate surveillance-team mobility on 25–26 September. Haut-Uele sent
  no control-site report for 23 September. In North Kivu, response delays at
  control sites persisted through 26 September, and security threats culminated
  in a fatal attack on a screening provider. Transfer refusals also continued
  in several locations. These signals widen the lower tail because they are
  spatially concentrated rather than national capture fractions.
* **Counterevidence — upward pressure.** Surveillance was not uniformly weak:
  Tshopo control-site reporting recovered from 44.4% on 21 September to 100%
  (18/18 reports) on 24 September, and Sud Ubangi followed 87 of 98 listed
  contacts (88.8%) on 26 September. The large cumulative confirmed series also
  shows that the system captures many events. These observations rule against
  treating the lowest historical ascertainment estimates as the center.
* **Suspected cases never tested — not quantitatively assessable.** The
  processed series' national cumulative suspected-case and suspected-death
  fields stop on 4 August and 11 July, respectively, and the repository supplies
  no current national denominator of suspected living cases that will never be
  tested. This signal therefore affects uncertainty but contributes no numeric
  adjustment. Pending investigation or later confirmation belongs to the
  separate late-reporting task.

Net interpretation: cases are often found outside complete contact and alert
networks, and mild or access-constrained illness is less visible than death. A
reporting-rate center in the low 0.4s is consistent with the current alert
signals and the lower half of the 0.33–0.83 historical literature range, while
the functioning parts of the response support substantial probability above
0.5.

### Deaths

* **Community-death share — strong downward pressure.** Among confirmed deaths,
  61.3% occurred in the community during 14–20 September, down from 68.0% the
  prior week but still close to two-thirds. This is a share among deaths already
  confirmed, not the fraction missed; it signals late detection and a large
  death-ascertainment burden outside formal care.
* **Direct missed-death evidence — strong downward pressure.** In Ituri, 13
  bodies linked to death alerts could not be tested on 20 September. On 22
  September, **18.3% of bodies associated with burial alerts were not tested**.
  Additional alerted/intercepted bodies went untested on 23, 24, and 26
  September because of resource, refusal, or security barriers. The 18.3% is
  conditional on a burial alert and comes from one province, so it cannot be
  subtracted mechanically from a national reporting rate; unalerted deaths are
  absent from its denominator.
* **Burial resistance and insecurity — downward pressure.** A burial in Katwa
  was prevented by community resistance on 26 September, and insecurity
  constrained burial access elsewhere. These are plausible pathways to
  permanent loss if a death never enters confirmed totals.
* **Visibility and active burial operations — upward pressure relative to
  cases.** Deaths are more likely than nonfatal mild illness to generate an
  alert or retrospective investigation. North Kivu reported 51 completed burial
  interventions on 25 September and 35 on 26 September. Deferred burial alerts
  are treated as delay, not permanent underreporting. This active capture
  mechanism supports `r_death > r_case`, while the untested-body evidence rules
  out near-complete death capture.
* **Unknown national denominator — extra uncertainty.** The repository has no
  national capture-recapture linkage, excess-mortality estimate, or complete
  count of all community deaths and their eventual confirmation status.

Net interpretation: death reporting should be higher than case reporting
because deaths are more visible, but repeated failures among already alerted
bodies and the high community-death share imply a substantial permanent miss
fraction. New post-prior evidence favors a center just below the prior 0.55 and
a wider interval.

### Harmonization and delay

The processed metadata records historical source/parser reconciliation (for
example, an 11-death discrepancy for 25 August was resolved in favor of the
INSP parser value). Such harmonization and ordinary backfill affect the timing
and version of confirmed totals; they are not themselves permanent
underreporting. They widen uncertainty only insofar as they show that the
aggregate series does not provide event-level linkage. No late-reporting
fraction was added to either metric.

## Combined distributions and reproducible calculation

For each metric, the permanent reporting rate `r` is a beta distribution. It
has support `(0,1)`, and is parameterized by an evidence-weighted mean `mu` and
an elicited concentration `kappa`:

`alpha = mu × kappa`, `beta = (1 - mu) × kappa`.

| Metric | `mu` | `kappa` | `alpha` | `beta` | Why |
|---|---:|---:|---:|---:|---|
| Cases | 0.43 | 9 | 3.87 | 5.13 | Keeps the prior low-0.4 center: incomplete listing and 42–50% community-alert performance pull down, while functioning provincial surveillance prevents a worst-case center. `kappa=9` leaves a broad 5th–95th range. |
| Deaths | 0.53 | 8 | 4.24 | 3.76 | Slightly below the prior center because new evidence includes 18.3% untested bodies among burial alerts plus continuing failures through 26 September. `kappa=8` is lower because there is no national all-death denominator and signals conflict with active burial capture. |

These are judgments, not pseudo-counts. The concentration is a transparent
uncertainty-control parameter rather than a claim that nine or eight people
were sampled. The resulting reporting-rate checkpoints are:

| Metric | p05 | p25 | p50 | p75 | p95 |
|---|---:|---:|---:|---:|---:|
| Cases | 0.181424 | 0.314570 | 0.424597 | 0.539990 | 0.697185 |
| Deaths | 0.251359 | 0.410415 | 0.532619 | 0.652193 | 0.799618 |

The persistent script
[`reasoning/code/2026-09-29_underreporting.py`](code/2026-09-29_underreporting.py)
reads the anchor from the processed series, evaluates the beta CDF and inverse
CDF with standard-library numerical code, creates every 5th percentile from p05
through p95, applies the transforms, rounds, writes the CSV, and runs the domain,
ordering, row-count, and transform checks.

For a reporting-rate quantile function `Q_r(p)`, the quantities in the CSV are
computed as

* `reporting_rate: Q_r(p)`;
* `underreporting_rate: 1 - Q_r(1-p)`; and
* `underreporting_factor: 1 / Q_r(1-p)`.

The `1-p` term is why interval bounds reverse for the two decreasing
transforms. Rates are rounded to three decimals and factors to two decimals.

## Results and implied totals

* Cases: median reporting rate 0.424597, median underreporting rate **0.575**,
  and median underreporting factor **2.36** (90% interval **1.43–5.51**). The
  median implied total is `8,067 / 0.424597 = 18,999` cases.
* Deaths: median reporting rate 0.532619, median underreporting rate **0.467**,
  and median underreporting factor **1.88** (90% interval **1.25–3.98**). The
  median implied total is `3,901 / 0.532619 = 7,324` deaths.
* Median corrected CFR:
  `(3,901 / 0.532619) / (8,067 / 0.424597) = 0.385500`, or **38.5%**.

The implied totals are context only; the forecast output reports rates and
factors, not corrected counts.

## Comparison with the 22 September prior

The prior DRC medians were 0.430 for case reporting and 0.550 for death
reporting (factors 2.33 and 1.82). True ascertainment is latent, so subsequent
confirmed totals cannot validate those rates. The anchor CFR remained nearly
unchanged (48.2% at the prior anchor versus 48.4% now), and incomplete contact
follow-up remained evident. New information since that prior showed North Kivu
community alerts at only 42–50% of expected levels and continuing Ituri body
ascertainment failures, including the 18.3% burial-alert figure. I therefore
kept the case center essentially unchanged (current beta median 0.425) and
lowered the death center modestly (current median 0.533), while retaining wide
tails. The present task requests DRC only, so the prior's Uganda rows were not
carried forward.

## Main uncertainties

There is no current national capture-recapture linkage, serosurvey, excess-
mortality series, all-community-death denominator, or outcome-linked line list.
Contact-list and alert metrics measure intermediate surveillance processes, not
the probability that a true case is eventually confirmed. Community-death
shares are conditional on confirmation and may be selected toward visible
events. The historical CFR range is broad and may not transfer to the current
outbreak; unresolved recent outcomes make the crude CFR right-censored. Spatial
heterogeneity, insecurity, refusal, care seeking outside formal facilities,
and data reconciliation create additional uncertainty. These limitations are
expressed mainly through the wide beta distributions, not by multiplying
correlated surveillance gaps as if they were independent.

## Self-check

The generated CSV has the exact requested 24-column header and exactly six DRC
rows (two metrics times three quantities), with no horizon columns. The script
confirmed that every reporting rate is in `(0,1]`, every underreporting rate is
in `[0,1)`, and every factor is at least 1. It also confirmed full quantile
ordering on every row. For each metric, all three rows are exact transforms of
the same beta distribution before rounding, and the median and every bound
retain the required reversed-bound identities within export rounding. Case and
death differences follow the evidence above: nonfatal/mild illness is less
visible, while deaths have stronger alert and retrospective-capture mechanisms
but remain incomplete because community deaths and alerted untested bodies are
common. Every current-outbreak number cited here comes from the repository;
each external input is dated and linked above.
