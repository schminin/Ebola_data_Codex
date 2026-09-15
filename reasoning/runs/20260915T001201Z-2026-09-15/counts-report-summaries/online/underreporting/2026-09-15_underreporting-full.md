# Present-state underreporting nowcast — 15 September 2026

## Scope, dates, and data discipline

This is a country-specific **present-state nowcast** of permanent non-ascertainment:
the share of events that will never enter the reported confirmed national totals. It is
not a count forecast, a four-week forecast, or an adjustment for ordinary late
reporting and backfill. Known events awaiting routine reporting, reclassification, or
harmonisation widen uncertainty but are not added to the permanent undercount.

`forecast_date` is 2026-09-15 (frozen issue time 2026-09-15T00:49:06Z). The task
explicitly identifies DRC and Uganda as the affected countries, so both are included.
The in-repository country record describes Uganda's episode as **ended** on 28 July;
its row is therefore a nowcast of permanent under-ascertainment in that closed,
cross-border episode, not an assertion of ongoing Ugandan transmission. France and
Germany are excluded: the spread summary identifies them as medically evacuated or
returning DRC-linked cases, not domestic transmission.

* **DRC anchor: 2026-09-12 — 7,200 confirmed cases and 3,475 confirmed deaths.**
  This is the latest paired national row in
  `data/processed/DRC_numerical_data_daily.csv`. The metadata identifies the fallback
  source as INSP SitRep 121 (data date 12 September).
* **Uganda anchor: 2026-07-28 — 20 confirmed cases and 2 confirmed deaths.**
  `data/processed/uganda/numerical_data_uganda_metadata.json` gives this dashboard
  as-of date; the matching paired totals are in
  `data/processed/uganda/numerical_data_uganda_numerical_values.csv`.

All current-outbreak counts and surveillance signals below are from the processed
files and the latest supplied context, spread, and NPI summaries. In particular, I
read `data/{context,spread,npi,pharma}-summaries/*summary.json`; no operational
clinical or biological material was used. The prior
`reasoning/2026-09-08_underreporting-full.md` and prior CSV were calibration
comparators only; this estimate was re-elicited using the newer frozen counts and
summaries.

The only external benchmark is WHO's high-level historical Bundibugyo-virus-disease
CFRs: about 30% in Uganda (2007) and 50% in DRC (2012), reported in WHO's
[10 September 2026 Disease Outbreak News](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON617).
It is a plausibility benchmark, not an assumed current true CFR and not a clinical
input.

## Method and quantile arithmetic

For each country and metric, let `r = reported / true` be the permanent reporting
rate. I elicited the five reporting-rate quantiles `[p05, p25, p50, p75, p95]` from
the joint surveillance evidence. I did **not** multiply contact, alert, access,
laboratory, and burial signals: these are correlated observations of the same
surveillance system. Ordinary notification delay and harmonisation affect interval
width, not the permanent-loss median.

The CSV applies monotone transforms to the unrounded `r` distribution:

`underreporting_rate = 1 - r`; `underreporting_factor = 1 / r`.

Thus the bounds reverse: for example `factor_lo90 = 1 / r_hi90`. Values are rounded
only for export (rates to three decimals; factors to two).

## Evidence and combined distributions

### DRC

The observed confirmed-count CFR is `3,475 / 7,200 = 0.48264` (48.3%). It is high
but remains near WHO's 2012 historical 50% benchmark; it is consequently evidence
against making *case* capture much higher than death capture, rather than a
stand-alone CFR estimator. At the selected medians, the internally consistent
corrected CFR is `0.48264 × (0.450 / 0.580) = 0.3748` (37.5%), within the 30–50%
historical plausibility range.

#### Cases

* **CFR signal — moderate downward pressure on case capture.** The 48.3% apparent
  CFR and the 37.5% median corrected CFR above support substantial missed nonfatal or
  less-visible cases, without requiring an implausibly low current true CFR.
* **Contact/alert signal — strong downward pressure.** The national surveillance
  record says that roughly eight contacts were listed per confirmed case versus
  40–60 expected, implying 12–18% actual tracing coverage despite a much higher
  headline follow-up percentage. On 12 September, follow-up remained below the 85%
  threshold in Haut-Uele (70.7%), Tshopo (82.0%), and Bas-Uele (83.4%); the same
  record attributes several provincial shortfalls to insufficient teams
  (`context_summary.json`, national surveillance-data-quality record beginning
  2026-08-09).
* **Access/detection signal — moderate-to-strong downward pressure.** In Tshopo,
  contact follow-up was 72.9% on 10 September; only 18 of 30 planned control points
  were active on 5 September. Haut-Uele control-point reporting was 54.5% on
  11–12 September because of poor connectivity. These gaps can leave mobile and
  mild cases outside known chains (`context_summary.json`, Tshopo and Haut-Uele
  surveillance-data-quality records).
