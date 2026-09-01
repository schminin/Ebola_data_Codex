# Bundibugyo Ebola forecast set — 2026-09-01

This is a non-actionable, population-level forecast of reported confirmed counts and surveillance quantities for task `all`. It uses only the frozen repository evidence in offline mode. No operational biological, laboratory, diagnostic, treatment, or other protocol detail is used.

## Shared frame

- Forecast date: **2026-09-01**, from `run-context.json`; issue time **2026-09-01T16:01:42Z**.
- Affected countries: **DRC; Uganda**. Uganda remains in scope because the national snapshot records a contained transmission chain and the prompt excludes only recovered medevac-only cases.
- DRC anchor: **2026-08-30**, **6,100 confirmed cases and 2,950 confirmed deaths**, from `data/processed/DRC_numerical_data_daily.csv`. The matching metadata identifies 2026-08-30 as the latest date and 6,100/2,950 as the latest case/death values. The 2026-08-29 and 2026-08-30 rows are monotone and are therefore retained as reliable surveillance updates.
- Uganda anchor: **2026-07-28**, **20 confirmed cases and 2 deaths**, from `data/processed/uganda/numerical_data_uganda_cases.csv` and `data/processed/uganda/numerical_data_uganda_numerical_values.csv`. The Uganda metadata identifies 2026-07-28 as the series end and notes the dashboard is stale relative to the issue date.
- Reporting week-ending is Sunday. Forecast week-endings are **2026-09-06, 2026-09-13, 2026-09-20, 2026-09-27**. DRC days from anchor are **7, 14, 21, 28**; Uganda days are **40, 47, 54, 61**. The current-week cohort is **2026-08-30**.
- Neighbours: **Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya**. `ANY_NEIGHBOUR` is the union event over these nine countries.

## Evidence read

The primary numerical evidence was `data/processed/DRC_numerical_data_daily.csv`, its metadata, both Uganda numerical CSVs, and the Uganda metadata. I also read the context, spread, NPI, and pharma summaries; the web-research acceptance, effectiveness, other-findings, and `flexible_summary.json` summaries; `data/processed/README_bdbv2026_mobility_data.md`; `data/raw/bdbv2026_mobility_data/data/cross-border-movements/processed/cross_border__poe_passengers__static.csv`; and the prior same-task forecasts as calibration only.

The repository context describes delayed initial recognition of the DRC outbreak and continuing surveillance/access constraints. The web-research summaries report that 60–70% of new cases in Nizi were detected among people not already monitored as contacts, that more than 60% of deaths were reported to occur in the community before care, and that reported burden estimates ranged from more than twice to two-to-four times official figures. These are triangulation signals, not direct measurements of a single national reporting rate. The NPI summary records uneven implementation and substantial gaps in facility readiness; the acceptance summary records care-seeking, burial, and contact-tracing friction with some local counter-signals.

The effectiveness/pharma summaries do not document demonstrated in-window Bundibugyo pharmaceutical efficacy. Accordingly, no pharmaceutical-driven decline is inserted into the count path. The repository's published modelling summary gives 12-week importation probabilities of 69.3% for South Sudan, 8.6% for Rwanda, and 2.0% for Burundi, while Uganda is already the realized DRC-to-Uganda importation precedent. The mobility README and processed vector describe seven Uganda-side points of entry, static rather than time-varying data, totaling **30,500 mean passengers/week**:

`3,137 + 3,964 + 919 + 1,846 + 9,158 + 4,150 + 7,326 = 30,500`.

The largest listed corridors are Busunga (9,158/week), Mpondwe (7,326), Goli (4,150), and Vurra (3,964). The Uganda snapshot separately records 15 imported and 5 local cases, providing a realized cross-border precedent.

## 1. Reported numbers

The last four complete Sunday-aligned DRC increments available from the reliable daily series are:

- 2026-08-03 to 2026-08-09: cases `4381 - 3874 = 507`; deaths `2011 - 1751 = 260`.
- 2026-08-10 to 2026-08-16: cases `5021 - 4449 = 572`; deaths `2378 - 2061 = 317`.
- 2026-08-17 to 2026-08-23: cases `5584 - 5105 = 479`; deaths `2680 - 2420 = 260`.
- 2026-08-24 to 2026-08-30: cases `6100 - 5656 = 444`; deaths `2950 - 2715 = 235`.

