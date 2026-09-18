#!/usr/bin/env python3
"""Build and validate the 2026-08-03 neighbouring-country BDBV forecast.

The endpoint probabilities are documented structural-prior elicitation inputs
in the companion reasoning note.  This script only performs hazard-based
time interpolation, aggregation, file writing, and validation.
"""

from __future__ import annotations

import csv
import math
from collections import defaultdict
from datetime import date
from pathlib import Path


FORECAST_DATE = date(2026, 8, 3)
ANCHOR_DATE = date(2026, 8, 1)
SOURCE_COUNTRIES = "DRC;Uganda"
HORIZONS = [
    ("+1", date(2026, 8, 9)),
    ("+2", date(2026, 8, 16)),
    ("+3", date(2026, 8, 23)),
    ("+4", date(2026, 8, 30)),
]
COUNTRIES = [
    "Rwanda",
    "Tanzania",
    "Burundi",
    "South Sudan",
    "Central African Republic",
    "Zambia",
    "Kenya",
    "Republic of the Congo",
    "Angola",
]

# Cumulative risk by day 29.  These are deliberately interior structural-prior
# inputs, updated in response to source-country time series as documented.
ENDPOINTS = {
    "Rwanda": {"imported_case": 0.16, "local_transmission": 0.07},
    "Tanzania": {"imported_case": 0.14, "local_transmission": 0.06},
    "Burundi": {"imported_case": 0.13, "local_transmission": 0.06},
    "South Sudan": {"imported_case": 0.11, "local_transmission": 0.05},
    "Central African Republic": {"imported_case": 0.08, "local_transmission": 0.04},
    "Zambia": {"imported_case": 0.07, "local_transmission": 0.03},
    "Kenya": {"imported_case": 0.05, "local_transmission": 0.025},
    "Republic of the Congo": {"imported_case": 0.05, "local_transmission": 0.025},
    "Angola": {"imported_case": 0.04, "local_transmission": 0.02},
}
HEADER = [
    "forecast_date", "anchor_date", "days_from_anchor", "source_countries",
    "neighbour_country", "event", "horizon", "horizon_date", "probability",
]


def cumulative_hazard_probability(endpoint: float, days: int) -> float:
    """Constant daily hazard such that p(29) equals the elicited endpoint."""
    hazard = -math.log1p(-endpoint) / 29
    return 1 - math.exp(-hazard * days)


def rounded_probability(value: float) -> float:
    return float(f"{value:.2f}")


def output_path() -> Path:
    folder = Path("forecasts/spread")
    base = folder / f"{FORECAST_DATE.isoformat()}_full.csv"
    if not base.exists():
        return base
    version = 2
    while True:
        candidate = folder / f"{FORECAST_DATE.isoformat()}_full_v{version}.csv"
        if not candidate.exists():
            return candidate
        version += 1


def validate(rows: list[dict[str, str]]) -> None:
    assert len(rows) == 80, len(rows)
    assert list(rows[0]) == HEADER
    by_country_event: dict[tuple[str, str], list[float]] = defaultdict(list)
    matrix: dict[tuple[str, str, str], float] = {}
    for row in rows:
        probability = float(row["probability"])
        assert 0 <= probability <= 1
        by_country_event[(row["neighbour_country"], row["event"])].append(probability)
        matrix[(row["neighbour_country"], row["event"], row["horizon"])] = probability
    assert len(by_country_event) == 20
    for probabilities in by_country_event.values():
        assert probabilities == sorted(probabilities), probabilities
    for country in COUNTRIES:
        for horizon, _ in HORIZONS:
            assert (matrix[(country, "local_transmission", horizon)] <=
                    matrix[(country, "imported_case", horizon)])
    for event in ("imported_case", "local_transmission"):
        for horizon, _ in HORIZONS:
            individual = [matrix[(country, event, horizon)] for country in COUNTRIES]
            aggregate = matrix[("ANY_NEIGHBOUR", event, horizon)]
            assert max(individual) <= aggregate <= sum(individual), (event, horizon)


def main() -> None:
    rows: list[dict[str, str]] = []
    # Keep individual values rounded before applying the instructed aggregate
    # formula so that the published CSV is exactly reproducible.
    published: dict[tuple[str, str, str], float] = {}
    for country in COUNTRIES:
        for event in ("imported_case", "local_transmission"):
            for horizon, horizon_date in HORIZONS:
                days = (horizon_date - ANCHOR_DATE).days
                probability = rounded_probability(
                    cumulative_hazard_probability(ENDPOINTS[country][event], days)
                )
                published[(country, event, horizon)] = probability
                rows.append({
                    "forecast_date": FORECAST_DATE.isoformat(),
                    "anchor_date": ANCHOR_DATE.isoformat(),
                    "days_from_anchor": str(days),
                    "source_countries": SOURCE_COUNTRIES,
                    "neighbour_country": country,
                    "event": event,
                    "horizon": horizon,
                    "horizon_date": horizon_date.isoformat(),
                    "probability": f"{probability:.2f}",
                })
    for event in ("imported_case", "local_transmission"):
        for horizon, horizon_date in HORIZONS:
            days = (horizon_date - ANCHOR_DATE).days
            individual = [published[(country, event, horizon)] for country in COUNTRIES]
            probability = rounded_probability(1 - math.prod(1 - value for value in individual))
            rows.append({
                "forecast_date": FORECAST_DATE.isoformat(),
                "anchor_date": ANCHOR_DATE.isoformat(),
                "days_from_anchor": str(days),
                "source_countries": SOURCE_COUNTRIES,
                "neighbour_country": "ANY_NEIGHBOUR",
                "event": event,
                "horizon": horizon,
                "horizon_date": horizon_date.isoformat(),
                "probability": f"{probability:.2f}",
            })
    validate(rows)
    destination = output_path()
    with destination.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)
    print(destination)
    for event in ("imported_case", "local_transmission"):
        print(event, "ANY +4", [r for r in rows if r["neighbour_country"] == "ANY_NEIGHBOUR" and r["event"] == event and r["horizon"] == "+4"][0]["probability"])


if __name__ == "__main__":
    main()
