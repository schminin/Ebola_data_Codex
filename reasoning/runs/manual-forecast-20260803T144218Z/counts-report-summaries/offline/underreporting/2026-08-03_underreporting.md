# Current underreporting nowcast — 2026-08-03

## Scope, date, and interpretation

This is a present-state estimate of the permanent undercount in the reported
confirmed outbreak totals, not a forecast of later reports or of cases in a
future horizon. `forecast_date` is the supplied run date, 2026-08-03. Each
country's `anchor_date` is the most recent reliable numerical total available:
DRC is 2026-08-01 and Uganda is 2026-07-28.

The requested country scope is DRC and Uganda. DRC is explicitly `active` in
`data/spread-summaries/spread_summary.json` (74 new confirmed cases through
2026-07-31). The same file labels Uganda `ended` and says the Ministry of
Health declared its episode over on 2026-07-28; it is retained because the task
explicitly identifies DRC and Uganda as the currently affected countries and
the question concerns the final permanent undercount of that cross-border
episode. France's single self-reported imported case without secondary
transmission and Germany's medevac-only patient are excluded; neither is an
ongoing transmitting country.

## Sources read and numerical anchors

* `data/processed/DRC_numerical_data_daily.csv`, header and 2026-08-01 row:
  3,748 cumulative confirmed cases and 1,657 confirmed deaths. Its metadata
  (`data/processed/DRC_numerical_data_daily_metadata.json`) identifies the
  1 August figures as INSP sitrep 79 fallback values. The reported cumulative
  CFR is therefore `1,657 / 3,748 = 0.4421`, or 44.2%.
* `data/processed/uganda/numerical_data_uganda_numerical_values.csv`,
  2026-07-28 row: 20 cumulative confirmed cases, 2 deaths, 15 imported and
  5 local cases, 831 listed contacts, 821 completing follow-up, 2,482 persons
  tested and zero active contacts. The accompanying metadata dates the
  dashboard snapshot to 2026-07-28. The reported cumulative CFR is
  `2 / 20 = 0.100`, or 10.0%.
* `data/{context,spread,npi,pharma}-summaries/*_summary.json` were read. The
  material ascertainment evidence comes mainly from the INSP/AfroWHO/Africa
  CDC summaries cited below. No prior offline companion reasoning file or
  prior output for this task was present.

No repository file supplies a quantitative expected BDBV CFR band. I therefore
do **not** apply an outside remembered CFR benchmark. The two observed CFRs
above are descriptive checks, not an independently calibrated ascertainment
multiplier; apparent CFR alone cannot distinguish severity, case detection,
and death detection in these data.

## Signal assessment and combination

I elicited a five-quantile distribution directly for the reporting rate
`r = reported / true` for each country and outcome. The entries below are
`p05, p25, p50, p75, p95`. They are deliberately judgemental evidence
triangulations, not fitted probabilities: the repository has no capture-
recapture study or expected-CFR benchmark from which a mechanical estimator can
be calculated.

### DRC

**Cases — r = (0.30, 0.40, 0.50, 0.61, 0.70).**

* Contact investigation is incomplete: 13,988 of 17,472 contacts were seen,
  `13,988 / 17,472 = 0.801` (80.1%), below the 95% target; province performance
  was 66.2–83.4% outside South Kivu and three Ituri zones had no usable data
  (`context_summary.json`; `npi_summary.json`). This supports a sizeable missed
  community/mild-case component.
* Only 32.4% of confirmed infections had been found through contact follow-up;
  WHO attributes the gap to insecurity, mobility, delayed detection, resistance
  and incomplete investigation (`context_summary.json`). This is a strong
  downward signal for case ascertainment, not a claim that 67.6% of all cases
  are missing.
* Access and care seeking reinforce that direction: persistent mistrust delays
  care, patients have refused/fled referral or isolation (including four Bunia
  ambulance refusals on 31 July), and armed insecurity impedes surveillance and
  referrals (`context_summary.json`). Local diagnostic capacity was still
  insufficient: only 1 of 13 planned Haut-Uélé laboratories was operational
  and Tshopo specimen/form failures impaired testing. The prior North Kivu
  backlog was cleared by 5 July, so it is not treated as a current backlog
  multiplier.
