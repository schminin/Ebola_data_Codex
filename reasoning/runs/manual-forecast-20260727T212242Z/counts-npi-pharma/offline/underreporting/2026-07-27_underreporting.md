# 2026-07-27 Bundibugyo Ebola underreporting nowcast (offline)

## Scope and anchors

This is a present-state estimate of permanent ascertainment, not a forecast of
future counts or a projection of reporting backfill.  `forecast_date` is
2026-07-27, supplied by the run context.  I include DRC and Uganda, as directed
by the task's definition of currently affected countries.  DRC's latest
official-INSP-derived numerical observation is **2026-07-25: 3,200 confirmed
cases and 1,405 confirmed deaths**.  Uganda's latest dashboard numerical
observation is **2026-07-21: 20 confirmed cases and 2 deaths**.  Thus the
country-specific anchors in the CSV are 2026-07-25 and 2026-07-21,
respectively.

Germany is excluded: `data/npi-summaries/npi_summary.json` describes a
humanitarian worker medically evacuated from DRC, rather than German onward
transmission.  No other country is included as having ongoing reported
transmission.  In particular, this assessment does not turn a medevac-only
case into an affected-country epidemic.

## Repository evidence read

* `data/processed/DRC_numerical_data_daily.csv`, row dated 2026-07-25, supplies
  the DRC counts (3,200, 1,405), plus 340 cumulative suspected cases, 773 in
  isolation, and 12,010 suspected cases under investigation.  Its accompanying
  `DRC_numerical_data_daily_metadata.json` identifies these as the latest
  2026-07-25 INSP series values.  The same CSV has 91 cumulative suspected
  deaths at 2026-07-11, but no current suspected-death value after that date.
