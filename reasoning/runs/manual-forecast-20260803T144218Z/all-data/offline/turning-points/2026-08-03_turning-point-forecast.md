# Turning-point forecast — 3 August 2026

## Scope, date convention, and evidence

This offline, repository-only forecast is for the probability that the **reported** case or death curve has a different *net regime* at each Sunday endpoint than at its current anchor. It forecasts neither counts nor true burden, spillover, or under-ascertainment. `forecast_date` is the supplied run date, 2026-08-03. The newest AfroWHO situation-report dates represented in `data/context-summaries/context_summary.json` and `data/spread-summaries/spread_summary.json` are Sundays (including 5, 12, 19, and 26 July); therefore the next four Sunday week-endpoints after the issue date are 9, 16, 23, and 30 August.

I read `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`; `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`; the current context, spread, NPI, and pharmaceutical summaries; all four `data/web_research/*_summary.json` files; `data/processed/README_bdbv2026_mobility_data.md`; and the cross-border PoE readme/vector in `data/raw/bdbv2026_mobility_data`. I also read `reasoning/2026-07-28_turning-point-forecast.md` and `prior_forecasts/turning_points/2026-07-28.csv` as calibration priors only, and did not copy their estimates.

The requested country outputs are **DRC** and **Uganda**. The newest spread summary records DRC active on 31 July (74 new confirmed cases in five provinces) and is unambiguously in scope. It also records that Africa CDC said Uganda declared its outbreak over on 28 July. I retain Uganda because the task explicitly defines the current cross-border country as Uganda; its rows must be interpreted as *post-declaration reintroduction surveillance*, not a claim of ongoing domestic transmission. France is excluded: its single imported/recovered case had no secondary transmission and its five flight contacts completed follow-up. Germany is likewise excluded as an evacuated individual under specialist treatment, not a domestic transmission chain.

## Anchors and manual numerical read

| Country | Reliable anchor and source | Cases | Deaths | Four endpoints (lead from anchor) |
|---|---|---:|---:|---|
| DRC | 2026-08-01 INSP fallback in `DRC_numerical_data_daily.csv` / metadata | 3,748 | 1,657 | 9 Aug (8 d), 16 Aug (15 d), 23 Aug (22 d), 30 Aug (29 d) |
| Uganda | 2026-07-28 dashboard snapshot in both Uganda processed files / metadata | 20 | 2 | 9 Aug (12 d), 16 Aug (19 d), 23 Aug (26 d), 30 Aug (33 d) |

### DRC — decelerating but still positive reported growth

**Cases.** The cumulative series gives 2,344 on 18 July, 3,200 on 25 July, and 3,748 on 1 August. Weekly additions are `3,200 − 2,344 = 856` and `3,748 − 3,200 = 548`; the week-on-week ratio is `548 / 856 = 0.64`, a material deceleration but not a plateau. Across 18 July–1 August, the cumulative ratio is `3,748 / 2,344 = 1.599`; hence `r = ln(1.599) / 14 = 0.469 / 14 = 0.0335 day⁻¹`, doubling time `= ln(2) / 0.0335 = 20.7 days`, and the 14-day generation-time Rt proxy is `exp(14 × 0.0335) = exp(0.469) = 1.60`. For the latest seven days, `r = ln(3,748 / 3,200) / 7 = 0.158 / 7 = 0.0226 day⁻¹`, doubling time `0.693 / 0.0226 = 30.7 days`, and proxy `exp(14 × 0.0226) = 1.37`. The anchor regime is therefore **slowing growth**, not yet a reported plateau.

**Deaths.** Corresponding cumulative deaths are 930, 1,405, and 1,657. Weekly additions are `1,405 − 930 = 475` then `1,657 − 1,405 = 252`; their ratio is `252 / 475 = 0.53`. Over 14 days, `1,657 / 930 = 1.782`; `r = ln(1.782) / 14 = 0.578 / 14 = 0.0413 day⁻¹`, doubling time `0.693 / 0.0413 = 16.8 days`, and Rt proxy `exp(0.578) = 1.78`. In the last seven days, `r = ln(1,657 / 1,405) / 7 = 0.165 / 7 = 0.0236 day⁻¹`, doubling time `0.693 / 0.0236 = 29.4 days`, and proxy `exp(14 × 0.0236) = 1.39`. Thus deaths are also **decelerating but increasing**. They lag infections by roughly 1–3 weeks and are not a contemporaneous transmission measure.

