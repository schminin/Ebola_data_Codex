# Bundibugyo Ebola forecast set — 2026-09-15

This is a non-actionable, population-level forecast of reported confirmed counts and surveillance quantities for task `all`. It uses only the frozen repository data for commit `5f29e89228320ed3229b0a017fb1fe86389ee8e5`, with shared issue time `2026-09-15T00:49:06Z`; no internet or external retrieval was used. Operational biological, laboratory, diagnostic, clinical-treatment, and protocol material was excluded.

## Shared frame

- Forecast date: **2026-09-15**.
- Affected countries: **DRC; Uganda**. Uganda remains in scope because its repository series records both imported and local confirmed cases and does not establish that the chain is closed; it is not treated as a recovered medevac-only case.
- DRC anchor: **2026-09-12**, **7,200 reported confirmed cases and 3,475 reported confirmed deaths**, from `data/processed/DRC_numerical_data_daily.csv`. The DRC metadata identifies the 12 September INSP report as the latest source report in the processed series.
- Uganda anchor: **2026-07-28**, **20 reported confirmed cases and 2 reported confirmed deaths**, from `data/processed/uganda/numerical_data_uganda_cases.csv` and `data/processed/uganda/numerical_data_uganda_numerical_values.csv`; the Uganda metadata gives 28 July as the dashboard and series end.
- Reporting week-ending is Sunday, verified by the Sunday-aligned DRC series. The next four Sunday horizons on or after the forecast date are **2026-09-20, 2026-09-27, 2026-10-04, and 2026-10-11**. DRC days from anchor are **8, 15, 22, 29**; Uganda days are **54, 61, 68, 75**. The recent-week cohort ends **2026-09-13**: the latest DRC observation is Saturday 12 September, inside that Sunday-ending cohort.
- The scalar `anchor_date` in the spread file is the latest reliable source-country anchor, **2026-09-12**. The country-specific anchors are explicit in the numbers, underreporting, and late-reporting files.
- Neighbours: **Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya**. `ANY_NEIGHBOUR` is their union.

## Evidence read

