# Present-state underreporting nowcast — 8 September 2026

## Scope, anchors, and evidence discipline

This is a country-specific **present-state nowcast** of permanent
non-ascertainment: the share of events that will never enter the reported confirmed
national totals. It is not a four-week forecast, a transmission forecast, or a
late-reporting/backfill adjustment. Known events awaiting ordinary reporting,
harmonisation, or reclassification widen uncertainty but are not counted as
permanent losses.

`forecast_date` is 2026-09-08 (the supplied run date; frozen issue time
2026-09-08T00:39:10Z). Per the task scope, DRC and Uganda are included. The summaries
say Uganda declared its outbreak over on 28 July after all listed contacts completed
follow-up; it remains included as the requested cross-border affected-country
component, rather than being treated as an actively transmitting national epidemic.
France and Germany are excluded: the repository describes these as
DRC-linked medically evacuated/returning responders, not domestic transmission.

* **DRC anchor: 2026-09-05 — 6,604 confirmed cases and 3,175 confirmed deaths.**
  Latest paired national row in `data/processed/DRC_numerical_data_daily.csv`; the
  matching metadata identifies these as the latest available confirmed values.
* **Uganda anchor: 2026-07-28 — 20 confirmed cases and 2 deaths.** The Uganda
  dashboard as-of date is recorded in
  `data/processed/uganda/numerical_data_uganda_metadata.json`, and the matching
  paired values are in
  `data/processed/uganda/numerical_data_uganda_numerical_values.csv`.

All current-outbreak counts and surveillance signals below come from those processed
data files and the supplied summaries under
`data/{context,spread,npi,pharma}-summaries/`. No web count was used. The only
external calibration is WHO's high-level historical Bundibugyo-virus disease CFR
benchmark (about 30% in Uganda, 2007, and 50% in DRC, 2012), from WHO's
[8 June 2026 Disease Outbreak News](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON606).
It is a plausibility benchmark, not an assumed current true CFR or a clinical input.
The mounted 1 September forecast was reviewed only as a prior calibration comparator;
this nowcast was independently re-elicited from the newer frozen data.

## Method

For each country and metric, let `r = reported / true` denote the permanent
reporting rate. I elicited the five quantiles `[p05, p25, p50, p75, p95]` directly
from the joint evidence, without multiplying correlated indicators (contact,
alert, access, laboratory, burial, and community signals largely measure the same
surveillance system). The output applies monotone transforms to the unrounded
distribution: `underreporting_rate = 1 - r` and `underreporting_factor = 1 / r`.
Thus the lower/upper quantiles reverse for the latter two quantities.

## Country evidence, arithmetic, and combined distributions

### DRC

The observed confirmed-count CFR is `3,175 / 6,604 = 0.4808` (48.1%). This is
interpreted alongside, not substituted for, the direct surveillance evidence.

#### Cases

* **CFR signal (moderate downward pressure on case capture):** at the selected
  medians, the internal consistency check is
  `0.4808 × (0.490 / 0.620) = 0.3800` (38.0%) corrected CFR. This lies between the
  WHO historical 30% and 50% benchmark, so the selected case/death capture ratio is
  plausible; it is not a CFR-only estimator.
* **Contact-listing/follow-up signal (strong downward pressure):** the national
  surveillance-quality summary records Africa CDC's assessment that roughly eight
  contacts were listed per confirmed case versus 40–60 expected, implying only
  **12–18% actual tracing coverage**, even though the headline follow-up rate was
  higher. On the 5 September data, national follow-up was 85.7%, but North Kivu
  83.5%, Bas-Uele 70.4%, Haut-Uele 70.1%, and Tshopo 69.6%; insufficient teams were
  still cited in Bas-Uele (`context_summary.json`, DRC surveillance-data-quality
  record beginning 2026-08-09; latest source: INSP report dated 6 September on
  5 September data).
* **Access/detection signal (moderate-to-strong downward pressure):** summaries
  describe weak alert escalation, incomplete contact listing, resistance to
  isolation/specimen collection/contact listing, insecurity, and non-functional
  points of control. These pathways can keep mild or mobile cases outside a known
  chain. The current signals are overlapping, so they shift the median once rather
  than being compounded.
