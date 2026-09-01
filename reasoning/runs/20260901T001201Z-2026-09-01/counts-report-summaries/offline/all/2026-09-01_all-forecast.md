# Bundibugyo outbreak: combined population-level forecast

Run date: 2026-09-01. Shared issue time: 2026-09-01T00:41:05Z. Frozen source commit: fea3e23421d22c399e9c3d8f8cdb382975fb66c0. This is an offline, non-actionable forecast of reported surveillance counts and population-level risks.

## Evidence read and source handling

The numerical sources read once and reused were `data/processed/DRC_numerical_data_daily.csv`, `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and the associated metadata files. The qualitative sources read were `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`. The prior forecast CSVs under `prior_forecasts/all/` dated 2026-08-11 were used only for calibration comparison, not copied. No prior matching `reasoning/*_all-forecast.md` was present.

Only high-level surveillance, spread, reporting-quality, response-capacity, and research-status findings were used. Protocol-like, laboratory-procedure, clinical-management, and other operational biological details in mixed summaries were not used.

The DRC numerical file has internally inconsistent/right-shifted late rows: for example, cases become `1` on 12–14 August, cases and deaths are shifted on 23 and 27 August, and 30 August is `39,44,1` rather than a valid cumulative case/death row. I therefore used the last internally consistent row, 2026-08-28, for both DRC anchors. This is also consistent with the summary evidence that recent reports contained revisions, harmonisation, backlog clearance, and missing or incomplete reporting. Uganda’s metadata states that the snapshot ends 2026-07-28; that is the latest available Uganda national observation.

## Shared frame

- Affected countries: `DRC` and `Uganda`. The DRC–Uganda transmission chain is active/ongoing in the available surveillance record; recovered medevac-only countries are excluded.
- DRC anchor: 2026-08-28, 5,945 reported confirmed cases and 2,862 reported confirmed deaths.
- Uganda anchor: 2026-07-28, 20 reported confirmed cases and 2 reported confirmed deaths.
- Sunday forecast week-endings from the 2026-09-01 issue date: 2026-09-06, 2026-09-13, 2026-09-20, 2026-09-27.
- DRC `days_from_anchor`: 9, 16, 23, 30. Uganda `days_from_anchor`: 40, 47, 54, 61.
- DRC late-reporting cohort: current reporting week ending 2026-08-30; only 2026-08-28 is used as the reliable count anchor. Uganda late-reporting cohort: the last available complete Sunday ending 2026-07-26, with the 2026-07-28 observation confirming the snapshot remained at 20/2.
- Neighbours: Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya.

## Derived surveillance rates and arithmetic

All number forecasts are for reported confirmed cases and deaths, using the cumulative-confirmed fields in the processed surveillance files. For DRC, the reliable numerical series rises from 5,105 cases/2,420 deaths on 2026-08-17 to 5,945/2,862 on 2026-08-28. Thus cases increased by `5,945 - 5,105 = 840` in 11 days, or `840/11 = 76.4` reported cases/day; 2026-08-22 to 2026-08-28 gives `(5,945 - 5,514)/6 = 71.8`/day. The broader 2026-08-10 to 2026-08-28 change is `(5,945 - 4,449)/18 = 83.1`/day. These imply roughly 500–580 reported cases per seven days, with substantial uncertainty from truncation and revisions; the central weekly-new case path is deliberately rounded to 600, 620, 640, 660.

The simple cumulative doubling-time proxy over 2026-08-10 to 2026-08-28 is `18*ln(2)/ln(5,945/4,449)`, approximately 43 days. A report-rate/Rt-style proxy based on positive daily increments is still above zero but easing: `(5,945-5,514)/6 = 71.8`/day after `(5,514-5,105)/5 = 81.8`/day. This is evidence of continued growth with possible deceleration, not a reliable formal Rt estimate; it is why plateau risk is interior rather than zero while the central path remains growing.

The DRC cumulative reported CFR at the anchor is `2,862/5,945 = 0.481`. Over 2026-08-17 to 2026-08-28, the increments are 840 cases and 442 deaths, so `442/840 = 0.526`; over 2026-08-24 to 2026-08-28 the corresponding ratio is `147/291 = 0.505`. The death medians therefore use a lagged approximately 0.48–0.53 relationship: 290, 300, 315, 325 weekly deaths against the case path. For example, the +2 cumulative increments are 1,220 cases and 590 deaths, `590/1,220 = 0.484`; +4 is 2,520 cases and 1,230 deaths, `1,230/2,520 = 0.488`.

Uganda’s source has 20 cumulative confirmed cases and 2 deaths on 2026-07-28, after a single additional case on 2026-06-21 and zero new cases on the subsequent listed dates. The crude anchor ratio is `2/20 = 0.10`, but the denominator is too small and the series is stale to use as a stable CFR. The central Uganda count path therefore stays at zero or one weekly case and zero or one weekly death, with wide integer upper bounds.

## Numbers

`forecasts/all/numbers/2026-09-01.csv` contains 16 rows per country: weekly-new and cumulative cases and deaths for four Sunday horizons. Every cumulative median and interval is the anchor plus a non-negative running increment. For example, DRC case cumulative medians are `5,945+600=6,545`, then `+620=7,165`, `+640=7,805`, and `+660=8,465`; the +4 lo50 is `5,945+(450+400+350+300)=7,445`, and the +4 hi90 is `5,945+(1,200+1,400+1,600+1,800)=11,945`. DRC death cumulative medians are `2,862+290=3,152`, then 3,452, 3,767, and 4,092. Uganda cumulative medians similarly add the weekly-new path to 20 cases and 2 deaths.

The DRC intervals widen with horizon and retain a non-zero upper bound even where a small-country weekly median is zero. The recent numerical growth and the summary evidence of continuing geographic expansion support a growing central DRC path; no imposed turning-point decline is used. Uganda’s flat observed series supports a near-zero central path but the long data gap widens all intervals.

## Turning points

`forecasts/all/turning_points/2026-09-01.csv` contains 40 rows per country. Each horizon has mutually exclusive regimes whose probabilities sum to one. `any_substantial_change` is exactly the sum of `plateau + peak_decline + reacceleration`; e.g. DRC cases at +1 are `0.06+0.03+0.19=0.28`, so `0.72+0.28=1.00`. DRC cases retain the highest continued-trend probability because the reliable series is still increasing; reacceleration remains material because the same summaries describe spread into additional DRC health zones and surveillance artefacts can mask renewed increases. Plateau and peak-decline probabilities rise modestly with horizon but do not dominate.

The DRC death regime-change probabilities are lower than the case probabilities at each matching horizon because deaths lag cases and are more affected by timing. Uganda has a high continued-current-regime probability because its listed case series remains at 20 for more than a month, while plateau and reacceleration retain interior probabilities for the stale-data uncertainty. All event values are point-in-time endpoint classifications, not cumulative probabilities.

## Spillover

`forecasts/all/spread/2026-09-01.csv` contains 8 rows for each of the 9 neighbours and 8 aggregate `ANY_NEIGHBOUR` rows. The spread summary documents the realized DRC-to-Uganda precedent and repeated high-level concern about cross-border movement around the Ariwara–Aru–Mahagi corridor, which links the affected area with Uganda’s West Nile region and South Sudan. It also documents expansion along the Niania axis and mobility-linked geographic extension within DRC. These observations, plus the currently rising DRC counts, produce the highest neighbour probabilities for Kenya, South Sudan, Rwanda, Burundi, and Tanzania; the remaining countries have lower structural-prior values. The values are cumulative over the four weeks, with local transmission below imported case for every country and horizon.

The aggregate imported-case calculation uses independent conditional aggregation as specified. At +1, the nine country probabilities sum to 0.50 approximately and `1 - product(1-p_i) = 0.40`; at +4, the same calculation gives approximately 0.85. For local transmission, the corresponding aggregate values are 0.15, 0.26, 0.38, and 0.50. Thus `max_i p_i <= ANY_NEIGHBOUR <= sum_i p_i` at every horizon, and all aggregate values are interior and non-decreasing.

## Present-state underreporting

`forecasts/all/underreporting/2026-09-01.csv` carries one reporting-rate distribution through the three coherent quantities. The DRC case reporting-rate median is 0.520, so the underreporting-rate median is `1-0.520=0.480` and the factor is `1/0.520=1.92`. Its 50% reporting-rate interval 0.430–0.610 maps to underreporting 0.390–0.570 and factor 1.64–2.33; its 90% interval 0.280–0.750 maps to 0.250–0.720 and 1.33–3.57. The same transforms are applied to deaths and Uganda.

The triangulation is intentionally broad: the context summary records delayed initial detection after clustered community deaths, incomplete contact listing and follow-up, community deaths and post-mortem confirmations, reporting gaps in affected provinces, and recent capacity and access constraints. The summary gives an example in which a headline contact-follow-up percentage applied only to listed contacts while estimated true coverage was much lower. These are population surveillance-quality signals, not operational instructions. Uganda’s reporting-rate medians are lower than DRC’s (0.380 vs 0.520 for cases; 0.480 vs 0.600 for deaths), reflecting the older Uganda snapshot and the absence of later national updates.

## Recent-week late reporting

`forecasts/all/future_underreporting/2026-09-01.csv` separates recoverable right-truncation from permanent undercount. For the DRC case cohort, the median identity is exact: `unreported_this_week 0.700 = late 0.100+0.050+0.030+0.020 + still unreported at +4 0.500`. The still-unreported medians are 0.600, 0.550, 0.520, 0.500 and are non-increasing. For DRC deaths, `0.620 = 0.090+0.050+0.030+0.030+0.420`.

For Uganda’s last available complete cohort, the case median identity is `0.780 = 0.050+0.030+0.030+0.020+0.650`; the death identity is `0.700 = 0.070+0.040+0.020+0.020+0.550`. The Uganda intervals are wider because the source snapshot stops on 2026-07-28; these are backfill estimates for the last observable weekly cohort, not invented post-snapshot observations. The DRC recent-week fractions are larger than the permanent underreporting medians near term, as expected when a current reporting file is right-truncated; DRC still-unreported at +4 (0.500 cases, 0.420 deaths) and Uganda at +4 (0.650 cases, 0.550 deaths) remain at least the same order as the permanent underreporting rates (0.480/0.400 and 0.620/0.520), without adding the two components together.

## Cross-deliverable reconciliation

1. Numbers and turning points agree: the DRC median rises each week, continued-trend/reacceleration dominate, and peak-decline stays small. Uganda’s near-flat median aligns with its high continued-current-regime and plateau probabilities.
2. Numbers and underreporting agree: the DRC count intervals widen across horizons and are broadest where the summary documents missing, revised, or incomplete reporting. The DRC death path uses the observed lagged CFR band rather than a separate unconstrained death trend.
3. Late reporting and underreporting are distinct: recent-week backfill is explicitly allocated across +1 to +4 plus a residual; the residual is only same-order as the permanent undercount and is not added to it.
4. Late reporting and numbers agree: the DRC 0.700 near-term case truncation fraction and malformed 2026-08-30 row justify caution about interpreting a recent dip and broad near-term intervals. Uganda’s much wider bands reflect the stale data snapshot.
5. Spillover uses the same DRC/Uganda affected set and anchors. The DRC growth path and documented border-adjacent expansion raise neighbour probabilities, while the realized DRC-to-Uganda precedent prevents treating the cross-border risk as a purely generic prior.
6. The pharma summary reports research-stage candidate vaccine activity and no reported vaccination data for the affected epicentre; it does not provide in-window population efficacy. Accordingly, no pharmaceutical-driven decline is imposed in the central numbers path.

## Self-check

Headers are deliverable-specific and shared `forecast_date`/country `anchor_date` values are consistent wherever present. The numbers file has 32 data rows (16 per country); the turning-point file has 80 (40 per country); the spread file has 80 (8 per neighbour plus 8 aggregate); the underreporting file has 12 (6 per country); and the late-reporting file has 36 (18 per country). Intervals are written in ascending lo90 ≤ lo50 ≤ median ≤ hi50 ≤ hi90 order. Cumulative numbers are anchor-plus-increment and non-decreasing; turning-point regime sums and death≤case change constraints hold; spillover probabilities are cumulative with local≤imported and aggregate bounds; underreporting transforms are coherent; and still-unreported fractions decrease across backfill horizons.
