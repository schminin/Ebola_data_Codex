import csv
import sys
from collections import defaultdict

path = sys.argv[1]
with open(path, newline="") as handle:
    rows = list(csv.DictReader(handle))

assert len(rows) == 36, len(rows)
assert list(rows[0]) == [
    "forecast_date", "anchor_date", "current_week_ending", "country", "metric",
    "quantity", "horizon", "horizon_week_ending", "median", "lo50", "hi50",
    "lo90", "hi90",
]
groups = defaultdict(list)
for row in rows:
    values = [float(row[key]) for key in ("median", "lo50", "hi50", "lo90", "hi90")]
    assert all(0 <= value <= 1 for value in values), row
    assert values[3] <= values[1] <= values[0] <= values[2] <= values[4], row
    groups[(row["country"], row["metric"])].append(row)
assert set(groups) == {("DRC", "cases"), ("DRC", "deaths"), ("Uganda", "cases"), ("Uganda", "deaths")}
for key, group in groups.items():
    assert len(group) == 9, (key, len(group))
    first = next(r for r in group if r["quantity"] == "unreported_this_week")
    late = {int(r["horizon"]): float(r["median"]) for r in group if r["quantity"] == "late_report_fraction"}
    still = {int(r["horizon"]): float(r["median"]) for r in group if r["quantity"] == "still_unreported_fraction"}
    assert set(late) == set(still) == {1, 2, 3, 4}, key
    assert abs(float(first["median"]) - sum(late.values()) - still[4]) <= 0.001, key
    cumulative = 0.0
    prior = float(first["median"])
    for horizon in range(1, 5):
        cumulative += late[horizon]
        assert abs(still[horizon] - (float(first["median"]) - cumulative)) <= 0.001, (key, horizon)
        assert still[horizon] <= prior, (key, horizon)
        prior = still[horizon]
print(f"validated {len(rows)} rows across {len(groups)} country-metric series")
