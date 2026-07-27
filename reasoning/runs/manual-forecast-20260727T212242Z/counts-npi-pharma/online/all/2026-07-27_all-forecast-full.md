# Reconciled full forecast — 2026-07-27

**Issue time:** 2026-07-27T21:22:44Z  
**Frozen source commit:** `e75d169b634b586a52f02bfe843394b0b6bdab06`  
**Basis:** reported *confirmed* cases and deaths. Values are forecasts of reports, not inferred infections.

## Shared frame

The affected countries are **DRC** and **Uganda**. Uganda is retained because its five local cases are a contained-but-not-closed chain; the 15 imported cases are not treated as a separate Ugandan transmission chain. The reporting-week end is Sunday: the current cohort ends **2026-07-26**, and forecast week ends are **2026-08-02, 2026-08-09, 2026-08-16, and 2026-08-23**.

| Country | reliable anchor date | confirmed cases | confirmed deaths | anchor read |
|---|---:|---:|---:|---|
| DRC | 2026-07-25 | 3,200 | 1,405 | high and accelerating reports, with a 22-Jul step that is potentially partially backlog-related |
| Uganda | 2026-07-21 | 20 | 2 | 15 imported, 5 local; zero active contacts and no subsequent reported cases in the frozen series |

The DRC series is from the processed INSP daily extract, whose metadata identifies the 25-Jul INSP situation report ([INSP post](https://insp.cd/sitrep-n072-mvb_25-07-2026/), 25 July 2026; [INSP PDF](https://insp.cd/wp-content/uploads/2026/07/SitRep_MVE_RDC_N%C2%B0_72_25-07-2026.pdf), 25 July 2026) and its source-data repository ([INRB-UMIE BDBV2026-Data](https://github.com/INRB-UMIE/BDBV2026-Data), accessed in the frozen run). Uganda's processed dashboard snapshot is dated 21 July 2026. Qualitative evidence was read from `data/npi-summaries/npi_summary.json` and `data/pharma-summaries/pharma_summary.json`: DRC had expanded screening, 16 diagnostic units, and 22 treatment/care facilities with about 841 beds by 19 July; Uganda had completed follow-up for 821 contacts and maintained cross-border screening/restrictions. These are response-capacity inputs, not a claim of pharmaceutical effect: no BDBV vaccine or therapeutic efficacy is credited in-window.

## Methods and numerical forecast

No external outbreak count or epidemiological parameter was introduced. The numerical path is a transparent empirical weekly scenario, calibrated to the frozen cumulative series: DRC grew by 412 reported cases from 13–19 July and by 777 from 20–25 July (the latter only six days and including the 369-case 22-Jul increase). I therefore use DRC median weekly case reports of **900, 990, 1,040, 1,060** and deaths of **440, 500, 535, 545**. Cumulative medians are exactly anchor plus their running weekly sums: cases **4,100, 5,090, 6,130, 7,190**; deaths **1,845, 2,345, 2,880, 3,425**. The weekly death/case central ratios are 0.49–0.51, consistent with the very high reported cumulative CFR (1,405/3,200 = 43.9%) and an observed-death ascertainment advantage over cases.

Uganda's zero-median path deliberately retains positive upper tails: cumulative reported cases remain 20 at the median but have 90% upper values 22, 25, 29 and 34; deaths remain 2 at the median with upper values 3, 4, 6 and 8. DRC intervals expand on the **increment** and are then added to the fixed anchor. This preserves non-negative integers, avoids a zero upper tail for a zero median, and does not let cumulative forecasts fall below observed counts.

## Turning points

The DRC endpoint forecast remains increasing, so continued trend plus reacceleration dominates (DRC case continued-trend probabilities 0.52, 0.48, 0.45, 0.44; reacceleration 0.26, 0.26, 0.24, 0.22). The chance of an endpoint plateau or peak/decline rises with lead time, reflecting response expansion, but does not drive the central path. For each horizon death `any_substantial_change` is no greater than the corresponding case value (0.42≤0.48 through 0.51≤0.56), so death dynamics are not asserted to turn sooner than case dynamics. Uganda's zero-report state persists with 0.82–0.88 continued-trend probability; its increasing, but still small, reacceleration tail is reflected in the positive count upper bounds.

## Spillover

The neighbours are Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola and Kenya. Four-week importation priors put the largest risks in South Sudan (0.12), Rwanda (0.09), Tanzania (0.08), then Kenya/Burundi (0.06), because the active DRC-Uganda system already demonstrated cross-border movement and DRC reports remain high. Lower values for the remaining neighbours are structural proximity/corridor priors, reduced by the documented screening and response measures; they are explicitly not count-derived geographic estimates. `ANY_NEIGHBOUR` is recomputed in the CSV as `1 − product(1 − p_i)` at each horizon, separately for importation and local transmission, rather than summed.

## Underreporting and reporting delay

The permanent ascertainment distributions are deliberately broad. DRC reported-case reporting rate has median 0.620 (90% interval 0.350–0.830), versus Uganda 0.820 (0.500–0.960); deaths are more completely captured (DRC 0.720; Uganda 0.870). The DRC choice reflects the 12,010 persons under investigation at the anchor, continuing suspected-case load, and access/security constraints described in the summaries, tempered by expanded diagnostics; Uganda's completed contact follow-up and zero active contacts support better ascertainment. The high observed DRC CFR is consequently not interpreted as evidence that death ascertainment is worse: the central implied true CFR is approximately `(1405/3200) * 0.620/0.720 = 0.378`.

For the 26-Jul reporting-week cohort, DRC case reports are estimated 0.620 unreported immediately; the median late pieces are 0.120, 0.050, 0.030, 0.020 and the week-4 residual is 0.400. Thus `0.620 = 0.120 + 0.050 + 0.030 + 0.020 + 0.400` at the median (and the same identity holds at every exported quantile). The large temporary component widens the near-term DRC forecast without being double-counted as permanent undercount; the residual is the same order as, and slightly above, the 0.380 permanent-underreporting median. Equivalent median identities are 0.480 = 0.100+0.040+0.020+0.020+0.300 for DRC deaths, 0.310 = 0.080+0.030+0.010+0.010+0.180 for Uganda cases, and 0.250 = 0.060+0.020+0.010+0.020+0.140 for Uganda deaths.

## Cross-deliverable reconciliation

The five files use the same issue date, Sunday horizon dates, country-specific latest reliable anchors, and the same two-country affected set. The DRC rising central count path agrees with dominant continued/reacceleration regimes and raises the aggregate four-week spillover risk; the zero-median Uganda path agrees with a high continuation probability but preserves import/reacceleration tails. Wider DRC ascertainment and current-week reporting-delay distributions produce wider DRC near-term numerical intervals, while the higher death reporting rate reconciles the reported CFR. Delay residuals remain non-increasing and sit at the same scale as permanent underreporting, so recoverable backfill is not treated as a second permanent missing-count adjustment.

## Output files and validation

* `forecasts/all/numbers/2026-07-27_full.csv` — 16 rows per country.
* `forecasts/all/turning_points/2026-07-27_full.csv` — 40 rows per country.
* `forecasts/all/spread/2026-07-27_full.csv` — 8 rows per neighbour and 8 aggregate rows.
* `forecasts/all/underreporting/2026-07-27_full.csv` — 6 rows per country.
* `forecasts/all/future_underreporting/2026-07-27_full.csv` — 18 rows per country.

`tmp/build_all_forecast.py` performs the anchor assertion and generation. `tmp/validate_all_forecast.py` checks schemas, row counts, interval ordering, cumulative arithmetic, regime arithmetic, spillover identities/bounds, transform consistency, and delay identities.
