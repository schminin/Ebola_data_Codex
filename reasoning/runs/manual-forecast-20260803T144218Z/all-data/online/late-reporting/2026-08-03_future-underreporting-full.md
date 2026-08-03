# Recoverable reporting-delay nowcast — 3 August 2026

## Scope and interpretation

- **Forecast date / frozen issue time / source commit:** 2026-08-03 / 2026-08-03T14:42:20Z / `81c55f87c85c782fa63c2a8875e43b2a1ddbf311`.
- **Current occurrence/reporting-week cohort:** week ending **2026-08-02** (Sunday). Late-report horizons end on 2026-08-09, 2026-08-16, 2026-08-23 and 2026-08-30.
- **Country scope:** DRC and Uganda, as specified in the task. DRC had confirmed cases through 31 July and active transmission in the frozen spread summary. Uganda is retained as the cross-border affected-country reporting tail, although the same summary says its national episode was declared over on 28 July; its estimates are therefore explicitly conditional on a true current-week event, not evidence of continuing transmission. France (a single imported physician, no secondary transmission) and Germany (medical evacuation) are excluded because they are medevac/import-only episodes.
- **Anchors:** DRC 2026-08-01 (latest INSP cumulative point); Uganda 2026-07-28 (latest dashboard snapshot). In other words, the DRC week is one day right-truncated and Uganda's frozen public dashboard is five days behind the week end.

This is a **recoverable reporting-delay/backfill nowcast**, not a projection of infections, reported counts, or the permanent undercount. `unreported_this_week` is the portion of the true occurrence-week cohort absent from that week's report. `late_report_fraction` assigns the portion expected to arrive in each following reporting week. `still_unreported_fraction` is the remaining cumulative fraction; after +4 it can arrive later *or* be never captured, so it is only a bridge to the separately estimated permanent-underreporting tail.

## Source trail

All outbreak figures and operational evidence below are from the frozen repository—no web outbreak total or delay distribution was used.

