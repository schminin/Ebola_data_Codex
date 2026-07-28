# Recoverable reporting-delay nowcast — 28 July 2026

## Scope, dates and interpretation

- **Forecast date / frozen issue time:** 2026-07-28 / 2026-07-28T00:25:52Z.
- **Current occurrence/reporting-week cohort:** week ending **2026-07-26** (Sunday). The late-report horizons therefore end on 2026-08-02, 2026-08-09, 2026-08-16 and 2026-08-23.
- **Affected countries:** Democratic Republic of the Congo (DRC) and Uganda. Uganda is retained because it remains in active outbreak surveillance / the 42-day no-new-case period, even though its reported series is silent. Single imported/recovered medevac-only countries are excluded; they do not represent ongoing local transmission.
- **Anchors:** DRC 2026-07-25 (latest INSP series point) and Uganda 2026-07-21 (latest national dashboard snapshot). Thus the DRC last point is one day short of the week ending and the Uganda anchor is five days before it (seven days stale at issue time).

This is a **recoverable reporting-delay/backfill nowcast**, not a forecast of incident infections or of reported counts over the next month. It estimates the fraction of a true occurrence-week cohort that was absent from that week's report but should arrive within four further reporting weeks. `still_unreported_fraction` at +4 is the residual absent after that window; it may be reported still later or never captured. It is only a bridge to, and not an estimate of, the separately assessed permanent undercount.

## Source trail

All outbreak numbers and qualitative outbreak assertions below come from the frozen repository; no online outbreak figure was used.

