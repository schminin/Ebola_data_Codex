# Present-state underreporting nowcast — 6 October 2026

## Scope and timing

This is a present-state nowcast of **permanent non-ascertainment** in the
Democratic Republic of the Congo (DRC): among true Bundibugyo Ebola cases with
symptom onset, and true deaths with date of death, on or before the anchor date,
the fraction that will never be reported as confirmed. It is not a forecast of
future counts. Reports that are pending but will eventually enter the confirmed
series are reporting delay and are deliberately excluded.

* Forecast date: **2026-10-06**.
* Frozen information cutoff: **2026-10-06T14:39:38Z**.
* Country: **DRC** only.
* Anchor date: **2026-10-02**.
* Anchor: **8,442 cumulative confirmed cases and 4,080 cumulative confirmed
  deaths**.

The anchor rule was applied by
[`reasoning/code/2026-10-06_underreporting.py`](code/2026-10-06_underreporting.py)
to `data/processed/DRC_numerical_data_daily.csv`. The latest date on or before
the cutoff with either metric reported is 2 October, and both metric-specific
latest observations are on that date. The associated
`data/processed/DRC_numerical_data_daily_metadata.json` also identifies 8,442
and 4,080 as the latest values. No web source was used for current-outbreak case
or death counts.

## Repository evidence reviewed

The newest available versions of all requested inputs were reviewed:

* `data/processed/DRC_numerical_data_daily.csv` and its metadata, extending
  through 2 October;
* `data/context-summaries/context_summary.json`, including reports published
  through 3 October and observations through 2 October;
* `data/spread-summaries/spread_summary.json`, including the newly affected
  Alimbongo health zone and other spread records through 2 October;
* `data/npi-summaries/npi_summary.json`, including contact-listing and burial
  response observations through 2 October;
* `data/pharma-summaries/pharma_summary.json`, whose newest records are through
  reports published 3 October; it contains no direct population ascertainment
  estimate and was not used quantitatively; and
* the prior `reasoning/2026-09-29_underreporting-full.md` and mounted
  `prior_forecasts/underreporting/2026-09-29_full.csv`.

The spread summary establishes continuing geographical heterogeneity but gives
no independent capture denominator. The intervention summary provides useful
counterevidence that contact listing and burial response remain active. No
operational biological or clinical material was used.

## External population-level benchmarks

Only high-level epidemiological findings were used from web sources, all
published before the frozen issue time:

1. WHO reports historical CFRs of **30%** in the 2007 Uganda Bundibugyo
   outbreak and **50%** in the 2012 DRC Bundibugyo outbreak. This is a broad
   plausibility range for a corrected CFR, not an assumed current CFR. Source:
   [WHO Disease Outbreak News, 10 September 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON617).
