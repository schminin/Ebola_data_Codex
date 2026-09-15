# Recoverable reporting-delay nowcast — 15 September 2026

## Scope and frame

This is a population-level nowcast of recoverable reporting delay/backfill for an occurrence-week cohort. It is **not** a four-week incidence forecast and does not estimate permanent undercount. The `still_unreported_fraction` at +4 is the expected portion not yet in the reporting stream after four reporting weeks; it is only a bridge to the separate permanent-undercount question.

The run date is 2026-09-15 and the frozen issue time is 2026-09-15T00:49:06Z. The most recent reporting week is Monday 7 September–Sunday **13 September 2026**. DRC's national numerical series ends on **12 September**, so the DRC anchor precedes the week end by one day. Uganda's Ministry of Health dashboard snapshot ends on **28 July**, 47 days before the current week end.

The requested country scope is DRC and Uganda. DRC is active in the current reporting stream. Uganda's source metadata and summaries record its 28 July end-of-outbreak declaration, 20 cumulative confirmed cases and two deaths, with no later national series. It is nevertheless retained because the task specifies it as an affected country. The Uganda rows are therefore conditional reporting-delay profiles for a hypothetical current-week Ugandan cohort, not evidence of a current case/death cohort or renewed transmission. France is excluded because the summaries describe only a recovered imported case without secondary transmission.

## Sources read and usable evidence