* `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, row dated
  2026-07-21, supplies Uganda's 20 cases, 2 deaths, 594 verified alerts from
  604 total alerts, 821 contacts completing follow-up from 831 listed, 0 active
  contacts, 2,482 persons tested, 15 imported and 5 local cases.  Its metadata
  identifies 2026-07-21 as the dashboard as-of date.  The case series
  (`data/processed/uganda/numerical_data_uganda_cases.csv`) remains cumulative
  at 20 through that date.
* `data/npi-summaries/npi_summary.json` is the newest available qualitative
  summary.  For DRC it records active/retrospective case and community-death
  finding, contact follow-up and mortality surveillance; 16 diagnostic
  laboratories/testing units by 19 July; safe-and-dignified-burial activity;
  and a 31 May suspension of deployment to Nizi and Bambu because of
  insecurity.  For Uganda it records digital contact tracing and completed
  follow-up, enhanced nationwide swabbing/reporting of non-trauma deaths, and
  screening at official and unofficial border crossings.  Its source histories
  cite INSP, WHO AFRO, and/or Africa CDC for these statements.
* `data/pharma-summaries/pharma_summary.json` records DRC treatment-capacity
  expansion (about 841 beds across 22 facilities by 19 July) and a Kampala ETU
  with 84 beds by 14 June.  This is supportive access evidence, not a measure
  of detection probability.

`rg --files` found no `data/context-summaries/`, `data/spread-summaries/`,
`data/web_research/`, or prior `reasoning/<date>_underreporting.md` input in
this isolated repository.  I therefore used no external data and no external
BDBV case-fatality benchmark.

## CFR check and interpretation

The reported CFRs, calculated from the anchored values, are:

* DRC: 1,405 / 3,200 = 0.4390625 = **43.9%**.
* Uganda: 2 / 20 = **10.0%**.

There is no repo-cited expected BDBV CFR band with which to compare either
number.  Consequently these observed CFRs are recorded but carry **no
directional CFR calibration weight** in this nowcast; treating either as proof
of missed mild cases would require an outside benchmark, which the task
prohibits.  The small Ugandan denominator is an additional reason not to infer
ascertainment from its CFR.

## Per-country, per-metric synthesis

### DRC cases

The 31 May security-related suspension in Nizi and Bambu, no supplied DRC
contact-completion percentage, and continued 12,010 under-investigation
records are signals of incomplete reach and delayed classification, pulling
case reporting below complete ascertainment and widening the lower tail.
Conversely, active case finding/retrospective review, 16 testing units, and
expanded treatment access pull toward materially better capture than an
unreached epidemic.  The under-investigation total is **not** added to true
cases: it has no test result or final classification and is chiefly a possible
backfill/denominator-harmonisation issue, whereas this output targets cases
never captured.  Combined judgement: reporting-rate percentile knots
(5th, 25th, 50th, 75th, 95th) = **(0.35, 0.45, 0.55, 0.65, 0.75)**.

### DRC deaths

The same security/access limitation and the stale 91 suspected deaths on 11
July leave a credible missed-death tail; their ultimate status is unknown, so
they are not counted as Ebola deaths.  Mortality surveillance, retrospective
community-death review, and safe-and-dignified-burial/post-mortem activity
make death capture more complete than case capture.  The repository supplies
no community-death share and no unsafe-burial percentage, so neither is
invented or given a numerical contribution.  Combined judgement: reporting
rate knots = **(0.55, 0.63, 0.70, 0.78, 0.85)**.

### Uganda cases

The current dashboard shows 594/604 alerts verified = **0.9834** and
821/831 contacts completing follow-up = **0.9880**, with zero active contacts
and 2,482 persons tested.  The qualitative summary independently documents
digital tracing, quarantine, and official/unofficial-border screening.  These
support high capture.  They do not prove capture of every mild, unlinked, or
informally crossing infection, and the small 20-case denominator leaves a
meaningful tail; 15/20 reported cases are imported, which makes the border
and exposure-history dependence especially relevant.  Combined judgement:
reporting-rate knots = **(0.70, 0.82, 0.90, 0.95, 0.98)**.

### Uganda deaths

Enhanced nationwide non-trauma-death swabbing/reporting, intensive tracing,
and only two reported deaths support still higher death reporting than case
reporting.  There is no supplied community-death share, unsafe-burial measure,
or death-test backlog.  The very small death count prevents a claim of perfect
ascertainment, so the lower tail remains deliberately broad.  Combined
judgement: reporting-rate knots = **(0.75, 0.86, 0.93, 0.97, 0.99)**.

## Arithmetic, transformations, and implied totals

For each percentile knot `r`, reporting rate is `r`; underreporting rate is
`1 - r`; and underreporting factor is `1 / r`.  Because both latter transforms
decrease as `r` rises, their 5th percentile comes from the reporting-rate 95th
percentile, their 25th from the reporting 75th, and so on.  Examples of the
hand arithmetic:

* DRC cases, median: 1 - 0.55 = 0.45; 1 / 0.55 = 1.81818, written 1.82.
  At the 90% factor bounds: 1 / 0.75 = 1.33333 (1.33) and
  1 / 0.35 = 2.85714 (2.86).
* DRC deaths, median: 1 - 0.70 = 0.30; 1 / 0.70 = 1.42857 (1.43).
* Uganda cases, median: 1 - 0.90 = 0.10; 1 / 0.90 = 1.11111 (1.11).
* Uganda deaths, median: 1 - 0.93 = 0.07; 1 / 0.93 = 1.07527 (1.08).

For context only, median implied corrected totals are DRC cases
3,200 / 0.55 = **5,818**, DRC deaths 1,405 / 0.70 = **2,007**, Uganda cases
20 / 0.90 = **22.2**, and Uganda deaths 2 / 0.93 = **2.15**.  These are not
forecasted counts and are not output as count estimates.

## CSV self-check

`forecasts/underreporting/2026-07-27.csv` has the required header and 12 rows:
six for each included country (two metrics times three quantities), with no
horizon column.  All reporting rates are strictly between zero and one; all
underreporting rates are in [0,1); all factors are at least one.  Each row is
ordered `lo90 <= lo50 <= median <= hi50 <= hi90`.  The complementary and
reciprocal transforms above are exact before display rounding and coherent to
the requested three-decimal rate and two-decimal factor precision.

The principal residual uncertainty is not a known count of unseen disease:
the repository lacks current community-death shares, unsafe-burial data,
DRC contact-completion data, test turnaround/backlog, final investigation
outcomes, and an in-repo expected-CFR benchmark.  Those absences justify the
wide DRC interval and prevent stronger numerical claims.
