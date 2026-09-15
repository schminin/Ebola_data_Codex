# 2026 Bundibugyo outbreak: complete all-forecast set

Forecast issue date: **2026-09-15**. Frozen source issue time: **2026-09-15T00:49:06Z**. Frozen source commit: **5f29e89228320ed3229b0a017fb1fe86389ee8e5**. This is a population-level forecast of *reported confirmed* surveillance counts and reporting uncertainty; no operational biological or clinical material was used.

## Shared frame and frozen evidence

- Affected countries: **DRC; Uganda**, as fixed by this run's affected-set definition. `source_countries` is consequently `DRC;Uganda` in the spread output.
- Reporting week-end: **Sunday**. The next four Sunday week-ends after the issue date are **2026-09-20, 2026-09-27, 2026-10-04, and 2026-10-11**.
- DRC anchor: **2026-09-12**, **7,200** cumulative confirmed cases and **3,475** cumulative confirmed deaths. Its horizon offsets are **8, 15, 22, 29 days**.
- Uganda anchor: **2026-07-28**, **20** cumulative confirmed cases and **2** cumulative confirmed deaths. Its horizon offsets are **54, 61, 68, 75 days**. This stale source endpoint is treated as uncertainty, not filled using web figures.
- Current late-reporting cohorts: DRC **2026-09-13** and Uganda **2026-07-26**, each the Sunday ending the latest reporting week represented in its source series.
- Neighbours: **Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya**.

All count figures above and in the CSVs trace to `data/processed/DRC_numerical_data_daily.csv`, `data/processed/DRC_numerical_data_daily_metadata.json`, `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`, read once for this pass. The DRC source rises from 6,604/3,175 on 2026-09-05 to 7,200/3,475 on 2026-09-12: **+596 cases and +300 deaths in seven days**. The corresponding 14- and 28-day changes are **+1,159/+564** and **+2,255/+1,150** (cases/deaths), yielding increment CFRs of **0.503, 0.487, and 0.510**, respectively. Uganda's in-repo series stays at 20 cases after 2026-06-21 and its latest numerical snapshot gives two deaths; its endpoint is 49 days before issue time, so its zero central path does not imply zero risk.

## Bounded external public-health context

