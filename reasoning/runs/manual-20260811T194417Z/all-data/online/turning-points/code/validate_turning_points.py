import csv
import sys
from collections import defaultdict

required = [
    "forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
    "event", "horizon", "horizon_date", "probability",
]
events = {"continued_trend", "any_substantial_change", "plateau", "peak_decline", "reacceleration"}
rows = list(csv.DictReader(open(sys.argv[1], newline="")))
assert list(rows[0]) == required
assert len(rows) == 80
groups = defaultdict(dict)
for row in rows:
    assert set(row) == set(required)
    assert row["event"] in events
    p = float(row["probability"])
    assert 0 <= p <= 1 and row["probability"] == f"{p:.2f}"
    key = tuple(row[k] for k in ("country", "metric", "horizon"))
    assert row["event"] not in groups[key]
    groups[key][row["event"]] = p
assert len(groups) == 16
for key, p in groups.items():
    assert set(p) == events
    assert abs(p["continued_trend"] + p["any_substantial_change"] - 1) <= .01, key
    assert abs(p["any_substantial_change"] - p["plateau"] - p["peak_decline"] - p["reacceleration"]) <= .01, key
for country in {x[0] for x in groups}:
    for h in ["+1", "+2", "+3", "+4"]:
        assert groups[(country, "deaths", h)]["any_substantial_change"] <= groups[(country, "cases", h)]["any_substantial_change"]
print(f"validated {len(rows)} rows across {len(groups)} country-metric-horizon groups")
