# Present-state underreporting nowcast — 18 August 2026

## Scope, source discipline, and anchors

This is a country-specific nowcast of **permanent non-ascertainment** at the latest reliable national count for each country.  It is not a forecast of future cases, deaths, reporting backfill, transmission, regime, or spillover.  `forecast_date` is 2026-08-18 and the frozen issue time is 2026-08-18T00:22:18Z.

The included countries are **DRC** and **Uganda**, the supplied frame's countries with active/ongoing reported transmission.  A medically evacuated imported case in a third country is excluded: it is not domestic transmission there.

* **DRC anchor: 2026-08-11 — 4,566 confirmed cases and 2,128 confirmed deaths.** These are the latest internally coherent values in `data/processed/DRC_numerical_data_daily.csv`, corroborated by `data/processed/DRC_numerical_data_daily_metadata.json` (`latest_date` 2026-08-11 for both series).  Rows dated 12--15 August are not reliable for current counts: their case field is `1` while the death field moves independently, and the metadata explicitly marks them as an INSP fallback.  They are therefore not used to manufacture a later anchor.
* **Uganda anchor: 2026-07-28 — 20 confirmed cases and 2 deaths.** `data/processed/uganda/numerical_data_uganda_metadata.json` identifies 28 July as the dashboard as-of date; `data/processed/uganda/numerical_data_uganda_numerical_values.csv` gives the counts, 831 contacts ever listed, 821 completing follow-up, zero active contacts, 604 verified alerts and 2,482 persons tested.  The country-specific earlier anchor reflects source currency, not an imputed common date.

The qualitative evidence below is from `data/context-summaries/context_summary.json` and `data/spread-summaries/spread_summary.json`, which preserve their INSP, WHO and Africa CDC report histories.  No web count was used.  The only external calibration is WHO's high-level historical Bundibugyo case-fatality range of approximately 30--50% in the two prior outbreaks ([WHO Disease Outbreak News, 29 May 2026](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON605)).  It is a plausibility check, not an assumed true CFR or a substitute for surveillance data.

## Estimand and combination method

For each country and metric, let `r = reported / true` be the permanent reporting rate.  I elicited a single five-quantile distribution for `r` after jointly weighting the signals.  I did **not** multiply their implied penalties: alert, contact, access, community-death, and data-quality signals are correlated, and the repository provides no independent lists for a capture--recapture calculation.  The reported quantiles are `[p05, p25, p50, p75, p95]` of `r`.

The CSV quantities are exact monotone transforms of the same unrounded distribution: `underreporting_rate = 1-r` and `underreporting_factor = 1/r`; consequently their displayed lower and upper tails are reversed relative to the reporting-rate row.  The results estimate events that will never be captured, not late confirmations already in a processing queue.

## Evidence, arithmetic, and elicitation

### DRC

The observed confirmed CFR at the anchor is `2,128 / 4,566 = 0.4661` (46.6%).  The selected median rates imply a corrected-CFR diagnostic of `0.4661 × (r_case / r_death) = 0.4661 × (0.520 / 0.600) = 0.4039` (40.4%), inside WHO's broad 30--50% historical range.  This supports lower capture of cases than deaths, but CFR is not used as a stand-alone estimator.

**Cases.** The net direction is strongly toward lower case capture.

* The repository's 9 August national surveillance summary says that the apparent 82.7% follow-up rate applies only to contacts already listed: about eight contacts are listed per confirmed case versus an expected 40--60, yielding Africa CDC's estimated actual tracing coverage of **12--18%**.  Follow-up stayed below target on 12--15 August (84.2%, 82.6%, 83.2%, then 85.3%); Haut-Uele was 69.7%, then 61.8%, with four health zones missing on the final consolidated report.  This creates a material unseen-infection tail.
* Only 32.4% of confirmed infections had cumulatively been found through contact follow-up by 5 July, and field summaries describe insecurity, displacement/mobility, incomplete investigations, resistance, absconding and cases outside known chains.  Newly affected areas, intermittent provincial reporting and count harmonisation reinforce missed cases; the latter mainly widens uncertainty rather than being counted as backfill.
* Earlier sample/transport backlog and partial documentation are evidence of a detection gap but are not added separately on top of the contact signal, because they share causes.  The broad response and very large observed national count constrain the upper tail of underreporting.

