"""Generate and validate the 2026-08-25 reported-count forecast artifact."""
from __future__ import annotations

import csv
from datetime import date
from pathlib import Path

ROOT = Path("/work")
OUT = ROOT / "forecasts/numbers/2026-08-25_full.csv"
REASONING = ROOT / "reasoning/2026-08-25_numbers-forecast-full.md"
FIELDS = [
    "forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
    "type", "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90",
]

# Weekly-new scenario quantiles selected from the frozen, country-specific series.
# Each vector is [median, lo50, hi50, lo90, hi90] for horizons +1 through +4.
SCENARIOS = {
    "DRC": {
        "anchor": ("2026-08-20", {"cases": 5375, "deaths": 2557}),
        "weekly": {
            "cases": [(630, 500, 800, 350, 1100), (640, 470, 930, 280, 1370),
                      (650, 440, 1060, 240, 1670), (660, 420, 1200, 210, 2020)],
            "deaths": [(340, 260, 440, 180, 610), (345, 240, 510, 150, 760),
                       (350, 220, 590, 130, 930), (355, 210, 680, 120, 1130)],
        },
    },
    "Uganda": {
        "anchor": ("2026-07-28", {"cases": 20, "deaths": 2}),
        "weekly": {
            "cases": [(0, 0, 2, 0, 8), (0, 0, 3, 0, 13),
                      (0, 0, 4, 0, 19), (0, 0, 5, 0, 26)],
            "deaths": [(0, 0, 0, 0, 1), (0, 0, 1, 0, 2),
                       (0, 0, 2, 0, 4), (0, 0, 3, 0, 6)],
        },
    },
}
WEEK_ENDINGS = ["2026-08-30", "2026-09-06", "2026-09-13", "2026-09-20"]


def make_rows():
    rows = []
    for country, spec in SCENARIOS.items():
        anchor_date, anchors = spec["anchor"]
        anchor_day = date.fromisoformat(anchor_date)
        running = {metric: [0, 0, 0, 0, 0] for metric in anchors}
        for metric in ("cases", "deaths"):
            for index, (week_end, new) in enumerate(zip(WEEK_ENDINGS, spec["weekly"][metric]), 1):
                days = (date.fromisoformat(week_end) - anchor_day).days
                new_row = dict(zip(("median", "lo50", "hi50", "lo90", "hi90"), new))
                rows.append({
                    "forecast_date": "2026-08-25", "anchor_date": anchor_date,
                    "days_from_anchor": days, "country": country, "metric": metric,
                    "type": "new", "horizon": f"+{index}", "horizon_date": week_end,
                    **new_row,
                })
                running[metric] = [a + b for a, b in zip(running[metric], new)]
                cumulative = [anchors[metric] + value for value in running[metric]]
                cumulative_row = dict(zip(("median", "lo50", "hi50", "lo90", "hi90"), cumulative))
                rows.append({
                    "forecast_date": "2026-08-25", "anchor_date": anchor_date,
                    "days_from_anchor": days, "country": country, "metric": metric,
                    "type": "cumulative", "horizon": f"+{index}", "horizon_date": week_end,
                    **cumulative_row,
                })
    return rows


def validate(rows):
    assert len(rows) == 32
    assert set(rows[0]) == set(FIELDS)
    expected = {country: 16 for country in SCENARIOS}
    for country, count in expected.items():
        assert sum(row["country"] == country for row in rows) == count
    for row in rows:
        values = [row[name] for name in ("lo90", "lo50", "median", "hi50", "hi90")]
        assert all(isinstance(value, int) and value >= 0 for value in values)
        assert values == sorted(values), row
        if row["type"] == "cumulative":
            assert row["median"] >= SCENARIOS[row["country"]]["anchor"][1][row["metric"]]
    for country in SCENARIOS:
        for metric in ("cases", "deaths"):
            prior_width = -1
            cumulative = [r for r in rows if r["country"] == country and r["metric"] == metric and r["type"] == "cumulative"]
            new = [r for r in rows if r["country"] == country and r["metric"] == metric and r["type"] == "new"]
            for c_row, n_row in zip(cumulative, new):
                width = c_row["hi90"] - c_row["lo90"]
                assert width >= prior_width
                prior_width = width
                h = int(c_row["horizon"][1:])
                for column in ("median", "lo50", "hi50", "lo90", "hi90"):
                    expected_value = SCENARIOS[country]["anchor"][1][metric] + sum(r[column] for r in new[:h])
                    assert c_row[column] == expected_value


