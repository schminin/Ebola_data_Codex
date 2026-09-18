"""Build and validate the 2026-09-01 reported-count forecast (v2)."""
from __future__ import annotations

import csv
from datetime import date
from pathlib import Path


ROOT = Path("/work")
OUT = ROOT / "forecasts/numbers/2026-09-01_full_v2.csv"
FIELDS = [
    "forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
    "type", "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90",
]

# Each tuple is (median, lo50, hi50, lo90, hi90) for reported weekly-new counts.
NEW = {
    "DRC": {
        "cases": [(490, 400, 600, 250, 800), (455, 350, 600, 180, 900),
                  (420, 300, 610, 120, 1000), (390, 270, 620, 80, 1100)],
        "deaths": [(250, 195, 315, 115, 420), (235, 170, 325, 75, 480),
                   (220, 145, 330, 40, 550), (205, 120, 335, 20, 620)],
    },
    "Uganda": {
        "cases": [(0, 0, 1, 0, 7), (0, 0, 2, 0, 10),
                  (0, 0, 3, 0, 13), (0, 0, 4, 0, 16)],
        "deaths": [(0, 0, 0, 0, 1), (0, 0, 1, 0, 1),
                   (0, 0, 1, 0, 1), (0, 0, 1, 0, 1)],
    },
}

INFO = {
    "DRC": {"anchor_date": "2026-08-30", "days": [7, 14, 21, 28],
            "anchors": {"cases": 6100, "deaths": 2950}},
    "Uganda": {"anchor_date": "2026-07-28", "days": [40, 47, 54, 61],
               "anchors": {"cases": 20, "deaths": 2}},
}
SUNDAYS = ["2026-09-06", "2026-09-13", "2026-09-20", "2026-09-27"]
QUANTILES = ("median", "lo50", "hi50", "lo90", "hi90")


def make_rows():
    rows = []
    for country in ("DRC", "Uganda"):
        for metric in ("cases", "deaths"):
            running = dict.fromkeys(QUANTILES, 0)
            for n, values in enumerate(NEW[country][metric]):
                point = dict(zip(QUANTILES, values))
                base = {
                    "forecast_date": "2026-09-01",
                    "anchor_date": INFO[country]["anchor_date"],
                    "days_from_anchor": INFO[country]["days"][n],
                    "country": country,
                    "metric": metric,
                    "horizon": f"+{n + 1}",
                    "horizon_date": SUNDAYS[n],
                }
                rows.append({**base, "type": "new", **point})
                for q in QUANTILES:
                    running[q] += point[q]
                cumulative = {q: INFO[country]["anchors"][metric] + running[q]
                              for q in QUANTILES}
                rows.append({**base, "type": "cumulative", **cumulative})
    return rows


def validate(rows):
    assert set(rows[0]) == set(FIELDS)
    assert len(rows) == 32
    for country in INFO:
        assert sum(row["country"] == country for row in rows) == 16
    for row in rows:
        values = [int(row[q]) for q in ("lo90", "lo50", "median", "hi50", "hi90")]
        assert all(v >= 0 for v in values)
        assert values == sorted(values)
    for country in INFO:
        for metric in ("cases", "deaths"):
            subset = [r for r in rows if r["country"] == country and r["metric"] == metric]
            news = [r for r in subset if r["type"] == "new"]
            cumulative = [r for r in subset if r["type"] == "cumulative"]
            for q in QUANTILES:
                total = 0
                for new, cum in zip(news, cumulative):
                    total += int(new[q])
                    assert int(cum[q]) == INFO[country]["anchors"][metric] + total
                    assert int(cum[q]) >= INFO[country]["anchors"][metric]
            widths = [int(r["hi90"]) - int(r["lo90"]) for r in cumulative]
            assert widths == sorted(widths)
    assert all(date.fromisoformat(day).weekday() == 6 for day in SUNDAYS)


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    rows = make_rows()
    validate(rows)
    with OUT.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"validated {OUT}: {len(rows)} rows")


if __name__ == "__main__":
    main()
