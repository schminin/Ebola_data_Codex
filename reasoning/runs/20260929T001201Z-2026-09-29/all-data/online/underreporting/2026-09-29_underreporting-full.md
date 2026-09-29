# 2026-09-29 DRC permanent-underreporting nowcast

## Scope, cutoff, and anchor

This is a **present-state nowcast of permanent under-ascertainment**, not a forecast of transmission or future counts and not a reporting-delay estimate. The frozen issue time is 2026-09-29T08:48:40Z. It estimates the fraction of all DRC events occurring on or before the anchor that will **ever** be reported as confirmed. Events merely pending reconciliation or late reporting are excluded from the undercount definition.

The latest DRC row at or before the cutoff with either cumulative value is 2026-09-26. It contains both values, so that is the common anchor:

| Metric | Confirmed at anchor | In-repository source |
|---|---:|---|
| Cases | 8,067 | data/processed/DRC_numerical_data_daily.csv |
| Deaths | 3,901 | data/processed/DRC_numerical_data_daily.csv |

The apparent confirmed-count CFR is 3,901 / 8,067 = 0.483575 (48.36%). The provenance metadata identify the official INSP-derived daily cumulative series and confirm its latest values/date in data/processed/DRC_numerical_data_daily_metadata.json. All current-outbreak counts in this note come from that repository series, not the web.

I reviewed the newest numerical series; all current qualitative collections under data/{context,spread,npi,pharma}-summaries/; the web-research summaries; and data/processed/README_bdbv2026_mobility_data.md. The latest context run screened reports through 26 September; the latest spread and pharmaceutical runs are dated 28 September. Mobility describes movement and coverage limits but supplies no measurement of eventual DRC case/death ascertainment, so it was not converted into a reporting multiplier. Likewise, the NPI and pharmaceutical collections have no independent permanent-capture measure and were not double counted.

## Evidence used and what it implies

| Signal | Evidence and arithmetic | Direction for permanent reporting |
|---|---|---|
| Independent all-source case benchmark | The WHO IHR Committee's 12-August triangulation placed the true epidemic size at 3--4 times that reflected by surveillance. As a reporting-rate reference this is 1/4 = 0.250 to 1/3 = 0.333, with geometric midpoint 1/sqrt(3*4) = 0.288675. This is an external epidemiological benchmark, not a current count. | Strongly lower case capture; supplies the case distribution's central external anchor. |
| Apparent severity check | The repository-series apparent CFR is 48.36%. The 25--51% historical BDBV CFR range is broad and outcome timing is unresolved, so the ratio is only a consistency check, not a multiplier. At the selected medians, implied true CFR is 0.483575 * 0.260 / 0.410 = 0.3066 (30.7%), inside that broad range. | Compatible with missed non-fatal cases; does not by itself identify case or death capture. |
| Case finding and contact reach | The current repository context summary records national contact follow-up of 79.9% on 19 September, below its operational threshold, explicitly affected by reduced reporting completeness; it also records continuing gaps in the major transmission provinces. The in-repository summary of the WHO assessment records that follow-up among already-listed contacts did not resolve incomplete lists or chains. | Lowers case reporting, especially its lower tail; listed-contact follow-up is not interpreted as the population reporting rate. |
| Care-seeking, access, and data completeness | Repository context entries through 26 September describe insecurity-constrained surveillance access, community resistance/refusals, weak community-engagement reporting in Ituri (32.1% on 22 and 24 September; 35.7% on 23 September), and continuing mobility/connectivity constraints on surveillance reporting. | Lowers both metrics and widens uncertainty. These indicators are correlated, so they enter once as a net adjustment rather than as independent multipliers. |
| Death visibility versus missed community deaths | WHO characterizes deaths as relatively more reliable growth indicators than cases. Conversely, the repository context summary documents a retrospective review finding 45 previously unnotified community deaths, high community-death shares in earlier reporting periods, and, on 22 September, an 18.3% gap in completion of death-related alert assessment in Ituri, with later gaps still reported through 26 September. | Fatal events should be more visible than non-fatal illness, so death capture exceeds case capture; documented gaps rule out assuming complete death capture and set a substantial lower tail. |
| Suspected counts, harmonization, and delay | In the series metadata the suspected-case and suspected-death fields last update on 4 August and 11 July, respectively, and are not comparable to the current confirmed cumulative totals. The series and summaries also record carry-forwards, harmonization and reporting incompleteness. | No numerical suspected/confirmed multiplier is applied. Potential late reporting/reconciliation is intentionally left to the separate late-reporting task, not relabelled as permanent underreporting. |

