# Turning-point forecast — 27 July 2026

## Scope and sources

This is an offline forecast made on **2026-07-27** from repository files only. It estimates the probability that the *reported* curve's endpoint regime has substantially changed at each weekly snapshot, not future case or death totals, transmission probability, or under-ascertainment.

Countries assessed are **DRC** and **Uganda**. DRC has ongoing reported transmission. Uganda is retained because the prompt specifies that a contained chain that is not formally closed remains affected: its latest dashboard still reports 20 confirmed cases, even though it reports zero active contacts and zero current admissions. No other country has a current national numerical series indicating ongoing transmission. The France entry in `data/npi-summaries/npi_summary.json` is an imported-case response (five flight contacts, all completing 21-day monitoring), not an ongoing country chain, and is excluded.

Read sources, with the newest available content used:

- `data/processed/DRC_numerical_data_daily.csv`, and `data/processed/DRC_numerical_data_daily_metadata.json`: national INSP cumulative confirmed cases and deaths through 25 July (3,200 and 1,405). The metadata identifies the 25 July source as INSP sitrep 72.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`: Uganda dashboard through 21 July (20 confirmed cases, 2 deaths; zero active contacts, zero admissions; 15 imported and 5 local cases). The daily cases series has no new case from 22 June through 21 July.
- `data/npi-summaries/npi_summary.json` and `data/pharma-summaries/pharma_summary.json`: response context. Relevant latest-source entries describe DRC active case finding/contact follow-up, expanded screening, isolation (22 facilities / about 841 beds by 19 July), diagnostics (16 units by 19 July), and EBO-PEP and vaccine clinical studies ongoing in Ituri through 24 July. Uganda entries describe completed 21-day follow-up, isolation, border screening/restrictions, enhanced death surveillance, and sustained risk communication.

`data/context-summaries/`, `data/spread-summaries/`, `data/web_research/`, and any acceptance/effectiveness summaries are absent from this frozen workspace, so none were substituted. There is no prior `reasoning/2026-07-27_turning-point-forecast.md` to use as a prior. The weekly Sunday convention is supported by the latest AFRO-WHO report dates recorded in the NPI/pharma summary histories (including 19 July); horizons are therefore 2, 9, 16, and 23 August.

## Horizon frame

| Horizon | Snapshot date | DRC lead from 25 Jul | Uganda lead from 21 Jul |
|---|---:|---:|---:|
| +1 | 2026-08-02 | 8 days | 12 days |
| +2 | 2026-08-09 | 15 days | 19 days |
| +3 | 2026-08-16 | 22 days | 26 days |
| +4 | 2026-08-23 | 29 days | 33 days |

Each is a point-in-time endpoint comparison with the anchor trajectory. `plateau` therefore includes paths that reverse within the horizon and net to near-zero relative to the present trajectory; probabilities are not forced to be monotone.

## Recent reported dynamics and hand calculations

### DRC — anchor: 25 July, 3,200 cases and 1,405 deaths

The DRC series is the more authoritative national INSP series. Its 7-day reported additions were **418 cases** (2,344 - 1,926) and **228 deaths** (930 - 702) from 11 to 18 July, then **856 cases** (3,200 - 2,344) and **475 deaths** (1,405 - 930) from 18 to 25 July. The week-over-week addition ratios are thus **2.05** (856 / 418) for cases and **2.08** (475 / 228) for deaths.

Using cumulative counts over the same 14 days, case growth is `r = ln(3,200 / 1,926) / 14 = ln(1.6615) / 14 = 0.0363/day`; doubling time is `ln(2) / 0.0363 = 19.1 days`; the requested 14-day-generation Rt proxy is `exp(14 × 0.0363) = 1.66`. Death growth is `r = ln(1,405 / 702) / 14 = ln(2.0014) / 14 = 0.0496/day`; doubling time is `ln(2) / 0.0496 = 14.0 days`; the analogous proxy is `exp(14 × 0.0496) = 2.00`. On the latest 7-day interval, the corresponding cumulative-case calculation is `ln(3,200 / 2,344) / 7 = 0.0446/day` (15.6-day doubling; proxy 1.87), and deaths are `ln(1,405 / 930) / 7 = 0.0589/day` (11.8-day doubling; proxy 2.28). The unadjusted reported curve is therefore accelerating.

However, 22 July alone adds **369 of 856 cases (43.1%)** and **236 of 475 deaths (49.7%)** in the latest week. Omitting that one-day jump leaves 487 cases (856 - 369) and 239 deaths (475 - 236), with addition ratios versus the preceding week of **1.17** (487 / 418) and **1.05** (239 / 228). The timing across both outcomes, plus the otherwise 50–125 daily case additions and 36–51 daily death additions after 18 July, makes a backlog/reclassification component likely. It must not be read as a proportional same-day infection surge; counts also lack onset dates and the death curve is lagged relative to cases. No positivity time series exists in the repository, so a positivity trend is not estimated.

The upward forces are sustained non-backlog reporting and the large number under investigation at the anchor (12,010). The downward forces are the documented expansion of case finding, contact follow-up, isolation/treatment capacity, diagnostics, IPC and community engagement; the EBO-PEP and vaccine studies are supportive signals but are not assumed to have immediate population effect. Accordingly, continued high reported growth is still the modal DRC endpoint, while plateau/peak probability increases with lead time. Death-change probability is deliberately lower than case-change probability at each horizon, consistent with its lag and the explicit constraint.

### Uganda — anchor: 21 July, 20 cases and 2 deaths

The Uganda dashboard snapshot on 17, 20, and 21 July reports the same **20 cases, 2 deaths, 0 active contacts, and 0 current admissions**. The case series records the final increase as one case on 21 June, from 19 to 20, then zero new cases for every listed date from 22 June to 21 July: **0 additions over 29 days**. Thus the recent weekly addition is 0 / 0 and a cumulative growth rate, doubling time, and Rt proxy are not defined rather than spuriously set to zero. The death series is only represented by the three identical late dashboard snapshots (2 deaths), so it likewise supplies no positive growth interval for a rate estimate.

The current regime is a contained, near-zero chain (continued trend), rather than a DRC-like declining epidemic. The relevant substantial endpoint change is renewed sustained transmission, hence the probability allocation is concentrated in `reacceleration`; small non-zero plateau/peak-decline allocations preserve the exhaustive endpoint taxonomy for a possible short detected cluster that resolves before the snapshot. The major downward forces are completed contact follow-up, isolation, border screening/restrictions and enhanced surveillance. The principal upward uncertainty is continuing exposure pressure from the active DRC outbreak and incomplete visibility on informal cross-border movement; it is not converted into a case-count forecast. As in DRC, death-change probabilities remain below the corresponding case probabilities.

## Probability interpretation and audit

The accompanying CSV contains five events for every country × metric × horizon. They are mutually coherent by construction: `any_substantial_change = plateau + peak_decline + reacceleration`, and `continued_trend + any_substantial_change = 1.00` in each cell. These are elicited, calibrated probabilities conditioned on the dated evidence above, not mechanistic projections. DRC's 22 July apparent inflection is explicitly discounted as likely partly a reporting artifact, particularly for deaths, while the non-backlog remainder still supports an increasing reported trajectory.

Leading indicators for update are: (1) daily DRC additions after separating backfills and revisions, (2) onset-date or reporting-delay information, (3) trends in investigations/isolation and test denominators or positivity if supplied, (4) DRC contact follow-up and geographic spread, and (5) any Ugandan local case, active contact, or admission. Key uncertainties are reporting delay/backfill, the absence of onset and positivity series, the absence of qualitative context/spread/web-research directories in this frozen run, and cross-border exposure not captured by Uganda's last dashboard date.
