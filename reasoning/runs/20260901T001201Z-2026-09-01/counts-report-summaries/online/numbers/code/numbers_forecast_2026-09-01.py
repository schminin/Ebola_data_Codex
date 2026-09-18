"""Write and validate the 2026-09-01 reported-count forecast."""
from csv import DictWriter
from pathlib import Path

OUT = Path("forecasts/numbers/2026-09-01_full.csv")
FIELDS = [
    "forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
    "type", "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90",
]

# Each quantile path is additive by horizon.  These are weekly reported increments,
# with +1 covering the (possibly longer) period from the country anchor to Sunday.
SPEC = {
    ("DRC", "cases"): {
        "anchor_date": "2026-08-28", "anchor": 5945, "days": [9, 16, 23, 30],
        "dates": ["2026-09-06", "2026-09-13", "2026-09-20", "2026-09-27"],
        "median": [630, 500, 480, 460], "lo50": [500, 370, 330, 300],
        "hi50": [780, 700, 710, 700], "lo90": [280, 130, 80, 50],
        "hi90": [1100, 1050, 1150, 1250],
    },
    ("DRC", "deaths"): {
        "anchor_date": "2026-08-28", "anchor": 2862, "days": [9, 16, 23, 30],
        "dates": ["2026-09-06", "2026-09-13", "2026-09-20", "2026-09-27"],
        "median": [340, 270, 255, 245], "lo50": [255, 175, 150, 130],
        "hi50": [430, 370, 375, 375], "lo90": [125, 50, 20, 10],
        "hi90": [620, 560, 640, 700],
    },
    ("Uganda", "cases"): {
        "anchor_date": "2026-07-28", "anchor": 20, "days": [40, 47, 54, 61],
        "dates": ["2026-09-06", "2026-09-13", "2026-09-20", "2026-09-27"],
        "median": [0, 0, 0, 0], "lo50": [0, 0, 0, 0],
        "hi50": [1, 2, 3, 4], "lo90": [0, 0, 0, 0],
        "hi90": [7, 10, 13, 16],
    },
    ("Uganda", "deaths"): {
        "anchor_date": "2026-07-28", "anchor": 2, "days": [40, 47, 54, 61],
        "dates": ["2026-09-06", "2026-09-13", "2026-09-20", "2026-09-27"],
        "median": [0, 0, 0, 0], "lo50": [0, 0, 0, 0],
        "hi50": [0, 1, 1, 1], "lo90": [0, 0, 0, 0],
        "hi90": [1, 1, 1, 1],
    },
}

rows = []
for (country, metric), spec in SPEC.items():
    running = {q: 0 for q in ("median", "lo50", "hi50", "lo90", "hi90")}
    for i in range(4):
        common = {
            "forecast_date": "2026-09-01", "anchor_date": spec["anchor_date"],
            "days_from_anchor": spec["days"][i], "country": country,
            "metric": metric, "horizon": f"+{i + 1}", "horizon_date": spec["dates"][i],
        }
        values = {q: spec[q][i] for q in running}
        rows.append({**common, "type": "new", **values})
        for q, value in values.items():
            running[q] += value
        rows.append({
            **common, "type": "cumulative",
            **{q: spec["anchor"] + running[q] for q in running},
        })

assert len(rows) == 32
assert set(rows[0]) == set(FIELDS)
for country in ("DRC", "Uganda"):
    assert sum(r["country"] == country for r in rows) == 16
for r in rows:
    q = [r[x] for x in ("lo90", "lo50", "median", "hi50", "hi90")]
    assert all(isinstance(x, int) and x >= 0 for x in q)
    assert q == sorted(q)
for key, spec in SPEC.items():
    group = [r for r in rows if (r["country"], r["metric"]) == key]
    cumulative = [r for r in group if r["type"] == "cumulative"]
    assert all(r["median"] >= spec["anchor"] and r["lo90"] >= spec["anchor"] for r in cumulative)
    widths = [r["hi90"] - r["lo90"] for r in cumulative]
    assert widths == sorted(widths)
    for i, r in enumerate(cumulative):
        for q in ("median", "lo50", "hi50", "lo90", "hi90"):
            expected = spec["anchor"] + sum(spec[q][:i + 1])
            assert r[q] == expected

OUT.parent.mkdir(parents=True, exist_ok=True)
with OUT.open("w", newline="") as f:
    writer = DictWriter(f, fieldnames=FIELDS)
    writer.writeheader()
    writer.writerows(rows)
with OUT.open(newline="") as f:
    assert f.readline().strip().split(",") == FIELDS
print(f"wrote {OUT} ({len(rows)} rows)")
