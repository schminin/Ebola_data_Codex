# 2026-08-11 consolidated offline forecast: Bundibugyo virus disease

## Scope and evidence read

Issue date is **2026-08-11** (frozen issue time 12:54:48Z); no outside sources were used. I read these repository files once and used them for all five outputs:

- `data/processed/DRC_numerical_data_daily.csv` and its metadata: authoritative INSP-derived national cumulative confirmed DRC cases and deaths through 2026-08-09.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and metadata: Uganda's frozen dashboard series through 2026-07-28.
- `data/context-summaries/context_summary.json`: provisional/batch reporting, unfinished laboratory coverage, community deaths, surveillance completeness, mobility, WHO risk assessments, and preparedness.
- `data/spread-summaries/spread_summary.json`: active DRC transmission, 53 affected health zones/five provinces as of 7 August, and the realized DRC-to-Uganda importation. It also says Uganda's Ministry of Health declared its episode over on 28 July.
- `data/npi-summaries/npi_summary.json`: active DRC surveillance/contact work and the incompletely operational points of entry.
- `data/pharma-summaries/pharma_summary.json`: trials/preparation were described, but no in-window BDBV vaccine or therapeutic effectiveness result supports a pharmaceutical decline assumption.
- The available 2026-08-03 prior CSV set was inspected only as a prior calibration comparison. No matching prior reasoning file was mounted.

The task fixes the affected set to **DRC;Uganda**, so both appear in every country-level deliverable despite the source description of Uganda's earlier episode as ended. Uganda's prospective rows therefore describe reintroduction-sensitive reported surveillance, not a claim of ongoing Ugandan transmission. The neighbour set is Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya.

## Shared frame and arithmetic

The last reliable DRC national anchor is **4,381 confirmed cases and 2,011 confirmed deaths on 2026-08-09**. The last Uganda dashboard anchor is **20 confirmed cases and 2 deaths on 2026-07-28**. Sunday is the reporting week-ending convention in the supplied daily series: the current late-reporting cohort is 2026-08-09, and forecast horizons are 2026-08-16, 2026-08-23, 2026-08-30, and 2026-09-06. Accordingly DRC `days_from_anchor` is 7, 14, 21, 28 and Uganda's is 19, 26, 33, 40; spillover uses the current DRC anchor (7, 14, 21, 28 days).

DRC's latest matched weekly increment is calculated directly from the time series: cases `4,381 - 3,802 = 579` and deaths `2,011 - 1,707 = 304` from 2 to 9 August. The preceding matched week was cases `3,802 - 3,262 = 540` and deaths `1,707 - 1,437 = 270` from 26 July to 2 August. Thus the most recent weekly case multiplier is `579 / 540 = 1.072` (7.2% increase in weekly new reports); cumulative growth is `579 / 3,802 = 15.2%`, versus `540 / 3,262 = 16.6%` in the prior week. The matched weekly observed CFRs are `304 / 579 = 52.5%` and `270 / 540 = 50.0%`; the anchor cumulative reported CFR is `2,011 / 4,381 = 45.9%`. These are reporting-time ratios, not infection-fatality estimates, and reflect death lag, community deaths, and ascertainment differences.

The central weekly DRC case path is 650, 700, 750, 800. Cumulative cases therefore use the exact running sums: `4,381 + 650 = 5,031`; `4,381 + 650 + 700 = 5,731`; then 6,481 and 7,281. Central deaths are 320, 345, 370, 400, or weekly CFRs of 49.2%, 49.3%, 49.3%, and 50.0%, respectively, within the recent matched 50.0–52.5% reporting-time range after allowing a little lag. Cumulative deaths are correspondingly 2,331, 2,676, 3,046, and 3,446. Every cumulative uncertainty band is the anchor plus the running sum of the corresponding weekly-new band; for example the DRC +2 case 90% band is `4,381 + 330 + 300 = 5,011` to `4,381 + 1,100 + 1,350 = 6,831`.

Uganda's series has reported no new cases from 22 June through its 28 July freeze (20 cumulative cases and 2 deaths); the central reported path is therefore zero. Its upper tails are deliberately non-zero because the context summary calls reintroduction risk high and the DRC-to-Uganda event is realized evidence. No DRC zero/decline is attributed to pharmaceuticals: the pharma summary describes ongoing trials/preparation, not evidence of effective in-window deployment.

## Numbers and turning points

The DRC baseline remains growing but only modestly accelerates in weekly absolute reports. Provisional counts, batch consolidation and incomplete lab data make the 7.2% weekly increase an imperfect transmission proxy, so the numbers intervals widen sharply and the regime table assigns substantial endpoint-change probability without imposing a median turning point. For DRC cases, continued trend is 0.62, 0.58, 0.54, 0.50 at +1…+4; reacceleration is 0.22, 0.21, 0.20, 0.21 and peak/decline stays 0.06–0.11. Death `any_substantial_change` (0.32–0.44) is never above the corresponding case value (0.38–0.50), respecting the case-to-death lag.