| Purpose | Frozen input | Date / provenance retained in the input |
|---|---|---|
| DRC cumulative confirmed cases and deaths | `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json` | Values through 2026-07-25. Metadata links the INRB-UMIE processed series ([cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv), [deaths](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv)) and INSP SitRep 72, 25 July ([PDF](https://insp.cd/wp-content/uploads/2026/07/SitRep_MVE_RDC_N%C2%B0_72_25-07-2026.pdf)). |
| Uganda cases, deaths, contacts, testing and dashboard freshness | `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json` | National dashboard snapshot through 2026-07-21; repository provenance: [INRB-UMIE BDBV2026-Data](https://github.com/INRB-UMIE/BDBV2026-Data). |
| Reporting dynamics, transmission status and operational constraints | `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, `data/pharma-summaries/pharma_summary.json`, `data/web_research/{acceptance,effectiveness,other_findings}_summary.json` | Source histories embedded in those records; latest relevant INSP date 2026-07-25, Africa CDC date 2026-07-21, and web-research access dates 2026-07-27/28. |
| Method only—not outbreak counts or numerical EVD delay parameters | Höhle & an der Heiden (2014), [*Bayesian nowcasting during the STEC O104:H4 outbreak in Germany*](https://doi.org/10.1111/biom.12194), accessed 2026-07-28; McGough et al. (2020), [*Nowcasting by Bayesian Smoothing*](https://doi.org/10.1371/journal.pcbi.1007735), accessed 2026-07-28; WHO, [*Diagnostic testing for Ebola disease and Marburg virus disease: interim guidance*](https://www.who.int/publications/i/item/B09834), 9 July 2026, accessed 2026-07-28. | The papers support modelling the right-truncated reporting-delay distribution and its uncertainty; WHO supports treating confirmation/reporting as a multi-stage process. **No numerical delay parameter or outbreak figure was imported from the web.** |

The 27 July prior in `reasoning/2026-07-27_future-underreporting-full.md` was read as prior context only. This assessment was independently re-derived from the frozen inputs and the 28 July issue-time contract.

## Reporting-dynamics evidence

### DRC

The 20–25 July partial reporting week rose from 2,423 to 3,200 confirmed cases and from 967 to 1,405 confirmed deaths: **777 cases and 438 deaths** in six observed report dates. The preceding 13–19 July report-date week rose by 460 cases and 248 deaths. On 22 July alone the cumulative series rose by **369 cases (47.5% of the current partial-week case increment)** and **236 deaths (53.9% of the death increment)**. These are report-date increments, not patient event dates, but they demonstrate material batching/right-edge instability.

The context summary records that DRC epidemiological data are provisional and subject to laboratory investigation, reclassification, retrospective geographic allocation and harmonisation, and that the most recent epi week in the 19 July report was incomplete because of reporting delays. It also records delayed results, weak data integration, limited laboratory logistics and complementary-test shortages; incomplete contact follow-up on 25 July (75.6% Ituri, 83.7% North Kivu, 64.8% Haut-Uélé, 90.9% Tshopo); armed-access constraints; and payment-related response disruption/strike. Conversely, the prior North Kivu laboratory backlog was cleared by 5 July, so a large share of recoverable reporting delay is expected to clear in the first two weeks rather than remain indefinitely.

Deaths are given a slower tail than cases: the summaries report post-mortem-swab and safe-burial resistance, persistent disrupted burial operations, and 65.4% of deaths during 13–19 July occurring outside designated treatment centres. Those mechanisms prolong detection, investigation and attribution even after case-confirmation reporting begins.

### Uganda

The Uganda series has remained at 20 confirmed cases from 21 June through its 21 July anchor; the latest snapshot reports 2 deaths, 0 active contacts, 0 admissions, 821 contacts completing follow-up, 18 recoveries and 2,482 people tested. The frozen summaries record the last confirmed case on 21 June, last discharge on 16 July, and entry into the required 42-day countdown. These indicate much faster expected catch-up and a smaller four-week residual if a current-week event exists.

The point estimate is necessarily conditional: there are no reported 20–26 July events and no data after 21 July, so a current-week report-date count cannot identify a denominator or justify an implied late count. The broad intervals reflect the stale right edge and residual importation risk, not evidence of a hidden DRC-scale outbreak. Uganda's death tail remains modestly slower than its case tail because definitive death attribution can lag a case notification.

## Model and chosen delay PMFs

Published nowcasting approaches estimate reporting-delay probabilities from a reporting triangle (event/onset week by report week), then correct the right-truncated current weeks. The available frozen series are aggregate cumulative report-date totals plus qualitative revision evidence; they do **not** contain such a triangle. Fitting a formal Bayesian triangle model would therefore imply information the data cannot identify. I instead use five correlated, evidence-calibrated delay-PMF scenarios (`lo90`, `lo50`, median, `hi50`, `hi90`). Their ordered scenario values create the reported central 50% and 90% intervals. This is a transparent analogue of the reporting-delay component of a nowcast, with uncertainty deliberately widened for DRC operational instability and Uganda's stale anchor.

Each PMF is: on-time fraction at horizon 0; incremental late-report fractions at +1 through +4; and residual after +4. For each scenario,

`unreported_this_week = late(+1) + late(+2) + late(+3) + late(+4) + residual(+4)`

and `still_unreported(+k) = unreported_this_week − cumulative late reports through +k`.

| Country / metric | Median PMF: h0, +1, +2, +3, +4, residual after +4 | Median unreported this week (90% interval) | Delay interpretation |
|---|---:|---:|---|
| DRC cases | 0.420, 0.300, 0.140, 0.070, 0.035, 0.035 | 0.580 (0.300–0.800) | 0.440 of the true cohort is expected to surface in +1/+2; a 0.035 residual remains after +4. |
| DRC deaths | 0.320, 0.280, 0.180, 0.110, 0.060, 0.050 | 0.680 (0.400–0.880) | Death attribution moves more recoverable mass into +2 through +4; residual is 0.050. |
| Uganda cases | 0.640, 0.220, 0.070, 0.025, 0.010, 0.035 | 0.360 (0.160–0.650) | Conditional on a true event, recovery is mainly in +1; small residual. |
| Uganda deaths | 0.580, 0.235, 0.095, 0.040, 0.015, 0.035 | 0.420 (0.180–0.740) | Conditional on a true death, classification modestly shifts recovery later. |

For example, DRC case arithmetic is `0.580 = 0.300 + 0.140 + 0.070 + 0.035 + 0.035`; DRC death arithmetic is `0.680 = 0.280 + 0.180 + 0.110 + 0.060 + 0.050`. Thus the +4 residuals are not permanent-undercount estimates and are never added to a transmission forecast.

### Implied counts for scale only

These checks are deliberately not forecasts. If the 777 DRC case report-date increment were treated as the median on-time share (0.420) of the current occurrence-week cohort, the implied cohort would be about 1,850 cases and its expected +1/+2/+3/+4 additions about 555/259/130/65, with about 65 still absent after +4. Analogously, using 438 deaths as the median on-time share (0.320) gives an illustrative 1,369-death cohort and +1/+2/+3/+4 additions about 383/246/151/82, with about 68 still absent after +4. This algebra only illustrates the PMF scale: the observed increments can include older cohorts and true incidence change, so it is not used as a count forecast. No analogous Uganda count is calculated because its observed current-week numerator is zero.

## Output and validation

The CSV was generated and checked by `tmp/late_reporting_nowcast_20260728.py`. It writes [`forecasts/future_underreporting/2026-07-28_full.csv`](/work/forecasts/future_underreporting/2026-07-28_full.csv), with 36 data rows (18 per country) and the requested header. The mechanical checks passed:

- all reported fractions are within [0,1];
- each interval obeys `lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90`;
- every country/metric has one horizon-0 row plus four late and four cumulative-still rows;
- for every median, `unreported_this_week = sum(late +1…+4) + still(+4)` to 0.001, and each still-unreported sequence is non-increasing.

The dominant uncertainty is structural: aggregate cumulative report-date releases cannot assign an individual report to its occurrence week or cleanly separate a backlog release from actual acceleration. DRC's discontinuous release and operating constraints support high, broad right truncation, while decentralised testing can make catch-up faster and expose older cases simultaneously. Uganda's fractions should not be interpreted as a signal of ongoing hidden transmission; its reported current-week count remains zero.
