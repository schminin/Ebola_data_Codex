# Integrated Bundibugyo forecast — 2026-07-28

## Scope, provenance, and method

**Run frame:** issue time `2026-07-28T00:25:52Z`; frozen source commit
`0fe099e30011f6ac1285ae08b2fdf51756523198`; online, counts-only, Full task.
Every number forecast here is for **reported confirmed** cases or deaths, never
suspected, probable, or estimated true infections. The prior
[`2026-07-27_all-forecast-full.md`](2026-07-27_all-forecast-full.md) was read
as a prior check, not copied; this run re-anchors and regenerates all outputs.

The outbreak-count sources are the frozen repository series:

- [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv), with provenance and authoritative INSP raw-CSV/PDF URLs in
  [`DRC_numerical_data_daily_metadata.json`](../data/processed/DRC_numerical_data_daily_metadata.json).
  The metadata identifies the latest report as INSP SitRep 72, dated 25 July 2026.
- [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv) and
  [`numerical_data_uganda_numerical_values.csv`](../data/processed/uganda/numerical_data_uganda_numerical_values.csv), whose metadata says the dashboard snapshot is as of 21 July 2026.

I used no web count, spatial, or situation-report figure. `data/context-summaries`,
`data/spread-summaries`, `data/npi-summaries`, `data/pharma-summaries`, and
`data/web_research` are absent from this frozen workspace and were treated as
unavailable. Online material was used only for constraints and method, accessed
28 July 2026:

- WHO's [Bundibugyo outbreak notice](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON602)
  (published 2026) reports historical BVD CFRs around 30–50% and no licensed
  BDBV vaccine or specific therapeutic. This supports the explicit assumption
  of **no pharmaceutical-driven in-window decline**.