* Countervailing evidence limits the lower tail: 19 laboratory/testing units,
  active case finding, isolation capacity, and broad response surveillance are
  reported (`npi_summary.json`; `pharma_summary.json`). Data harmonisation,
  Tshopo incompleteness and Haut-Uélé's missing alert indicators broaden rather
  than shift the distribution.

At the median, the implied permanent total is `3,748 / 0.50 = 7,496` cases.
The corrected-total CFR check using the death median below is
`(1,657 / 0.70) / (3,748 / 0.50) = 2,367 / 7,496 = 31.6%`; it is an implication
of the two separate distributions, not a CFR benchmark used to choose them.

**Deaths — r = (0.45, 0.58, 0.70, 0.80, 0.88).**

* Death ascertainment is better than case ascertainment at the median because
  severe/fatal illness more often generates an alert, referral, or burial
  encounter; this is a mechanism judgement, not a numerical external CFR
  assumption. It remains materially incomplete: 62.8% of deaths on 20–26 July
  occurred outside designated treatment centres (`context_summary.json`).
* Direct death-missing signals are strong: post-mortem swab and safe-burial
  refusals persisted, only 13 of 32 Ituri health zones reported burial-pillar
  data on 1 August (`13 / 32 = 0.406`), and insecurity attacked or paralysed
  burial activities. These support the 45% lower reporting tail and prevent a
  near-complete death rate.
* Safe-burial teams still performed 48 burials in Ituri and 31 in North Kivu
  on 1 August, and mortality/community-death surveillance was operating
  (`npi_summary.json`), supporting reporting rates above those for cases in
  the central and upper parts of the distribution.

At the median, implied deaths are `1,657 / 0.70 = 2,367` (rounded to a whole
death only for context).

### Uganda

**Cases — r = (0.72, 0.82, 0.90, 0.95, 0.98).**

* The numerical snapshot documents a very strong observed follow-up endpoint:
  `821 / 831 = 0.988` of listed contacts completed follow-up, zero remained
  active, and 2,482 people had been tested. The NPI summary independently says
  all contacts completed 21 days, with digital tracing and investigation of
  cross-border clusters. These are the principal reasons for the high central
  reporting rate.
* Uganda also used isolation/quarantine and border/community risk communication
  (`npi_summary.json`). However, the DRC source documents intense movement,
  informal crossings and commercial trucking; the outbreak record includes a
  late truck-driver case. Those pathways and a small, finite outbreak leave
  room for unlinked mild infections, hence no perfect ascertainment and a 72%
  lower tail.
* The observed 10.0% CFR is not used to reduce that rate because the repository
  provides no expected-CFR comparator. At the median, the implied total is
  `20 / 0.90 = 22.2` cases.

**Deaths — r = (0.70, 0.83, 0.92, 0.97, 0.99).**

* Uganda's nationwide enhanced surveillance explicitly included swabbing and
  reporting non-trauma deaths, especially in high-risk border districts and
  Kampala (`npi_summary.json`). This supports slightly better central death
  than case capture.
* Only two deaths are reported. That small denominator and porous/high-mobility
  cross-border exposure make it impossible to rule out an unobserved community
  death, so the conservative lower tail is wider than the case central estimate
  might suggest. At the median, implied deaths are `2 / 0.92 = 2.17`.

## Quantile transforms, CSV values, and self-check

For each reporting quantile `r_p`, I carried quantiles through monotonically:
`underreporting_rate_p = 1 - r_(1-p)` and
`underreporting_factor_p = 1 / r_(1-p)`. Thus the lower/upper bounds reverse
when moving from reporting to underreporting or factor. For example, DRC cases
at p25/p50/p75 are `r = 0.40/0.50/0.61`, which give underreporting
`0.39/0.50/0.60` in ascending order and factor `1.64/2.00/2.50` in ascending
order. Factors are rounded to two decimals and rates to three decimals in the
CSV.

The output has 12 rows (six per country), its exact requested header, and no
horizon columns. I checked every row: reporting rates are in `(0,1]`,
underreporting rates in `[0,1)`, and factors are at least one. Within displayed
rounding, every median and bound obeys `u = 1-r` and `f = 1/r`, and every row
has `lo90 <= lo50 <= median <= hi50 <= hi90`. The country and metric
differences follow the distinct surveillance/access and death-ascertainment
evidence above. This nowcast excludes ordinary late-reporting backfill from the
meaning of the permanent undercount.
