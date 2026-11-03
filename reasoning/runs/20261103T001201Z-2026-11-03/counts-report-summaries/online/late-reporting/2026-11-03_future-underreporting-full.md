# DRC reporting-delay / backfill nowcast — 2026-11-03

These fractions refer to the **26 October–1 November 2026 occurrence cohort**, conditional on eventual confirmed reporting. Cases use symptom-onset date; deaths use date of death. Never-reported events are excluded. This is an elicited population-delay scenario distribution, not an empirically fitted posterior, a calibrated confidence interval, or a four-week count forecast.

| Metric | Unreported at week end, median (central 90%) | Incremental late +1 / +2 / +3 / +4 | Still unreported +1 / +2 / +3 / +4 |
|---|---|---|---|
| cases | 0.695 (0.418–0.875) | 0.329 / 0.138 / 0.068 / 0.037 | 0.350 / 0.204 / 0.135 / 0.096 |
| deaths | 0.776 (0.493–0.922) | 0.296 / 0.146 / 0.089 / 0.056 | 0.475 / 0.312 / 0.218 / 0.160 |

The intervals describe uncertainty about population reporting fractions. No finite-cohort binomial noise is added because the occurrence-cohort denominator is unknown.

## Dates and reproducibility

The pipeline runtime contract supplies forecast date **2026-11-03** and frozen shared issue time **2026-11-03T00:50:55Z**. Latest Sunday on or before forecast date: **2026-11-01**. Anchor: **2026-10-31**, **10,467 confirmed cases / 5,103 confirmed deaths**; both metrics have that date. Horizon +1…+4 ends **8, 15, 22 and 29 November 2026**. `horizon_week_ending` is also the requested horizon date.

The extract stops on Saturday, one day before cohort week end. This is an observation gap, not proof of zero Sunday reports or an extra day of event-to-report delay. We estimate national reporting by Sunday end even though that day's report is unavailable. Publication timing determines evidence eligibility; publication lag is not added again to event-to-report delay.

- CSV: `forecasts/future_underreporting/2026-11-03_full.csv`.
- Code: `reasoning/code/2026-11-03_future_underreporting_full.py`.
- Audit: `reasoning/code/2026-11-03_future_underreporting_audit.json` (parameters, hashes, full-precision quantiles, count arithmetic, prior rows, sensitivity and validation).
- Reproduce: `python reasoning/code/2026-11-03_future_underreporting_full.py` from `/work`; standard-library Python. Existing CSV/reasoning/audit files are preserved with the next common free `_vN` suffix.

## Evidence and source eligibility

