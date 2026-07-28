# Turning-point forecast — 28 July 2026

## Scope and forecast frame

This is a **counts-only, point-in-time regime forecast** issued on 2026-07-28 (the pipeline's frozen issue time is 2026-07-28T00:25:52Z). It estimates the reported curve's shape at each horizon relative to its anchor trajectory, rather than a probability of ever changing before that date. `any_substantial_change` is exactly `plateau + peak_decline + reacceleration`; `continued_trend` is its complement. The four change regimes are mutually exclusive endpoint classifications, so their probabilities need not be monotone across horizons.

The prompt specifies Sunday reporting week-endings. The next four Sundays on/after the forecast date are 2, 9, 16 and 23 August. `data/context-summaries/` is absent, so the newest qualitative situation-report date cannot independently confirm the convention. The available numerical data do, however, contain Sunday observations for DRC (12 and 19 July) and Uganda (19 July); I therefore use the prompt's Sunday convention and record the dates explicitly in the CSV.

Countries assessed: **DRC** and **Uganda**. DRC has active, rapidly growing reported incidence. Uganda remains in scope as a contained but not formally closed cross-border chain: the latest frozen dashboard extract distinguishes 15 imported cases and 5 local cases, so it is not a single imported-and-recovered case. No other country series is in the frozen repository, and no other country was added from web reporting. Thus there is no additional single-imported/recovered country to exclude from the available evidence.

## Sources and data availability

All current-outbreak counts below come exclusively from the frozen repository:

* `data/processed/DRC_numerical_data_daily.csv`, newest same-date observation **2026-07-25**, gives 3,200 cumulative confirmed cases and 1,405 cumulative confirmed deaths. `data/processed/DRC_numerical_data_daily_metadata.json` identifies the upstream processed source as [INRB-UMIE/BDBV2026-Data daily confirmed cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and records the corresponding official INSP [Situation Report No. 72, 25 July 2026](https://insp.cd/sitrep-n072-mvb_25-07-2026/). The URLs and source date are metadata provenance only; no newer online count was used.
* `data/processed/uganda/numerical_data_uganda_cases.csv` and `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, newest dashboard-as-of **2026-07-21**, give 20 cumulative confirmed cases and 2 deaths. The frozen `numerical_data_uganda_metadata.json` supplies the date and local-dashboard-extract provenance, but no upstream public URL; this forecast does not invent one.
* The requested `data/context-summaries/`, `data/spread-summaries/`, `data/npi-summaries/`, `data/pharma-summaries/`, and `data/web_research/` directories are absent in this isolated workspace. Their absence is an uncertainty, not a reason to substitute current-outbreak web counts. I read `reasoning/2026-07-27_turning-point-forecast-full.md` as a prior only; this assessment re-calculates its diagnostics from the frozen series and makes a fresh elicitation for the stated issue date.

Method sources, used only for method interpretation and not for outbreak figures: Nash, Nouvellet and Cori's [2022 review](https://journals.plos.org/digitalhealth/article?id=10.1371%2Fjournal.pdig.0000052), accessed 2026-07-28, explains that time-varying reproduction measures indicate growth/decline, are estimated over user-selected windows, and are sensitive to incidence quality, reporting delay, right censoring and administrative weekly noise. It supports smoothing and treating a reported-incidence signal cautiously, especially near the latest observation. WHO's [Ebola disease fact sheet](https://www.who.int/news-room/fact-sheets/detail/ebola-disease), accessed 2026-07-28, describes the surveillance, contact tracing, laboratory, IPC and safe-burial response mechanisms relevant to possible slowing; it supplies no current-outbreak figures here.

## Quantitative anchors and current trajectory

### DRC — anchor 25 July 2026

The DRC anchor is **3,200 cases and 1,405 deaths on 2026-07-25**. The case series over 11–25 July is 1,926 to 3,200: cumulative ratio `3,200 / 1,926 = 1.661`; `r = ln(1.661)/14 = 0.0363/day`; implied doubling time `ln(2)/r = 19.1 days`; and the prompt's 14-day Rt proxy `exp(14r) = 1.66`. For comparison, 27 June–11 July was 1,274 to 1,926: ratio 1.512, `r = 0.0295/day`, doubling 23.5 days, proxy 1.51. The reported case curve is consequently **growing and recently accelerating**.

For deaths, 11–25 July is 702 to 1,405: ratio 2.001, `r = ln(2.001)/14 = 0.0496/day`, doubling 14.0 days, proxy 2.00. The preceding 27 June–11 July window was 360 to 702: ratio 1.950, `r = 0.0477/day`, doubling 14.5 days, proxy 1.95. Reported deaths are **growing fast and roughly steady at that high growth rate**. These proxies are transformations of reported cumulative growth using the prompt's 14-day generation-time assumption, not fitted, delay-adjusted EpiEstim Rt estimates.

The matched Saturday-to-Saturday increments also increased: cases were 418 (11–18 July) then 856 (18–25 July), ratio 2.05; deaths were 228 then 475, ratio 2.08. This is supportive but not decisive evidence of acceleration. The 22 July report alone added 369 cases and 236 deaths. The next three reports added 68, 102 and 125 cases and 40, 45 and 51 deaths, respectively. Such a one-day pulse is consistent with a backlog/consolidation release or changing ascertainment as well as transmission. It should not be diagnosed as a biological acceleration or a certain imminent peak. Death reporting may also be backfilled and is interpreted with a 1–3 week lag behind cases.

The 25 July series also reports 12,010 suspected cases under investigation and 773 suspected cases in isolation. These are not used as confirmed-incidence counts, but the large unresolved pipeline prevents an overconfident peak call. Without the unavailable intervention, access, acceptance, contact-tracing and laboratory-turnaround summaries, the countervailing control and access forces cannot be quantified.

### Uganda — anchor 21 July 2026

The Uganda anchor is **20 cases and 2 deaths on 2026-07-21**. Its latest non-zero reported daily case is +1 on 21 June; every observed daily report from 22 June through 21 July is zero. The numerical dashboard snapshots on 17, 20 and 21 July all show two deaths, zero active contacts under follow-up, zero current admissions and 18 recoveries. This is a **quiescent/contained reported chain**, rather than a growing curve.

At zero recent incidence, a growth rate, doubling/halving time and Rt proxy are undefined; assigning an arbitrary tiny denominator would falsely imply precision. The 30 zero reports, no active-followed contacts and no admissions push toward persistence of quiescence. The 5 local cases and cross-border setting retain a small re-acceleration risk, while sparse observations and late outcome classification retain small plateau/peak probabilities. As required by the case-to-death lag, death change probability remains below same-horizon case change probability.

## Probability assessment

Each table is a distribution at the named endpoint. `change` is `any_substantial_change`; all values are probabilities. The balance behind DRC's near-term plateau mass is the likely settling of the 22 July reporting pulse and any unobserved response effect; the balance behind its re-acceleration mass is the sustained positive two-week signal and unresolved suspected pipeline. At longer leads, a peak followed by sustained decline becomes more plausible than a one-week peak call, but continued rapid reported growth remains material because the series does not yet show a confirmed downturn. For deaths, this same balance is shifted and reduced by the 1–3 week outcome lag.

| Country / metric | Horizon date | continued | plateau | peak/decline | re-acceleration | change |
|---|---:|---:|---:|---:|---:|---:|
| DRC cases | Aug 2 | 0.41 | 0.27 | 0.16 | 0.16 | 0.59 |
| DRC cases | Aug 9 | 0.35 | 0.28 | 0.22 | 0.15 | 0.65 |
| DRC cases | Aug 16 | 0.31 | 0.27 | 0.28 | 0.14 | 0.69 |
| DRC cases | Aug 23 | 0.33 | 0.22 | 0.31 | 0.14 | 0.67 |
| DRC deaths | Aug 2 | 0.55 | 0.20 | 0.13 | 0.12 | 0.45 |
| DRC deaths | Aug 9 | 0.44 | 0.25 | 0.18 | 0.13 | 0.56 |
| DRC deaths | Aug 16 | 0.37 | 0.26 | 0.24 | 0.13 | 0.63 |
| DRC deaths | Aug 23 | 0.35 | 0.22 | 0.30 | 0.13 | 0.65 |

For Uganda, re-acceleration is the main substantive change: its 0.07 to 0.10 case probability is a deliberately low but non-zero exposure-window risk, not a predicted count increase. Small plateau and peak/decline mass accounts for endpoint reporting/reclassification behavior in an already near-zero series. The slight rise in re-acceleration with lead is offset by continued quiescence remaining the dominant endpoint state; the probabilities are not interpreted cumulatively.

| Country / metric | Horizon date | continued | plateau | peak/decline | re-acceleration | change |
|---|---:|---:|---:|---:|---:|---:|
| Uganda cases | Aug 2 | 0.90 | 0.02 | 0.01 | 0.07 | 0.10 |
| Uganda cases | Aug 9 | 0.87 | 0.02 | 0.02 | 0.09 | 0.13 |
| Uganda cases | Aug 16 | 0.85 | 0.03 | 0.02 | 0.10 | 0.15 |
| Uganda cases | Aug 23 | 0.84 | 0.03 | 0.03 | 0.10 | 0.16 |
| Uganda deaths | Aug 2 | 0.95 | 0.02 | 0.01 | 0.02 | 0.05 |
| Uganda deaths | Aug 9 | 0.93 | 0.02 | 0.02 | 0.03 | 0.07 |
| Uganda deaths | Aug 16 | 0.91 | 0.03 | 0.02 | 0.04 | 0.09 |
| Uganda deaths | Aug 23 | 0.90 | 0.03 | 0.02 | 0.05 | 0.10 |

## Leading indicators and uncertainty

For DRC, reassess the regime read if report-date incidence remains high after removing one-off release days, if onset-date/line-list data show a real peak, if the suspected/isolated pipeline moves persistently down, or if deaths turn 1–3 weeks after cases. A fresh large one-day case/death addition without confirmation across subsequent reports is a reporting-artifact warning rather than evidence of a turning point. The central uncertainty is the missing qualitative evidence on response coverage, access, behavior, testing and reporting delays.

For Uganda, a new locally acquired confirmed case, active contacts under follow-up, admissions, or a non-zero sequence rather than a lone imported/reclassified event would be the principal re-acceleration signal. Continued zero reports and completion of follow-up would reinforce persistence. Sparse incidence means both absence of observed cases and a late data correction are informative but not definitive.

## Reproducibility and self-check

`tmp/turning_point_diagnostics.py` reads the frozen series' newest dates, writes `forecasts/turning_points/2026-07-28_full.csv`, and validates the output. It confirms 80 data rows (40 per country), the exact requested header, all probabilities in [0, 1], `continued_trend + any_substantial_change = 1`, `any_substantial_change = plateau + peak_decline + reacceleration` within 0.01, and death `any_substantial_change` no higher than cases at the same country/horizon. It also retains interior (non-zero/non-one) regime probabilities. The dates and leads in the file are: DRC +8/+15/+22/+29 days from 25 July and Uganda +12/+19/+26/+33 days from 21 July.