The slowing reported curve creates a plausible near-four-week plateau or peak/decline pathway, particularly with 13,988 of 17,472 contacts seen under follow-up (80.1%) and 98.1% of 266,159 travellers screened on 1 August (`npi_summary.json`). Capacity reached 1,050 reported beds with 690 occupants, or 65.7% overall occupancy, on 1 August (`pharma_summary.json`). Countervailing forces are substantial: follow-up is below the 95% target (with 66.7% Haut-Uélé and 66.2% Tshopo), only 32.4% of confirmed infections came through contact follow-up, 62.8% of deaths in 20–26 July occurred outside designated treatment centres, and one of 13 planned Haut-Uélé laboratories was operational on 30 July (`context_summary.json`). North Kivu had 128.4% bed occupancy and severe IPC gaps; refusals, insecurity, weak diagnostics, payment-related response disruption, and essential-medicine shortages remain documented in the context, effectiveness, acceptance, pharmaceutical, and other-findings summaries.

The report-date curve is especially confounded: authorities attributed late-July newly identified infections to improved detection/testing (`effectiveness_summary.json`), and the context summary describes incomplete surveillance/reporting (including 40.6% Ituri burial-pillar reporting and 50% Tshopo PoE/control reporting on 1 August). Therefore a short apparent DRC plateau or peak in reported totals could be a detection/backfill or reporting-completeness artifact rather than a biological turn. Conversely, a reacceleration remains credible because the spread summary records active transmission, including a fresh Kalunguta re-introduction, and poor coverage leaves chains undetected.

### Uganda — silent post-declaration series; reacceleration is the meaningful change

The Uganda daily case series is 20 cumulative cases on 21 June and remains 20 with zero new cases on every supplied date through 28 July; `20 − 20 = 0` additional cases over 37 calendar days. The 28 July numerical snapshot has 2 deaths, zero admissions, zero active contacts, 831 contacts ever listed, and 821 completing 21-day follow-up. Fourteen-day changes in cumulative cases and deaths are zero. Thus weekly ratios (`0/0`), r, doubling/halving time, and an Rt proxy are **not estimable** at zero incidence; the reported state is silent.

The most important upward force is cross-border exposure: WHO’s 26 July assessment in `context_summary.json` calls Uganda’s reintroduction risk High because DRC transmission persists along major mobility corridors. The static PoE vector has seven mapped Uganda-bound crossings totalling 4,357 mean daily and 30,500 mean weekly passengers; it is not contemporaneous, complete, or a time series, so it is used only as an exposure prior. The counterweight is completed contact follow-up, zero active contacts/admissions, and documented Ugandan pre-established treatment facilities, trained teams, and pre-positioned supplies. The official end declaration and no-change numerical series dominate: reacceleration receives a small but non-zero probability, with a still smaller probability for a death-regime change because deaths would normally lag a case recurrence.

## Endpoint probabilities

At every endpoint, `any_substantial_change = plateau + peak_decline + reacceleration` and `continued_trend = 1 − any_substantial_change`; these relationships are exact in the CSV at displayed precision. Categories are endpoint comparisons with the anchor, not the cumulative chance of ever changing during the interval, so no monotonicity constraint was imposed. Death-change probabilities are no greater than the matched case-change probabilities.

| Country / metric | +1: continued / any (plateau, peak-decline, reacceleration) | +2 | +3 | +4 |
|---|---|---|---|---|
| DRC cases | .76 / .24 (.10, .09, .05) | .69 / .31 (.11, .13, .07) | .62 / .38 (.13, .17, .08) | .57 / .43 (.13, .21, .09) |
| DRC deaths | .81 / .19 (.08, .07, .04) | .73 / .27 (.10, .11, .06) | .67 / .33 (.11, .15, .07) | .62 / .38 (.12, .18, .08) |
| Uganda cases | .95 / .05 (.01, .01, .03) | .93 / .07 (.01, .01, .05) | .90 / .10 (.01, .02, .07) | .88 / .12 (.01, .02, .09) |
| Uganda deaths | .97 / .03 (.01, .01, .01) | .95 / .05 (.01, .01, .03) | .93 / .07 (.01, .01, .05) | .91 / .09 (.01, .01, .07) |

## Leading indicators and uncertainty

For DRC, prioritize onset- and confirmation-date incidence in parallel with report dates; delayed confirmations/revisions; contact follow-up completeness; cases arising from known contacts; alert investigation and laboratory turnaround; admissions, occupancy and out-of-facility deaths; safe-burial reporting; staff-payment/strike resolution; and new health-zone introductions. For Uganda, prioritize border investigations, new admissions and active contacts, plus date of detection for any new case. The core uncertainty is that the DRC reported trajectory combines real transmission, expanded detection, delayed investigation, incomplete reporting, and changing isolation capacity. An uncorroborated short plateau/peak should be regarded primarily as a reporting artifact until supported by onset-based, contact, mortality, and facility indicators.