* **Data-quality signal (tail widening):** delayed results, provincial reporting
  gaps and count harmonisation mean some apparent gaps will later be reconciled;
  these affect the interval width, not the permanent-loss median.

Combined `r_case = [0.250, 0.370, 0.490, 0.610, 0.730]`. The median implied total,
for context only, is `6,604 / 0.490 = 13,478` cases.

#### Deaths

* **Community-death/unsafe-burial signal (strong downward pressure):** the
  summaries document a Mongbwalu retrospective review with 45 previously unnotified
  community deaths alongside 57 hospital deaths, and later high community-death
  shares in North Kivu. Most recently, 9 bodies were left unswabbed because of
  resistance on 31 August and 7 bodies on 4 September in Ituri; this is direct
  evidence for missed death ascertainment (`context_summary.json`, Ituri
  community-behavior record; INSP reports dated 1 and 5 September respectively).
* **Access signal (downward pressure):** insecurity stopped burial access in places,
  including a non-functional Avakubi control point through 3 September and an
  unassessed/released intercepted body at Isiro. Refusals and removals of bodies
  create a permanent-loss pathway distinct from ordinary reporting delay.
* **Counterweight (higher capture than cases):** deaths are more likely than a
  nonfatal illness to generate an alert and retrospective investigation. Therefore
  death capture remains above case capture, although not near complete in the
  presence of the documented community-death failures.
* **Harmonisation/backlog (tail widening only):** reconciliation of provincial
  totals and late confirmations are known-event reporting effects and are not added
  to the permanent undercount.

Combined `r_death = [0.350, 0.500, 0.620, 0.720, 0.830]`. The median implied total,
for context only, is `3,175 / 0.620 = 5,121` deaths.

### Uganda

The observed confirmed-count CFR is `2 / 20 = 0.100` (10.0%). The historical CFR
benchmark is deliberately not imposed on a 20-case, two-death snapshot: that would
invent unobserved events without direct Uganda surveillance evidence.

#### Cases

* **High-capture signal (strong upward pressure on case capture):** the 28 July
  snapshot reports `821 / 831 = 98.8%` listed contacts completing follow-up, zero
  active contacts, 594 verified alerts, 3,525 persons tested, and 5 local cases
  among 20 confirmed. The context summary says all 831 listed contacts completed
  follow-up and the outbreak was declared over on 28 July.
* **Residual-loss signal (keeps capture below one):** early recognition delay,
  cross-border health-care seeking/mobility, and the 10 listed contacts without
  recorded completed follow-up mean events outside known chains could have remained
  unrecorded. The historical dashboard is stale relative to the run date, so its
  high apparent performance is not treated as proof of perfect capture.

Combined `r_case = [0.750, 0.840, 0.920, 0.970, 0.990]`. Median implied total for
context: `20 / 0.920 = 21.7` cases.

#### Deaths

* **Higher death visibility (upward pressure):** death alerts plus the closed
  contact network support somewhat better capture than for cases.
* **Small-denominator/residual pathway (tail widening):** with only two reported
  deaths, one unseen community or cross-border-associated death matters greatly;
  the same early-recognition and movement routes rule out a perfect-capture claim.

Combined `r_death = [0.800, 0.900, 0.960, 0.985, 0.995]`. Median implied total for
context: `2 / 0.960 = 2.08` deaths.

## Self-check and uncertainty

The CSV has the specified header and 12 rows: six per country, with separate cases
and deaths. Every reporting rate is in `(0, 1]`, every underreporting rate in
`[0, 1)`, and every factor is at least 1. For each country/metric, `u = 1-r` and
`f = 1/r` hold at the median and both interval bounds within the requested
three-decimal rate and two-decimal factor rounding; each row satisfies
`lo90 <= lo50 <= median <= hi50 <= hi90`.

The dominant DRC uncertainty is structural: unlisted contacts, inaccessible or
resistant communities, missed community deaths, and partial surveillance coverage.
The main Uganda uncertainty is the tiny denominator and possible events outside the
closed known-contact network. These estimates deliberately exclude ordinary
late-reporting backfill and count harmonisation, so they describe the permanent
undercount at the anchor rather than a forecast of future counts.
