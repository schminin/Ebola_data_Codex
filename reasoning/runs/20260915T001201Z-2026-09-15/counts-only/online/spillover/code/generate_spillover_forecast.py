#!/usr/bin/env python3
"""Generate and validate the 2026-09-15 BDBV neighbour-spillover forecast."""

import csv
from datetime import date
from math import prod
from pathlib import Path


FORECAST_DATE = date(2026, 9, 15)
ANCHOR_DATE = date(2026, 9, 12)
HORIZONS = [
    ("+1", date(2026, 9, 20)),
    ("+2", date(2026, 9, 27)),
    ("+3", date(2026, 10, 4)),
    ("+4", date(2026, 10, 11)),
]
SOURCE_COUNTRIES = "DRC;Uganda"

# Values are cumulative probabilities before aggregate calculation/display rounding.
RISK = {
    "South Sudan": {
        "imported_case": [0.16, 0.27, 0.37, 0.46],
        "local_transmission": [0.05, 0.09, 0.14, 0.19],
    },
    "Central African Republic": {
        "imported_case": [0.14, 0.23, 0.31, 0.39],
        "local_transmission": [0.04, 0.07, 0.11, 0.15],
    },
    "Rwanda": {
        "imported_case": [0.13, 0.22, 0.30, 0.38],
        "local_transmission": [0.04, 0.07, 0.10, 0.14],
    },
    "Republic of the Congo": {
        "imported_case": [0.09, 0.16, 0.23, 0.30],
        "local_transmission": [0.03, 0.05, 0.08, 0.11],
    },
    "Burundi": {
        "imported_case": [0.09, 0.16, 0.23, 0.29],
        "local_transmission": [0.03, 0.05, 0.08, 0.11],
    },
    "Tanzania": {
        "imported_case": [0.08, 0.15, 0.21, 0.27],
        "local_transmission": [0.02, 0.05, 0.07, 0.10],
    },
    "Kenya": {
        "imported_case": [0.06, 0.11, 0.16, 0.21],
        "local_transmission": [0.02, 0.03, 0.05, 0.07],
    },
    "Zambia": {
        "imported_case": [0.05, 0.09, 0.14, 0.18],
        "local_transmission": [0.01, 0.03, 0.04, 0.06],
    },
    "Angola": {
        "imported_case": [0.03, 0.06, 0.09, 0.13],
        "local_transmission": [0.01, 0.02, 0.03, 0.04],
    },
}
HEADER = [
    "forecast_date", "anchor_date", "days_from_anchor", "source_countries",
    "neighbour_country", "event", "horizon", "horizon_date", "probability",
]


def validate(values):
    for country, events in values.items():
        for event, series in events.items():
            assert len(series) == 4
            assert all(0 <= p <= 1 for p in series), (country, event)
            assert series == sorted(series), (country, event)
        assert all(
            local <= imported
            for imported, local in zip(events["imported_case"], events["local_transmission"])
        ), country


def aggregate(event):
    return [1 - prod(1 - RISK[country][event][i] for country in RISK) for i in range(4)]


def row(country, event, index, probability):
    horizon, horizon_date = HORIZONS[index]
    return [
        FORECAST_DATE.isoformat(), ANCHOR_DATE.isoformat(),
        (horizon_date - ANCHOR_DATE).days, SOURCE_COUNTRIES, country, event,
        horizon, horizon_date.isoformat(), f"{probability:.2f}",
    ]


def main():
    validate(RISK)
    aggregates = {event: aggregate(event) for event in ("imported_case", "local_transmission")}
    validate({"ANY_NEIGHBOUR": aggregates})
    for event, values in aggregates.items():
        for i, aggregate_probability in enumerate(values):
            individual = [RISK[country][event][i] for country in RISK]
            assert max(individual) <= aggregate_probability <= sum(individual)

    rows = []
    for country, events in RISK.items():
        for event in ("imported_case", "local_transmission"):
            rows.extend(row(country, event, i, probability) for i, probability in enumerate(events[event]))
    for event in ("imported_case", "local_transmission"):
        rows.extend(row("ANY_NEIGHBOUR", event, i, probability) for i, probability in enumerate(aggregates[event]))
    assert len(rows) == 80

    out = Path("forecasts/spread/2026-09-15_full.csv")
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(HEADER)
        writer.writerows(rows)
    print(out)
    print("aggregate imported_case:", ", ".join(f"{p:.6f}" for p in aggregates["imported_case"]))
    print("aggregate local_transmission:", ", ".join(f"{p:.6f}" for p in aggregates["local_transmission"]))


if __name__ == "__main__":
    main()
