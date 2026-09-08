# Bundibugyo Ebola forecast set — 2026-09-08

This is a non-actionable, population-level forecast of reported confirmed counts and surveillance quantities for task `all`, using the frozen repository frame (`79d81d2ebb870673624d6aebb4733bad9988cfda`, issue time `2026-09-08T00:39:10Z`). No external retrieval was used. Operational biological, laboratory, diagnostic, clinical-treatment, or protocol detail was excluded.

## Shared frame

- Forecast date: **2026-09-08**.
- Affected countries: **DRC; Uganda**. Uganda remains in scope because the repository snapshot records a contained local chain as well as imported cases; it is not a recovered medevac-only case.
- DRC anchor: **2026-09-05**, **6604 reported confirmed cases and 3175 reported confirmed deaths**, from `data/processed/DRC_numerical_data_daily.csv`; the matching metadata identifies 2026-09-05 and the same latest values.
- Uganda anchor: **2026-07-28**, **20 reported confirmed cases and 2 reported deaths**, from `data/processed/uganda/numerical_data_uganda_cases.csv` and `data/processed/uganda/numerical_data_uganda_numerical_values.csv`; `data/processed/uganda/numerical_data_uganda_metadata.json` identifies 2026-07-28 as the dashboard and series end. The stale Uganda snapshot is treated as uncertainty, not as proof of no ongoing infection.
- Weekly reporting week-ending is Sunday, verified by the Sunday-aligned DRC cumulative series. Forecast Sundays are **2026-09-13, 2026-09-20, 2026-09-27, and 2026-10-04**. DRC days from anchor are **8, 15, 22, 29**; Uganda days are **47, 54, 61, 68**. The recent-week cohort ends **2026-09-06**.
- Neighbours: **Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya**. The aggregate `ANY_NEIGHBOUR` is the union over these nine countries.
- The spread table has one `anchor_date` field, so it uses the latest reliable source-country anchor, the DRC 2026-09-05 anchor; the country-specific anchors remain explicit in the numbers, underreporting, and late-reporting tables.

## Evidence read

