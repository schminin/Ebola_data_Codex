"""Construct and validate the 2026-09-08 reported-count forecast."""
from __future__ import annotations

import csv
from datetime import date
from pathlib import Path

OUT = Path("forecasts/numbers/2026-09-08_full.csv")
HEADER = [
    "forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
    "type", "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90",
]
Q = ("median", "lo50", "hi50", "lo90", "hi90")

# Each weekly path is in Q order.  The cumulative path is constructed, not entered.
SERIES = {
    "DRC": {
        "anchor_date": "2026-09-05", "anchor": {"cases": 6604, "deaths": 3175},
        "new": {
            "cases": [(570, 480, 680, 330, 880), (565, 455, 710, 260, 1050),
                      (560, 430, 740, 210, 1200), (555, 410, 775, 170, 1350)],
            "deaths": [(270, 215, 335, 150, 450), (265, 200, 350, 110, 500),
                       (260, 190, 365, 85, 550), (255, 180, 380, 65, 600)],
        },
    },
    "Uganda": {
        "anchor_date": "2026-07-28", "anchor": {"cases": 20, "deaths": 2},
        "new": {
            "cases": [(0, 0, 1, 0, 8), (0, 0, 3, 0, 12),
                      (0, 0, 4, 0, 16), (0, 0, 5, 0, 20)],
            "deaths": [(0, 0, 0, 0, 1), (0, 0, 1, 0, 1),
                       (0, 0, 1, 0, 2), (0, 0, 1, 0, 2)],
        },
    },
}
HORIZONS = [date(2026, 9, 13), date(2026, 9, 20), date(2026, 9, 27), date(2026, 10, 4)]


def as_dict(values: tuple[int, int, int, int, int]) -> dict[str, int]:
    return dict(zip(Q, values, strict=True))


rows: list[dict[str, str | int]] = []
for country, spec in SERIES.items():
    anchor_day = date.fromisoformat(spec["anchor_date"])
    cumulative = {metric: {q: spec["anchor"][metric] for q in Q} for metric in ("cases", "deaths")}
    for i, horizon_day in enumerate(HORIZONS, start=1):
        for metric in ("cases", "deaths"):
            new = as_dict(spec["new"][metric][i - 1])
            for q in Q:
                cumulative[metric][q] += new[q]
            common = {
                "forecast_date": "2026-09-08", "anchor_date": spec["anchor_date"],
                "days_from_anchor": (horizon_day - anchor_day).days, "country": country,
                "metric": metric, "horizon": f"+{i}", "horizon_date": horizon_day.isoformat(),
            }
            rows.append({**common, "type": "new", **new})
            rows.append({**common, "type": "cumulative", **cumulative[metric]})


assert len(rows) == 32
assert set(rows[0]) == set(HEADER)
for row in rows:
    assert all(isinstance(row[q], int) and row[q] >= 0 for q in Q)
    assert row["lo90"] <= row["lo50"] <= row["median"] <= row["hi50"] <= row["hi90"]
    assert date.fromisoformat(str(row["horizon_date"])).weekday() == 6

for country, spec in SERIES.items():
    country_rows = [r for r in rows if r["country"] == country]
    assert len(country_rows) == 16
    for metric in ("cases", "deaths"):
        for q in Q:
            running = spec["anchor"][metric]
            previous_width = -1
            for i in range(1, 5):
                new_row = next(r for r in country_rows if r["metric"] == metric and r["type"] == "new" and r["horizon"] == f"+{i}")
                cum_row = next(r for r in country_rows if r["metric"] == metric and r["type"] == "cumulative" and r["horizon"] == f"+{i}")
                running += new_row[q]
                assert cum_row[q] == running >= spec["anchor"][metric]
                if q == "hi90":
                    width = cum_row["hi90"] - cum_row["lo90"]
                    assert width >= previous_width
                    previous_width = width

OUT.parent.mkdir(parents=True, exist_ok=True)
with OUT.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=HEADER)
    writer.writeheader()
    writer.writerows(rows)
print(f"validated {len(rows)} rows: {OUT}")