- The [WHO Ebola fact sheet](https://www.who.int/news-room/fact-sheets/detail/ebola-disease)
  (24 April 2025) gives the broader Ebola CFR range and describes surveillance,
  laboratory services, isolation and contact tracing as control components.
- A DRC Ebola clinical study in the [New England Journal of Medicine](https://www.nejm.org/doi/full/10.1056/NEJMoa1411099)
  (2014) reports a median onset-to-death interval of 11 days and serial interval
  near 16 days. I used this only as a reason to lag/smooth death projections,
  not as a species-specific fitted parameter.
- The reporting-delay analysis ["Assessing reporting delays and the effective
  reproduction number"](https://www.sciencedirect.com/science/article/pii/S175543651830166X)
  (2019) demonstrates why crude recent Ebola incidence and Rt proxy estimates
  should be adjusted/cautiously interpreted under report delay. This motivates
  the explicit right-truncation scenarios rather than treating the latest DRC
  jump as a clean transmission acceleration.

The reproducible emitter and assertions are
[`tmp/build_all_forecast.py`](../tmp/build_all_forecast.py). It reads the two
frozen anchors before writing output, uses elicited scenario quantiles (50% =
25th/75th; 90% = 5th/95th), and checks all required row counts and algebra.

## Shared frame and observed signals

Affected countries are **DRC** and **Uganda**. DRC anchors at **3,200 confirmed
cases and 1,405 confirmed deaths on 2026-07-25**; Uganda anchors at **20 cases
and 2 deaths on 2026-07-21**. Country-specific anchor dates are necessarily
retained in country rows because the newest reliable frozen reports differ; the
spillover table uses the newest source-side DRC anchor (25 July). This means
that, wherever a country/date combination recurs across outputs, its
`anchor_date`, `days_from_anchor`, and Sunday `horizon_date` are identical.

| horizon | Sunday ending | DRC days after anchor | Uganda days after anchor |
|---|---:|---:|---:|
| +1 | 2026-08-02 | 8 | 12 |
| +2 | 2026-08-09 | 15 | 19 |
| +3 | 2026-08-16 | 22 | 26 |
| +4 | 2026-08-23 | 29 | 33 |

The current reporting-week cohort is the latest completed Sunday, **2026-07-26**.
The fixed at-risk neighbour set is Republic of the Congo, Central African
Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya.

DRC reported confirmed cases increased by 339 (5–12 July), 460 (12–19 July),
and 777 (19–25 July); reported deaths increased by 198, 248, and 438. The final
case interval contains a one-day increase of 369 on 22 July, so it is a strong
growth signal but a poor standalone Rt estimate. The anchor observed CFR is
1,405 / 3,200 = **43.9%**. Uganda's 21 July snapshot records 15 imported and 5
local cases, zero active contacts and current admissions, 821 completed
21-day contact follow-ups, and 2,482 people tested. The long zero-incidence run
is therefore strong plateau evidence, while the five local cases mean a
closed-chain assumption would be overconfident.

## Numbers forecast

DRC median weekly-new reported cases are **1,000, 1,100, 1,150, 1,200**;
median cumulative cases are **4,200, 5,300, 6,450, 7,650**. Median weekly-new
deaths are **400, 450, 500, 530**, giving cumulative deaths **1,805, 2,255,
2,755, 3,285**. New-death/case median ratios are 40.0%, 40.9%, 43.5%, and
44.2%; cumulative ratios stay 42.5–43.0%, close to the observed 43.9% and
within the historical BVD context. Broad early DRC bands (e.g. +1 cases
400–1,900 at 90%) carry the report-batch uncertainty forward, rather than
asserting a deterministic doubling path.

Uganda's central path is one reported case per week (cumulative **21, 22, 23,
24**) and zero median new deaths (cumulative **2**). Its +1 case 90% upper
bound is five and later case upper bounds rise to 10; death upper bounds remain
non-zero. Thus the sparse apparent plateau is not being treated as certainty.
All cumulative quantiles are calculated as the corresponding anchor plus the
running sum of weekly-new quantiles, so none is below its anchor.

## Turning points

For DRC cases, `continued_trend` is 0.58/0.52/0.48/0.43 and
`reacceleration` 0.25/0.26/0.25/0.22 across +1…+4. `peak_decline` rises only
0.07 to 0.20, so the upward numerical median is not contradicted. DRC death
`any_substantial_change` is 0.35/0.41/0.45/0.49, always no greater than the
case value (0.42/0.48/0.52/0.57), reflecting the lagged, smoother death path.

For Uganda, continued plateau is encoded as `continued_trend` (0.62 at +1,
0.52 at +4); reacceleration is the main alternative (0.19 to 0.25). The
endpoint definition is respected: a temporary rise that ends flat belongs to
`plateau`, not `reacceleration`. In every row, the four exclusive components
sum to one and `any_substantial_change = plateau + peak_decline +
reacceleration`.

## Cross-border spillover

There is no mounted current spatial line list or movement-corridor evidence,
so individual probabilities are flagged as a structural prior. They use the
realised DRC-to-Uganda event, DRC's rising reported path, shared-land-border
geography, and the general evidence that rapid detection/isolation/contact
follow-up lowers the chance that an import becomes an onward chain. All values
are cumulative and source label `DRC;Uganda` is fixed.

| neighbour | +1 imported | +4 imported | +4 local transmission |
|---|---:|---:|---:|
| Republic of the Congo | 0.01 | 0.04 | 0.02 |
| Central African Republic | 0.01 | 0.04 | 0.02 |
| South Sudan | 0.04 | 0.13 | 0.04 |
| Rwanda | 0.05 | 0.16 | 0.05 |
| Burundi | 0.04 | 0.12 | 0.04 |
| Tanzania | 0.03 | 0.10 | 0.03 |
| Zambia | 0.01 | 0.04 | 0.02 |
| Angola | 0.01 | 0.02 | 0.01 |
| Kenya | 0.02 | 0.06 | 0.02 |
| ANY_NEIGHBOUR | 0.20 | 0.53 | 0.22 |

`ANY_NEIGHBOUR` is recomputed per horizon as `1 − product(1 − p_i)`, rather
than summed. Every local-transmission probability is at or below its matching
importation probability, and aggregate probabilities remain between the
largest individual risk and the sum of individual risks.

## Present underreporting nowcast

The output is a present-state reporting-rate distribution; it is not added to
the reported-count forecast. DRC's 12,010 persons under investigation, 773 in
isolation, high anchor CFR, and abrupt recent reporting batch justify much
broader ascertainment uncertainty than Uganda. Median case reporting rates
are DRC **0.580** (90% 0.300–0.820) and Uganda **0.780** (0.550–0.940); median
death reporting rates are **0.720** (0.420–0.900) and **0.840**
(0.640–0.960). The corresponding medians for permanent underreporting are
0.420/0.280 in DRC and 0.220/0.160 in Uganda (case/death), so Uganda is at
least as well ascertained throughout. For each metric, `underreporting_rate =
1 − reporting_rate` and `underreporting_factor = 1 / reporting_rate` are
monotone transforms of exactly the same five scenario quantiles, not separate
judgements.

## Recent-week late reporting

The 26 July cohort is deliberately separate from permanent undercount. DRC
case/death median fractions unreported now are 0.750/0.700. Their median
incremental backfill shares over +1…+4 are respectively
0.120/0.080/0.040/0.030 and 0.140/0.100/0.070/0.040, leaving 0.480/0.350
still unreported by +4. Uganda's corresponding now-unreported fractions are
0.480/0.420; its +4 residuals are 0.220/0.170.

At every stored scenario quantile,
`still_unreported_k = unreported_this_week − sum(late_report_1…k)`, and all
residuals decline with horizon. The four-week residuals are the same order as,
and at the median no smaller than, the permanent underreporting rates (DRC
0.480 vs 0.420 cases and 0.350 vs 0.280 deaths; Uganda 0.220 vs 0.220 and
0.170 vs 0.160). This uses backfill to widen near-term *reported* count bands
without double-counting it as additional true disease burden.

## Reconciliation and validation

The DRC central rise, high continued/reacceleration mass, wide week-one band,
and elevated regional importation prior all use the same interpretation: real
growth is plausible, but the 22 July reporting discontinuity prevents a
near-certain reacceleration call. The mortality path is lagged and has a CFR
compatible with the observed anchor; its regime-change probability is lower
than cases at every horizon. Uganda's flat central path, lower undercount,
smaller delay residual, and low but positive case/death tails form one
contained-but-not-closed interpretation. No BDBV vaccine/therapeutic effect is
used to force the later decline probabilities.

The generator completed successfully and asserts: exact row counts (numbers
32, turning points 80, spread 80, underreporting 12, late reporting 36);
headers; ordered intervals; cumulative arithmetic; regime identities and
death-vs-case constraint; spillover monotonicity/local-vs-import/aggregate
bounds; coherent ascertainment transforms; and late-reporting identities and
non-increasing residuals. The five CSVs are therefore mutually coherent under
this one shared frame.
