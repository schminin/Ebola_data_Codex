"""Build and validate the 2026-08-11 reported-count forecast."""

import csv
from datetime import date
from pathlib import Path

FORECAST_DATE = "2026-08-11"
OUT = Path("forecasts/numbers/2026-08-11_full.csv")
HEADER = [
    "forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
    "type", "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90",
]

# Each weekly vector is [median, lo50, hi50, lo90, hi90].  Quantiles are
# propagated as coherent scenarios, so cumulative values are exact running sums.
INPUTS = {
    "DRC": {
        "anchor_date": "2026-08-09",
        "anchors": {"cases": 4381, "deaths": 2011},
        "weekly": {
            "cases": [
                [600, 500, 720, 330, 1050],
                [630, 485, 820, 310, 1200],
                [660, 475, 930, 300, 1390],
                [690, 465, 1050, 290, 1600],
            ],
            "deaths": [
                [300, 190, 400, 120, 650],
                [320, 180, 460, 110, 760],
                [340, 175, 530, 105, 900],
                [360, 170, 610, 95, 1050],
            ],
        },
    },
    "Uganda": {
        "anchor_date": "2026-07-28",
        "anchors": {"cases": 20, "deaths": 2},
        "weekly": {
            "cases": [[0, 0, 1, 0, 4], [0, 0, 1, 0, 5], [0, 0, 1, 0, 6], [0, 0, 2, 0, 8]],
            "deaths": [[0, 0, 0, 0, 1], [0, 0, 0, 0, 1], [0, 0, 1, 0, 2], [0, 0, 1, 0, 3]],
        },
    },
}
HORIZON_DATES = ["2026-08-16", "2026-08-23", "2026-08-30", "2026-09-06"]


def row(country, metric, kind, horizon, hdate, anchor_date, values):
    days = (date.fromisoformat(hdate) - date.fromisoformat(anchor_date)).days
    median, lo50, hi50, lo90, hi90 = values
    return [FORECAST_DATE, anchor_date, days, country, metric, kind, f"+{horizon}", hdate,
            median, lo50, hi50, lo90, hi90]


def build_rows():
    rows = []
    for country, detail in INPUTS.items():
        anchor_date = detail["anchor_date"]
        for metric in ("cases", "deaths"):
            running = [detail["anchors"][metric]] * 5
            for i, (hdate, weekly) in enumerate(zip(HORIZON_DATES, detail["weekly"][metric]), 1):
                rows.append(row(country, metric, "new", i, hdate, anchor_date, weekly))
                running = [x + y for x, y in zip(running, weekly)]
                rows.append(row(country, metric, "cumulative", i, hdate, anchor_date, running))
    return rows


def validate(rows):
    assert len(rows) == 32
    assert rows and rows[0].__len__() == len(HEADER)
    by_key = {(r[3], r[4], r[5], r[6]): r for r in rows}
    for country, detail in INPUTS.items():
        assert sum(r[3] == country for r in rows) == 16
        for metric in ("cases", "deaths"):
            anchor = detail["anchors"][metric]
            previous_width = -1
            running = [anchor] * 5
            previous_cum_width = -1
            for h in range(1, 5):
                new = by_key[country, metric, "new", f"+{h}"]
                cum = by_key[country, metric, "cumulative", f"+{h}"]
                for record in (new, cum):
                    vals = record[8:]
                    assert all(isinstance(x, int) and x >= 0 for x in vals)
                    assert vals[3] <= vals[1] <= vals[0] <= vals[2] <= vals[4]
                running = [x + y for x, y in zip(running, new[8:])]
                assert cum[8:] == running
                assert min(cum[8:]) >= anchor
                new_width = new[12] - new[11]
                cum_width = cum[12] - cum[11]
                assert new_width >= previous_width
                assert cum_width >= previous_cum_width
                previous_width, previous_cum_width = new_width, cum_width
    # DRC's matched quantile scenarios retain an empirically plausible overall CFR.
    for q in range(8, 13):
        cases = by_key["DRC", "cases", "cumulative", "+4"][q]
        deaths = by_key["DRC", "deaths", "cumulative", "+4"][q]
        assert 0.40 <= deaths / cases <= 0.60


if __name__ == "__main__":
    rows = build_rows()
    validate(rows)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(HEADER)
        writer.writerows(rows)
    print(f"wrote {OUT} ({len(rows)} rows); validation passed")
