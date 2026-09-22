#!/usr/bin/env python3
"""Validate the 2026-09-22 reported-count forecast artifact."""
import csv
from collections import defaultdict
from datetime import date
from pathlib import Path


CSV_PATH = Path("forecasts/numbers/2026-09-22_full.csv")
HEADER = [
    "forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
    "type", "horizon", "horizon_date", "median", "lo50", "hi50", "lo90", "hi90",
]
ANCHORS = {("DRC", "cases"): 7672, ("DRC", "deaths"): 3699,
           ("Uganda", "cases"): 20, ("Uganda", "deaths"): 2}
EXPECTED_DAYS = {"DRC": [8, 15, 22, 29], "Uganda": [61, 68, 75, 82]}
QUANTILES = {"median": "median", "lo50": "lo50", "hi50": "hi50",
             "lo90": "lo90", "hi90": "hi90"}


with CSV_PATH.open(newline="") as stream:
    reader = csv.DictReader(stream)
    assert reader.fieldnames == HEADER, reader.fieldnames
    rows = list(reader)

assert len(rows) == 32
by_key = defaultdict(list)
for row in rows:
    assert row["forecast_date"] == "2026-09-22"
    assert row["country"] in {"DRC", "Uganda"}
    assert row["metric"] in {"cases", "deaths"}
    assert row["type"] in {"new", "cumulative"}
    assert row["horizon"] in {"+1", "+2", "+3", "+4"}
    numbers = [int(row[x]) for x in ["days_from_anchor", *QUANTILES]]
    assert all(x >= 0 for x in numbers)
    lo90, lo50, median, hi50, hi90 = (int(row[x]) for x in
                                      ["lo90", "lo50", "median", "hi50", "hi90"])
    assert lo90 <= lo50 <= median <= hi50 <= hi90
    horizon_date = date.fromisoformat(row["horizon_date"])
    assert horizon_date.weekday() == 6  # Sunday
    anchor_date = date.fromisoformat(row["anchor_date"])
    assert (horizon_date - anchor_date).days == int(row["days_from_anchor"])
    by_key[(row["country"], row["metric"], row["type"])].append(row)

for (country, metric, record_type), group in by_key.items():
    group.sort(key=lambda r: int(r["horizon"][1:]))
    assert len(group) == 4
    assert [int(r["days_from_anchor"]) for r in group] == EXPECTED_DAYS[country]
    widths = [int(r["hi90"]) - int(r["lo90"]) for r in group]
    assert all(b >= a for a, b in zip(widths, widths[1:]))
    if record_type == "cumulative":
        for quantile in QUANTILES:
            values = [int(r[quantile]) for r in group]
            assert all(b >= a for a, b in zip(values, values[1:]))

for country, metric in ANCHORS:
    new = by_key[(country, metric, "new")]
    cumulative = by_key[(country, metric, "cumulative")]
    new.sort(key=lambda r: int(r["horizon"][1:]))
    cumulative.sort(key=lambda r: int(r["horizon"][1:]))
    for quantile in QUANTILES:
        running = ANCHORS[(country, metric)]
        for new_row, cumulative_row in zip(new, cumulative):
            running += int(new_row[quantile])
            assert int(cumulative_row[quantile]) == running
            assert running >= ANCHORS[(country, metric)]

# Matched cumulative scenarios retain the country-specific reported-CFR bands.
for country, low, high in [("DRC", 0.47, 0.49), ("Uganda", 0.09, 0.13)]:
    cases = by_key[(country, "cases", "cumulative")]
    deaths = by_key[(country, "deaths", "cumulative")]
    cases.sort(key=lambda r: int(r["horizon"][1:]))
    deaths.sort(key=lambda r: int(r["horizon"][1:]))
    for case_row, death_row in zip(cases, deaths):
        for quantile in QUANTILES:
            cfr = int(death_row[quantile]) / int(case_row[quantile])
            assert low <= cfr <= high, (country, quantile, cfr)

print("validated 32 rows; 16 rows per country; quantiles, arithmetic, Sundays, and CFR bands pass")
