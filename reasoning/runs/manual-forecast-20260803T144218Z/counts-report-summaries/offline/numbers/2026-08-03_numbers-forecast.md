# Four-week reported-count forecast — 2026-08-03

## Scope and forecast frame

This is an offline forecast of **reported, laboratory-confirmed cumulative and weekly-new counts** only. `forecast_date` is 2026-08-03, supplied in the run context. The reporting weeks end on Sunday: the first Sunday on/after the Monday issue date is 2026-08-09, followed by 2026-08-16, 2026-08-23 and 2026-08-30. `+0` is each country's anchor date; all cumulative forecast values equal the anchor plus the running sum of the corresponding weekly-new values (for the median and each interval endpoint).

The task framing requires DRC and cross-border Uganda. The latest spread summary calls DRC active, but calls Uganda ended following the Ministry of Health declaration on 2026-07-28. Uganda is nevertheless retained as instructed; its zero median therefore forecasts no further reported cases or deaths, while its positive upper tail represents reported reintroduction or delayed detection, not a claim of current domestic transmission. Germany and France are excluded because their entries are medevac-only or silent imported episodes, not ongoing transmission in the task scope.

No prior `reasoning/<date>_numbers-forecast.md` or prior forecast CSV was present in the mounted repository paths.

## Evidence read and anchors

| Country | Anchor (date) | Confirmed cases | Confirmed deaths | Primary numerical source and reconciliation |
|---|---:|---:|---:|---|
| DRC | 2026-08-01 | 3,748 | 1,657 | `data/processed/DRC_numerical_data_daily.csv`, whose final row is the embedded INSP fallback for the 1 August national sitrep. `data/processed/DRC_numerical_data_daily_metadata.json` identifies it as INSP report 79 and repeats both values. This national source is preferred to aggregate summaries. |
| Uganda | 2026-07-28 | 20 | 2 | `data/processed/uganda/numerical_data_uganda_numerical_values.csv` and its metadata identify the Uganda dashboard/MoH snapshot as of 28 July; `data/processed/uganda/numerical_data_uganda_cases.csv` also remains at 20 on that date. |

The DRC spread evidence (`data/spread-summaries/spread_summary.json`) says the national outbreak remained active through 31 July, with 74 new confirmed cases across Ituri, North Kivu and Haut-Uélé in the final cited daily report; Ituri alone had 49 and North Kivu 22. The same file says Uganda's last confirmed case was 21 June and cites an Africa CDC report that Uganda's Ministry of Health declared its outbreak over on 28 July. That authoritative status explains the disparate central forecasts and does not change the user-specified country set.

Qualitative sources read were `data/context-summaries/context_summary.json`, `data/spread-summaries/spread_summary.json`, `data/npi-summaries/npi_summary.json`, and `data/pharma-summaries/pharma_summary.json`. DRC's near-term uncertainty is increased by resistance to isolation and safe burial, mistrust, and insecurity described in the context summary, alongside ongoing geographic spread. It is moderated, but not reversed, by 80.1% contact follow-up (13,988 of 17,472), 19 diagnostic laboratories/testing units, continuing screening and isolation, and 1,050 reported beds with 690 occupants on 1 August in the NPI/pharma summaries. The expanding diagnostic system and the very large 22 July case increment mean the observed curve mixes transmission with ascertainment/reporting effects. Uganda's summaries document completed 21-day contact follow-up and border screening, which supports the zero median; active DRC transmission and cross-border movement justify a non-zero 90% tail.

## Numerical read, arithmetic, and central paths

All calculations below are simple differences of the processed cumulative confirmed series. DRC weekly case increments, ending 5, 12, 19 and 26 July, were:

* `1,963 - 1,624 = 339`
* `2,423 - 1,963 = 460`
* `3,262 - 2,423 = 839`
* The final partial interval was `3,748 - 3,262 = 486` over six days (26 July–1 August), equivalent to `486 × 7 / 6 = 567` per seven days.

The 839 weekly increment contains the single 369-case report on 22 July, after a substantially smaller preceding daily increment, so it is not extrapolated as an unconstrained growth rate. The central DRC case path is instead a rounded persistence path around the recent 339–839 range and the 567/week partial-week rate: **600, 625, 650, 675** new reported cases. This is a slight upward drift rather than an unsupported turning point.

The matching DRC death differences are:

* `719 - 521 = 198`
* `967 - 719 = 248`
* `1,437 - 967 = 470`
* `1,657 - 1,437 = 220` over six days, or `220 × 7 / 6 = 257` per seven days.

The observed all-period reported confirmed CFR is `1,657 / 3,748 = 0.442` (44.2%). The four recent interval CFR reads are `198/339 = 58.4%`, `248/460 = 53.9%`, `470/839 = 56.0%`, and `220/486 = 45.3%`. Allowing for the reporting/death lag, the central death path is **280, 300, 320, 340**; its cumulative increment CFRs are `280/600 = 46.7%`, `580/1,225 = 47.3%`, `900/1,875 = 48.0%`, and `1,240/2,550 = 48.6%`, which sit between the all-period result and the recent paired reads.

Uganda's processed cases file shows one reported case on 21 June followed by zero new reported cases each recorded day through 28 July, and the numerical snapshot gives `2 / 20 = 10.0%` reported confirmed CFR. Thus its central weekly-new paths are **0, 0, 0, 0** for cases and deaths. The Uganda 90% cumulative-increment upper paths are 5, 12, 21, 33 cases and 1, 2, 4, 6 deaths. Paired at their upper endpoints, the implied incremental CFRs are `1/5 = 20.0%`, `2/12 = 16.7%`, `4/21 = 19.0%`, and `6/33 = 18.2%`: a deliberately conservative integer tail around the observed 10.0%, rather than an assumed external disease CFR. A delay/revision can cause weekly endpoint bands not to preserve a one-to-one death/case quantile pairing; the cumulative tail is the CFR consistency check.

## Intervals and checks

For DRC, weekly-new 50% and 90% bands widen with lead time to accommodate reporting noise, partial final-week observation, active multi-province transmission and response-access uncertainty. Cumulative endpoints are constructed as the running sums of those weekly increment endpoints plus the anchor. For Uganda, the 50% band is zero for much of the horizon because the outbreak was declared over, while the upper 90% band deliberately grows rather than collapsing to zero. All output values are non-negative integers, and every row uses ascending quantiles (`lo90 <= lo50 <= median <= hi50 <= hi90`).

Manual CSV audit: the file has the required header and 32 data rows: 16 each for DRC and Uganda (2 metrics × 2 types × 4 horizons). DRC cumulative medians are 3,748 plus 600, 1,225, 1,875 and 2,550; DRC cumulative death medians are 1,657 plus 280, 580, 900 and 1,240. Uganda cumulative medians remain at their anchors. All cumulative medians and lower bounds are at least their anchors, interval widths are non-decreasing in cumulative lead time, and the DRC central cumulative CFR remains within the data-supported 44.2–58.4% observed range.
