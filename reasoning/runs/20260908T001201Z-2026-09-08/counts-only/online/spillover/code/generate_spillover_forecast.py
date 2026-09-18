#!/usr/bin/env python3
"""Generate and validate the 2026-09-08 BDBV neighbour-spillover forecast."""
from __future__ import annotations

import csv
from datetime import date
from math import prod
from pathlib import Path

FORECAST_DATE = "2026-09-08"
ANCHOR_DATE = "2026-09-05"
SOURCES = "DRC;Uganda"
HORIZONS = [("+1", "2026-09-13"), ("+2", "2026-09-20"),
            ("+3", "2026-09-27"), ("+4", "2026-10-04")]
COUNTRIES = [
    "Republic of the Congo", "Central African Republic", "South Sudan",
    "Rwanda", "Burundi", "Tanzania", "Zambia", "Angola", "Kenya",
]

# Cumulative probabilities, elicited from the documented transparent
# country-specific structural-prior scoring and current surveillance evidence.
P = {
    "Republic of the Congo": {
        "imported_case": [0.12, 0.22, 0.31, 0.39],
        "local_transmission": [0.04, 0.08, 0.12, 0.17],
    },
    "Central African Republic": {
        "imported_case": [0.18, 0.30, 0.41, 0.51],
        "local_transmission": [0.06, 0.11, 0.16, 0.22],
    },
    "South Sudan": {
        "imported_case": [0.22, 0.36, 0.49, 0.60],
        "local_transmission": [0.08, 0.14, 0.21, 0.28],
    },
    "Rwanda": {
        "imported_case": [0.16, 0.28, 0.39, 0.48],
        "local_transmission": [0.05, 0.10, 0.15, 0.20],
    },
    "Burundi": {
        "imported_case": [0.11, 0.20, 0.29, 0.38],
        "local_transmission": [0.04, 0.07, 0.11, 0.15],
    },
    "Tanzania": {
        "imported_case": [0.11, 0.20, 0.29, 0.37],
        "local_transmission": [0.04, 0.07, 0.11, 0.15],
    },
    "Zambia": {
        "imported_case": [0.07, 0.13, 0.19, 0.25],
        "local_transmission": [0.02, 0.04, 0.07, 0.10],
    },
    "Angola": {
        "imported_case": [0.04, 0.08, 0.13, 0.18],
        "local_transmission": [0.01, 0.02, 0.04, 0.07],
    },
    "Kenya": {
        "imported_case": [0.09, 0.16, 0.24, 0.32],
        "local_transmission": [0.03, 0.06, 0.09, 0.13],
    },
}


def validate() -> dict[str, list[float]]:
    aggregates: dict[str, list[float]] = {}
    for country in COUNTRIES:
        for event in ("imported_case", "local_transmission"):
            values = P[country][event]
            assert len(values) == 4 and all(0 <= x <= 1 for x in values)
            assert values == sorted(values), (country, event, values)
        assert all(
            local <= imported
            for local, imported in zip(P[country]["local_transmission"],
                                       P[country]["imported_case"])
        ), country
    for event in ("imported_case", "local_transmission"):
        raw = [1 - prod(1 - P[country][event][idx] for country in COUNTRIES)
               for idx in range(4)]
        rounded = [round(x + 1e-12, 2) for x in raw]
        assert rounded == sorted(rounded), (event, rounded)
        for idx, p_any in enumerate(rounded):
            components = [P[country][event][idx] for country in COUNTRIES]
            assert max(components) <= p_any <= sum(components), (event, idx)
        aggregates[event] = rounded
    return aggregates


def main() -> None:
    aggregates = validate()
    anchor = date.fromisoformat(ANCHOR_DATE)
    output_dir = Path("forecasts/spread")
    output_dir.mkdir(parents=True, exist_ok=True)
    output = output_dir / f"{FORECAST_DATE}_full.csv"
    if output.exists():
        version = 2
        while (output_dir / f"{FORECAST_DATE}_full_v{version}.csv").exists():
            version += 1
        output = output_dir / f"{FORECAST_DATE}_full_v{version}.csv"
    with output.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=[
            "forecast_date", "anchor_date", "days_from_anchor", "source_countries",
            "neighbour_country", "event", "horizon", "horizon_date", "probability",
        ])
        writer.writeheader()
        for country in COUNTRIES:
            for event in ("imported_case", "local_transmission"):
                for idx, (horizon, horizon_date) in enumerate(HORIZONS):
                    writer.writerow({
                        "forecast_date": FORECAST_DATE,
                        "anchor_date": ANCHOR_DATE,
                        "days_from_anchor": (date.fromisoformat(horizon_date) - anchor).days,
                        "source_countries": SOURCES,
                        "neighbour_country": country,
                        "event": event,
                        "horizon": horizon,
                        "horizon_date": horizon_date,
                        "probability": f"{P[country][event][idx]:.2f}",
                    })
        for event in ("imported_case", "local_transmission"):
            for idx, (horizon, horizon_date) in enumerate(HORIZONS):
                writer.writerow({
                    "forecast_date": FORECAST_DATE,
                    "anchor_date": ANCHOR_DATE,
                    "days_from_anchor": (date.fromisoformat(horizon_date) - anchor).days,
                    "source_countries": SOURCES,
                    "neighbour_country": "ANY_NEIGHBOUR",
                    "event": event,
                    "horizon": horizon,
                    "horizon_date": horizon_date,
                    "probability": f"{aggregates[event][idx]:.2f}",
                })
    assert sum(1 for _ in output.open()) == 81
    print(output)
    print(aggregates)


if __name__ == "__main__":
    main()
