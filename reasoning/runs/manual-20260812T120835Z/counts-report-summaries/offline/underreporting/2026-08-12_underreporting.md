# 2026-08-12 underreporting nowcast

## Scope and anchor

This is a present-state estimate of permanent non-ascertainment, not a forecast of incident counts or a late-backfill model. `forecast_date` is 2026-08-12. The latest reliable DRC national series is the INSP-derived processed series through **2026-08-10**, with 4,449 cumulative confirmed cases and 2,061 cumulative confirmed deaths. That is the DRC anchor. Hand calculation: 2,061 / 4,449 = 0.46325, or **46.3% reported confirmed CFR**.

The Uganda Ministry of Health dashboard extract ends on **2026-07-28**, with 20 cumulative confirmed cases and 2 cumulative deaths; this is the Uganda anchor. Its own extracted fields show 15 imported and 5 local cases, 18 recoveries, zero active contacts, and 831 contacts listed all-time / 821 having completed follow-up. Hand calculation: 2 / 20 = **10.0% reported confirmed CFR**.

Included countries are DRC and Uganda, as stipulated in the task. The qualitative summaries say that Uganda's Ministry of Health declared its outbreak over on 28 July and retained its figures as historical cumulative totals; it is nevertheless retained because the task explicitly identifies DRC and Uganda as the current country scope. France and Germany are excluded: the spread summary describes each as a single imported responder case with no secondary transmission (France recovered), i.e. medevac/import-only rather than ongoing national transmission.

## Evidence actually read

1. `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`: latest national INSP-derived counts are 4,449 cases and 2,061 deaths on 2026-08-10; the metadata records the same latest values and date. The series includes a lower 7 August fallback record, so the 8--10 August primary time-series observations, not that fallback, were used.
2. `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`: latest dashboard date 2026-07-28, 20 cases, 2 deaths, 2,482 persons tested, 821 completed contacts, 831 listed contacts, and zero active contacts.
3. `data/spread-summaries/spread_summary.json`: reports the DRC's continuing expansion and active transmission, documented laboratory-result backlogs, retrospective data cleaning/harmonisation, and recent DRC community deaths confirmed after death. It also records that Uganda was declared over on 28 July, with totals retained historically.
4. `data/context-summaries/context_summary.json`: records DRC late detection, high and increasing apparent CFR (44.9% at the 2 August WHO cutoff and 45.8% in the 6 August INSP record), late diagnosis/backlogs, incomplete alerts and contact listing, intermittent Tshopo reporting, care access constraints, resistance to death-related response activities, absconding, insecurity, and incomplete/late operational reporting. It records community-death confirmation (30 of 44 confirmed deaths on 3 August; 37 of 52 on 4 August; 33 of 49 on 5 August) and Africa CDC's 9 August warning of weak alert escalation and incomplete contact listing. It also records Uganda's last reported case on 21 June, the 42-day countdown from 16 July, and the end-of-outbreak status.
5. `data/npi-summaries/npi_summary.json` and `data/pharma-summaries/pharma_summary.json`: DRC contact follow-up repeatedly below the operational target, with missing or incomplete zone reports, and DRC care/referral access, capacity and absconding constraints. The Uganda summary records all 18 recovered patients discharged and no patients remaining in isolation by 16--19 July.
6. `prior_forecasts/underreporting/2026-08-11.csv` was read only as a previous forecast for comparison; no values were copied. No matching prior reasoning file was present in `reasoning/`.

No numerical expected/true Bundibugyo CFR benchmark was found in the repository. I therefore did **not** import one or convert CFR directly into a reporting rate. The only CFR comparison used is the observed high, rising DRC confirmed CFR against the early outbreak's lower reported values documented in the same spread summary (18.4% on 7 June; 25.5% on 21 June; 44.9% at the WHO 2 August cutoff). This is a directional ascertainment signal, not an applied biological benchmark: evolving care access and the timing of deaths also affect it.

## Signal triangulation and distributions

The distribution below is for reporting rate `r = reported / true`. Its five stated points are the 5th, 25th, 50th, 75th and 95th percentiles. I combined signals by calibrated judgement, widening tails where the source shows structural blind spots rather than treating any operational percentage as an exact missing-case fraction. Death ascertainment is separate: community deaths can be missed, but deaths that are found are conspicuous and are often subsequently confirmed, so the central death reporting rate is higher than the case reporting rate in DRC.

### DRC cases

Signals and direction:

