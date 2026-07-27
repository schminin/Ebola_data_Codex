# Reconciled full forecast set — 27 July 2026

**Issue time:** 2026-07-27T21:22:44Z. **Frozen source commit:** `e75d169b634b586a52f02bfe843394b0b6bdab06`. This is a forecast of **reported confirmed** cases and deaths, not a forecast of suspected or inferred true burden. The run has no same-setting prior reasoning file mounted, so no prior forecast was copied.

## Sources and shared frame

All current-outbreak counts and qualitative evidence came from the frozen repository, read once for the common frame:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`: INSP-derived DRC daily cumulative confirmed series; latest 25 July was 3,200 cases and 1,405 deaths.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and its metadata: Uganda dashboard snapshot as of 21 July, 20 cumulative confirmed cases and 2 deaths. It records 15 imported and 5 local cases, zero current admissions, and 821 contacts completing follow-up.
- `data/{context,spread,npi,pharma}-summaries/`: DRC active transmission in five provinces/48 health zones through 25 July; continued active nodes at the DRC–Uganda/South Sudan corridor; Uganda's last confirmed case dated 21 June and its 42-day countdown; operational constraints, response measures and trial status.
- `data/web_research/{effectiveness_summary,acceptance_summary,other_findings_summary}.json`: 75.6%/83.7%/64.8%/90.9% contact follow-up in the named DRC provinces, resistance to safe burial and care seeking, response-worker disruption, and the repository-recorded WHO assessment that true DRC scale could be two to four times official figures. These are evidence signals, not replacement outbreak totals.

The external-method reading was deliberately limited to official WHO material and did **not** add outbreak counts. WHO's [Ebola disease fact sheet](https://www.who.int/news-room/fact-sheets/detail/ebola-disease) (24 April 2025) supplies the historic 25–90% Ebola-CFR context and says licensed products are not approved for BDBV; the [WHO BDBV Disease Outbreak News](https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON607) (June 2026) supports the high regional-risk, mobility and readiness framing; and WHO [temporary recommendations](https://www.who.int/news/item/22-05-2026-first-meeting-of-the-ihr-emergency-committee-regarding-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo-and-uganda-2026-temporary-recommendations) (22 May 2026) inform the distinction between importation and onward transmission. The calculation/output script is `tmp/generate_all_forecasts.py`; it contains the stated scenario quantiles and self-checks and does not download or alter input data.

Affected countries are **DRC and Uganda**: Uganda is still a contained but not closed chain, whereas France/Germany medical evacuations are excluded. Country anchors are DRC 25 July (3,200 cases; 1,405 deaths) and Uganda 21 July (20; 2). The common forecast week-endings are Sunday 2, 9, 16 and 23 August; `current_week_ending` for delayed-reporting cohorts is Sunday 26 July. Thus DRC has 8/15/22/29 days from anchor and Uganda 12/19/26/33; those country-specific dates/days are held unchanged everywhere they appear. The spillover source frame uses the most recent common DRC data date, 25 July, and `DRC;Uganda`; the neighbour set is Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola and Kenya.

## 1. Reported-number forecast

The DRC series increased from 1,963 cases/719 deaths on 12 July to 2,423/967 on 19 July and 3,200/1,405 on 25 July. That is 460 cases in the preceding seven-day comparison and 777 in the following six calendar days (about 907 per seven days); the latter includes a visible 22 July confirmation/backlog step, so it is not taken literally as an exponential daily rate. The central weekly reported-case path is consequently 1,000, 1,200, 1,450 and 1,700, yielding cumulative medians 4,200, 5,400, 6,850 and 8,550. The central death path is lagged and 470, 570, 690 and 820; its 2,550 four-week increment divided by the 5,350 case increment is 47.7%, close to the observed 43.9% cumulative CFR while remaining plausible under the WHO historic context. The 90% cumulative DRC case increment grows from 600–1,600 at +1 to 2,700–9,900 at +4, explicitly widening for reporting, access and regime uncertainty.

Uganda remains centrally at zero new reported cases/deaths each week, so its cumulative medians remain 20/2. Its upper bands remain non-zero (cases +1 to +14 by +4 at 90%; deaths +1 to +3), reflecting continued exposure during the no-new-case countdown rather than declaring the episode ended.

## 2. Turning points

DRC case `continued_trend` is 0.60, 0.55, 0.51 and 0.48 at +1 through +4; the complement is decomposed into plateau (0.14–0.15), peak/decline (0.09–0.13) and reacceleration (0.17–0.24). This admits a material chance that intensified control or reporting normalization changes the endpoint while keeping reacceleration meaningful because active spread has reached new areas and response constraints persist. Death `any_substantial_change` (0.36, 0.41, 0.45, 0.48) is never above the paired case probability, consistent with the lagged death path.

Uganda treats the silent episode as its present regime: continued-trend probability falls from 0.66 to 0.54 as the forward importation window grows, with reacceleration the principal change mode. Its death change probability is again no greater than the case probability. In every row, the four exclusive regimes sum to one through `continued_trend + any_substantial_change = 1` and `any_substantial_change = plateau + peak_decline + reacceleration`.

## 3. Cross-border spillover

These are cumulative four-week probabilities of at least one **confirmed** importation and of an importation generating at least one onward generation. South Sudan (0.08, 0.13, 0.18, 0.22 imported) and Kenya (0.06, 0.10, 0.14, 0.18, displayed to two decimals) are highest because the active DRC–Uganda border corridor, trucking/mobility, and the realized DRC-to-Uganda event elevate exposure; CAR, Rwanda and Tanzania are the next tier. Local-transmission values are deliberately much lower (for example South Sudan 0.015 to 0.060), reflecting detection/preparedness as a reducing structural prior, but do not assume perfect control. `ANY_NEIGHBOUR` is calculated, before display rounding, as `1 − product(1 − p_i)` separately for each event; it is bounded by the largest country probability and the sum and is non-decreasing.

## 4. Present-state underreporting nowcast

For DRC cases, the coherent reporting-rate distribution is 0.42 median (0.25–0.65 90%), an underreporting factor of 2.38 (1.54–4.00); this triangulates the repository's two-to-four-times signal with weak tracing, delayed laboratory/data integration, access/security limitations and community deaths. DRC death reporting is better at 0.58 median (0.34–0.82), because fatal events are more visible, and the implied median true CFR is approximately `0.439 × 0.42 / 0.58 = 0.318`, rather than treating the observed CFR as biological severity alone. Each underreporting rate and factor is the exact monotone transform of its reporting-rate quantiles, not an independently elicited interval.

Uganda's corresponding median reporting rates are 0.82 (cases) and 0.88 (deaths), with wide but materially smaller underreporting than DRC. This is consistent with completed contact follow-up and containment, while preserving imperfect detection under continuing cross-border exposure.

## 5. Recent-week late reporting

The 26 July cohort is right-truncated: for DRC cases, 0.760 (0.550–0.920) of that week's true cases is currently unreported, with median recoverable additions of 0.070, 0.040, 0.030 and 0.020 across the next four reporting weeks. The median residual is therefore `0.760 − (0.070 + 0.040 + 0.030 + 0.020) = 0.600`, comparable to and slightly above the permanent case underreporting median 0.580; it avoids counting every delay as permanent omission. The DRC death cohort has a 0.640 current fraction and a 0.440 +4 residual, likewise comparable with its 0.420 present-state underreporting median.

Uganda has lower delayed fractions (case 0.330 now and 0.200 residual at +4; death 0.250 and 0.130), but the values are kept wide because the reporting dashboard itself is last dated 21 July. For every metric and quantile, `unreported_this_week = sum(late_report_fraction +1..+4) + still_unreported_fraction(+4)` exactly before CSV rounding; residuals are non-increasing.

## Cross-deliverable reconciliation and checks

The increasing DRC number median is consistent with continued trend/reacceleration dominating peak/decline, and its wide fan is driven by both the high DRC ascertainment uncertainty and 0.760 current-week right truncation. The death path is lagged and uses a roughly 48% increment CFR; the differing case/death ascertainment distributions recover a roughly 32% median true CFR, avoiding a contradiction between numbers and underreporting. Uganda's flat central numbers align with its majority continued silent-regime probability, while non-zero upper tails and reacceleration probability preserve the spillover/importation risk. Spillover is elevated by the same active DRC expansion and DRC–Uganda precedent but stays below certainty and treats local transmission as conditional and lower than importation.

`tmp/generate_all_forecasts.py --validate-existing` checks all row totals (32 numbers, 80 turning-point, 80 spread, 12 nowcast-underreporting and 36 delay rows), interval ordering, cumulative anchors, regime identities, the death-versus-case change constraint, spillover bounds, and late-report identities. The five CSVs use the requested headers and all shared-frame dates/offsets are consistent for each country/source frame.
