"""Validate the required schema and probability coherence for the forecast."""

from __future__ import annotations

import csv
import sys
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
EXPECTED_HEADER = [
    "forecast_date",
    "anchor_date",
    "days_from_anchor",
    "source_countries",
    "neighbour_country",
    "event",
    "horizon",
    "horizon_date",
    "probability",
]
NEIGHBOURS = {
    "Angola",
    "Burundi",
    "Central African Republic",
    "Republic of the Congo",
    "Rwanda",
    "South Sudan",
    "Tanzania",
    "Uganda",
    "Zambia",
}
EVENTS = {"imported_case", "local_transmission"}
HORIZONS = {"+1", "+2", "+3", "+4"}


def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")


def main() -> None:
    default = ROOT / "forecasts/spread/2026-10-06_full.csv"
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else default
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != EXPECTED_HEADER:
            fail(f"header mismatch: {reader.fieldnames}")
        rows = list(reader)

    if len(rows) != 80:
        fail(f"expected 80 rows, got {len(rows)}")
    if any(r["source_countries"] != "DRC" for r in rows):
        fail("source_countries is not DRC in every row")
    countries = {r["neighbour_country"] for r in rows}
    if countries != NEIGHBOURS | {"ANY_NEIGHBOUR"}:
        fail(f"neighbour set mismatch: {countries}")
    if "DRC" in countries:
        fail("DRC appears as a target")
    if {r["event"] for r in rows} != EVENTS:
        fail("event set mismatch")
    if {r["horizon"] for r in rows} != HORIZONS:
        fail("horizon set mismatch")

    by_key = {}
    for r in rows:
        try:
            p = float(r["probability"])
        except ValueError:
            fail(f"non-numeric probability: {r}")
        if not (0.0 <= p <= 1.0):
            fail(f"probability outside [0,1]: {r}")
        if len(r["probability"].split(".")[-1]) != 3:
            fail(f"probability is not formatted to 3 decimals: {r}")
        by_key[(r["neighbour_country"], r["event"], r["horizon"])] = p

    for country in NEIGHBOURS:
        for event in EVENTS:
            sequence = [by_key[(country, event, h)] for h in ["+1", "+2", "+3", "+4"]]
            if sequence != sorted(sequence):
                fail(f"non-cumulative sequence for {country}/{event}: {sequence}")
        for h in HORIZONS:
            if by_key[(country, "local_transmission", h)] > by_key[(country, "imported_case", h)]:
                fail(f"local exceeds imported for {country}/{h}")

    for event in EVENTS:
        for h in HORIZONS:
            country_ps = [by_key[(c, event, h)] for c in NEIGHBOURS]
            aggregate = by_key[("ANY_NEIGHBOUR", event, h)]
            lower = max(country_ps)
            upper = min(1.0, sum(country_ps))
            if not (lower <= aggregate <= upper):
                fail(f"aggregate bound failure for {event}/{h}: {lower}, {aggregate}, {upper}")
    for event in EVENTS:
        sequence = [by_key[("ANY_NEIGHBOUR", event, h)] for h in ["+1", "+2", "+3", "+4"]]
        if sequence != sorted(sequence):
            fail(f"non-cumulative aggregate sequence for {event}: {sequence}")

    counts = defaultdict(int)
    for r in rows:
        counts[r["neighbour_country"]] += 1
    if any(n != 8 for n in counts.values()):
        fail(f"row count by country mismatch: {dict(counts)}")

    print(f"PASS: {path.relative_to(ROOT)}; 80 rows; schema, bounds, monotonicity and event coherence verified")


if __name__ == "__main__":
    main()