* **Care-seeking/resistance signal — moderate downward pressure.** Ituri recorded
  17, 21, and 19 refusals of isolation on 1, 2, and 5 September, respectively, and
  continuing escapes from care; recent Tshopo resistance also prevented opening IPC
  rings around several cases (`context_summary.json` and `npi_summary.json`).
* **Counterweight and uncertainty.** Expanded surveillance and targeted community
  outreach can subsequently find events, while the INSP count is explicitly subject
  to continuous DHIS2 cleaning and harmonisation. Those features widen the interval;
  they are not treated as permanent losses.

Combined `r_case = [0.220, 0.330, 0.450, 0.570, 0.700]`. The median implied total,
for context only, is `7,200 / 0.450 = 16,000` cases.

#### Deaths

* **Community-death/unsafe-burial signal — strong downward pressure.** Community
  resistance left 11 bodies unswabbed on 2 September, nine on 3 September, seven on
  4 September, and 30 on 5 September in Ituri; on 12 September safe-burial inputs
  and acceptance were still constrained across several health zones. A community
  health worker was threatened after reporting a community death in Tshopo on 12
  September, directly deterring death alerts and response access
  (`context_summary.json`, community-behaviour/security-access records; latest
  report histories 13 September).
* **Access signal — downward pressure.** The Avakubi control point was still
  non-functional for security reasons through 10 September. Ituri opened only 25 of
  83 expected IPC rings (30.1%) on 10 September, with inadequate mobility, inputs,
  and decontamination teams; failures in access and burial acceptance make deaths
  outside the reporting system credible.
* **Counterweight — death capture higher than case capture.** A death is more likely
  than nonfatal illness to generate an alert and retrospective investigation. This
  supports `r_death > r_case`, while the repeated unswabbed-body evidence prevents a
  near-complete death-capture assumption.
* **Harmonisation/backlog — interval widening only.** The context summary documents
  retrospective reconciliations and count changes, including late confirmation of
  community deaths. These are known-event reporting effects unless evidence shows
  that they never enter the national total.

Combined `r_death = [0.300, 0.450, 0.580, 0.700, 0.820]`. The median implied total,
for context only, is `3,475 / 0.580 = 5,991` deaths.

### Uganda

The observed confirmed-count CFR is `2 / 20 = 0.100` (10.0%). The historical CFR
benchmark is deliberately not imposed on this small, closed 20-case snapshot: doing
so would infer unobserved events without direct Uganda surveillance evidence.

#### Cases

* **High-capture signal — strong upward pressure.** The anchor snapshot reports 831
  listed contacts, all 831 completing 21-day follow-up, zero active contacts, 594
  verified alerts, and 3,525 persons tested. The Uganda country spread record says
  the Ministry of Health declared the outbreak over on 28 July, with no patient in
  isolation and no contact under follow-up.
* **Residual-loss signal — keeps capture below one.** Early contact-follow-up
  reporting disagreed across sources (36–93% in late May), and the cross-border
  episode included mobility and care-seeking outside the known network. The
  dashboard is stale relative to the forecast date, so high observed performance is
  not proof of perfect permanent ascertainment.

Combined `r_case = [0.750, 0.840, 0.920, 0.970, 0.990]`. Median implied total for
context: `20 / 0.920 = 21.7` cases.

#### Deaths

* **Higher death visibility — upward pressure.** The closed contact network and
  death-alert system make death capture more likely than case capture.
* **Small denominator/residual pathway — tail widening.** With only two reported
  deaths, one unobserved community or cross-border-associated death has a large
  relative effect. Early inconsistency in contact reporting and cross-border mobility
  rule out perfect capture even after closure.

Combined `r_death = [0.800, 0.900, 0.960, 0.985, 0.995]`. Median implied total for
context: `2 / 0.960 = 2.08` deaths.

## Self-check

The output has the exact requested header and 12 rows: six each for DRC and Uganda.
All reporting-rate values are in `(0,1]`, all underreporting-rate values in `[0,1)`,
and all factors are at least one. For every country/metric, `u = 1-r` and `f = 1/r`
hold at the median and both interval bounds within the requested rounding, including
the necessary reversal of lower and upper bounds. Every row satisfies
`lo90 <= lo50 <= median <= hi50 <= hi90`; all figures and signals above trace to a
named repository input or the labelled WHO benchmark.

The main DRC uncertainty is structural permanent loss through incomplete contact
listing, inaccessible or resistant communities, and unswabbed community deaths;
ordinary late reconciliation is intentionally excluded. Uganda's uncertainty is
principally its tiny denominator and possible events outside the closed known-contact
network. These are present-state permanent-undercount estimates at each anchor, not
forecasts of future counts, transmission, regime, or spillover.
