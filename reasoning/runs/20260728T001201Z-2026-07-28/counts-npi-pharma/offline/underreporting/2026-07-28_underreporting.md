# 2026-07-28 Bundibugyo Ebola underreporting nowcast (offline)

## Scope, issue date, and anchors

This is a present-state estimate of permanent case/death ascertainment, not a
forecast of future incidence, a four-week scenario, or an estimate of
late-reporting backfill. `forecast_date` is 2026-07-28, supplied by the run
context. The frozen source issue time is 2026-07-28T00:25:52Z.

The affected countries are **DRC** and **Uganda**, per the task definition of
ongoing reported transmission. DRC is anchored to the latest INSP-derived
national series observation, **2026-07-25: 3,200 confirmed cases and 1,405
confirmed deaths**. Uganda is anchored to the dashboard series' latest
observation, **2026-07-21: 20 confirmed cases and 2 deaths**. Anchors are
country-specific because the reliable series dates differ.

Germany is excluded. `data/npi-summaries/npi_summary.json` records a
humanitarian worker medically evacuated from DRC and isolated in Frankfurt;
it does not describe onward transmission in Germany. No other country has
ongoing reported transmission in the available repository evidence. A
medevac-only case is not converted into a national outbreak here.

## Evidence actually read

* `data/processed/DRC_numerical_data_daily.csv` supplies the 25 July DRC
  count row: 3,200 confirmed cases, 1,405 confirmed deaths, 571 recoveries,
  340 cumulative suspected cases, 773 suspected cases in isolation, and
  12,010 suspected cases under investigation. Its metadata file,
  `data/processed/DRC_numerical_data_daily_metadata.json`, identifies the
  25 July confirmed-count values as the latest INSP series data. The same
  metadata shows the last available suspected-death value is 91 on 11 July;
  there is no contemporaneous suspected-death value for the anchor.
