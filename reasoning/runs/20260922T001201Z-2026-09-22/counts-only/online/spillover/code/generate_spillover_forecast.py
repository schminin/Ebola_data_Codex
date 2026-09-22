"""Generate and validate the 2026-09-22 BDBV neighbour-spillover forecast.

This is a deterministic transcription of the documented expert-elicited
cumulative probabilities.  It deliberately has no case-count forecast.
"""

from __future__ import annotations

import csv
import math
from pathlib import Path


FORECAST_DATE = "2026-09-22"
ANCHOR_DATE = "2026-09-19"
SOURCE_COUNTRIES = "DRC;Uganda"
HORIZONS = [
    ("+1", "2026-09-27", 8),
    ("+2", "2026-10-04", 15),
    ("+3", "2026-10-11", 22),
    ("+4", "2026-10-18", 29),
]

# Values are cumulative probabilities, before display rounding.  Country
# ordering comes from the reasoning note; it is not a measured mobility model.
P = {
    "South Sudan": {
        "imported_case": [0.12, 0.21, 0.31, 0.42],
        "local_transmission": [0.035, 0.07, 0.11, 0.16],
    },
    "Rwanda": {
        "imported_case": [0.10, 0.18, 0.27, 0.36],
        "local_transmission": [0.03, 0.06, 0.09, 0.13],
    },
    "Central African Republic": {
        "imported_case": [0.09, 0.17, 0.26, 0.35],
        "local_transmission": [0.03, 0.05, 0.08, 0.12],
    },
    "Burundi": {
        "imported_case": [0.06, 0.12, 0.19, 0.26],
        "local_transmission": [0.02, 0.04, 0.07, 0.10],
    },
    "Republic of the Congo": {
        "imported_case": [0.055, 0.11, 0.17, 0.23],
        "local_transmission": [0.02, 0.035, 0.055, 0.08],
    },
    "Tanzania": {
        "imported_case": [0.055, 0.10, 0.16, 0.22],
        "local_transmission": [0.015, 0.03, 0.05, 0.07],
    },
    "Kenya": {
        "imported_case": [0.04, 0.08, 0.13, 0.18],
        "local_transmission": [0.012, 0.025, 0.04, 0.06],
    },
    "Zambia": {
        "imported_case": [0.035, 0.07, 0.11, 0.15],
        "local_transmission": [0.01, 0.02, 0.035, 0.05],
    },
    "Angola": {
        "imported_case": [0.025, 0.05, 0.08, 0.11],
        "local_transmission": [0.008, 0.015, 0.025, 0.04],
    },
}


def output_path() -> Path:
    parent = Path("forecasts/spread")
    base = parent / f"{FORECAST_DATE}_full.csv"
    if not base.exists():
        return base
    version = 2
    while (parent / f"{FORECAST_DATE}_full_v{version}.csv").exists():
        version += 1
    return parent / f"{FORECAST_DATE}_full_v{version}.csv"


def aggregate(event: str, i: int) -> float:
    return 1 - math.prod(1 - P[country][event][i] for country in P)


def validate(rows: list[dict[str, str]]) -> None:
    header = [
        "forecast_date", "anchor_date", "days_from_anchor", "source_countries",
        "neighbour_country", "event", "horizon", "horizon_date", "probability",
    ]
    assert list(rows[0]) == header
    assert len(rows) == 80
    assert {r["neighbour_country"] for r in rows} == set(P) | {"ANY_NEIGHBOUR"}
    for country in P:
        country_rows = [r for r in rows if r["neighbour_country"] == country]
        assert len(country_rows) == 8
    assert sum(r["neighbour_country"] == "ANY_NEIGHBOUR" for r in rows) == 8

    for country in set(r["neighbour_country"] for r in rows):
        for event in ("imported_case", "local_transmission"):
            values = [float(r["probability"]) for r in rows
                      if r["neighbour_country"] == country and r["event"] == event]
            assert len(values) == 4 and values == sorted(values)
            assert all(0 <= p <= 1 for p in values)
        imported = [float(r["probability"]) for r in rows
                    if r["neighbour_country"] == country and r["event"] == "imported_case"]
        local = [float(r["probability"]) for r in rows
                 if r["neighbour_country"] == country and r["event"] == "local_transmission"]
        assert all(local[i] <= imported[i] for i in range(4))

    # Check the requested aggregate inequality on both exact and published values.
    for event in ("imported_case", "local_transmission"):
        for i in range(4):
            exact = aggregate(event, i)
            exact_components = [P[country][event][i] for country in P]
            assert max(exact_components) <= exact <= sum(exact_components)
            published_components = [round(x, 2) for x in exact_components]
            published_any = round(exact, 2)
            assert max(published_components) <= published_any <= sum(published_components)


def main() -> None:
    rows: list[dict[str, str]] = []
    fields = [
        "forecast_date", "anchor_date", "days_from_anchor", "source_countries",
        "neighbour_country", "event", "horizon", "horizon_date", "probability",
    ]
    for country, events in P.items():
        for event, probabilities in events.items():
            for i, (horizon, horizon_date, days) in enumerate(HORIZONS):
                rows.append({
                    "forecast_date": FORECAST_DATE, "anchor_date": ANCHOR_DATE,
                    "days_from_anchor": str(days), "source_countries": SOURCE_COUNTRIES,
                    "neighbour_country": country, "event": event, "horizon": horizon,
                    "horizon_date": horizon_date, "probability": f"{probabilities[i]:.2f}",
                })
    for event in ("imported_case", "local_transmission"):
        for i, (horizon, horizon_date, days) in enumerate(HORIZONS):
            rows.append({
                "forecast_date": FORECAST_DATE, "anchor_date": ANCHOR_DATE,
                "days_from_anchor": str(days), "source_countries": SOURCE_COUNTRIES,
                "neighbour_country": "ANY_NEIGHBOUR", "event": event, "horizon": horizon,
                "horizon_date": horizon_date, "probability": f"{aggregate(event, i):.2f}",
            })
    validate(rows)
    destination = output_path()
    with destination.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print(destination)


if __name__ == "__main__":
    main()