The web source used for the first, third, and death-visibility signals is the [WHO IHR Emergency Committee meeting report](https://www.who.int/news/item/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo---meeting-report), published 2026-08-28 and accessed 2026-09-29. It provides the 3--4-fold triangulation, notes incomplete contact lists/chains, and describes fatal outcomes as relatively more reliably ascertained. The historical-CFR check uses the [CDC MMWR risk assessment](https://www.cdc.gov/mmwr/volumes/75/wr/mm7522e2.htm), published 2026-06-11 and accessed 2026-09-29 (25--50% prior-outbreak range), corroborated in data/web_research/flexible_summary.json by the cited BMC review. Neither web source provides a current-outbreak count used here.

Signals not identified by the permitted evidence include a linked onset-to-outcome record, a probability sample of community illness/death, capture-recapture source overlap, and an eventual classification audit. Accordingly, neither CFR nor community-death share is treated as a direct measurement of underreporting.

## Distribution and calculation

The model is a transparent, judgemental inverse-CDF elicitation for exactly one reporting-rate distribution per metric: r = ever reported confirmed / true. It deliberately combines correlated signals jointly rather than multiplying contact, access, and community-reporting percentages.

For cases, the WHO 3--4 factor reference supplies a base median reporting rate of 0.288675; the named CASE_CURRENT_GAP_ADJUSTMENT = -0.028675 sets the combined median to 0.260. The adjustment represents the combined contemporary contact-list, access, trust, and reporting-completeness evidence, not a measured fractional loss. For deaths, the named relative-visibility base is DEATH_VISIBILITY_BASE_RATE = 0.550; the named DEATH_ASSESSMENT_GAP_ADJUSTMENT = -0.140 sets the median to 0.410. The latter is a conservative synthesis of relative fatal-event visibility and documented death-notification gaps, not an interpretation of the 18.3% alert gap as the percentage of all deaths missed.

The full distribution is linearly interpolated between these named inverse-CDF knots; p00 and p100 only define finite extreme tails. They are the method inputs, and so reproduce every requested output percentile.

| Metric | p00 | p05 | p25 | p50 | p75 | p95 | p100 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Cases: reporting rate | 0.080 | 0.115 | 0.185 | 0.260 | 0.335 | 0.440 | 0.540 |
| Deaths: reporting rate | 0.120 | 0.170 | 0.275 | 0.410 | 0.545 | 0.680 | 0.800 |

For any requested percentile p, the script computes r(p) from the adjacent knots. It then applies the monotone transforms before rounding:

~~~
underreporting_rate(p)   = 1 - r(1-p)
underreporting_factor(p) = 1 / r(1-p)
~~~

Thus lo90 is p05, lo80 p10, ..., lo10 p45, median p50, and the hi bounds are p55 through p95. Rates are rounded to three decimal places; factors to two. The runtime contract is [reasoning/code/underreporting_nowcast_2026-09-29.py](code/underreporting_nowcast_2026-09-29.py). It reads the anchor directly from the processed DRC series, computes the knots/percentiles/transforms, asserts all unrounded invariants, and writes the CSV. Its stdout for the final run gives the corrected-total context below.

| Metric | Reporting median | Implied total at median (context only) | Reporting p05--p95 |
|---|---:|---:|---:|
| Cases | 0.260 | 8,067 / 0.260 = 31,026.92 | 0.115--0.440 |
| Deaths | 0.410 | 3,901 / 0.410 = 9,514.63 | 0.170--0.680 |

These totals are not output forecasts and are shown only to make the rates interpretable. The higher death reporting rate is justified by relative visibility, while its wide interval retains the documented community-death and access gaps.

## Prior comparison

The mounted 2026-09-22 reasoning/forecast was treated as a prior calibration, not copied. Its DRC anchors were 7,672 cases and 3,699 deaths on 19 September; the present series anchor is 395 cases and 202 deaths higher. That seven-day difference cannot validate permanent underreporting because it mixes events after the old anchor with ordinary reporting/reconciliation, which this task deliberately excludes.

The prior case median factor was 3.85 (90% interval 2.27--8.00) and the death median was 2.44 (1.54--5.56). The new evidence retains those medians (case 3.85; death 2.44) rather than infer a trend from routine count growth, but widens the low-capture tails: case p05 reporting moves from 0.125 to 0.115 and death p05 from 0.180 to 0.170; the death high-capture tail also widens from 0.650 to 0.680. This change follows the newly available late-September repository evidence on incomplete community engagement and death-alert assessment, while preserving the WHO factor as the central case benchmark.

## Output validation

Final output: forecasts/underreporting/2026-09-29_full_v2.csv (the _v2 suffix follows a local reproducibility rerun in this workspace).

The generator checked, before output, that there are exactly six rows and the header is exactly the required 24-column header; every reporting rate is in (0,1], every underreporting rate in [0,1), and every factor is at least one. For both metrics, all 19 unrounded percentiles are ordered from lo90 through median to hi90; complement/inverse bounds use the reversed reporting quantile. Consequently all three rows for a metric describe the same distribution before requested rounding; direct post-write validation of the rounded values is recorded with this run. This remains a DRC-only present-state estimate of events up to 2026-09-26, distinct from late reporting and from any four-week count, regime, or spillover forecast.

