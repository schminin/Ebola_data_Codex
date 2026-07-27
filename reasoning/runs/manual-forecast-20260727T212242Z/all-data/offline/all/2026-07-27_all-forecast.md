# 2026-07-27 combined offline forecast: 2026 Bundibugyo outbreak

## Scope, frozen evidence, and shared frame

This is an offline forecast issued on **2026-07-27** from the frozen repository evidence only (issue time `2026-07-27T21:22:44Z`; source commit `e75d169b634b586a52f02bfe843394b0b6bdab06`). No prior `reasoning/2026-07-27_all-forecast.md` was present to use as a prior.

I read these repository inputs once and used them across all five outputs:

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv` for reported national counts and operational indicators.
- `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json` for status, transmission, data quality, movement, response and pharmaceutical evidence.
- `data/web_research/acceptance_summary.json`, `effectiveness_summary.json`, `other_findings_summary.json`, and `flexible_summary.json` for acceptance, contact-tracing effectiveness, WHO's reported scale discrepancy, realised DRC-to-Uganda spread, and supporting context.

The shared forecast frame is deliberately common to every output carrying those fields:

| Item | Value |
|---|---|
| Forecast date | 2026-07-27 |
| Common anchor date | 2026-07-25 |
| Reporting week end | Sunday |
| Current week ending | 2026-07-26 |
| +1, +2, +3, +4 ends | 2026-08-02, 2026-08-09, 2026-08-16, 2026-08-23 |
| Days from anchor | 8, 15, 22, 29 |
| Affected countries | DRC; Uganda |
| Neighbours assessed | Republic of the Congo, Central African Republic, South Sudan, Rwanda, Burundi, Tanzania, Zambia, Angola, Kenya |

DRC's authoritative numerical series ends on 25 July at **3,200 reported confirmed cases and 1,405 reported confirmed deaths**. Uganda's latest national numerical row is 21 July, unchanged at **20 reported confirmed cases and 2 deaths**; it is carried to the common 25 July anchor rather than inventing a country-specific issue date. This is consistent with the spread summary: Uganda's last confirmed case was 21 June, its last patient was discharged 16 July, and the chain was silent but still in its 42-day countdown rather than closed. The DRC anchor is reported confirmed counts; the Uganda anchor is also reported confirmed counts. France's medevac-only imported case is excluded from the affected set.

The pharmaceutical summary reports a DRC PARTNERS therapeutic trial and a separately described vaccine trial, but no in-window efficacy outcome. I therefore gave neither a pharmaceutical-driven decline in the central path.

## Observed arithmetic and baseline

The DRC confirmed-case series gives 1,624 on 5 July, 1,963 on 12 July, 2,423 on 19 July and 3,200 on 25 July. Thus:

- 5--12 July: `1,963 - 1,624 = 339` cases in seven days.
- 12--19 July: `2,423 - 1,963 = 460` cases in seven days, a `460 / 339 - 1 = 35.7%` increase in the weekly increment.
- 19--25 July: `3,200 - 2,423 = 777` in six reported days; its seven-day equivalent is `777 × 7 / 6 = 906.5`.

The final increment includes the exceptionally large 22 July addition (`2,905 - 2,536 = 369`) and follows a series explicitly described as provisional, incomplete in the latest reporting week and subject to laboratory/reclassification harmonisation. I therefore treat it as a mixture of true expansion and catch-up, not proof that the one-day rate will persist. Still, the new active health zones (including Adja through 25 July), five active provinces/48 health zones, low contact-follow-up (75.6% in Ituri; 64.8% in Haut-Uélé) and response disruption mean that simple flattening would be unsupported.

The anchor reported CFR is `1,405 / 3,200 = 0.4391` (43.9%). Recent same-date increment ratios were higher—`198 / 339 = 58.4%` for 5--12 July, `248 / 460 = 53.9%` for 12--19 July, and `438 / 777 = 56.4%` for the incomplete 19--25 July period—so these are not clean onset-cohort CFRs. The death forecast therefore lags cases and uses a moderated 45--48% reported incremental CFR: central weekly ratios are `430/900 = 47.8%`, `500/1,100 = 45.5%`, `610/1,350 = 45.2%`, and `675/1,500 = 45.0%`. Across the four central weeks it is `2,215 / 4,850 = 45.7%`, close enough to the reported anchor CFR while allowing delayed mortality.

## 1. Reported numbers

The DRC central weekly reported-confirmed case path is **900, 1,100, 1,350, 1,500**, giving cumulative totals **4,100, 5,200, 6,550, 8,050**. The central death path is **430, 500, 610, 675**, giving **1,835, 2,335, 2,945, 3,620**. Cumulative interval bounds were constructed on the increment, not on the total: for example, +2 DRC cases have 50% cumulative bounds `3,200 + 700 + 780 = 4,680` and `3,200 + 1,100 + 1,450 = 5,750`; their 90% bounds are `3,200 + 450 + 450 = 4,100` and `3,200 + 1,450 + 1,950 = 6,600`.

Uganda's modal reported path is no new case or death through all horizons, but every near-zero new-count interval retains a positive upper tail. This avoids declaring the silent chain ended and captures reintroduction from the growing DRC source. Its cumulative median remains 20 cases/2 deaths; its uncertainty tail increases with horizon.

## 2. Turning points

For DRC cases at +1, the mutually exclusive endpoint regime probabilities are continued growth 0.52, reacceleration 0.20, plateau 0.16 and peak/decline 0.12, so `any substantial change = .20 + .16 + .12 = .48` and `.52 + .48 = 1.00`. The +4 case row has greater reacceleration probability (0.30) than peak/decline (0.10), matching the increasing central weekly path. Death `any substantial change` is 0.38, 0.41, 0.44 and 0.47 for +1..+4, each below its case counterpart (0.48, 0.50, 0.54, 0.56), because mortality responds with a lag.

Uganda's current regime is silent/contained rather than growing. Its case continued-trend probability declines from 0.73 to 0.58 as the DRC exposure window lengthens, while reacceleration rises from 0.08 to 0.20. Death regime-change probabilities are below case values at each corresponding horizon. These are endpoint classifications: a temporary importation that is again contained is represented as plateau, not peak/decline.

## 3. Cross-border spillover

The location evidence identifies Ariwara as a strategic South Sudan/Uganda border location, describes mining and commercial mobility toward Uganda, and documents the realised DRC-to-Uganda importations. It also records Uganda's intensified official/unofficial-crossing screening, patrols and transport restrictions, while WHO's context assessment remains High for Uganda reintroduction and for land-border countries. I therefore put the largest four-week imported-case probability on South Sudan (0.240), followed by Rwanda (0.170); local-transmission probabilities are lower throughout. Lower values for remote western/southern neighbours are structural movement/proximity priors constrained by the same evidence, rather than claims of direct recent exportations.

`ANY_NEIGHBOUR` is calculated independently for each event and horizon as `1 - product(1 - p_i)`, using the nine country values in the CSV. For imported case at +4, this gives 0.614; for local transmission it gives 0.271. The corresponding +1, +2 and +3 aggregate imported probabilities are 0.192, 0.348 and 0.486, and local probabilities are 0.065, 0.126 and 0.190. They are non-decreasing, exceed the largest constituent probability, and remain below the constituent sums.

## 4. Present-state underreporting

For DRC cases, the WHO scale signal recorded in `other_findings_summary.json` is two to four times official figures. Its direct reporting-rate conversion is `1/4 = .25` to `1/2 = .50`; I use a deliberately broad .200--.550 90% range and a median `1/3 = .333`, hence median underreporting `.667` and factor `1/.333 ≈ 3.00`. The internally linked quantiles are explicit: reporting-rate `.280/.400` maps to factor `1/.400 = 2.50` / `1/.280 = 3.57`, and the 90% endpoints map to 1.82 and 5.00. The higher case uncertainty is also supported by only 32.4% of confirmed infections found through follow-up, delayed/limited diagnostics, insecurity, resistance to swabbing/burials and low alerts.

Deaths are given a modestly better DRC median reporting rate (.380) than cases (.333), but remain poorly captured: 65.4% of deaths in 13--19 July occurred outside designated centres, while community-death and post-mortem resistance continues. Uganda's medians (.850 cases, .880 deaths) are intentionally much more complete, supported by the contained 20-case episode, zero active contacts in the numerical row, and extensive surveillance/entry screening; their underreporting rates (.150/.120) are below DRC's.

## 5. Recent-week late reporting

The cohort is the Sunday ending **26 July**, a reporting week still truncated at the DRC 25 July anchor. DRC's central case delay identity is exactly `.880 = .070 + .060 + .040 + .030 + .680`; the same identity for deaths is `.820 = .040 + .040 + .030 + .030 + .680`. The large initial missing fractions reflect the documented incomplete week, multi-day confirmation/transport delays, recent response-workforce disruption, and the 22 July catch-up artefact. The residual is non-increasing and by +4 (.680 cases/.680 deaths) is the same order as the permanent underreporting nowcast (.667/.620), so short-delay recovery is not counted a second time as permanent ascertainment.

For Uganda the analogous case identity is `.300 = .060 + .040 + .025 + .015 + .160`; the death identity is `.240 = .040 + .030 + .020 + .020 + .130`. These are substantially smaller than DRC but leave a positive residual because the country remains in surveillance countdown, not formally closed. Wide uncertainty intervals reflect the zero-count numerator and the lack of a new Uganda reporting day after 21 July.

## Cross-deliverable reconciliation and checks

- **Numbers ↔ turning points:** DRC's rising 900→1,500 weekly median is paired with modestly more probability of continued growth/reacceleration than plateau/decline, not an imposed peak. Uganda's zero median is paired with high continued containment but an increasing non-zero reacceleration tail.
- **Numbers ↔ underreporting:** DRC's two-to-fourfold external scale signal, delayed detection and high community-death share motivate broad and widening reported-count intervals; numbers remain explicitly reported-confirmed, not adjusted-to-true counts. Death paths use the observed reported CFR rather than the larger unreported burden.
- **Late reporting ↔ underreporting:** DRC late residuals and permanent undercount are comparable but distinct quantities. The near-term DRC case range is deliberately broad because as much as .880 of the most recent cohort may be unreported at issue time.
- **Spillover ↔ the rest:** the rising DRC path, active border-adjacent transmission and prior Uganda importation elevate South Sudan/Rwanda/Uganda-corridor risks; Uganda's contained status and border controls keep the central new-case count at zero and local-transmission probabilities below importation probabilities.

Manual structural checks completed: numbers have 16 rows per country, integer non-negative counts, ordered intervals, and cumulative central/bound paths equal anchor plus running new-count paths; turning points have 40 rows per country with each regime partition and any-change identity satisfied; spread has eight rows for each of nine neighbours plus eight aggregate rows, non-decreasing cumulative values and exact aggregate-product values; underreporting has six coherent transform rows per country; late reporting has 18 rows per country with central delay identities and monotone residuals. Headers match the requested schemas, and all shared dates/days are identical wherever carried.