| Purpose | Frozen input and relevant date |
|---|---|
| DRC national cumulative confirmed cases/deaths | `data/processed/DRC_numerical_data_daily.csv`, through 2026-08-01 (3,748 cases; 1,657 deaths); provenance and INSP SitRep 79 links are retained in `data/processed/DRC_numerical_data_daily_metadata.json`, including [SitRep 79 PDF](https://insp.cd/wp-content/uploads/2026/08/SitRep_MVE_RDC_N_079_01-08-2026.pdf). |
| Uganda cases, deaths, contacts, testing and freshness | `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`, all through 2026-07-28. |
| Transmission status, data quality, access, testing and response | `data/{context,spread,npi,pharma}-summaries/*.json` and `data/web_research/{acceptance,effectiveness,other_findings}_summary.json`, read on 2026-08-03. Their embedded report histories contain the supporting INSP/WHO/Africa CDC dates and URLs. |
| Mobility/cross-border context | `data/raw/bdbv2026_mobility_data/` and `data/processed/README_bdbv2026_mobility_data.md`, reviewed 2026-08-03. These are static or pre-outbreak-period connectivity/exposure products, not a report-date delay triangle; they were not used to set a numerical delay probability. |
| Previous run (calibration context only) | `reasoning/2026-07-28_future-underreporting-full.md` and read-only `prior_forecasts/future_underreporting/2026-07-28_full.csv`; values were not copied. |
| Nowcasting method only | Höhle & an der Heiden, 2014, [Bayesian nowcasting during the STEC O104:H4 outbreak](https://doi.org/10.1111/biom.12194), accessed 2026-08-03; McGough et al., 2020, [Nowcasting by Bayesian Smoothing](https://doi.org/10.1371/journal.pcbi.1007735), accessed 2026-08-03; WHO, [Diagnostic testing for Ebola and Marburg virus diseases: interim guidance](https://www.who.int/publications/i/item/B09221), 20 December 2024, accessed 2026-08-03. These support correction for right-truncated reporting delays and treating confirmation as a multi-stage surveillance/laboratory process. No external numerical delay parameter was imported. |

## Right-truncation and delay-shape evidence

### DRC

The current 27 July–2 August report-date week contains observations through 1 August only. Cumulative confirmed totals rose from 3,262 to 3,748: **486 cases**, and deaths rose from 1,437 to 1,657: **220 deaths**. There were only four published dates in those six observed calendar days (27 July, 30 July, 31 July and 1 August). The 30 July release contributed **245 cases (50.4%)** and **100 deaths (45.5%)** of the partial-week increments. This is direct evidence of a material batch/release process at the right edge, though report-date increments cannot distinguish old occurrence-week cohorts from new events. For comparison, the complete 20–26 July report-date week increased by 839 cases and 470 deaths.

The 1 August context summary says data remain provisional and subject to laboratory investigation, reclassification, retrospective geographic allocation, data harmonisation and batch reporting; it also records unresolved surveillance/laboratory discrepancies. Contact follow-up was only 80.1% nationally and 66.2%–75.1% in several provinces, with no usable data for several Ituri zones. Only 32.4% of confirmed infections had been identified through contact follow-up, and local diagnostic capacity remained constrained (on 30 July, one of 13 planned Haut-Uélé laboratories was operational; specimen/form problems impaired timeliness in Tshopo). These support substantial right truncation and a 3–4 week tail.

The tail is not made arbitrarily long: the prior North Kivu laboratory backlog was reported cleared by 5 July, while mobile/point-of-care testing and 19 diagnostic laboratories/testing units had been deployed by late July. This supports placing most recoverable mass in +1 and +2, while allowing continuing batch reporting and access constraints to retain a smaller +3/+4 component. Deaths receive a slower/heavier tail: post-mortem swab and safe-burial refusal delayed confirmation on 1 August, and mortality surveillance/referral may require later investigation and attribution. The current observed batch also affected deaths strongly.

### Uganda

The Uganda case series remains at **20 confirmed cases** from 21 June through the 28 July anchor, and the latest dashboard snapshot has **2 deaths, 0 active contacts, 0 admissions, 18 recoveries, 821 contacts completing follow-up, and 2,482 people tested**. The frozen spread summary records the latest confirmed case as 21 June and the national declaration on 28 July. That response evidence favours a short delay shape, conditional on an event: rapid contact tracing and pre-positioned response capacity should bring most recoverable reports in +1/+2, and leave a small four-week residual.

However, no national dashboard observations cover 29 July–2 August. That five-day reporting freshness gap is the main source of the larger current-week incompleteness interval than one would infer from the quiet observed series alone. There is no non-zero current-week report numerator from which to infer a hidden cohort size; the output estimates *fractions conditional on a true occurrence-week case/death*. It must not be read as evidence of a renewed Uganda outbreak.

Static cross-border mobility data document exposure/connectivity but do not resolve this reporting lag: the processed border series is a seven-point-of-entry static mean, and the relevant Flowminder products cover April–June windows. I therefore use them only as context for retaining uncertainty, rather than as time-aligned delay evidence.

## Model, PMFs and arithmetic

The standard approach is a reporting triangle indexed by occurrence/onset week and report week, from which a Bayesian model estimates delay probabilities while correcting the right-truncated edge. The frozen input contains aggregate cumulative **report-date** totals and qualitative revision evidence, but no such triangle, onset dates, or paired historical snapshots. A fitted Bayesian triangle model would therefore manufacture identification. I instead specify five ordered, correlated, evidence-calibrated reporting-delay PMF scenarios (`lo90`, `lo50`, median, `hi50`, `hi90`). This is a transparent scenario analogue of the delay component of a nowcast; its deliberately broad interval reflects the unidentifiable triangle.

In the table, `h0` is the fraction reported in the occurrence week; `+1`–`+4` are incremental late-report fractions; and `residual` is still missing after +4. Values in a row sum to one. The CSV's headline quantity is `unreported_this_week = 1 − h0`.

| Country / metric | Median PMF: h0, +1, +2, +3, +4, residual after +4 | Median unreported this week (90% interval) | Interpretation |
|---|---:|---:|---|
| DRC cases | 0.400, 0.310, 0.150, 0.075, 0.035, 0.030 | 0.600 (0.280–0.820) | 0.460 of the cohort is expected to arrive in +1/+2; 0.030 remains after +4. |
| DRC deaths | 0.300, 0.270, 0.200, 0.120, 0.055, 0.055 | 0.700 (0.400–0.900) | Less on-time ascertainment and more mass after +2 reflect post-mortem/attribution delay. |
| Uganda cases | 0.500, 0.300, 0.110, 0.040, 0.020, 0.030 | 0.500 (0.220–0.800) | Conditional recovery is front-loaded (+1), but the stale dashboard widens h0 uncertainty. |
| Uganda deaths | 0.440, 0.300, 0.140, 0.060, 0.025, 0.035 | 0.560 (0.280–0.840) | Mortality classification shifts modestly more recoverable mass into +2/+3. |

For every scenario, including the interval scenarios, the accounting identity is enforced exactly before three-decimal formatting:

`unreported_this_week = late(+1) + late(+2) + late(+3) + late(+4) + still_unreported(+4)`

and `still_unreported(+k) = unreported_this_week − sum(late(+1)...late(+k))`. For example, the DRC median case calculation is `0.600 = 0.310 + 0.150 + 0.075 + 0.035 + 0.030`; the death calculation is `0.700 = 0.270 + 0.200 + 0.120 + 0.055 + 0.055`.

## Implied counts for scale only

These are algebraic checks, **not** count forecasts. If the observed DRC partial-week report-date increments were treated as the median on-time share of the same occurrence-week cohort, 486 cases / 0.400 implies a cohort of about **1,215** and later additions of about **377, 182, 91 and 43** at +1 through +4, leaving about **36** absent after +4. The analogous 220 deaths / 0.300 implies about **733** deaths and later additions of about **198, 147, 88 and 40**, with about **40** absent after +4. The numerator can contain older cohorts and true incidence can change, so neither calculation estimates future reports.

Uganda has zero observed reports in the designated week and no dashboard data after 28 July. Dividing zero by the assumed on-time fraction would falsely imply a zero true cohort and is not informative; no implied count is presented.

## Output and validation

Generated with `tmp/late_reporting_nowcast_20260803.py`:

- [`forecasts/future_underreporting/2026-08-03_full.csv`](/work/forecasts/future_underreporting/2026-08-03_full.csv)

The script validated 36 rows (18 per country), the requested header, `[0,1]` bounds, interval ordering (`lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`), each scenario's accounting identity, and non-increasing `still_unreported_fraction` across horizons. The principal uncertainty is structural: without an occurrence-date/report-date triangle, a current batch release cannot be allocated uniquely among historical cohorts. The +4 residual is not a permanent-undercount estimate.
