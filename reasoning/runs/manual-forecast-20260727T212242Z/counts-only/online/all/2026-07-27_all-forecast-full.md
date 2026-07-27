# Integrated 2026-07-27 Bundibugyo forecast (counts-only, online)

## Scope and source discipline

**Issue time:** 2026-07-27T21:22:44Z. **Frozen source commit:** `e75d169b634b586a52f02bfe843394b0b6bdab06`. This is a forecast of **reported confirmed** cases and deaths, not suspected, probable, or estimated true infections. The current workspace contains no `data/context-summaries`, `data/spread-summaries`, `data/npi-summaries`, `data/pharma-summaries`, or `data/web_research` directories, so they were unavailable and were not reconstructed from the internet.

The outbreak-count source is the frozen in-repository DRC series [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv), whose metadata identifies the authoritative INSP series and raw URLs: [confirmed cases](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [confirmed deaths](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), both frozen through 2026-07-25. Uganda counts are from the frozen [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv) and [`numerical values snapshot`](../data/processed/uganda/numerical_data_uganda_numerical_values.csv); its metadata reports dashboard-as-of 2026-07-21. I did not obtain any current-outbreak count from the web.

External material was used only for method/scientific constraints, accessed 2026-07-27: WHO's [Ebola fact sheet](https://www.who.int/news-room/fact-sheets/detail/ebola-disease) (24 April 2025; case-fatality range and the fact that approved vaccines/treatments are for Ebola virus, while other Ebola diseases have candidates under development), WHO's [Ebola outbreak toolbox](https://www.who.int/emergencies/outbreak-toolkit/disease-outbreak-toolboxes/ebola-and-marburg-virus-outbreak-toolbox) (updated July 2026; confirmed-case definition), and WHO's [contact-tracing guidance](https://www.who.int/publications/i/item/WHO-EVD-Guidance-Contact-15.1) (3 July 2015; 21-day follow-up and the importance of prompt detection/isolation). Thus the frame assumes no in-window BDBV pharmaceutical efficacy; it does not claim that none exists outside this frozen evidence.

The reproducible generation and checks are in [`tmp/build_all_forecast.py`](../tmp/build_all_forecast.py). Quantile bands are elicited scenario bands rather than a fitted mechanistic posterior: 50% uses 25th/75th and 90% uses 5th/95th-equivalent scenario quantiles, all on the reported-count scale.

## Shared frame

Forecast date is **2026-07-27**. The active/ongoing-transmission countries required by the task are **DRC** and **Uganda**. Their latest reliable separate anchors are DRC: **3,200 confirmed cases and 1,405 confirmed deaths, 2026-07-25**; Uganda: **20 confirmed cases and 2 confirmed deaths, 2026-07-21**. Sunday reporting horizons are +1 **2026-08-02**, +2 **2026-08-09**, +3 **2026-08-16**, +4 **2026-08-23**; days-from-anchor are respectively 8/15/22/29 for DRC and 12/19/26/33 for Uganda. The latest reporting-week cohort is Sunday **2026-07-26**. The spillover source label is `DRC;Uganda`; the fixed neighbours are Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, and Kenya.

For the DRC, reported weekly confirmed cases grew from 339 (5--12 July) to 460 (12--19 July) to 777 (19--25 July); 369 of the final week's 777 appeared on 22 July. Reported deaths increased 438 in the final week. This supports a rising reported central path but makes the last-week growth rate too backlog-sensitive to treat as a clean Rt estimate. The cumulative observed confirmed-death/case ratio is 1,405/3,200 = **43.9%**; its late-interval volatility is handled through broad bands and a lagged weekly death path rather than extrapolating the 22 July spike. Uganda has had 20 confirmed cases, 2 deaths, 15 imported cases, 5 local cases, zero active contacts and zero current admissions in its 21 July snapshot; the 1 reported case on 21 June makes a fully closed-chain assumption inappropriate, but the plateau is strong.

## Deliverable reasoning

### Numbers

DRC median new reported confirmed cases are 1,050, 1,150, 1,200 and 1,250 by reporting week; running increments produce cumulative medians 4,250, 5,400, 6,600 and 7,850. Median confirmed deaths are 410, 480, 530 and 560 (cumulatives 1,815, 2,295, 2,825, 3,385). The median incremental death-to-case ratio rises from 39.0% to 40.9%, compatible with the observed 43.9% cumulative ratio and a modest death lag. The first DRC case 90% band (500--1,800) deliberately includes a backfill unwind; later bands widen to 300--3,000.

Uganda's median has one reported confirmed case per week and zero deaths, but its one-week case 90% upper bound is 5 and its death upper bound is 2, avoiding false certainty from a zero series. Cumulatives are the anchor plus the running sum of every weekly-new quantile, exactly.

### Turning points

The DRC case median continues to grow, so continued trend/reacceleration jointly remain 78%, 73%, 68%, and 63% over +1..+4; peak/decline rises only from 10% to 19% as response and regression-to-the-mean have time to act. Death `any_substantial_change` is lower than the case value at each horizon (35/41/45/48% vs 42/48/52/55%), preserving the lag. Uganda's current plateau is encoded as its continued-trend endpoint regime (60% at +1 and 52% at +4); its risk is concentrated in reacceleration rather than an invented declining wave. All five reported probabilities are algebraically reconciled from the four exclusive components.

### Spillover

Individual importation priors are cumulative, rise by horizon, and use only a transparent structural geography/movement/readiness prior because no current spatial line list or corridor summary is mounted. The realized DRC-to-Uganda event is the reason both countries are sources; rising DRC counts lift nearby/shared-corridor priors most for Rwanda (5.5% to 17.0%), South Sudan (4.0% to 13.5%), Burundi and Tanzania. Local transmission is 30--37% of each importation probability, reflecting the WHO evidence that rapid detection, isolation, and contact follow-up can interrupt an imported chain. `ANY_NEIGHBOUR` is computed independently at each horizon as `1 - product(1-p_i)`, not summed.

### Current underreporting

This is a present-state ascertainment scenario distribution, not a conversion applied to the reported-count forecast. With DRC's 12,010 suspected cases under investigation and 773 in isolation at the DRC anchor, plus the 22 July reporting discontinuity, DRC case reporting is set at median 0.580 (90% 0.300--0.820), giving permanent underreporting 0.420 (0.180--0.700) and factor 1.72 (1.22--3.33). Death reporting is somewhat better (median 0.720), consistent with death ascertainment and the high reported CFR. Uganda's 2,482 persons tested and 821 completed contact follow-ups in its snapshot motivate a better but still uncertain median reporting rate of 0.780 for cases and 0.840 for deaths; hence Uganda underreporting is lower than DRC for both metrics.

### Recent-week late reporting

This cohort nowcast separates recoverable delay from the permanent undercount. For DRC cases, median 0.750 of the 26 July cohort is currently unreported; median 0.120/0.080/0.040/0.030 backfills in +1..+4 and 0.480 remains unreported after +4. DRC deaths: 0.700 initially unreported, 0.140/0.100/0.070/0.040 backfill, 0.350 residual. Uganda case and death median residuals are 0.220 and 0.170, respectively. The residuals are the same order as, and not below, the corresponding permanent-underreporting medians (0.420/0.280 DRC, 0.220/0.160 Uganda), so delayed reporting is not counted twice as an additional disease burden.

## Cross-deliverable reconciliation and checks

The high DRC rising-number path is aligned with continued/reacceleration being dominant and lifts spillover importation risks; the one-day 369-case discontinuity widens early number and late-reporting bands instead of forcing a reacceleration probability of one. Uganda's nearly flat reported path aligns with its plateau-as-current-regime and very low but nonzero weekly incidence, while its better ascertainment narrows (but does not collapse) count intervals. The deaths path is lower and lagged relative to cases, and death turning-point change probabilities never exceed case change probabilities. Underreporting is wider in DRC, and all four-week late residuals are comparable to or greater than permanent underreporting; numbers remain forecasts of *reported* counts, so these nowcasts inform uncertainty but are not added to reported medians.

The generator asserts: exact required row counts (32, 80, 80, 12, 36); ordered intervals; cumulative quantiles equal anchor plus running weekly-new quantiles; turning-point sums and death-change constraint; nondecreasing spillover and local <= importation; aggregate bounds; and late-cohort accounting at every stored quantile. It completed successfully for these files.
