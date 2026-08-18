# Current underreporting nowcast — 18 August 2026

## Scope, data cut, and definitions

This is a present-state nowcast of the **permanent ascertainment gap**: cases or deaths that will never enter the reported confirmed totals. It is not a forecast of future counts, a four-week projection, or a correction for ordinary reporting delay/backfill. `forecast_date` is 2026-08-18 and the frozen issue time is 2026-08-18T00:22:18Z.

I read the newest repository numerical series and metadata plus the 2026-08-12 full reasoning note and its prior CSV only as calibration context; I did not copy their estimates. Current-outbreak count inputs below are exclusively from the repository.

- **DRC — included:** `data/processed/DRC_numerical_data_daily.csv` has the newest internally consistent matched confirmed cumulative values on **2026-08-11**: **4,566 cases** and **2,128 deaths**. `data/processed/DRC_numerical_data_daily_metadata.json` independently identifies both series' latest valid values as 4,566 and 2,128 on that date. This is the DRC anchor.
- **Uganda — included:** `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json` give the latest dashboard snapshot, **2026-07-28**, as **20 cumulative confirmed cases** and **2 deaths**. The snapshot identifies five local cases and 15 imported cases, so Uganda is not a medevac-only inclusion. This is the Uganda anchor.
- **Excluded:** no other country has a repository series showing active/ongoing reported transmission. A country with only a single imported, recovered medevac case would be excluded.

The DRC rows dated 2026-08-12 through 2026-08-15 are not used for the anchor: their case field is `1` while death/recovery fields jump or shift (for example, 1 case and 1,726 deaths on 2026-08-12), contradicting the validated metadata and preceding cumulative series. They are treated as a fallback extraction/harmonization artifact rather than negative transmission or a new count source.

For every country and metric, `r = reported / true` is the reporting rate, `u = 1 - r` the underreporting rate, and `f = 1 / r` the underreporting factor.

## External context, benchmark, and quantile method