* `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, on 21
  July, supplies 20 confirmed cases, 2 deaths, 594 verified alerts of 604
  total alerts, 821 contacts completing 21-day follow-up of 831 listed,
  zero active contacts, 2,482 people tested, 15 imported cases, and 5 local
  cases. `data/processed/uganda/numerical_data_uganda_cases.csv` remains at
  20 cases through 21 July, and its metadata identifies that date as the
  dashboard's as-of date.
* `data/npi-summaries/npi_summary.json` supplies the qualitative surveillance
  evidence. For DRC it reports active/retrospective case and community-death
  review, contact follow-up, mortality surveillance, safe-and-dignified
  burials, 16 diagnostic laboratories/testing units by 19 July, screening in
  175 Ituri health facilities, and a response-team deployment suspension in
  Nizi and Bambu because of insecurity. For Uganda it reports digital contact
  tracing, completion of 21-day follow-up, official and unofficial border
  screening, and nationwide swabbing/reporting of non-trauma deaths.
* `data/pharma-summaries/pharma_summary.json` records DRC treatment access
  expanding to about 841 beds across 22 facilities by 19 July and an
  84-bed Kampala treatment unit by 14 June. These are supportive access
  signals, not direct probabilities of ascertainment.
* `data/npi-summaries/screened_reports.json` and
  `data/pharma-summaries/screened_reports.json` were also read; they show
  screening on 27 July. The substantive latest information used is retained
  in the corresponding summaries above.
* `reasoning/2026-07-27_underreporting.md` was read as a prior only. All
  counts, arithmetic, and distribution choices below were recalculated from
  the currently read frozen inputs rather than copied from that note.

`rg --files data` found no `data/context-summaries/`,
`data/spread-summaries/`, `data/web_research/`, or acceptance/effectiveness
summary. Accordingly, no such evidence, external benchmark, or internet
source was used.

## CFR diagnostic (not a calibrated benchmark)

The observed reported CFRs are calculated directly from the anchored series:

* DRC: 1,405 / 3,200 = 0.4390625 = **43.9%**.
* Uganda: 2 / 20 = 0.1000 = **10.0%**.

There is no expected BDBV CFR range in the repository. Thus these are
descriptive checks only: neither receives a directional numerical weight in
the reporting-rate distributions. In particular, the small Ugandan case and
death counts make its observed CFR unsuitable for calibration. No external
CFR benchmark was applied.

## Per-country and metric synthesis

I expressed each judgment as five reporting-rate percentile knots
`(p05, p25, p50, p75, p95)`. The evidence informs the central value and the
tails; it is not a formal likelihood, because the repository has no measured
community-death share, unsafe-burial share, test turnaround/backlog, final
classification of the DRC investigation queue, or DRC contact-completion
rate. The investigation queue and suspected counts are **not added** to true
totals: doing so would mistake unresolved classification/possible backfill
for permanent non-capture.

### DRC cases

* **Downward ascertainment signals:** deployment to Nizi and Bambu was
  suspended for insecurity; 12,010 records were under investigation at the
  anchor; and no DRC contact-completion percentage is supplied. These support
  materially incomplete reach and a long lower-reporting tail, but do not
  quantify a set of missed Ebola cases.
* **Upward ascertainment signals:** active and retrospective case finding,
  community-based/cross-border surveillance, 16 testing units, screening in
  175 facilities, risk communication, and growing treatment capacity support
  substantial, though imperfect, capture.
* **Combined distribution:** `(0.35, 0.45, 0.55, 0.65, 0.75)`. This places
  the median reporting rate at 55%, with the access/insecurity and unresolved
  investigation evidence driving the lower tail. The 43.9% reported CFR is
  noted above but contributes no calibrated adjustment.

### DRC deaths

* **Downward ascertainment signals:** the same insecurity/access limitation
  applies, and the last reported suspected-death count is 91 on 11 July,
  stale relative to the 25 July anchor. Its outcomes are unknown, so it is
  not counted as Ebola mortality, but supports uncertainty about death
  ascertainment.
* **Upward ascertainment signals:** mortality surveillance, retrospective
  community-death review, safe-and-dignified-burial teams, and post-mortem
  infection-control activity make death capture plausibly stronger than case
  capture.
* **Combined distribution:** `(0.55, 0.63, 0.70, 0.78, 0.85)`. There is no
  community-death proportion or unsafe-burial measure to justify a stronger
  numeric claim. The median is therefore 70%, higher than the case median,
  while retaining an insecurity-driven lower tail.

### Uganda cases

* **Direct coverage signals:** verified-alert proportion is
  594 / 604 = 0.98344 (**98.3%**), and completed-follow-up proportion is
  821 / 831 = 0.98797 (**98.8%**); zero contacts were active at the anchor.
  The same row records 2,482 people tested. Digital tracing, quarantine, and
  official/unofficial border screening reinforce these measures.
* **Residual undercapture signals:** capture cannot be assumed complete for
  mild, unlinked infections or porous/informal movement. Fifteen of 20
  reported cases are imported, making border/exposure ascertainment salient;
  the 20-case total also prevents a narrow inference.
* **Combined distribution:** `(0.70, 0.82, 0.90, 0.95, 0.98)`. The high
  measured alert/contact coverage determines the 90% median, and residual
  unlinked infection risk determines the 70% lower tail. The 10.0% observed
  CFR is not used as a calibration.

### Uganda deaths

* **Upward ascertainment signals:** Uganda enhanced nationwide swabbing and
  reporting of non-trauma deaths, especially in high-risk border districts
  and Kampala, alongside intensive contact tracing and isolation capacity.
  These mechanisms specifically support better death than case capture.
* **Residual uncertainty:** there is no supplied community-death share,
  unsafe-burial measure, death-specific test backlog, or denominator beyond
  two reported deaths. Perfect ascertainment is therefore unsupported.
* **Combined distribution:** `(0.75, 0.86, 0.93, 0.97, 0.99)`. The median is
  93%, higher than cases due to death surveillance, but the 75% lower tail
  protects against unobserved community deaths in a two-death dataset.

## Transformations, hand arithmetic, and implied totals

For every reporting-rate knot `r`:

`underreporting_rate = 1 - r`; `underreporting_factor = 1 / r`.

The latter two transformations are decreasing, so their lower quantile uses
the corresponding upper reporting-rate quantile. Examples of hand arithmetic:

* DRC cases median: `1 - 0.55 = 0.45`; `1 / 0.55 = 1.81818`, written 1.82.
  Its 90% factor interval is `1 / 0.75 = 1.33333` to
  `1 / 0.35 = 2.85714`, written **1.33–2.86**.
* DRC deaths median: `1 - 0.70 = 0.30`; `1 / 0.70 = 1.42857`, written 1.43.
  Its 90% factor interval is `1 / 0.85 = 1.17647` to
  `1 / 0.55 = 1.81818`, written **1.18–1.82**.
* Uganda cases median: `1 - 0.90 = 0.10`; `1 / 0.90 = 1.11111`, written 1.11.
  Its 90% factor interval is `1 / 0.98 = 1.02041` to
  `1 / 0.70 = 1.42857`, written **1.02–1.43**.
* Uganda deaths median: `1 - 0.93 = 0.07`; `1 / 0.93 = 1.07527`, written 1.08.
  Its 90% factor interval is `1 / 0.99 = 1.01010` to
  `1 / 0.75 = 1.33333`, written **1.01–1.33**.

For context only, the median implied corrected totals are DRC cases:
3,200 / 0.55 = **5,818**; DRC deaths: 1,405 / 0.70 = **2,007**; Uganda cases:
20 / 0.90 = **22.2**; Uganda deaths: 2 / 0.93 = **2.15**. These are not
forecasted counts and are not output in the CSV.

## Self-check

`forecasts/underreporting/2026-07-28.csv` has the requested header, no
`horizon` or `days_from_anchor` column, and 12 rows: six rows for each of the
two countries. Reporting rates are strictly within (0,1]; underreporting
rates are in [0,1); and factors are at least 1. For every country/metric the
median and bounds are complementary/reciprocal before display rounding, and
remain coherent at 3-decimal rate and 2-decimal factor precision. Each row
obeys `lo90 <= lo50 <= median <= hi50 <= hi90`. The distinct case/death values
are justified above by death surveillance/burial mechanisms versus the more
diffuse capture of mild or unlinked cases.

Main uncertainty is irreducible from these frozen inputs: no in-repo expected
CFR benchmark, community-death/unsafe-burial percentage, test backlog or
turnaround, DRC contact completion, or final investigation outcomes is
available. These omissions justify the deliberately broad DRC distributions
and the non-perfect Ugandan estimates.
