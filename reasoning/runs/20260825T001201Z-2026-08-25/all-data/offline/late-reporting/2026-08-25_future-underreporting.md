# Recoverable reporting-delay nowcast — 25 August 2026

## Scope and frame

This is a population-level nowcast of **recoverable reporting delay/backfill** for an occurrence-week cohort. It is not a four-week incidence forecast and it does not estimate permanent undercount. The `still_unreported_fraction` at +4 is simply the residual expected to remain absent after four weeks; it is the bridge to, but not an estimate of, permanently missed cases or deaths.

`forecast_date` is 2026-08-25 and the frozen issue time is 2026-08-25T00:24:36Z. The most recent reporting week ends on Sunday **2026-08-23** (17–23 August). The four late-report weeks end on 2026-08-30, 2026-09-06, 2026-09-13, and 2026-09-20. The common data `anchor_date` is **2026-08-20**, the last date with internally consistent DRC case *and* death totals. Countries retained are DRC and Uganda, as required for the current cross-border outbreak scope. France is excluded: the context material records an imported, recovered episode with no secondary transmission, not ongoing domestic transmission.

Uganda formally declared its outbreak over on 28 July and its last confirmed case was on 22 June. It is retained here only as the task-specified, cross-border-affected country and its numbers are a deliberately broad conditional delay profile for a possible 17–23 August occurrence cohort, not a claim that such a cohort occurred.

## Repository evidence and arithmetic

Only frozen repository material was used. I read `data/processed/DRC_numerical_data_daily.csv`, `data/processed/DRC_numerical_data_daily_metadata.json`, the three Uganda numerical files in `data/processed/uganda/`, the current context/spread/NPI/pharma summaries, the acceptance/effectiveness/other-findings web summaries, the mobility README and border-movement README, and `reasoning/2026-08-18_future-underreporting.md` as a prior for comparison only. Broad reported-versus-true burden statements in the qualitative sources were not converted into delay parameters because they concern total under-ascertainment rather than recoverable delay.

### DRC: truncation and delay shape

1. The DRC daily file gives valid cumulative totals of 5,105 cases / 2,420 deaths on 17 August and 5,375 / 2,557 on 20 August. Thus the observed change over 17–20 August is `5,375 − 5,105 = 270` case reports and `2,557 − 2,420 = 137` death reports. The last reliable pre-week figures are 4,945 / 2,325 on 15 August; using them only as a wider, malformed-row-bridging check gives `5,375 − 4,945 = 430` cases and `2,557 − 2,325 = 232` deaths by 20 August. The 16 August and 22 August fallback rows are not treated as revisions: the metadata records their extracted confirmed-case values as `1` and `2,642`, respectively, incompatible with adjacent cumulative totals. The 21 August row has cases but no deaths. Therefore four of the seven cohort-week days are beyond the defensible common anchor, a direct right-truncation signal.
2. The preceding stable reporting interval, 17–20 August, has daily case increments of `5,208 − 5,105 = 103`, `5,290 − 5,208 = 82`, and `5,375 − 5,290 = 85`; death increments are `2,516 − 2,420 = 96` and `2,557 − 2,516 = 41` (the 18 August death total is missing). This shows reporting was continuing, but the missing values and malformed fallback extractions mean it cannot identify a precise onset-to-report lag distribution.
3. `data/context-summaries/context_summary.json` records the authoritative high-level delay dynamics: figures remain subject to continuous cleaning, reclassification and harmonisation; WHO shaded the most recent epidemiological week as incomplete because of reporting delays; and for the week to 26 July, **272 of 839** additional confirmed cases and **174 of 470** additional confirmed deaths were retrospectively reconciled. Arithmetic: `272 / 839 = 0.324` and `174 / 470 = 0.370`. The same summary identifies a 22 July harmonisation jump from 2,536 to 2,905 cases (`369`) and from 1,033 to 1,269 deaths (`236`), explicitly not all new 24-hour notifications. It also documents retrospective attachment of earlier deaths and continued data-quality incompleteness. These observations support a sizeable first-two-week catch-up and a longer death tail, rather than interpreting the raw increments as incidence.
4. The qualitative summaries document improvements to surveillance/data collection, which supports a material early catch-up component after reports resume, but continued incomplete provincial data, access constraints, reconciliation and retrospective death attribution support a non-zero +3/+4 tail. No operational or clinical material is used. The mobility README and cross-border-movement README describe historical/static movement measures, not report-date or onset-date series; they were therefore not used quantitatively for reporting delay.

