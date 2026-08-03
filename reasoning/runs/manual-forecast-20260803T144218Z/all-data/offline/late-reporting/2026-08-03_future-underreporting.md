# Reporting-delay / late-report nowcast — 3 August 2026

## Scope and frame

- **Forecast date / frozen issue time:** 3 August 2026; `2026-08-03T14:42:20Z`.
- **Current reporting-week cohort:** week ending **2 August 2026** (27 July–2 August). This is the most recent Sunday-ended week at the supplied issue time.
- **Anchors:** DRC **1 August 2026** and Uganda **28 July 2026**. The DRC series therefore lacks the final calendar day of the cohort; the Uganda dashboard lacks 29 July–2 August, five calendar days of it. Horizon weeks end 9, 16, 23, and 30 August.
- **Countries in output:** DRC and Uganda, as requested for the DRC outbreak and cross-border Uganda. `data/spread-summaries/spread_summary.json` identifies continued active DRC transmission through 31 July. It also says Uganda declared its episode over on 28 July after its last confirmed case on 21 June. Uganda is nevertheless retained as the specified cross-border country: its values are conditional fractions if the current-week cohort contains a true case, not an assertion that one occurred. France (one imported clinician, no secondary transmission) and Germany (a DRC-infected humanitarian worker medically evacuated for treatment) are excluded; neither supplies an ongoing in-country transmission cohort.

This is a nowcast of **recoverable reporting delay/backfill** for an occurrence-week cohort. It does not forecast four-week counts. `still_unreported_fraction` at +4 is the part still absent at that point and is only a bridge to the separate permanent-undercount problem; it is not labelled as never captured.

## Evidence actually used

1. `data/processed/DRC_numerical_data_daily.csv` is the newest DRC national cumulative report-date series. Its endpoint is 1 August, with 3,748 confirmed cases and 1,657 confirmed deaths; `data/processed/DRC_numerical_data_daily_metadata.json` documents that endpoint as the INSP fallback. These are reporting-date totals, not onset-date cohorts.
2. `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json` end on 28 July. The metadata says the dashboard was updated six days earlier; the numerical snapshot retains 20 cases, two deaths, zero admissions, and zero active contacts on 17, 20, 21, and 28 July. New confirmed cases are zero on each recorded day from 22 June through 28 July.
3. `data/context-summaries/context_summary.json` records DRC data as provisional and subject to laboratory investigation, reclassification, retrospective geographic allocation, harmonisation, and batch reporting; as of 1 August it records surveillance/laboratory inconsistencies. It also records that only one of 13 planned Haut-Uélé laboratories was operating on 30 July, Tshopo specimen/form problems impaired timeliness, and only 40.6% (13/32) of Ituri health zones reported burial-pillar data on 1 August. Contact follow-up was 80.1% nationally and only 66.2% in Tshopo; Haut-Uélé and Tshopo data gaps remained. Earlier North Kivu laboratory backlog was cleared by 5 July, which limits—rather than eliminates—a long laboratory tail. WHO's 20–26 July summary says 62.8% of deaths occurred outside designated treatment centres, supporting a longer death-attribution tail.
4. `data/npi-summaries/npi_summary.json` records 19 operational DRC diagnostic laboratories/testing units by late July, favoring substantial +1/+2 catch-up, but Uganda's completed contact follow-up, digital tracing and enhanced non-trauma-death swabbing. `data/web_research/effectiveness_summary.json` says 27 July newly identified DRC infections were attributed to improved detection/testing, while the recorded Ituri workforce disruption had compromised continuity. `data/web_research/other_findings_summary.json` records the unresolved remuneration dispute/strikes. These supplementary sources change the delay-shape judgement but do not provide an onset-to-report PMF.
5. `data/processed/README_bdbv2026_mobility_data.md` and `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv` were read. The seven selected Uganda-side PoEs total **4,357 mean daily passengers** (448 + 566 + 131 + 264 + 1,308 + 593 + 1,047) entering Uganda. The associated README says this is a static, incomplete PoE snapshot rather than a daily series. It supports retaining a conditional Uganda tail despite its ended status, but supplies no numerical reporting-delay distribution and is not used to manufacture one.
6. The permitted prior `reasoning/2026-07-28_future-underreporting.md` and `prior_forecasts/future_underreporting/2026-07-28.csv` were read only as a prior/check. The current PMFs below are re-assessed using the newer 1 August DRC and 28 July Uganda endpoints; no value was copied as the current estimate.

## Hand calculations from the time series

### DRC: right-truncation and reporting-batch signal

The cumulative line gives the following report-date arithmetic:

| Reporting period / date | Cases | Case change | Deaths | Death change |
|---|---:|---:|---:|---:|
| 19 Jul | 2,423 | — | 967 | — |
| 26 Jul | 3,262 | 3,262 − 2,423 = **839** | 1,437 | 1,437 − 967 = **470** |
| 27 Jul | 3,360 | 98 | 1,487 | 50 |
| 30 Jul | 3,605 | 3,605 − 3,360 = **245** | 1,587 | 1,587 − 1,487 = **100** |
| 31 Jul | 3,674 | 69 | 1,621 | 34 |
| 1 Aug | 3,748 | 74 | 1,657 | 36 |

