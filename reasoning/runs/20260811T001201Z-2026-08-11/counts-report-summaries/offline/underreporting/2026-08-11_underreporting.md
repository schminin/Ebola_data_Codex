# Current underreporting nowcast — 2026-08-11

## Scope, date, and interpretation

This is a present-state nowcast of the **permanent** shortfall of reported
confirmed cases and deaths relative to their true outbreak totals at each
country's count anchor.  It is neither a forecast of the next four weeks nor a
prediction of incident infections, response regime, or cross-border spread.
Normal late reporting, consolidation, and reclassification are not added as a
separate permanent-undercount multiplier; the reported data themselves flag
those processes as an uncertainty in the anchor and in ascertainment.

`forecast_date` is the supplied run date, **2026-08-11**.  I include **DRC**,
which has reported active transmission, and **Uganda**, as the requested
current cross-border country; Uganda's locally recorded episode was declared
over on 28 July, so its estimate applies to the permanent undercount at its
last dashboard anchor rather than to a currently transmitting chain.  France
is excluded: its single self-reporting imported physician had no detected
secondary transmission.  Germany is excluded: the listed patient was a
medical evacuation from DRC, not evidence of domestic transmission.  These
country classifications come from `data/spread-summaries/spread_summary.json`.

## Files read and anchors

I read the newest numerical time series and metadata in `data/processed/`,
the current summary files in `data/context-summaries/`,
`data/spread-summaries/`, `data/npi-summaries/`, and
`data/pharma-summaries/`, plus the earlier offline companion
`reasoning/2026-08-04_underreporting.md` and prior CSV
`prior_forecasts/underreporting/2026-08-04.csv`.  The prior was a comparison
and calibration reference only; no quantile has been copied as a current
result.  The pharma summary describes treatment capacity, but supplies no
separate numerical ascertainment measure or CFR benchmark, so it does not
generate a multiplier below.

* **DRC anchor: 2026-08-08.** The matching latest case and death values are
  4,209 and 1,916 in `data/processed/DRC_numerical_data_daily.csv`; their
  matching latest-date/value metadata are in
  `data/processed/DRC_numerical_data_daily_metadata.json`.  Reported CFR is
  `1,916 / 4,209 = 0.4552`, or **45.5%**.