### Uganda: data gap

`data/processed/uganda/numerical_data_uganda_metadata.json` says the dashboard is as of 28 July, with 20 cumulative confirmed cases; `numerical_data_uganda_cases.csv` records no new confirmed case from 22 June through 28 July; and `numerical_data_uganda_numerical_values.csv` shows 20 cases and two deaths on 28 July. The context summary records the 28 July end declaration but continuing cross-border surveillance because DRC transmission persists. There is no August Uganda occurrence-date, report-date, revision, or backlog series in this repository. Thus the 26-day gap from the 28 July observation to the 23 August cohort end dominates the uncertainty. It supports very high conditional current-week non-observation but does **not** establish that an August Uganda cohort exists.

## Chosen delay PMF and mapping

All entries are fractions of the true 17–23 August occurrence-week cohort. `u` is the fraction missing from the current-week report. `+1` through `+4` are the incremental shares arriving late in each subsequent reporting week. The final column is the residual still missing after four weeks.

| Country / metric | u | +1 | +2 | +3 | +4 | still missing +4 |
|---|---:|---:|---:|---:|---:|---:|
| DRC cases | 0.750 | 0.330 | 0.190 | 0.100 | 0.045 | 0.085 |
| DRC deaths | 0.800 | 0.290 | 0.205 | 0.130 | 0.070 | 0.105 |
| Uganda cases (conditional) | 0.950 | 0.420 | 0.230 | 0.130 | 0.080 | 0.090 |
| Uganda deaths (conditional) | 0.970 | 0.360 | 0.230 | 0.160 | 0.100 | 0.120 |

Median coherence arithmetic:

- DRC cases: `0.330 + 0.190 + 0.100 + 0.045 + 0.085 = 0.750`; still missing is `0.420, 0.230, 0.130, 0.085`.
- DRC deaths: `0.290 + 0.205 + 0.130 + 0.070 + 0.105 = 0.800`; still missing is `0.510, 0.305, 0.175, 0.105`.
- Uganda cases: `0.420 + 0.230 + 0.130 + 0.080 + 0.090 = 0.950`; still missing is `0.530, 0.300, 0.170, 0.090`.
- Uganda deaths: `0.360 + 0.230 + 0.160 + 0.100 + 0.120 = 0.970`; still missing is `0.610, 0.380, 0.220, 0.120`.

The DRC case profile deliberately places 0.520 of the cohort's true cases into the first two late weeks, consistent with a catch-up after the current common data cutoff and the observed batch-reconciliation history. The death profile moves only 0.495 by +2 and retains a larger 0.105 four-week residual because the source specifically documents retrospective mortality attachment and larger retrospective death share. The Uganda profiles are wider and have a larger tail because they are driven by absent current data, not a measured Uganda delay distribution.

## Implied counts for context only

These are mechanical illustrations, **not** independent count forecasts. If the DRC's 15-to-20 August published increases (430 cases and 232 deaths) are treated as the available current-week reports, then the medians imply true cohort sizes of `430 / (1 − 0.750) = 1,720` cases and `232 / (1 − 0.800) = 1,160` deaths. Applying the PMFs yields illustrative late reports of about 568, 327, 172 and 77 cases in +1 through +4 (about 146 still absent after +4), and about 336, 238, 151 and 81 deaths (about 122 still absent after +4). The malformed 16 August row and absence of post-20 August common data make these illustrations especially uncertain.

No corresponding Uganda count calculation is appropriate: the observed current cohort count is zero and no August cohort is evidenced, so division by the on-time fraction would create a speculative count. The CSV therefore reports fractions only.

## Uncertainty and interpretation

The widest uncertainty is whether portions of DRC's recent cumulative movement represent contemporaneous reporting, old backfill, or reclassification; the source does not provide a linked onset-date/report-date line list from which to estimate this directly. The common DRC anchor is conservative because later individual-metric observations are incomplete and the dated fallback extractions contradict adjacent totals. Uganda's intervals are intentionally much wider because the domestic dashboard is stale and the country had formally ended its known outbreak; continued cross-border risk is not evidence of a new cohort.

The CSV intervals are ordered `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`, all fractions are strictly between zero and one, and the medians are arithmetically coherent. This remains a recoverable reporting-delay/backfill nowcast. It must not be read as a prediction of four-week case/death totals or as a permanent-underreporting estimate.