Only repository material was used.

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json` provide the DRC national cumulative report-date series through 12 September, including the INSP fallback values for that date. `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json` provide Uganda's stale national snapshot.
- `data/context-summaries/context_summary.json` and `data/spread-summaries/spread_summary.json` provide the reporting-quality signals: continuing data harmonisation/reclassification, partial submissions, incomplete contact listing/follow-up, and historical backlog/reconciliation. The newest context entries identify low entry of point-of-entry/control alerts in Ituri on 11–12 September; on 12 September only 2 of 5 intercepted bodies at two Ituri control points were documented, and Haut-Uele contact follow-up was suboptimal partly because reporting completeness was low.
- `data/npi-summaries/npi_summary.json`, `data/pharma-summaries/pharma_summary.json`, and `data/web_research/{acceptance_summary.json,effectiveness_summary.json,flexible_summary.json,other_findings_summary.json}` were reviewed for recent reporting dynamics. They provide no usable occurrence-to-report delay distribution. The effectiveness summary records only a low-confidence historical signal of some result waits over four days and a current location-specific overnight transfer constraint; the flexible and other-findings summaries record historical sample/case backlogs and a backlog-associated reporting jump. These expand uncertainty but are not treated as measured current delay PMFs.
- `data/processed/README_bdbv2026_mobility_data.md` and `data/raw/bdbv2026_mobility_data/data/cross-border-movements/README.md` were reviewed. The border data are static, partial passenger means with no observation dates or surveillance-delay time series, so they support cross-border framing only and supply no numerical delay parameter.
- `reasoning/2026-09-08_future-underreporting.md` and `prior_forecasts/future_underreporting/2026-09-08.csv` were used only as prior calibration context. The current estimates were re-evaluated against the newer 12 September anchor and were not copied.

## DRC: endpoint truncation and delay shape

The DRC series is a cumulative report-date stream, not onset-date microdata or a dated-vintage database. Its increments establish the endpoint and scale of current report movement but cannot identify an occurrence-week delay distribution.

| Week ending | Cases cumulative | Weekly case movement | Deaths cumulative | Weekly death movement |
|---|---:|---:|---:|---:|
| 23 Aug | 5,584 | `5,584 - 5,021 = 563` | 2,680 | `2,680 - 2,378 = 302` |
| 30 Aug | 6,100 | `6,100 - 5,584 = 516` | 2,950 | `2,950 - 2,680 = 270` |
| 06 Sep | 6,686 | `6,686 - 6,100 = 586` | 3,226 | `3,226 - 2,950 = 276` |
| 12 Sep (six observed days of current week) | 7,200 | `7,200 - 6,686 = 514` | 3,475 | `3,475 - 3,226 = 249` |

Arithmetic: the prior three complete-week means are `(563 + 516 + 586) / 3 = 555.0` reported cases and `(302 + 270 + 276) / 3 = 282.7` reported deaths. Scaling the six observed days of the current week to seven days gives `514 × 7 / 6 = 599.7` cases and `249 × 7 / 6 = 290.5` deaths. Those are `44.7 / 555.0 = 8.0%` and `7.8 / 282.7 = 2.8%` above the respective recent means. This ongoing movement does not demonstrate occurrence-week completeness: it combines current confirmations, late reports, and reconciliation, and the Sunday report is absent.

The qualitative signal supports material, front-loaded backfill with a longer death tail. The spread summary documents a large laboratory-result backlog behind the May jump and repeated cleaning/harmonisation and retrospective reallocation of cases and deaths. It also records WHO's 5 July retrospective allocation of 77 cases and 10 deaths to Ituri health zones, and a later weekly reconciliation in which 272 of 839 additional cases and 174 of 470 deaths were identified through retrospective reconciliation/batch reporting: `272 / 839 = 0.324` and `174 / 470 = 0.370`. Recent INSP evidence still shows incomplete surveillance submissions and weaker follow-up in several provinces. Consequently the estimate places most recoverable delay at +1 and +2, while assigning deaths a higher initial missing fraction and more +3/+4 delay because attribution/reclassification is documented separately.

## Uganda: stale-observation conditional profile

Uganda's processed metadata gives a dashboard date of 28 July. The case series contains no confirmed case after 22 June through that endpoint, and the numerical snapshot records 20 cumulative confirmed cases and two deaths on 28 July. The context/spread summaries record the country's end-of-outbreak declaration on that date. The staleness is `13 Sep - 28 Jul = 47` days. No August/September Uganda occurrence-date, report-date, revision, backlog, or laboratory reporting series is present. This makes the conditional current-cohort delay profile extremely uncertain, rather than a claim that a current cohort exists.

## Chosen median delay PMF and mapping

All values are fractions of the true 7–13 September cohort. `u` is the fraction absent from the current-week report; `+k` is the incremental fraction arriving in that later report week; residual is still absent after +4.

| Country / metric | u | +1 | +2 | +3 | +4 | residual at +4 |
|---|---:|---:|---:|---:|---:|---:|
| DRC cases | 0.590 | 0.260 | 0.140 | 0.080 | 0.045 | 0.065 |
| DRC deaths | 0.670 | 0.245 | 0.170 | 0.100 | 0.060 | 0.095 |
| Uganda cases (conditional) | 0.970 | 0.340 | 0.230 | 0.150 | 0.090 | 0.160 |
| Uganda deaths (conditional) | 0.985 | 0.300 | 0.225 | 0.170 | 0.105 | 0.185 |

Median coherence arithmetic:

- DRC cases: `0.260 + 0.140 + 0.080 + 0.045 + 0.065 = 0.590`; still missing is `0.330, 0.190, 0.110, 0.065`.
- DRC deaths: `0.245 + 0.170 + 0.100 + 0.060 + 0.095 = 0.670`; still missing is `0.425, 0.255, 0.155, 0.095`.
- Uganda cases (conditional): `0.340 + 0.230 + 0.150 + 0.090 + 0.160 = 0.970`; still missing is `0.630, 0.400, 0.250, 0.160`.
- Uganda deaths (conditional): `0.300 + 0.225 + 0.170 + 0.105 + 0.185 = 0.985`; still missing is `0.685, 0.460, 0.290, 0.185`.

## Implied DRC report counts for context only

These are mechanical scale illustrations, not independent count forecasts. If the six-day DRC report-date movement were all on-time reports for the current occurrence cohort, its implied size would be `514 / (1 - 0.590) = 1,253.7` cases and `249 / (1 - 0.670) = 754.5` deaths. The median PMF would then correspond to about 326, 176, 100 and 56 later case reports at +1 through +4 (about 81 still absent), and 185, 128, 75 and 45 later death reports (about 72 still absent). Because report-date movement mixes cohorts and reconciliation, these figures are deliberately not count forecasts. No Uganda count illustration is appropriate.

## Uncertainty and self-check

No onset-to-report line list or historical snapshot/vintage revisions are available, so neither the endpoint increments nor old backlogs identify a precise current delay distribution. The DRC intervals reflect the missing final report day, persistent partial surveillance submission and reconciliation; Uganda intervals are wider because the national data are 47 days stale and the profile is conditional. The CSV has 18 rows per country, all values are in `[0,1]`, all interval endpoints obey `lo90 <= lo50 <= median <= hi50 <= hi90`, every median still-missing path is non-increasing, and each median PMF sums exactly to `unreported_this_week`. This remains a recoverable reporting-delay/backfill nowcast, distinct from permanent undercount.
