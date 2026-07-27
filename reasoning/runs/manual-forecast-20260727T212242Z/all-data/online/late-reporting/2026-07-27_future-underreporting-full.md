# Recoverable reporting-delay nowcast — 27 July 2026

## Scope and dates

- **Forecast date / frozen issue time:** 2026-07-27 / 2026-07-27T21:22:44Z.
- **Current occurrence/reporting-week cohort:** week ending **2026-07-26** (Sunday). Horizon +1 through +4 therefore end on 2026-08-02, 2026-08-09, 2026-08-16 and 2026-08-23.
- **Affected countries retained:** Democratic Republic of the Congo (DRC) and Uganda. Uganda is retained because it was still in its 42-day end-of-outbreak surveillance period, despite a silent reported series; France and Germany are excluded as medevac-only reporting locations with no ongoing transmission.
- **Anchors:** DRC 2026-07-25 (latest INSP series value); Uganda 2026-07-21 (latest national dashboard snapshot, six days stale at issue time).

This is a **reporting-delay/backfill** nowcast: it estimates the share of a current-week true cohort that is absent at that week's first report but is likely to be added over the next four reporting weeks. It is not a forecast of future transmission or a replacement estimate for total infections. `still_unreported_fraction` at +4 is the part still absent after this four-week window; it may include cases reported later as well as never-captured cases, and is only the bridge to—not an estimate of—the separately modelled permanent undercount.

## Data and source trail

All outbreak quantities below come from the frozen repository, not from web look-up.

