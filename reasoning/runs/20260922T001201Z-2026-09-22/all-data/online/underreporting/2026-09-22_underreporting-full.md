# 2026-09-22 underreporting nowcast — Full / online / all-data

## Scope and anchors

This is a **present-state nowcast of permanent under-ascertainment**.  It is
not a forecast of future counts, transmission, regime, or spillover, and does
not add an allowance for events that are merely awaiting late reporting or
reconciliation. `forecast_date` is 2026-09-22; the frozen issue time is
2026-09-22T00:29:23Z and the frozen source commit is
`5d8c5f60beb980063a5fc21c652e4582461adfe0`.

The countries in scope are **DRC** and **Uganda**, as specified for this
cross-border outbreak. DRC has ongoing reported transmission: the newest
official-INSP series row is 19 September. Uganda is included as the specified
affected cross-border country, although its repository dashboard's recognised
chain was declared contained and the last available national dashboard count
is 28 July. France and any other recovered medical-evacuation-only import are
excluded because they have no local transmission chain to nowcast.

| Country | Anchor date | Confirmed cases | Confirmed deaths | Source |
|---|---:|---:|---:|---|
| DRC | 2026-09-19 | 7,672 | 3,699 | `data/processed/DRC_numerical_data_daily.csv`; official INSP provenance and date in `data/processed/DRC_numerical_data_daily_metadata.json` |
| Uganda | 2026-07-28 | 20 | 2 | `data/processed/uganda/numerical_data_uganda_numerical_values.csv`; dashboard date/provenance in `data/processed/uganda/numerical_data_uganda_metadata.json` |

The DRC's observed confirmed-count CFR is `3,699 / 7,672 = 0.48214`
(48.2%). Uganda's dashboard records 18 recoveries, no active contacts, 821
contacts completing follow-up out of 831 listed (`821 / 831 = 98.8%`), 15
imported and five local cases. These counts are denominators, not estimates of
the true burden.

## Evidence and interpretation

I read the newest numerical series, all qualitative collections under
`data/{context,spread,npi,pharma}-summaries/`, the acceptance, effectiveness,
other-findings and flexible summaries in `data/web_research`, the mobility
README, and the prior 15 September full nowcast as a calibration prior only.
NPI and pharmaceutical summaries offered no independent ascertainment
multiplier and were not double-counted.

Two applied benchmarks anchor the elicitation, while all current-outbreak
counts remain repository sourced:

* The repository's `flexible_summary.json` entry 93 records the [WHO IHR
  Emergency Committee report](https://www.who.int/news/item/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo---meeting-report).
  At its 12 August assessment, multi-source triangulation put true DRC
  epidemic size at **three to four times** surveillance size. This corresponds
  to a case reporting rate of 0.250–0.333; it is a DRC case benchmark, not a
  death multiplier.
* `flexible_summary.json` entries on historical severity and entry 104 record
  a [peer-reviewed 2007 Uganda reanalysis](https://pubmed.ncbi.nlm.nih.gov/42749685/)
  whose retrospective under-ascertainment estimate was 15%. It is only a
  modest plausibility prior for the small Ugandan residual and is not treated
  as a measurement of 2026 reporting. The broader historical BDBV CFR range
  of 25–51% is recorded with sources in `flexible_summary.json` (including
  [CDC MMWR](https://www.cdc.gov/mmwr/volumes/75/wr/mm7522e2.htm)); it is used
  only as a consistency check.

### DRC cases

* **Observed versus expected severity — downward pressure on case capture.**
  The 48.2% apparent CFR is at the high end of the 25–51% historical range.
  That pattern is compatible with missed non-fatal/milder cases, but the
  historical range and unresolved outcomes mean it cannot identify a unique
  multiplier.
* **Contact reach — strong downward pressure.** `context_summary.json` entry
  181 says Africa CDC estimated actual contact-tracing coverage at 12–18% of
  expected contacts because lists were incomplete. At 19 September, national
  follow-up was 79.9%, with reduced reporting completeness; Ituri was 79.2%,
  North Kivu 81.4%, and Haut-Uele 73.6%. The percentage among listed contacts
  is therefore not a general reporting rate.
* **Access, backlog, and care seeking — downward pressure and a broad lower
  tail.** `effectiveness_summary.json` entries 1, 5, and 6 record delayed
  confirmation/transfer, reach constrained by insecurity and mobility, and
  access limitations. `context_summary.json` entries 188, 191, 207, and 244
  record continuing resistance, capacity strain, an access point that remained
  non-functional through 16 September, and major routine-care disruption.
  Those signals make never-seen cases plausible; they are correlated, so they
  are not multiplied.
* **Net combination.** The WHO 0.250–0.333 benchmark remains central, while
  newer persistence of incomplete lists, reporting gaps and care barriers
  shifts its midpoint slightly lower and widens the low-capture tail. I use
  reporting-rate quantiles `(p05,p25,p50,p75,p95) =
  (0.125, 0.190, 0.260, 0.335, 0.440)`. This is deliberately a judgemental
  triangulation rather than a product of the listed percentages.

### DRC deaths

* **Community deaths and incomplete death ascertainment — downward pressure.**
  `context_summary.json` entry 13 found 45 previously unnotified community
  deaths in a retrospective Mongbwalu review. `effectiveness_summary.json`
  entry 12 describes 63% and 67% community-death shares in successive periods
  and continued community deaths in September. These shares are not equated
  with missed-death shares because many community deaths are nevertheless
  reported.
* **Current gaps in body/death follow-up — downward pressure.** The same
  effectiveness entry reports continuing difficulty securing and documenting
  some community deaths. `context_summary.json` entry 232 records that only
  two of five intercepted bodies in two Ituri zones received documented
  death-assessment/secure handling on 12 September, with further deaths missed
  by the response on 14–15 September because of insufficient resources and
  refusal. Entries 242 and 243 record burial resistance on 17 September.
* **Relative visibility — upward pressure on death capture compared with
  cases.** Deaths are more conspicuous than non-fatal illness and can trigger
  retrospective investigation; this prevents applying the case multiplier to
  deaths. It does not erase the low-capture tail above.
* **Net combination.** I use `(0.180, 0.285, 0.410, 0.535, 0.650)` for death
  reporting. The median is lower than the 15 September calibration prior
  because the newer death-follow-up gaps are direct, but remains materially
  higher than case reporting because of relative visibility. The implied true
  CFR check is `0.48214 × 0.260 / 0.410 = 0.3058` (30.6%), within the broad
  historical range; it is a check, not an estimator.

### Uganda cases

* **Recognised-chain performance — upward pressure on capture.** The latest
  dashboard has 98.8% completion among listed contacts and zero active
  contacts. `effectiveness_summary.json` entry 9 records the official
  declaration that the chain was fully characterised and transmission
  interrupted, with all reported cases linked. This supports high reporting
  of the documented chain.
* **Residual blind spot — limited downward pressure.** The cross-border
  mobility README records seven mapped Uganda-bound points of entry totaling
  4,357 mean daily passengers, but explicitly says it is not exhaustive or a
  time series. `acceptance_summary.json` entry 31 records community
  cooperation with border surveillance but does not establish complete
  coverage. These support a small residual probability of an entirely
  unrecognised short event, not evidence that one occurred.
* **Net combination.** I use `(0.700, 0.820, 0.900, 0.955, 0.985)`. The
  historical 15% under-ascertainment estimate informs the vicinity of the
  median only; the observed 2026 listed-contact performance pulls it modestly
  higher, while the p05 permits a small missed chain.

### Uganda deaths

* **Relative visibility — upward pressure on capture.** The documented chain
  has two deaths and 18 recoveries, with no active contacts at the anchor.
  Deaths are more likely to be detected than non-fatal cases in this controlled
  small outbreak.
* **Small denominator and porous-crossing uncertainty — lower tail.** With
  only two deaths, one unrecognised death is material; the mobility evidence
  cannot bound unrecorded crossings. This justifies uncertainty but not a
  claim of missed deaths.
* **Net combination.** I use `(0.760, 0.860, 0.940, 0.975, 0.995)`: a higher
  median than for cases, a conservative p05, and no perfect-capture point
  estimate.

## Arithmetic and output mapping

For each country and metric I elicited one distribution of reporting rate
`r = reported / true`. The quantiles above are ordered `(p05,p25,p50,p75,p95)`.
All output quantities use the same unrounded `r` draws:

`underreporting_rate = 1 - r`

`underreporting_factor = 1 / r`

Because both transforms decrease in `r`, their lower reported bounds use the
upper reporting quantile and vice versa. For example, DRC-case factor bounds
are `1/0.440 = 2.27` (lower 90%), `1/0.260 = 3.85` (median), and
`1/0.125 = 8.00` (upper 90%).

Implied corrected totals are context only and are not forecast outputs:

| Country / metric | Reported at anchor | Median reporting rate | Implied total at median |
|---|---:|---:|---:|
| DRC cases | 7,672 | 0.260 | `7,672 / 0.260 = 29,508` |
| DRC deaths | 3,699 | 0.410 | `3,699 / 0.410 = 9,022` |
| Uganda cases | 20 | 0.900 | `20 / 0.900 = 22.2` |
| Uganda deaths | 2 | 0.940 | `2 / 0.940 = 2.13` |

## Self-check and uncertainty

`forecasts/underreporting/2026-09-22_full.csv` has the exact requested
ten-column header and 12 rows: six per country and no horizon fields. All
reporting rates are in `(0,1]`, all underreporting rates are in `[0,1)`, and
all factors are at least one. For every country/metric the five values are
ordered `lo90 <= lo50 <= median <= hi50 <= hi90`; the rate, complement and
inverse use the monotone quantile reversal and agree within requested
rounding. Cases and deaths are deliberately different: DRC deaths are more
visible but still have documented community-death gaps, while Uganda's
small, linked and resolved chain supports high capture with a residual
cross-border tail.

The main uncertainty in DRC is distinguishing permanently invisible events in
insecure/mobile and care-avoiding communities from events that will later be
reconciled; the latter are excluded here. The main Ugandan uncertainty is the
small denominator and a wholly unrecognised event, not evidence of ongoing
reported transmission. This remains a nowcast of the permanent undercount as
of each country-specific anchor, not a four-week count forecast.