def write_reasoning():
    REASONING.parent.mkdir(parents=True, exist_ok=True)
    REASONING.write_text("""# Four-week reported-count forecast: Bundibugyo Ebola outbreak

Forecast date: **2026-08-25** (UTC). This artifact forecasts reported **confirmed** cumulative and weekly-new counts only, at country level. It is not a forecast of curve-shape change, spillover, or under-ascertainment, and contains no operational, clinical, laboratory, or individual-level material.

## Evidence and source dates

- Frozen source issue time: `2026-08-25T00:24:36Z`; frozen source commit: `ba6be5703853bc3ad61de0b043758df6e326a461`; task: `numbers`; mode: online; setting: counts-only.
- DRC numerical input: [`data/processed/DRC_numerical_data_daily.csv`](../data/processed/DRC_numerical_data_daily.csv), provenance in [`data/processed/DRC_numerical_data_daily_metadata.json`](../data/processed/DRC_numerical_data_daily_metadata.json). The metadata records the published case and death series at <https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_cases__daily.csv> and <https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/data/insp_sitrep/processed/insp_sitrep__national_cumulative_confirmed_deaths__daily.csv>; both end at **2026-08-20** in the frozen data (metadata checked 2026-07-17). The 2026-08-22 fallback report is recorded as <https://insp.cd/sitrep-n0100-mvebdb-22-08-2026/> (report date **2026-08-22**), but its 2,642 cases/2,065 deaths contradict the preceding cumulative series and is not used as an anchor.
- Uganda numerical inputs: [`data/processed/uganda/numerical_data_uganda_cases.csv`](../data/processed/uganda/numerical_data_uganda_cases.csv) and [`data/processed/uganda/numerical_data_uganda_numerical_values.csv`](../data/processed/uganda/numerical_data_uganda_numerical_values.csv), with snapshot/provenance date in [`data/processed/uganda/numerical_data_uganda_metadata.json`](../data/processed/uganda/numerical_data_uganda_metadata.json). Its frozen dashboard snapshot is **2026-07-28**, showing 20 cumulative confirmed cases and 2 cumulative deaths.
- The earlier same-setting reasoning artifact [`reasoning/2026-08-18_numbers-forecast-full.md`](2026-08-18_numbers-forecast-full.md) and prior solution [`prior_forecasts/numbers/2026-08-18_full.csv`](../prior_forecasts/numbers/2026-08-18_full.csv) were reviewed for calibration only; no earlier forecast values were copied.

No web figure or external epidemiological parameter was used: current-outbreak counts come solely from the frozen repository inputs. The source URLs above are provenance links from repository metadata, rather than supplementary outbreak-count inputs.

## Frame and anchors

Affected countries are **DRC and Uganda**, as specified for this run: Uganda remains included because a contained-but-not-closed chain counts, while recovered medevac-only cases are excluded. The weekly reporting week-ending is Sunday, verified from the UTC calendar. The four week endings on or after the forecast date are **2026-08-30, 2026-09-06, 2026-09-13, and 2026-09-20**. `+0` is the anchor date and is not emitted.

| country | anchor date | confirmed cases | confirmed deaths |
|---|---:|---:|---:|
| DRC | 2026-08-20 | 5,375 | 2,557 |
| Uganda | 2026-07-28 | 20 | 2 |

The resulting `days_from_anchor` values are 10, 17, 24, and 31 for DRC, and 33, 40, 47, and 54 for Uganda.

## Forecast read and arithmetic

### DRC

The reliable DRC rows after the earlier correction/noise show 4,566 cases and 2,128 deaths on 2026-08-11, 4,945/2,325 on 2026-08-15, 5,105/2,420 on 2026-08-17, 5,290/2,516 on 2026-08-19, and 5,375/2,557 on 2026-08-20. Thus the joint anchor rose **809 cases and 429 deaths in 9 days** from 2026-08-11: approximately 629 and 334 per seven days. The last complete Sunday-to-Sunday increase before the malformed period was 579 cases and 304 deaths (2026-08-02 to 2026-08-09). The central weekly-new case path (**630, 640, 650, 660**) therefore continues the observed recent reporting pace without adding a turning point; the central death path (**340, 345, 350, 355**) follows the recent reported death pace.

The anchor reported CFR is **2,557 / 5,375 = 47.6%**. The 2026-08-11--20 increment ratio is **429 / 809 = 53.0%**. Central weekly death-to-case ratios are 54.0%, 53.9%, 53.8%, and 53.8%, allowing for reporting lag while remaining close to this recent count-derived relationship. At +4, central cumulative arithmetic is 5,375 + (630 + 640 + 650 + 660) = **7,955** cases and 2,557 + (340 + 345 + 350 + 355) = **3,947** deaths, a 49.6% cumulative reported CFR.

Rows with impossible cumulative reversals are treated as reporting artifacts: cases equal `1` on 2026-08-12--14 and 2026-08-16, and the later 2026-08-22 fallback is below the previous cumulative totals. The wide, growing DRC tails reflect these anomalies, irregular reporting dates, and right-edge incompleteness. At +4, matched 90% low and high cumulative endpoints yield 3,137/6,455 = **48.6%** and 5,987/11,535 = **51.9%**, respectively; both retain an in-band reported CFR.

### Uganda

The supplied Uganda case series remains at 20 cumulative confirmed cases from 2026-06-21 through its 2026-07-28 endpoint. The associated frozen values snapshot reports 2 deaths, zero active contacts under follow-up, and zero current admissions at the endpoint. All weekly-new medians are therefore zero. Upper quantiles remain non-zero solely to represent reporting uncertainty from a snapshot already 28 days old at issuance and its additional forecast horizon; they do not predict a resurgence.

The observed anchor reported CFR is **2 / 20 = 10.0%**. Since the sparse, stale series cannot estimate a trend or lag defensibly, tails are deliberately broad but constrained: the +4 matched 90% high endpoint is 15 deaths and 86 cases (17.4%), while the corresponding 50% high endpoint is 8 deaths and 34 cases (23.5%).

## Method and self-check

This is a transparent small-sample quantile scenario forecast of reported confirmed counts. For each country and metric, cumulative quantiles equal the anchor plus the running sum of the matching weekly-new quantiles. The generator is [`tmp/generate_numbers_forecast.py`](../tmp/generate_numbers_forecast.py); it checks the exact 32-row structure (16 rows/country), header, non-negative integer values, ordered quantiles (`lo90 <= lo50 <= median <= hi50 <= hi90`), cumulative arithmetic, anchors, and non-decreasing cumulative 90% interval widths. It writes [`forecasts/numbers/2026-08-25_full.csv`](../forecasts/numbers/2026-08-25_full.csv).
""")


def main():
    rows = make_rows()
    validate(rows)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    write_reasoning()


if __name__ == "__main__":
    main()