External sources are used only for high-level ascertainment context and a historical severity benchmark; they do not supply current-outbreak totals. The 2007–08 Uganda Bundibugyo outbreak investigation reported 39 deaths among 116 confirmed/probable cases (34%). A separate acute-case analysis found 17 deaths among 43 cases (40%) and cautioned that the observed proportion can depend on which cases surveillance detects. I use the 34–40% interval (midpoint 37%) as a deliberately uncertain, species-matched **CFR benchmark**, not as a fixed true CFR. Sources: [Wamala et al., *Emerging Infectious Diseases* (2010)](https://wwwnc.cdc.gov/eid/article/16/7/09-1525_article) and [MacNeil et al., *Emerging Infectious Diseases* (2010)](https://wwwnc.cdc.gov/eid/article/16/12/10-0627_article).

For qualitative DRC ascertainment context only, a WHO epidemiological summary describes widespread community transmission, many detections occurring at death, and surveillance constraints from geographic spread, staffing, trust, capacity, and insecurity; it also notes burial-capacity/community-acceptance challenges. These are direction-of-bias signals, not substitute count data or an extra numerical count correction: [WHO Weekly Epidemiological Record 101(30), 2026](https://www.who.int/publications/journals/weekly-epidemiological-record/wer101-30). WHO's June situation summary independently described disrupted surveillance and risk of lost/unidentified contacts in conflict-affected, mobile DRC populations, while describing Uganda's small outbreak as imported/secondary rather than documented community transmission: [WHO Disease Outbreak News, 1 July 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON612).

For each country-metric, one reporting-rate distribution is elicited:

`logit(r) ~ Normal(logit(m), sigma^2)`.

The output uses Normal z values -1.644854, -0.674490, 0, +0.674490, and +1.644854 for the 5th, 25th, 50th, 75th, and 95th percentiles. I transform the same unrounded distribution to `u` and `f`; as both decrease with `r`, their lower (upper) quantile comes from the upper (lower) quantile of `r`. Thus all three quantities are coherent transforms, rather than separate subjective distributions.

## Evidence synthesis and selected reporting-rate distributions

### DRC — anchor 2026-08-11

**CFR signal (case capture relative to death capture).** The observed confirmed CFR is `2,128 / 4,566 = 0.46605` (46.6%). Relative to the 37% midpoint benchmark, the directional identity `r_cases / r_deaths = 0.370 / 0.46605 = 0.79391` implies lower case than death capture if the benchmark is applicable. The selected medians are `r_deaths = 0.700` and `r_cases = 0.550`; their ratio is `0.550 / 0.700 = 0.78571`, close to the benchmark signal. The implied corrected-CFR check is `0.46605 × 0.550 / 0.700 = 0.36618` (36.6%), inside the broad historical 34–40% range. This is a cross-check, not an assumption that outcomes or surveillance are identical to 2007–08.

**Measured count-flow and harmonization signals.** The latest row with an investigation queue (2026-08-04) has 3,973 confirmed cases and 13,393 people under investigation: `13,393 / 3,973 = 3.37`. The queue is not added to the true-case total because it can contain ruled-out, duplicate, or later-resolved alerts, but it supports a substantial lower tail for case reporting. On the 2026-08-11 anchor, 570 people are in isolation, `570 / 4,566 = 12.5%` of the reported confirmed-case total. The malformed 12–15 August fallback rows described above and the earlier 2026-08-07 decline to 3,636/1,551 followed by resumption at 4,209/1,916 on 2026-08-08 show material count-harmonization uncertainty; this widens both distributions rather than being treated as transmission.

**Community deaths, access, and unmeasured channels.** The cited WHO summary directionally supports missed nonfatal cases (late death detection, broad geographic reach, staffing/capacity/trust/insecurity barriers) and missed deaths (community-death/burial challenges). The repository has no numerical community-death share, unsafe-burial share, contact-follow-up completion, testing delay/backlog, care-seeking/abscondment, or matched-list measure; no numerical add-on is made for them. These omissions make the death lower tail meaningful, while deaths retain higher median capture than cases because fatal events are more likely to generate alerts.

Selected distributions: **cases:** `m = 0.550`, `sigma = 0.900`; **deaths:** `m = 0.700`, `sigma = 0.950`.

- Cases reporting-rate percentiles (5th, 25th, 50th, 75th, 95th): 0.217602, 0.399783, 0.550000, 0.691622, 0.843042.
- Deaths reporting-rate percentiles (5th, 25th, 50th, 75th, 95th): 0.328426, 0.551450, 0.700000, 0.815787, 0.917580.

For context only, median implied true totals are `4,566 / 0.550 = 8,302` cases and `2,128 / 0.700 = 3,040` deaths. The 90% reporting limits imply 5,416–20,984 true cases and 2,319–6,479 true deaths. These are interpretations of the permanent current undercount, not forecasts of future infections, confirmations, or deaths.

### Uganda — anchor 2026-07-28

**CFR signal.** The reported confirmed CFR is `2 / 20 = 0.100` (10.0%), below the 34–40% benchmark. With only two recorded deaths, only five reported local cases, imported/secondary case mix, and no reliable outcome-comparability adjustment, direct inversion would imply a reporting rate above one and is invalid. The benchmark therefore does not reduce the selected case reporting median; it mainly supports retaining uncertainty rather than claiming perfect ascertainment.

**Measured surveillance signals.** The 2026-07-28 repository dashboard snapshot has `594 / 604 = 98.3%` verified alerts, `821 / 831 = 98.8%` contacts completing follow-up, zero active contacts, 2,482 persons tested, and 18 recoveries plus 2 deaths. These high-level count-flow measures support high, but not perfect, case ascertainment. They also support modestly higher death capture: a fatal event is less likely to leave no alert/contact trace than a nonfatal event.

**Access, community-death, and backlog signals.** The repository reports no community-death/unsafe-burial measure, testing delay/backlog, care-seeking/access/abscondment indicator, or independent matched-list estimate. The five local cases make direct completeness inference unstable. The 21-day gap from the 2026-07-28 anchor to the forecast date and the small denominator widen the low-reporting tails; neither is mechanically reclassified as permanent underreporting. The external WHO description of no documented community transmission is qualitatively consistent with high capture, but does not establish complete capture.

Selected distributions: **cases:** `m = 0.900`, `sigma = 0.900`; **deaths:** `m = 0.930`, `sigma = 0.950`.

- Cases reporting-rate percentiles (5th, 25th, 50th, 75th, 95th): 0.671914, 0.830642, 0.900000, 0.942906, 0.975340.
- Deaths reporting-rate percentiles (5th, 25th, 50th, 75th, 95th): 0.735766, 0.875002, 0.930000, 0.961854, 0.984470.

For context only, median implied true totals are `20 / 0.900 = 22.2` cases and `2 / 0.930 = 2.15` deaths. The 90% reporting limits imply 20.5–29.8 true cases and 2.03–2.72 true deaths. These are present-state permanent-undercount interpretations, not a count forecast.

## Output and self-check

Output: `forecasts/underreporting/2026-08-18_full.csv`.

- Exact required header; 12 data rows, six per country; no `horizon` or `days_from_anchor` fields.
- All unrounded reporting-rate quantiles are strictly in `(0,1]`; all underreporting-rate quantiles are in `[0,1)`; all underreporting factors are at least one.
- Cross-quantity coherence uses the same unrounded quantiles: `u = 1-r` and `f = 1/r`, with bounds reversed for the decreasing transforms. For example, DRC cases use reporting 90% bounds 0.217602 and 0.843042, yielding factor bounds `1 / 0.843042 = 1.186180` and `1 / 0.217602 = 4.595552`.
- Every row has `lo90 <= lo50 <= median <= hi50 <= hi90`. Rates are printed to three decimals and factors to two; identities hold within the specified rounding.
- Differences are data-linked: the DRC apparent-CFR signal, large investigation queue, isolation stock, reconciliation issues, and documented access/trust/insecurity context support lower and less certain capture, especially for cases. Uganda's alert verification/contact closure supports high capture, while small counts and unmeasured channels prevent a perfect-capture claim. Death medians exceed case medians in both countries, but DRC deaths retain a broad lower tail because community-death capture is not measured.