* **Uganda anchor: 2026-07-28.** The final dashboard rows in
  `data/processed/uganda/numerical_data_uganda_cases.csv` and
  `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, dated
  by `data/processed/uganda/numerical_data_uganda_metadata.json`, report 20
  cases and two deaths.  Reported CFR is `2 / 20 = 0.100`, or **10.0%**.

No read repository file provides an expected BDBV CFR band or an independent
capture-recapture estimate.  Therefore **no external or remembered CFR
benchmark was applied**.  The two observed CFRs are descriptive checks, not
inputs converted mechanically to completeness: severity, care access, and
case and death ascertainment are not separately identifiable from CFR alone.

## Elicitation of reporting-rate distributions

I elicited `r = reported / true` directly as five quantiles
`(p05, p25, p50, p75, p95)`.  The qualitative signals are triangulated
judgementally, rather than treating a response performance percentage as a
literal reporting probability.  The current DRC evidence warrants a lower and
wider case distribution than the preceding nowcast: the latest sources show
continued incomplete surveillance rather than merely a short reporting lag.

### DRC

**Cases: `r = (0.25, 0.35, 0.45, 0.57, 0.68)`.**

* Contact and alert coverage point downward, strongly.  On 7 August, contact
  follow-up was `14,923 / 17,896 = 0.8340` (83.4%) nationally, but only 50.1%
  in Haut-Uélé and 77.1% in North Kivu
  (`data/npi-summaries/npi_summary.json`; `data/context-summaries/context_summary.json`).
  Only 32.4% of confirmed infections had been found via contact follow-up,
  with insecurity, displacement/mobility, delayed detection, resistance, and
  incomplete investigations cited for the gap (context summary).  North Kivu
  generated `36.6 / 100 = 0.366` of expected suspect alerts, and only 68.8%
  of validated suspects were investigated.  These are not case completeness
  estimates, but jointly support a median below one half and the 0.25 lower
  tail.
* Diagnostics/data flow point downward, moderately.  By 7 August North Kivu
  laboratory results were incompletely reported, Tshopo provided no laboratory
  data, and local laboratories were still being installed in several places;
  Haut-Uélé had not decentralized testing to health-zone level
  (`data/context-summaries/context_summary.json`).  The old North Kivu backlog
  was cleared by 5 July, so it is not used as a current backlog multiplier.
  Provisional data, reclassification, harmonization, and batch reporting widen
  uncertainty but are not treated as permanent missed cases.
* Care seeking and access point downward, moderately.  Mistrust, patient
  refusals/escapes, and armed-group restrictions impede investigation,
  referral, and surveillance (`context_summary.json`).
* Active case finding, 305 suspect investigations, 198 transfers, laboratory
  testing of 326 samples, and 98.2% screening among 148,287 travellers provide
  countervailing evidence against an extremely low central capture rate
  (`data/npi-summaries/npi_summary.json`).  Incomplete points of entry in
  Haut-Uélé and Ituri prevent a near-complete upper tail.

The median implied permanent total is `4,209 / 0.45 = 9,353.3` cases (about
9,353), supplied only for context.

**Deaths: `r = (0.35, 0.50, 0.62, 0.75, 0.85)`.**

* Community mortality and incomplete burial surveillance point downward,
  strongly.  WHO reported `55.4 / 100 = 0.554` of confirmed deaths outside
  treatment facilities through 2 August, and 67.3% of the deaths on 5 August
  occurred in the community (`data/context-summaries/context_summary.json`).
  Ituri burial-pillar reports covered only `10 / 29 = 0.3448` (34.5%) health
  zones on 7 August.  These are direct routes for a death to go untested or
  unlinked to the outbreak, supporting the 0.35 lower tail.
* Refusals of post-mortem swabbing and safe burials, plus insecurity disrupting
  burial teams, continue to create missed-death risk (context summary).  This
  mechanism is distinct from missed milder infections.
* Countervailing capture is substantial but incomplete: 56 safe and dignified
  burials occurred in Ituri and 42 in North Kivu on 7 August, while mortality
  surveillance and retrospective community-death review were active
  (`data/npi-summaries/npi_summary.json`).  Fatal illness also more often
  creates an alert than mild disease.  Thus death reporting is centred higher
  than case reporting (0.62 versus 0.45), while poor burial coverage preserves
  a wide interval.

The median implied permanent total is `1,916 / 0.62 = 3,090.3` deaths (about
3,090).  The two median distributions imply a contextual corrected-total CFR
of `(1,916 / 0.62) / (4,209 / 0.45) = 3,090.3 / 9,353.3 = 0.3304` (33.0%).
This is a consequence of the two separate completeness estimates, not a CFR
target or benchmark.

### Uganda

**Cases: `r = (0.70, 0.82, 0.90, 0.95, 0.98)`.**

* Listed-contact performance points upward, strongly: the final dashboard has
  `821 / 831 = 0.9880` (98.8%) contacts completing follow-up, zero active
  contacts, and 2,482 persons tested
  (`data/processed/uganda/numerical_data_uganda_numerical_values.csv`).  The
  NPI summary independently records digital tracing, investigation of
  cross-border clusters, and completion of 21 days for all contacts.  These
  support the 0.90 median and high, but not perfect, upper tail.
* Frequent DRC–Uganda trucking and possible informal crossings mean follow-up
  completion applies to **listed** contacts rather than every exposure
  (`data/context-summaries/context_summary.json`).  The last confirmed case
  was a truck driver on the international route
  (`data/spread-summaries/spread_summary.json`).  This supports residual
  unlinked mild-case uncertainty and the 0.70 lower tail.
* Border screening, quarantine/isolation, and nationwide risk communication
  provide additional upward evidence (`data/npi-summaries/npi_summary.json`).

The median implied permanent total is `20 / 0.90 = 22.2` cases.

**Deaths: `r = (0.68, 0.82, 0.92, 0.97, 0.99)`.**

* Enhanced nationwide surveillance included swabbing/reporting non-trauma
  deaths, especially in high-risk border districts and Kampala
  (`data/npi-summaries/npi_summary.json`).  This supports death capture
  modestly above case capture.
* With only two reported deaths, one unrecognised death would materially alter
  the inference; porous-route exposure prevents a claim of perfect capture.
  That small-denominator uncertainty produces the 0.68 lower tail despite
  strong surveillance.

The median implied permanent total is `2 / 0.92 = 2.17` deaths.

## Transforms, output, and self-check

For every selected reporting quantile `r_p`, the output uses the exact
monotone transforms `underreporting_rate_p = 1 - r_(1-p)` and
`underreporting_factor_p = 1 / r_(1-p)`.  For example, DRC-case reporting
`p25/p50/p75 = 0.35/0.45/0.57` becomes underreporting-rate
`0.43/0.55/0.65` and factor `1.75/2.22/2.86`; the reversal of bounds is
intentional.  Rates are displayed to three decimals and factors to two.

`forecasts/underreporting/2026-08-11.csv` has the exact requested header and
12 rows: six per country, three per metric.  I checked manually that every
reporting rate is in `(0,1]`, every underreporting rate is in `[0,1)`, and
every factor is at least one.  For each country/metric the median, 50%, and
90% bounds obey `u = 1 - r` and `f = 1 / r` within displayed rounding, and
all rows obey `lo90 <= lo50 <= median <= hi50 <= hi90`.  Country differences
follow the documented contrast between DRC's incomplete surveillance/access
and Uganda's completed, intensively traced episode; case/death differences
follow the separate community-death and burial mechanisms above.