| Use | Frozen source and date | Canonical/source URL retained with the data |
|---|---|---|
| DRC cumulative confirmed cases and deaths, through 25 July | `data/processed/DRC_numerical_data_daily.csv`; metadata checked 2026-07-17 and refreshed through 2026-07-25 | INRB-UMIE processed series: https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv and https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv; corresponding INSP SitRep 72, 25 July: https://insp.cd/wp-content/uploads/2026/07/SitRep_MVE_RDC_N°_72_25-07-2026.pdf |
| Uganda cases, deaths, contacts, testing and dashboard freshness | `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and metadata, as of 2026-07-21 | The frozen metadata identifies the national dashboard snapshot but does not retain a public endpoint; repository provenance: INRB-UMIE BDBV2026 data repository, accessed 2026-07-27: https://github.com/INRB-UMIE/BDBV2026-Data |
| Qualitative reporting dynamics and transmission status | `data/context-summaries/context_summary.json`, `data/{spread,npi,pharma}-summaries/*.json`, screened 2026-07-27 | INSP and Africa CDC report histories embedded in those files (not independently refreshed here); the latest cited INSP date is 2026-07-25 and Africa CDC date is 2026-07-21. |
| Method, not outbreak counts or numeric delay parameters | Höhle & an der Heiden, 2014, *Biometrics*, accessed 2026-07-27: https://doi.org/10.1111/biom.12194; McGough et al., 2020, *PLOS Computational Biology*, accessed 2026-07-27: https://pmc.ncbi.nlm.nih.gov/articles/PMC7162546/ | These establish the delay-distribution/right-truncation nowcasting framework; they do **not** supply an Ebola delay PMF for this analysis. WHO diagnostic guidance (13 July 2026), accessed 2026-07-27, supports treating confirmation and reporting as a multi-stage process: https://www.who.int/publications/i/item/B09834 |

The mechanical checks were run with [`tmp/late_reporting_nowcast_validation.py`](/work/tmp/late_reporting_nowcast_validation.py). It reads the final CSV and checks row count, bounds, interval ordering, cumulative arithmetic, and monotonicity.

## Evidence used to set right truncation and delay shape

### DRC

The DRC series rose from 2,423 cases and 967 deaths on 19 July to 3,200 and 1,405 on 25 July: **777 cases and 438 deaths** in only six observed report dates of the week ending 26 July, versus 460 and 248 in the preceding complete report-date week. The 22 July release alone contributed **369 cases (47.5% of the current partial-week case increment) and 236 deaths (53.9% of the death increment)**—a clear release/batching signal, although report-date increments cannot by themselves identify each patient's occurrence week.

The frozen context summaries say DRC data are provisional and subject to laboratory investigation, reclassification, retrospective geographic allocation and harmonisation; the then-latest epidemiological week was explicitly flagged incomplete because of reporting delays. They also record outstanding diagnostic/data-integration and logistics constraints, sub-target contact follow-up on 25 July (75.6% Ituri, 83.7% North Kivu, 64.8% Haut-Uélé, 90.9% Tshopo), and a 25 July response-worker strike. The cleared North Kivu laboratory backlog and expanded diagnostic units favour substantial first- and second-week catch-up, while insecurity, incomplete death investigations and the fact that 65.4% of deaths in 13–19 July occurred outside designated treatment centres support a heavier and slower death tail.

### Uganda

The Uganda frozen case series was flat at 20 cases from 21 June through its 21 July endpoint; the latest snapshot has 2 deaths, 0 active contacts, 821 contacts completing 21-day follow-up, 0 current admissions and 18 recoveries. The spread summary records the last confirmed case on 21 June, last patient discharged on 16 July and entry into the 42-day countdown. These are strong signals for rapid catch-up and a small four-week residual if a current-week event exists.

However, the anchor is six days before the 26 July week end and the current-week reported count is zero. A zero count has no usable observed-cohort denominator, so no late **count** is calculated for Uganda; its fractions are conditional on a true current-week case/death occurring. The wide Uganda intervals chiefly acknowledge this stale right edge and the possibility of an unrecognised importation, rather than evidence of a DRC-scale backlog.

## Estimation approach and arithmetic

In line with standard reporting-delay nowcasting, I represent a cohort by its report-delay probability mass function (PMF): on-time reporting at horizon 0, incremental reports in weeks +1 to +4, and a residual after +4. A conventional Bayesian delay model would estimate this PMF from an onset/event-date by report-date reporting triangle. The frozen data provide only aggregate report-date cumulative series and qualitative revision information—not such a triangle—so fitting a pseudo-Bayesian posterior would falsely imply identifiability. I therefore used a transparent five-scenario, evidence-calibrated delay-distribution nowcast. The 50% and 90% bounds are coherent scenario quantiles, with the DRC report burst, incomplete-week flag, operational disruption, laboratory catch-up and death-specific evidence determining the level and shape.

| Country / metric | PMF: h0, +1, +2, +3, +4, residual after +4 | `unreported_this_week`, median (90% interval) | Interpretation |
|---|---|---|---|
| DRC cases | 0.440, 0.300, 0.130, 0.070, 0.030, 0.030 | 0.560 (0.350–0.760) | Most recoverable backfill is in the next two weeks; 0.030 remains absent after four weeks. |
| DRC deaths | 0.340, 0.280, 0.170, 0.100, 0.060, 0.050 | 0.660 (0.430–0.850) | Later confirmation/attribution shifts more mass to +2 through +4. |
| Uganda cases | 0.620, 0.230, 0.070, 0.030, 0.010, 0.040 | 0.380 (0.160–0.670) | Conditional on a true event, the expected recovery is mainly at +1; a stale anchor drives uncertainty. |
| Uganda deaths | 0.570, 0.240, 0.100, 0.040, 0.020, 0.030 | 0.430 (0.180–0.720) | Conditional on a true death, death classification adds a modestly slower tail. |

For every country-metric scenario, `unreported_this_week = sum(late_report_fraction +1…+4) + residual_after_+4`, and `still_unreported_fraction(+k) = unreported_this_week − cumulative late reports through +k`. Thus the median DRC case calculation is `0.560 = 0.300 + 0.130 + 0.070 + 0.030 + 0.030`; for deaths it is `0.660 = 0.280 + 0.170 + 0.100 + 0.060 + 0.050`.

As a scale-only context check (not an incidence forecast), if the 777 DRC report-date case increment approximates the on-time portion of the latest cohort, the median implies about 1,766 true cohort cases: approximately 530, 230, 124 and 53 later reports in +1…+4, with 53 still absent after +4. The analogous 438 death increment implies about 1,288 true cohort deaths: approximately 361, 219, 129 and 77 late reports, with 64 still absent after +4. These calculations are intentionally not made for Uganda because its observed current-week numerator is zero.

## Main uncertainties

The central limitation is structural: cumulative report-date totals and isolated bursts cannot determine an individual-level reporting-delay distribution or distinguish backlog release from real growth. DRC's 22 July burst and ongoing operational constraints justify a high, broad current-week right-truncation estimate, but the allocation of that backlog to specific event weeks is uncertain; testing decentralisation can also accelerate catch-up while revealing older cases. Uganda's point estimate must not be read as evidence that a hidden outbreak exists: it is a conditional delay fraction during an active surveillance countdown, with the actual current-week count still reported as zero.