Joint result: `r_case = [0.290, 0.400, 0.520, 0.650, 0.760]`, implying `4,566 / 0.520 = 8,781` true cases at the median (context only, not a count forecast).

**Deaths.** Deaths are more conspicuous, so their central capture is higher than cases, but they have an important permanent blind spot.

* The repository records **123/275 (44.7%)** validated suspected events as community deaths on 2 August, **102/289 (35.3%)** on 3 August, **79/282 (28.0%)** on 5 August and **89/443 (20.1%)** on 7 August.  Earlier values were also commonly around one third.  Detection at death, deaths occurring before admission, and disruption of burial teams (with INSP explicitly linking this to under-estimation) imply missed deaths and a broad low-reporting tail.
* The same remote access, insecurity, refusal around bodies, incomplete contact lists, weak alerts and harmonisation affect death capture.  Conversely, a death is more likely to generate a community alert than a nonfatal infection, so its median `r` is set above the case median.

Joint result: `r_death = [0.360, 0.490, 0.600, 0.720, 0.820]`, implying `2,128 / 0.600 = 3,547` true deaths at the median (context only).

### Uganda

The observed CFR is `2 / 20 = 0.100` (10.0%).  The historical CFR benchmark is deliberately not forced on this 20-case, two-death cohort: it cannot distinguish outcome differences from missed deaths and would manufacture deaths contrary to the direct surveillance evidence.

**Cases.** The net evidence supports high, but not perfect, capture.

* At the 28 July repository snapshot, 821/831 listed contacts had recorded completed follow-up (`98.8%`), no contacts remained active, 594 alerts were verified, and 2,482 persons had been tested.  The context summary further records closure of all contact lists in early July with no new linked case detected.  These facts support high reporting.
* The remaining `10/831 = 1.2%` contacts without a recorded completed follow-up, small count denominator, early non-specific presentation, and sustained trucking/informal cross-border movement leave a non-zero permanent blind spot.  The most recent reported case was a cross-border truck driver, so this uncertainty is not set to zero.

Joint result: `r_case = [0.700, 0.810, 0.890, 0.940, 0.975]`, implying `20 / 0.890 = 22.5` true cases at the median (context only).

**Deaths.** Enhanced death surveillance, closure of contacts, no active follow-up and the death's visibility support capture modestly higher than for cases.  The two-death denominator, a small residual cross-border/access blind spot, and the fact that no surveillance system justifies perfect ascertainment retain a lower tail.  Joint result: `r_death = [0.740, 0.850, 0.930, 0.965, 0.985]`, implying `2 / 0.930 = 2.15` true deaths at the median (context only).

## Validation

The CSV has the required header and **12 rows**: six per country.  Every reporting rate is in `(0,1]`, every underreporting rate is in `[0,1)`, and every factor is at least one.  For every country--metric group, all three rows derive from the same five reporting-rate quantiles, so `u = 1-r` and `f = 1/r` hold within the requested 3-decimal rate and 2-decimal factor rounding.  Each row has ordered bounds `lo90 <= lo50 <= median <= hi50 <= hi90`.

The country contrast follows the documented surveillance gap in DRC versus closed Uganda contact lists and its high alert/testing coverage.  The DRC case/death contrast follows the greater visibility of deaths while retaining the extensive community-death and unsafe-burial/access evidence.  The central uncertainties are permanently missed infections and deaths in hard-to-reach communities, especially DRC; they are distinct from known-event reporting lag and reconciliation.
