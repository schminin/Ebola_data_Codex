import csv
import math
from collections import Counter, defaultdict

path = "forecasts/spread/2026-07-27_full.csv"
with open(path, newline="") as handle:
    rows = list(csv.DictReader(handle))

header = [
    "forecast_date", "anchor_date", "days_from_anchor", "source_countries",
    "neighbour_country", "event", "horizon", "horizon_date", "probability",
]
assert list(rows[0]) == header and len(rows) == 80
counts = Counter(row["neighbour_country"] for row in rows)
assert len(counts) == 10 and set(counts.values()) == {8}
by = defaultdict(list)
for row in rows:
    probability = float(row["probability"])
    assert 0 <= probability <= 1
    by[(row["neighbour_country"], row["event"])].append((row["horizon"], probability))
for values in by.values():
    values.sort()
    assert [p for _, p in values] == sorted(p for _, p in values)
for country in counts:
    imported = [p for _, p in sorted(by[(country, "imported_case")])]
    local = [p for _, p in sorted(by[(country, "local_transmission")])]
    assert all(local_p <= import_p for local_p, import_p in zip(local, imported))
for event in ("imported_case", "local_transmission"):
    for horizon in ("+1", "+2", "+3", "+4"):
        individual = [float(row["probability"]) for row in rows
                      if row["event"] == event and row["horizon"] == horizon
                      and row["neighbour_country"] != "ANY_NEIGHBOUR"]
        aggregate = float(next(row["probability"] for row in rows
                               if row["event"] == event and row["horizon"] == horizon
                               and row["neighbour_country"] == "ANY_NEIGHBOUR"))
        assert max(individual) <= aggregate <= sum(individual)
        assert aggregate == round(1 - math.prod(1 - p for p in individual), 2)
print("PASS: header, 80 rows, 10 x 8 rows, bounds, monotonicity, event ordering, and aggregates")
