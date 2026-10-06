"""Independent structural checks for the 2026-10-06 spillover forecast CSV."""

import csv
from collections import defaultdict
from pathlib import Path


PATH = Path("forecasts/spread/2026-10-06_full.csv")
HEADER = [
    "forecast_date", "anchor_date", "days_from_anchor", "source_countries",
    "neighbour_country", "event", "horizon", "horizon_date", "probability",
]
COUNTRIES = [
    "Angola", "Burundi", "Central African Republic", "Republic of the Congo",
    "Rwanda", "South Sudan", "Tanzania", "Uganda", "Zambia",
]
EVENTS = ["imported_case", "local_transmission"]


with PATH.open(newline="") as handle:
    reader = csv.DictReader(handle)
    assert reader.fieldnames == HEADER, reader.fieldnames
    rows = list(reader)

assert len(rows) == 80, len(rows)
assert {row["neighbour_country"] for row in rows} == set(COUNTRIES + ["ANY_NEIGHBOUR"])
assert all(row["source_countries"] == "DRC" and row["neighbour_country"] != "DRC" for row in rows)
assert all(row["event"] in EVENTS and row["horizon"] in {"+1", "+2", "+3", "+4"} for row in rows)

series = defaultdict(list)
for row in rows:
    probability = float(row["probability"])
    assert 0 <= probability <= 1
    series[(row["neighbour_country"], row["event"])].append((row["horizon"], probability))
for values in series.values():
    ordered = [p for _, p in sorted(values)]
    assert ordered == sorted(ordered)
for country in COUNTRIES:
    imports = dict(series[(country, "imported_case")])
    local = dict(series[(country, "local_transmission")])
    assert all(local[horizon] <= imports[horizon] for horizon in imports)
for event in EVENTS:
    aggregate = dict(series[("ANY_NEIGHBOUR", event)])
    countries = [dict(series[(country, event)]) for country in COUNTRIES]
    for horizon, aggregate_probability in aggregate.items():
        values = [country[horizon] for country in countries]
        assert max(values) <= aggregate_probability <= min(1, sum(values))

print("PASS: header, 80 rows, bounds, monotonicity, event nesting, and aggregate bounds")
