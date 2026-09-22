# Present-state underreporting nowcast — 22 September 2026

## Scope, dates, and source discipline

This is a country-specific **present-state nowcast** of permanent non-ascertainment:
the fraction of events that will never enter the reported confirmed national totals.
It is not a count forecast or a four-week forecast, and it does not add ordinary
notification delay, routine data cleaning, or later reconciliation to the permanent
undercount. `forecast_date` is 2026-09-22 (frozen issue time
2026-09-22T00:29:23Z).

The task definition identifies **DRC and Uganda** as the countries to include. DRC
has active reported transmission through 19 September. Uganda's locally reported
episode was declared over on 28 July, but it is retained as the requested affected
cross-border country: its estimate concerns permanent ascertainment in that completed
20-case episode, not continuing Ugandan transmission. France and Germany are
excluded: `data/spread-summaries/spread_summary.json` describes their records as a
returning responder and a medical evacuation, respectively, rather than domestic
transmission.

* **DRC anchor: 2026-09-19 — 7,672 confirmed cases and 3,699 confirmed deaths.**
  These are the latest paired national counts in
  `data/processed/DRC_numerical_data_daily.csv`; the metadata identifies them as
  INSP SitRep 128, data date 19 September.
* **Uganda anchor: 2026-07-28 — 20 confirmed cases and 2 confirmed deaths.**
  The as-of date and paired totals are in
  `data/processed/uganda/numerical_data_uganda_metadata.json` and
  `data/processed/uganda/numerical_data_uganda_numerical_values.csv`.

All current-outbreak figures and surveillance signals below are from those processed
files and the latest supplied `data/{context,spread,npi,pharma}-summaries/*summary.json`
files. The 15 September reasoning and CSV were calibration comparators only, not
copied as the current solution. The sole external benchmark is WHO's statement that
the reported CFRs in the prior 2007 Uganda and 2012 DRC Bundibugyo outbreaks were
30% and 50%, respectively ([WHO Disease Outbreak News, 10 September 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON617)).
It is labelled a historical plausibility benchmark, not an assumed current true CFR.

## Method and quantile arithmetic

For country and metric, `r = reported / true` is the permanent reporting rate. I
elicited five joint reporting-rate quantiles `[p05, p25, p50, p75, p95]` from the
evidence rather than multiplying contact, access, burial, and data-quality signals:
they are correlated views of the same surveillance system. The CSV then uses exact
monotone transforms prior to rounding:

`underreporting_rate = 1 - r`; `underreporting_factor = 1 / r`.

Thus the bounds reverse in the latter two measures, e.g. factor `lo90 = 1/r_hi90`.
Rates are exported to three decimals and factors to two decimals.

## Evidence, arithmetic, and combined distributions

### DRC

The anchor confirmed-count CFR is `3,699 / 7,672 = 0.482142` (48.2%). This is near
the WHO 2012 historical 50% benchmark, so it is a constraint on the relative case
and death corrections, not a standalone estimator. At the median corrections below,
the implied CFR is `0.482142 × (0.430 / 0.550) = 0.3775` (37.8%), within the
30–50% historical plausibility range.

#### Cases

* **CFR signal — moderate downward pressure on case reporting.** A 48.2% apparent
  CFR combined with a 37.8% median corrected CFR is compatible with substantial
  missed nonfatal/less-visible infections, without using CFR as proof of an exact
  capture fraction.
* **Contact-listing and follow-up — strong downward pressure.** The national
  surveillance record says roughly eight contacts were listed per confirmed case
  versus 40–60 expected, implying only 12–18% actual tracing coverage despite the
  headline follow-up rate. On 19 September, national daily follow-up was 79.9%; it
  was 73.6% in Haut-Uele, 79.2% in Ituri, and 81.4% in North Kivu, with reduced
  reporting completeness (`context_summary.json`, national DRC
  `surveillance_data_quality` record, latest 20 September).
* **Detection/access — moderate-to-strong downward pressure.** Tshopo follow-up was
  72.9% (207/284) on 10 September; only 18/30 planned control sites were active on
  5 and 15 September. Haut-Uele point-of-entry/control reporting was 54.5% (6/11)
  on 11–12 September because of connectivity; Bas-Uele had only 16/41 sites active
  on 16 September. These leave mobile and mild infections outside known chains
  (`context_summary.json`, respective provincial surveillance records).
* **Care seeking and resistance — downward pressure.** Tshopo had continuing
  refusals of contact listing and suspected-case investigation around a case on 19
  September, and an escaped confirmed patient remained at home. Insecurity kept the
  Avakubi control point non-functional through 16 September; threats and resistance
  constrain surveillance and access (`context_summary.json`, Tshopo/Ituri
  community-behaviour and security-access records).
