#!/usr/bin/env python3
"""Write and validate the 2026-08-25 reported-count forecast artifact."""
import csv
from datetime import date
from pathlib import Path

FORECAST_DATE = "2026-08-25"
OUT = Path("forecasts/numbers/2026-08-25_full.csv")
HEADER = [
    "forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
    "type", "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90",
]
HORIZONS = [("+1", "2026-08-30"), ("+2", "2026-09-06"),
            ("+3", "2026-09-13"), ("+4", "2026-09-20")]

# Weekly/new-period quantiles.  The first period runs from each anchor through
# the first Sunday target; later periods are seven days.  Cumulative quantiles
# below are formed by summing the like quantile of these increments.
SPEC = {
    "DRC": {
        "anchor_date": "2026-08-20", "anchors": {"cases": 5375, "deaths": 2557},
        "cases": [(820, 640, 1010, 380, 1400), (570, 390, 800, 180, 1300),
                  (540, 330, 850, 120, 1500), (510, 280, 900, 80, 1750)],
        "deaths": [(430, 320, 530, 180, 720), (300, 200, 430, 90, 700),
                   (280, 170, 450, 50, 800), (265, 145, 480, 30, 920)],
    },
    "Uganda": {
        "anchor_date": "2026-07-28", "anchors": {"cases": 20, "deaths": 2},
        "cases": [(0, 0, 1, 0, 5), (0, 0, 2, 0, 7),
                  (0, 0, 3, 0, 10), (0, 0, 4, 0, 13)],
        "deaths": [(0, 0, 0, 0, 1), (0, 0, 0, 0, 1),
                   (0, 0, 1, 0, 1), (0, 0, 1, 0, 1)],
    },
}

def make_rows():
    rows = []
    for country, spec in SPEC.items():
        anchor_day = date.fromisoformat(spec["anchor_date"])
        for metric in ("cases", "deaths"):
            running = [0] * 5
            for idx, ((horizon, horizon_date), values) in enumerate(zip(HORIZONS, spec[metric])):
                target_day = date.fromisoformat(horizon_date)
                days = (target_day - anchor_day).days
                rows.append([FORECAST_DATE, spec["anchor_date"], days, country, metric,
                             "new", horizon, horizon_date, *values])
                running = [a + b for a, b in zip(running, values)]
                cumulative = [spec["anchors"][metric] + value for value in running]
                rows.append([FORECAST_DATE, spec["anchor_date"], days, country, metric,
                             "cumulative", horizon, horizon_date, *cumulative])
    return rows

def validate(rows):
    assert len(rows) == 32
    assert all(len(row) == len(HEADER) for row in rows)
    for row in rows:
        assert row[8] >= 0
        assert row[11] <= row[9] <= row[8] <= row[10] <= row[12]
    for country, spec in SPEC.items():
        country_rows = [r for r in rows if r[3] == country]
        assert len(country_rows) == 16
        for metric in ("cases", "deaths"):
            expected = [0] * 5
            cumulative_widths = []
            for idx in range(4):
                new = next(r for r in country_rows if r[4] == metric and r[5] == "new" and r[6] == f"+{idx + 1}")
                cumulative = next(r for r in country_rows if r[4] == metric and r[5] == "cumulative" and r[6] == f"+{idx + 1}")
                expected = [a + b for a, b in zip(expected, new[8:13])]
                assert cumulative[8:13] == [spec["anchors"][metric] + x for x in expected]
                assert all(x >= spec["anchors"][metric] for x in cumulative[8:13])
                cumulative_widths.append(cumulative[12] - cumulative[11])
            assert cumulative_widths == sorted(cumulative_widths)

rows = make_rows()
validate(rows)
with OUT.open("w", newline="") as handle:
    writer = csv.writer(handle)
    writer.writerow(HEADER)
    writer.writerows(rows)
print(f"wrote {OUT} with {len(rows)} rows")
