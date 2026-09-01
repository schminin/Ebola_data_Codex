# Present-state underreporting nowcast — 1 September 2026

## Scope, anchor, and sources

This is a country-specific **present-state** nowcast of permanent non-ascertainment:
the share of events that will never enter confirmed national totals. It is not a
forecast of transmission or of counts at future horizons. Known events awaiting
ordinary late reporting, harmonisation, or reclassification are excluded.

`forecast_date` is 2026-09-01 and the frozen issue time is
2026-09-01T16:01:42Z. The task scope specifies DRC and Uganda, so both are included.
France and Germany are excluded: the repository describes those as responders infected
in DRC and medically evacuated/returning, not domestic transmission
(`data/context-summaries/context_summary.json`).

* **DRC anchor: 2026-08-30 — 6,100 confirmed cases; 2,950 confirmed deaths.** These
  are the latest paired national observations in
  `data/processed/DRC_numerical_data_daily.csv`, independently identified in its
  metadata file as the latest date and values.
* **Uganda anchor: 2026-07-28 — 20 confirmed cases; 2 deaths.** This is the dashboard
  as-of date in `data/processed/uganda/numerical_data_uganda_metadata.json`; its
  paired surveillance values are in `numerical_data_uganda_numerical_values.csv`.

All outbreak counts and surveillance signals used here are from those processed files
and the supplied INSP/WHO/Africa CDC summaries under
`data/{context,spread,npi,pharma}-summaries/`; no web outbreak count was used. The
sole external calibration is WHO's historical, population-level Bundibugyo-virus
disease CFRs of about 30% in 2007 Uganda and 50% in 2012 DRC
([WHO Disease Outbreak News](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON606)).
It is a diagnostic benchmark, not an assumed true CFR. The mounted read-only prior
nowcast was used for calibration comparison only, not copied.

## Method

For every country/metric, `r = reported / true` is the permanent reporting rate. I
elicited five `r` quantiles `[p05,p25,p50,p75,p95]` from the combined surveillance
evidence. The CSV applies monotone transforms to the unrounded distribution:
`underreporting_rate = 1-r` and `underreporting_factor = 1/r`; their quantile order
reverses. I did not multiply contact, alert, laboratory, access, and burial signals:
they are correlated manifestations of one surveillance system. Harmonisation/backlog
evidence widens uncertainty but is not treated as a permanent loss.

## Evidence, arithmetic, and distributions

### DRC

Observed confirmed-count CFR is `2,950 / 6,100 = 0.4836` (48.4%).

#### Cases

* **CFR check:** because deaths are more visible than nonfatal cases, the median
  corrected CFR is `0.4836 × (0.520 / 0.650) = 0.3869` (38.7%), between the WHO
  historical 30% and 50% benchmarks. This is a plausibility check, not a CFR-only
  estimator.
* **Contact gap:** Africa CDC's 10 August assessment, captured in
  `context_summary.json`, says roughly eight contacts were listed per confirmed case
  versus 40–60 expected, estimating **12–18% actual tracing coverage** despite a
  nominal 82.7% follow-up rate. On 30 August national follow-up was 86.3%, but
  Haut-Uele was 68.5%, Bas-Uele 63.3%, and North Kivu 84.8%; the first two deficits
  were attributed to insufficient dedicated teams.
* **Access and detection:** the summaries record incomplete alert escalation/listing,
  intermittent provincial and point-of-entry reporting, insecurity, mobility and
  abscondment, and a body released at Isiro before assessment. They also report only
  32.4% of cases detected through contact follow-up overall and about 15–20% linked
  to registered contacts in field data. These overlapping signals lower case capture.
* **Delay/data quality:** delayed result reporting, data-integration gaps and ongoing
  harmonisation broaden the interval, but are not added as permanent undercount.

Combined distribution: `r_case = [0.280, 0.400, 0.520, 0.640, 0.760]`.
Median implied total for context: `6,100 / 0.520 = 11,731` cases.

#### Deaths

* **Community-death evidence:** a retrospective Mongbwalu review identified 57
  hospital deaths plus **45 previously unnotified community deaths**. The summaries
  later report 30 community deaths among 44 confirmed deaths on 3 August (66.7%; a
  conflicting analysis field says 28/44, hence this is approximate).
* **Burial/access evidence:** family removal of bodies, unsafe/incomplete burial
  coverage, household refusals, attacks on response teams, and the unassessed body
  released at Isiro lower capture of deaths outside facilities.
* **Counterweight:** deaths are more likely to generate an alert than nonfatal illness,
  warranting a higher rate than cases. Retrospective allocation and late confirmation
  widen the tails but are known-event backfill rather than permanent loss.

Combined distribution: `r_death = [0.400, 0.540, 0.650, 0.750, 0.850]`.
Median implied total for context: `2,950 / 0.650 = 4,538` deaths.

### Uganda

Observed confirmed-count CFR is `2 / 20 = 0.100` (10.0%). The WHO historical CFR
benchmark is deliberately not imposed on this small snapshot: it would manufacture
missing events without direct Uganda surveillance evidence.

#### Cases

* **Strong high-capture evidence:** the 28 July snapshot gives `821 / 831 = 0.9880`
  listed contacts completing follow-up, zero active contacts, 594 verified alerts,
  and 3,525 persons tested. The context summary independently reports closure of all
  831 contacts.
* **Residual permanent-loss evidence:** it also documents an early recognition delay
  and recurrent cross-border health-care seeking/movement, exposures that need not
  enter a known contact list. Earlier WHO/Africa CDC contact denominators diverged;
  this widens uncertainty instead of adding a separate penalty.

Combined distribution: `r_case = [0.720, 0.830, 0.910, 0.960, 0.990]`.
Median implied total for context: `20 / 0.910 = 22.0` cases.

#### Deaths

Deaths have greater alert salience than nonfatal illness, so the closed-contact and
alert evidence supports modestly better capture. The denominator is two, however, and
early-recognition/cross-border pathways plus 10 listed contacts without recorded
completion do not support perfect ascertainment.

Combined distribution: `r_death = [0.780, 0.880, 0.950, 0.980, 0.995]`.
Median implied total for context: `2 / 0.950 = 2.11` deaths.

## Self-check and uncertainty

The CSV has the required header and 12 rows: six each for DRC and Uganda. Every
reporting rate is in `(0,1]`, every underreporting rate in `[0,1)`, and every factor
is at least 1. For every country/metric, `u = 1-r` and `f = 1/r` hold at the median
and both bounds within the required three-decimal-rate/two-decimal-factor rounding;
every row is ordered `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`.

The principal uncertainty is structural ascertainment—unlisted contacts, incomplete
alerts, inaccessible communities, and unobserved community deaths—not ordinary
late-reporting. DRC's case/death difference follows greater death visibility offset by
documented community-death and burial-access failures. Uganda's higher rates reflect
its closed contact list, while small denominators and cross-border pathways retain
nonzero tails.
