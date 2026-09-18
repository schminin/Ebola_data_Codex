"""Build and validate the reported-count forecast issued 2026-08-18."""
from __future__ import annotations

import csv
from datetime import date
from pathlib import Path


FORECAST_DATE = "2026-08-18"
OUT = Path("forecasts/numbers/2026-08-18_full.csv")
HEADER = [
    "forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
    "type", "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90",
]
SUNDAYS = ["2026-08-23", "2026-08-30", "2026-09-06", "2026-09-13"]
QUANTILES = ("median", "lo50", "hi50", "lo90", "hi90")

# Each list is the weekly *reported* increment at q50, q25, q75, q05, q95.
# Cumulative quantiles are constructed separately from their matching increment paths.
SPECS = {
    "DRC": {
        "anchor_date": "2026-08-11",
        "anchors": {"cases": 4566, "deaths": 2128},
        "new": {
            "cases": {
                "median": [620, 640, 660, 680], "lo50": [470, 450, 430, 410],
                "hi50": [760, 820, 880, 950], "lo90": [260, 230, 210, 190],
                "hi90": [1100, 1260, 1440, 1650],
            },
            "deaths": {
                "median": [330, 340, 350, 360], "lo50": [260, 250, 240, 230],
                "hi50": [410, 440, 470, 510], "lo90": [125, 115, 105, 95],
                "hi90": [560, 620, 690, 770],
            },
        },
    },
    "Uganda": {
        "anchor_date": "2026-07-28",
        "anchors": {"cases": 20, "deaths": 2},
        "new": {
            "cases": {
                "median": [0, 0, 0, 0], "lo50": [0, 0, 0, 0],
                "hi50": [1, 2, 3, 4], "lo90": [0, 0, 0, 0],
                "hi90": [6, 8, 11, 15],
            },
            "deaths": {
                "median": [0, 0, 0, 0], "lo50": [0, 0, 0, 0],
                "hi50": [0, 0, 1, 1], "lo90": [0, 0, 0, 0],
                "hi90": [1, 1, 2, 2],
            },
        },
    },
}


def make_rows():
    rows = []
    for country, spec in SPECS.items():
        anchor_day = date.fromisoformat(spec["anchor_date"])
        for metric in ("cases", "deaths"):
            paths = spec["new"][metric]
            for idx, horizon_day in enumerate(SUNDAYS):
                horizon = f"+{idx + 1}"
                common = {
                    "forecast_date": FORECAST_DATE,
                    "anchor_date": spec["anchor_date"],
                    "days_from_anchor": (date.fromisoformat(horizon_day) - anchor_day).days,
                    "country": country,
                    "metric": metric,
                    "horizon": horizon,
                    "horizon_date": horizon_day,
                }
                rows.append({**common, "type": "new", **{q: paths[q][idx] for q in QUANTILES}})
                rows.append({
                    **common,
                    "type": "cumulative",
                    **{q: spec["anchors"][metric] + sum(paths[q][:idx + 1]) for q in QUANTILES},
                })
    return rows


def validate(rows):
    assert len(rows) == 32 and set(rows[0]) == set(HEADER)
    for country in SPECS:
        assert sum(row["country"] == country for row in rows) == 16
    for row in rows:
        vals = [row[q] for q in ("lo90", "lo50", "median", "hi50", "hi90")]
        assert all(isinstance(v, int) and v >= 0 for v in vals)
        assert vals == sorted(vals), row
        if row["type"] == "cumulative":
            assert row["median"] >= SPECS[row["country"]]["anchors"][row["metric"]]
    for country, spec in SPECS.items():
        for metric in ("cases", "deaths"):
            subset = [r for r in rows if r["country"] == country and r["metric"] == metric]
            previous = {q: 0 for q in QUANTILES}
            for idx in range(4):
                new = next(r for r in subset if r["type"] == "new" and r["horizon"] == f"+{idx + 1}")
                cumulative = next(r for r in subset if r["type"] == "cumulative" and r["horizon"] == f"+{idx + 1}")
                for q in QUANTILES:
                    previous[q] += new[q]
                    assert cumulative[q] == spec["anchors"][metric] + previous[q]
            cumulative90_widths = [
                next(r for r in subset if r["type"] == "cumulative" and r["horizon"] == f"+{i}")["hi90"]
                - next(r for r in subset if r["type"] == "cumulative" and r["horizon"] == f"+{i}")["lo90"]
                for i in range(1, 5)
            ]
            assert cumulative90_widths == sorted(cumulative90_widths)


rows = make_rows()
validate(rows)
OUT.parent.mkdir(parents=True, exist_ok=True)
with OUT.open("w", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=HEADER)
    writer.writeheader()
    writer.writerows(rows)
print(f"validated and wrote {len(rows)} rows to {OUT}")
