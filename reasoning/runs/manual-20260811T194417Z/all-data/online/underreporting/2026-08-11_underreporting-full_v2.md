# 2026-08-11 underreporting nowcast — Full / online / all-data (v2)

## Scope, issue date, and anchor

This is a present-state estimate of the **permanent** ascertainment shortfall,
not a forecast of future counts, transmission, spillover, or administrative
backfill. `reporting_rate` is reported confirmed events divided by eventual
true events as of the country-specific anchor. A later reconciliation of an
already captured event is excluded from the permanent shortfall.

The task-defined affected-country set is **DRC and Uganda**. DRC has ongoing
reported transmission: `data/spread-summaries/spread_summary.json` records 89
new confirmed cases on 7 August and an active national outbreak. Uganda is
included as the task-defined cross-border affected country; its recorded event
included 15 imported and five locally linked confirmed cases. The spread
summary says Uganda declared that event over on 28 July, so this is an
ascertainment nowcast of its completed cross-border event, not a claim of
ongoing local transmission. France's one imported recovered case and medical
evacuations managed in Germany are excluded: neither represents ongoing local
transmission in that country.

`forecast_date` is 2026-08-11 (the run date; frozen issue time
2026-08-11T20:16:00Z). The newest reliable repository count anchors are:

| Country | anchor_date | confirmed cases | confirmed deaths | source and arithmetic |
|---|---:|---:|---:|---|
| DRC | 2026-08-09 | 4,381 | 2,011 | last populated case/death values in `data/processed/DRC_numerical_data_daily.csv`; `DRC_numerical_data_daily_metadata.json` gives the matching INRB/INSP series dates and values |
| Uganda | 2026-07-28 | 20 | 2 | `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and metadata; 15 imported plus five local cases |

The DRC reported crude confirmed-case CFR is `2,011 / 4,381 = 0.459`
(45.9%); Uganda's is `2 / 20 = 0.100` (10.0%). These are descriptive,
right-censored ratios, not direct estimators of either death reporting or case
reporting.

## Evidence and calibration

### Repository surveillance and context evidence

* `data/context-summaries/context_summary.json` reports DRC contact follow-up
  of 83.4% on 7 August (Haut-Uele 50.1%, North Kivu 77.1%, Ituri 88.8%), only
  32.4% of confirmed infections detected through contact follow-up, and 68.8%
  of validated suspects investigated. `data/npi-summaries/npi_summary.json`
  gives the newer 8 August national follow-up figure of 84.6% (Ituri 87.7%,
  North Kivu 80.2%, Haut-Uele 76.1%). These are signals of incomplete chain
  detection, not independent samples to multiply.
* The same context summary reports incomplete laboratory-result reporting in
  North Kivu and no laboratory or burial-pillar data from Tshopo as of 7
  August, while its data-quality summary cautions that counts remain subject
  to harmonization, reclassification, and batch reporting. These widen the
  lower reporting-rate tail but are not treated as permanent misses by
  themselves.
* DRC death-specific evidence is stronger: 55.4% of confirmed deaths through
  2 August occurred outside treatment facilities, 67.3% on 5 August; Ituri
  burial-pillar reporting covered only 10 of 29 health zones on 7 August
  (`10/29 = 0.345`). The context and acceptance summaries also document
  refusal of death-surveillance and safe-burial activities, mistrust, delayed
  care-seeking, insecurity, and disrupted access. These jointly support
  material permanent death under-ascertainment, but are overlapping signals
  and are not multiplied.
* `data/processed/README_bdbv2026_mobility_data.md` and
  `cross_border__poe_passengers__static.csv` give 4,357 mean daily
  Uganda-bound passengers across seven observed points of entry. This is a
  static exposure covariate (not an exhaustive border denominator) that
  supports a residual Ugandan missed-importation tail.
* Uganda's numerical series shows 821 of 831 listed contacts completed
  follow-up (`821/831 = 0.988`), with no new reported cases at the 28 July
  dashboard anchor. The NPI and effectiveness summaries record completion of
  all identified contacts' follow-up and intensive surveillance through the
  42-day no-new-case period. This supports substantially higher reporting than
  DRC, though a small event and porous crossings preclude perfect ascertainment.

### Applied external population-level benchmarks

* [ECDC's 17 June 2026 modelling-evidence appraisal](https://www.ecdc.europa.eu/en/publications-data/overview-available-modelling-evidence-inform-scale-and-potential-spread)
  reports one model's 13 June cumulative-infection multiplier of 3.0--10.2
  (90% credible interval), equivalent to reporting rates of `1/10.2 = 0.098`
  to `1/3.0 = 0.333`. ECDC explicitly describes the estimates as highly
  uncertain. It is used only as an early-outbreak lower-tail calibration for
  DRC cases; it is not carried forward mechanically to 9 August.
* [WHO's 17 July 2026 Disease Outbreak News](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON613)
  gives historical BDBV CFRs of 50% in DRC (2012) and 30% in Uganda (2007).
  DRC's 45.9% reported crude CFR is close to the DRC benchmark, so it argues
  against making very low case reporting the central estimate. Uganda's 10%
  ratio has a denominator of only two deaths and is not used to infer a rate.

## Distribution elicitation

The following are direct elicited reporting-rate quantiles `(p05, p25, p50,
p75, p95)`. They synthesize correlated evidence; no input percentages are
combined as if independent measurements. The latest national follow-up signal
and the high DRC observed CFR move the central DRC case rate above the early
ECDC benchmark's upper endpoint, while geographic gaps retain its low tail.

| Country / metric | signals, arithmetic, and net direction | reporting-rate quantiles |
|---|---|---|
| DRC cases | ECDC's early `r=0.098--0.333` range supports a low tail. The current 84.6% contact follow-up, 32.4% detection through follow-up, 68.8% suspect investigation, incomplete provincial data, access barriers, and mobility/displacement support persistent missed out-of-network infections. The anchor `CFR=2011/4381=0.459`, near the 0.50 historical benchmark, tempers the median. | **0.180, 0.260, 0.340, 0.420, 0.520** |
| DRC deaths | `0.554` of confirmed deaths occurred outside facilities; burial-pillar coverage was `10/29=0.345`; access, acceptance, and security barriers are directionally consistent with missed community deaths. Deaths are more salient than mild infections, so reporting is higher than for cases. | **0.300, 0.430, 0.520, 0.630, 0.740** |
| Uganda cases | `821/831=0.988` completed listed-contact follow-up and the 42-day no-new-case surveillance period support high capture. Static 4,357-passenger/day observed-PoE exposure and unofficial crossings justify a missed-importation/community-event lower tail. | **0.760, 0.860, 0.930, 0.970, 0.990** |
| Uganda deaths | The same high-completion evidence plus the visibility of deaths supports higher reporting than for cases. The two reported deaths make the lower tail deliberately non-negligible, but no current repository evidence indicates a DRC-like community-death gap. | **0.860, 0.940, 0.980, 0.992, 0.995** |

For each distribution, the CSV uses exact pre-rounding transforms:
`underreporting_rate = 1 - reporting_rate` and
`underreporting_factor = 1 / reporting_rate`. Their quantile order reverses:
for example DRC cases p05 factor is `1 / 0.520 = 1.92`, while p95 factor is
`1 / 0.180 = 5.56`.

## Context-only implied totals and uncertainty

Median implied true totals are DRC cases `4,381/0.340 = 12,885`, DRC deaths
`2,011/0.520 = 3,867`, Uganda cases `20/0.930 = 21.5`, and Uganda deaths
`2/0.980 = 2.04`. The corresponding 90% contexts are 8,425--24,339 DRC
cases, 2,718--6,703 DRC deaths, 20.2--26.3 Uganda cases, and 2.01--2.33
Uganda deaths. These figures only explain rate interpretation; they are not
forecasts of future totals.

The dominant uncertainty is distinguishing permanently missed events from
late consolidated records, especially in DRC's incomplete provincial flows.
National aggregates conceal heterogeneous access and security conditions.
Uganda's very small denominator means a single unobserved event changes the
rates appreciably, despite strong documented follow-up.

## Output checks

`forecasts/underreporting/2026-08-11_full_v2.csv` has the specified ten-column
header and 12 data rows (six per country), with no horizon column. Every
reporting rate is in `(0,1]`, every underreporting rate is in `[0,1)`, and
every factor is at least one. Each row is ascending
`lo90 <= lo50 <= median <= hi50 <= hi90`; country and metric differences are
the evidence-based ones above. Cross-quantity identities hold before rounding
for the median and all bounds; displayed values use three decimals for rates
and two decimals for factors.