2. A two-source capture-recapture analysis in Montserrado observed 301 unique
   cases (`227 + 99 - 25`) and estimated 876 total, an observed-union reporting
   fraction of `301 / 876 = 0.344`. This early West African setting is a
   lower-tail benchmark, not a direct prior for DRC in 2026. Source:
   [Gignoux et al., *Emerging Infectious Diseases*, December 2015](https://stacks.cdc.gov/view/cdc/36547).
3. A retrospective Sierra Leone analysis reports that non-hospitalized cases
   were less likely to be reported, that reporting varied materially by place
   and time, and that earlier Ebola reporting-rate estimates ranged from
   **0.33 to 0.83**. That range supports wide uncertainty rather than a narrow
   interval. Source: [Dalziel et al., *PLOS Neglected Tropical Diseases*, 22
   January 2018](https://journals.plos.org/plosntds/article?id=10.1371/journal.pntd.0006161).
4. A post-outbreak DRC contact serosurvey found evidence of prior infection in
   33 of 180 contacts, including 19 who reported symptoms and whose infections
   had not been recognized during the outbreak. Because the study concerned a
   different Ebola species, a small 2017 outbreak, and a selected contact
   sample, it is qualitative evidence for missed symptomatic illness only. Its
   asymptomatic infections are not added to this forecast's symptom-onset case
   denominator. Source: [Mbaya et al., *Open Forum Infectious Diseases*, 7 July
   2026](https://academic.oup.com/ofid/article/13/7/ofag397/8725922).

## Anchor arithmetic and CFR constraint

The crude confirmed-count CFR at the anchor is

`4,080 / 8,442 = 0.483298` (**48.33%**).

It was 48.36% on 26 September (`3,901 / 8,067 = 0.483575`). Between 26
September and 2 October, the series added `8,442 - 8,067 = 375` confirmed cases
and `4,080 - 3,901 = 179` confirmed deaths. The stability of the crude CFR is
evidence against a large recent change in the relative case/death correction,
but not evidence of complete reporting. The series also records 2,213
cumulative recoveries at the anchor, leaving
`8,442 - 4,080 - 2,213 = 2,149` confirmed cases without a recorded death or
recovery in these three cumulative fields. Because outcome completeness and
event linkage are unavailable, this is a censoring/recording warning, not an
estimate of future deaths.

Let `r_c` and `r_d` be the permanent reporting rates for cases and deaths. The
implied corrected CFR is

`(4,080 / r_d) / (8,442 / r_c) = 0.483298 × (r_c / r_d)`.

The historical 30–50% benchmark by itself permits
`r_c / r_d = 0.30/0.483298` to `0.50/0.483298`, or **0.621–1.034**. This only
constrains the relative correction; it cannot identify either reporting rate.
In particular, the crude CFR was not directly inverted into a case reporting
rate because deaths among recent cases may not yet have occurred or been
reported. At the selected medians, the corrected CFR is 38.3%, within the broad
historical range.

## Ascertainment signals

### Cases

* **Incomplete contact listing — strong downward pressure.** The national
  context summary records roughly eight listed contacts per confirmed case as
  of 10 August versus 40–60 expected. The simple ratio is only `8/60 = 13.3%`
  to `8/40 = 20.0%`; Africa CDC's own estimate in the repository is 12–18%
  actual tracing coverage. This means a high follow-up percentage among people
  already listed does not imply high coverage of all potentially exposed
  people.
* **Incomplete contact follow-up — moderate downward pressure, recently
  worse.** Repository values were 75.9%, 82.0%, 78.7%, 80.6%, 81.3%, and 73.1%
  on 27 September through 2 October, respectively, all below the stated 95%
  operational threshold. The final-day gap is `95.0 - 73.1 = 21.9` percentage
  points. These rates are conditional on the incomplete contact lists, so they
  are not case-reporting rates.
* **Community alert and data-submission gaps — strong downward pressure.** In
  North Kivu, community actors produced only 39.8%, 42.6%, and 39.4% of expected
  alerts on 29 September, 30 September, and 1 October; this improved to 71.7%
  on 2 October but remained incomplete. In Ituri, community-engagement
  reporting covered 8 of 28 health zones on 30 September (`8/28 = 28.6%`) and
  9 of 28 on 1 October (`9/28 = 32.1%`). These are surveillance-process
  indicators rather than capture probabilities, but their geographic breadth
  supports a substantial missed-case tail.
* **Access, distrust, and refusals — downward pressure and heterogeneity.** The
  context summary records suspension of response activity in Nizi because of
  insecurity on 28 September, unresolved community reluctance in Butembo, and
  refusal of transfer by one of four suspected people identified at two Mambasa
  control sites on 1 October. The summaries also describe reduced routine
  service use in multiple areas. These pathways make illness outside known
  chains less visible.
* **Functioning surveillance — upward counterpressure.** Tshopo's
  point-of-entry/control reporting recovered from 8 of 18 reports (44.4%) on 28
  September to 18 of 18 (100%) on 29 September. In Ituri, response teams
  pre-listed 394 contacts around 12 confirmed cases on 2 October, or
  `394/12 = 32.8` per case in that subset. The very large cumulative confirmed
  series also demonstrates substantial capture. These observations keep the
  center well above the 0.344 historical capture-recapture benchmark.
* **Suspected cases never tested — not quantitatively assessable.** In the
  processed series, cumulative suspected cases and suspected deaths stop on 4
  August and 11 July, respectively. The 846 suspected people in isolation on 2
  October are not a denominator of people who will never be confirmed: many
  may be ruled out or reported later. Therefore no pending suspected count is
  converted to permanent underreporting.

**Net case interpretation.** The prior mean reporting rate of 0.43 remains a
reasonable starting point given the 0.33–0.83 literature range and functioning
parts of the response. New evidence since 29 September—especially 73.1%
contact follow-up, roughly 40% community-alert performance in North Kivu, and
28.6–32.1% Ituri community-engagement reporting—moves the mean down by a modest
**0.01 to 0.42**. A one-point shift is deliberately smaller than the process
gaps because the target is cumulative, the indicators are correlated and
conditional, and none directly measures eventual confirmation.

### Deaths

* **High community-death share — strong downward pressure.** During 14–20
  September, 61.3% of confirmed deaths occurred in the community, down from
  68.0% the prior week but still close to two-thirds. This is conditional on
  eventual confirmation, so it signals a difficult ascertainment environment
  without giving the share of all deaths missed.
* **Direct missed-death pathways — strong downward pressure.** On 22 September,
  18.3% of bodies associated with burial alerts were not tested. This is
  conditional on an alert and from one province, so it cannot be subtracted
  mechanically from a national reporting rate; unalerted deaths are absent
  from the denominator. Newer repository evidence shows two safe-burial
  failures caused by resistance in Boma Mangbetu on 29 September, continued
  resistance to post-mortem confirmation in Bas-Uele on 1 October, family
  refusals preventing confirmation in Ituri on 2 October, and another burial
  refusal in Isiro on 2 October.
* **Active burial response and death visibility — upward pressure relative to
  cases.** Ituri completed 49 burials from 69 burial alerts on 2 October
  (`49/69 = 71.0%`, with eight alerts carried over), while North Kivu completed
  all 51 requested burials that day. Deferred alerts can represent reporting
  delay rather than permanent loss. Deaths are also more likely than mild
  nonfatal illness to trigger an alert or retrospective investigation. This
  supports `r_death > r_case`, while the refusals and untested alerted bodies
  rule out near-complete death capture.
* **National denominator unavailable — extra uncertainty.** There is no
  national capture-recapture linkage, excess-mortality series, complete
  all-community-death denominator, or event-level linkage between alerts and
  eventual confirmation.

**Net death interpretation.** The prior mean reporting rate was 0.53. The
fresh resistance and burial-failure evidence shifts it down by a modest **0.01
to 0.52**. The shift is small because burial operations remain extensive and
because unresolved alerts may later be reported; those late reports belong to
the separate delay task.

### Harmonization and reporting delay

The processed metadata documents source/parser reconciliation, including a
large apparent 1 October parser conflict that was resolved in favor of the
GitHub series. The context summary also notes that some 2 October deaths in
Ituri had not yet been allocated to a health zone. These are versioning,
allocation, or timing issues—not evidence that the events will never be
reported nationally. They add uncertainty but no late-reporting fraction was
added to either metric.

## Combined distributions and reproducible calculation

For each metric, the permanent reporting rate `r` follows a Beta distribution
with evidence-weighted mean `mu` and elicited concentration `kappa`:

`alpha = mu × kappa`, and `beta = (1 - mu) × kappa`.

| Metric | `mu` | `kappa` | `alpha` | `beta` | Named judgment |
|---|---:|---:|---:|---:|---|
| Cases | 0.42 | 9 | 3.78 | 5.22 | `case_center`: prior 0.43 minus 0.01 for new follow-up/alert evidence. `case_concentration`: unchanged at 9 because no national capture denominator has appeared. |
| Deaths | 0.52 | 8 | 4.16 | 3.84 | `death_center`: prior 0.53 minus 0.01 for new refusal/burial-failure evidence. `death_concentration`: unchanged at 8 because death evidence remains local and conditional on alerts. |

The concentrations control uncertainty; they are not claims that nine or eight
people were sampled. Keeping death concentration lower reflects the absence of
a national all-death denominator and the tension between active burial capture
and repeated confirmation failures.

The resulting reporting-rate checkpoints are:

| Metric | p05 | p25 | p50 | p75 | p95 |
|---|---:|---:|---:|---:|---:|
| Cases | 0.173621 | 0.304591 | 0.413827 | 0.529194 | 0.687642 |
| Deaths | 0.242557 | 0.399835 | 0.521746 | 0.641905 | 0.791426 |

The persistent script reads the anchor, evaluates every fifth percentile from
p05 through p95 using standard-library incomplete-beta and bisection routines,
and generates all CSV values. For reporting-rate quantile function `Q_r(p)`:

* `reporting_rate(p) = Q_r(p)`;
* `underreporting_rate(p) = 1 - Q_r(1-p)`; and
* `underreporting_factor(p) = 1 / Q_r(1-p)`.

The `1-p` term reverses interval bounds for the two decreasing transforms. For
example, case-factor lo90 is `1 / Q_r(0.95) = 1/0.687642 = 1.454`, while hi90
is `1 / Q_r(0.05) = 1/0.173621 = 5.760`. Rates are rounded to three decimal
places and factors to two.

## Results and implied totals

* Cases: median reporting rate 0.413827, median underreporting rate **0.586**,
  and median underreporting factor **2.42** (90% interval **1.45–5.76**). The
  median implied total is `8,442 / 0.413827 = 20,400` cases.
* Deaths: median reporting rate 0.521746, median underreporting rate **0.478**,
  and median underreporting factor **1.92** (90% interval **1.26–4.12**). The
  median implied total is `4,080 / 0.521746 = 7,820` deaths.
* Median corrected CFR, using the unrounded distribution medians:
  `(4,080 / r_d,50) / (8,442 / r_c,50) = 0.383331`, or **38.3%**
  (`r_c,50 = 0.4138265943`, `r_d,50 = 0.5217462660`).

The implied totals are context only; the CSV reports rates and factors, not
corrected counts.

## Comparison with the mounted 29 September forecast

The prior forecast had case reporting-rate median 0.424597 and factor 2.36,
and death reporting-rate median 0.532619 and factor 1.88. True ascertainment is
latent, so the later confirmed totals cannot validate those estimates. What is
observable is that the crude confirmed-count CFR changed little—from 48.36% at
the prior anchor to 48.33% now—while new surveillance evidence showed weaker
contact monitoring and community alerting plus continued death-confirmation
failures. I therefore reduced each Beta mean by 0.01, yielding current medians
of 0.413827 and 0.521746, but retained the prior concentrations and broad tails.

## Main uncertainties

There is no current national capture-recapture linkage, serosurvey, excess-
mortality series, all-community-death denominator, or outcome-linked line list.
Contact-list, follow-up, alert, and community-engagement percentages measure
intermediate processes and cannot be multiplied as independent capture losses.
Community-death shares and untested-body proportions are conditional on events
already visible to surveillance. The historical CFR range may not transfer to
this outbreak, and recent unresolved outcomes right-censor the crude CFR.
Spatial heterogeneity, insecurity, refusal, care seeking outside formal
facilities, and data reconciliation create additional uncertainty; these are
represented mainly by the wide Beta distributions.

## Self-check

The generator and the independent validator
[`reasoning/code/2026-10-06_validate_underreporting.py`](code/2026-10-06_validate_underreporting.py)
confirmed:

* the exact requested 24-column header, no horizon columns, and exactly six DRC
  rows (two metrics × three quantities);
* every reporting rate is in `(0,1]`, every underreporting rate in `[0,1)`, and
  every factor at least 1;
* on every row,
  `lo90 <= lo80 <= ... <= lo10 <= median <= hi10 <= ... <= hi90`;
* within each metric, all three quantities are transforms of the same Beta
  distribution at the median and every bound, with bounds reversed for the two
  decreasing transforms; identities hold exactly before rounding and within
  the appropriate rate/factor rounding tolerance after export;
* case and death differences follow the evidence: deaths are more visible and
  have active alert/burial capture, while mild nonfatal illness is more easily
  missed; death capture is nonetheless incomplete because community deaths and
  confirmation refusals remain common; and
* every current-outbreak case/death count comes from the repository, all web
  inputs above have a URL and publication date, and every CSV value is
  generated from the named parameters and transformations in the cited script.
