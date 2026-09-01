# Recoverable reporting-delay nowcast — 2026-09-01

## Scope and frame

This is a population-level estimate of **recoverable reporting delay/backfill** for one occurrence-week cohort. It is not a four-week incidence/count forecast and does not estimate permanent ascertainment. `unreported_this_week` is the fraction of the 2026-08-30 cohort absent from that week's report; `late_report_fraction` assigns the shares subsequently expected to arrive in the four following reporting weeks. `still_unreported_fraction` at +4 is the unresolved tail at that point, a bridge to—not an estimate of—permanent undercount.

The frozen issue time is 2026-09-01T00:41:05Z (source commit `fea3e23421d22c399e9c3d8f8cdb382975fb66c0`), and `forecast_date` is 2026-09-01. The latest Sunday-ended reporting week is **2026-08-30**. The active/ongoing-transmission countries specified for this task are **DRC and Uganda**; no medevac-only or single imported/recovered country is included. The usable country-specific anchors are **2026-08-28 (DRC)** and **2026-07-28 (Uganda)**. A common anchor would obscure the very different feed lags.

## Sources and reproducible method

All current-outbreak values came only from the frozen repository, inspected on 2026-09-01; no web outbreak count was used.

- `data/processed/DRC_numerical_data_daily.csv` and `data/processed/DRC_numerical_data_daily_metadata.json`. The metadata links the daily cumulative confirmed-case and confirmed-death sources to the [INRB-UMIE processed case series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv) and [death series](https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv), both current in this frozen bundle through 2026-08-28 (5,945 cases; 2,862 deaths). The metadata also preserves the 2026-08-30 INSP fallback URL, [Situation Report 108](https://insp.cd/sitrep-n108-mvebdb-30-08-2026/), but its parsed 39 cases / 44 deaths regress far below the valid cumulative series and are not used as an anchor.
- `data/processed/uganda/numerical_data_uganda_cases.csv`, `data/processed/uganda/numerical_data_uganda_numerical_values.csv`, and `data/processed/uganda/numerical_data_uganda_metadata.json`. The retained dashboard snapshot is dated 2026-07-28: 20 cumulative cases and 2 deaths. It is 33 days before the target week end, so it supplies no direct target-week observation.
- `reasoning/2026-08-25_future-underreporting-full.md` and `prior_forecasts/future_underreporting/2026-08-25_full.csv` were read only as prior calibration; no prior forecast values were copied.
- Method context only: McGough et al., [*Nowcasting by Bayesian Smoothing*](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1007735), published 2020-04-06 and accessed 2026-09-01. It motivates explicit, potentially time-varying report-by-delay probabilities and broad uncertainty when same-week reporting is low. The bundle has cumulative report-date totals, not a linked occurrence-date/report-date revision triangle, so a fitted delay model is not identifiable; these are evidence-elicited cohort PMFs, not fitted biological or clinical parameters.

`tmp/generate_late_reporting.py` writes `forecasts/future_underreporting/2026-09-01_full.csv` and verifies header, 36 rows, bounds, interval ordering, median accounting, and non-increasing cumulative remaining fractions.

## Reporting-dynamics evidence

**DRC.** Usable values during the target week are 5,656 / 2,715 on 24 August, 5,713 / 2,755 on 25 August, 5,794 / 2,786 on 26 August, and 5,945 / 2,862 on 28 August (cases / deaths). The four-day 24-to-28 change is +289 cases and +147 deaths, but there is no usable point for 27, 29, or the 30 August week end. The intervening extracted fallback values are manifestly non-cumulative (2,824 / 43 on 27 August, 2,911 / 61 on 29 August, and 39 / 44 on 30 August) and are excluded rather than treated as declines. Thus the target week has incomplete right-edge coverage despite a substantially more current stream than the prior run.

The delay shape is not merely a two-day calendar adjustment. The DRC series has repeated feed/revision discontinuities, including 4,120 cases on 6 August followed by 3,636 on 7 August; cases recorded as 1 on 12–14 August; and 2,128 deaths on 11 August followed by 1,726 on 12 August. More recently, the missing/broken days inside the target week show that an occurrence-week cohort can be re-expressed in later reports. Deaths receive greater immediate missingness and a longer tail than cases because their valid feed is less complete and their retrospective attribution is visibly more irregular.

**Uganda.** The case series stays at 20 from 21 June through the 28 July endpoint; the numerical snapshot has 2 deaths. It is therefore 33 days before the 30 August cohort and 35 days before this run's issue date. A flat, stale series cannot establish either zero current transmission or high completeness. That publication gap leads to near-complete current-week missingness, recovery spread through +2 to +4, very broad intervals, and a material unresolved tail. The bundle contains no later target-week update with which to infer a faster delay pattern.

## Delay PMFs, mapping, and arithmetic

Each component is a fraction of the week's true cohort. `P0` is the same-week reported share (`1 - unreported_this_week`); +1…+4 are incremental late-report fractions; `>+4` is the remaining fraction at the end of +4. Components in each row sum to 1.000.

| Country / metric | P0 | +1 | +2 | +3 | +4 | >+4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| DRC cases | 0.550 | 0.230 | 0.100 | 0.045 | 0.025 | 0.050 |
| DRC deaths | 0.450 | 0.270 | 0.120 | 0.065 | 0.035 | 0.060 |
| Uganda cases | 0.015 | 0.115 | 0.220 | 0.235 | 0.165 | 0.250 |
| Uganda deaths | 0.010 | 0.095 | 0.195 | 0.240 | 0.180 | 0.280 |

For example, DRC cases obey `0.450 = 0.230 + 0.100 + 0.045 + 0.025 + 0.050`; the corresponding cumulative remaining shares are 0.220, 0.120, 0.075, and 0.050. The same identities hold for every country/metric in the output, and the +1…+4 horizons end 2026-09-06, 2026-09-13, 2026-09-20, and 2026-09-27.

For a strictly scale-only DRC illustration, +289 cases and +147 deaths over the four observed calendar days (24–28 August) annualize to roughly 506 and 257 same-week report-date additions. Dividing by `P0` yields about 920 cases and 571 deaths, respectively. The PMFs would then correspond to approximately 212, 92, 41, and 23 late case reports (+1…+4; 46 still unresolved), and 154, 69, 37, and 20 late death reports (34 unresolved). These are conditional conversions for context—not forecasts—because report dates are not linked to occurrence dates and the target endpoint is missing. Uganda has no target-week observation suitable for this conversion; per 100 true cohort events, its PMFs imply 11.5/22.0/23.5/16.5 late cases and 9.5/19.5/24.0/18.0 late deaths.

## Uncertainty and checks

For DRC, it is uncertain whether the broken points reflect publication lag, parser failure, or a revision/format change; cumulative totals cannot allocate reported additions back to the occurrence week. Uganda's stale snapshot might reflect a reporting interruption, a quiet period, or both. Those limitations drive particularly wide Uganda and death intervals and avoid exact 0/1 endpoints.

The output has the exact requested header and 36 rows (18 per country). Every fraction lies in [0,1], every interval satisfies `lo90 <= lo50 <= median <= hi50 <= hi90`, each median satisfies `unreported_this_week = sum(late +1…+4) + still_unreported(+4)` to displayed precision, and each `still_unreported_fraction` is non-increasing. The +4 residual is explicitly an unresolved reporting-delay tail, not a permanent-undercount estimate.
