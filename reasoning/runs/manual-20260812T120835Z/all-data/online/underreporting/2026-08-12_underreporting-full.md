# 2026-08-12 underreporting nowcast — Full / online / all-data

## Scope, countries and anchors

This is a present-state estimate of the **permanent** surveillance shortfall,
not a prediction of future transmission, counts, spillover, or administrative
backfill. `reporting_rate` is reported confirmed events divided by eventual
true events as of the country anchor. A record that occurred but will appear in
later harmonisation is a reporting delay, not a permanent miss; the documented
reconciliation therefore widens uncertainty rather than adding mechanically to
the undercount.

The task-defined affected-country set is **DRC and Uganda**. DRC remains
active: `data/spread-summaries/spread_summary.json` has country status
`active` and last confirmed case date 2026-08-09. Uganda is included as the
task-defined cross-border affected country. Its dashboard's last reported case
series date is 2026-07-28 and its reported event completed the no-new-case
period; this is ascertainment of that cross-border event, not an assertion of
continuing Ugandan transmission. France's single imported recovered case and
medical-evacuation-only events elsewhere are excluded because neither is
ongoing local transmission.

`forecast_date` is 2026-08-12 (issue time 2026-08-12T15:46:48Z).

| country | anchor_date | confirmed cases | confirmed deaths | source and reconciliation |
|---|---:|---:|---:|---|
| DRC | 2026-08-10 | 4,449 | 2,061 | `data/processed/DRC_numerical_data_daily_metadata.json`: the authoritative national-source entries give these latest dated values. The merged `DRC_numerical_data_daily.csv` ends on 8 August (4,209, 1,916), an older merge, so it is not the anchor. |
| Uganda | 2026-07-28 | 20 | 2 | `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and metadata; the recorded event has 15 imported plus five local cases. |

The DRC crude confirmed-case CFR is `2,061 / 4,449 = 0.463` (46.3%); the
Ugandan ratio is `2 / 20 = 0.100` (10.0%). Both are descriptive,
confirmation-dependent and right-censored ratios, not direct ascertainment
estimators.

## Evidence and calibration

### Repository evidence

* **DRC case-detection gaps:** `data/context-summaries/context_summary.json`
  reports national contact follow-up of 83.4% on 7 August (Haut-Uele 50.1%,
  North Kivu 77.1%, Ituri 88.8%), 32.4% of confirmed infections detected
  through contact follow-up, and 68.8% of validated suspects investigated.
  The newer national figure in `data/npi-summaries/npi_summary.json` is 84.6%
  on 8 August (Ituri 87.7%, North Kivu 80.2%, Haut-Uele 76.1%). These are
  overlapping coverage signals, not independent percentages to multiply.
* **DRC death and access signals:** the context and acceptance summaries report
  that 55.4% of confirmed deaths through 2 August, and 67.3% on 5 August,
  occurred outside care facilities. Ituri burial/IPC reporting covered only
  10 of 29 health zones on 7 August (`10/29 = 0.345`). The same sources record
  mistrust/refusal, delayed care seeking, insecurity and disrupted access.
  A retrospective Mongbwalu review found 45 community deaths in addition to
  57 hospital deaths in the stated early review, evidence that death detection
  can miss community events.
* **DRC results and reconciliation:** the context summary records incomplete
  laboratory-result reporting in North Kivu and no laboratory or burial-pillar
  data from Tshopo at the August cut, along with absconding cases and suspected
  community deaths still being integrated or investigated. Repeated national/
  provincial harmonisation, especially the large batch changes, shows delayed
  capture and makes the permanent-miss estimate uncertain, not automatically
  larger.
* **Uganda follow-up:** the latest dashboard snapshot gives 821 completed
  follow-ups among 831 listed contacts (`821/831 = 0.988`), 20 confirmed cases,
  two deaths and no active admissions. Its case series has no additions after
  21 June through the 28 July anchor. NPI/effectiveness summaries document
  completed follow-up and the no-new-case surveillance period. This supports
  high capture among recognised chains but cannot observe an unrecognised chain.
* **Mobility:** `data/processed/README_bdbv2026_mobility_data.md` and
  `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv`
  give seven observed Uganda-bound PoEs and 4,357 mean daily passengers
  (`448+566+131+264+1,308+593+1,047`). They are static, non-exhaustive PoE
  observations, not a daily current denominator; they justify a residual
  Ugandan missed-importation tail.

### Applied external population-level benchmarks

* The [ECDC modelling-evidence appraisal (17 June 2026)](https://www.ecdc.europa.eu/en/publications-data/overview-available-modelling-evidence-inform-scale-and-potential-spread)
  reports one early-outbreak model's 13 June cumulative-infection multiplier of
  3.0--10.2 (90% credible interval), equivalent to reporting rates
  `1/10.2 = 0.098` to `1/3.0 = 0.333`. ECDC cautions that aggregate early
  surveillance and later revisions make the estimates strongly
  assumption-dependent. This only calibrates the DRC case lower tail; it is
  not a current multiplier.
* The [WHO Disease Outbreak News (16 May 2026)](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON602)
  gives past BDBV CFRs of about 30--50%. DRC's reported 46.3% ratio near that
  broad range tempers the central case undercount. This is weak calibration:
  outcome delay, case mix and care differ, and it does not identify death
  reporting. Uganda's two-death denominator is too small for CFR calibration.

## Elicitation and arithmetic

I elicited one correlated reporting-rate distribution per country and metric,
shown as `(p05,p25,p50,p75,p95)`. Related signals are synthesized
judgementally, rather than multiplied as independent observations. The CSV is
generated by exact pre-rounding transforms:

`underreporting_rate = 1 - reporting_rate`

`underreporting_factor = 1 / reporting_rate`

The transformations reverse quantile order. For example, DRC case-factor p05
is `1 / r_p95 = 1/0.520 = 1.923`, and p95 is
`1 / r_p05 = 1/0.180 = 5.556`.

| country / metric | signal synthesis and directional interpretation | reporting-rate quantiles |
|---|---|---|
| DRC cases | ECDC's early `r=0.098--0.333` supports a low tail. The current 84.6% follow-up, 32.4% detection through follow-up, 68.8% suspect investigation, incomplete provincial results, access barriers, displacement and mobility support persistent missed infections. `CFR=2,061/4,449=0.463`, near the historical range, raises the median above the early benchmark. | **0.180, 0.260, 0.340, 0.420, 0.520** |
| DRC deaths | The 55.4--67.3% out-of-facility confirmed-death share, `10/29=0.345` burial/IPC reporting coverage, retrospective community-death finding and access/acceptance barriers lower death reporting. Deaths are more visible than non-fatal cases, so central death reporting is higher; late harmonisation is not treated as permanent loss. | **0.300, 0.430, 0.520, 0.630, 0.740** |
| Uganda cases | `821/831=0.988` completed listed-contact follow-up and the no-new-case period support high capture. Static exposure of 4,357 passengers/day at observed PoEs is non-exhaustive, and informal crossings plus the small event leave a missed imported/short-chain lower tail. | **0.760, 0.860, 0.930, 0.970, 0.990** |
| Uganda deaths | The same high follow-up and visibility of deaths support higher reporting than Uganda cases. The two reported deaths leave a non-negligible lower tail, but the repository does not show a DRC-like community-death or burial-reporting gap. | **0.860, 0.940, 0.980, 0.992, 0.995** |

## Implied totals and uncertainty (context only)

These totals explain the rates; they are not future-count forecasts. Median
implied true totals are DRC cases `4,449/0.340 = 13,085`, DRC deaths
`2,061/0.520 = 3,964`, Uganda cases `20/0.930 = 21.5`, and Uganda deaths
`2/0.980 = 2.04`. The rate-derived 90% contexts are 8,556--24,717 DRC cases,
2,785--6,870 DRC deaths, 20.2--26.3 Uganda cases, and 2.01--2.33 Uganda deaths.

The dominant DRC uncertainty is separating permanently unobserved events from
late capture in incomplete, harmonising provincial flows; national averages
also conceal major geographic access differences. Uganda's event is small, so
one unrecognised infection or death changes the rate appreciably despite strong
follow-up of contacts that were already listed.

## Output checks

`forecasts/underreporting/2026-08-12_full.csv` has the specified ten-column
header, no horizon columns and 12 data rows (six per country). Every reporting
rate is in `(0,1]`, every underreporting rate in `[0,1)`, and every factor is
at least one. Each row is ordered `lo90 <= lo50 <= median <= hi50 <= hi90`.
For every country/metric, underreporting-rate and factor bounds are reversed-
quantile transforms of the reporting-rate bounds before rounding; rates are
shown to three decimals and factors to two, so identities hold within rounding.