Uganda has high continued-zero-report probability (0.76 down to 0.62 for cases), while reacceleration grows from 0.12 to 0.23 because it is exposed to the still-growing DRC outbreak. This is why zero medians have positive upper bounds rather than being treated as certainty. Each turning-point horizon is an endpoint classification; `any_substantial_change` is exactly the sum of plateau, peak/decline, and reacceleration, and its complement is `continued_trend`.

## Ascertainment and late reporting

DRC case reporting-rate quantiles are 0.58 (50% 0.50–0.66; 90% 0.35–0.80), and death rates are 0.68 (0.60–0.75; 0.48–0.86). The main empirical signals are the context summary's continued incomplete laboratory reporting, no Tshopo laboratory data, 34% Ituri burial-pillar coverage on 7 August, and 55.4% of confirmed deaths outside treatment facilities through 2 August. These justify lower case ascertainment than death ascertainment. At the medians, the implied true CFR is `0.459 × 0.58 / 0.68 = 0.392`, rather than interpreting the 45.9% reported CFR as a biological change.

Uganda's reporting rates are set lower than DRC's (cases 0.46; deaths 0.56) because the frozen, small dashboard cohort cannot rule out delayed recognition/reintroduction; the intervals remain intentionally broad. For each rate row, underreporting is exactly `1 - rate` and factor is `1 / rate`, with quantiles rearranged to remain ascending (for example DRC cases: `1/0.58 = 1.72`, and its 90% factor bounds are `1/0.80 = 1.25` and `1/0.35 = 2.86`).

Late-reporting treats the 9 August reporting-week cohort separately from permanent/current ascertainment. For DRC cases, the median identity is `0.720 = 0.130 + 0.070 + 0.050 + 0.020 + 0.450`; for DRC deaths it is `0.650 = 0.110 + 0.070 + 0.040 + 0.030 + 0.400`. The same identity holds at every stated percentile; residuals are non-increasing. The final residuals (DRC cases 0.450 and deaths 0.400; Uganda cases 0.580 and deaths 0.490) are the same order as, and above, the contemporaneous permanent-underreporting medians (0.420, 0.320, 0.540, 0.440), avoiding treating recoverable backfill as a reason to narrow near-term count intervals.

## Spillover

Spillover probabilities combine the source's high regional cross-border risk, intense/porous eastern DRC movement corridors, Ariwara's border role, the realized DRC-to-Uganda precedent, and preparedness as a structural moderating prior. South Sudan and Kenya have the largest individual four-week imported-case probabilities (0.23 and 0.26); Republic of the Congo and Angola are lowest (0.05 and 0.06). The summary's explicit High importation assessment for South Sudan supports its elevated value, while improved readiness assessments in Angola, South Sudan, Tanzania, Kenya, Rwanda and Zambia temper—not eliminate—the country probabilities.

`ANY_NEIGHBOUR` was calculated as `1 - product(1-p_i)` before rounding. For imported cases, the approximate products of no import are 0.676, 0.488, 0.336, 0.219, giving 0.32, 0.51, 0.66, 0.78. For local transmission they are 0.877, 0.786, 0.687, 0.586, giving 0.12, 0.21, 0.31, 0.41. Thus each aggregate is non-decreasing, exceeds the largest component, is below the component sum, and local-transmission risk is no larger than importation risk at every country/horizon.

## Cross-deliverable reconciliation and checks

The growing DRC median counts are paired with majority continued-trend probability and materially higher reacceleration than peak/decline probability; a plateau/decline is possible in the widening tails but not forced. Incomplete laboratories, provisional batch reporting, and substantial recent-week missingness widen the DRC numbers intervals instead of being mistaken for a real dip. Lower case than death reporting reconciles the high reported CFR with the forecast death path; deaths remain consistent with a roughly 49–50% recent reported weekly CFR. Rising DRC central counts, broad under-ascertainment, and active border-corridor evidence lift spillover risks, while Uganda's zero median remains compatible with its high reintroduction assessment and non-zero upper tails.

Manual schema/logic checks: numbers have 16 rows per country, turning points 40 per country, underreporting 6 per country, late-reporting 18 per country, and spillover has 8 rows for each of nine neighbours plus 8 aggregate rows. All intervals are ordered `lo90 <= lo50 <= median <= hi50 <= hi90`; numbers are non-negative integers and cumulative values are no lower than their anchors. Probability rows are interior and two-decimal where required; spillover is cumulative and local transmission is bounded by importation. Shared country-level anchor/date/horizon columns agree among all applicable files.