Primary numerical files read were `data/processed/DRC_numerical_data_daily.csv`, `data/processed/DRC_numerical_data_daily_metadata.json`, both Uganda numerical CSVs, and `data/processed/uganda/numerical_data_uganda_metadata.json`. Qualitative files read were `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, `data/pharma-summaries/pharma_summary.json`, and the repository web-research summaries `acceptance_summary.json`, `effectiveness_summary.json`, `other_findings_summary.json`, and `flexible_summary.json`. Mobility evidence was read from `data/processed/README_bdbv2026_mobility_data.md`, `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv`, and its README/metadata. The prior same-task files under `prior_forecasts/all/` and `reasoning/2026-09-01_all-forecast_v2.md` were read as calibration only and were not copied.

The latest DRC context entries through 5 September record persistent surveillance and access limitations, including low contact follow-up in Bas-Uele, low reporting completeness in South Kivu, inadequate response capacity in several zones, and continued insecurity/access constraints. The web-research summaries report the unresolved denominator split between follow-up of listed contacts and the much smaller share of expected contacts identified, plus reports that 60–70% or more of new cases were outside known contact lists and that community deaths were substantial. Other-findings summaries retain a reported-versus-true burden warning of roughly more than twofold to two-to-fourfold, but do not establish one exact multiplier. Acceptance summaries describe continued reluctance around care-seeking, isolation, and burials; these are used only as high-level ascertainment signals.

The mobility README describes a static snapshot of seven Uganda-side points of entry rather than a daily series. The processed weekly passenger values sum to **30,500/week**:

`3137 + 3964 + 919 + 1846 + 9158 + 4150 + 7326 = 30500`.

The largest listed corridors are Busunga (9158/week), Mpondwe (7326), Goli (4150), and Vurra (3964). The Uganda snapshot records **15 imported and 5 local confirmed cases**, giving the realized DRC-to-Uganda precedent.

The flexible web-research summary contains a published 12-week model with importation probabilities of **69.3% for South Sudan, 8.6% for Rwanda, 2.0% for Burundi, and 94.2% for Uganda**. The four-week neighbour values below are shorter-window, rounded structural forecasts conditioned on the current DRC burden, the Uganda precedent, the static movement evidence, and the repository's control/preparedness evidence. No pharmaceutical-driven decline is inserted: the pharma summary describes candidate-product research and evaluation rather than demonstrated in-window population efficacy.

## 1. Reported numbers

The last four complete Sunday-aligned DRC increments in the daily series are:

- 2026-08-03–09: cases `4381 - 3874 = 507`; deaths `2011 - 1751 = 260`.
- 2026-08-10–16: cases `5021 - 4449 = 572`; deaths `2378 - 2061 = 317`.
- 2026-08-17–23: cases `5584 - 5105 = 479`; deaths `2680 - 2420 = 260`.
- 2026-08-24–30: cases `6100 - 5656 = 444`; deaths `2950 - 2715 = 235`.

The partial current week is already `6604 - 6100 = 504` cases and `3175 - 2950 = 225` deaths by 5 September. The latest six-day case rate is `504/6 = 84/day`, versus `444/7 = 63.4/day` in the prior complete week; the latest six-day death rate is `225/6 = 37.5/day`, versus `235/7 = 33.6/day`. These are reporting-date signals and may contain backlog or right-truncation effects, so the central path is high and nearly flat rather than a mechanical acceleration.

The pooled death-to-case ratio over the four complete weeks is `1072/2002 = 0.535`, where `1072 = 260+317+260+235` and `2002 = 507+572+479+444`. The DRC central path uses weekly cases **520, 510, 500, 490** and deaths **270, 265, 260, 255**, with death/case ratios approximately **0.519, 0.520, 0.520, 0.520**. Cumulative medians are calculated from the anchor: cases `6604+(520, 1030, 1530, 2020)` = **7124, 7634, 8134, 8624**; deaths `3175+(270, 535, 795, 1050)` = **3445, 3710, 3970, 4225**. All cumulative lower bounds are the anchor plus a non-negative cumulative increment, so they cannot fall below the anchor; uncertainty widens with horizon.

Uganda's numerical series ends at 20 cases and 2 deaths on 28 July, with no later confirmed increment in the file. Its central reported-count path is therefore zero new cases and deaths, but non-zero upper bounds are retained because the observation is 47–68 days before the forecast Sundays and the dashboard is stale. This is a forecast of reported confirmed counts, not an assertion that the latent incidence is zero.

## 2. Turning points

For DRC cases, the complete-week sequence **507, 572, 479, 444** is noisy and has declined from its local high, while the current partial week is already **504**. The evidence supports a substantial chance of a plateau or peak/decline, but not a settled decline; the rising partial-week read also preserves reacceleration probability. The case probabilities for `any_substantial_change` are **0.57, 0.61, 0.63, 0.64** from +1 to +4. Continued trend remains the largest individual regime at each horizon.

Deaths receive lower change probabilities because the death series is lagged and noisier than cases: `any_substantial_change` is **0.44, 0.48, 0.51, 0.53**, each no greater than the matching case value. For each country, metric, and horizon, the four mutually exclusive regime rows sum to one; `any_substantial_change` is exactly plateau + peak_decline + reacceleration. These are point-in-time endpoint classifications, not cumulative probabilities, so the horizon sequence need not be monotone.

Uganda's prolonged zero reported increment supports continued trend for the current zero-reporting regime. The stale endpoint leaves a modest possibility of a renewed reporting regime: case `any_substantial_change` is **0.22, 0.26, 0.30, 0.33** and death change probability is **0.15, 0.19, 0.23, 0.27**, always below the corresponding case value.

## 3. Spillover

South Sudan has the highest neighbour importation path (**0.080, 0.160, 0.240, 0.310**) because it is proximate and the repository's published 12-week model gives it the strongest non-Uganda importation signal. Rwanda and Burundi retain lower but non-zero values consistent with their published 12-week signals. The other neighbours are structural priors informed by border geography, the DRC–Uganda movement network, and the absence of a comparable country-specific repository model; they should not be interpreted as measured national surveillance probabilities.

For each neighbour, imported-case probabilities are cumulative and non-decreasing, local-transmission probabilities are cumulative and below imported-case probabilities, and all values are interior. `ANY_NEIGHBOUR` is calculated as `1 - product(1-p_i)` using the nine country probabilities, with rounded results:

- imported: approximately **0.129, 0.247, 0.356, 0.447**;
- local transmission: approximately **0.029, 0.066, 0.117, 0.172**.

For example, at +1 the imported sum is `0.003+0.010+0.080+0.015+0.007+0.010+0.003+0.003+0.009 = 0.140`, the maximum is 0.080, and the union is `1-(.997*.990*.920*.985*.993*.990*.997*.997*.991) ≈ 0.129`; the emitted value satisfies `0.080 ≤ 0.129 ≤ 0.140`. The same union calculation was applied at each horizon and event.

## 4. Present-state underreporting

The DRC case reporting-rate distribution is centered at **0.360** (50% interval **0.260–0.490**, 90% **0.150–0.640**). This is a broad synthesis of delayed initial recognition, the reported burden discrepancy, community-death and care-seeking signals, low expected-contact identification, and current surveillance/access gaps. Its complements are calculated as `1 - reporting_rate`: median **0.640**, 50% **0.510–0.740**, 90% **0.360–0.850**. Its factor is the reciprocal: `1/.360 = 2.78`, with reciprocal intervals **2.04–3.85** and **1.56–6.67**.

The DRC death reporting-rate median is **0.460** (50% **0.340–0.590**, 90% **0.210–0.700**), giving underreporting median `1-.460=.540` and factor `1/.460=2.17`. Death ascertainment is set above case ascertainment as a cautious population-level registration assumption, but remains uncertain because community deaths and reporting gaps are both documented.

Uganda's case reporting-rate median is **0.700** (50% **0.550–0.840**, 90% **0.360–0.940**) and its death reporting-rate median is **0.760** (50% **0.600–0.880**, 90% **0.430–0.950**). The completed follow-up indicators and flat reported series support higher completeness than DRC, while the stale dashboard keeps the intervals wide. The Uganda underreporting medians, **0.300** for cases and **0.240** for deaths, are no greater than DRC's. All complement and reciprocal rows in the CSV use the same quantile transformation, with rates to three decimals and factors to two decimals.

## 5. Recent-week late reporting

The current cohort is the Sunday ending **2026-09-06**. For DRC, the series is observed through Saturday 5 September and is therefore right-truncated at the cohort boundary. The central case estimate is **0.760** unreported now, followed by incremental late-report fractions **0.050, 0.030, 0.020, 0.010**. The identity is `0.760-(0.050+0.030+0.020+0.010)=0.650`, matching the +4 residual. For deaths, `0.690-(0.050+0.030+0.020+0.010)=0.580`. These residuals are deliberately same-order or slightly above the permanent underreporting medians (0.640 cases; 0.540 deaths), but are not added to those nowcast factors.

Uganda has no observation for the 6 September cohort because its latest snapshot is 28 July. The wider central delay assumptions are **0.540** unreported for cases and **0.420** for deaths. Their identities are `0.540-(.120+.060+.035+.015)=.310` and `0.420-(.060+.025+.015+.010)=.310`. Residuals are non-increasing across +1 to +4, and all intervals are ordered. The large Uganda uncertainty reflects the old data boundary rather than a claim of current transmission.

## Cross-deliverable reconciliation

1. **Numbers ↔ turning points:** DRC weekly medians remain positive and only gently decline, so continued trend remains the largest regime while plateau, peak-decline, and reacceleration retain material probability. Uganda's zero median is paired with continued-trend dominance and non-zero upper bounds because its data are stale.
2. **Numbers ↔ underreporting:** DRC has substantially wider count intervals than Uganda, consistent with the lower DRC reporting-rate distributions and the documented surveillance gaps. The DRC death path stays in an approximately 0.52 CFR band around the recent pooled 0.535 reported ratio.
3. **Late reporting ↔ underreporting:** +4 residuals are 0.650/0.580 in DRC and 0.310/0.310 in Uganda, comparable to or above the corresponding permanent underreporting rates. Late backfill is not added to the present-state factors.
4. **Late reporting ↔ numbers:** The DRC cohort is only complete through Saturday and Uganda has no current-week observation; these facts widen near-term intervals and make a recent dip unsafe to interpret as a confirmed epidemiological turn.
5. **Spillover ↔ the rest:** The spillover table uses DRC and Uganda as the same source set, preserves the DRC hotspot burden and Uganda's realized importation/local-chain precedent, and gives highest risk to the closest/highest-signal neighbour. No pharmaceutical-driven decline is used.

## Output files and self-check

- [numbers CSV](/work/forecasts/all/numbers/2026-09-08.csv)
- [turning-points CSV](/work/forecasts/all/turning_points/2026-09-08.csv)
- [spillover CSV](/work/forecasts/all/spread/2026-09-08.csv)
- [underreporting CSV](/work/forecasts/all/underreporting/2026-09-08.csv)
- [late-reporting CSV](/work/forecasts/all/future_underreporting/2026-09-08.csv)

The numbers file has 16 rows per country, non-negative integer counts, cumulative medians equal to anchor plus running weekly medians, and ordered bands. Turning points have 40 rows per country, regime sums of one, exact `any_substantial_change` complements, and death change probability no greater than case change probability. Spillover has 8 rows per neighbour plus 8 aggregate rows, cumulative ordering, local transmission below importation, and union-bound-compatible aggregate values. Underreporting has 6 rows per country with coherent complements and reciprocals. Late reporting has 18 rows per country, ordered bands, non-increasing residual medians, and exact central backfill identities. The five outputs use the same forecast date, matching horizon dates, and the explicit country-specific anchor/date frame wherever those fields are present.