* **Counterweight and uncertainty.** Expanded surveillance can subsequently identify
  events; count harmonisation and late entries are known-event reporting effects and
  widen uncertainty rather than being treated as permanent losses.

Combined `r_case = [0.180, 0.300, 0.430, 0.550, 0.680]`. The median implied total,
for context only, is `7,672 / 0.430 = 17,842` cases.

#### Deaths

* **Community-death and unsafe-burial signal — strong downward pressure.** WHO's
  high-level situation summaries, represented in the repository, report 68.0% of
  confirmed deaths in the community in the week ending 13 September, after 75.0%
  in the week ending 6 September. The cited barriers were delayed detection,
  notification/referral/transfer, geography/transport, care outside formal
  facilities, and acceptance/trust (`context_summary.json`, national DRC
  `community_behavior` record, latest 13 September).
* **Direct missed-death evidence — strong downward pressure.** In Ituri, only 2/5
  intercepted bodies were swabbed or secured on 12 September; a further body was not
  swabbed on 14 September, and ten bodies were not swabbed on 15 September because
  of inadequate inputs/teams and family refusals. In Tshopo, a body at Horizon
  Medical Centre was not swabbed on 15 September because no sampling team was
  mobilised (`context_summary.json`, Ituri and Tshopo surveillance records).
* **Access/resistance — downward pressure.** Community resistance left seven bodies
  unswabbed in Ituri on 4 September; refusal of safe burials and some refusals of
  swabbing continued in Haut-Uele on 18 September. A community health worker was
  threatened after reporting a community death in Tshopo, plausibly deterring death
  alerts (`context_summary.json`, Ituri/Haut-Uele/Tshopo records).
* **Counterweight — death reporting exceeds case reporting.** Deaths generate more
  visible alerts and retrospective investigation than nonfatal illness, supporting
  `r_death > r_case`; repeated unswabbed-body evidence rules out near-complete
  capture. Harmonisation/backlogs enlarge the tails only.

Combined `r_death = [0.250, 0.400, 0.550, 0.680, 0.800]`. The median implied total,
for context only, is `3,699 / 0.550 = 6,725` deaths.

### Uganda

The observed confirmed-count CFR is `2 / 20 = 0.100` (10.0%). The historical CFR
benchmark is deliberately not imposed on this small, closed snapshot: it would
create unobserved events without direct Ugandan ascertainment evidence.

#### Cases

* **High-capture signal — strong upward pressure.** The anchor dashboard has 831
  listed contacts, all 831 completing follow-up, zero active contacts, 594 verified
  alerts, and 3,525 persons tested. The Uganda context record states that the
  Ministry declared the outbreak over on 28 July, following no new reported case
  after 22 June; community surveillance and border screening continued
  (`numerical_data_uganda_numerical_values.csv`; `context_summary.json`, Uganda
  risk-assessment record).
* **Residual-loss signal — keeps capture below one.** Early reported contact
  follow-up disagreed materially across sources (36–93% in late May) before closure,
  and a cross-border mobility pathway could have produced an event outside known
  lists. The stale dashboard cannot prove perfect permanent ascertainment
  (`context_summary.json`, Uganda surveillance-data-quality record).

Combined `r_case = [0.750, 0.840, 0.920, 0.970, 0.990]`. The median implied total,
for context only, is `20 / 0.920 = 21.74` cases.

#### Deaths

* **Higher visibility — upward pressure.** The closed contact network, 594 verified
  alerts, and continued surveillance for non-trauma deaths make a death more likely
  than nonfatal illness to generate an alert.
* **Small-denominator and mobility tail — residual downward pressure.** With two
  reported deaths, one unseen community/cross-border-associated death changes the
  ratio substantially. The early contact-report inconsistency and cross-border
  pathway exclude perfect capture despite later closure.

Combined `r_death = [0.800, 0.900, 0.960, 0.985, 0.995]`. The median implied total,
for context only, is `2 / 0.960 = 2.08` deaths.

## Self-check

The CSV has the exact requested header and 12 rows (six for each country). Every
reporting rate is in `(0,1]`, every underreporting rate in `[0,1)`, and every factor
is at least one. For every country/metric, `u = 1-r` and `f = 1/r` hold at the
median and interval bounds within export rounding, including the required reversal
of transformed bounds. Each row satisfies `lo90 <= lo50 <= median <= hi50 <= hi90`.

The country and metric differences reflect the evidence: DRC case capture is lower
than death capture because partial contact listing, mobility, and access gaps hide
less-visible illness, whereas recurring community deaths, unswabbed bodies, and
burial resistance still make death capture incomplete. Uganda's high but non-perfect
rates reflect a closed follow-up network and high alert/testing totals tempered by a
small denominator, early inconsistent reporting, and cross-border mobility. These
are present-state permanent-undercount estimates at the anchors, distinct from
late-reporting backfill and not forecasts of future counts, transmission, regime, or
spillover.
