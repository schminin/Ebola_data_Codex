# 2026-08-11 underreporting nowcast — Full / online / all-data

## Scope and anchor

This is a present-state estimate of the **permanent** ascertainment shortfall in
the reported cumulative confirmed tally, not a prediction of cases, deaths,
transmission, spillover, or later administrative backfill.  `reporting_rate`
means reported confirmed count / eventual true count.  A late-reported,
subsequently confirmed event is not counted as permanently missed here.

The task-defined affected-country set is **DRC and Uganda**. DRC has sustained
ongoing transmission. Uganda is retained because it is the task-defined
cross-border affected country and has a local transmission event in its current
outbreak record, even though the national dashboard reports no new cases during
the completed 42-day period. France's single recovered imported case and the
two medically evacuated cases treated in Germany are excluded: they are not
countries with ongoing local transmission, and do not represent separate
national outbreaks.

The country-specific anchors are the newest reliable repository counts:

| Country | anchor_date | reported confirmed cases | reported confirmed deaths | calculation |
|---|---:|---:|---:|---|
| DRC | 2026-08-09 | 4,381 | 2,011 | last populated values in `data/processed/DRC_numerical_data_daily.csv`; source metadata identifies these as the latest values in the INSP/INRB series |
| Uganda | 2026-07-28 | 20 | 2 | `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and its metadata; 15 imported and 5 local cases are reported |

The DRC crude confirmed CFR at its anchor is `2,011 / 4,381 = 0.459`
(45.9%). Uganda's is `2 / 20 = 0.100` (10.0%). These are descriptive,
right-censored confirmed-case CFRs, not direct death-ascertainment estimators.
In particular, active DRC cases may still have unresolved outcomes and counts
are subject to reclassification, so it would be invalid to mechanically infer
case ascertainment by dividing these CFRs by a historical CFR.

## Evidence used

### Primary outbreak data and current surveillance context

* The two processed numerical series above are the count source. The DRC
  metadata gives the underlying INSP/INRB series, its 9 August latest dates and
  values. Uganda metadata gives the dashboard date and the same 20 confirmed
  cases.
* `data/context-summaries/context_summary.json` (INSP, WHO AFRO and Africa CDC
  source histories) reports, through 7 August: national contact follow-up
  83.4% (Ituri 88.8%, North Kivu 77.1%, Haut-Uele 50.1%); only 32.4% of
  confirmed infections found through contact follow-up; 68.8% of validated
  suspects investigated; and incomplete laboratory reporting in North Kivu
  with no Tshopo laboratory data. These are incomplete-detection signals,
  rather than measurements of the final reporting rate.
* The same summary reports 55.4% of confirmed deaths outside treatment centres
  through 2 August and 67.3% on 5 August, while Ituri burial-pillar reporting
  covered 10 of 29 health zones (`10 / 29 = 34.5%`) on 7 August (46.8% on 4
  August). It also documents refusal of post-mortem swabbing/safe burials,
  insecurity, care-seeking delay, escapes from isolation, and provisional/
  harmonized reporting. Those observations support incomplete permanent death
  capture, even though a death is generally more visible than a non-fatal case.
* `data/web_research/acceptance_summary.json` and
  `data/web_research/effectiveness_summary.json` provide the supporting
  qualitative evidence: trust barriers and burial refusal, ongoing access and
  workforce disruption, and the late high share of cases outside known contact
  lists. Their source histories were reviewed rather than used as count data.
* The mobility review
  (`data/processed/README_bdbv2026_mobility_data.md`) and the associated
  seven-PoE vector report 4,357 mean daily Uganda-bound passengers across the
  observed crossings. This is a static exposure covariate, not a case-count
  denominator. It supports continued Ugandan importation exposure but does not
  by itself lower Uganda's ascertainment rate.
* For Uganda, the repository's effectiveness summary records intensive
  surveillance through the 42-day no-new-case period, 821 of 831 listed
  contacts completing follow-up (`821 / 831 = 98.8%`), all identified contacts
  completing institutional quarantine/21-day follow-up without onward
  transmission, and pre-existing treatment and response capacity. The residual
  possibility is therefore missed infection or an unobserved border event, not
  a broad known-contact surveillance failure.

### Applied external calibration benchmarks

Two high-level public, non-operational benchmarks were used to calibrate the
DRC case distribution, not as substitute outbreak counts.

* The [ECDC modelling-evidence appraisal](https://www.ecdc.europa.eu/en/publications-data/overview-available-modelling-evidence-inform-scale-and-potential-spread)
  (17 June 2026) reported one model's 13 June cumulative infection multiplier
  of 3.0--10.2 (90% credible interval). The equivalent reporting-rate range is
  `1/10.2 = 0.098` to `1/3.0 = 0.333`. ECDC cautioned that outbreak-size
  estimates were highly uncertain. It is an early-outbreak tail benchmark,
  not an estimate mechanically carried forward to 9 August.
* The [WHO Disease Outbreak News](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON613)
  (17 July 2026) reports historical BDBV CFRs of 30% (Uganda, 2007) and 50%
  (DRC, 2012). This provides a severity check: DRC's 45.9% reported crude CFR
  is close to the 50% historical reference, so it does **not** independently
  justify a still lower current case reporting rate. Uganda's 10% crude CFR is
  not interpreted as under-reporting evidence; it is based on only two
  confirmed deaths and differs in case mix and outcomes. The WHO document also
  describes the 20 Ugandan confirmed cases, five local linked cases, and the
  42-day enhanced-surveillance process.

## Triangulation and distribution elicitation

The five entries in each reporting-rate row below are the elicited 5th, 25th,
50th, 75th and 95th percentiles. This is a structured evidence synthesis, not
a claim that the listed operational measures are independent samples. The
case benchmark sets the DRC central scale; the surveillance and access signals
move mass toward lower reporting and widen its lower tail; the observed CFR
prevents treating that tail as the central estimate. Death distributions use
the death-specific community/burial evidence and are intentionally distinct.

| Country / metric | signals and arithmetic | net interpretation | reporting-rate quantiles (p05, p25, p50, p75, p95) |
|---|---|---|---|
| DRC cases | WHO-reported 2--4x scale benchmark corresponds to `r = 1/f = 0.25--0.50`; the earlier ECDC 3.0--10.2x range corresponds to `0.098--0.333`. Current follow-up is 83.4%, but detection through follow-up is only 32.4%, validated-suspect investigation is 68.8%, and 9/10 Bunia ETC admissions reported in the evidence summary were not previously listed contacts. The anchor CFR is `2011/4381 = 45.9%`, near the historical 50% DRC BDBV benchmark. | Persistent out-of-network detection, access/security/trust barriers and incomplete laboratory flows support more missed cases than the WHO 2--4x central band alone; later surveillance scale-up and the CFR comparison temper the median and retain a 0.50 upper reporting tail. | **0.180, 0.250, 0.320, 0.400, 0.500** |
| DRC deaths | `55.4%` of confirmed deaths occurred outside treatment centres; burial reporting is `10/29 = 34.5%` health-zone coverage; post-mortem/swab and safe-burial refusal persists. These measures cannot be multiplied—one concerns where confirmed deaths occurred and one the reporting pillar's coverage—but together identify a large community-death ascertainment gap. Confirmed deaths are more salient to households/responders than mild cases. | Death reporting is higher than case reporting but materially below complete; community deaths and weak burial data create the 0.30 lower tail. | **0.300, 0.420, 0.500, 0.600, 0.720** |
| Uganda cases | `821/831 = 98.8%` listed contacts completed follow-up; all identified contacts completed institutional quarantine/21-day follow-up, and the 42-day no-new-case period was completed. Reported count is 20, of which 5 are local linked cases. Static border exposure of 4,357 daily observed-PoE passengers and porous/unofficial crossings mean this cannot support `r = 1`. | Strong complete-chain detection warrants a high central rate; a low-probability missed importation/community-event tail widens p05 to 0.75. | **0.750, 0.850, 0.920, 0.960, 0.985** |
| Uganda deaths | Same follow-up evidence plus the clinical salience of deaths; only `2/20` confirmed deaths makes precision limited. No repository signal indicates a contemporaneous community-death or burial reporting failure comparable to DRC. | Death reporting is slightly more complete than case reporting, but not assumed perfect because a small, cross-border-exposed event can miss a fatal infection. | **0.850, 0.930, 0.970, 0.990, 0.998** |

## Derived quantities and context-only corrected totals

For every country/metric, CSV quantities are exact monotone transforms before
rounding: `underreporting_rate = 1 - reporting_rate` and
`underreporting_factor = 1 / reporting_rate`. Thus factor percentiles reverse
the reporting-rate percentile: for example DRC cases have p05 factor
`1 / 0.500 = 2.00` and p95 factor `1 / 0.180 = 5.56`.

Median implied true totals (provided only to make the rate estimates
interpretable) are: DRC cases `4,381 / 0.320 = 13,691`, DRC deaths
`2,011 / 0.500 = 4,022`, Uganda cases `20 / 0.920 = 21.7`, and Uganda deaths
`2 / 0.970 = 2.1`. Corresponding 90% true-total contexts are DRC cases
8,762--24,339 and deaths 2,793--6,703; Uganda cases 20.3--26.7 and deaths
2.0--2.35. These are not forecasted future counts.

## Checks and main uncertainty

`forecasts/underreporting/2026-08-11_full.csv` has 12 data rows: six each for
DRC and Uganda, with the required header and no horizon column. All reporting
rates are in `(0,1]`, all underreporting rates in `[0,1)`, and all factors are
at least one. Within each country/metric, the three rows are quantile-consistent
under the transformations above (allowing the specified rate/factor rounding),
and each row is ordered `lo90 <= lo50 <= median <= hi50 <= hi90`.

The largest uncertainties are the distinction between permanent missed events
and pending reconciliation, geographic heterogeneity masked by national
aggregates, unknown classification of community deaths without swabbing, and
the fact that the ECDC scale estimate was early in a fast-changing response.
Uganda's small denominator means even one missed event would move its rate
substantially; it is nonetheless separated from DRC because its documented
contact completion and no-new-case surveillance are much stronger.