All case/death totals and flow calculations below come from `data/processed/DRC_numerical_data_daily.csv`. Counts mentioned elsewhere in summaries are not substituted for this reference. The metadata file `data/processed/DRC_numerical_data_daily_metadata.json` gives local provenance for [INSP report 170, data dated 31 October](https://insp.cd/sitrep-n170-mve-bdbv-31-10-2026/) and the [upstream national series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv). These links are copied from local provenance and were **not fetched for current figures**. The latest report is dated 31 October, published 1 November in the summary histories and screened 2 November in `data/context-summaries/screened_reports.json`, before cutoff. Cached upstream series provenance stops 29 October; the local combined series includes later fallback entries. The metadata's top-level `checked_at` is stale (17 July), so it is not used as the publication date.

Directory listings and dated report histories were reviewed for `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`. All latest histories reach **1 November**, superseding the September run files. Only separable surveillance/access statements were used; pharma review was restricted to dates and provenance. No operational biological or clinical material is an input. The frozen bundle is the availability boundary; undated items supply no new current evidence. Entry indices below are zero-based. Older summaries identify source filenames but often supply no URLs; no source URL is invented.

The prior reasoning is `reasoning/2026-10-27_future-underreporting-full.md`; the mounted prior CSV is `prior_forecasts/future_underreporting/2026-10-27_full.csv`. No prior code or full prior numerical vintage is mounted. `data/processed/outdated_INSP_reports.csv` records superseded reports, not occurrence-cohort revision triangles.

External methods context, all published before the issue time:

- [CDC: Behind the Model: Nowcasting](https://www.cdc.gov/cfa-behind-the-model/php/data-research/nowcasting.html), published 2026-01-30, accessed 2026-11-03: Event/report linkage and archived vintages are needed to estimate delays; conceptual only.
- [McGough et al.: Nowcasting by Bayesian Smoothing](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735), published 2020-04-06, accessed 2026-11-03: Time-varying delays and uncertainty; conceptual only; no numerical parameters transferred.

Only these methodological findings enter the analysis. This implementation is not fitted NobBS and imports no numerical delay estimate from another disease or from web outbreak counts.

## Report-flow arithmetic and truncation

| Window (start exclusive, end inclusive) | Confirmed cases | Confirmed deaths |
|---|---:|---:|
| 2026-09-27 → 2026-10-04 | 8,603 − 8,116 = 487 | 4,148 − 3,924 = 224 |
| 2026-10-04 → 2026-10-11 | 9,066 − 8,603 = 463 | 4,381 − 4,148 = 233 |
| 2026-10-11 → 2026-10-18 | 9,552 − 9,066 = 486 | 4,602 − 4,381 = 221 |
| 2026-10-18 → 2026-10-25 | 10,060 − 9,552 = 508 | 4,887 − 4,602 = 285 |
| 2026-10-25 → 2026-10-31 | 10,467 − 10,060 = 407 | 5,103 − 4,887 = 216 |

The last row covers six days. These are report-date additions across all occurrence cohorts, not onset/date-of-death incidence.

- Cases, 26–31 October: daily increments **81, 52, 81, 77, 63, 53**, totaling **407**. Largest increment / six-day flow = **81/407 = 19.9%**. The comparable 19–24 October flow was **412**, a **-1.2%** change.
- Deaths: **41, 32, 32, 34**, then a missing 30 October field and **77 across 29–31 October**. The two-day average is **38.5/day**, not a 77-death one-day dump. Total six-day flow is **216**, versus **239** in the prior matched six days (**-9.6%**). The maximum fully observed single-day increment is **41/216 = 19.0%** of the six-day flow; the split of the last two days is unknown.
- Historical concentration: 22 July added **369 cases / 236 deaths**, or **369/839 = 44.0% / 236/470 = 50.2%** of that week's report flow. Context entry 17 independently describes retrospective batch reconciliation and an incomplete most recent epidemic curve in that July week. The spike is a concentration proxy, not a measured late fraction; all daily additions cannot be assumed backlog.
- Confirmed fields remain blank for 7–8 October. The 6→9 October rise is **186 cases / 110 deaths over three days**, or **62.0 / 36.7 per day**. Missing fields are not zeros. There are **0 / 0 negative successive observed cumulative changes** in cases/deaths, but positive-only report totals do not rule out revisions within cohorts.

No new isolated report surge comparable with the July concentration is established. The modest matched-day changes do not identify a change in reporting speed. The data do not measure the current cohort's missing fraction, its eventual denominator, or its onset/report and death/report gaps. Historical incomplete-curve warnings do not quantify November truncation; no current-week occurrence curve or flag was available in the permitted extract.

**Conflicts with the reference:** local metadata's fallback for **30 October** contains **5,372 deaths**, whereas the authoritative CSV leaves that field blank; 29 and 31 October contain **5,026 and 5,103**. Taking the fallback literally would create a +346 then −269 sequence. We do not fill the blank, use that apparent spike, or infer a large backlog release/reversal. Its cause is unresolved. Metadata also documents historical parser disagreements: the reference retains **9,066** cases on 11 October versus **9,065**; on 1, 4, 5 and 6 October it retains case/death pairs **8,376/4,042; 8,603/4,148; 8,665/4,178; 8,728/4,205** against parser values **4/2**. These conflicts do not supply cohort backfill. All model context arithmetic continues to use the reference CSV.

## Recent surveillance context and judgment

- Context entry **18**, corroborated by NPI **3**, gives contact follow-up **84.5%, 85.8%, 86.6%** on 29–31 October, with substantial provincial variation. These are contact-follow-up percentages, not same-week case-reporting probabilities.
- Context **150** reports that Wamba follow-up data were not transmitted on 28 October and that three Haut-Uele control points lacked connectivity on 29 October. Context **206** describes Bas-Uele reporting gaps associated with connectivity, mobility and a provider strike; control-point completeness was **64%** on 31 October. These are different administrative reporting denominators, not confirmed-event completeness.
- Context **234** reports that assaults disrupted contact follow-up in Tshopo on 26 October; context **415** reports a Tshopo strike disrupting surveillance and follow-up on 27 October. Context **265** reports unavailable South Ubangi alert indicators on 31 October even though contact-follow-up data were submitted. National delay weights for these areas are unavailable.
- Context **240** explicitly identified delayed community-death alerts in Bas-Uele on **4 October**, published 5 October. This older evidence supports retaining a distinct death-attribution tail; it gives no numerical distribution. Spread histories and separable geographic statements indicate geographically dispersed reporting but no linked occurrence/report delays.

These findings support broad uncertainty and a prolonged component, particularly for retrospective death attribution. They do not identify a national change in the central delay since last week's issue, so the centers are retained after review. A decline in report flow could reflect incidence, delay or both. The safe evidence does not quantify confirmation-capacity scale-up, backlog ages, geographic mixture, or its net effect on delay. Scale-up could accelerate catch-up while surfacing older events; no numerical capacity correction is imposed. Access barriers that lead to **never** reporting are outside this denominator.

## Delay distribution and named assumptions

Conditional on eventual reporting, delay D has survival

`S(d) = (1-w)*exp(-d/tau_fast) + w*exp(-d/tau_slow), d >= 0`.

This is a parsimonious scenario family for early catch-up plus a long tail, not a measured mechanistic law. Both components eventually report. For deaths the delay clock begins at death; no onset-to-death duration is added.

| Named parameter | Cases | Deaths | Judgment and basis |
|---|---:|---:|---|
| `fast_center_days` | 7 | 10 | Prior elicited mean; main catch-up in 1–2 weeks, slower retrospective death attribution |
| `slow_center_days` | 35 | 42 | Prior elicited long-tail mean; persistent access gaps and historical reconciliation, not measured durations |
| `slow_weight_center` | 0.20 | 0.25 | Minority slow share, larger for deaths; unknown geographic mix |
| `shared_log_sd` | 0.50 | 0.60 | Broad uncertainty about reporting speed, greater for deaths |
| `fast_log_sd` | 0.20 | 0.20 | Residual fast-component uncertainty |
| `slow_excess_log_sd` | 0.30 | 0.30 | Uncertainty in slow-minus-fast mean |
| `weight_logit_sd` | 0.75 | 0.75 | Broad uncertainty about slow share |
| `weekly_drift_log_sd` | 0.15 | 0.15 | Retain prior convention for unresolved speed drift since 29 September |
| `occurrence_growth_mean_per_day` | 0 | 0 | Uniform within-week occurrence at center; report flows cannot identify occurrence trend |
| `occurrence_growth_sd_per_day` | 0.04 | 0.04 | Allows mild growth/decline within the cohort week |
| `observation_gap_delay_penalty_days` | 0 | 0 | Do not interpret absent Sunday extract as an extra reporting delay |

Other named assumptions in `ASSUMPTIONS`: delay parameters stay constant over a cohort's follow-up within each scenario; no future reporting intervention schedule or weekday/geographic effect is imposed; metric simulations are independent; finite-cohort noise is disabled; count scaling is illustrative only. The parameter values above are judgments, not estimates fitted to report totals. They preserve the prior's epidemiological scenario choices because no new timing data can calibrate them.

Let independent standard normals be `zs,zf,zl,zw,zd,zg`, and `drift_weeks = (2026-11-03 - 2026-09-29)/7 = 5`:

```text
scale = shared_log_sd*zs + weekly_drift_log_sd*sqrt(drift_weeks)*zd
tau_fast = fast_center_days*exp(scale + fast_log_sd*zf)
tau_slow = tau_fast + (slow_center_days-fast_center_days)*exp(scale + slow_excess_log_sd*zl)
w = logistic(logit(slow_weight_center) + weight_logit_sd*zw)
g = occurrence_growth_mean_per_day + occurrence_growth_sd_per_day*zg
```

The drift SD grows from **0.3000** last issue to **0.3354**. Combined shared-scale SD is **0.6021 cases / 0.6874 deaths**, versus **0.5831 / 0.6708** previously. This widens uncertainty modestly without asserting slower reporting. The 29 September baseline and random-walk growth are prior conventions, not validated breakpoints; they should be replaced when linked data become available. Drift is applied once to this cohort's delay parameters, not anew to each future horizon.

Event age `a` at Sunday end ranges continuously from 0 to 7 days, with density proportional to `exp(-g*a)`. Let `I(x)=(1-exp(-7*x))/x`, with `I(0)=7`. Integrating the survival over occurrence times gives:

```text
R[k] = (1-w)*I(g+1/tau_fast)/I(g)*exp(-7*k/tau_fast)
     + w*I(g+1/tau_slow)/I(g)*exp(-7*k/tau_slow)
unreported_this_week = R[0]
late_report_fraction[k] = R[k-1] - R[k], k=1,...,4
still_unreported_fraction[k] = R[k], k=1,...,4
```

Every path satisfies `R[0] = sum(late[1:4]) + R[4]` and `R[k] = R[0] - sum(late[1:k])`. R tends to zero at long horizons: after-four-week residuals are very late eventual reports, not never-reported events. Pathwise ordering guarantees ordering of all corresponding residual quantiles across horizons.

Each metric uses **100,000 paths**, 50,000 six-normal draws with their antithetic negatives, using seeds **20261103 / 20261104**. Every CSV entry is generated by `simulate`, `residuals` and `quantiles` in the saved code. Quantiles use linear interpolation at `p*(n-1)` for `p=0.05,0.10,...,0.95`, mapping in order to `lo90,...,lo10,median,hi10,...,hi90`. Thus lo10/hi10 are 45th/55th percentiles and lo90/hi90 are 5th/95th. Only CSV serialization rounds to three decimals. No fraction is copied from the prior CSV or hardcoded as an output.

Shape/scale sensitivity: fixing w at its center and g=0, multiply both component means by 0.7, 1.0 or 1.3. These explicitly named ±30% stress scenarios are not extra probability intervals and do not enter the CSV.

| Metric | Delay multiplier | R0 | R4 |
|---|---:|---:|---:|
| cases | 0.7 | 0.600 | 0.057 |
| cases | 1.0 | 0.687 | 0.091 |
| cases | 1.3 | 0.743 | 0.126 |
| deaths | 0.7 | 0.697 | 0.095 |
| deaths | 1.0 | 0.770 | 0.151 |
| deaths | 1.3 | 0.815 | 0.208 |

## Comparison with the previous issue

The mounted 27 October forecast covers the occurrence week ending **25 October**. Its first subsequent report week ends **1 November**, but the new extract still stops one day before that endpoint.

- **cases:** prior R0 0.695 (0.425–0.871), late +1 0.330, residual +1 0.350. The 24 October anchor is still 9,964; the newly visible 25 October flow is 96. The total added since the old anchor is 503, including 407 in 26–31 October. The matched Monday–Saturday flow changes by -1.2% from last week.
- **deaths:** prior R0 0.776 (0.497–0.921), late +1 0.296, residual +1 0.475. The 24 October anchor is still 4,841; the newly visible 25 October flow is 46. The total added since the old anchor is 262, including 216 in 26–31 October. The matched Monday–Saturday flow changes by -9.6% from last week.

The old 24 October anchors match the prior reasoning, so no revision is visible at those particular cumulative points. The newly available 25 October reports are report-flow additions, not identified fill-in of that occurrence cohort. Reports since the old issue cannot be allocated among the old cohort, earlier cohorts and this new cohort. Consequently, prior missing/late fractions and interval coverage **cannot be scored**. A prior illustrative count-scale change is not evidence that the old cohort filled faster or slower.

Changes this run: updated cohort and anchors; newly available prior Sunday and current six-day flows; explicit handling of the 30 October death conflict; updated strike/connectivity context; and a fifth week of unresolved reporting-speed drift. Central delay assumptions remain unchanged after that review. Prior numbers are used for comparison and prior assumptions, not copied into the deliverable.

## Implied late counts for context only

For any eventual cohort size N, path-level late counts are `N*late[k]` and missing counts are `N*R[k]`. N is unidentified here. To give scale only, `count_scale_assumption` uses approximate stationarity of occurrence and reporting: **407*7/6 = 474.8 cases** and **216*7/6 = 252.0 deaths**. These are illustrative denominators, not observed cohort totals or forecasts. They assume no systematic difference on the missing Sunday and no material imbalance between incoming old reports and outgoing late reports. The prior full report week had 508/285 reports; trends and backlog release can invalidate stationarity. We do not divide report-date flow by the same-week reporting probability, which would mix occurrence cohorts.

| Metric | Illustrative N | Missing at Sunday | Late +1 / +2 / +3 / +4 | After +4 |
|---|---:|---:|---|---:|
| cases | 474.8 | 330.2 | 156.1 / 65.7 / 32.3 / 17.7 | 45.6 |
| deaths | 252.0 | 195.5 | 74.5 / 36.8 / 22.3 / 14.2 | 40.4 |

These are fixed-N marginal-median products and need not sum exactly. The path-level counts do sum.

## Validation and limits

The script checks all **200,000 paths**, exact mass and residual identities to **1e-12**, [0,1] bounds, non-increasing residuals, exact header, 18 unique rows, nine rows per metric, horizon/date/country labels, all 19 ordered quantiles and cross-horizon residual quantile ordering. It reopens the three-decimal CSV and repeats all applicable checks. Marginal medians need not add; the prespecified approximate-balance tolerance is 0.04. Quantiles are not rescaled to force additivity.

- cases: maximum path mass error 9.7e-17; maximum residual identity error 9.7e-17; largest rounded marginal-median discrepancy 0.027.
- deaths: maximum path mass error 9.4e-17; maximum residual identity error 9.7e-17; largest rounded marginal-median discrepancy 0.029.

**All checks passed.** Main limitations are unidentifiable occurrence/report linkage and cohort denominators, absent revision vintages, the unobserved Sunday, the conflicting 30 October death extraction, unmeasured capacity changes, unknown geographic weights and elicited delay distributions. The wide intervals are scenario uncertainty and do not guarantee empirical coverage. This deliverable concerns reporting delay among eventual confirmed reports only.
