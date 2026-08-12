# Bundibugyo outbreak full forecast — 2026-08-12

## Scope and shared frame

This is a non-actionable, population-level forecast of reported confirmed counts, turning-point regimes, cross-border probabilities, present-state reporting completeness, and recent-week reporting delay. Frozen issue time: `2026-08-12T15:46:48Z`; source commit: `59a55cc42b97df638d8a414001e7f8b1fd45199b`; setting: counts-only. No operational biological or clinical material was searched, used, or transformed.

Affected set: **DRC and Uganda**. Sunday horizons: **2026-08-16, 2026-08-23, 2026-08-30, 2026-09-06**. Anchors: DRC **2026-08-10**, **4449 cases/2061 deaths**; Uganda **2026-07-28**, **20 cases/2 deaths**. Days from anchor are DRC **[6, 13, 20, 27]** and Uganda **[19, 26, 33, 40]**. Recent cohorts: DRC week-ending **2026-08-09**; Uganda week-ending **2026-07-26**. Neighbours: **Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya**. No BDBV vaccine or therapeutic is assigned in-window efficacy in this frame, so no pharmaceutical-driven decline is imposed.

## Sources and handling

* DRC counts: `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`; the metadata reports the 2026-08-10 latest source value 4,449 cases/2,061 deaths. The 2026-08-07 downward row (3,636/1,551) is treated as a reporting correction because later values catch up.
* Uganda counts: `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`; the supplied snapshot ends 2026-07-28 at 20/2.
* Prior calibration only: `prior_forecasts/all/*/2026-08-03_full.csv`; no matching prior reasoning file was present.
* WHO Weekly External Situation Report 02, data 2026-05-24, notes delayed laboratory testing/confirmation: [WHO](https://www.afro.who.int/countries/democratic-republic-of-congo/publication/ebola-bundibugyo-virus-disease-outbreak-0), accessed 2026-08-12.
* WHO Weekly External Situation Report 11, data 2026-07-26, describes sustained DRC transmission and continuing regional-spread risk along mobility corridors: [WHO](https://www.afro.who.int/countries/democratic-republic-of-congo/publication/ebola-bundibugyo-virus-disease-outbreak-3), accessed 2026-08-12.
* WHO Disease Outbreak News 2026-06-19 documents the DRC-linked imported/secondary Uganda precedent used for spillover context: [WHO DON](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON608), accessed 2026-08-12.

Generation script: `tmp/generate_forecasts.py`.

## Numbers and turning points

DRC Sunday-to-Sunday reported increments for weeks ending 2026-07-19, 07-26, 08-02, and 08-09 were cases/deaths **460/248, 839/470, 540/270, and 579/304**. The central case path holds the latest high level near **575, 600, 625, 650** weekly new cases; deaths are **265, 275, 285, 295**, using the anchor reported CFR **2061/4449 = 0.463** with a lagged, slightly lower central weekly ratio. The wide DRC bands reflect the correction/backfill and present underreporting. Uganda has had no new supplied confirmed case after 2026-06-21 and stays at 20/2 centrally; upper bounds remain non-zero for a small-chain possibility.

DRC case continued-trend remains the largest regime, but any-change rises with horizon because the weekly sequence is volatile; plateau, peak-decline, and reacceleration partition that uncertainty. Death any-change is no greater than case any-change because deaths lag cases. Uganda continued-trend means persistence of the current near-zero regime; plateau is the main change alternative and reacceleration remains low. Regimes are endpoint classifications and need not be monotone across horizons.

## Spillover

Importation is highest for Rwanda, Burundi, Tanzania, and South Sudan, reflecting the eastern/northern DRC-Uganda interface; Kenya is lower but linked through Uganda. Central African Republic and Republic of the Congo are lower-probability land-border routes, with Zambia and Angola lowest in this four-week frame. These are rare-event structural priors calibrated to the realized DRC-to-Uganda precedent and WHO mobility-corridor risk context, not outbreak counts from the web. Local-transmission probabilities are below importation because an imported case need not produce an onward generation. `ANY_NEIGHBOUR = 1 - product(1-p_i)` and satisfies the required max/sum bounds.

## Underreporting and late reporting

Central present-state reporting rates are DRC **0.58 cases/0.67 deaths** and Uganda **0.80/0.86**; implied underreporting is DRC **0.42/0.33** and Uganda **0.20/0.14**, with wide 90% intervals and exact reciprocal factor transforms. The Uganda underreporting distribution is lower because its supplied chain is flat and has stronger follow-up signals, while DRC shows a material cumulative correction and backlog signal.

For the DRC 2026-08-09 cohort, current unreported fractions are **0.780 cases/0.740 deaths**; +4 residuals are **0.430/0.350**, close to permanent underreporting and not double-counted. Uganda's older 2026-07-26 cohort is **0.220/0.150** unreported now and leaves **0.200/0.139** at +4. In every case the displayed median identity is exact: current unreported equals four incremental late fractions plus the +4 residual; residuals decrease by horizon. Large DRC near-term late-report fractions widen numbers and make the 08-07 dip non-diagnostic.

## Cross-deliverable coherence

Numbers and turning points agree: DRC medians stay high and roughly level-to-rising, so continued trend/reacceleration dominate over peak decline; Uganda medians remain zero, so continued near-zero trend dominates. DRC's wider underreporting and late-reporting intervals are reflected in wider numbers bands, while deaths remain tied to a reported CFR around 0.46 with a lower latent interpretation from the case/death ascertainment gap. +4 late residuals are same-order as present underreporting. Spillover uses the same affected set and anchors and is highest on borders connected to the active eastern interface. All five outputs use the same forecast date, horizon dates, anchors, and country frame; all required interval, count, regime, probability, transform, residual, cumulative, and aggregate constraints are checked after generation.

The five paths are written under `forecasts/all/` and are mutually coherent.
