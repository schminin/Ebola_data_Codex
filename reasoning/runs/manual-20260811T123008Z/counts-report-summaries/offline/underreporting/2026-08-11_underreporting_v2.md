# Current underreporting nowcast — 2026-08-11

## Scope and interpretation

This is an as-of-anchor estimate of the **permanent** difference between
reported confirmed totals and true totals.  It is not a +1--+4-week forecast,
a forecast of infections, or an estimate of ordinary reporting delay.  The
quantity elicited is `r = reported / true`; a case or death that may arrive
through routine late consolidation is not separately multiplied into this
permanent undercount.

`forecast_date` is the supplied UTC run date, **2026-08-11**.  I include
**DRC** and **Uganda**, as specified for this cross-border nowcast.  The
frozen spread summary describes ongoing active health zones in DRC.  It also
records Uganda's linked episode as ended on 2026-07-28; thus Uganda's result
is the residual permanent ascertainment estimate at its final dashboard
anchor, not a claim of a new ongoing Ugandan chain.  France is excluded: one
self-reporting imported case had no detected secondary transmission.  Germany
is excluded: the recorded patient was a medical evacuation from DRC.  These
classifications are from `data/spread-summaries/spread_summary.json`.

The required unversioned reasoning filename is occupied by the mounted,
read-only prior.  This independently written current file is therefore
versioned `_v2`; the current CSV did not already exist and uses the requested
unversioned filename.

## Evidence read and count anchors

I read the newest available files in `data/processed/`, the current
`context_summary.json`, `spread_summary.json`, `npi_summary.json`, and
`pharma_summary.json`, plus the mounted companion prior
`reasoning/2026-08-11_underreporting.md` and
`prior_forecasts/underreporting/2026-08-11.csv`.  The prior was used only to
check that the updated result was not an accidental transcription; no prior
quantile or calculation was copied.  The pharma summary contains no separate
ascertainment measure or CFR benchmark, so it supplied no numerical input.

* **DRC anchor: 2026-08-09.** `data/processed/DRC_numerical_data_daily.csv`
  reports the matching latest pair **4,381 confirmed cases and 2,011 deaths**;
  the matching latest dates and values are corroborated in
  `data/processed/DRC_numerical_data_daily_metadata.json`.  Apparent CFR is
  `2,011 / 4,381 = 0.4590`, or **45.9%**.  The series has a lower 7 August
  pair (3,636, 1,551) followed by (4,209, 1,916) on 8 August and the anchor
  pair, evidence of revisions/batch reconciliation that widens uncertainty
  but is not treated as permanent undercount.
* **Uganda anchor: 2026-07-28.** The final rows of
  `data/processed/uganda/numerical_data_uganda_cases.csv` and
  `data/processed/uganda/numerical_data_uganda_numerical_values.csv` give
  **20 confirmed cases and two deaths**, dated in
  `data/processed/uganda/numerical_data_uganda_metadata.json`.  Apparent CFR
  is `2 / 20 = 0.100`, or **10.0%**.

No file read provides an expected BDBV CFR band or a capture--recapture
estimate.  Consequently, **no external or remembered CFR benchmark is
applied**.  The observed CFRs are descriptive checks only: severity and the
two ascertainment processes cannot be identified from CFR alone.

## Reporting-rate elicitation and arithmetic

I elicited five quantiles of `r` directly.  The percentages below are
directional surveillance signals, not interchangeable reporting rates, so I
did not average them.  The combination is a judgemental triangulation: weak
or missing links lower and widen `r`; documented active tracing, testing,
burial work, and screening limit the low tail and prevent a near-zero centre.
Each numerical ratio shown is calculated from the cited repository value.

### DRC

**Cases: reporting-rate quantiles `(p05, p25, p50, p75, p95) = (0.25, 0.35, 0.45, 0.57, 0.68)`.**

* Detection/contact coverage lowers the centre and creates the lower tail:
  `14,923 / 17,896 = 0.8340` (83.4%) contacts were under follow-up nationally
  on 7 August, but the reported provincial rates were 50.1% in Haut-Uele and
  77.1% in North Kivu.  Only 32.4% of confirmed infections were found through
  contact follow-up; the summary attributes the remainder to insecurity,
  displacement/mobility, delayed detection, resistance, and incomplete
  investigation.  North Kivu generated `36.6 / 100 = 0.366` of expected
  suspect alerts, and only 68.8% of validated suspects were investigated
  (`data/context-summaries/context_summary.json`; `data/npi-summaries/npi_summary.json`).