* The observed 46.3% confirmed CFR, rising from the much lower early reported ratios noted above, supports missed less-severe cases and late case recognition, but is not converted mechanically because no repository true-CFR benchmark exists.
* The summaries identify specimen/laboratory-result backlogs, delayed diagnosis, weak alert escalation, incomplete contact listing, and retrospective cleaning/harmonisation. These all lower the probability that an infection ever becomes a confirmed recorded case.
* Contact follow-up was repeatedly below target, while intermittent Tshopo reporting, inaccessible/insecure areas, resistance, absconding and incomplete care access create country-wide blind spots. These support a substantial and uncertain permanent case undercount.
* Against an even lower rate, the evidence also shows intensive national reporting, high volumes of confirmations, many community deaths eventually confirmed, and ongoing follow-up; these prevent assuming that most infections are invisible.

Combined reporting-rate quantiles: **0.220, 0.320, 0.420, 0.540, 0.650**. The median implies 4,449 / 0.420 = **10,592.9** total cases. The implied true-total 5th--95th interval is 4,449 / 0.650 = **6,844.6** to 4,449 / 0.220 = **20,222.7**.

### DRC deaths

Signals and direction:

* Community deaths make up a large share of recently confirmed deaths (30/44 = 68.2% on 3 August; 37/52 = 71.2% on 4 August; 33/49 = 67.3% on 5 August). This documents that lethal events occur outside care and that some deaths will not be found, investigated or confirmed.
* Resistance around bodies and burial activities, security/access interruptions, remote newly affected areas, late detection, and erratic provincial monitoring all shift death reporting downward and justify a wide lower tail.
* Conversely, the high observed share of community deaths that were ultimately confirmed shows active post-event detection. Deaths are more detectable than milder infections once an alert reaches the system; hence the central death rate exceeds the case rate. This is not a claim of complete death registration.

Combined reporting-rate quantiles: **0.300, 0.450, 0.580, 0.700, 0.820**. The median implies 2,061 / 0.580 = **3,553.4** total deaths. The implied true-total 5th--95th interval is 2,061 / 0.820 = **2,513.4** to 2,061 / 0.300 = **6,870.0**.

### Uganda cases

Signals and direction:

* The national extract shows a small, investigated outbreak: 20 cases, 831 listed contacts, 821 completing follow-up, no active contacts, and no additional observed cases through the 28 July anchor. The qualitative summaries record the last reported case on 21 June, all recovered cases discharged, and an end-of-outbreak declaration on 28 July. These support high case ascertainment.
* The source also identifies cross-border trucking and mobility exposure, and the frozen dashboard is two weeks older than the DRC series. Five local cases mean this is not treated as a single medevac-only event. These limitations preclude perfect ascertainment and widen the lower tail.

Combined reporting-rate quantiles: **0.740, 0.840, 0.920, 0.960, 0.985**. The median implies 20 / 0.920 = **21.7** total cases. The implied true-total 5th--95th interval is 20 / 0.985 = **20.3** to 20 / 0.740 = **27.0**.

### Uganda deaths

Signals and direction:

* Closure status, follow-up completion, documented care/discharge, and the very small, monitored cumulative outbreak support a slightly higher central ascertainment rate for deaths than for cases.
* There are only two reported deaths, so a small absolute omission changes the rate materially. Cross-border mobility and the stale dashboard anchor retain a wide lower tail; no rate is set to 1.0.

Combined reporting-rate quantiles: **0.700, 0.850, 0.940, 0.980, 0.995**. The median implies 2 / 0.940 = **2.13** total deaths. The implied true-total 5th--95th interval is 2 / 0.995 = **2.01** to 2 / 0.700 = **2.86**.

## Quantile transforms and checks

For each country and metric, the CSV derives the other quantities from the same reporting-rate distribution, with tail reversal:

* `underreporting_rate(q) = 1 - reporting_rate(1-q)`;
* `underreporting_factor(q) = 1 / reporting_rate(1-q)`.

Example, DRC cases: at the median, `1 - 0.420 = 0.580` and `1 / 0.420 = 2.38095`, written as 0.580 and 2.38. At the 5th percentile of the factor, `1 / 0.650 = 1.53846`, written as 1.54; at the 95th, `1 / 0.220 = 4.54545`, written as 4.55. The same arithmetic was applied to every group before rounding (rates to three decimals; factors to two).

Self-check passed:

* 12 data rows: six per country, with the exact requested header and no horizon columns.
* All reporting rates are in (0,1], all underreporting rates are in [0,1), and all factors are at least 1.
* For every country/metric, median and interval bounds are coherent under `1-r` and `1/r` within stated rounding, including reversed tails.
* Every row has `lo90 <= lo50 <= median <= hi50 <= hi90`.
* Country and metric differences follow the evidence above: high, structurally uncertain DRC under-ascertainment; comparatively high but non-perfect Uganda ascertainment; and more complete death than case detection at each country’s centre.
