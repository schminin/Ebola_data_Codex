"""Emit and validate the frozen-data reported-count forecast for 2026-08-11."""
from csv import DictWriter
from pathlib import Path

OUT = Path("forecasts/numbers/2026-08-11_full.csv")
FIELDS = [
    "forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
    "type", "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90",
]

# Each entry is weekly new reported confirmed count quantiles: median, 25th,
# 75th, 5th, 95th. Cumulative quantiles are the running sum by quantile.
SPEC = {
    "DRC": {
        "anchor_date": "2026-08-09", "days": [7, 14, 21, 28],
        "dates": ["2026-08-16", "2026-08-23", "2026-08-30", "2026-09-06"],
        "anchors": {"cases": 4381, "deaths": 2011},
        "weekly": {
            "cases": [(640, 520, 770, 400, 980), (665, 500, 850, 360, 1200),
                      (690, 490, 930, 330, 1450), (720, 480, 1040, 300, 1750)],
            "deaths": [(330, 270, 405, 210, 530), (340, 265, 430, 200, 575),
                       (355, 260, 465, 190, 630), (365, 255, 500, 180, 700)],
        },
    },
    "Uganda": {
        "anchor_date": "2026-07-28", "days": [19, 26, 33, 40],
        "dates": ["2026-08-16", "2026-08-23", "2026-08-30", "2026-09-06"],
        "anchors": {"cases": 20, "deaths": 2},
        "weekly": {
            "cases": [(0, 0, 1, 0, 2), (0, 0, 2, 0, 4),
                      (0, 0, 3, 0, 7), (0, 0, 4, 0, 12)],
            "deaths": [(0, 0, 0, 0, 1), (0, 0, 0, 0, 2),
                       (0, 0, 0, 0, 3), (0, 0, 1, 0, 4)],
        },
    },
}

rows = []
for country, data in SPEC.items():
    for metric in ("cases", "deaths"):
        running = [data["anchors"][metric]] * 5
        for i, q in enumerate(data["weekly"][metric], start=1):
            median, lo50, hi50, lo90, hi90 = q
            common = {
                "forecast_date": "2026-08-11", "anchor_date": data["anchor_date"],
                "days_from_anchor": data["days"][i - 1], "country": country,
                "metric": metric, "horizon": f"+{i}",
                "horizon_date": data["dates"][i - 1],
            }
            rows.append({**common, "type": "new", "median": median, "lo50": lo50,
                         "hi50": hi50, "lo90": lo90, "hi90": hi90})
            for j, value in enumerate(q):
                running[j] += value
            rows.append({**common, "type": "cumulative", "median": running[0],
                         "lo50": running[1], "hi50": running[2], "lo90": running[3],
                         "hi90": running[4]})

assert len(rows) == 32
for row in rows:
    values = [row[key] for key in ("lo90", "lo50", "median", "hi50", "hi90")]
    assert all(isinstance(value, int) and value >= 0 for value in values)
    assert values == sorted(values)
    if row["type"] == "cumulative":
        assert row["median"] >= SPEC[row["country"]]["anchors"][row["metric"]]

for country, data in SPEC.items():
    for metric in ("cases", "deaths"):
        new = [r for r in rows if r["country"] == country and r["metric"] == metric and r["type"] == "new"]
        cumulative = [r for r in rows if r["country"] == country and r["metric"] == metric and r["type"] == "cumulative"]
        for i, row in enumerate(cumulative):
            for key in ("median", "lo50", "hi50", "lo90", "hi90"):
                assert row[key] == data["anchors"][metric] + sum(r[key] for r in new[:i + 1])
        for kind in (new, cumulative):
            widths = [r["hi90"] - r["lo90"] for r in kind]
            assert widths == sorted(widths)

OUT.parent.mkdir(parents=True, exist_ok=True)
with OUT.open("w", newline="") as handle:
    writer = DictWriter(handle, fieldnames=FIELDS)
    writer.writeheader()
    writer.writerows(rows)
print(f"wrote {OUT} ({len(rows)} rows)")