* Diagnostic and access gaps also lower it: laboratories reported 326 samples
  across three provinces while Tshopo sent no laboratory data; North Kivu
  results were incomplete and Haut-Uele had not decentralized testing to
  health-zone level.  The historical North Kivu backlog was cleared by 5 July,
  so it is not a separate current multiplier.  Mistrust, refusals, patient
  flight/escape, and insecurity impede detection and referral (context
  summary).  The upper tail is therefore capped below complete ascertainment.
* Countervailing evidence supports a centre above the low tail: the same
  response record documents 305 suspect investigations, 198 transfers, and
  98.2% screening among 148,287 travellers.  However, only 10 of 38 Haut-Uele
  points and only one of 18 strategic Ituri points were continuously
  operational (`npi_summary.json`).

The median implied total is `4,381 / 0.45 = 9,735.6` (about **9,736 cases**),
for context only.

**Deaths: reporting-rate quantiles `(0.35, 0.50, 0.62, 0.75, 0.85)`.**

* Community mortality and incomplete death surveillance lower death capture:
  WHO reported `55.4 / 100 = 0.554` of confirmed deaths outside treatment
  facilities through 2 August, and 67.3% of the 5 August deaths in the
  community.  Burial-pillar reporting in Ituri was `10 / 29 = 0.3448`
  (34.5%) health zones on 7 August.  Post-mortem swab and safe-burial refusal,
  plus security incidents disrupting burial work, are additional mechanisms
  for untested deaths (`context_summary.json`).
* Capture is nevertheless elicited higher than for cases because fatal illness
  is more likely to generate an alert and mortality surveillance is active:
  on 7 August teams reported 56 safe and dignified burials in Ituri, 42 in
  North Kivu, and 44 secured bodies after post-mortem sampling
  (`npi_summary.json`).  The low burial-reporting coverage retains the wide
  lower tail.

The median implied total is `2,011 / 0.62 = 3,243.5` (about **3,244 deaths**).
The contextual corrected-total CFR is
`(2,011 / 0.62) / (4,381 / 0.45) = 3,243.5 / 9,735.6 = 0.3332` (**33.3%**);
it is a consequence of the two separate elicited distributions, not a CFR
target.

### Uganda

**Cases: reporting-rate quantiles `(0.70, 0.82, 0.90, 0.95, 0.98)`.**

* Strong listed-contact and testing performance raises the centre: the final
  dashboard reports `821 / 831 = 0.9880` (98.8%) contacts completing 21-day
  follow-up, zero active contacts, and 2,482 persons tested.  The NPI summary
  independently records digital tracing, cross-border-cluster investigation,
  and completion of follow-up for all contacts.
* The lower tail remains material because completion applies to **listed**
  contacts, whereas the context summary documents frequent DRC--Uganda
  mobility; the final case was a truck driver on the international route.
  Border screening, isolation/quarantine and risk communication support a
  high but not perfect upper tail (`context_summary.json`,
  `spread_summary.json`, and `npi_summary.json`).

The median implied total is `20 / 0.90 = 22.2` cases.

**Deaths: reporting-rate quantiles `(0.68, 0.82, 0.92, 0.97, 0.99)`.**

* Nationwide enhanced surveillance specifically included reporting and
  swabbing non-trauma deaths, particularly in high-risk border districts and
  Kampala (`data/npi-summaries/npi_summary.json`), supporting a centre
  slightly higher than case capture.
* Only two deaths are reported: one missed death would substantially change
  the inference.  Cross-border mobility and the listed-contact limitation
  retain a low-tail risk, so perfect death ascertainment is not claimed.

The median implied total is `2 / 0.92 = 2.17` deaths.

## Transforms and self-check

For each reporting-rate quantile `r_p`, I used the exact monotone transforms
`underreporting_rate_p = 1 - r_(1-p)` and
`underreporting_factor_p = 1 / r_(1-p)`.  For example, the DRC-case 50%
interval `r_p25/r_p75 = 0.35/0.57` becomes underreporting rate
`1 - 0.57 = 0.43` to `1 - 0.35 = 0.65`, and factor
`1 / 0.57 = 1.75` to `1 / 0.35 = 2.86`.  Rates are rounded to three decimals
and factors to two.

`forecasts/underreporting/2026-08-11.csv` has the requested header and
12 rows (six per country).  I checked that all reporting rates are in
`(0,1]`, all underreporting rates are in `[0,1)`, and all factors are at least
one.  Within displayed rounding, each country/metric obeys `u = 1 - r` and
`f = 1/r` for the median and both interval bounds, after the required reversal
of transformed quantile bounds.  Every row is ordered
`lo90 <= lo50 <= median <= hi50 <= hi90`.  The country contrast follows
DRC's surveillance/access and death-burial gaps versus Uganda's completed
intensive tracing; the case/death contrast follows their distinct detection
and community-death mechanisms.