1. WHO, [Disease Outbreak News, 10 September 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON617), accessed 2026-09-15. Used only for its high-level finding of sustained DRC transmission, geographic expansion, high reported CFR, delayed detection, and cross-border risk; it also warns that notification dynamics should not automatically be interpreted as instantaneous incidence.
2. WHO, [DRC 2026 Ebola outbreak situation page](https://www.who.int/emergencies/situations/ebola-outbreak---drc-2026), accessed 2026-09-15. Used only as qualitative context for insecurity, population movement, and humanitarian access as surveillance-uncertainty drivers. No external count was imported.
3. WHO Collaboratory, [Risk of Spread](https://who-collaboratory.github.io/ebola-resources/risk-of-spread/), accessed 2026-09-15. Used for the importation-versus-onward-transmission distinction and a qualitative regional risk ranking; absolute spillover probabilities below are this forecast's structural prior, not values copied from the page.
4. Nakiire et al., CDC MMWR, [Population Movement Patterns Among DRC, Rwanda, and Uganda](https://www.cdc.gov/mmwr/volumes/69/wr/mm6901a3.htm), 2020-01-10. Used solely as a population-level analogue that cross-border pathways are dynamic and affected by changing border conditions.

The prior file `reasoning/2026-09-08_all-forecast-full.md` and the read-only prior CSVs were consulted only for calibration comparison. The current artifacts were generated anew by `tmp/generate_forecasts.py` and checked by `tmp/validate_forecasts.py`.

## 1. Reported numbers

Output: `forecasts/all/numbers/2026-09-15_full.csv`.

The DRC central weekly case path is **600, 620, 640, 660**, preserving the high and modestly rising reporting regime rather than imposing a turning point. Cumulative case medians are therefore `7200 + (600, 1220, 1860, 2520) = 7,800, 8,420, 9,060, 9,720`. DRC death medians are **300, 310, 320, 330**, or cumulative medians **3,775, 4,085, 4,405, 4,735**; the weekly central CFR is about 0.50, within the 0.487–0.510 evidence window. The 90% DRC case bands widen from 280–980 at +1 to 180–1,580 at +4, and death bands from 125–520 to 90–880, capturing reporting delay, backlog, and trajectory uncertainty on increments before adding the anchor.

Uganda's median is zero new reported cases and deaths at every horizon, with non-zero upper bounds retained (case 90% upper bounds 2, 3, 4, 5 per week). Its cumulative case 90% upper bound reaches 34 by +4. These are reported-confirmed forecasts, not estimates of total infections.

## 2. Turning points

Output: `forecasts/all/turning_points/2026-09-15_full.csv`.

For DRC cases, `continued_trend` is **0.54, 0.50, 0.48, 0.47** across +1 to +4, with reacceleration fixed at **0.22** and peak-decline rising only from **0.09 to 0.13**. The still-growing number path is therefore reconciled with a continued high-notification regime and a material, but not dominant, possibility of a change. DRC death `any_substantial_change` is **0.42, 0.45, 0.47, 0.48**, at or below the corresponding case probabilities (0.46, 0.50, 0.52, 0.53), respecting the lagged death signal. Uganda's prolonged zero line makes continued trend dominant (cases 0.65 to 0.58; deaths 0.75 to 0.68), while the old endpoint preserves interior reacceleration probabilities rather than treating surveillance as complete.

## 3. Cross-border spillover

Output: `forecasts/all/spread/2026-09-15_full.csv`.

Each country probability is cumulative. At +4, imported-case probabilities range from **0.030** (Republic of the Congo and Zambia) to **0.105** (South Sudan), with Rwanda 0.090, Tanzania 0.085, Burundi 0.075, Kenya 0.070, Central African Republic 0.045, and Angola 0.035. This ordering weighs the active DRC reporting pressure, the realized DRC-to-Uganda precedent, regional movement corridors, and qualitative preparedness as a structural prior; it is not a claim of measured traveller-level risk. Local-transmission probabilities are conservatively set to 40% of each associated importation probability. Required independence aggregation gives `ANY_NEIGHBOUR` imported-case probabilities of **0.155, 0.280, 0.385, 0.444** and local-transmission probabilities of **0.065, 0.122, 0.169, 0.205**.

## 4. Present-state underreporting

Output: `forecasts/all/underreporting/2026-09-15_full.csv`.

The DRC case reporting-rate distribution is 0.520 median (90% interval 0.180–0.840), mapping exactly to underreporting of 0.480 (0.160–0.820) and a factor of 1.92 (1.19–5.56). DRC death reporting is set higher at 0.680 median (underreporting 0.320; factor 1.47), so the observed CFR is not incorrectly read as complete case ascertainment. The underreporting distributions combine the observed high CFR and delayed-detection context with uncertainty about access and backlog, rather than any operational response detail.

Uganda has higher median reporting rates: 0.820 cases and 0.900 deaths (underreporting 0.180 and 0.100). The older, flat reported series supports that central ordering, but its 90% bands remain broad because of its stale snapshot. Thus Uganda's underreporting is no greater than DRC's for either metric, while neither country is assigned implausible certainty.

## 5. Recent-week late reporting

Output: `forecasts/all/future_underreporting/2026-09-15_full.csv`.

For DRC's 2026-09-13 cohort, the median initially unreported fraction is **0.620** for cases and **0.550** for deaths. Case backfill medians of 0.050, 0.035, 0.020, 0.015 leave a +4 residual of **0.500**; death backfill medians of 0.050, 0.035, 0.020, 0.015 leave **0.430**. These residuals are the same order as, and exceed, the permanent underreporting medians (0.480 and 0.320), so the numbers' near-term bands are wide without double-counting delay as permanent undercount.

For Uganda's 2026-07-26 cohort, the median initial unreported fractions are 0.300 cases and 0.230 deaths. Four-week backfill totals are 0.080 in each metric, leaving residuals of **0.220** and **0.150**; these are again same-order as present-state underreporting. In every displayed quantile column, the CSV construction enforces `still_unreported_k = unreported_this_week − sum(late_report_1…k)` and a non-increasing residual.

## Cross-deliverable reconciliation and checks

1. **Numbers ↔ turning points:** The 600→660 DRC case median is consistent with continued-trend dominance and an explicitly non-zero reacceleration probability; it is not paired with a high peak-decline probability. Uganda's zero median is paired with dominant continued trend but not certainty because its source is stale.
2. **Numbers ↔ underreporting:** DRC has substantially broader ascertainment uncertainty and wide increment intervals. Its death central path uses the observed roughly 0.50 increment CFR and death reporting is higher than case reporting, so the high reported CFR is not used to assume perfect case capture.
3. **Late reporting ↔ underreporting:** DRC +4 residual fractions (0.500 cases, 0.430 deaths) and Uganda residuals (0.220, 0.150) are same-order as their permanent underreporting medians. Delay is treated as a recoverable cohort effect and not multiplied into the permanent factor.
4. **Late reporting ↔ numbers:** The incomplete current DRC Sunday cohort and its 0.620/0.550 median unreported fractions directly motivate wide +1 notification bands and a cautious reading of any short-term dip.
5. **Spillover ↔ rest:** Both CSVs use the same DRC-led issue-date frame, Sunday horizons, and `DRC;Uganda` source label. Continuing high DRC weekly reporting supports non-zero, increasing neighbour importation risk, while onward transmission remains below importation throughout.

`tmp/validate_forecasts.py` passed: headers and row counts; ordered intervals; integer non-negative numbers; anchor-plus-running-increment cumulatives; 40 turning-point rows per country with exclusive-regime sums and death-change bounds; 8 rows for every neighbour and aggregate event with cumulative and aggregate-probability bounds; exact underreporting transforms and Uganda≤DRC underreporting; and 18 late-reporting rows per country with residual identities. The shared `forecast_date`, country-specific anchors, Sunday horizon dates, and applicable `days_from_anchor` values agree across the artifacts.