For the observed 27 July–1 August portion of the current week, the increase is **3,748 − 3,262 = 486 cases** and **1,657 − 1,437 = 220 deaths**. There is no 28 or 29 July record and the final (2 August) cohort day is absent, so these are not a complete weekly report-date numerator. The 30 July increment is **245/486 = 0.504** of observed cases and **100/220 = 0.455** of observed deaths. The observed partial-week increase is **486/839 = 0.579** of the preceding full-week case increase and **220/470 = 0.468** of its death increase, despite ongoing transmission and improved detection. These ratios cannot be treated as occurrence-week incidence because a batch can contain older diagnoses and revisions. They do demonstrate substantial current right truncation/batching.

The 19 laboratories and the cleared North Kivu residual backlog make a front-loaded recovery plausible; continuing missing provincial data, specimen issues, strikes, reclassification and community-death ascertainment preserve a 3–4-week tail. Deaths are assigned a higher missing fraction and residual because 62.8% of deaths were outside treatment centres and only 13/32 Ituri health zones supplied burial-pillar data.

### Uganda: data-endpoint truncation, not observed incidence

The current week has only two dashboard dates (27–28 July): **2/7 = 0.286** observed calendar days and **5/7 = 0.714** after the last dashboard date. Every recorded case increment from 22 June to 28 July is zero, and the 28 July snapshot is unchanged at 20 cases/two deaths/zero active contacts. Hence no observed count denominator can identify a delay distribution. The 0.700 case and 0.770 death missing fractions are conditional completeness judgements driven principally by the 5/7-day endpoint gap (not evidence of hidden Uganda incidence), tempered slightly by completed follow-up and death swabbing. The first recovery week is deliberately dominant because a dashboard update can release the unobserved final-week information together; residual tails are smaller than DRC's but highly uncertain owing to zero data.

## Chosen median delay PMFs and CSV mapping

All figures are fractions of the true 27 July–2 August cohort, not counts.

| Country | Metric | Missing at week 0 | Late +1 | Late +2 | Late +3 | Late +4 | Still missing at +4 |
|---|---|---:|---:|---:|---:|---:|---:|
| DRC | cases | 0.640 | 0.280 | 0.170 | 0.080 | 0.050 | 0.060 |
| DRC | deaths | 0.750 | 0.230 | 0.180 | 0.130 | 0.070 | 0.140 |
| Uganda | cases | 0.700 | 0.470 | 0.120 | 0.050 | 0.020 | 0.040 |
| Uganda | deaths | 0.770 | 0.500 | 0.130 | 0.050 | 0.030 | 0.060 |

Median coherence arithmetic:

- DRC cases: 0.640 − 0.280 = 0.360; −0.170 = 0.190; −0.080 = 0.110; −0.050 = **0.060**. Sum check: 0.280 + 0.170 + 0.080 + 0.050 + 0.060 = **0.640**.
- DRC deaths: 0.750 − 0.230 = 0.520; −0.180 = 0.340; −0.130 = 0.210; −0.070 = **0.140**. Sum check = **0.750**.
- Uganda cases: 0.700 − 0.470 = 0.230; −0.120 = 0.110; −0.050 = 0.060; −0.020 = **0.040**. Sum check = **0.700**.
- Uganda deaths: 0.770 − 0.500 = 0.270; −0.130 = 0.140; −0.050 = 0.090; −0.030 = **0.060**. Sum check = **0.770**.

The 50% and 90% ranges in the CSV are judgemental ranges for the unidentifiable occurrence-to-report allocation. They are widest for the truncated Uganda extract and for DRC deaths. They do not claim fitted empirical quantiles; the repository has no historical data vintages or onset-date line list from which to fit one.

## Implied late numbers for scale only—not a count forecast

For DRC only, take the observed partial-week report-date increments as a deliberately strong illustrative proxy for on-time reports. The median implied cohort scale is **486/(1−0.640) = 1,350 cases** and **220/(1−0.750) = 880 deaths**. Applying the PMF gives, respectively, cases late +1/+2/+3/+4 of **378/230/108/68** and residual **81**; deaths **202/158/114/62** and residual **123**. These numbers must not be used as forecasts of reports: the numerator includes reports from earlier occurrence cohorts and revisions, and the final day is absent. Uganda has a zero observed current-week numerator, so this division is undefined and no count context is inferred.

## Validation and main uncertainty

`forecasts/future_underreporting/2026-08-03.csv` has 36 rows (18 per country): nine rows per metric. All values are within [0,1]; each row's interval is ordered `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`; the median identities above equal the cumulative `still_unreported_fraction` values after rounding; and those cumulative medians decline at every horizon.

The central limitation is that the source series are cumulative report-date totals. They cannot allocate the 30 July DRC batch, or a future Uganda dashboard refresh, back to occurrence week. Separately estimated permanent undercount is outside this output: the +4 residual is the recoverable-delay model's remaining tail at four weeks, not a claim that those cases or deaths will never be captured.
