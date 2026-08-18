# Four-week reported-count forecast: Bundibugyo Ebola outbreak

Forecast date: **2026-08-18** (UTC). This artifact forecasts reported **confirmed** counts only, at country level. It is not an operational, clinical, laboratory, individual-level, curve-shape, spillover, or under-ascertainment forecast.

## Evidence and source dates

- Frozen source issue time: `2026-08-18T00:22:18Z`; frozen source commit: `f452e5bd3886c550a345dbefcae53b4c5e62c6cc`; task: `numbers`; mode: online; setting: counts-only.
- DRC numerical input: [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv). The final internally reliable jointly populated confirmed case/death row is **2026-08-11**, with 4,566 cases and 2,128 deaths. The subsequent 2026-08-12--15 rows have confirmed-case values of `1` while adjacent fields retain thousands-level totals, and the 2026-08-15 death value exceeds preceding counts by 2,066; these are not used as epidemiological observations. The input metadata is [`data/processed/DRC_numerical_data_daily_metadata.json`](../data/processed/DRC_numerical_data_daily_metadata.json). It records the published series URLs <https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv> and <https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv> (metadata checked **2026-07-17**; frozen series latest reliable date **2026-08-11**). The same metadata links the 2026-08-07 correction/anomaly to the INSP report dated **2026-08-07**: <https://insp.cd/sitrep-n085-mvebdb-07-08-2026/>.
- Uganda numerical inputs: [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv) and [`data/processed/uganda/numerical_data_uganda_numerical_values.csv`](../data/processed/uganda/numerical_data_uganda_numerical_values.csv), with provenance/date information in [`data/processed/uganda/numerical_data_uganda_metadata.json`](../data/processed/uganda/numerical_data_uganda_metadata.json). The supplied frozen dashboard snapshot is **2026-07-28**; it reports 20 cumulative confirmed cases, 2 cumulative deaths, no active contacts under follow-up, and no current admissions. No external dashboard URL is retained in the supplied metadata, and no web-derived outbreak count was substituted.
- The exact-setting prior solution [`prior_forecasts/numbers/2026-08-12_full.csv`](../prior_forecasts/numbers/2026-08-12_full.csv) and [`reasoning/2026-08-12_numbers-forecast-full.md`](2026-08-12_numbers-forecast-full.md) were read for calibration only. No prior forecast figure was copied as the current forecast.

No external epidemiological parameter, biological-method, clinical, or operational source was used. The forecast is based on the supplied surveillance counts and data-derived reporting-CFR arithmetic only.

## Frame and anchors

Affected countries are **DRC and Uganda**, per the run specification: Uganda remains included because a contained-but-not-closed chain counts, while recovered medevac-only cases are excluded. The weekly reporting week-ending is Sunday, verified against the supplied DRC Sunday observations (including 2026-08-02 and 2026-08-09) and the UTC calendar. The forecast week endings are **2026-08-23, 2026-08-30, 2026-09-06, and 2026-09-13**. `+0` is each anchor date and is not emitted.

| country | anchor date | confirmed cases | confirmed deaths |
|---|---:|---:|---:|
| DRC | 2026-08-11 | 4,566 | 2,128 |
| Uganda | 2026-07-28 | 20 | 2 |

The resulting `days_from_anchor` values are 12, 19, 26, and 33 for DRC, and 26, 33, 40, and 47 for Uganda.

## Forecast read and arithmetic

### DRC

The last two complete Sunday-to-Sunday increments were **540 cases and 270 deaths** (3,262/1,437 on 2026-07-26 to 3,802/1,707 on 2026-08-02) and **579 cases and 304 deaths** (3,802/1,707 to 4,381/2,011 on 2026-08-09). From 2026-08-08 to 2026-08-11 the case total rose 4,209 to 4,566 (+357 in 3 reporting days) and deaths rose 1,916 to 2,128 (+212). The 2026-08-07 decline to 3,636 cases and 1,551 deaths immediately before that rebound is treated as a reporting correction, not an epidemic decrease. The central weekly new-case path (**700, 720, 740, 760**) is therefore a modest continuation above the latest complete weekly level, rather than an unsupported turning point.

The anchor cumulative reported CFR is **2,128 / 4,566 = 46.6%**. Recent complete weekly death-to-case ratios are **270 / 540 = 50.0%** and **304 / 579 = 52.5%**; the last three reporting days are visibly noisier. The central death path (**400, 410, 420, 430**) corresponds to 57.1%, 56.9%, 56.8%, and 56.6% of central new cases. This lets deaths reflect the recent high reported death pace and reporting lag without assuming a biological mechanism. The central `+4` cumulative arithmetic is 4,566 + (700 + 720 + 740 + 760) = **7,486** cases and 2,128 + (400 + 410 + 420 + 430) = **3,788** deaths; its cumulative reported CFR is **50.6%**.

The 50% and 90% bands accumulate separately from the weekly-new quantiles, preserve ordered integer bounds, and widen at every horizon. The wide DRC tails reflect sparse/irregular reporting dates, the 2026-08-07 correction, and malformed values after the last reliable anchor. At the `+4` endpoints, the paired low and high 90% cumulative paths imply reported CFRs of 2,768/5,636 = **49.1%** and 5,768/11,266 = **51.2%**, respectively; they remain within the data-supported recent reporting-CFR range.

### Uganda

The supplied Uganda case series reports 20 cumulative confirmed cases on 2026-06-21 and zero new confirmed cases on every listed date through the 2026-07-28 snapshot. That snapshot also has 2 reported deaths, 18 recoveries, no current admissions, and zero active contacts under follow-up. Accordingly, all four weekly-new medians are zero for both metrics. Non-zero upper quantiles represent reporting and stale-data uncertainty only, not an assertion of resurgence.

Uganda's observed anchor reported CFR is **2 / 20 = 10%**. Its sparse series does not identify a stable lag or trend, so its tail is intentionally broad but internally constrained: the `+4` paired 90% cumulative endpoints are 13 deaths and 66 cases (19.7%), and the paired 50% endpoints are 6 and 30 (20.0%). These remain inside the deliberately broad 0--25% low-count reported-CFR calibration. The upper bounds are wider than the preceding solution because the frozen dashboard has not advanced since 2026-07-28.

## Method and self-check

This is a transparent, small-sample, quantile scenario forecast of **reported confirmed counts**. Weekly-new quantiles were selected from recent country-specific reporting dynamics; each cumulative quantile is the anchor plus the running sum of its matching weekly-new quantile. The generator is [`tmp/generate_numbers_forecast.py`](../tmp/generate_numbers_forecast.py).

The generator checks the exact 32-row structure (16 rows per country), required header, non-negative integer values, quantile ordering (`lo90 <= lo50 <= median <= hi50 <= hi90`), cumulative values at or above anchors, cumulative arithmetic, and non-decreasing 90% cumulative interval widths. It writes [`forecasts/numbers/2026-08-18_full.csv`](../forecasts/numbers/2026-08-18_full.csv).