The case sequence is noisy but remains high: 507, 572, 479, 444. The corresponding death-to-case ratios are approximately `.513, .554, .543, .529`; pooled arithmetic is `1072 / 2002 = .535`. The central forecast uses a rounded incident ratio near 0.53 and a mildly slowing high regime: DRC weekly reported cases **450, 440, 430, 420** and deaths **240, 235, 230, 225**.

DRC cumulative medians are running sums from the anchor: cases `6100+450=6550`, `+440=6990`, `+430=7420`, `+420=7840`; deaths `2950+240=3190`, `+235=3425`, `+230=3655`, `+225=3880`. Cumulative intervals are applied to the cumulative increment and never fall below the anchor. The bands widen by horizon and retain substantial upper tails for reporting shocks/backfill; the death bands remain consistent with a broad in-band CFR rather than forcing deaths to zero.

Uganda's case series has no new confirmed case after the 2026-06-21 increment to 20, and the 2026-07-28 snapshot remains at 20 cases and 2 deaths with zero active contacts under follow-up. Its central path is therefore zero new cases and zero new deaths at every horizon, with non-zero upper bounds because the snapshot is 40–61 days old at the forecast Sundays. This is a reported-count forecast, not a claim that no infections or delayed reports exist.

## 2. Turning points

For DRC, the recent weekly case increments declined from 572 to 479 to 444 after the 2026-08-10–16 peak in the available aligned slices, but the preceding slice was 507 and all four increments remain large. The case regime probabilities consequently retain continued-trend mass while assigning increasing point-in-time mass to plateau and peak-decline. The four regime probabilities at each horizon sum to one, and `any_substantial_change` is exactly the sum of plateau, peak-decline, and reacceleration.

The DRC case `any_substantial_change` probabilities are **0.56, 0.60, 0.63, 0.65** over +1 to +4; death probabilities are **0.44, 0.48, 0.52, 0.55**. Death change probability is lower at every horizon because deaths lag cases and are noisier as a leading indicator. The point-in-time probabilities are not required to be monotone.

Uganda's long sequence of zero reported incident cases supports high continued-trend probability for the present zero-reporting regime, but the stale snapshot leaves modest uncertainty for a renewed report. The case any-change probabilities are **0.18, 0.22, 0.26, 0.30**, while death any-change probabilities are **0.12, 0.15, 0.18, 0.22**, satisfying the death-not-greater-than-case constraint.

## 3. Spillover

Neighbour probabilities are structural, population-level estimates combining the active DRC source, the retained Uganda chain, the realized importation precedent, proximity, the static seven-POE border corridor data, and the repository's mixed control/preparedness evidence. South Sudan is highest among the neighbours because it is directly proximate and has the strongest published 12-week importation signal in the repository. Rwanda and Burundi are kept below their published 12-week probabilities over this four-week window. Other neighbours receive lower structural priors because the repository has no comparable country-specific four-week model output; these are explicitly prior-like rather than measured forecasts.

For every neighbour, imported-case and local-transmission probabilities are cumulative and non-decreasing; local transmission is below imported case. The aggregate values were calculated as `1 - product(1-p_i)` and rounded to three decimals. The aggregate imported-case path is **0.103, 0.198, 0.286, 0.366**; the local-transmission path is **0.023, 0.051, 0.092, 0.134**. At each horizon the aggregate is at least the largest neighbour probability and no larger than the sum of neighbour probabilities.

## 4. Present-state underreporting

The DRC case reporting-rate distribution is centered at **0.380** with a 50% interval of **0.280–0.500** and a 90% interval of **0.180–0.650**. This combines the repository's delayed detection, community mortality, contact-follow-up gap, access barriers, and explicit reported-versus-true burden discrepancy. Its complementary underreporting median is `1-.380=.620`; the factor is `1/.380=2.63`. Reciprocal endpoint arithmetic gives factor intervals **2.00–3.57** (50%) and **1.54–5.56** (90%).

