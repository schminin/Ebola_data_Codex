# Recoverable late-report nowcast — 11 August 2026 (v2)

## Scope, countries and data cut

This is a population-level cohort reporting-delay/backfill nowcast, not a forecast of future incident cases or deaths. It estimates the fraction of the occurrence week ending **2026-08-09** that was missing from that week's report and the portions expected in the next four reporting weeks. `still_unreported_fraction` at +4 is only the residual after this recoverable-backfill window: it is a bridge to, not an estimate of, permanent undercount.

* Forecast date: 2026-08-11; frozen issue time: 2026-08-11T20:16:00Z.
* Current reporting week: Monday 2026-08-03 through Sunday 2026-08-09. Horizons +1 to +4 end 16, 23 and 30 August and 6 September.
* DRC anchor: 2026-08-09, the final record in `data/processed/DRC_numerical_data_daily.csv`. Its metadata identifies the INSP/INRB daily inputs at `https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv` and `https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv` (source date 2026-08-09; inspected from the frozen repository 2026-08-11).
* Uganda anchor: 2026-07-28, the final dashboard snapshot in `data/processed/uganda/numerical_data_uganda_{cases,numerical_values}.csv`. The metadata reports 20 confirmed cases, two deaths, and a dashboard already 12 days old. Its source URL is not retained in the repository, so no replacement figures were sought. The in-repository summary reports Uganda's 28 July outbreak-end declaration and WHO's continuing high reintroduction-risk assessment on 2 August; the repository lists WHO's situation page, `https://www.who.int/emergencies/situations/ebola-outbreak---drc-2026`, accessed 2026-08-04. Uganda is retained because the requested scope explicitly names DRC and cross-border Uganda, and its dashboard records five local cases; it is not treated as a medevac-only event. Its result is conditional on a current-week cohort, which may be zero.

## Evidence for right truncation and delay shape

DRC's cumulative total rose from 3,802 cases and 1,707 deaths on 2 August to 4,381 and 2,011 on 9 August: report-date net changes of 579 cases and 304 deaths. These are not occurrence-week incidence. In the same cut, case totals changed +67 on 6 August, **-484** on 7 August, then +573 and +172; death totals changed **-299** on 7 August, then +365 and +95. Changes of that magnitude and sign relative to the weekly net totals are direct evidence of reconciliation/batch reporting and substantial right truncation of a newly completed cohort.

`data/context-summaries/context_summary.json` (INSP reports dated 5–8 August and Africa CDC reports dated 4–7 August) states that data remain provisional and can be revised through investigation, reclassification, retrospective allocation, harmonisation and batch reporting; INSP attributed fluctuations to reporting delay and progressive consolidation. It additionally records incomplete North Kivu laboratory-result reporting and no Tshopo laboratory data by 7 August, and North Kivu community suspect alerts at only 36.6% of expected on 3 August. These signals favour a large +1/+2 catch-up and a non-negligible +3/+4 tail.

Deaths receive a slower delay shape. The same summary records burial-pillar reporting from only 10 of 29 Ituri health zones (34%) on 7 August, continuing family resistance that delays confirmation, and 55.4% of confirmed deaths through 2 August occurring outside treatment facilities. These are evidence for recoverable retrospective attribution; they are not used as a numerical permanent-undercount parameter.

I reviewed `data/processed/README_bdbv2026_mobility_data.md`. Its selected-crossing passenger values (30,500 mean weekly passengers) are static and have no report-date/occurrence-date delay information, so were not used as numeric delay inputs. For method framing only, `data/web_research/flexible_summary.json` lists Epiforecasts' versioned real-time Bayesian report, `https://epiforecasts.io/BVDOutbreakSize/stable/index` (accessed 2026-08-04), as publishing ascertainment estimates. No external delay distribution or outbreak count was imported.

## Elicited cohort delay PMF and arithmetic

Central vectors are `[on time, +1, +2, +3, +4, residual after +4]`, all fractions of the true 9-August occurrence-week cohort:

| Country / metric | Central reporting-delay PMF | Missing in current report |
| --- | --- | --- |
| DRC cases | [0.360, 0.300, 0.170, 0.090, 0.045, 0.035] | 0.640 |
| DRC deaths | [0.260, 0.265, 0.215, 0.135, 0.075, 0.050] | 0.740 |
| Uganda cases | [0.670, 0.190, 0.075, 0.035, 0.015, 0.015] | 0.330 |
| Uganda deaths | [0.600, 0.180, 0.100, 0.055, 0.030, 0.035] | 0.400 |

For every country/metric, `unreported_this_week = 1 - on_time` and `still_unreported(+k) = unreported_this_week - sum(late_report_fraction(+1 … +k))`. For example, DRC cases are 0.640 - 0.300 = 0.340 still missing at +1 and 0.640 - (0.300 + 0.170 + 0.090 + 0.045) = 0.035 at +4. Each central vector sums to one. Intervals are marginal uncertainty bounds rather than components to be summed.

For scale only, dividing DRC's report-date weekly net changes by central on-time shares gives illustrative cohort totals of about 1,608 cases (579/0.360) and 1,169 deaths (304/0.260). This maps to approximately 482, 273, 145 and 72 late case reports at +1…+4 (56 after +4), and 310, 251, 158 and 88 late death reports (58 after +4). Since source totals contain reconciliation, these are diagnostic translations, not incidence estimates or four-week count forecasts. Uganda has no issued 3–9 August total, so an implied-count translation is not identifiable.

## Reproducibility and checks

`tmp/build_late_reporting_forecast.py` contains the PMFs, interval assumptions, horizon assignment, CSV formatting and assertions. It wrote `forecasts/future_underreporting/2026-08-11_full_v2.csv`; the v2 suffix avoids overwriting the mounted prior output/reasoning file. The script checks 36 rows (18 per country), [0,1] bounds, interval ordering, central accounting identity and non-increasing still-missing fractions at every reported uncertainty bound.

The main uncertainty is that a reconciliation dump can mix older cohorts, reclassification and current reports, so allocation to the 3–9 August cohort cannot be identified from cumulative data. DRC's incomplete geographic reporting leaves a material long tail, particularly for deaths. Uganda's stale post-declaration dashboard means that no current cohort and a newly unreported importation remain compatible with the data, producing broad intervals. None of these residuals estimates permanently unrecorded cases or deaths.
