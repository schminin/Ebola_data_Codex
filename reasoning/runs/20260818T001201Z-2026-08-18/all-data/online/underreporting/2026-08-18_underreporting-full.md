# 2026-08-18 underreporting nowcast — Full / online / all-data

## Scope and anchors

This is a present-state estimate of **permanent ascertainment shortfall**, not
a forecast of transmission, counts, regimes, spillover, or reporting backfill.
For each metric, `reporting_rate = reported / true eventual total` as of its
country anchor.  Events that are already known but enter a later harmonisation
are treated as delay, not automatically as permanent missing events.

The task-defined affected-country set is **DRC and Uganda**.  `data/spread-summaries/spread_summary.json` records DRC as active through 15 August. It records Uganda as an ended imported/cross-border event (last confirmed case 21 June); it is retained because the task specifies DRC and Uganda as the current affected-country set, so this estimates ascertainment of Uganda's cross-border event rather than asserting ongoing Ugandan transmission. France's single imported recovered case and Germany's medical-evacuation-only case are excluded: neither has reported local transmission.

`forecast_date` is 2026-08-18 (frozen issue time 2026-08-18T00:22:18Z).

| country | anchor_date | reported confirmed cases | reported confirmed deaths | source / reconciliation |
|---|---:|---:|---:|---|
| DRC | 2026-08-11 | 4,566 | 2,128 | `data/processed/DRC_numerical_data_daily.csv`, confirmed by the matching per-series `latest_date`/`latest_value` entries in `data/processed/DRC_numerical_data_daily_metadata.json`. The apparent 12–15 August rows are malformed fallback extraction (for example, 1 case paired with a death total), so they are not reliable anchors. |
| Uganda | 2026-07-28 | 20 | 2 | `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and `data/processed/uganda/numerical_data_uganda_metadata.json`, the latest dashboard snapshot. |

The descriptive confirmed-case CFRs are `2,128 / 4,566 = 0.466` (46.6%) in
DRC and `2 / 20 = 0.100` (10.0%) in Uganda. They are confirmation-dependent,
right-censored ratios, not direct measures of reporting completeness.

## Evidence and applied benchmarks

### Frozen repository evidence

* **Case ascertainment in DRC.** `data/context-summaries/context_summary.json`
  reports 32.4% of confirmed infections detected through contact follow-up and
  only 68.8% of validated suspected cases investigated on 7 August. It also
  records incomplete laboratory-result reporting in North Kivu and no Tshopo
  laboratory data that day, absconding cases, insecurity, mobility and
  incomplete investigation of community deaths. The same summary reports that
  only 6 of 19 Tshopo control points were active on 11 August (32%) with 57%
  reporting completeness, and 7 of 20 on 12 August (35%). These gaps push
  case reporting downward and make geography-specific completeness highly
  heterogeneous.
* **Death ascertainment in DRC.** The context summary reports 55.4% of
  confirmed deaths outside designated facilities through 2 August and 67.3%
  on 5 August. Ituri IPC/burial reporting covered only 10 of 29 health zones
  on 7 August (`10/29 = 0.345`), and a retrospective Mongbwalu review found
  45 unnotified community deaths in addition to 57 hospital deaths. Delayed
  confirmation and resistance around death reporting lower death capture,
  although deaths are still more visible than non-fatal infections.
* **Reconciliation is not permanent loss.** The same context file documents
  repeated national/provincial harmonisation and retrospective batch
  additions. This is direct evidence that the latest tally is incomplete as
  of the issue date, but it is used to widen the permanent-miss distribution,
  not added mechanically to underreporting.
* **Uganda.** The latest dashboard values give 821 completed follow-ups among
  831 listed contacts (`821/831 = 0.988`), zero active contacts, 20 confirmed
  cases and two deaths. `data/npi-summaries/npi_summary.json` further records
  that all identified contacts completed follow-up, with no active contact
  remaining, while alert and mortality surveillance continued. This supports
  high capture within known chains but cannot measure a wholly unrecognised
  importation or short chain.
* **Residual border exposure.** The mobility README and
  `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv`
  provide seven observed Uganda-bound PoEs and 4,357 mean daily passengers
  (`448+566+131+264+1,308+593+1,047`). They are non-exhaustive static means,
  not a current incidence denominator; they justify only the lower Ugandan
  reporting-rate tail.

### External population-level calibration

* The [ECDC modelling-evidence appraisal, 17 June 2026](https://www.ecdc.europa.eu/en/publications-data/overview-available-modelling-evidence-inform-scale-and-potential-spread) reports one early-outbreak cumulative-infection multiplier of 3.0–10.2 as of 13 June (90% credible interval), equivalent to case reporting rates `1/10.2 = 0.098` to `1/3.0 = 0.333`. ECDC warns that estimates remain highly uncertain because multiple trajectories fit the surveillance data. I use this only to calibrate the low DRC case-reporting tail, not as a current multiplier.
* The [WHO Disease Outbreak News, 16 May 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON602) reports historical BDBV CFRs of about 30–50%. DRC's 46.6% confirmed-case CFR is within that range, so it tempers the central case undercount; it is weak evidence because outcome delay, case mix, care and death detection differ. Uganda's numerator of two deaths is far too small for CFR calibration.

## Synthesis, arithmetic and implied totals

I elicited one correlated reporting-rate distribution per country and metric,
shown as `(p05, p25, p50, p75, p95)`. Overlapping signals are judged together,
not multiplied as if independent. Death and case distributions are separate.

| country / metric | signal synthesis and net direction | reporting-rate quantiles |
|---|---|---|
| DRC cases | The early ECDC multiplier, incomplete contact/suspect investigation, laboratory/reporting gaps, access barriers and mobility support a low lower tail. The current CFR `0.466` limits the central shortfall; at the median joint rates, the implied CFR is `0.466 × 0.330 / 0.500 = 0.308`, close to WHO's 30% lower historical reference. | **0.160, 0.240, 0.330, 0.420, 0.540** |
| DRC deaths | The out-of-facility shares, low burial/IPC reporting completeness and retrospective community-death finding lower reporting. Visibility of deaths relative to non-fatal infections raises their central reporting rate above cases; harmonisation inflates uncertainty rather than the central permanent miss. | **0.280, 0.400, 0.500, 0.620, 0.740** |
| Uganda cases | Near-complete follow-up of listed contacts and the no-new-linked-case period support high reporting. The small event and non-exhaustive, porous-crossing context leave an unrecognised-importation/short-chain tail. | **0.750, 0.850, 0.930, 0.970, 0.990** |
| Uganda deaths | Death visibility plus follow-up and continuing mortality surveillance support still higher reporting than for cases. With only two reported deaths, one unknown event remains materially important, hence the lower tail. | **0.850, 0.930, 0.980, 0.992, 0.995** |

The CSV uses exact transformations before display rounding:

`underreporting_rate = 1 - reporting_rate`

`underreporting_factor = 1 / reporting_rate`

Quantile order reverses for these decreasing transforms. For example, DRC
case-factor p05 is `1 / 0.540 = 1.852`, its median is `1 / 0.330 = 3.030`,
and p95 is `1 / 0.160 = 6.250`.

Implied true totals are context only, not forecasts: at the medians, DRC has
`4,566/0.330 = 13,836` cases and `2,128/0.500 = 4,256` deaths; Uganda has
`20/0.930 = 21.5` cases and `2/0.980 = 2.04` deaths. The DRC 90% contextual
ranges are 8,456–28,538 cases and 2,876–7,600 deaths; Uganda's are 20.2–26.7
cases and 2.01–2.35 deaths.

The principal uncertainty is distinguishing permanently unobserved events from
late capture in incomplete, harmonising DRC data flows; national rates conceal
large province/health-zone differences. Uganda's small denominator means an
unrecognised case or death changes the rate markedly despite strong surveillance
of the recognised chain.

## Self-check

`forecasts/underreporting/2026-08-18_full.csv` has the required ten-column
header, no horizon columns and 12 data rows (six per country). Every reporting
rate is in `(0,1]`, every underreporting rate in `[0,1)`, and every factor is
at least one. Each row is ordered `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`.
Within each country/metric, every underreporting-rate and factor bound is the
reversed-quantile transform of the reporting-rate bound before rounding; rates
are displayed to three decimals and factors to two, so identities hold within
rounding. Cases and deaths differ in every country because the evidence and
mechanisms differ, as documented above.