For DRC deaths, the reporting-rate median is **0.480** (50% **0.360–0.600**, 90% **0.240–0.720**), giving underreporting `1-.480=.520` and factor `1/.480=2.08`. Death ascertainment is set somewhat higher than case ascertainment because death registration can be captured through community/death surveillance even when case confirmation is missed, but the uncertainty remains wide.

Uganda's higher completeness is supported by the flat case series, the national snapshot, and the recorded completed contact-follow-up indicators, but the old snapshot prevents narrow intervals. Case reporting is **0.720** (50% **0.580–0.840**, 90% **0.400–0.940**), so underreporting is `1-.720=.280` and the factor is `1/.720=1.39`. Death reporting is **0.780**, so underreporting is `.220` and the factor is `1/.780=1.28`. Uganda's underreporting medians are no greater than DRC's, as required. All complement and reciprocal rows use the same quantile ordering.

## 5. Recent-week late reporting

The current cohort is the Sunday ending 2026-08-30. The DRC cohort is treated as heavily right-truncated despite the latest cumulative row being present: the forecast is issued only two days after the cohort end and the repository documents backlog, incomplete ascertainment, access barriers, and surveillance delays. The central DRC case fraction unreported now is **0.750**, with incremental backfill **0.050, 0.030, 0.020, 0.010** at +1 to +4. Thus the residual is `0.750-(.050+.030+.020+.010)=.640`. For deaths, `0.680-(.050+.030+.020+.010)=.570`. Residuals are non-increasing and remain the same order as, or slightly above, the permanent underreporting medians rather than being added to them.

Uganda has no surveillance observation for the 2026-08-30 cohort because its latest snapshot is 2026-07-28. Its central case calculation is `0.520-(.120+.060+.035+.015)=.290`; its death calculation is `0.400-(.060+.025+.015+.010)=.290`. The faster central backfill is uncertain, so the intervals are wide. These late-reporting fractions are a recoverable delay estimate and are distinct from the present-state permanent undercount in section 4.

## Cross-deliverable reconciliation

1. Numbers and turning points agree: DRC weekly medians remain positive but gently decline, so continued-trend remains the largest single regime while plateau/peak-decline receive meaningful and rising probability. Uganda's zero median is paired with high continued-trend probability for the zero-reporting regime and wider upper bounds because the data are stale.
2. Numbers and underreporting agree: DRC receives substantially wider count bands than Uganda, and the case/death median path follows the data-derived pooled incidence ratio of about 0.535. Underreporting uncertainty is not converted into a deterministic extra count; it widens the forecast bands.
3. Late reporting and underreporting are separated: DRC +4 residuals of 0.640 (cases) and 0.570 (deaths), and Uganda residuals of 0.290 for both metrics, are reported as recoverable delay and not added to the present-state underreporting factors.
4. Late reporting and numbers agree: the large DRC current-cohort residual and the unobserved Uganda cohort motivate wide near-term intervals and caution against interpreting a recent dip as a confirmed turn.
5. Spillover uses the same affected set and DRC anchor as the other files. Sustained DRC incidence, Uganda's realized importation, and the listed border corridors raise the structurally closest neighbour probabilities; local transmission stays below importation. No pharmaceutical-driven decline is used.

## Output files and self-check

- [numbers CSV](/work/forecasts/all/numbers/2026-09-01.csv)
- [turning-points CSV](/work/forecasts/all/turning_points/2026-09-01.csv)
- [spillover CSV](/work/forecasts/all/spread/2026-09-01.csv)
- [underreporting CSV](/work/forecasts/all/underreporting/2026-09-01.csv)
- [late-reporting CSV](/work/forecasts/all/future_underreporting/2026-09-01.csv)

The five files carry the common forecast date and the shared country-specific anchors wherever applicable. Numbers have 16 rows per country, integer non-negative counts, cumulative values at least equal to anchors, and ordered intervals. Turning points have 40 rows per country, regime sums of one, and death change probability no greater than case change probability. Spillover has 8 rows per neighbour plus 8 aggregate rows, with cumulative ordering, local-transmission ≤ imported-case, and aggregate union bounds. Underreporting has 6 rows per country with coherent complements/reciprocals. Late reporting has 18 rows per country, ordered intervals, non-increasing residuals, and exact central backfill identities.