The numerical evidence read was `data/processed/DRC_numerical_data_daily.csv` plus its metadata, both Uganda numerical CSVs plus Uganda metadata, and the prior numerical outputs only for comparison. Qualitative evidence read was `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, `data/pharma-summaries/pharma_summary.json`, and the safe high-level web-research summaries `data/web_research/acceptance_summary.json`, `data/web_research/effectiveness_summary.json`, `data/web_research/other_findings_summary.json`, and `data/web_research/flexible_summary.json`. Mobility evidence was read from `data/processed/README_bdbv2026_mobility_data.md`, the cross-border README and metadata, and `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv`.

The repository context summaries document delayed initial detection, inconsistent contact-list denominators, low reporting or follow-up in several provinces, incomplete point-of-entry reporting, community resistance, and continuing access and security constraints. The latest entries record missing or partial surveillance reporting, low follow-up in Bas-Uele and limited death ascertainment at some points of control. These are used as population-level ascertainment and reporting signals only.

The mobility table is a static, incomplete snapshot of passenger volumes entering Uganda, not a time series. Its seven listed weekly values sum to **30,500**: `3,137 + 3,964 + 919 + 1,846 + 9,158 + 4,150 + 7,326 = 30,500`. The Uganda snapshot records **15 imported and 5 local confirmed cases** among 20 cumulative confirmed cases. The flexible repository summary reports published 12-week importation probabilities of 69.3% for South Sudan, 8.6% for Rwanda, 2.0% for Burundi, and 94.2% for Uganda; the four-week values below are shorter-window forecasts, not copied 12-week probabilities. No repository evidence provides in-window BDBV-specific pharmaceutical efficacy, so no pharmaceutical-driven decline is imposed.

## 1. Reported numbers

The latest Sunday-aligned increments in the DRC series are:

- 3–9 August: cases `4,381 - 3,802 = 579`; deaths `2,011 - 1,707 = 304`.
- 10–16 August: cases `5,021 - 4,381 = 640`; deaths `2,378 - 2,011 = 367`.
- 17–23 August: cases `5,584 - 5,021 = 563`; deaths `2,680 - 2,378 = 302`.
- 24–30 August: cases `6,100 - 5,584 = 516`; deaths `2,950 - 2,680 = 270`.
- 31 August–6 September: cases `6,686 - 6,100 = 586`; deaths `3,226 - 2,950 = 276`.
- The latest partial week through 12 September is cases `7,200 - 6,686 = 514` and deaths `3,475 - 3,226 = 249` over six observed days.

Across the five complete weeks, the reported new-case total is `579+640+563+516+586 = 2,884`, and the reported new-death total is `304+367+302+270+276 = 1,519`; their crude reported new-death/new-case ratio is `1,519/2,884 = 0.527`. The anchor cumulative ratio is `3,475/7,200 = 0.483`. The DRC median path uses cases **600, 620, 630, 640** and deaths **290, 300, 310, 320**, giving path ratios `290/600=0.483`, `300/620=0.484`, `310/630=0.492`, and `320/640=0.500`. Deaths are kept lagged and slightly smoother than cases; their wide bands include the observed recent ratio.

The latest six-day rates are cases `514/6 = 85.7/day` and deaths `249/6 = 41.5/day`, compared with the preceding complete-week rates `586/7 = 83.7/day` and `276/7 = 39.4/day`. This small rise is compatible with continued high transmission but is also vulnerable to reporting timing and backlog. Cumulative medians are the anchor plus the running sum of weekly medians: DRC cases `7,200+(600,1,220,1,850,2,490) = (7,800,8,420,9,050,9,690)` and deaths `3,475+(290,590,900,1,220) = (3,765,4,065,4,375,4,695)`. Every cumulative interval is likewise the anchor plus a non-negative cumulative increment.

Uganda has reported no new case after 21 June and no new death after the latest recorded death total in the available series, but its data end 28 July—54 days before the first forecast Sunday. The Uganda median is consequently zero new reported cases and deaths, with non-zero, widening upper bounds and a wide late-reporting allowance. This is a forecast of reported confirmed counts, not a claim that latent incidence is zero.

## 2. Turning points

The DRC case series is high and noisy rather than clearly declining: complete-week cases moved `579, 640, 563, 516, 586`, and the partial week is already 514. The central numbers path is gently rising, so `continued_trend` remains the largest single regime and `reacceleration` remains material; plateau and peak-decline retain substantial probability because the complete-week sequence has fluctuated around a broad high level and surveillance artifacts are documented. Case `any_substantial_change` is **0.53, 0.56, 0.58, 0.60** over the four horizons. Death change probabilities are lower—**0.40, 0.44, 0.47, 0.49**—because deaths lag cases and are noisier; each is no greater than its matching case probability.

The four mutually exclusive regimes sum to one at every country, metric, and horizon. `any_substantial_change` is exactly plateau + peak-decline + reacceleration. These are point-in-time endpoint classifications, not cumulative event probabilities, so the horizon sequence need not be monotone.

Uganda's long run of zero reported increments supports continued trend for the observed reporting regime. Its stale endpoint leaves a modest possibility that a renewed reporting regime appears; case any-change probabilities are **0.22, 0.28, 0.33, 0.38**, while death probabilities are **0.12, 0.16, 0.20, 0.24**, always below the corresponding case probabilities.

## 3. Spillover

South Sudan receives the highest neighbour importation path (**0.090, 0.180, 0.270, 0.350**) based on proximity, the active DRC burden, the published repository model's relative ranking, and movement exposure. Rwanda and Burundi retain lower but non-zero paths consistent with the published signals. The remaining neighbours use structural priors informed by border geography, the DRC–Uganda movement network, the realized DRC-to-Uganda precedent, and the absence of comparable neighbour-specific surveillance forecasts in the repository. These values are not measured national surveillance probabilities.

For every neighbour, imported-case and local-transmission probabilities are cumulative and non-decreasing, and local transmission is below importation. Aggregate probabilities use `ANY = 1 - product(1-p_i)`. At +1, the imported-country sum is `0.004+0.012+0.090+0.017+0.008+0.012+0.004+0.004+0.011 = 0.162`, the maximum is 0.090, and the union is approximately **0.154**, satisfying `0.090 ≤ 0.154 ≤ 0.162`. At +4, the imported sum is 0.663, the maximum is 0.350, and the union is approximately **0.528**. For local transmission, the corresponding +1 union is approximately **0.033** from a country sum of 0.033, and the +4 union is approximately **0.242** from a sum of 0.266. The rounded aggregate rows preserve the required bounds.

## 4. Present-state underreporting

The DRC case reporting-rate distribution is centered at **0.350** with 50% interval **0.250–0.480** and 90% interval **0.140–0.630**. The synthesis weights delayed detection, the unresolved expected-versus-listed contact denominator, the reported share of cases outside known contact lists, community-death and care-seeking signals, low point-of-entry completeness, and ongoing access constraints. Its complements are `1 - reporting_rate`: median **0.650**, 50% **0.520–0.750**, 90% **0.370–0.860**. Its factor is reciprocal: `1/0.350 = 2.857`, reported as **2.86**, with reciprocal interval endpoints **1/0.480 = 2.08**, **1/0.250 = 4.00**, **1/0.630 = 1.59**, and **1/0.140 = 7.14**.

The DRC death reporting-rate median is **0.450** (50% **0.330–0.580**, 90% **0.200–0.700**), giving underreporting **0.550** and factor `1/0.450 = 2.22`. Death reporting is set somewhat higher than case reporting as a cautious registration assumption, while the latest incomplete death-alert and point-of-control signals keep uncertainty wide.

Uganda's case reporting-rate median is **0.700** (50% **0.550–0.840**, 90% **0.360–0.940**) and death reporting-rate median is **0.760** (50% **0.600–0.880**, 90% **0.430–0.950**). The long flat confirmed series and stronger completed-follow-up indicators support higher completeness than DRC, but the 28 July endpoint makes the intervals wide. Uganda's underreporting-rate medians (**0.300** cases, **0.240** deaths) are no greater than DRC's. Complements and reciprocal intervals in the CSV use the same quantile transformations.

## 5. Recent-week late reporting

The current cohort is the Sunday ending **2026-09-13**. DRC data are observed only through Saturday 12 September, so the cohort is right-truncated. The central DRC case estimate is **0.780** unreported now, followed by incremental late-report fractions **0.040, 0.030, 0.020, 0.010**; the +4 residual is **0.680**. The identity is `0.780-(0.040+0.030+0.020+0.010)=0.680`. For deaths, `0.700-(0.040+0.030+0.020+0.010)=0.600`. The residuals are at least as large as the permanent underreporting medians (0.650 cases and 0.550 deaths), but late backfill is not added again to the present-state underreporting factors.

Uganda has no observation for the 13 September cohort because its numerical snapshot ends 28 July. The wider central estimates are **0.550** unreported for cases and **0.450** for deaths. Their identities are `0.550-(0.120+0.060+0.035+0.015)=0.320` and `0.450-(0.060+0.025+0.015+0.010)=0.340`. These +4 residuals are at least as large as Uganda's permanent underreporting medians (0.300 cases and 0.240 deaths). All residual medians and interval bands are non-increasing across +1 to +4.

## Cross-deliverable reconciliation

1. **Numbers ↔ turning points:** DRC medians rise gently, so continued trend remains the largest regime and reacceleration remains meaningful; plateau and peak-decline probabilities are retained but do not dominate. Uganda's zero median is paired with continued-trend dominance and non-zero upper bounds because the source is stale.
2. **Numbers ↔ underreporting:** DRC has wider count bands and lower reporting-rate distributions than Uganda, matching documented surveillance gaps. The DRC death path remains in the data-estimated, lagged reported CFR band.
3. **Late reporting ↔ underreporting:** the +4 residuals are 0.680/0.600 in DRC and 0.320/0.340 in Uganda, same-order or above the corresponding permanent underreporting rates. Recoverable backfill is not double-counted as permanent undercount.
4. **Late reporting ↔ numbers:** DRC's current cohort is missing the Sunday endpoint and Uganda has no current-week observation; near-term count intervals therefore remain wide and a short recent dip is not treated as a confirmed epidemiological turn.
5. **Spillover ↔ the rest:** the spread file uses the same affected source set and latest source-country anchor, with the highest neighbour risk assigned to the strongest proximity/model-signal combination. The active, high DRC path and realized DRC-to-Uganda precedent are reflected; no pharmaceutical-driven decline is inserted.

## Output files and self-check

- [numbers CSV](/work/forecasts/all/numbers/2026-09-15.csv)
- [turning-points CSV](/work/forecasts/all/turning_points/2026-09-15.csv)
- [spillover CSV](/work/forecasts/all/spread/2026-09-15.csv)
- [underreporting CSV](/work/forecasts/all/underreporting/2026-09-15.csv)
- [late-reporting CSV](/work/forecasts/all/future_underreporting/2026-09-15.csv)

The numbers file has 16 rows per country; cumulative medians and bands equal the anchor plus running weekly-new values and all counts are non-negative integers. Turning points have 40 rows per country, regime sums of one, exact any-change complements, and death change probabilities no greater than case probabilities. Spillover has eight rows per neighbour plus eight aggregate rows, cumulative ordering, local transmission below importation, and aggregate union-bound compatibility. Underreporting has six rows per country with coherent complements and reciprocals. Late reporting has 18 rows per country, ordered bands, exact central backfill identities, and non-increasing residual medians. The shared forecast date, horizon dates, and country-specific anchors are consistent wherever the schemas carry them; the spread schema's single anchor is explicitly the latest source-country anchor.
